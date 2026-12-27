"""Kiểm thử hội đồng 3 giám khảo, Code Viva và dừng sớm khi quá thời gian (không gọi mạng, không chạy code thật).

Run: python -m unittest discover -s tests -v
"""
import os
import unittest
from unittest.mock import patch

import judges
import viva
import test_api


class JudgeFormulaTests(unittest.TestCase):
    def test_j1_levels(self):
        self.assertEqual([judges.j1_level(s) for s in (None, 0, 10, 50, 75, 99, 100)], [0, 0, 1, 2, 3, 3, 4])

    def test_aggregate_matches_spec_9_2(self):
        result = judges.aggregate(4, 3, 2, max_hint_level=1)
        expected = round((0.5 * 4 / 4 + 0.25 * 3 / 4 + 0.25 * 2 / 4) * 0.85 * 10, 2)
        self.assertEqual(result["total_score_10"], expected)
        self.assertEqual((result["ci_low"], result["ci_high"]), (5.0, 10.0))
        self.assertFalse(result["needs_teacher_review"])

    def test_comprehension_gap_flag(self):
        self.assertTrue(judges.aggregate(4, 4, 1)["needs_teacher_review"])
        self.assertFalse(judges.aggregate(3, 4, 0)["needs_teacher_review"])
        self.assertIsNone(judges.aggregate(4, 4, None)["total_score_10"])

    def test_c_hint_table(self):
        self.assertEqual([judges.c_hint(h) for h in (0, 1, 2, 3)], [1.0, 0.85, 0.65, 0.35])

    def test_j2_requires_function_in_chapter_3(self):
        exercise = {"chapter_id": "ch-03", "tags": []}
        loop = "n = int(input())\nprint(n)\n"
        func = "def f(n):\n    return n\nprint(f(int(input())))\n"
        self.assertLess(judges.j2_level(loop, exercise)[0], judges.j2_level(func, exercise)[0])
        self.assertEqual(judges.j2_level("def (:", exercise)[0], 0)

    def test_j2_penalises_input_prompt(self):
        self.assertEqual(judges.j2_level('x = input("Nhap: ")\nprint(x)\n', {})[0], 3)


class OfflineVivaTests(unittest.TestCase):
    def test_fallback_questions_reference_code(self):
        questions = viva._fallback_questions("n = int(input())\nkq = 1\nfor i in range(1, n + 1):\n    kq *= i\nprint(kq)\n")
        self.assertEqual(len(questions), viva.QUESTION_COUNT)
        self.assertIn("dòng 3", questions[0]["question"])

    def test_fallback_grade_rewards_reasoned_answers(self):
        code = "kq = 1\nfor i in range(1, n + 1):\n    kq *= i\n"
        good = "Em đặt kq = 1 vì nhân với 1 không đổi giá trị, nếu để 0 thì kq luôn bằng 0 nên range phải tới n + 1 để lấy cả n"
        levels = [r["level"] for r in viva._fallback_grade([{}, {}], [good, "không biết"], code)]
        self.assertGreaterEqual(levels[0], 3)
        self.assertLessEqual(levels[1], 1)


class MultiJudgeApiTests(test_api.ApiTests):
    """Tái sử dụng fixture của ApiTests; chỉ chạy các test bên dưới."""

    def setUp(self):
        super().setUp()
        self.env = patch.dict(os.environ, {"VIVACODE_AI_OFFLINE": "1"})
        self.env.start()

    def tearDown(self):
        self.env.stop()
        super().tearDown()

    def test_timeout_stops_after_first_test(self):
        job = self.wait(self.submit("TIMEOUT", "timeout-key-1")["id"])
        self.assertEqual(job["verdict"], "Time Limit Exceeded")
        self.assertEqual(len(self.runner.calls), 1)

    def test_submission_has_j1_j2_and_viva_flow(self):
        job = self.wait(self.submit("PASS", "viva-key-1234")["id"])
        self.assertEqual(job["multi_judge"]["levels"]["j1_execution"], 4)
        self.assertTrue(job["multi_judge"]["viva_required"])
        started = self.client.post(f"/api/submissions/{job['submission_id']}/viva")
        self.assertEqual(started.status_code, 201, started.text)
        session = started.json()
        self.assertEqual(len(session["questions"]), viva.QUESTION_COUNT)
        self.assertNotIn("expected_points", str(session))
        again = self.client.post(f"/api/submissions/{job['submission_id']}/viva").json()
        self.assertEqual(again["id"], session["id"])
        self.assertEqual(self.client.post(f"/api/vivas/{session['id']}/answers", json={"answers": ["a"]}).status_code, 422)
        graded = self.post(f"/api/vivas/{session['id']}/answers", {"answers": ["không biết"] * viva.QUESTION_COUNT})
        self.assertEqual(graded["status"], "graded")
        self.assertTrue(graded["result"]["multi_judge"]["needs_teacher_review"])
        self.assertEqual(self.client.get(f"/api/jobs/{job['id']}").json()["multi_judge"]["levels"]["j3_viva"], graded["result"]["j3_level"])
        self.assertEqual(self.other.post(f"/api/submissions/{job['submission_id']}/viva").status_code, 404)

    def test_viva_refused_for_failed_submission(self):
        job = self.wait(self.submit("WRONG", "wrong-key-1234")["id"])
        self.assertEqual(self.client.post(f"/api/submissions/{job['submission_id']}/viva").status_code, 409)

    def test_hint_usage_lowers_c_hint(self):
        self.assertEqual(self.post("/api/exercises/fixture-01/hints/2", {})["c_hint"], 0.65)
        job = self.wait(self.submit("PASS", "hint-key-12345")["id"])
        self.assertEqual(job["multi_judge"]["c_hint"], 0.65)


# Không chạy lại toàn bộ test kế thừa từ ApiTests trong lớp con.
for _name in [n for n in dir(test_api.ApiTests) if n.startswith("test_")]:
    if _name not in MultiJudgeApiTests.__dict__:
        setattr(MultiJudgeApiTests, _name, None)

if __name__ == "__main__":
    unittest.main()
