"""Validate the authored VivaCode seeds using only the Python standard library.

Default: read-only schema and relationship checks, no code execution.
--run-references: run ONLY the project's trusted, authored reference programs in
temporary directories to check the test oracles. This is not a student runner.
Never point this script at user-provided or otherwise untrusted JSON.
"""
from __future__ import annotations

import argparse
import ast
from collections import Counter
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "backend" / "data"


class ContentError(Exception):
    pass


def check(condition, message):
    if not condition:
        raise ContentError(message)


def read_json(filename):
    with (DATA / filename).open(encoding="utf-8") as handle:
        return json.load(handle)


def indexed(items, label):
    check(isinstance(items, list), f"{label}: expected a JSON array")
    check(all(isinstance(item, dict) and isinstance(item.get("id"), str) for item in items),
          f"{label}: every entry needs a string id")
    result = {item["id"]: item for item in items}
    check(len(result) == len(items), f"{label}: duplicate IDs")
    return result


def normalize(output):
    # Match the documented whitespace tolerance of the judge: remove trailing
    # horizontal whitespace and empty lines at EOF; preserve leading content.
    lines = output.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    lines = [line.rstrip() for line in lines]
    while lines and not lines[-1]:
        lines.pop()
    return "\n".join(lines)


def inspect_authored_reference(code, exercise_id):
    """Guard against accidental additions of host/process operations to seeds.

    These checks are NOT a security sandbox. Review and trust the source first.
    """
    tree = ast.parse(code, filename=f"{exercise_id}/reference.py")
    allowed_imports = {"math", "json", "csv", "sys"}
    forbidden_calls = {"open", "eval", "exec", "compile", "__import__", "getattr",
                       "setattr", "delattr", "globals", "locals", "breakpoint"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            check(all(alias.name in allowed_imports for alias in node.names),
                  f"{exercise_id}: unexpected reference import")
        if isinstance(node, ast.ImportFrom):
            check(node.module in allowed_imports and node.level == 0,
                  f"{exercise_id}: unexpected reference from-import")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            check(node.func.id not in forbidden_calls,
                  f"{exercise_id}: unexpected reference call {node.func.id}")
        if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name):
            if node.value.id == "sys":
                check(node.attr == "stdin", f"{exercise_id}: reference may only use sys.stdin")
    return tree


