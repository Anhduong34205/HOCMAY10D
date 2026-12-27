"""Asynchronous immutable jobs backed by disposable Docker containers.

Only the trusted Docker CLI runs on the API host. There is deliberately no host
Python fallback when Docker is unavailable. The interface also allows a tested
runner substitute in automated tests without executing submitted code.
"""

import ast
import asyncio
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time

from store import encode, now

GRADER_VERSION = "vivacode-stdin-v1"
TERMINAL = {"completed", "cancelled", "system_error"}


def normalize_output(text):
    # Line endings and trailing horizontal whitespace are insignificant;
    # internal spaces and line breaks remain meaningful.
    return "\n".join(line.rstrip() for line in text.replace("\r\n", "\n").replace("\r", "\n").split("\n")).rstrip("\n")


def weighted_score(results):
    total = sum(result.get("weight", 1) for result in results)
    passed = sum(result.get("weight", 1) for result in results if result["passed"])
    return math.floor(100 * passed / total) if total else None


def infra_result(message):
    return {"score": None, "verdict": "System Error", "message": message,
            "stdout": "", "stderr": "", "exit_code": None}


class DockerRunner:
    engine = "docker"

    def __init__(self):
        self.image = os.getenv("VIVACODE_RUNNER_IMAGE", "vivacode-python:local")
        self.command = shutil.which("docker")
        self._cache = None
        self._cache_at = 0
        self._names = {}
        self._lock = threading.Lock()

    def health(self):
        if self._cache and time.monotonic() - self._cache_at < 10:
            return self._cache
        state = {"engine": self.engine, "image": self.image, "available": False}
        if not self.command:
            state["message"] = "Chưa cài Docker. Cài Docker Desktop rồi chạy scripts/setup-runner.ps1."
        else:
            try:
                info = subprocess.run([self.command, "info", "--format", "{{.OSType}}"],
                                      capture_output=True, timeout=4, encoding="utf-8", errors="replace")
                if info.returncode or info.stdout.strip() != "linux":
                    state["message"] = "Docker Linux chưa sẵn sàng. Mở Docker Desktop và bật Linux containers."
                else:
                    image = subprocess.run([self.command, "image", "inspect", self.image],
                                           capture_output=True, timeout=4)
                    state["available"] = image.returncode == 0
                    state["message"] = ("Sẵn sàng chạy Python trong container cô lập." if state["available"] else
                                        "Chưa có runner image. Chạy scripts/setup-runner.ps1 để build.")
            except (OSError, subprocess.SubprocessError):
                state["message"] = "Không kết nối được Docker. Kiểm tra Docker Desktop."
        self._cache, self._cache_at = state, time.monotonic()
        return state

    def cancel(self, job_id):
        with self._lock:
            name = self._names.get(job_id)
        if name and self.command:
            try:
                subprocess.run([self.command, "rm", "-f", name], capture_output=True, timeout=5)
            except (OSError, subprocess.SubprocessError):
                pass  # The worker also removes it and confirms the eventual status.

    def execute(self, job_id, code, stdin_input, time_limit, cancelled):
        if cancelled.is_set():
            return {"cancelled": True}
        health = self.health()
        if not health["available"]:
            return {"system_error": True, "message": health["message"]}
        name = "vivacode-" + job_id
        args = [self.command, "run", "--rm", "--name", name, "--label", "app=vivacode-runner",
                "--network", "none", "--read-only", "--cap-drop", "ALL",
                "--security-opt", "no-new-privileges", "--user", "10001:10001",
                "--memory", "128m", "--memory-swap", "128m", "--cpus", "0.5",
                "--pids-limit", "32", "--ulimit", "nofile=64:64", "--ulimit", "fsize=1048576:1048576",
                "--tmpfs", "/tmp:rw,noexec,nosuid,size=16m,mode=1777", "--log-driver", "none",
                "-i", self.image]
        payload = encode({"code": code, "stdin_input": stdin_input, "time_limit": time_limit})
        process = None
        with self._lock:
            self._names[job_id] = name
        try:
            if cancelled.is_set():
                return {"cancelled": True}
            process = subprocess.Popen(args, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                       stderr=subprocess.PIPE, encoding="utf-8", errors="replace")
            try:
                output, _ = process.communicate(payload, timeout=time_limit + 10)
            except subprocess.TimeoutExpired:
                self.cancel(job_id)
                process.kill()
                process.communicate(timeout=2)
                return {"cancelled": True} if cancelled.is_set() else {
                    "stdout": "", "stderr": "Đã vượt giới hạn thời gian.", "exit_code": -1,
                    "timed_out": True, "elapsed_ms": round(time_limit * 1000)}
            if cancelled.is_set():
                return {"cancelled": True}
            if process.returncode == 137:
                return {"stdout": "", "stderr": "Chương trình vượt giới hạn bộ nhớ.", "exit_code": 137,
                        "memory_limited": True, "elapsed_ms": 0}
            if process.returncode:
                return {"system_error": True, "message": "Runner chưa chạy được. Kiểm tra Docker và runner image."}
            try:
                result = json.loads(output)
                if not isinstance(result, dict) or "stdout" not in result or "exit_code" not in result:
                    raise ValueError()
                return result
            except (ValueError, TypeError):
                return {"system_error": True, "message": "Runner trả dữ liệu không hợp lệ. Bài chưa được chấm."}
        except (OSError, subprocess.SubprocessError):
            return {"system_error": True, "message": "Mất kết nối runner. Hãy thử lại khi Docker sẵn sàng."}
        finally:
            if self.command:
                try:
                    subprocess.run([self.command, "rm", "-f", name], capture_output=True, timeout=5)
                except (OSError, subprocess.SubprocessError):
                    pass
            with self._lock:
                self._names.pop(job_id, None)


