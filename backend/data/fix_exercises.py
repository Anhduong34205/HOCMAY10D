"""Fix exercises.json:
1. Remove input() prompts (e.g., input("Nhập...") -> input())
2. Fix hint level 3 if it contains long complete Python code (> 300 chars, many lines)
3. Normalize expected_output trailing whitespace with line.rstrip()
"""
import json
import re
from pathlib import Path

DATA = Path(__file__).parent
exercises_path = DATA / "exercises.json"

with exercises_path.open(encoding="utf-8") as f:
    exercises = json.load(f)

input_prompts_fixed = 0
hint3_condensed = 0
output_normalized = 0

# Regex to match input() calls with a non-empty string prompt
INPUT_PROMPT_RE = re.compile(r'input\s*\(\s*(["\'])(?:Nhập|Mời|Hãy nhập|Điền)[^"\']*\1\s*\)')

def fix_input_prompts(code: str) -> tuple[str, int]:
    """Replace input("Nhập...") with input(). Returns (new_code, count_fixed)."""
    count = 0
    def replacer(m):
        nonlocal count
        count += 1
        return "input()"
    new_code = INPUT_PROMPT_RE.sub(replacer, code)
    # Also handle generic prompts like input("Enter ...") or input('...')
    # More general: any input(  "non-empty"  ) pattern
    generic_re = re.compile(r'input\s*\(\s*(["\'])[^"\']+\1\s*\)')
    def replacer2(m):
        nonlocal count
        count += 1
        return "input()"
    new_code2 = generic_re.sub(replacer2, new_code)
    return new_code2, count

def is_hint3_problematic(hint: str) -> bool:
    """Return True if hint level 3 looks like a complete Python solution."""
    if len(hint) <= 300:
        return False
    lines = [l for l in hint.split("\n") if l.strip()]
    code_lines = [l for l in lines if any(
        kw in l for kw in ["def ", "for ", "while ", "if ", "return ", "print(", "input(", "    "]
    )]
    return len(code_lines) > 5

def condense_hint3(hint: str, exercise_id: str) -> str:
    """Replace long hint level 3 code with a concise pseudocode/step hint."""
    # Extract the general meaning/steps without revealing the answer
    lines = hint.strip().split("\n")
    # Take only first 2-3 meaningful lines of guidance
    guidance = []
    for line in lines:
        stripped = line.strip()
        if stripped and not stripped.startswith("#") and len(stripped) > 10:
            guidance.append(stripped)
        if len(guidance) >= 2:
            break
    if guidance:
        return "; ".join(guidance[:2]) + "."
    return hint[:200].rstrip() + "..."


for ex in exercises:
    ex_id = ex.get("id", "?")

    # 1. Fix input() prompts in starter_code
    starter = ex.get("starter_code", "")
    fixed_starter, count = fix_input_prompts(starter)
    if count > 0:
        ex["starter_code"] = fixed_starter
        input_prompts_fixed += count
        print(f"[input prompt] {ex_id}: fixed {count} occurrence(s)")

    # Also fix reference_solution just in case
    ref = ex.get("reference_solution", "")
    fixed_ref, count_ref = fix_input_prompts(ref)
    if count_ref > 0:
        ex["reference_solution"] = fixed_ref
        print(f"[input prompt ref] {ex_id}: fixed {count_ref} in reference_solution")

    # 2. Fix hint level 3 (index 2) if it looks like a full solution
    hints = ex.get("hints", [])
    if len(hints) >= 3:
        h3 = hints[2]
        if is_hint3_problematic(h3):
            condensed = condense_hint3(h3, ex_id)
            hints[2] = condensed
            hint3_condensed += 1
            print(f"[hint3] {ex_id}: condensed from {len(h3)} chars to {len(condensed)} chars")

    # 3. Normalize expected_output trailing whitespace
    for case in ex.get("test_cases", []):
        raw = case.get("expected_output", "")
        normalized_lines = [line.rstrip() for line in raw.split("\n")]
        normalized = "\n".join(normalized_lines)
        if normalized != raw:
            case["expected_output"] = normalized
            output_normalized += 1

print()
print("=" * 50)
print(f"input() prompts fixed:    {input_prompts_fixed}")
print(f"hint level 3 condensed:   {hint3_condensed}")
print(f"expected_output cleaned:  {output_normalized}")
print("=" * 50)

with exercises_path.open("w", encoding="utf-8") as f:
    json.dump(exercises, f, ensure_ascii=False, indent=2)

print(f"\nSaved updated exercises.json ({len(exercises)} exercises).")