def validate_schema():
    exercises = indexed(read_json("exercises.json"), "exercises")
    lessons = indexed(read_json("lessons.json"), "lessons")
    quizzes = indexed(read_json("quizzes.json"), "quizzes")
    chapters = indexed(read_json("learning_paths.json"), "learning_paths")
    knowledge = indexed(read_json("knowledge_base.json"), "knowledge_base")
    progress = read_json("user_progress.json")
    check(len(exercises) == 50, "expected 50 exercises")
    check(set(exercises) == {f"ex-py-{i:03d}" for i in range(1, 51)}, "unexpected exercise IDs")
    check(Counter(item["difficulty"] for item in exercises.values()) ==
          {"Dễ": 26, "Trung bình": 16, "Khó": 8}, "expected difficulty counts 26/16/8")
    check(len(lessons) == 12, "expected 12 lessons")
    check(len(chapters) == 6, "expected six chapters")
    check(len(knowledge) >= 40, "expected at least 40 retrieval entries")
    check(len(quizzes) == len(lessons), "one quiz per lesson is required")
    for exercise_id, item in exercises.items():
        check(item.get("chapter_id") in chapters, f"{exercise_id}: missing chapter")
        for field in ("title", "description", "starter_code", "reference_solution", "topic"):
            check(isinstance(item.get(field), str) and item[field].strip(), f"{exercise_id}: empty {field}")
        check(isinstance(item.get("constraints"), list) and
              all(isinstance(value, str) and value.strip() for value in item["constraints"]),
              f"{exercise_id}: constraints must be non-empty strings in an array")
        check(item.get("version") == 1 and item.get("grader_version") == 1,
              f"{exercise_id}: invalid version")
        check(isinstance(item.get("time_limit"), (int, float)) and item["time_limit"] > 0,
              f"{exercise_id}: invalid time limit")
        check(len(item.get("hints", [])) == 3 and all(isinstance(hint, str) and hint.strip() for hint in item["hints"]),
              f"{exercise_id}: expected three hints")
        cases = item.get("test_cases")
        check(isinstance(cases, list) and len(cases) == 8, f"{exercise_id}: expected eight tests")
        check(sum(case.get("public") is True for case in cases) == 2,
              f"{exercise_id}: expected two public tests")
        check(len({case.get("input") for case in cases}) == len(cases),
              f"{exercise_id}: duplicate test inputs")
        for case_number, case in enumerate(cases, 1):
            check(isinstance(case.get("input"), str) and isinstance(case.get("expected_output"), str),
                  f"{exercise_id}/{case_number}: I/O must be strings")
            check(type(case.get("weight")) is int and case["weight"] > 0,
                  f"{exercise_id}/{case_number}: weight must be a positive integer")
            check(type(case.get("public")) is bool and type(case.get("is_hidden")) is bool and
                  case["is_hidden"] is not case["public"],
                  f"{exercise_id}/{case_number}: public/hidden flags must be complementary")
        ast.parse(item["starter_code"], filename=f"{exercise_id}/starter.py")
        inspect_authored_reference(item["reference_solution"], exercise_id)
    for lesson_id, item in lessons.items():
        check(item.get("chapter_id") in chapters, f"{lesson_id}: missing chapter")
        check(isinstance(item.get("content"), str) and len(item["content"]) >= 600,
              f"{lesson_id}: expected a complete lesson, not a placeholder")
        check(item.get("summary") and item.get("title"), f"{lesson_id}: missing summary/title")
        for exercise_id in item.get("exercise_ids", []):
            check(exercise_id in exercises, f"{lesson_id}: unknown exercise {exercise_id}")
            check(exercises[exercise_id]["chapter_id"] == item["chapter_id"],
                  f"{lesson_id}: exercise belongs to another chapter")
    quiz_lessons = set()
    all_question_ids = set()
    question_count = 0
    for quiz_id, item in quizzes.items():
        check(item.get("lesson_id") in lessons, f"{quiz_id}: unknown lesson")
        check(item["lesson_id"] not in quiz_lessons, f"{quiz_id}: duplicate lesson quiz")
        quiz_lessons.add(item["lesson_id"])
        check(len(item.get("questions", [])) >= 3, f"{quiz_id}: expected at least three questions")
        for question in item["questions"]:
            check(question.get("id") not in all_question_ids, f"{quiz_id}: duplicate question ID")
            all_question_ids.add(question["id"])
            check(question.get("question") == question.get("prompt") and question["prompt"].strip(),
                  f"{quiz_id}: prompt/question mismatch")
            options = question.get("options")
            check(isinstance(options, list) and len(options) == 4 and len(set(options)) == 4 and
                  all(isinstance(option, str) and option.strip() for option in options),
                  f"{quiz_id}: four distinct non-empty options required")
            check(type(question.get("correct_index")) is int and 0 <= question["correct_index"] < 4,
                  f"{quiz_id}: answer index out of range")
            check(isinstance(question.get("explanation"), str) and question["explanation"].strip(),
                  f"{quiz_id}: missing explanation")
            question_count += 1
    check(quiz_lessons == set(lessons), "some lessons have no quiz")
    check(question_count == 96, "expected 96 quiz questions (8 per lesson)")
    mapped_exercises = []
    mapped_lessons = []
    subgoal_ids = set()
    for chapter_id, item in chapters.items():
        check(item.get("progress") == 0, f"{chapter_id}: seed progress must be zero")
        check(len(item.get("sub_goals", [])) == 4, f"{chapter_id}: four sub-goals required")
        mapped_exercises.extend(item.get("exercise_ids", []))
        mapped_lessons.extend(item.get("lesson_ids", []))
        check(len(item.get("exercise_ids", [])) == 4 and len(item.get("lesson_ids", [])) == 2,
              f"{chapter_id}: expected four exercises and two lessons")
        for goal in item["sub_goals"]:
            check(goal["id"] not in subgoal_ids, f"{chapter_id}: duplicate sub-goal ID")
            subgoal_ids.add(goal["id"])
            check(goal.get("status") == "available", f"{chapter_id}: unexpected seed status")
            check(goal.get("lesson_id") in item["lesson_ids"], f"{chapter_id}: unknown lesson link")
            check(goal.get("exercise_id") in item["exercise_ids"], f"{chapter_id}: unknown exercise link")
            check(goal["exercise_id"] in lessons[goal["lesson_id"]]["exercise_ids"],
                  f"{chapter_id}: inconsistent lesson/exercise goal")
    check(set(mapped_exercises) == {f"ex-py-{i:03d}" for i in range(1, 25)},
          "roadmap exercises must cover the initial 24 milestone exercises")
    check(Counter(mapped_lessons) == Counter({key: 1 for key in lessons}),
          "each lesson must belong to exactly one chapter")
    for knowledge_id, item in knowledge.items():
        check(item.get("chapter_id") in chapters and item.get("title") and item.get("content"),
              f"{knowledge_id}: missing metadata")
        check(len(item["content"]) >= 100, f"{knowledge_id}: placeholder retrieval passage")
        check(isinstance(item.get("tags"), list) and item["tags"], f"{knowledge_id}: tags missing")
        url = urlparse(item.get("source_url", ""))
        check(url.scheme == "https" and url.netloc == "docs.python.org",
              f"{knowledge_id}: expected official Python documentation link")
        check(item.get("source_title"), f"{knowledge_id}: missing source title")
        check("reference_solution" not in item and "test_cases" not in item,
              f"{knowledge_id}: private exercise data in retrieval corpus")
    for field in ("xp", "study_hours", "documents_read", "streak_days"):
        check(progress.get(field) == 0, f"initial {field} must be zero")
    for field in ("completed_topics", "completed_lessons", "completed_exercises", "weaknesses"):
        check(progress.get(field) == [], f"initial {field} must be empty")
    return exercises, {"exercises": len(exercises), "test_cases": 8 * len(exercises),
                       "public_cases": 2 * len(exercises), "hidden_cases": 6 * len(exercises),
                       "lessons": len(lessons), "quiz_questions": question_count,
                       "chapters": len(chapters), "knowledge_entries": len(knowledge)}