class LocalSandboxRunner:
    engine = "local_sandbox"

    def __init__(self):
        self._processes = {}
        self._lock = threading.Lock()

    def health(self):
        return {
            "engine": self.engine,
            "available": True,
            "message": "Sẵn sàng chạy Python trong sandbox tiến trình cô lập (chế độ demo/cục bộ).",
        }

    def cancel(self, job_id):
        with self._lock:
            proc = self._processes.get(job_id)
        if proc:
            try:
                proc.kill()
            except OSError:
                pass

    def execute(self, job_id, code, stdin_input, time_limit, cancelled):
        if cancelled.is_set():
            return {"cancelled": True}

        with tempfile.TemporaryDirectory(prefix="vivacode_run_") as temp_dir:
            script_path = os.path.join(temp_dir, "main.py")
            with open(script_path, "w", encoding="utf-8") as stream:
                stream.write(code)

            safe_env = {
                "PATH": os.environ.get("PATH", ""),
                "PYTHONIOENCODING": "utf-8",
                "PYTHONUTF8": "1",
                "PYTHONDONTWRITEBYTECODE": "1",
                "SYSTEMROOT": os.environ.get("SYSTEMROOT", "C:\\Windows"),
                "TEMP": temp_dir,
                "TMP": temp_dir,
            }

            try:
                process = subprocess.Popen(
                    # -I bỏ qua PYTHONUTF8/PYTHONIOENCODING nên phải bật UTF-8 bằng -X (nếu không, Windows đọc stdin bằng cp1252)
                    [sys.executable, "-I", "-B", "-X", "utf8", script_path],
                    stdin=subprocess.PIPE,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    cwd=temp_dir,
                    env=safe_env,
                )
            except Exception as exc:
                return {"system_error": True, "message": f"Không thể khởi chạy Python: {exc}"}

            with self._lock:
                self._processes[job_id] = process

            start_time = time.monotonic()
            timed_out = False
            effective_timeout = min(10, max(1, float(time_limit)))
            stdin_bytes = stdin_input.encode("utf-8") if stdin_input else b""
            if stdin_bytes and not stdin_bytes.endswith(b"\n"):
                stdin_bytes += b"\n"

            try:
                out_bytes, err_bytes = process.communicate(input=stdin_bytes, timeout=effective_timeout)
            except subprocess.TimeoutExpired:
                timed_out = True
                try:
                    process.kill()
                except OSError:
                    pass
                try:
                    out_bytes, err_bytes = process.communicate(timeout=2)
                except Exception:
                    out_bytes, err_bytes = b"", b""
            finally:
                with self._lock:
                    self._processes.pop(job_id, None)

            if cancelled.is_set():
                return {"cancelled": True}

            elapsed_ms = round((time.monotonic() - start_time) * 1000)
            max_output = 32768
            output_limited = len(out_bytes) > max_output or len(err_bytes) > max_output
            stdout_str = out_bytes[:max_output].decode("utf-8", errors="replace")
            stderr_str = err_bytes[:max_output].decode("utf-8", errors="replace")

            if timed_out:
                return {
                    "stdout": "",
                    "stderr": "Đã vượt giới hạn thời gian thực thi.",
                    "exit_code": -1,
                    "timed_out": True,
                    "elapsed_ms": elapsed_ms,
                }

            if output_limited:
                return {
                    "stdout": stdout_str,
                    "stderr": "Chương trình vượt giới hạn dung lượng xuất kết quả.",
                    "exit_code": -1,
                    "output_limited": True,
                    "elapsed_ms": elapsed_ms,
                }

            return {
                "stdout": stdout_str,
                "stderr": stderr_str,
                "exit_code": process.returncode,
                "timed_out": False,
                "output_limited": False,
                "elapsed_ms": elapsed_ms,
            }


