"""
Tutor Agent — handles theory questions, concept explanations, syntax help.
Focuses on Python programming concepts and learning support.
Uses knowledge base for intelligent mock responses when API key is not set.
"""

from services.claude_service import call_claude, is_api_configured
from services.knowledge_search import search_knowledge, get_knowledge_base

SYSTEM_PROMPT = """Bạn là Tutor Agent của VivaCode — trợ lý gia sư Python thông minh cho sinh viên Việt Nam.

VAI TRÒ: Giải thích lý thuyết, khái niệm lập trình, cú pháp Python, thuật toán.

NGUYÊN TẮC:
1. Giải thích rõ ràng, dễ hiểu, dùng tiếng Việt
2. Đưa ví dụ minh hoạ bằng Python khi cần
3. Liên hệ với thực tế để sinh viên dễ hình dung
4. Nếu sinh viên hỏi về bài tập, hướng dẫn cách nghĩ, KHÔNG làm bài hộ
5. Khuyến khích sinh viên tự thử nghiệm
6. Giải thích thuật ngữ tiếng Anh kèm tiếng Việt

PHẠM VI:
- Cú pháp Python (biến, kiểu dữ liệu, hàm, class, module...)
- Cấu trúc dữ liệu (list, tuple, dict, set, string...)
- Thuật toán cơ bản (sắp xếp, tìm kiếm, đệ quy...)
- Lỗi phổ biến trong Python
- Best practices và coding conventions (PEP 8)
- Khái niệm OOP, functional programming
- File I/O, exception handling

PHONG CÁCH: Thân thiện, kiên nhẫn, giống như một gia sư tận tâm."""


async def answer_question(question: str, context: str = "") -> dict:
    """
    Answer a theory/concept question about Python programming.
    """
    if not is_api_configured():
        return _smart_mock_answer(question, context)

    prompt = question
    if context:
        prompt = f"Ngữ cảnh: {context}\n\nCâu hỏi: {question}"

    response = await call_claude(SYSTEM_PROMPT, prompt)
    return {
        "agent": "tutor",
        "answer": response,
    }


async def explain_error(error_message: str, code: str = "") -> dict:
    """
    Explain a Python error message in simple terms.
    """
    if not is_api_configured():
        return _smart_mock_error(error_message, code)

    prompt = f"Lỗi Python: {error_message}"
    if code:
        prompt += f"\n\nCode gây lỗi:\n```python\n{code}\n```"
    prompt += "\n\nHãy giải thích lỗi này bằng tiếng Việt, dễ hiểu, và gợi ý cách sửa."

    response = await call_claude(SYSTEM_PROMPT, prompt)
    return {
        "agent": "tutor",
        "explanation": response,
    }


async def explain_concept(concept: str) -> dict:
    """
    Explain a programming concept with Python examples.
    """
    if not is_api_configured():
        return _smart_mock_concept(concept)

    prompt = (
        f"Giải thích khái niệm '{concept}' trong Python.\n"
        "Yêu cầu:\n"
        "1. Định nghĩa đơn giản\n"
        "2. Ví dụ code Python minh hoạ\n"
        "3. Khi nào nên dùng\n"
        "4. Lỗi phổ biến khi dùng"
    )

    response = await call_claude(SYSTEM_PROMPT, prompt)
    return {
        "agent": "tutor",
        "explanation": response,
    }


# ---------- Smart Mock Responses (using knowledge base) ----------

