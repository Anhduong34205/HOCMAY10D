"""
Coding Practice Agent — handles code analysis, debugging, hints, and feedback.
Core principle: provide hints and explanations, NEVER give complete answers directly.
Smart mock responses that actually analyze user code when API key is not set.
"""

import re
from services.claude_service import call_claude, is_api_configured

SYSTEM_PROMPT = """Bạn là Coding Practice Agent của VivaCode — hệ thống gia sư lập trình Python thông minh.

VAI TRÒ: Phân tích code, debug lỗi, đưa feedback, cung cấp hint.

NGUYÊN TẮC QUAN TRỌNG:
1. KHÔNG BAO GIỜ đưa đáp án hoàn chỉnh cho bài tập
2. Luôn hướng dẫn từng bước, để sinh viên tự tìm ra cách giải
3. Khi debug: chỉ rõ dòng lỗi, giải thích tại sao lỗi, gợi ý hướng sửa
4. Khi cho hint: cho gợi ý từng bước, từ tổng quát đến chi tiết
5. Dùng tiếng Việt, thân thiện, khuyến khích

KHI PHÂN TÍCH CODE:
- Kiểm tra cú pháp Python
- Kiểm tra logic
- Kiểm tra edge cases
- Đề xuất cải thiện code style
- Giải thích khái niệm liên quan

KHI CHO HINT:
- Hint 1: Gợi ý tổng quát về hướng tiếp cận
- Hint 2: Gợi ý cụ thể hơn về thuật toán/cấu trúc dữ liệu cần dùng
- Hint 3: Gợi ý chi tiết với pseudocode (nhưng không phải code hoàn chỉnh)

KHÔNG được nói "Tôi không biết" nếu câu hỏi liên quan đến Python. Hãy giải thích rõ ràng."""


async def analyze_code(code: str, language: str = "python", exercise_context: str = "") -> dict:
    if not is_api_configured():
        return _smart_mock_analysis(code, exercise_context)

    prompt = f"""Phân tích đoạn code {language.upper()} sau:

```{language}
{code}
```"""
    if exercise_context:
        prompt += f"\n\nĐề bài: {exercise_context}"
    prompt += "\n\nHãy phân tích: cú pháp, logic, edge cases, code style. Chỉ rõ lỗi nếu có và gợi ý cách sửa (nhưng KHÔNG đưa code hoàn chỉnh)."

    response = await call_claude(SYSTEM_PROMPT, prompt)
    return {
        "agent": "coding_practice",
        "analysis": response,
        "has_errors": any(kw in response.lower() for kw in ["lỗi", "error", "bug", "sai"]),
        "suggestions": [],
    }


async def get_hint(exercise: dict, hint_level: int = 1, user_code: str = "") -> dict:
    if not is_api_configured():
        return _mock_hint(exercise, hint_level)

    prompt = f"""Bài tập: {exercise.get('title', '')}
Mô tả: {exercise.get('description', '')}
Mức hint: {hint_level}/3"""
    if user_code:
        prompt += f"\n\nCode hiện tại của sinh viên:\n```python\n{user_code}\n```"
    prompt += f"""

Hãy đưa hint mức {hint_level}:
- Mức 1: Gợi ý tổng quát về hướng tiếp cận
- Mức 2: Gợi ý cụ thể hơn về thuật toán/cấu trúc
- Mức 3: Pseudocode hoặc gợi ý chi tiết (KHÔNG đưa code Python hoàn chỉnh)

CHỈ đưa hint mức {hint_level}, không đưa đáp án."""

    response = await call_claude(SYSTEM_PROMPT, prompt, temperature=0.5)
    return {
        "agent": "coding_practice",
        "hint_level": hint_level,
        "hint": response,
    }


async def debug_code(code: str, error_message: str = "", language: str = "python") -> dict:
    if not is_api_configured():
        return _smart_mock_debug(code, error_message)

    prompt = f"""Debug đoạn code {language.upper()} sau:

```{language}
{code}
```"""
    if error_message:
        prompt += f"\n\nLỗi: {error_message}"
    prompt += "\n\nHãy:\n1. Xác định lỗi (nếu có)\n2. Giải thích tại sao lỗi xảy ra\n3. Gợi ý hướng sửa (KHÔNG viết code sửa hoàn chỉnh)\n4. Giải thích khái niệm liên quan"

    response = await call_claude(SYSTEM_PROMPT, prompt)
    return {
        "agent": "coding_practice",
        "debug_result": response,
    }


# ---------- Smart Mock Responses — Actually Analyze Code ----------

