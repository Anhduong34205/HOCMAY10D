"""Meaningful API regression tests; no Docker, network or untrusted execution.

Run: python -m unittest discover -s tests -v
The mock runner returns fixed fixtures; it never evaluates submitted programs.
"""
import json
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest.mock import patch

from fastapi.testclient import TestClient

import content
import intelligence
from execution import normalize_output, weighted_score
from main import create_app
from store import Store, encode, now, uid

EXERCISE = {
    "id": "fixture-01", "title": "Bài tập kiểm thử", "topic": "Vòng lặp", "difficulty": "Dễ",
    "description": "Đọc stdin và in kết quả.", "starter_code": "# Bắt đầu\n", "version": 1,
    "reference_solution": "PRIVATE_REFERENCE_SOLUTION", "hints": ["Tách dữ liệu.", "Lặp qua dữ liệu.", "Mô phỏng từng bước."],
    "test_cases": [
        {"input": "PUBLIC_INPUT", "expected_output": "PUBLIC_OUTPUT", "is_hidden": False, "weight": 1},
        {"input": "PRIVATE_INPUT_A", "expected_output": "PRIVATE_OUTPUT_A", "is_hidden": True, "weight": 2},
        {"input": "PRIVATE_INPUT_B", "expected_output": "PRIVATE_OUTPUT_B", "is_hidden": True, "weight": 1},
    ],
}
LESSON = {"id": "lesson-fixture", "title": "Vòng lặp", "chapter": "Cơ bản", "content": "for dùng để lặp qua dãy.", "exercise_ids": ["fixture-01"]}
QUIZ = {"id": "quiz-fixture", "lesson_id": "lesson-fixture", "title": "Quiz cơ bản", "questions": [
    {"id": "q1", "prompt": "Chọn cú pháp vòng lặp?", "options": ["for", "when", "next", "then"], "correct_index": 0, "explanation": "for là từ khóa vòng lặp."},
    {"id": "q2", "prompt": "range(2) gồm?", "options": ["1 2", "0 1", "0 1 2", "2"], "correct_index": 1, "explanation": "Điểm dừng không thuộc range."},
]}


def curriculum(name):
    return {"exercises": [EXERCISE], "lessons": [LESSON], "quizzes": [QUIZ],
            "knowledge_base": [{"id": "kb-fixture", "title": "Vòng lặp for", "tags": ["for", "vòng lặp"], "content": "for item in items duyệt từng phần tử."}],
            "learning_paths": [{"id": "ch-01", "title": "Cơ bản", "progress": 99, "sub_goals": [
                {"id": "g1", "title": "Bài đọc", "lesson_id": "lesson-fixture", "status": "completed"},
                {"id": "g2", "title": "Bài tập", "exercise_id": "fixture-01", "status": "completed"}]}]}.get(name, [])


class FixedRunner:
    def __init__(self):
        self.calls = []
        self.started = threading.Event()
        self.stopped = threading.Event()

    def health(self):
        return {"available": True, "engine": "test-fixture", "message": "Test only"}

    def execute(self, job_id, code, stdin_input, time_limit, cancelled):
        self.calls.append((code, stdin_input))
        self.started.set()
        if code == "BLOCK":
            cancelled.wait(5)
            self.stopped.set()
            return {"cancelled": cancelled.is_set()}
        if code == "INFRA":
            return {"system_error": True, "message": "Runner offline"}
        if code == "TIMEOUT":
            return {"stdout": "", "stderr": "timeout", "exit_code": -1, "timed_out": True, "elapsed_ms": 3000}
        expected = {case["input"]: case["expected_output"] for case in EXERCISE["test_cases"]}
        output = expected.get(stdin_input, "run-output")
        if code == "WRONG" or (code == "PARTIAL" and stdin_input == "PRIVATE_INPUT_A"):
            output = "wrong"
        return {"stdout": output, "stderr": "", "exit_code": 0, "elapsed_ms": 1}

    def cancel(self, job_id):
        return None


class FixedTutor:
    def __init__(self):
        self.calls = []

    async def generate(self, message, code, exercise, mode, level, history, latest_feedback=None):
        self.calls.append({"message": message, "code": code, "mode": mode, "level": level,
                           "history": history, "feedback": latest_feedback})
        return {"response": f"Phản hồi {mode} mức {level}", "sources": [{"id": "kb-fixture", "title": "Vòng lặp"}], "provider": "test"}


class ApiTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.runner, self.tutor = FixedRunner(), FixedTutor()
        self.patch = patch.object(content, "read", side_effect=curriculum)
        self.patch.start()
        self.app = create_app(str(Path(self.directory.name) / "db.sqlite3"), self.runner, self.tutor)
        self.client = TestClient(self.app)
        self.client.__enter__()
        self.other = TestClient(self.app)
        self.client.post("/api/sessions")
        self.other.post("/api/sessions")

    def tearDown(self):
        self.other.close()
        self.client.__exit__(None, None, None)
        self.patch.stop()
        self.directory.cleanup()

    def post(self, path, payload):
        result = self.client.post(path, json=payload)
        self.assertLess(result.status_code, 300, result.text)
        return result.json()

    def wait(self, job_id):
        for _ in range(150):
            response = self.client.get(f"/api/jobs/{job_id}")
            self.assertEqual(response.status_code, 200)
            job = response.json()
            if job["status"] in {"completed", "system_error", "cancelled"}:
                return job
            time.sleep(.01)
        self.fail("Fixture job did not finish")

    def submit(self, code="PASS", key="fixture-key-123"):
        return self.post("/api/exercises/fixture-01/submissions", {"code": code, "idempotency_key": key})

    def assert_private_absent(self, value):
        text = json.dumps(value)
        for forbidden in ("PRIVATE_INPUT", "PRIVATE_OUTPUT", "PRIVATE_REFERENCE", "test_snapshot", "reference_solution"):
            self.assertNotIn(forbidden, text)

    def test_session_is_httponly_persistent_and_isolated(self):
        same = self.client.post("/api/sessions").json()["id"]
        self.assertEqual(same, self.client.post("/api/sessions").json()["id"])
        self.assertNotEqual(same, self.other.post("/api/sessions").json()["id"])
        response = TestClient(self.app).post("/api/sessions")
        self.assertIn("HttpOnly", response.headers["set-cookie"])
        self.assertIn("SameSite=lax", response.headers["set-cookie"])

    def test_health_and_curriculum_public_projections(self):
        health = self.client.get("/api/health").json()
        self.assertTrue(health["runner"]["available"])
        self.assertIn("model", health["ai"])
        exercise = self.client.get("/api/exercises/fixture-01").json()
        self.assertEqual(len(exercise["test_cases"]), 1)
        self.assertEqual(exercise["test_count"], 3)
        self.assert_private_absent(exercise)
        self.assert_private_absent(self.client.get("/api/exercises").json())

    def test_draft_revision_conflict_and_isolation(self):
        initial = self.client.get("/api/exercises/fixture-01/draft").json()
        self.assertEqual(initial["revision"], 0)
        response = self.client.put("/api/exercises/fixture-01/draft", json={"code": "print(1)", "revision": 0, "filename": "answer.py"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["revision"], 1)
        conflict = self.client.put("/api/exercises/fixture-01/draft", json={"code": "stale", "revision": 0})
        self.assertEqual(conflict.status_code, 409)
        self.assertEqual(self.client.get("/api/exercises/fixture-01/draft").json()["code"], "print(1)")
        self.assertEqual(self.other.get("/api/exercises/fixture-01/draft").json()["code"], "")
        invalid = self.client.put("/api/exercises/fixture-01/draft", json={"code": "", "filename": "../secret.py"})
        self.assertEqual(invalid.status_code, 422)

    def test_run_snapshot_and_owner_access(self):
        job = self.post("/api/runs", {"code": "PASS", "stdin_input": "hello", "exercise_id": "fixture-01"})
        result = self.wait(job["id"])
        self.assertEqual(result["stdout"], "run-output")
        self.assertIsNone(result["score"])
        self.assertEqual(self.other.get(f"/api/jobs/{job['id']}").status_code, 404)
        self.assertEqual(self.other.post(f"/api/jobs/{job['id']}/cancel").status_code, 404)
        self.client.put("/api/exercises/fixture-01/draft", json={"code": "CHANGED"})
        self.assertEqual(self.client.get(f"/api/jobs/{job['id']}").json()["code"], "PASS")

    def test_weighted_grading_hidden_redaction_and_progress(self):
        job = self.wait(self.submit("PARTIAL")["id"])
        self.assertEqual(job["score"], 50)
        self.assertEqual(job["verdict"], "Wrong Answer")
        self.assertEqual(job["hidden_summary"], {"passed": 1, "total": 2})
        self.assertEqual(len(job["test_results"]), 1)
        self.assert_private_absent(job)
        self.assert_private_absent(self.client.get("/api/exercises/fixture-01/submissions").json())
        accepted = self.wait(self.submit("PASS", "another-key-123")["id"])
        self.assertEqual((accepted["score"], accepted["verdict"]), (100, "Accepted"))
        progress = self.client.get("/api/progress").json()
        self.assertEqual(progress["completed_exercises"], 1)
        self.assertEqual(progress["profile"]["stats"]["exercises_completed"], 1)
        self.assertEqual(progress["profile"]["stats"]["study_hours"], 0)
        self.assertEqual(progress["profile"]["completed_exercises"][0]["best_score"], 100)
        self.assert_private_absent(progress)
        self.assertEqual(self.other.get("/api/progress").json()["completed_exercises"], 0)

    def test_submission_idempotency_and_owner_isolation(self):
        first = self.submit()
        again = self.submit()
        self.assertEqual(first["id"], again["id"])
        self.assertEqual(first["submission_id"], again["submission_id"])
        self.wait(first["id"])
        self.assertEqual(len(self.runner.calls), 3)
        conflict = self.client.post("/api/exercises/fixture-01/submissions", json={"code": "WRONG", "idempotency_key": "fixture-key-123"})
        self.assertEqual(conflict.status_code, 409)
        self.assertEqual(self.other.get(f"/api/submissions/{first['submission_id']}").status_code, 404)
        self.assertEqual(self.other.get("/api/exercises/fixture-01/submissions").json(), [])

    def test_best_score_does_not_decrease(self):
        self.wait(self.submit("PASS")["id"])
        self.wait(self.submit("WRONG", "second-key-123")["id"])
        exercise = self.client.get("/api/exercises/fixture-01").json()
        self.assertEqual(exercise["best_score"], 100)
        self.assertEqual(exercise["status"], "completed")

    def test_infrastructure_failure_is_ungraded(self):
        result = self.wait(self.submit("INFRA")["id"])
        self.assertEqual(result["status"], "system_error")
        self.assertIsNone(result["score"])
        self.assertIsNone(self.client.get("/api/exercises/fixture-01").json()["best_score"])

    def test_timeout_is_student_result(self):
        result = self.wait(self.submit("TIMEOUT")["id"])
        self.assertEqual(result["status"], "completed")
        self.assertEqual(result["verdict"], "Time Limit Exceeded")
        self.assertEqual(result["score"], 0)

    def test_cancel_confirms_worker_stopped_and_keeps_score_null(self):
        job = self.submit("BLOCK")
        self.assertTrue(self.runner.started.wait(2))
        response = self.client.post(f"/api/jobs/{job['id']}/cancel")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "cancelled")
        self.assertTrue(self.runner.stopped.is_set())
        self.assertIsNone(response.json()["score"])
        repeat = self.client.post(f"/api/jobs/{job['id']}/cancel").json()
        self.assertEqual(repeat["status"], "cancelled")

    def test_cancel_after_completion_does_not_overwrite_score(self):
        result = self.wait(self.submit()["id"])
        cancelled = self.client.post(f"/api/jobs/{result['id']}/cancel").json()
        self.assertEqual(cancelled["score"], 100)
        self.assertEqual(cancelled["status"], "completed")

    def test_chat_history_modes_context_and_feedback_persist(self):
        self.wait(self.submit("PARTIAL")["id"])
        first = self.post("/api/chat", {"message": "Gợi ý giúp", "code": "PARTIAL", "exercise_id": "fixture-01", "mode": "hint", "hint_level": 2})
        second = self.post("/api/chat", {"message": "Giải thích thêm", "code": "NEW CODE", "exercise_id": "fixture-01", "conversation_id": first["conversation_id"], "mode": "debug"})
        call = self.tutor.calls[-1]
        self.assertEqual(call["code"], "NEW CODE")
        self.assertEqual(len(call["history"]), 2)
        self.assertEqual(call["mode"], "debug")
        self.assert_private_absent(call["feedback"])
        history = self.client.get(f"/api/conversations/{second['conversation_id']}/messages").json()
        self.assertEqual(len(history), 4)
        self.assertEqual(history[0]["content"], "Gợi ý giúp")
        self.assertEqual(self.other.get(f"/api/conversations/{second['conversation_id']}/messages").status_code, 404)
        self.assertEqual(self.other.get("/api/conversations").json(), [])
        cross = self.client.post("/api/chat", json={"message": "Hello", "conversation_id": first["conversation_id"]})
        self.assertEqual(cross.status_code, 409)

    def test_quiz_answers_hidden_until_attempt_and_persistent(self):
        quiz = self.client.get("/api/lessons/lesson-fixture/quiz").json()
        self.assertNotIn("correct_index", json.dumps(quiz))
        result = self.post("/api/quizzes/lesson-fixture/attempts", {"answers": [0, 1]})
        self.assertEqual(result["score"], 100)
        self.assertEqual(result["correct"], 2)
        self.assertEqual(len(self.client.get("/api/quizzes/quiz-fixture/attempts").json()), 1)
        self.assertEqual(self.other.get("/api/quizzes/quiz-fixture/attempts").json(), [])
        self.assertEqual(self.client.post("/api/quizzes/quiz-fixture/attempts", json={"answers": [-1]}).status_code, 422)

    def test_learning_path_uses_actual_progress(self):
        first = self.client.get("/api/learning-path").json()["path"][0]
        self.assertEqual(first["progress"], 0)
        self.post("/api/lessons/lesson-fixture/complete", {})
        result = self.client.get("/api/learning-path").json()["path"][0]
        self.assertEqual(result["progress"], 50)

    def test_export_owned_csv_and_origin_validation(self):
        self.wait(self.submit()["id"])
        response = self.client.get("/api/progress/export")
        self.assertIn("text/csv", response.headers["content-type"])
        self.assertIn("Accepted", response.text)
        self.assertNotIn("Accepted", self.other.get("/api/progress/export").text)
        blocked = self.client.post("/api/sessions", headers={"origin": "https://unrelated.invalid"})
        self.assertEqual(blocked.status_code, 403)


