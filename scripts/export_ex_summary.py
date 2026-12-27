import json
import sys

sys.stdout.reconfigure(encoding="utf-8")

with open("backend/data/exercises.json", encoding="utf-8") as f:
    exercises = json.load(f)

for ex in exercises:
    public_tests = [t for t in ex.get("test_cases", []) if t.get("public") or not t.get("is_hidden")]
    print(f"=== {ex['id']} | [{ex['difficulty']}] {ex['title']} ({ex['topic']}) ===")
    print("Mô tả:", ex.get("description", "").strip())
    print("Test công khai:", public_tests[:2])
    print()