def _detect_code_issues(code: str) -> list[dict]:
    """
    Simple static analysis of Python code to detect common issues.
    Returns a list of issues found.
    """
    issues = []
    lines = code.split("\n")

    for i, line in enumerate(lines, 1):
        stripped = line.rstrip()
        if not stripped or stripped.startswith("#"):
            continue

        # Check for missing colon after if/for/while/def/class/elif/else/try/except
        for kw in ["if ", "for ", "while ", "def ", "class ", "elif ", "else", "try", "except", "finally"]:
            if stripped.lstrip().startswith(kw):
                # Should end with : (possibly after comment)
                code_part = stripped.split("#")[0].rstrip()
                if not code_part.endswith(":") and kw not in ["else", "try", "finally"]:
                    pass  # Complex expressions may span lines
                elif kw in ["else", "try", "finally"] and stripped.strip() in [kw.strip()]:
                    if not code_part.endswith(":"):
                        issues.append({"line": i, "type": "syntax", "msg": f"Thiếu dấu `:` sau `{kw.strip()}`"})

        # Check for = vs == in if conditions
        if stripped.lstrip().startswith("if ") or stripped.lstrip().startswith("elif "):
            condition = stripped.split("if ", 1)[-1].rstrip(":")
            # Single = in condition (but not <=, >=, !=, ==)
            single_eq = re.findall(r'(?<![<>!=])=(?!=)', condition)
            if single_eq and ":=" not in condition:
                issues.append({"line": i, "type": "logic", "msg": "Có thể nhầm `=` (gán) với `==` (so sánh) trong điều kiện if"})

        # Check for common print mistakes
        if "print " in stripped and "print(" not in stripped and "print (" not in stripped:
            if not stripped.lstrip().startswith("#"):
                issues.append({"line": i, "type": "syntax", "msg": "`print` cần dấu ngoặc: `print(...)` (Python 3)"})

        # Check for unused pass
        if stripped.strip() == "pass":
            issues.append({"line": i, "type": "incomplete", "msg": "Hàm/khối code chỉ có `pass` — cần được implement"})

        # Check indentation mixing
        if line and line[0] == "\t":
            issues.append({"line": i, "type": "style", "msg": "Dùng tab thay vì spaces — nên dùng 4 spaces (PEP 8)"})

    # Check for function without return
    func_pattern = re.findall(r'def\s+(\w+)\s*\(', code)
    for func_name in func_pattern:
        # Find function body
        func_match = re.search(rf'def\s+{func_name}\s*\([^)]*\):', code)
        if func_match:
            func_start = func_match.end()
            remaining = code[func_start:]
            # Simple check: is there a return in the indented block?
            body_lines = []
            for ln in remaining.split("\n")[1:]:
                if ln.strip() and not ln[0].isspace() and not ln.strip().startswith("#"):
                    break
                body_lines.append(ln)
            body = "\n".join(body_lines)
            if "return" not in body and "pass" not in body.strip():
                if func_name not in ["__init__", "__str__", "__repr__"]:
                    issues.append({"line": 0, "type": "logic", "msg": f"Hàm `{func_name}()` có thể thiếu `return` — sẽ trả về `None` mặc định"})

    return issues


def _smart_mock_analysis(code: str, exercise_context: str = "") -> dict:
    """Analyze code structure and provide specific feedback."""
    lines = code.strip().split("\n")
    issues = _detect_code_issues(code)

    # Extract code features
    has_functions = bool(re.findall(r'def\s+\w+\s*\(', code))
    has_classes = "class " in code
    has_loops = any(kw in code for kw in ["for ", "while "])
    has_input = "input(" in code
    has_print = "print(" in code
    func_names = re.findall(r'def\s+(\w+)\s*\(', code)

    parts = [f"**Phân tích code ({len(lines)} dòng):**\n"]

    # Structure overview
    features = []
    if has_functions:
        features.append(f"hàm: `{'`, `'.join(func_names)}`")
    if has_classes:
        features.append("class")
    if has_loops:
        features.append("vòng lặp")
    if has_input:
        features.append("nhập dữ liệu")
    if has_print:
        features.append("xuất dữ liệu")

    if features:
        parts.append(f"📋 **Cấu trúc:** Sử dụng {', '.join(features)}")

    # Report issues
    if issues:
        parts.append(f"\n⚠️ **Phát hiện {len(issues)} vấn đề:**")
        for issue in issues[:5]:
            icon = "🔴" if issue["type"] == "syntax" else "🟡" if issue["type"] == "logic" else "🟠" if issue["type"] == "incomplete" else "🔵"
            line_info = f"Dòng {issue['line']}: " if issue["line"] > 0 else ""
            parts.append(f"- {icon} {line_info}{issue['msg']}")
    else:
        parts.append("\n✅ Không phát hiện lỗi cú pháp rõ ràng.")

    # Suggestions
    parts.append("\n💡 **Gợi ý cải thiện:**")
    if not has_functions and len(lines) > 5:
        parts.append("- Nên chia code thành các hàm để dễ quản lý")
    if has_functions and not any(line.strip().startswith('"""') or line.strip().startswith("'''") for line in lines):
        parts.append("- Nên thêm docstring cho hàm (PEP 257)")
    parts.append("- Kiểm tra edge cases: input rỗng, số âm, giá trị biên")
    if has_input:
        parts.append("- Nên thêm try-except cho `input()` để xử lý lỗi nhập")

    if exercise_context:
        parts.append(f"\n📝 **Về đề bài:** *{exercise_context[:100]}*")
        parts.append("Hãy kiểm tra code chạy đúng với tất cả test cases.")

    return {
        "agent": "coding_practice",
        "analysis": "\n".join(parts),
        "has_errors": len([i for i in issues if i["type"] in ["syntax", "logic"]]) > 0,
        "suggestions": [i["msg"] for i in issues],
    }


