import difflib
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

qb = Path("data/benchmarks/quixbugs")
correct_dir = qb / "correct_python_programs"
buggy_dir = qb / "python_programs"
test_dir = qb / "json_testcases"

algorithms = sorted([f.stem for f in correct_dir.glob("*.py")])
print(f"Tổng số thuật toán QuixBugs: {len(algorithms)}")

for algo in algorithms:
    c_file = correct_dir / f"{algo}.py"
    b_file = buggy_dir / f"{algo}.py"
    t_file = test_dir / f"{algo}.json"
    if c_file.exists() and b_file.exists():
        c_lines = c_file.read_text(encoding="utf-8").splitlines()
        b_lines = b_file.read_text(encoding="utf-8").splitlines()
        diff = [d for d in difflib.unified_diff(b_lines, c_lines, lineterm="")
                if d.startswith(("+", "-")) and not d.startswith(("+++", "---"))]
        test_count = len(t_file.read_text(encoding="utf-8").strip().splitlines()) if t_file.exists() else 0
        print(f"[{algo}] - {test_count} tests")
        for d in diff[:4]:
            print(f"   {d}")