def validate_references(exercises):
    passed = 0
    # Deliberately avoid copying API keys or other host environment variables.
    environment = {"PYTHONIOENCODING": "utf-8", "PYTHONUTF8": "1"}
    if os.name == "nt":
        environment["SYSTEMROOT"] = os.environ.get("SYSTEMROOT", r"C:\Windows")
    with tempfile.TemporaryDirectory(prefix="vivacode-authored-content-") as directory:
        temporary = Path(directory)
        reference_path = temporary / "reference.py"
        for exercise_id, item in exercises.items():
            reference_path.write_text(item["reference_solution"], encoding="utf-8")
            for case_number, case in enumerate(item["test_cases"], 1):
                try:
                    result = subprocess.run(
                        [sys.executable, "-I", "-S", "-X", "utf8", str(reference_path)],
                        input=case["input"], capture_output=True, text=True,
                        encoding="utf-8", timeout=item["time_limit"],
                        cwd=temporary, env=environment, check=False,
                    )
                except subprocess.TimeoutExpired as error:
                    raise ContentError(f"{exercise_id}/{case_number}: authored reference timed out") from error
                check(result.returncode == 0, f"{exercise_id}/{case_number}: authored reference failed: {result.stderr}")
                check(normalize(result.stdout) == normalize(case["expected_output"]),
                      f"{exercise_id}/{case_number}: expected {case['expected_output']!r}, got {result.stdout!r}")
                passed += 1
            print(f"PASS {exercise_id}: 8/8 authored reference cases", flush=True)
    return passed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-references", action="store_true", help="Execute trusted authored references only")
    args = parser.parse_args()
    try:
        exercises, summary = validate_schema()
        print("Schema and relationships: PASS", flush=True)
        if args.run_references:
            summary["reference_cases_passed"] = validate_references(exercises)
        print(json.dumps(summary, ensure_ascii=True, indent=2))
    except (ContentError, json.JSONDecodeError, SyntaxError, OSError) as error:
        print(f"CONTENT VALIDATION FAILED: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
