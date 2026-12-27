"""Hội đồng 3 giám khảo (README Mục 9) — phần tất định.

J1 Execution: tỷ lệ điểm test có trọng số -> Level 0..4.
J2 AST Structure: cấu trúc mã nguồn đúng yêu cầu chương + độ phức tạp hợp lý -> Level 0..4.
J3 Viva: chấm câu trả lời vấn đáp (được tính ở viva.py) -> Level 0..4.
Tổng hợp theo công thức 9.2, kèm khoảng tin cậy CI và cờ COMPREHENSION_GAP_FLAG.
"""
import ast

# Hệ số tự lực C_hint(H) theo cấp gợi ý cao nhất đã dùng (README bảng H0..H3).
C_HINT = {0: 1.00, 1: 0.85, 2: 0.65, 3: 0.35}


def c_hint(max_hint_level):
    return C_HINT.get(max(0, min(3, int(max_hint_level or 0))), 1.0)


def j1_level(score):
    """Điểm test 0..100 -> mức 0..4."""
    if score is None:
        return 0
    if score >= 100:
        return 4
    if score >= 75:
        return 3
    if score >= 50:
        return 2
    if score > 0:
        return 1
    return 0


def _loop_depth(node, depth=0):
    best = depth
    for child in ast.iter_child_nodes(node):
        nxt = depth + 1 if isinstance(child, (ast.For, ast.While, ast.AsyncFor)) else depth
        best = max(best, _loop_depth(child, nxt))
    return best


# Yêu cầu cấu trúc theo chương: (mô tả, hàm kiểm tra cây AST)
def _has(tree, kinds):
    return any(isinstance(n, kinds) for n in ast.walk(tree))


def _recursive(tree):
    for fn in ast.walk(tree):
        if isinstance(fn, ast.FunctionDef):
            if any(isinstance(c, ast.Call) and isinstance(c.func, ast.Name) and c.func.id == fn.name for c in ast.walk(fn)):
                return True
    return False


CHAPTER_REQUIREMENTS = {
    "ch-02": ("dùng câu lệnh điều khiển (if/for/while)", lambda t: _has(t, (ast.If, ast.For, ast.While))),
    "ch-03": ("tự định nghĩa hàm bằng def", lambda t: _has(t, ast.FunctionDef)),
    "ch-04": ("dùng cấu trúc dữ liệu list/dict/set/tuple",
              lambda t: _has(t, (ast.List, ast.Dict, ast.Set, ast.Tuple, ast.ListComp, ast.DictComp, ast.SetComp))
              or any(isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in {"list", "dict", "set", "tuple", "sorted"}
                     for n in ast.walk(t))),
    "ch-05": ("xử lý dữ liệu/ngoại lệ (try/except, json, csv hoặc đọc nhiều dòng)",
              lambda t: _has(t, ast.Try) or any(isinstance(n, (ast.Import, ast.ImportFrom)) for n in ast.walk(t))
              or any(isinstance(n, (ast.For, ast.While)) for n in ast.walk(t))),
    "ch-06": ("định nghĩa class", lambda t: _has(t, ast.ClassDef)),
}


def j2_level(code, exercise=None):
    """Giám khảo cấu trúc (tất định). Trả về (level, chi tiết)."""
    try:
        tree = ast.parse(code or "")
    except (SyntaxError, ValueError, RecursionError):
        return 0, {"checks": [{"name": "Cú pháp hợp lệ", "ok": False}], "note": "Mã nguồn có lỗi cú pháp."}

    exercise = exercise or {}
    checks = [{"name": "Cú pháp hợp lệ", "ok": True}]
    level = 4

    requirement = CHAPTER_REQUIREMENTS.get(exercise.get("chapter_id", ""))
    if requirement:
        ok = bool(requirement[1](tree))
        checks.append({"name": f"Đúng yêu cầu cấu trúc của chương: {requirement[0]}", "ok": ok})
        if not ok:
            level -= 2
    # Chỉ bắt buộc đệ quy khi bài được gắn tag recursion/đệ quy (không suy từ mô tả: Fibonacci vẫn có thể làm bằng vòng lặp).
    if {"recursion", "đệ quy"} & {tag.lower() for tag in exercise.get("tags", [])}:
        ok = _recursive(tree)
        checks.append({"name": "Có lời gọi đệ quy", "ok": ok})
        if not ok:
            level -= 1

    branches = sum(1 for n in ast.walk(tree) if isinstance(n, (ast.If, ast.For, ast.While, ast.ExceptHandler, ast.IfExp, ast.comprehension)))
    branches += sum(max(0, len(n.values) - 1) for n in ast.walk(tree) if isinstance(n, ast.BoolOp))
    mccabe = 1 + branches
    ok = mccabe <= 10
    checks.append({"name": f"Độ phức tạp McCabe M = {mccabe} (ngưỡng ≤ 10)", "ok": ok})
    if not ok:
        level -= 1

    depth = _loop_depth(tree)
    ok = depth <= 2
    checks.append({"name": f"Độ sâu vòng lặp d_loop = {depth} (ngưỡng ≤ 2)", "ok": ok})
    if not ok:
        level -= 1

    no_prompt = not any(isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "input" and n.args
                        for n in ast.walk(tree))
    checks.append({"name": "input() không kèm lời nhắc (đúng định dạng chấm)", "ok": no_prompt})
    if not no_prompt:
        level -= 1

    return max(0, level), {"checks": checks, "mccabe": mccabe, "loop_depth": depth}


def aggregate(l1, l2, l3, max_hint_level=0):
    """Công thức 9.2: điểm tổng hợp thang 10, CI, cờ chênh lệch thực hành – hiểu bài."""
    ch = c_hint(max_hint_level)
    levels = [l1, l2] + ([l3] if l3 is not None else [])
    if l3 is None:  # chưa vấn đáp: tạm tính với J3 chưa có, không kết luận
        total = None
    else:
        total = round((0.50 * l1 / 4 + 0.25 * l2 / 4 + 0.25 * l3 / 4) * ch * 10.0, 2)
    gap = l3 is not None and l1 == 4 and l3 <= 1
    return {
        "levels": {"j1_execution": l1, "j2_structure": l2, "j3_viva": l3},
        "c_hint": ch,
        "max_hint_level": max_hint_level,
        "total_score_10": total,
        "ci_low": round(min(levels) / 4 * 10.0, 2),
        "ci_high": round(max(levels) / 4 * 10.0, 2),
        "comprehension_gap_flag": gap,
        "needs_teacher_review": gap,
    }