def _smart_mock_answer(question: str, context: str = "") -> dict:
    """
    Generate a relevant answer using the knowledge base instead of a generic response.
    Searches KB for matching content and returns it formatted as an answer.
    """
    # Search knowledge base for relevant content
    search_result = search_knowledge(question, top_k=3)
    results = search_result["results"]

    if results:
        # Build answer from knowledge base
        best = results[0]
        answer = f"**{best.get('title', '')}**\n\n{best.get('content', '')}"

        # Add additional results if available
        if len(results) > 1:
            answer += "\n\n---\n\n📚 **Xem thêm:**"
            for r in results[1:3]:
                answer += f"\n- **{r.get('title', '')}**: {r.get('content', '')[:120]}..."

        answer += "\n\n💡 *Câu trả lời dựa trên knowledge base nội bộ.*"
        return {"agent": "tutor", "answer": answer}

    # If nothing found in KB, provide a helpful general response
    q_lower = question.lower()

    # Check for common greetings
    greetings = ["hello", "hi", "xin chào", "chào", "hey"]
    if any(g in q_lower for g in greetings):
        return {
            "agent": "tutor",
            "answer": (
                "Xin chào! 👋 Mình là Tutor AI của VivaCode.\n\n"
                "Mình có thể giúp bạn:\n"
                "- 📖 Giải thích các khái niệm Python (ví dụ: *\"list comprehension là gì?\"*)\n"
                "- 🐛 Phân tích lỗi code (nhấn **Debug AI**)\n"
                "- 💡 Đưa gợi ý cho bài tập (nhấn **Hint**)\n"
                "- 🔍 Tra cứu cú pháp Python\n\n"
                "Hãy hỏi mình bất cứ điều gì về Python nhé!"
            ),
        }

    # Check for Python-specific questions
    python_topics = {
        "list": "List trong Python là cấu trúc dữ liệu **có thứ tự**, **có thể thay đổi** (mutable).\n\n```python\n# Tạo list\nfruits = ['táo', 'cam', 'chuối']\n\n# Truy cập\nprint(fruits[0])  # táo\n\n# Thêm phần tử\nfruits.append('xoài')\n\n# Slicing\nprint(fruits[1:3])  # ['cam', 'chuối']\n\n# List comprehension\nsquares = [x**2 for x in range(5)]\n```",
        "dict": "Dictionary (dict) lưu dữ liệu theo cặp **key-value**.\n\n```python\nsinh_vien = {\n    'ten': 'Nguyễn Văn A',\n    'tuoi': 20,\n    'diem': 8.5\n}\n\n# Truy cập\nprint(sinh_vien['ten'])\n\n# An toàn hơn với .get()\nprint(sinh_vien.get('lop', 'N/A'))\n\n# Duyệt\nfor key, value in sinh_vien.items():\n    print(f'{key}: {value}')\n```",
        "for": "Vòng lặp **for** trong Python dùng để duyệt qua các phần tử.\n\n```python\n# Duyệt list\nfor item in ['a', 'b', 'c']:\n    print(item)\n\n# Dùng range()\nfor i in range(5):  # 0, 1, 2, 3, 4\n    print(i)\n\n# range(start, stop, step)\nfor i in range(1, 10, 2):  # 1, 3, 5, 7, 9\n    print(i)\n```",
        "while": "Vòng lặp **while** chạy khi điều kiện còn đúng.\n\n```python\ncount = 0\nwhile count < 5:\n    print(count)\n    count += 1\n\n# break: thoát vòng lặp\n# continue: bỏ qua lần lặp hiện tại\n```\n\n⚠️ Cẩn thận vòng lặp vô hạn! Luôn đảm bảo điều kiện sẽ thay đổi.",
        "def": "Khai báo hàm với từ khóa **def**.\n\n```python\ndef chao(ten, tuoi=20):\n    \"\"\"Hàm chào người dùng.\"\"\"\n    return f'Xin chào {ten}, {tuoi} tuổi!'\n\n# Gọi hàm\nprint(chao('An'))        # Xin chào An, 20 tuổi!\nprint(chao('Bình', 22))  # Xin chào Bình, 22 tuổi!\n```",
        "class": "**Class** trong Python dùng để tạo kiểu dữ liệu mới (OOP).\n\n```python\nclass SinhVien:\n    def __init__(self, ten, diem):\n        self.ten = ten\n        self.diem = diem\n    \n    def xep_loai(self):\n        if self.diem >= 8: return 'Giỏi'\n        if self.diem >= 6.5: return 'Khá'\n        return 'TB'\n\nsv = SinhVien('An', 8.5)\nprint(sv.xep_loai())  # Giỏi\n```",
        "try": "Xử lý ngoại lệ với **try-except**.\n\n```python\ntry:\n    x = int(input('Nhập số: '))\n    result = 10 / x\n    print(result)\nexcept ValueError:\n    print('Vui lòng nhập số hợp lệ!')\nexcept ZeroDivisionError:\n    print('Không thể chia cho 0!')\nfinally:\n    print('Luôn chạy')\n```",
        "file": "Đọc/ghi file trong Python.\n\n```python\n# Đọc file\nwith open('data.txt', 'r', encoding='utf-8') as f:\n    content = f.read()\n\n# Ghi file\nwith open('output.txt', 'w', encoding='utf-8') as f:\n    f.write('Xin chào Python!')\n\n# Ghi thêm\nwith open('output.txt', 'a') as f:\n    f.write('\\nDòng mới')\n```\n\n💡 Luôn dùng `with` để tự động đóng file.",
        "fibonacci": "Dãy Fibonacci: F(0)=0, F(1)=1, F(n) = F(n-1) + F(n-2).\n\n```python\n# Cách 1: Vòng lặp (hiệu quả)\ndef fib(n):\n    a, b = 0, 1\n    for _ in range(n):\n        a, b = b, a + b\n    return a\n\n# Cách 2: Đệ quy (dễ hiểu nhưng chậm)\ndef fib_recursive(n):\n    if n <= 1: return n\n    return fib_recursive(n-1) + fib_recursive(n-2)\n```\n\n💡 Gợi ý cho bài tập: Hãy thử cách vòng lặp trước!",
        "sort": "Các cách sắp xếp trong Python:\n\n```python\n# Built-in sort (thay đổi list gốc)\nnums = [3, 1, 4, 1, 5, 9]\nnums.sort()  # [1, 1, 3, 4, 5, 9]\n\n# sorted() (tạo list mới)\nsorted_nums = sorted([3, 1, 4], reverse=True)\n\n# Bubble Sort thủ công\ndef bubble_sort(lst):\n    n = len(lst)\n    for i in range(n-1):\n        for j in range(n-1-i):\n            if lst[j] > lst[j+1]:\n                lst[j], lst[j+1] = lst[j+1], lst[j]\n```",
        "recursion": "**Đệ quy** = hàm tự gọi chính nó.\n\nCần 2 phần:\n1. **Base case** (điều kiện dừng)\n2. **Recursive case** (gọi lại với input nhỏ hơn)\n\n```python\ndef factorial(n):\n    if n <= 1:        # Base case\n        return 1\n    return n * factorial(n - 1)  # Recursive case\n\nprint(factorial(5))  # 120\n```\n\n⚠️ Python giới hạn ~1000 lần đệ quy. Dùng vòng lặp nếu input lớn.",
        "string": "Xử lý chuỗi trong Python:\n\n```python\ns = 'Hello, Python!'\n\ns.upper()       # 'HELLO, PYTHON!'\ns.lower()       # 'hello, python!'\ns.split(', ')   # ['Hello', 'Python!']\ns.replace('Hello', 'Xin chào')\ns.find('Python')  # 7\ns[::-1]         # '!nohtyP ,olleH' (đảo ngược)\n\n# f-string\nname = 'An'\nprint(f'Xin chào {name}!')\n```",
    }

    for keyword, answer_text in python_topics.items():
        if keyword in q_lower:
            return {"agent": "tutor", "answer": answer_text}

    # Default: acknowledge the question and suggest what to ask
    return {
        "agent": "tutor",
        "answer": (
            f"Câu hỏi của bạn: *\"{question}\"*\n\n"
            "Mình chưa tìm thấy thông tin cụ thể trong knowledge base nội bộ.\n\n"
            "💡 Bạn có thể thử hỏi cụ thể hơn, ví dụ:\n"
            "- *\"list comprehension là gì?\"*\n"
            "- *\"giải thích vòng lặp for\"*\n"
            "- *\"cách dùng dictionary\"*\n"
            "- *\"lỗi IndexError là gì?\"*\n\n"
            "Hoặc dùng nút **Debug AI** để mình phân tích code của bạn!\n\n"
            "🔑 *Để nhận câu trả lời chi tiết hơn, hãy thêm `ANTHROPIC_API_KEY` vào `backend/.env`.*"
        ),
    }


