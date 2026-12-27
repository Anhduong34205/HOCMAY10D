import json
import sys

sys.stdout.reconfigure(encoding="utf-8")

with open("backend/data/exercises.json", encoding="utf-8") as f:
    exercises = json.load(f)

print(f"Tổng số bài tập: {len(exercises)}")
difficulties = {}
for ex in exercises:
    d = ex["difficulty"]
    difficulties[d] = difficulties.get(d, 0) + 1
    has_in = bool(ex.get("input_format"))
    has_out = bool(ex.get("output_format"))
    has_cons = bool(ex.get("constraints"))
    has_examples = bool(ex.get("examples"))
    print(f"[{ex['id']}] ({ex['difficulty']}) {ex['title']} | in_fmt:{has_in} out_fmt:{has_out} cons:{has_cons} examples:{has_examples}")

print("Phân bố độ khó:", difficulties)

