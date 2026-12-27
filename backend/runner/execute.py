"""Trusted harness run ONLY inside the restricted disposable container.

Untrusted code gets a separate process, minimal environment and bounded output.
The API host never imports, evaluates or executes the submitted program.
"""

import json
import os
import signal
import subprocess
import sys
import threading
import time

MAX_OUTPUT = 32768


def main():
    request = json.load(sys.stdin)
    code_path = "/tmp/main.py"
    with open(code_path, "w", encoding="utf-8") as stream:
        stream.write(request["code"])
    process = subprocess.Popen(
        [sys.executable, "-I", "-B", code_path], stdin=subprocess.PIPE,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd="/tmp", start_new_session=True,
        env={"PATH": "/usr/local/bin:/usr/bin:/bin", "PYTHONIOENCODING": "utf-8", "LANG": "C.UTF-8"},
    )
    outputs = {"stdout": bytearray(), "stderr": bytearray()}
    output_limit = threading.Event()

    def kill():
        try:
            os.killpg(process.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass

    def read_stream(name, stream):
        while True:
            chunk = stream.read(4096)
            if not chunk:
                break
            available = MAX_OUTPUT - len(outputs[name])
            outputs[name].extend(chunk[:max(0, available)])
            if len(chunk) > available:
                output_limit.set()
                kill()
                break

    readers = [threading.Thread(target=read_stream, args=(name, stream), daemon=True)
               for name, stream in (("stdout", process.stdout), ("stderr", process.stderr))]
    for reader in readers:
        reader.start()

    def write_input():
        try:
            process.stdin.write(request.get("stdin_input", "").encode("utf-8"))
            process.stdin.close()
        except (BrokenPipeError, OSError):
            pass

    threading.Thread(target=write_input, daemon=True).start()
    start = time.monotonic()
    timed_out = False
    try:
        process.wait(timeout=min(10, max(1, float(request.get("time_limit", 3)))))
    except subprocess.TimeoutExpired:
        timed_out = True
        kill()
        process.wait(timeout=2)
    for reader in readers:
        reader.join(timeout=1)
    # Kill any descendants which deliberately survived their parent.
    kill()
    print(json.dumps({"stdout": outputs["stdout"].decode("utf-8", "replace"),
                      "stderr": outputs["stderr"].decode("utf-8", "replace"),
                      "exit_code": process.returncode, "timed_out": timed_out,
                      "output_limited": output_limit.is_set(),
                      "elapsed_ms": round((time.monotonic() - start) * 1000)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