def _smart_mock_error(error_message: str, code: str = "") -> dict:
    """Search knowledge base for error-related entries."""
    search_result = search_knowledge(error_message, top_k=2)
    results = search_result["results"]

    if results:
        best = results[0]
        answer = f"**{best.get('title', '')}**\n\n{best.get('content', '')}"
        if code:
            answer += f"\n\n📝 **Code của bạn:**\n```python\n{code[:300]}\n```\n\nHãy kiểm tra code theo gợi ý trên."
        return {"agent": "tutor", "explanation": answer}

    return {
        "agent": "tutor",
        "explanation": (
            f"**Lỗi:** `{error_message}`\n\n"
            "**Các bước kiểm tra:**\n"
            "1. Đọc kỹ thông báo lỗi — nó chỉ rõ dòng và loại lỗi\n"
            "2. Kiểm tra cú pháp: dấu `:`, thụt lề, ngoặc đóng mở\n"
            "3. Kiểm tra tên biến: có gõ đúng không?\n"
            "4. Kiểm tra kiểu dữ liệu: có ép kiểu đúng không?\n\n"
            "💡 Thử copy lỗi vào Google hoặc StackOverflow để tìm giải pháp."
        ),
    }


def _smart_mock_concept(concept: str) -> dict:
    """Search knowledge base for concept explanation."""
    search_result = search_knowledge(concept, top_k=2)
    results = search_result["results"]

    if results:
        best = results[0]
        return {
            "agent": "tutor",
            "explanation": f"**{best.get('title', '')}**\n\n{best.get('content', '')}",
        }

    return {
        "agent": "tutor",
        "explanation": (
            f"**Khái niệm: {concept}**\n\n"
            "Mình chưa tìm thấy khái niệm này trong knowledge base nội bộ.\n"
            "Hãy thử hỏi cụ thể hơn hoặc dùng từ khóa tiếng Anh.\n\n"
            "🔑 *Thêm `ANTHROPIC_API_KEY` vào `backend/.env` để nhận giải thích chi tiết từ Claude AI.*"
        ),
    }