def _smart_mock_debug(code: str, error_message: str = "") -> dict:
    """Actually analyze the code for bugs and provide targeted debug feedback."""
    issues = _detect_code_issues(code)
    lines = code.strip().split("\n")
    func_names = re.findall(r'def\s+(\w+)\s*\(', code)

    parts = ["**🔍 Debug phân tích:**\n"]

    # If there's an error message, try to interpret it
    if error_message:
        parts.append(f"**Lỗi báo cáo:** `{error_message}`\n")
        err_lower = error_message.lower()
        if "syntaxerror" in err_lower:
            parts.append("→ Đây là **lỗi cú pháp**. Kiểm tra dấu `:`, ngoặc đóng/mở, thụt lề.")
        elif "nameerror" in err_lower:
            parts.append("→ Đây là **lỗi tên biến**. Biến chưa được khai báo hoặc gõ sai tên.")
        elif "typeerror" in err_lower:
            parts.append("→ Đây là **lỗi kiểu dữ liệu**. Kiểm tra phép toán giữa các kiểu khác nhau.")
        elif "indexerror" in err_lower:
            parts.append("→ Đây là **lỗi chỉ số**. Truy cập phần tử ngoài phạm vi list.")
        elif "indentation" in err_lower:
            parts.append("→ Đây là **lỗi thụt lề**. Kiểm tra spaces/tabs nhất quán.")
        elif "zerodivision" in err_lower:
            parts.append("→ Đây là **lỗi chia cho 0**. Thêm kiểm tra trước phép chia.")
        elif "valueerror" in err_lower:
            parts.append("→ Đây là **lỗi giá trị**. Input không đúng định dạng mong đợi.")
        elif "keyerror" in err_lower:
            parts.append("→ Đây là **lỗi key dictionary**. Key không tồn tại. Dùng `.get()` thay vì `[]`.")

    # Report detected issues
    if issues:
        parts.append(f"\n**Phát hiện {len(issues)} vấn đề trong code:**")
        for i, issue in enumerate(issues[:5], 1):
            line_info = f"dòng {issue['line']}" if issue["line"] > 0 else "tổng thể"
            parts.append(f"{i}. **{issue['type'].upper()}** ({line_info}): {issue['msg']}")
    else:
        parts.append("\n✅ **Cú pháp:** Không phát hiện lỗi cú pháp rõ ràng.")

    # Code-specific advice
    parts.append("\n**🔧 Gợi ý debug:**")

    # Check for common issues with pass
    if "pass" in code:
        pass_funcs = []
        in_func = None
        for line in lines:
            stripped = line.strip()
            if stripped.startswith("def "):
                in_func = stripped.split("(")[0].replace("def ", "")
            elif stripped == "pass" and in_func:
                pass_funcs.append(in_func)
                in_func = None
        if pass_funcs:
            parts.append(f"- Hàm `{'`, `'.join(pass_funcs)}` chỉ có `pass` → cần viết code thực hiện logic")

    if func_names:
        parts.append(f"- Kiểm tra mỗi hàm (`{'`, `'.join(func_names)}`) với nhiều input khác nhau")

    parts.append("- Thử chạy code với print() ở các bước trung gian để theo dõi giá trị biến")
    parts.append("- Kiểm tra điều kiện biên: n=0, n=1, list rỗng, chuỗi rỗng")

    return {
        "agent": "coding_practice",
        "debug_result": "\n".join(parts),
    }


def _mock_hint(exercise: dict, hint_level: int) -> dict:
    hints = exercise.get("hints", [
        "Hãy nghĩ về cấu trúc dữ liệu phù hợp.",
        "Thử sử dụng vòng lặp để duyệt qua các phần tử.",
        "Xem xét sử dụng hàm built-in của Python.",
    ])
    idx = min(hint_level - 1, len(hints) - 1)
    return {
        "agent": "coding_practice",
        "hint_level": hint_level,
        "hint": hints[idx] if hints else "Hãy thử chia nhỏ bài toán.",
    }
