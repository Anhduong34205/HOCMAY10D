"""Curriculum access and explicit public projections; private tests never leave here."""

import copy
import hashlib
import json
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"


def read(name):
    path = DATA / f"{name}.json"
    return json.loads(path.read_text(encoding="utf-8-sig")) if path.exists() else []


def exercises():
    return read("exercises")


def exercise_by_id(exercise_id):
    return next((item for item in exercises() if item["id"] == exercise_id), None)


def all_tests(exercise):
    tests = []
    for case in exercise.get("test_cases", []):
        case = copy.deepcopy(case)
        case["is_hidden"] = case.get("is_hidden", case.get("hidden", not case.get("public", True)))
        case["weight"] = max(1, int(case.get("weight", 1)))
        tests.append(case)
    for case in exercise.get("hidden_test_cases", []):
        tests.append({**copy.deepcopy(case), "is_hidden": True, "weight": max(1, int(case.get("weight", 1)))})
    return tests


def exercise_version(exercise):
    return str(exercise.get("version") or hashlib.sha256(
        json.dumps(exercise, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:12])


def public_exercise(exercise):
    # Allowlist deliberately excludes reference_solution, solution, hidden cases and grader data.
    keys = ("id", "title", "topic", "difficulty", "description", "tags", "starter_code",
            "constraints", "input_format", "output_format", "examples", "hints", "time_limit", "memory_limit",
            "lesson_id", "chapter_id", "estimated_minutes")
    result = {key: copy.deepcopy(exercise[key]) for key in keys if key in exercise}
    tests = all_tests(exercise)
    result["test_cases"] = [{"input": case["input"], "expected_output": case["expected_output"]}
                            for case in tests if not case["is_hidden"]]
    result["test_count"] = len(tests)
    result["public_test_count"] = len(result["test_cases"])
    result["hidden_test_count"] = len(tests) - len(result["test_cases"])
    result["version"] = exercise_version(exercise)
    return result


def lesson_by_id(lesson_id):
    return next((item for item in read("lessons") if item["id"] == lesson_id), None)


def quiz_by_id(quiz_id):
    return next((q for q in read("quizzes") if q["id"] == quiz_id or q.get("lesson_id") == quiz_id), None)


def public_quiz(quiz):
    return {"id": quiz["id"], "lesson_id": quiz.get("lesson_id"), "title": quiz["title"],
            "questions": [{"id": q["id"], "question": q.get("question", q.get("prompt", "")),
                           "prompt": q.get("question", q.get("prompt", "")), "options": q["options"]}
                          for q in quiz["questions"]]}
