"""Opt-in live smoke checks. Never executes learner code on the API host.

From backend/: python tests/smoke_runtime.py --runner --provider
Flags are independent. No flags only check public API and format/analyze.
Provider check makes one real Gemini request using backend/.env.
"""
import argparse
import json
import sys
import tempfile
import threading
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from fastapi.testclient import TestClient

from main import create_app
from execution import DockerRunner


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--runner", action="store_true")
    parser.add_argument("--provider", action="store_true")
    options = parser.parse_args()
    with tempfile.TemporaryDirectory() as directory:
        app = create_app(str(Path(directory) / "smoke.sqlite3"))
        with TestClient(app) as client:
            client.post("/api/sessions").raise_for_status()
            exercises = client.get("/api/exercises").json()
            assert len(exercises) >= 24
            exercise = client.get("/api/exercises/" + exercises[0]["id"]).json()
            assert "reference_solution" not in exercise
            assert len(exercise["test_cases"]) == exercise["public_test_count"]
            progress = client.get("/api/progress").json()
            assert progress["profile"]["stats"]["exercises_completed"] == 0
            path = client.get("/api/learning-path").json()
            assert path["path"] and all(chapter["progress"] == 0 for chapter in path["path"])
            analysis = client.post("/api/code/analyze", json={"code": "if True\n    print(1)"}).json()
            assert not analysis["valid"]
            formatted = client.post("/api/code/format", json={"code": "# Keep this comment\nx= [1,2,3]\n"}).json()
            assert "# Keep this comment" in formatted["formatted_code"]
            print(json.dumps({"api": "ok", "exercises": len(exercises), "chapters": len(path["path"]),
                              "formatter": formatted["formatter"]}))
            if options.provider:
                response = client.post("/api/chat", json={"message": "Giải thích ngắn cách range(3) hoạt động.",
                                                          "code": "", "exercise_id": exercises[0]["id"], "mode": "explain"})
                response.raise_for_status()
                answer = response.json()
                print(json.dumps({"provider": answer["provider"], "response_nonempty": bool(answer["response"]),
                                  "source_count": len(answer["sources"]), "status": answer.get("provider_status"),
                                  "error_type": getattr(app.state.tutor, "last_error_type", None)}, ensure_ascii=True))
            if options.runner:
                runner = DockerRunner()
                health = runner.health()
                print(json.dumps({"runner": health}, ensure_ascii=True))
                if not health["available"]:
                    return 2
                event = threading.Event()
                cases = [("smoke-stdin", "n = int(input())\nprint(n * 2)", "4", "8\n", None),
                         ("smoke-error", "print(1/0)", "", "", "Runtime Error"),
                         ("smoke-timeout", "while True: pass", "", "", "timed_out"),
                         ("smoke-output", "while True: print('x' * 4096)", "", None, "output_limited")]
                from execution import run_verdict
                for suffix, code, stdin, expected, error in cases:
                    result = runner.execute(suffix, code, stdin, 2, event)
                    assert not result.get("system_error"), result.get("message")
                    if expected is not None:
                        assert result["stdout"] == expected, suffix
                    if error == "Runtime Error":
                        assert run_verdict(result) == error
                    elif error:
                        assert result.get(error), suffix
                    print(json.dumps({"case": suffix, "verdict": run_verdict(result), "elapsed_ms": result.get("elapsed_ms")}))
                cancel_event = threading.Event()
                result_box = []
                worker = threading.Thread(target=lambda: result_box.append(runner.execute("smoke-cancel", "while True: pass", "", 10, cancel_event)))
                worker.start()
                cancel_event.wait(.5)
                cancel_event.set()
                runner.cancel("smoke-cancel")
                worker.join(timeout=15)
                assert not worker.is_alive() and result_box[0].get("cancelled")
                print(json.dumps({"case": "smoke-cancel", "status": "cancelled"}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
