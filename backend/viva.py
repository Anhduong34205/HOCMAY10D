"""Pha P4_CODE_VIVA — vấn đáp kiểm tra hiểu code sau khi nộp bài đạt (Luật L5).

Sinh 3 câu hỏi bám vào CHÍNH đoạn code sinh viên đã nộp, chấm câu trả lời theo rubric 0..4
(Giám khảo J3). Dùng Gemini khi có cấu hình; nếu không gọi được thì dùng bộ sinh/chấm tất định.
"""
import ast
import asyncio
import json
import os
import re

import intelligence

QUESTION_COUNT = 3


async def _gemini_json(system, payload, timeout=20.0):
    """Gọi Gemini và trả về JSON đã parse, hoặc None nếu không khả dụng."""
    if not intelligence.configured() or os.getenv("VIVACODE_AI_OFFLINE", "0") == "1":
        return None
    try:
        from google import genai
        from google.genai import types
    except ImportError:
        return None
    for api_key in intelligence.KEY_POOL.get_candidates():
        for model in intelligence.candidate_models():
            client = None
            try:
                client = genai.Client(api_key=api_key)
                kwargs = dict(system_instruction=system, temperature=0.2, max_output_tokens=1200,
                              response_mime_type="application/json")
                if hasattr(types, "ThinkingConfig"):
                    kwargs["thinking_config"] = types.ThinkingConfig(thinking_budget=0)
                result = await asyncio.wait_for(client.aio.models.generate_content(
                    model=model, contents=json.dumps(payload, ensure_ascii=False),
                    config=types.GenerateContentConfig(**kwargs)), timeout=timeout)
                text = (result.text or "").strip()
                text = re.sub(r"^```(?:json)?|```$", "", text).strip()
                data = json.loads(text)
                intelligence.KEY_POOL.mark_success(api_key, model)
                return data
            except json.JSONDecodeError:
                continue
            except Exception as exc:  # lỗi nhà cung cấp: thử model/key khác
                status = getattr(exc, "code", None)
                if status == 404 or "NOT_FOUND" in str(exc):
                    continue
                intelligence.KEY_POOL.mark_failure(api_key, status, str(exc))
                break
            finally:
                if client is not None:
                    try:
                        await client.aio.aclose()
                    except Exception:
                        pass
    return None


# ---------- Sinh câu hỏi ----------

def _fallback_questions(code):
    """Câu hỏi tất định dựa trên cấu trúc AST của code sinh viên."""
    questions = []
    try:
        tree = ast.parse(code)
    except SyntaxError:
        tree = None
    lines = code.splitlines()

    def line_of(node):
        return lines[node.lineno - 1].strip() if 0 < node.lineno <= len(lines) else ""

    if tree:
        loops = [n for n in ast.walk(tree) if isinstance(n, (ast.For, ast.While))]
        assigns = [n for n in tree.body if isinstance(n, ast.Assign) and isinstance(n.value, ast.Constant)]
        funcs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)]
        ifs = [n for n in ast.walk(tree) if isinstance(n, ast.If)]
        if loops:
            questions.append({"question": f"Ở dòng {loops[0].lineno} (`{line_of(loops[0])}`), vòng lặp chạy bao nhiêu lần và nhận những giá trị nào? Vì sao bạn chọn cận như vậy?",
                              "focus": "vòng lặp và phạm vi lặp"})
        if assigns:
            questions.append({"question": f"Vì sao ở dòng {assigns[0].lineno} (`{line_of(assigns[0])}`) bạn khởi tạo giá trị đó? Nếu đổi sang giá trị khác thì kết quả thay đổi thế nào?",
                              "focus": "giá trị khởi tạo"})
        if funcs:
            questions.append({"question": f"Hàm `{funcs[0].name}` nhận vào gì và trả về gì? Vì sao bạn tách phần này thành hàm riêng?",
                              "focus": "hàm và giá trị trả về"})
        if ifs:
            questions.append({"question": f"Điều kiện ở dòng {ifs[0].lineno} (`{line_of(ifs[0])}`) xử lý trường hợp nào? Cho một ví dụ đầu vào đi vào nhánh này.",
                              "focus": "điều kiện rẽ nhánh"})
    questions.append({"question": "Với đầu vào nhỏ nhất/đặc biệt nhất của đề (ca biên), chương trình của bạn chạy thế nào và in ra gì? Hãy giải thích từng bước.",
                      "focus": "ca biên"})
    questions.append({"question": "Độ phức tạp thời gian của chương trình là bao nhiêu? Giải thích dựa trên các vòng lặp trong code của bạn.",
                      "focus": "độ phức tạp"})
    generic = [
        {"question": "Hãy giải thích từng dòng chính trong chương trình của bạn: dòng đó làm gì và vì sao cần nó?", "focus": "đọc hiểu code"},
        {"question": "Nếu đầu vào có định dạng khác một chút (ví dụ thêm khoảng trắng hoặc dòng trống), chương trình của bạn có còn đúng không? Vì sao?", "focus": "định dạng dữ liệu vào"},
    ]
    for item in generic:
        if len(questions) >= QUESTION_COUNT:
            break
        questions.append(item)
    return questions[:QUESTION_COUNT]


