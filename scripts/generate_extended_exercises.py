"""
Tạo và chuẩn hóa 16 bài tập mới (8 thuật toán kinh điển MBPP/LeetCode + 8 thử thách sửa lỗi QuixBugs)
để làm giàu kho bài tập VivaCode lên 40 bài tập hoàn chỉnh.
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXERCISES_FILE = ROOT / "backend" / "data" / "exercises.json"

new_exercises = [
    # ----------------------------------------------------
    # EX-PY-025: Tìm số nhỏ thứ hai trong danh sách (MBPP Task 72)
    # ----------------------------------------------------
    {
        "id": "ex-py-025",
        "title": "Tìm số nhỏ thứ hai trong danh sách",
        "chapter_id": "ch-02",
        "topic": "Mảng và danh sách",
        "difficulty": "Dễ",
        "description": "Cho một danh sách gồm N số nguyên. Hãy tìm giá trị nhỏ thứ hai riêng biệt trong danh sách.\nNếu không tồn tại giá trị nhỏ thứ hai (ví dụ tất cả các số bằng nhau hoặc N < 2), in ra 'NONE'.\n\nĐầu vào:\n- Dòng 1 chứa số nguyên dương N.\n- Dòng 2 chứa N số nguyên cách nhau bởi dấu cách.\n\nĐầu ra:\n- In ra giá trị nhỏ thứ hai, hoặc in 'NONE' nếu không tồn tại.",
        "input_format": "Dòng 1: số nguyên N (1 <= N <= 10^4). Dòng 2: N số nguyên.",
        "output_format": "In một số nguyên duy nhất là giá trị nhỏ thứ hai riêng biệt, hoặc in 'NONE'.",
        "constraints": [
            "1 <= N <= 10^4",
            "-10^9 <= A[i] <= 10^9",
            "Thời gian chạy tối đa: 3.0s",
            "Bộ nhớ tối đa: 128MB"
        ],
        "examples": [
            {
                "input": "5\n5 1 4 2 3",
                "output": "2",
                "explanation": "Các giá trị riêng biệt đã sắp xếp là [1, 2, 3, 4, 5]. Giá trị nhỏ thứ hai là 2."
            },
            {
                "input": "3\n7 7 7",
                "output": "NONE",
                "explanation": "Tất cả phần tử đều bằng 7, không tồn tại giá trị nhỏ thứ hai riêng biệt."
            }
        ],
        "hints": [
            "Dùng cấu trúc set() để loại bỏ các phần tử trùng lặp.",
            "Sau khi có tập các giá trị duy nhất, kiểm tra xem số lượng phần tử có >= 2 hay không.",
            "Sắp xếp danh sách đã loại trùng và lấy phần tử ở chỉ số 1 (index 1)."
        ],
        "tags": ["list", "loop", "sorting", "mbpp"],
        "starter_code": "n = int(input())\narr = list(map(int, input().split()))\n\n# Tìm giá trị nhỏ thứ hai riêng biệt và in kết quả\n",
        "reference_solution": "n = int(input())\narr = list(map(int, input().split()))\nunique = sorted(set(arr))\nif len(unique) < 2:\n    print(\"NONE\")\nelse:\n    print(unique[1])\n",
        "version": 1,
        "grader_version": 1,
        "time_limit": 3,
        "test_cases": [
            {"input": "5\n5 1 4 2 3\n", "expected_output": "2", "public": True, "is_hidden": False, "weight": 1},
            {"input": "3\n7 7 7\n", "expected_output": "NONE", "public": True, "is_hidden": False, "weight": 1},
            {"input": "1\n100\n", "expected_output": "NONE", "public": False, "is_hidden": True, "weight": 1},
            {"input": "4\n-5 -1 -10 -5\n", "expected_output": "-5", "public": False, "is_hidden": True, "weight": 1},
            {"input": "6\n10 20 20 30 10 40\n", "expected_output": "20", "public": False, "is_hidden": True, "weight": 1},
            {"input": "2\n9 4\n", "expected_output": "9", "public": False, "is_hidden": True, "weight": 1},
            {"input": "5\n0 0 1 0 0\n", "expected_output": "1", "public": False, "is_hidden": True, "weight": 1},
            {"input": "7\n100 200 50 75 50 100 80\n", "expected_output": "75", "public": False, "is_hidden": True, "weight": 1}
        ]
    },

    # ----------------------------------------------------
    # EX-PY-026: Kiểm tra chuỗi đối xứng (Palindrome)
    # ----------------------------------------------------
    {
        "id": "ex-py-026",
        "title": "Kiểm tra chuỗi đối xứng (Palindrome)",
        "chapter_id": "ch-01",
        "topic": "Xử lý chuỗi",
        "difficulty": "Dễ",
        "description": "Đọc một dòng văn bản. Hãy kiểm tra xem chuỗi có phải là chuỗi đối xứng (Palindrome) hay không.\nQuy tắc: Chỉ xét các ký tự chữ cái và chữ số (bỏ qua khoảng trắng và dấu câu), không phân biệt chữ hoa và chữ thường.\n\nĐầu vào: Một dòng chứa chuỗi ký tự S.\nĐầu ra: In 'YES' nếu là Palindrome, ngược lại in 'NO'.",
        "input_format": "Một dòng duy nhất chứa chuỗi S.",
        "output_format": "In 'YES' hoặc 'NO'.",
        "constraints": [
            "1 <= len(S) <= 10^4",
            "Chuỗi chỉ chứa ký tự ASCII in được.",
            "Thời gian chạy tối đa: 3.0s"
        ],
        "examples": [
            {
                "input": "Madam, I'm Adam",
                "output": "YES",
                "explanation": "Lọc chữ cái và chuyển thường: 'madamimadam'. Chuỗi đọc xuôi và ngược giống nhau nên là Palindrome."
            },
            {
                "input": "Hello World",
                "output": "NO",
                "explanation": "'helloworld' đọc ngược là 'dlrowolleh', khác nhau nên không phải Palindrome."
            }
        ],
        "hints": [
            "Dùng phương thức c.isalnum() để lọc các ký tự chữ và số.",
            "Chuyển tất cả ký tự đã lọc về dạng chữ thường với .lower().",
            "So sánh chuỗi đã làm sạch với chuỗi đảo ngược của chính nó: cleaned == cleaned[::-1]."
        ],
        "tags": ["string", "palindrome", "two-pointers"],
        "starter_code": "s = input()\n\n# Lọc ký tự chữ số, chuyển chữ thường và kiểm tra đối xứng\n",
        "reference_solution": "s = input()\ncleaned = \"\".join(c.lower() for c in s if c.isalnum())\nif cleaned == cleaned[::-1]:\n    print(\"YES\")\nelse:\n    print(\"NO\")\n",
        "version": 1,
        "grader_version": 1,
        "time_limit": 3,
        "test_cases": [
            {"input": "Madam, I'm Adam\n", "expected_output": "YES", "public": True, "is_hidden": False, "weight": 1},
            {"input": "Hello World\n", "expected_output": "NO", "public": True, "is_hidden": False, "weight": 1},
            {"input": "racecar\n", "expected_output": "YES", "public": False, "is_hidden": True, "weight": 1},
            {"input": "A man, a plan, a canal: Panama\n", "expected_output": "YES", "public": False, "is_hidden": True, "weight": 1},
            {"input": "Python 3.12\n", "expected_output": "NO", "public": False, "is_hidden": True, "weight": 1},
            {"input": "12321\n", "expected_output": "YES", "public": False, "is_hidden": True, "weight": 1},
            {"input": "No lemon, no melon\n", "expected_output": "YES", "public": False, "is_hidden": True, "weight": 1},
            {"input": "VivaCode platform\n", "expected_output": "NO", "public": False, "is_hidden": True, "weight": 1}
        ]
    },

    # ----------------------------------------------------
    # EX-PY-027: Đếm tần suất xuất hiện của từ (Word Frequency)
    # ----------------------------------------------------
    {
        "id": "ex-py-027",
        "title": "Đếm tần suất xuất hiện của từ",
        "chapter_id": "ch-03",
        "topic": "Từ điển và Hash Map",
        "difficulty": "Dễ",
        "description": "Đọc một dòng văn bản gồm các từ phân tách nhau bởi dấu cách. Hãy đếm số lần xuất hiện của từng từ (không phân biệt chữ hoa chữ thường).\nIn kết quả theo thứ tự từ điển tăng dần của các từ, mỗi từ trên một dòng theo định dạng: `từ: số_lần`.\n\nĐầu vào: Một dòng chứa văn bản.\nĐầu ra: Tần suất các từ sắp xếp theo thứ tự bảng chữ cái.",
        "input_format": "Một dòng văn bản chứa các từ chỉ gồm chữ cái và khoảng trắng.",
        "output_format": "Mỗi dòng in định dạng 'word: count' theo thứ tự tăng dần của word.",
        "constraints": [
            "Độ dài dòng không quá 5000 ký tự.",
            "Chỉ chứa các ký tự chữ cái tiếng Anh và dấu cách.",
            "Thời gian chạy tối đa: 3.0s"
        ],
        "examples": [
            {
                "input": "apple banana Apple orange banana apple",
                "output": "apple: 3\nbanana: 2\norange: 1",
                "explanation": "Từ 'apple' xuất hiện 3 lần (không phân biệt hoa thường), 'banana' 2 lần, 'orange' 1 lần."
            },
            {
                "input": "Python python PYTHON",
                "output": "python: 3",
                "explanation": "Cả 3 từ đều là 'python' khi chuẩn hóa chữ thường."
            }
        ],
        "hints": [
            "Tách các từ bằng s.lower().split().",
            "Dùng từ điển dict() để đếm số lần xuất hiện của mỗi từ.",
            "Lấy danh sách các khóa sorted(counts.keys()) và duyệt in từng từ."
        ],
        "tags": ["dict", "string", "counting", "frequency"],
        "starter_code": "line = input()\nwords = line.lower().split()\n\n# Đếm tần suất và in theo thứ tự từ điển\n",
        "reference_solution": "line = input()\nwords = line.lower().split()\ncounts = {}\nfor w in words:\n    counts[w] = counts.get(w, 0) + 1\nfor w in sorted(counts.keys()):\n    print(f\"{w}: {counts[w]}\")\n",
        "version": 1,
        "grader_version": 1,
        "time_limit": 3,
        "test_cases": [
            {"input": "apple banana Apple orange banana apple\n", "expected_output": "apple: 3\nbanana: 2\norange: 1", "public": True, "is_hidden": False, "weight": 1},
            {"input": "Python python PYTHON\n", "expected_output": "python: 3", "public": True, "is_hidden": False, "weight": 1},
            {"input": "one two three two three three\n", "expected_output": "one: 1\nthree: 3\ntwo: 2", "public": False, "is_hidden": True, "weight": 1},
            {"input": "hello\n", "expected_output": "hello: 1", "public": False, "is_hidden": True, "weight": 1},
            {"input": "cat dog bird dog cat cat bird bird bird\n", "expected_output": "bird: 4\ncat: 3\ndog: 2", "public": False, "is_hidden": True, "weight": 1},
            {"input": "a b c d e\n", "expected_output": "a: 1\nb: 1\nc: 1\nd: 1\ne: 1", "public": False, "is_hidden": True, "weight": 1},
            {"input": "test TEST Test tESt teST\n", "expected_output": "test: 5", "public": False, "is_hidden": True, "weight": 1},
            {"input": "code learn chat viva code viva\n", "expected_output": "chat: 1\ncode: 2\nlearn: 1\nviva: 2", "public": False, "is_hidden": True, "weight": 1}
        ]
    },

    # ----------------------------------------------------
    # EX-PY-028: Tìm cặp số có tổng bằng Target (Two Sum)
    # ----------------------------------------------------
    {
        "id": "ex-py-028",
        "title": "Tìm hai số có tổng bằng Target (Two Sum)",
        "chapter_id": "ch-04",
        "topic": "Mảng và Hash Map",
        "difficulty": "Trung bình",
        "description": "Cho mảng gồm N số nguyên và một số nguyên Target. Hãy tìm hai chỉ số 0-based i và j (sao cho i < j) sao cho tổng A[i] + A[j] = Target.\nNếu có nhiều cặp thỏa mãn, in ra cặp có chỉ số i nhỏ nhất (nếu i bằng nhau thì j nhỏ nhất). Nếu không có cặp nào thỏa mãn, in ra '-1'.\n\nĐầu vào:\n- Dòng 1 chứa N và Target.\n- Dòng 2 chứa N số nguyên của mảng A.\n\nĐầu ra:\n- In ra hai chỉ số i và j cách nhau bởi dấu cách, hoặc in '-1'.",
        "input_format": "Dòng 1: N và Target. Dòng 2: N số nguyên.",
        "output_format": "In 'i j' hoặc '-1'.",
        "constraints": [
            "2 <= N <= 10^5",
            "-10^9 <= Target, A[i] <= 10^9",
            "Thời gian chạy tối đa: 3.0s"
        ],
        "examples": [
            {
                "input": "4 9\n2 7 11 15",
                "output": "0 1",
                "explanation": "A[0] + A[1] = 2 + 7 = 9. Chỉ số là 0 và 1."
            },
            {
                "input": "3 10\n1 2 3",
                "output": "-1",
                "explanation": "Không có hai số nào trong [1, 2, 3] có tổng bằng 10."
            }
        ],
        "hints": [
            "Dùng từ điển lưu {giá_trị: chỉ_số_đầu_tiên} để tra cứu trong thời gian O(1).",
            "Khi duyệt phần tử A[j], phần bù cần tìm là complement = Target - A[j].",
            "Kiểm tra xem complement đã có trong từ điển chưa với chỉ số i < j."
        ],
        "tags": ["array", "hash-table", "two-sum", "search"],
        "starter_code": "n, target = map(int, input().split())\narr = list(map(int, input().split()))\n\n# Tìm cặp chỉ số i, j có A[i] + A[j] == target\n",
        "reference_solution": "n, target = map(int, input().split())\narr = list(map(int, input().split()))\nseen = {}\nfound = False\nfor j in range(n):\n    comp = target - arr[j]\n    if comp in seen:\n        print(f\"{seen[comp]} {j}\")\n        found = True\n        break\n    if arr[j] not in seen:\n        seen[arr[j]] = j\nif not found:\n    print(\"-1\")\n",
        "version": 1,
        "grader_version": 1,
        "time_limit": 3,
        "test_cases": [
            {"input": "4 9\n2 7 11 15\n", "expected_output": "0 1", "public": True, "is_hidden": False, "weight": 1},
            {"input": "3 10\n1 2 3\n", "expected_output": "-1", "public": True, "is_hidden": False, "weight": 1},
            {"input": "3 6\n3 2 4\n", "expected_output": "1 2", "public": False, "is_hidden": True, "weight": 1},
            {"input": "2 6\n3 3\n", "expected_output": "0 1", "public": False, "is_hidden": True, "weight": 1},
            {"input": "5 0\n-3 4 3 90 2\n", "expected_output": "0 2", "public": False, "is_hidden": True, "weight": 1},
            {"input": "5 14\n1 5 7 9 12\n", "expected_output": "1 3", "public": False, "is_hidden": True, "weight": 1},
            {"input": "4 100\n10 20 30 40\n", "expected_output": "-1", "public": False, "is_hidden": True, "weight": 1},
            {"input": "6 15\n1 2 4 7 11 20\n", "expected_output": "2 4", "public": False, "is_hidden": True, "weight": 1}
        ]
    },

    # ----------------------------------------------------
    # EX-PY-029: Dãy ngoặc hợp lệ (Valid Parentheses)
    # ----------------------------------------------------
    {
        "id": "ex-py-029",
        "title": "Kiểm tra dãy ngoặc hợp lệ",
        "chapter_id": "ch-04",
        "topic": "Ngăn xếp (Stack)",
        "difficulty": "Trung bình",
        "description": "Cho một chuỗi chỉ gồm các ký tự mở ngoặc và đóng ngoặc: '(', ')', '{', '}', '[', ']'.\nHãy kiểm tra xem chuỗi có hợp lệ hay không theo quy tắc:\n1. Mỗi dấu mở ngoặc phải được đóng bởi dấu ngoặc cùng loại tương ứng.\n2. Các dấu ngoặc mở phải được đóng theo đúng thứ tự lồng nhau.\n\nĐầu vào: Một dòng chứa chuỗi ngoặc S.\nĐầu ra: In 'VALID' nếu chuỗi hợp lệ, ngược lại in 'INVALID'.",
        "input_format": "Một dòng duy nhất chứa chuỗi S.",
        "output_format": "In 'VALID' hoặc 'INVALID'.",
        "constraints": [
            "1 <= len(S) <= 10^4",
            "S chỉ chứa '(', ')', '{', '}', '[', ']'.",
            "Thời gian chạy tối đa: 3.0s"
        ],
        "examples": [
            {
                "input": "()[]{}",
                "output": "VALID",
                "explanation": "Các cặp ngoặc mở và đóng lần lượt đúng cặp và đúng thứ tự."
            },
            {
                "input": "(]",
                "output": "INVALID",
                "explanation": "Dấu mở ngoặc '(' bị đóng bởi ']' không cùng loại."
            }
        ],
        "hints": [
            "Dùng danh sách list đóng vai trò ngăn xếp (Stack).",
            "Khi gặp ngoặc mở, đẩy vào stack. Khi gặp ngoặc đóng, kiểm tra phần tử trên đỉnh stack.",
            "Nếu stack rỗng khi gặp ngoặc đóng hoặc sau khi duyệt hết stack vẫn còn ngoặc mở thì chuỗi không hợp lệ."
        ],
        "tags": ["stack", "string", "parentheses"],
        "starter_code": "s = input().strip()\n\n# Dùng Stack để kiểm tra tính hợp lệ của chuỗi ngoặc\n",
        "reference_solution": "s = input().strip()\nstack = []\nmatching = {')': '(', '}': '{', ']': '['}\nvalid = True\nfor ch in s:\n    if ch in matching.values():\n        stack.append(ch)\n    elif ch in matching:\n        if not stack or stack[-1] != matching[ch]:\n            valid = False\n            break\n        stack.pop()\n    else:\n        valid = False\n        break\nif valid and len(stack) == 0:\n    print(\"VALID\")\nelse:\n    print(\"INVALID\")\n",
        "version": 1,
        "grader_version": 1,
        "time_limit": 3,
        "test_cases": [
            {"input": "()[]{}\n", "expected_output": "VALID", "public": True, "is_hidden": False, "weight": 1},
            {"input": "(]\n", "expected_output": "INVALID", "public": True, "is_hidden": False, "weight": 1},
            {"input": "{[]}\n", "expected_output": "VALID", "public": False, "is_hidden": True, "weight": 1},
            {"input": "([)]\n", "expected_output": "INVALID", "public": False, "is_hidden": True, "weight": 1},
            {"input": "(\n", "expected_output": "INVALID", "public": False, "is_hidden": True, "weight": 1},
            {"input": "]\n", "expected_output": "INVALID", "public": False, "is_hidden": True, "weight": 1},
            {"input": "(((())))\n", "expected_output": "VALID", "public": False, "is_hidden": True, "weight": 1},
            {"input": "{[()()]}\n", "expected_output": "VALID", "public": False, "is_hidden": True, "weight": 1}
        ]
    },

    # ----------------------------------------------------
    # EX-PY-030: Tìm kiếm nhị phân (Binary Search)
    # ----------------------------------------------------
    {
        "id": "ex-py-030",
        "title": "Tìm kiếm nhị phân trong dãy đã sắp xếp",
        "chapter_id": "ch-05",
        "topic": "Thuật toán tìm kiếm",
        "difficulty": "Trung bình",
        "description": "Cho một dãy gồm N số nguyên đã được sắp xếp tăng dần và một số nguyên X.\nHãy tìm vị trí xuất hiện đầu tiên (chỉ số 0-based) của X trong dãy bằng thuật toán tìm kiếm nhị phân.\nNếu X không xuất hiện trong dãy, in ra '-1'.\n\nĐầu vào:\n- Dòng 1 chứa hai số nguyên N và X.\n- Dòng 2 chứa N số nguyên đã sắp xếp tăng dần.\n\nĐầu ra:\n- In ra chỉ số 0-based của X, hoặc in '-1'.",
        "input_format": "Dòng 1: N và X. Dòng 2: N số nguyên đã sắp xếp.",
        "output_format": "In một số nguyên là chỉ số xuất hiện đầu tiên của X, hoặc '-1'.",
        "constraints": [
            "1 <= N <= 10^5",
            "-10^9 <= X, A[i] <= 10^9",
            "Thời gian chạy tối đa: 3.0s"
        ],
        "examples": [
            {
                "input": "5 7\n1 3 5 7 9",
                "output": "3",
                "explanation": "Số 7 nằm ở chỉ số 3 trong mảng đã sắp xếp."
            },
            {
                "input": "4 4\n1 2 3 5",
                "output": "-1",
                "explanation": "Số 4 không có mặt trong dãy, in ra -1."
            }
        ],
        "hints": [
            "Khởi tạo hai biến cận lo = 0, hi = N - 1.",
            "Trong vòng lặp while lo <= hi, tính mid = (lo + hi) // 2.",
            "Nếu A[mid] == X, lưu lại chỉ số và tiếp tục thu hẹp về bên trái (hi = mid - 1) để tìm vị trí xuất hiện đầu tiên."
        ],
        "tags": ["binary-search", "array", "divide-and-conquer"],
        "starter_code": "n, x = map(int, input().split())\narr = list(map(int, input().split()))\n\n# Cài đặt thuật toán tìm kiếm nhị phân tìm vị trí đầu tiên của x\n",
        "reference_solution": "n, x = map(int, input().split())\narr = list(map(int, input().split()))\nlo, hi = 0, n - 1\nans = -1\nwhile lo <= hi:\n    mid = (lo + hi) // 2\n    if arr[mid] == x:\n        ans = mid\n        hi = mid - 1\n    elif arr[mid] < x:\n        lo = mid + 1\n    else:\n        hi = mid - 1\nprint(ans)\n",
        "version": 1,
        "grader_version": 1,
        "time_limit": 3,
        "test_cases": [
            {"input": "5 7\n1 3 5 7 9\n", "expected_output": "3", "public": True, "is_hidden": False, "weight": 1},
            {"input": "4 4\n1 2 3 5\n", "expected_output": "-1", "public": True, "is_hidden": False, "weight": 1},
            {"input": "1 10\n10\n", "expected_output": "0", "public": False, "is_hidden": True, "weight": 1},
            {"input": "1 5\n10\n", "expected_output": "-1", "public": False, "is_hidden": True, "weight": 1},
            {"input": "6 3\n1 3 3 3 5 7\n", "expected_output": "1", "public": False, "is_hidden": True, "weight": 1},
            {"input": "5 100\n10 20 30 40 50\n", "expected_output": "-1", "public": False, "is_hidden": True, "weight": 1},
            {"input": "7 -2\n-10 -5 -2 0 3 7 9\n", "expected_output": "2", "public": False, "is_hidden": True, "weight": 1},
            {"input": "8 8\n2 4 6 8 10 12 14 16\n", "expected_output": "3", "public": False, "is_hidden": True, "weight": 1}
        ]
    },

    # ----------------------------------------------------
    # EX-PY-031: Kiểm tra số hoàn hảo (Perfect Number)
    # ----------------------------------------------------
    {
        "id": "ex-py-031",
        "title": "Kiểm tra số hoàn hảo (Perfect Number)",
        "chapter_id": "ch-01",
        "topic": "Toán học và Vòng lặp",
        "difficulty": "Dễ",
        "description": "Một số nguyên dương N được gọi là số hoàn hảo nếu tổng tất cả các ước số dương thực sự của nó (tất cả các ước số ngoại trừ chính nó) bằng đúng N.\nCho số nguyên dương N, hãy kiểm tra xem N có phải là số hoàn hảo hay không.\n\nĐầu vào: Một dòng chứa số nguyên dương N.\nĐầu ra: In 'YES' nếu N là số hoàn hảo, ngược lại in 'NO'.",
        "input_format": "Một dòng chứa số nguyên N (1 <= N <= 10^8).",
        "output_format": "In 'YES' hoặc 'NO'.",
        "constraints": [
            "1 <= N <= 10^8",
            "Thời gian chạy tối đa: 3.0s"
        ],
        "examples": [
            {
                "input": "6",
                "output": "YES",
                "explanation": "Các ước số thực sự của 6 là 1, 2, 3. Tổng 1 + 2 + 3 = 6. Do đó 6 là số hoàn hảo."
            },
            {
                "input": "10",
                "output": "NO",
                "explanation": "Các ước số thực sự của 10 là 1, 2, 5. Tổng 1 + 2 + 5 = 8 != 10."
            }
        ],
        "hints": [
            "Số 1 không có ước số thực sự khác 1 nên không phải số hoàn hảo.",
            "Duyệt các số i từ 1 đến căn bậc hai của N (i * i <= N).",
            "Nếu N % i == 0, cộng i và N // i vào tổng các ước (tránh cộng 2 lần khi i * i == N và không cộng N)."
        ],
        "tags": ["math", "loops", "divisors", "mbpp"],
        "starter_code": "n = int(input())\n\n# Tính tổng các ước số thực sự của n và kiểm tra\n",
        "reference_solution": "n = int(input())\nif n <= 1:\n    print(\"NO\")\nelse:\n    total = 1\n    i = 2\n    while i * i <= n:\n        if n % i == 0:\n            total += i\n            if i * i != n:\n                total += n // i\n        i += 1\n    if total == n:\n        print(\"YES\")\n    else:\n        print(\"NO\")\n",
        "version": 1,
        "grader_version": 1,
        "time_limit": 3,
        "test_cases": [
            {"input": "6\n", "expected_output": "YES", "public": True, "is_hidden": False, "weight": 1},
            {"input": "10\n", "expected_output": "NO", "public": True, "is_hidden": False, "weight": 1},
            {"input": "28\n", "expected_output": "YES", "public": False, "is_hidden": True, "weight": 1},
            {"input": "496\n", "expected_output": "YES", "public": False, "is_hidden": True, "weight": 1},
            {"input": "8128\n", "expected_output": "YES", "public": False, "is_hidden": True, "weight": 1},
            {"input": "1\n", "expected_output": "NO", "public": False, "is_hidden": True, "weight": 1},
            {"input": "12\n", "expected_output": "NO", "public": False, "is_hidden": True, "weight": 1},
            {"input": "100\n", "expected_output": "NO", "public": False, "is_hidden": True, "weight": 1}
        ]
    },

    # ----------------------------------------------------
    # EX-PY-032: Đảo ngược số nguyên (Reverse Integer)
    # ----------------------------------------------------
    {
        "id": "ex-py-032",
        "title": "Đảo ngược số nguyên (Reverse Integer)",
        "chapter_id": "ch-02",
        "topic": "Toán học và Số học",
        "difficulty": "Dễ",
        "description": "Đọc một số nguyên N (có thể âm, dương hoặc bằng 0). Hãy đảo ngược các chữ số của N.\nQuy tắc:\n- Nếu N là số âm, dấu âm '-' vẫn được giữ ở đầu kết quả.\n- Các chữ số 0 vô nghĩa ở đầu sau khi đảo ngược phải được loại bỏ (ví dụ: 120 -> 21; -500 -> -5).\n- Nếu N = 0, kết quả là 0.\n\nĐầu vào: Một dòng chứa số nguyên N.\nĐầu ra: In ra số nguyên sau khi đảo ngược.",
        "input_format": "Một dòng chứa số nguyên N (-10^9 <= N <= 10^9).",
        "output_format": "In số nguyên sau khi đảo ngược.",
        "constraints": [
            "-10^9 <= N <= 10^9",
            "Thời gian chạy tối đa: 3.0s"
        ],
        "examples": [
            {
                "input": "1234",
                "output": "4321",
                "explanation": "Đảo ngược các chữ số của 1234 được 4321."
            },
            {
                "input": "-560",
                "output": "-65",
                "explanation": "Dấu âm giữ nguyên, đảo 560 được 065 -> loại số 0 đầu được -65."
            }
        ],
        "hints": [
            "Xét dấu của số N bằng biến is_negative = (n < 0).",
            "Chuyển trị tuyệt đối abs(n) thành chuỗi và đảo ngược chuỗi bằng str(abs(n))[::-1].",
            "Chuyển lại về kiểu int để tự động loại bỏ các số 0 ở đầu, rồi nhân với -1 nếu số ban đầu âm."
        ],
        "tags": ["math", "modulo", "loops"],
        "starter_code": "n = int(input())\n\n# Đảo ngược số nguyên n và in kết quả\n",
        "reference_solution": "n = int(input())\nif n == 0:\n    print(0)\nelse:\n    sign = -1 if n < 0 else 1\n    rev = int(str(abs(n))[::-1])\n    print(sign * rev)\n",
        "version": 1,
        "grader_version": 1,
        "time_limit": 3,
        "test_cases": [
            {"input": "1234\n", "expected_output": "4321", "public": True, "is_hidden": False, "weight": 1},
            {"input": "-560\n", "expected_output": "-65", "public": True, "is_hidden": False, "weight": 1},
            {"input": "0\n", "expected_output": "0", "public": False, "is_hidden": True, "weight": 1},
            {"input": "-9\n", "expected_output": "-9", "public": False, "is_hidden": True, "weight": 1},
            {"input": "1000\n", "expected_output": "1", "public": False, "is_hidden": True, "weight": 1},
            {"input": "-12003\n", "expected_output": "-30021", "public": False, "is_hidden": True, "weight": 1},
            {"input": "987654321\n", "expected_output": "123456789", "public": False, "is_hidden": True, "weight": 1},
            {"input": "-102\n", "expected_output": "-201", "public": False, "is_hidden": True, "weight": 1}
        ]
    },

    # ----------------------------------------------------
    # EX-PY-033: [Thử thách gỡ lỗi] Đếm bit 1 nhị phân (Brian Kernighan Bug - QuixBugs bitcount)
    # ----------------------------------------------------
    {
        "id": "ex-py-033",
        "title": "[Thử thách gỡ lỗi] Đếm số bit 1 trong biểu diễn nhị phân",
        "chapter_id": "ch-03",
        "topic": "Thử thách sửa lỗi",
        "difficulty": "Dễ",
        "description": "Trong một bài tập thực hành, một bạn sinh viên cài đặt thuật toán Brian Kernighan để đếm số lượng bit 1 trong biểu diễn nhị phân của số nguyên không âm N.\nTuy nhiên, chương trình bị lỗi lặp vô hạn (hoặc tính sai kết quả) do dùng nhầm toán tử bit.\nHãy phân tích đoạn code được cung cấp sẵn, tìm ra toán tử bị sai và sửa lại để chương trình chạy đúng.\n\nĐầu vào: Một dòng chứa số nguyên không âm N.\nĐầu ra: In ra số lượng bit 1 trong biểu diễn nhị phân của N.",
        "input_format": "Một dòng duy nhất chứa số nguyên N (0 <= N <= 10^9).",
        "output_format": "Một số nguyên duy nhất là số bit 1.",
        "constraints": [
            "0 <= N <= 10^9",
            "Thời gian chạy tối đa: 3.0s"
        ],
        "examples": [
            {
                "input": "13",
                "output": "3",
                "explanation": "Số 13 trong hệ nhị phân là 1101_2, có đúng 3 bit 1."
            },
            {
                "input": "0",
                "output": "0",
                "explanation": "Số 0 có 0 bit 1."
            }
        ],
        "hints": [
            "Thuật toán Brian Kernighan ở mỗi bước cần xóa đi bit 1 có trọng số thấp nhất của n.",
            "Phép toán n & (n - 1) sẽ biến bit 1 thấp nhất thành 0.",
            "Hãy kiểm tra dòng lệnh 'n ^= n - 1' trong starter_code: phép XOR (^) không xóa bit 1 mà làm đảo các bit thấp; cần đổi thành phép AND (&): 'n &= n - 1'."
        ],
        "tags": ["debugging", "bitwise", "quixbugs"],
        "starter_code": "def bitcount(n):\n    count = 0\n    while n:\n        # BUG: Sinh viên dùng nhầm toán tử phép toán bit khiến vòng lặp chạy sai\n        n ^= n - 1\n        count += 1\n    return count\n\nn = int(input())\nprint(bitcount(n))\n",
        "reference_solution": "def bitcount(n):\n    count = 0\n    while n:\n        n &= n - 1\n        count += 1\n    return count\n\nn = int(input())\nprint(bitcount(n))\n",
        "version": 1,
        "grader_version": 1,
        "time_limit": 3,
        "test_cases": [
            {"input": "13\n", "expected_output": "3", "public": True, "is_hidden": False, "weight": 1},
            {"input": "0\n", "expected_output": "0", "public": True, "is_hidden": False, "weight": 1},
            {"input": "1\n", "expected_output": "1", "public": False, "is_hidden": True, "weight": 1},
            {"input": "7\n", "expected_output": "3", "public": False, "is_hidden": True, "weight": 1},
            {"input": "128\n", "expected_output": "1", "public": False, "is_hidden": True, "weight": 1},
            {"input": "255\n", "expected_output": "8", "public": False, "is_hidden": True, "weight": 1},
            {"input": "1023\n", "expected_output": "10", "public": False, "is_hidden": True, "weight": 1},
            {"input": "1000000\n", "expected_output": "7", "public": False, "is_hidden": True, "weight": 1}
        ]
    },

    # ----------------------------------------------------
    # EX-PY-034: [Thử thách gỡ lỗi] Ước số chung lớn nhất Euclid (GCD Bug - QuixBugs gcd)
    # ----------------------------------------------------
    {
        "id": "ex-py-034",
        "title": "[Thử thách gỡ lỗi] Ước số chung lớn nhất (Thuật toán Euclid)",
        "chapter_id": "ch-02",
        "topic": "Thử thách sửa lỗi",
        "difficulty": "Dễ",
        "description": "Thuật toán Euclid tìm ước số chung lớn nhất (GCD) của hai số nguyên dương a và b dựa trên tính chất:\n- Nếu b == 0 thì gcd(a, b) = a.\n- Ngược lại gcd(a, b) = gcd(b, a % b).\nMột sinh viên viết hàm đệ quy nhưng truyền sai thứ tự tham số khiến chương trình bị đệ quy vô hạn hoặc trả về sai kết quả.\nHãy sửa lại hàm để tính đúng ước số chung lớn nhất.\n\nĐầu vào: Một dòng chứa hai số nguyên dương a và b.\nĐầu ra: In ra ước số chung lớn nhất của a và b.",
        "input_format": "Một dòng chứa hai số nguyên dương a và b (1 <= a, b <= 10^9).",
        "output_format": "In ước số chung lớn nhất.",
        "constraints": [
            "1 <= a, b <= 10^9",
            "Thời gian chạy tối đa: 3.0s"
        ],
        "examples": [
            {
                "input": "24 36",
                "output": "12",
                "explanation": "Ước chung lớn nhất của 24 và 36 là 12."
            },
            {
                "input": "17 19",
                "output": "1",
                "explanation": "17 và 19 là hai số nguyên tố cùng nhau, GCD = 1."
            }
        ],
        "hints": [
            "Công thức đệ quy chuẩn của Euclid: gcd(a, b) = gcd(b, a % b).",
            "Nhìn vào dòng lệnh 'return gcd(a % b, b)' trong starter_code: số chia b và số dư a % b đang bị đảo ngược vị trí.",
            "Sửa lại thành 'return gcd(b, a % b)'."
        ],
        "tags": ["debugging", "recursion", "math", "quixbugs"],
        "starter_code": "def gcd(a, b):\n    if b == 0:\n        return a\n    else:\n        # BUG: Thứ tự đối số truyền vào hàm đệ quy bị ngược\n        return gcd(a % b, b)\n\na, b = map(int, input().split())\nprint(gcd(a, b))\n",
        "reference_solution": "def gcd(a, b):\n    if b == 0:\n        return a\n    else:\n        return gcd(b, a % b)\n\na, b = map(int, input().split())\nprint(gcd(a, b))\n",
        "version": 1,
        "grader_version": 1,
        "time_limit": 3,
        "test_cases": [
            {"input": "24 36\n", "expected_output": "12", "public": True, "is_hidden": False, "weight": 1},
            {"input": "17 19\n", "expected_output": "1", "public": True, "is_hidden": False, "weight": 1},
            {"input": "100 10\n", "expected_output": "10", "public": False, "is_hidden": True, "weight": 1},
            {"input": "13 13\n", "expected_output": "13", "public": False, "is_hidden": True, "weight": 1},
            {"input": "48 18\n", "expected_output": "6", "public": False, "is_hidden": True, "weight": 1},
            {"input": "1071 462\n", "expected_output": "21", "public": False, "is_hidden": True, "weight": 1},
            {"input": "1 500\n", "expected_output": "1", "public": False, "is_hidden": True, "weight": 1},
            {"input": "100000 25000\n", "expected_output": "25000", "public": False, "is_hidden": True, "weight": 1}
        ]
    },

    # ----------------------------------------------------
    # EX-PY-035: [Thử thách gỡ lỗi] Phân tích thừa số nguyên tố (Prime Factorization Bug - QuixBugs get_factors)
    # ----------------------------------------------------
    {
        "id": "ex-py-035",
        "title": "[Thử thách gỡ lỗi] Phân tích số nguyên ra thừa số nguyên tố",
        "chapter_id": "ch-06",
        "topic": "Thử thách sửa lỗi",
        "difficulty": "Khó",
        "description": "Chương trình phân tích số nguyên N (N >= 2) thành danh sách các thừa số nguyên tố theo thứ tự tăng dần.\nMột bạn sinh viên cài đặt thuật toán nhưng khi gặp số nguyên tố (hoặc thừa số nguyên tố cuối cùng sau vòng lặp) thì hàm lại trả về danh sách rỗng thay vì thừa số nguyên tố đó.\nHãy tìm và sửa lỗi logic này trong hàm get_factors.\n\nĐầu vào: Một dòng chứa số nguyên N (N >= 2).\nĐầu ra: In các thừa số nguyên tố cách nhau bởi một dấu cách.",
        "input_format": "Một dòng duy nhất chứa số nguyên N (2 <= N <= 10^9).",
        "output_format": "In dãy thừa số nguyên tố tăng dần cách nhau bởi dấu cách.",
        "constraints": [
            "2 <= N <= 10^9",
            "Thời gian chạy tối đa: 3.0s"
        ],
        "examples": [
            {
                "input": "100",
                "output": "2 2 5 5",
                "explanation": "100 = 2 * 2 * 5 * 5."
            },
            {
                "input": "13",
                "output": "13",
                "explanation": "13 là số nguyên tố nên thừa số của nó là chính nó."
            }
        ],
        "hints": [
            "Khi n không chia hết cho bất kỳ số nào từ 2 đến căn bậc hai của n, bản thân n là một số nguyên tố.",
            "Trong starter_code, ở cuối hàm bạn sinh viên viết 'return []' khi vòng lặp kết thúc mà n > 1.",
            "Sửa 'return []' thành 'return [n]' để giữ lại thừa số nguyên tố cuối cùng."
        ],
        "tags": ["debugging", "math", "primes", "quixbugs"],
        "starter_code": "def get_factors(n):\n    if n == 1:\n        return []\n    for i in range(2, int(n ** 0.5) + 1):\n        if n % i == 0:\n            return [i] + get_factors(n // i)\n    # BUG: Khi n là số nguyên tố (hoặc phần còn lại là số nguyên tố), trả về [] làm mất thừa số cuối\n    return []\n\nn = int(input())\nprint(*get_factors(n))\n",
        "reference_solution": "def get_factors(n):\n    if n == 1:\n        return []\n    for i in range(2, int(n ** 0.5) + 1):\n        if n % i == 0:\n            return [i] + get_factors(n // i)\n    return [n]\n\nn = int(input())\nprint(*get_factors(n))\n",
        "version": 1,
        "grader_version": 1,
        "time_limit": 3,
        "test_cases": [
            {"input": "100\n", "expected_output": "2 2 5 5", "public": True, "is_hidden": False, "weight": 1},
            {"input": "13\n", "expected_output": "13", "public": True, "is_hidden": False, "weight": 1},
            {"input": "2\n", "expected_output": "2", "public": False, "is_hidden": True, "weight": 1},
            {"input": "18\n", "expected_output": "2 3 3", "public": False, "is_hidden": True, "weight": 1},
            {"input": "84\n", "expected_output": "2 2 3 7", "public": False, "is_hidden": True, "weight": 1},
            {"input": "97\n", "expected_output": "97", "public": False, "is_hidden": True, "weight": 1},
            {"input": "256\n", "expected_output": "2 2 2 2 2 2 2 2", "public": False, "is_hidden": True, "weight": 1},
            {"input": "1001\n", "expected_output": "7 11 13", "public": False, "is_hidden": True, "weight": 1}
        ]
    },

    # ----------------------------------------------------
    # EX-PY-036: [Thử thách gỡ lỗi] Đoạn con có tổng lớn nhất (Kadane Bug - QuixBugs max_sublist_sum)
    # ----------------------------------------------------
    {
        "id": "ex-py-036",
        "title": "[Thử thách gỡ lỗi] Tổng đoạn con liên tiếp lớn nhất (Kadane's Algorithm)",
        "chapter_id": "ch-06",
        "topic": "Thử thách sửa lỗi",
        "difficulty": "Khó",
        "description": "Thuật toán Kadane tìm đoạn con liên tiếp có tổng lớn nhất trong mảng số nguyên.\nTuy nhiên, đoạn code dưới đây cộng dồn liên tục mà quên reset tổng cục bộ về 0 khi tổng tạm thời bị âm, dẫn đến việc các phần tử âm kéo giảm kết quả của các đoạn sau.\nHãy sửa lại thuật toán để tìm được tổng đoạn con lớn nhất (kết quả >= 0 nếu chọn đoạn rỗng).\n\nĐầu vào:\n- Dòng 1: Số nguyên N.\n- Dòng 2: N số nguyên của mảng A.\n\nĐầu ra: In ra giá trị tổng lớn nhất của đoạn con liên tiếp.",
        "input_format": "Dòng 1: số nguyên N (1 <= N <= 10^5). Dòng 2: N số nguyên.",
        "output_format": "In một số nguyên duy nhất là tổng đoạn con lớn nhất.",
        "constraints": [
            "1 <= N <= 10^5",
            "-10^6 <= A[i] <= 10^6",
            "Thời gian chạy tối đa: 3.0s"
        ],
        "examples": [
            {
                "input": "8\n-2 1 -3 4 -1 2 1 -5",
                "output": "6",
                "explanation": "Đoạn con liên tiếp [4, -1, 2, 1] có tổng lớn nhất là 6."
            },
            {
                "input": "4\n-1 -2 -3 -4",
                "output": "0",
                "explanation": "Tất cả các số đều âm, chọn đoạn con rỗng có tổng là 0."
            }
        ],
        "hints": [
            "Nguyên lý Kadane: Nếu tổng tích lũy max_ending_here bị âm, ta nên bắt đầu một đoạn mới với tổng 0.",
            "Trong starter_code: max_ending_here = max_ending_here + x không có giới hạn dưới bằng 0.",
            "Sửa thành: max_ending_here = max(0, max_ending_here + x)."
        ],
        "tags": ["debugging", "dynamic-programming", "array", "quixbugs"],
        "starter_code": "def max_sublist_sum(arr):\n    max_so_far = 0\n    max_ending_here = 0\n    for x in arr:\n        # BUG: Quên reset về 0 khi tổng cục bộ bị âm\n        max_ending_here = max_ending_here + x\n        max_so_far = max(max_so_far, max_ending_here)\n    return max_so_far\n\nn = int(input())\narr = list(map(int, input().split()))\nprint(max_sublist_sum(arr))\n",
        "reference_solution": "def max_sublist_sum(arr):\n    max_so_far = 0\n    max_ending_here = 0\n    for x in arr:\n        max_ending_here = max(0, max_ending_here + x)\n        max_so_far = max(max_so_far, max_ending_here)\n    return max_so_far\n\nn = int(input())\narr = list(map(int, input().split()))\nprint(max_sublist_sum(arr))\n",
        "version": 1,
        "grader_version": 1,
        "time_limit": 3,
        "test_cases": [
            {"input": "8\n-2 1 -3 4 -1 2 1 -5\n", "expected_output": "6", "public": True, "is_hidden": False, "weight": 1},
            {"input": "4\n-1 -2 -3 -4\n", "expected_output": "0", "public": True, "is_hidden": False, "weight": 1},
            {"input": "5\n1 2 3 4 5\n", "expected_output": "15", "public": False, "is_hidden": True, "weight": 1},
            {"input": "6\n4 -1 2 1 -5 4\n", "expected_output": "6", "public": False, "is_hidden": True, "weight": 1},
            {"input": "7\n-3 10 -2 5 -10 8 2\n", "expected_output": "13", "public": False, "is_hidden": True, "weight": 1},
            {"input": "1\n-10\n", "expected_output": "0", "public": False, "is_hidden": True, "weight": 1},
            {"input": "1\n42\n", "expected_output": "42", "public": False, "is_hidden": True, "weight": 1},
            {"input": "5\n-5 10 -2 20 -30\n", "expected_output": "28", "public": False, "is_hidden": True, "weight": 1}
        ]
    },

    # ----------------------------------------------------
    # EX-PY-037: [Thử thách gỡ lỗi] Sắp xếp nhanh QuickSort (Duplicate Pivot Bug - QuixBugs quicksort)
    # ----------------------------------------------------
    {
        "id": "ex-py-037",
        "title": "[Thử thách gỡ lỗi] Sắp xếp nhanh (QuickSort với phần tử trùng lặp)",
        "chapter_id": "ch-05",
        "topic": "Thử thách sửa lỗi",
        "difficulty": "Khó",
        "description": "Thuật toán sắp xếp nhanh (QuickSort) chia mảng thành các nhánh nhỏ hơn pivot và lớn hơn pivot.\nTuy nhiên, khi mảng đầu vào có nhiều phần tử có giá trị bằng nhau, điều kiện lọc nhánh 'x > pivot' đã vô tình loại bỏ tất cả các phần tử trùng lặp với pivot, làm mất dữ liệu của mảng!\nHãy tìm dòng lệnh phân chia và sửa lại để không làm mất phần tử trùng lặp.\n\nĐầu vào:\n- Dòng 1: Số nguyên N.\n- Dòng 2: N số nguyên cách nhau bởi dấu cách.\n\nĐầu ra: In mảng đã sắp xếp tăng dần trên một dòng.",
        "input_format": "Dòng 1: N (1 <= N <= 10^4). Dòng 2: N số nguyên.",
        "output_format": "In N số đã sắp xếp tăng dần cách nhau bởi dấu cách.",
        "constraints": [
            "1 <= N <= 10^4",
            "-10^9 <= A[i] <= 10^9",
            "Thời gian chạy tối đa: 3.0s"
        ],
        "examples": [
            {
                "input": "5\n3 1 3 2 1",
                "output": "1 1 2 3 3",
                "explanation": "Mảng có các số trùng nhau: hai số 1 và hai số 3. Khi sắp xếp đúng, cả hai số trùng nhau phải được giữ lại."
            },
            {
                "input": "4\n5 2 8 1",
                "output": "1 2 5 8",
                "explanation": "Mảng không có phần tử trùng, sắp xếp tăng dần."
            }
        ],
        "hints": [
            "Quan sát cách chia nhánh: lesser = [x for x in arr[1:] if x < pivot].",
            "Ở nhánh lớn hơn: greater = [x for x in arr[1:] if x > pivot] -> Những phần tử bằng pivot trong arr[1:] đã đi đâu?",
            "Cần sửa điều kiện nhánh greater thành 'x >= pivot' (hoặc gom riêng mảng equals) để giữ lại các phần tử trùng lặp."
        ],
        "tags": ["debugging", "sorting", "recursion", "quixbugs"],
        "starter_code": "def quicksort(arr):\n    if not arr:\n        return []\n    pivot = arr[0]\n    lesser = quicksort([x for x in arr[1:] if x < pivot])\n    # BUG: Điều kiện x > pivot làm mất tất cả phần tử bằng pivot trong arr[1:]\n    greater = quicksort([x for x in arr[1:] if x > pivot])\n    return lesser + [pivot] + greater\n\nn = int(input())\narr = list(map(int, input().split()))\nprint(*quicksort(arr))\n",
        "reference_solution": "def quicksort(arr):\n    if not arr:\n        return []\n    pivot = arr[0]\n    lesser = quicksort([x for x in arr[1:] if x < pivot])\n    greater = quicksort([x for x in arr[1:] if x >= pivot])\n    return lesser + [pivot] + greater\n\nn = int(input())\narr = list(map(int, input().split()))\nprint(*quicksort(arr))\n",
        "version": 1,
        "grader_version": 1,
        "time_limit": 3,
        "test_cases": [
            {"input": "5\n3 1 3 2 1\n", "expected_output": "1 1 2 3 3", "public": True, "is_hidden": False, "weight": 1},
            {"input": "4\n5 2 8 1\n", "expected_output": "1 2 5 8", "public": True, "is_hidden": False, "weight": 1},
            {"input": "1\n99\n", "expected_output": "99", "public": False, "is_hidden": True, "weight": 1},
            {"input": "6\n4 4 4 4 4 4\n", "expected_output": "4 4 4 4 4 4", "public": False, "is_hidden": True, "weight": 1},
            {"input": "7\n10 7 8 9 1 5 7\n", "expected_output": "1 5 7 7 8 9 10", "public": False, "is_hidden": True, "weight": 1},
            {"input": "5\n-5 -1 -3 -2 -4\n", "expected_output": "-5 -4 -3 -2 -1", "public": False, "is_hidden": True, "weight": 1},
            {"input": "8\n2 1 2 1 2 1 2 1\n", "expected_output": "1 1 1 1 2 2 2 2", "public": False, "is_hidden": True, "weight": 1},
            {"input": "6\n100 0 -50 50 -100 0\n", "expected_output": "-100 -50 0 0 50 100", "public": False, "is_hidden": True, "weight": 1}
        ]
    },

    # ----------------------------------------------------
    # EX-PY-038: [Thử thách gỡ lỗi] Tam giác Pascal (Off-by-one Boundary Bug - QuixBugs pascal)
    # ----------------------------------------------------
    {
        "id": "ex-py-038",
        "title": "[Thử thách gỡ lỗi] Tam giác Pascal (Lỗi biên hàng và cột)",
        "chapter_id": "ch-04",
        "topic": "Thử thách sửa lỗi",
        "difficulty": "Trung bình",
        "description": "Tam giác Pascal có quy tắc: hai biên ngoài luôn là 1, và mỗi phần tử bên trong bằng tổng hai phần tử ngay phía trên nó.\nHàng thứ r (bắt đầu từ r = 0) có r + 1 phần tử (từ cột c = 0 đến cột c = r).\nTuy nhiên trong đoạn code dưới đây, vòng lặp tạo hàng bị lỗi cận biên range(0, r) nên luôn bỏ sót phần tử 1 cuối cùng ở mỗi hàng!\nHãy sửa lại vòng lặp để sinh ra đúng N hàng của tam giác Pascal.\n\nĐầu vào: Một số nguyên dương N (1 <= N <= 20).\nĐầu ra: In ra N hàng của tam giác Pascal, mỗi hàng trên một dòng, các số cách nhau bởi dấu cách.",
        "input_format": "Một dòng duy nhất chứa số nguyên N (1 <= N <= 20).",
        "output_format": "In N dòng, mỗi dòng chứa các số của hàng tương ứng.",
        "constraints": [
            "1 <= N <= 20",
            "Thời gian chạy tối đa: 3.0s"
        ],
        "examples": [
            {
                "input": "4",
                "output": "1\n1 1\n1 2 1\n1 3 3 1",
                "explanation": "4 hàng đầu tiên của tam giác Pascal."
            },
            {
                "input": "1",
                "output": "1",
                "explanation": "Hàng đầu tiên chỉ có số 1."
            }
        ],
        "hints": [
            "Hàng r cần có các cột từ c = 0 đến c = r (tổng cộng r + 1 cột).",
            "Hàm range(0, r) chỉ chạy từ 0 đến r - 1, bị thiếu mất cột cuối cùng r.",
            "Sửa 'for c in range(0, r):' thành 'for c in range(0, r + 1):'."
        ],
        "tags": ["debugging", "matrix", "loops", "quixbugs"],
        "starter_code": "def pascal(n):\n    rows = [[1]]\n    for r in range(1, n):\n        row = []\n        # BUG: range(0, r) chỉ lặp đến r - 1, bỏ sót phần tử cột cuối cùng của hàng r\n        for c in range(0, r):\n            upleft = rows[r - 1][c - 1] if c > 0 else 0\n            upright = rows[r - 1][c] if c < r else 0\n            row.append(upleft + upright)\n        rows.append(row)\n    return rows\n\nn = int(input())\nfor r in pascal(n):\n    print(*r)\n",
        "reference_solution": "def pascal(n):\n    rows = [[1]]\n    for r in range(1, n):\n        row = []\n        for c in range(0, r + 1):\n            upleft = rows[r - 1][c - 1] if c > 0 else 0\n            upright = rows[r - 1][c] if c < r else 0\n            row.append(upleft + upright)\n        rows.append(row)\n    return rows\n\nn = int(input())\nfor r in pascal(n):\n    print(*r)\n",
        "version": 1,
        "grader_version": 1,
        "time_limit": 3,
        "test_cases": [
            {"input": "4\n", "expected_output": "1\n1 1\n1 2 1\n1 3 3 1", "public": True, "is_hidden": False, "weight": 1},
            {"input": "1\n", "expected_output": "1", "public": True, "is_hidden": False, "weight": 1},
            {"input": "2\n", "expected_output": "1\n1 1", "public": False, "is_hidden": True, "weight": 1},
            {"input": "3\n", "expected_output": "1\n1 1\n1 2 1", "public": False, "is_hidden": True, "weight": 1},
            {"input": "5\n", "expected_output": "1\n1 1\n1 2 1\n1 3 3 1\n1 4 6 4 1", "public": False, "is_hidden": True, "weight": 1},
            {"input": "6\n", "expected_output": "1\n1 1\n1 2 1\n1 3 3 1\n1 4 6 4 1\n1 5 10 10 5 1", "public": False, "is_hidden": True, "weight": 1},
            {"input": "7\n", "expected_output": "1\n1 1\n1 2 1\n1 3 3 1\n1 4 6 4 1\n1 5 10 10 5 1\n1 6 15 20 15 6 1", "public": False, "is_hidden": True, "weight": 1},
            {"input": "8\n", "expected_output": "1\n1 1\n1 2 1\n1 3 3 1\n1 4 6 4 1\n1 5 10 10 5 1\n1 6 15 20 15 6 1\n1 7 21 35 35 21 7 1", "public": False, "is_hidden": True, "weight": 1}
        ]
    },

    # ----------------------------------------------------
    # EX-PY-039: [Thử thách gỡ lỗi] Sàng nguyên tố Eratosthenes (Quantifier Inversion Bug - QuixBugs sieve)
    # ----------------------------------------------------
    {
        "id": "ex-py-039",
        "title": "[Thử thách gỡ lỗi] Sàng nguyên tố Eratosthenes (Lỗi đảo logic)",
        "chapter_id": "ch-06",
        "topic": "Thử thách sửa lỗi",
        "difficulty": "Khó",
        "description": "Hàm sieve(max_val) tìm tất cả các số nguyên tố nhỏ hơn hoặc bằng max_val.\nMột số n là số nguyên tố khi và chỉ khi nó không chia hết cho TẤT CẢ các số nguyên tố p đã tìm thấy trước đó (tức là n % p > 0 với MỌI p).\nTuy nhiên, đoạn code dưới đây lại dùng hàm 'any()' thay vì 'all()', dẫn đến việc một số hợp số như 9 (chia hết cho 3 nhưng không chia hết cho 2) bị nhận nhầm là số nguyên tố!\nHãy tìm và sửa lỗi logic này.\n\nĐầu vào: Một số nguyên dương max_val (2 <= max_val <= 1000).\nĐầu ra: In các số nguyên tố cách nhau bởi dấu cách.",
        "input_format": "Một dòng chứa số nguyên max_val (2 <= max_val <= 1000).",
        "output_format": "In dãy số nguyên tố tăng dần cách nhau bởi dấu cách.",
        "constraints": [
            "2 <= max_val <= 1000",
            "Thời gian chạy tối đa: 3.0s"
        ],
        "examples": [
            {
                "input": "10",
                "output": "2 3 5 7",
                "explanation": "Các số nguyên tố <= 10 là 2, 3, 5, 7. Các hợp số 4, 6, 8, 9, 10 bị loại bỏ."
            },
            {
                "input": "2",
                "output": "2",
                "explanation": "Chỉ có số 2 là số nguyên tố duy nhất."
            }
        ],
        "hints": [
            "Điều kiện để n là số nguyên tố: n % p > 0 với MỌI số nguyên tố p trong danh sách primes.",
            "Hàm any(...) trả về True chỉ cần có ít nhất một số p thỏa mãn; số 9 có 9 % 2 > 0 nên any(...) trả về True và 9 bị coi là số nguyên tố!",
            "Sửa 'any(...)' thành 'all(n % p > 0 for p in primes)'."
        ],
        "tags": ["debugging", "math", "primes", "quixbugs"],
        "starter_code": "def sieve(max_val):\n    primes = []\n    for n in range(2, max_val + 1):\n        # BUG: any(...) nhận nhầm hợp số (như 9, 15) là số nguyên tố vì 9 không chia hết cho 2\n        if any(n % p > 0 for p in primes) or not primes:\n            primes.append(n)\n    return primes\n\nmax_val = int(input())\nprint(*sieve(max_val))\n",
        "reference_solution": "def sieve(max_val):\n    primes = []\n    for n in range(2, max_val + 1):\n        if all(n % p > 0 for p in primes):\n            primes.append(n)\n    return primes\n\nmax_val = int(input())\nprint(*sieve(max_val))\n",
        "version": 1,
        "grader_version": 1,
        "time_limit": 3,
        "test_cases": [
            {"input": "10\n", "expected_output": "2 3 5 7", "public": True, "is_hidden": False, "weight": 1},
            {"input": "2\n", "expected_output": "2", "public": True, "is_hidden": False, "weight": 1},
            {"input": "20\n", "expected_output": "2 3 5 7 11 13 17 19", "public": False, "is_hidden": True, "weight": 1},
            {"input": "30\n", "expected_output": "2 3 5 7 11 13 17 19 23 29", "public": False, "is_hidden": True, "weight": 1},
            {"input": "5\n", "expected_output": "2 3 5", "public": False, "is_hidden": True, "weight": 1},
            {"input": "15\n", "expected_output": "2 3 5 7 11 13", "public": False, "is_hidden": True, "weight": 1},
            {"input": "50\n", "expected_output": "2 3 5 7 11 13 17 19 23 29 31 37 41 43 47", "public": False, "is_hidden": True, "weight": 1},
            {"input": "3\n", "expected_output": "2 3", "public": False, "is_hidden": True, "weight": 1}
        ]
    },

    # ----------------------------------------------------
    # EX-PY-040: [Thử thách gỡ lỗi] Chuyển đổi hệ cơ số (String Concatenation Order Bug - QuixBugs to_base)
    # ----------------------------------------------------
    {
        "id": "ex-py-040",
        "title": "[Thử thách gỡ lỗi] Chuyển đổi số nguyên sang hệ cơ số bất kỳ",
        "chapter_id": "ch-03",
        "topic": "Thử thách sửa lỗi",
        "difficulty": "Dễ",
        "description": "Hàm to_base(num, b) chuyển đổi một số nguyên dương num sang hệ cơ số b (với 2 <= b <= 36) sử dụng bảng chữ cái gồm 10 chữ số và 26 chữ cái tiếng Anh in hoa.\nTrong phép chia liên tiếp cho cơ số b, chữ số đầu tiên nhận được là chữ số hàng đơn vị (hàng thấp nhất), do đó các chữ số tính sau phải được ghép vào bên trái của chuỗi kết quả.\nTuy nhiên đoạn code dưới đây lại cộng chuỗi xuôi: `result = result + alphabet[i]`, làm chuỗi kết quả bị đảo ngược hoàn toàn!\nHãy tìm và sửa phép ghép chuỗi.\n\nĐầu vào: Một dòng chứa hai số nguyên num và b.\nĐầu ra: In ra biểu diễn của num trong hệ cơ số b.",
        "input_format": "Một dòng chứa hai số nguyên num và b (1 <= num <= 10^9, 2 <= b <= 36).",
        "output_format": "In chuỗi kết quả chuyển đổi cơ số.",
        "constraints": [
            "1 <= num <= 10^9",
            "2 <= b <= 36",
            "Thời gian chạy tối đa: 3.0s"
        ],
        "examples": [
            {
                "input": "31 16",
                "output": "1F",
                "explanation": "31 trong hệ thập lục phân (hex) là 1F."
            },
            {
                "input": "10 2",
                "output": "1010",
                "explanation": "10 trong hệ nhị phân là 1010."
            }
        ],
        "hints": [
            "Các số dư sau mỗi phép chia num % b tương ứng từ chữ số hàng thấp đến hàng cao.",
            "Vì vậy chữ số mới tìm thấy cần đặt ở phía trước (bên trái) của chuỗi kết quả.",
            "Sửa 'result = result + alphabet[i]' thành 'result = alphabet[i] + result'."
        ],
        "tags": ["debugging", "string", "base-conversion", "quixbugs"],
        "starter_code": "def to_base(num, b):\n    result = \"\"\n    alphabet = \"0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ\"\n    while num > 0:\n        i = num % b\n        num = num // b\n        # BUG: Ghép chuỗi xuôi làm đảo ngược thứ tự chữ số\n        result = result + alphabet[i]\n    return result\n\nnum, b = map(int, input().split())\nprint(to_base(num, b))\n",
        "reference_solution": "def to_base(num, b):\n    result = \"\"\n    alphabet = \"0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ\"\n    while num > 0:\n        i = num % b\n        num = num // b\n        result = alphabet[i] + result\n    return result\n\nnum, b = map(int, input().split())\nprint(to_base(num, b))\n",
        "version": 1,
        "grader_version": 1,
        "time_limit": 3,
        "test_cases": [
            {"input": "31 16\n", "expected_output": "1F", "public": True, "is_hidden": False, "weight": 1},
            {"input": "10 2\n", "expected_output": "1010", "public": True, "is_hidden": False, "weight": 1},
            {"input": "255 16\n", "expected_output": "FF", "public": False, "is_hidden": True, "weight": 1},
            {"input": "7 8\n", "expected_output": "7", "public": False, "is_hidden": True, "weight": 1},
            {"input": "64 8\n", "expected_output": "100", "public": False, "is_hidden": True, "weight": 1},
            {"input": "1 2\n", "expected_output": "1", "public": False, "is_hidden": True, "weight": 1},
            {"input": "43 16\n", "expected_output": "2B", "public": False, "is_hidden": True, "weight": 1},
            {"input": "1234 10\n", "expected_output": "1234", "public": False, "is_hidden": True, "weight": 1}
        ]
    }
]

def verify_exercises(exercises):
    print("Bắt đầu kiểm thử toàn bộ 16 reference_solution mới...")
    with tempfile.TemporaryDirectory() as td:
        tmp_path = Path(td) / "ref.py"
        for ex in exercises:
            tmp_path.write_text(ex["reference_solution"], encoding="utf-8")
            for idx, tc in enumerate(ex["test_cases"], 1):
                res = subprocess.run(
                    [sys.executable, "-I", "-S", "-X", "utf8", str(tmp_path)],
                    input=tc["input"], capture_output=True, text=True, encoding="utf-8", timeout=3
                )
                if res.returncode != 0:
                    print(f"LỖI {ex['id']} test {idx}: code exited {res.returncode}")
                    print(res.stderr)
                    sys.exit(1)
                actual = res.stdout.strip().replace("\r\n", "\n")
                expected = tc["expected_output"].strip().replace("\r\n", "\n")
                if actual != expected:
                    print(f"LỖI {ex['id']} test {idx}:")
                    print(f"  Input: {tc['input']!r}")
                    print(f"  Expected: {expected!r}")
                    print(f"  Actual:   {actual!r}")
                    sys.exit(1)
            print(f"  [PASS] {ex['id']}: {ex['title']} (8/8 test cases)")
    print("Tất cả 16 bài tập mới đều PASS 100% test cases!")

if __name__ == "__main__":
    verify_exercises(new_exercises)

    # Đọc exercises.json hiện có
    with open(EXERCISES_FILE, "r", encoding="utf-8") as f:
        existing = json.load(f)
    print(f"Số bài tập hiện tại trong exercises.json: {len(existing)}")

    # Giữ lại các bài từ 1-24, sau đó thêm 16 bài mới (25-40)
    existing_24 = [e for e in existing if int(e["id"].split("-")[-1]) <= 24]
    combined = existing_24 + new_exercises
    print(f"Số bài sau khi làm giàu: {len(combined)}")

    with open(EXERCISES_FILE, "w", encoding="utf-8") as f:
        json.dump(combined, f, ensure_ascii=False, indent=2)
    print(f"Đã lưu thành công {len(combined)} bài tập vào: {EXERCISES_FILE}")
