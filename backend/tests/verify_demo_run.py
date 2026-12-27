import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.stdout.reconfigure(encoding="utf-8")

from fastapi.testclient import TestClient
from main import app

with TestClient(app) as client:
    h = client.get("/api/health").json()
    print("Health runner:", h["runner"])

    # Test 1: Run code
    run_code = "name = input()\nprint('Xin chao ' + name)"
    r1 = client.post("/api/runs", json={"code": run_code, "stdin_input": "Manh"})
    job_id = r1.json()["id"]
    for _ in range(50):
        time.sleep(0.1)
        j = client.get(f"/api/jobs/{job_id}").json()
        if j["status"] in ("completed", "system_error", "cancelled"):
            break
    print("Run status:", j["status"], "| stdout:", repr(j.get("stdout")), "| verdict:", j.get("verdict"))
    assert j["status"] == "completed"
    assert "Xin chao Manh" in j.get("stdout", "")

    # Test 2: Submit code (ex-py-001: In day so tu 1 den N)
    code_ex1 = "n = int(input())\nprint(*range(1, n + 1))"
    r2 = client.post("/api/exercises/ex-py-001/submissions", json={"code": code_ex1})
    sub_job_id = r2.json()["id"]
    for _ in range(60):
        time.sleep(0.1)
        sub = client.get(f"/api/jobs/{sub_job_id}").json()
        if sub["status"] in ("completed", "system_error", "cancelled"):
            break
    print("Submit status:", sub["status"], "| score:", sub.get("score"), "| verdict:", sub.get("verdict"),
          "| passed:", sub.get("passed"), "/", sub.get("total"))
    assert sub["status"] == "completed"
    assert sub.get("score") == 100
    assert sub.get("verdict") == "Accepted"
    assert sub.get("passed") == sub.get("total")

    # Test 3: Stop / Cancel running code
    infinite_code = "while True:\n    pass"
    r3 = client.post("/api/runs", json={"code": infinite_code})
    inf_job_id = r3.json()["id"]
    time.sleep(0.1)
    r_cancel = client.post(f"/api/jobs/{inf_job_id}/cancel")
    print("Cancel requested:", r_cancel.status_code)
    for _ in range(30):
        time.sleep(0.1)
        j_inf = client.get(f"/api/jobs/{inf_job_id}").json()
        if j_inf["status"] in ("completed", "cancelled", "system_error"):
            break
    print("Cancel status:", j_inf["status"], "| verdict:", j_inf.get("verdict"))
    assert j_inf["status"] == "cancelled"

    print("\n=== ALL MANDATORY DEMO RUNNER TESTS PASSED! ===")