async def generate_questions(code, exercise):
    system = (
        "Bạn là giám khảo vấn đáp (Code Viva) môn lập trình Python cho sinh viên năm nhất Việt Nam. "
        f"Hãy đặt đúng {QUESTION_COUNT} câu hỏi ngắn, bằng tiếng Việt, kiểm tra sinh viên có THỰC SỰ hiểu đoạn code họ vừa nộp hay không. "
        "Mỗi câu phải bám vào một dòng/biến/cấu trúc CỤ THỂ trong code (nêu số dòng hoặc trích đoạn ngắn), "
        "ưu tiên: lý do chọn giá trị khởi tạo/cận vòng lặp, chạy tay với một đầu vào nhỏ, ca biên, điều gì xảy ra nếu sửa một dòng. "
        "Không hỏi lý thuyết chung chung, không hỏi câu trả lời có/không. "
        'Trả về JSON: {"questions": [{"question": "...", "focus": "...", "expected_points": ["ý chính 1", "ý chính 2"]}]}'
    )
    payload = {"exercise": {"title": exercise.get("title"), "description": exercise.get("description")},
               "student_code_numbered": "\n".join(f"{i + 1}: {line}" for i, line in enumerate(code.splitlines()))}
    data = await _gemini_json(system, payload)
    items = (data or {}).get("questions") if isinstance(data, dict) else None
    if isinstance(items, list):
        cleaned = [{"question": str(q.get("question", "")).strip(), "focus": str(q.get("focus", "")).strip(),
                    "expected_points": [str(p) for p in q.get("expected_points", [])][:4]}
                   for q in items if isinstance(q, dict) and str(q.get("question", "")).strip()]
        if len(cleaned) >= QUESTION_COUNT:
            return cleaned[:QUESTION_COUNT], "gemini"
    return _fallback_questions(code), "local"


# ---------- Chấm câu trả lời (Giám khảo J3) ----------

def _fallback_grade(questions, answers, code):
    """Chấm tất định: độ dài, có nhắc tới định danh/giá trị trong code, có lập luận."""
    identifiers = set(re.findall(r"[A-Za-z_][A-Za-z_0-9]*", code)) - {"print", "input", "int", "for", "in", "range", "if", "else", "return", "def"}
    results = []
    for q, a in zip(questions, answers):
        text = (a or "").strip()
        words = len(text.split())
        mentions = sum(1 for ident in identifiers if re.search(rf"\b{re.escape(ident)}\b", text))
        reasoning = bool(re.search(r"vì|bởi|nên|do đó|nếu|thì|để", text.lower()))
        level = 0
        if words >= 3:
            level = 1
        if words >= 8 and (mentions or re.search(r"\d", text)):
            level = 2
        if words >= 12 and mentions and reasoning:
            level = 3
        if words >= 25 and mentions >= 2 and reasoning:
            level = 4
        results.append({"level": level, "feedback": "Chấm tự động (ngoại tuyến) theo mức độ giải thích có lập luận và bám vào code."})
    return results


async def grade_answers(questions, answers, code, exercise):
    system = (
        "Bạn là giám khảo vấn đáp Code Viva. Chấm từng câu trả lời của sinh viên theo rubric 0..4: "
        "0 = bỏ trống/không liên quan; 1 = mơ hồ, sai bản chất; 2 = đúng một phần, thiếu lý do; "
        "3 = đúng và có giải thích; 4 = đúng, giải thích rõ ràng bám vào code, nêu được ca biên/hệ quả. "
        "Đối chiếu với đoạn code thật của sinh viên. Phản hồi ngắn (1–2 câu) bằng tiếng Việt, mang tính xây dựng, không đưa lời giải mới. "
        'Trả về JSON: {"results": [{"level": 0, "feedback": "..."}]} theo đúng thứ tự câu hỏi.'
    )
    payload = {"exercise": exercise.get("title"), "student_code": code,
               "qa": [{"question": q["question"], "expected_points": q.get("expected_points", []), "answer": a}
                      for q, a in zip(questions, answers)]}
    data = await _gemini_json(system, payload)
    items = (data or {}).get("results") if isinstance(data, dict) else None
    if isinstance(items, list) and len(items) == len(questions):
        out = []
        for item, answer in zip(items, answers):
            level = max(0, min(4, int(item.get("level", 0)))) if isinstance(item, dict) else 0
            if not (answer or "").strip():
                level = 0
            out.append({"level": level, "feedback": str(item.get("feedback", "")) if isinstance(item, dict) else ""})
        return out, "gemini"
    return _fallback_grade(questions, answers, code), "local"


def j3_level(results):
    if not results:
        return 0
    return round(sum(r["level"] for r in results) / len(results))