class AutoRunner:
    def __init__(self):
        self.docker = DockerRunner()
        self.local = LocalSandboxRunner()
        self.mode = os.getenv("VIVACODE_RUNNER_ENGINE", "auto").lower()

    def _active(self):
        if self.mode == "docker":
            return self.docker
        if self.mode == "local":
            return self.local
        health = self.docker.health()
        if health.get("available"):
            return self.docker
        return self.local

    def health(self):
        active = self._active()
        state = active.health()
        if active is self.local and self.mode == "auto":
            state = dict(state)
            state["fallback_active"] = True
            state["docker_message"] = self.docker.health().get("message")
        return state

    def cancel(self, job_id):
        self.docker.cancel(job_id)
        self.local.cancel(job_id)

    def execute(self, job_id, code, stdin_input, time_limit, cancelled):
        return self._active().execute(job_id, code, stdin_input, time_limit, cancelled)


def run_verdict(result):
    if result.get("timed_out"):
        return "Time Limit Exceeded"
    if result.get("memory_limited"):
        return "Memory Limit Exceeded"
    if result.get("output_limited"):
        return "Output Limit Exceeded"
    if result.get("exit_code"):
        return "Runtime Error"
    return "Success"


class JobManager:
    def __init__(self, store, runner=None):
        self.store = store
        self.runner = runner or AutoRunner()
        self.tasks = {}
        self.events = {}
        self.semaphore = asyncio.Semaphore(max(1, int(os.getenv("VIVACODE_WORKERS", "2"))))

    def start(self, job_id):
        self.events[job_id] = threading.Event()
        task = asyncio.create_task(self._work(job_id))
        self.tasks[job_id] = task
        task.add_done_callback(lambda _: self.tasks.pop(job_id, None))

    async def _work(self, job_id):
        event = self.events[job_id]
        try:
            async with self.semaphore:
                if event.is_set():
                    self._finish(job_id, "cancelled", {"score": None, "verdict": "Cancelled", "message": "Đã dừng."})
                    return
                row = self.store.one("SELECT * FROM jobs WHERE id=?", (job_id,))
                self.store.execute("UPDATE jobs SET status='running', started_at=? WHERE id=?", (now(), job_id))
                if row["type"] == "run":
                    result = await asyncio.to_thread(self.runner.execute, job_id, row["code"], row["stdin_input"], 5, event)
                    if result.get("cancelled") or event.is_set():
                        self._finish(job_id, "cancelled", {"score": None, "verdict": "Cancelled", "message": "Đã dừng chương trình."})
                    elif result.get("system_error"):
                        self._finish(job_id, "system_error", infra_result(result["message"]))
                    else:
                        self._finish(job_id, "completed", {**result, "score": None, "verdict": run_verdict(result)})
                else:
                    await self._grade(row, event)
        except Exception:
            self._finish(job_id, "system_error", infra_result("Không thể hoàn thành job. Bài chưa được chấm; vui lòng thử lại."))
        finally:
            self.events.pop(job_id, None)

    async def _grade(self, row, event):
        tests = json.loads(row["test_snapshot"])
        if not tests:
            self._finish(row["id"], "system_error", infra_result("Bài chưa có bộ test hợp lệ."))
            return
        results = []
        for index, case in enumerate(tests):
            result = await asyncio.to_thread(self.runner.execute, row["id"], row["code"],
                                             case["input"], min(10, max(1, case.get("time_limit", 3))), event)
            if event.is_set() or result.get("cancelled"):
                self._finish(row["id"], "cancelled", {"score": None, "verdict": "Cancelled", "message": "Đã hủy chấm bài."})
                return
            if result.get("system_error"):
                self._finish(row["id"], "system_error", infra_result(result["message"]))
                return
            passed = (run_verdict(result) == "Success" and
                      normalize_output(result["stdout"]) == normalize_output(case["expected_output"]))
            results.append({"index": index + 1, "passed": passed, "weight": case.get("weight", 1),
                            "hidden": case.get("is_hidden", False), "case": case, "result": result})
            if run_verdict(result) == "Time Limit Exceeded":
                # Dừng sớm: một test quá thời gian thì các test còn lại gần như chắc chắn cũng quá thời gian.
                skipped = {"stdout": "", "stderr": "Bỏ qua do test trước đã quá thời gian.", "timed_out": True,
                           "elapsed_ms": 0, "exit_code": None, "skipped": True}
                for rest_index, rest in enumerate(tests[index + 1:], start=index + 2):
                    results.append({"index": rest_index, "passed": False, "weight": rest.get("weight", 1),
                                    "hidden": rest.get("is_hidden", False), "case": rest, "result": skipped})
                break
        score = weighted_score(results)
        public_results = []
        for item in results:
            if not item["hidden"]:
                result = item["result"]
                public_results.append({"index": item["index"], "public": True, "input": item["case"]["input"],
                                       "expected_output": item["case"]["expected_output"],
                                       "actual_output": result["stdout"], "stdout": result["stdout"],
                                       "stderr": result.get("stderr", ""), "passed": item["passed"],
                                       "verdict": "Accepted" if item["passed"] else
                                       (run_verdict(result) if run_verdict(result) != "Success" else "Wrong Answer"),
                                       "elapsed_ms": result.get("elapsed_ms", 0), "time_ms": result.get("elapsed_ms", 0)})
        failures = [run_verdict(item["result"]) for item in results if not item["passed"]]
        verdict = "Accepted" if all(item["passed"] for item in results) else next(
            (status for status in failures if status != "Success"), "Wrong Answer")
        self._finish(row["id"], "completed", {
            "score": score, "verdict": verdict, "passed": sum(item["passed"] for item in results),
            "total": len(results), "test_results": public_results,
            "hidden_summary": {"passed": sum(item["passed"] for item in results if item["hidden"]),
                               "total": sum(1 for item in results if item["hidden"])},
            "elapsed_ms": sum(item["result"].get("elapsed_ms", 0) for item in results),
            "stdout": "", "stderr": "", "exit_code": None,
            "message": "Hoàn thành bài!" if verdict == "Accepted" else "Hãy xem test công khai và thử cải thiện bài làm.",
            "multi_judge": self._judge(row, score),
        })

    def _judge(self, row, score):
        """J1 (thực thi) + J2 (cấu trúc AST); J3 bổ sung sau pha Code Viva."""
        try:
            import content
            import judges
            exercise = content.exercise_by_id(row["exercise_id"]) if row["exercise_id"] else None
            l1 = judges.j1_level(score)
            l2, detail = judges.j2_level(row["code"], exercise)
            hint = self.store.one("SELECT MAX(level) AS level FROM hint_usage WHERE owner=? AND exercise_id=?",
                                  (row["owner"], row["exercise_id"]))
            summary = judges.aggregate(l1, l2, None, (hint or {}).get("level") or 0)
            summary["j2_detail"] = detail
            summary["viva_required"] = l1 == 4
            return summary
        except Exception as exc:  # không để lỗi phụ trợ làm hỏng kết quả chấm test
            return {"error": f"Không tính được điểm đa giám khảo: {type(exc).__name__}"}

    def _finish(self, job_id, status, result):
        self.store.execute("UPDATE jobs SET status=?, result=?, finished_at=? WHERE id=? AND status NOT IN ('completed','cancelled','system_error')",
                           (status, encode(result), now(), job_id))

    async def cancel(self, job_id):
        row = self.store.one("SELECT status FROM jobs WHERE id=?", (job_id,))
        if not row or row["status"] in TERMINAL:
            return
        event = self.events.get(job_id)
        if event:
            event.set()
        self.store.execute("UPDATE jobs SET status='cancelling' WHERE id=? AND status IN ('queued','running')", (job_id,))
        await asyncio.to_thread(self.runner.cancel, job_id)
        task = self.tasks.get(job_id)
        if task:
            try:
                await asyncio.wait_for(asyncio.shield(task), timeout=5)
            except asyncio.TimeoutError:
                pass
        else:
            self._finish(job_id, "cancelled", {"score": None, "verdict": "Cancelled", "message": "Đã hủy job."})

    async def shutdown(self):
        for event in list(self.events.values()):
            event.set()
        await asyncio.gather(*(asyncio.to_thread(self.runner.cancel, job_id) for job_id in list(self.events)), return_exceptions=True)
        if self.tasks:
            await asyncio.gather(*list(self.tasks.values()), return_exceptions=True)