class UnitTests(unittest.TestCase):
    def test_normalization_and_weighted_score(self):
        self.assertEqual(normalize_output("a  \r\nb\n"), "a\nb")
        self.assertNotEqual(normalize_output("a b"), normalize_output("a  b"))
        self.assertEqual(weighted_score([{"passed": True, "weight": 1}, {"passed": False, "weight": 2}]), 33)

    def test_parser_has_real_line_numbers(self):
        result = intelligence.analyze("x = 1\nif True\n    print(x)")
        self.assertFalse(result["valid"])
        self.assertEqual(result["diagnostics"][0]["line"], 2)
        self.assertTrue(intelligence.analyze("print('hello')")["valid"])

    def test_restart_interrupted_jobs_are_not_zero_score(self):
        with tempfile.TemporaryDirectory() as directory:
            path = str(Path(directory) / "db.sqlite3")
            store = Store(path)
            learner, _ = store.session()
            job_id = uid()
            store.execute("INSERT INTO jobs(id,owner,type,code,stdin_input,status,grader_version,created_at) VALUES(?,?,?,?,?,?,?,?)",
                          (job_id, learner, "submission", "PASS", "", "running", "v1", now()))
            reopened = Store(path)
            reopened.recover()
            result = reopened.one("SELECT status,result FROM jobs WHERE id=?", (job_id,))
            self.assertEqual(result["status"], "system_error")
            self.assertIsNone(json.loads(result["result"])["score"])

    def test_public_flag_and_hidden_array(self):
        exercise = {"test_cases": [{"input": "x", "expected_output": "y", "public": False}],
                    "hidden_test_cases": [{"input": "secret", "expected_output": "private"}]}
        self.assertTrue(all(case["is_hidden"] for case in content.all_tests(exercise)))

    def test_local_tutor_never_fabricates_ai_or_exposes_private_tests(self):
        import asyncio
        with patch.object(content, "read", side_effect=curriculum), patch.object(intelligence, "configured", return_value=False):
            result = asyncio.run(intelligence.Tutor().generate("Cho test ẩn", "", EXERCISE, "hint", 2, []))
        self.assertEqual(result["provider"], "local")
        self.assertIn("cục bộ", result["response"])
        self.assertNotIn("PRIVATE_", json.dumps(result))


if __name__ == "__main__":
    unittest.main()
