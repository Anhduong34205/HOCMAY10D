"""
Thêm 10 bài tập nhập môn cơ bản (CS1 Fundamentals) vào kho bài tập VivaCode,
nâng tổng số bài tập từ 40 lên 50 bài tập chuẩn hóa LeetCode Style.
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXERCISES_FILE = ROOT / "backend" / "data" / "exercises.json"

cs1_exercises = [
    # ----------------------------------------------------
    # EX-PY-041: Chào hỏi người dùng (Personal Greeting)
    # ----------------------------------------------------
    {
        "id": "ex-py-041",
        "title": "Chào hỏi người dùng theo tên",
        "chapter_id": "ch-01",
        "topic": "Nhập môn Python",
        "difficulty": "Dễ",
        "description": "Bài tập nhập môn kinh điển: Đọc một dòng chứa họ và tên của người dùng từ bàn phím.\nHãy in ra câu chào mừng theo định dạng chuẩn: `Xin chao, {name}!`.\nNếu người dùng chỉ nhập khoảng trắng hoặc dòng rỗng, in ra `Xin chao!`.\n\nĐầu vào: Một dòng chứa tên người dùng.\nĐầu ra: In câu chào mừng.",
        "input_format": "Một dòng duy nhất chứa chuỗi tên (độ dài tối đa 100 ký tự).",
        "output_format": "In câu chào theo định dạng 'Xin chao, {name}!' hoặc 'Xin chao!'.",
        "constraints": [
            "Độ dài chuỗi không quá 100 ký tự.",
            "Thời gian chạy tối đa: 3.0s",
            "Bộ nhớ tối đa: 128MB"
        ],
        "examples": [
            {
                "input": "Nam",
                "output": "Xin chao, Nam!",
                "explanation": "Đọc tên 'Nam' và ghép vào mẫu câu chào mừng."
            },
            {
                "input": "Nguyen Van A",
                "output": "Xin chao, Nguyen Van A!",
                "explanation": "Tên có dấu cách vẫn được giữ nguyên đầy đủ."
            }
        ],
        "hints": [
            "Dùng hàm input().strip() để đọc dòng văn bản và loại bỏ khoảng trắng thừa hai đầu.",
            "Dùng f-string f'Xin chao, {name}!' để chèn biến name vào chuỗi.",
            "Kiểm tra if name: để xử lý trường hợp người dùng không nhập tên."
        ],
        "tags": ["input", "print", "string", "intro", "cs1"],
        "starter_code": "name = input().strip()\n\n# In câu chào mừng theo mẫu: Xin chao, {name}!\n",
        "reference_solution": "name = input().strip()\nif name:\n    print(f\"Xin chao, {name}!\")\nelse:\n    print(\"Xin chao!\")\n",
        "version": 1,
        "grader_version": 1,
        "time_limit": 3,
        "test_cases": [
            {"input": "Nam\n", "expected_output": "Xin chao, Nam!", "public": True, "is_hidden": False, "weight": 1},
            {"input": "Nguyen Van A\n", "expected_output": "Xin chao, Nguyen Van A!", "public": True, "is_hidden": False, "weight": 1},
            {"input": "VivaCode\n", "expected_output": "Xin chao, VivaCode!", "public": False, "is_hidden": True, "weight": 1},
            {"input": "Python\n", "expected_output": "Xin chao, Python!", "public": False, "is_hidden": True, "weight": 1},
            {"input": "Lan\n", "expected_output": "Xin chao, Lan!", "public": False, "is_hidden": True, "weight": 1},
            {"input": "Alice\n", "expected_output": "Xin chao, Alice!", "public": False, "is_hidden": True, "weight": 1},
            {"input": "Bob\n", "expected_output": "Xin chao, Bob!", "public": False, "is_hidden": True, "weight": 1},
            {"input": "World\n", "expected_output": "Xin chao, World!", "public": False, "is_hidden": True, "weight": 1}
        ]
    },

    # ----------------------------------------------------
    # EX-PY-042: Chu vi và diện tích hình chữ nhật
    # ----------------------------------------------------
    {
        "id": "ex-py-042",
        "title": "Tính chu vi và diện tích hình chữ nhật",
        "chapter_id": "ch-01",
        "topic": "Biểu thức toán học",
        "difficulty": "Dễ",
        "description": "Đọc hai số nguyên dương là chiều dài a và chiều rộng b của hình chữ nhật.\nHãy tính chu vi P = (a + b) * 2 và diện tích S = a * b của hình chữ nhật đó.\nIn hai kết quả trên cùng một dòng, cách nhau đúng một dấu cách.\n\nĐầu vào: Một dòng chứa hai số nguyên dương a và b.\nĐầu ra: In ra hai số P và S cách nhau bởi dấu cách.",
        "input_format": "Một dòng chứa hai số nguyên dương a và b (1 <= a, b <= 10^4).",
        "output_format": "In hai số nguyên P S cách nhau bởi dấu cách.",
        "constraints": [
            "1 <= a, b <= 10^4",
            "Thời gian chạy tối đa: 3.0s",
            "Bộ nhớ tối đa: 128MB"
        ],
        "examples": [
            {
                "input": "5 3",
                "output": "16 15",
                "explanation": "Chu vi = (5 + 3) * 2 = 16. Diện tích = 5 * 3 = 15."
            },
            {
                "input": "10 10",
                "output": "40 100",
                "explanation": "Hình vuông cạnh 10 có chu vi 40 và diện tích 100."
            }
        ],
        "hints": [
            "Đọc hai số trên một dòng bằng cách dùng map(int, input().split()).",
            "Công thức chu vi: P = (a + b) * 2.",
            "Công thức diện tích: S = a * b, in bằng print(f'{p} {s}')."
        ],
        "tags": ["math", "geometry", "intro", "cs1"],
        "starter_code": "a, b = map(int, input().split())\n\n# Tính chu vi và diện tích rồi in cách nhau một dấu cách\n",
        "reference_solution": "a, b = map(int, input().split())\np = (a + b) * 2\ns = a * b\nprint(f\"{p} {s}\")\n",
        "version": 1,
        "grader_version": 1,
        "time_limit": 3,
        "test_cases": [
            {"input": "5 3\n", "expected_output": "16 15", "public": True, "is_hidden": False, "weight": 1},
            {"input": "10 10\n", "expected_output": "40 100", "public": True, "is_hidden": False, "weight": 1},
            {"input": "1 1\n", "expected_output": "4 1", "public": False, "is_hidden": True, "weight": 1},
            {"input": "20 5\n", "expected_output": "50 100", "public": False, "is_hidden": True, "weight": 1},
            {"input": "100 50\n", "expected_output": "300 5000", "public": False, "is_hidden": True, "weight": 1},
            {"input": "7 4\n", "expected_output": "22 28", "public": False, "is_hidden": True, "weight": 1},
            {"input": "12 8\n", "expected_output": "40 96", "public": False, "is_hidden": True, "weight": 1},
            {"input": "9 2\n", "expected_output": "22 18", "public": False, "is_hidden": True, "weight": 1}
        ]
    },

    # ----------------------------------------------------
    # EX-PY-043: Chuyển đổi nhiệt độ Celsius sang Fahrenheit
    # ----------------------------------------------------
    {
        "id": "ex-py-043",
        "title": "Chuyển đổi nhiệt độ Celsius sang Fahrenheit",
        "chapter_id": "ch-01",
        "topic": "Biểu thức toán học",
        "difficulty": "Dễ",
        "description": "Trong vật lý và đời sống, nhiệt độ thường được đo bằng thang Celsius (độ C) hoặc Fahrenheit (độ F).\nCông thức chuyển đổi từ độ C sang độ F là:\n    F = C * 1.8 + 32\nCho nhiệt độ C (có thể là số âm hoặc số thực). Hãy tính và in ra nhiệt độ F tương ứng, làm tròn đúng 2 chữ số sau dấu phẩy.\n\nĐầu vào: Một dòng chứa số thực C.\nĐầu ra: In ra giá trị nhiệt độ F định dạng 2 chữ số thập phân.",
        "input_format": "Một dòng chứa số thực C (-273.15 <= C <= 1000.0).",
        "output_format": "In số thực làm tròn 2 chữ số thập phân (ví dụ: 32.00).",
        "constraints": [
            "-273.15 <= C <= 1000.0",
            "Thời gian chạy tối đa: 3.0s",
            "Bộ nhớ tối đa: 128MB"
        ],
        "examples": [
            {
                "input": "0",
                "output": "32.00",
                "explanation": "0 độ C tương đương 32.00 độ F."
            },
            {
                "input": "100",
                "output": "212.00",
                "explanation": "100 độ C (nước sôi) tương đương 212.00 độ F."
            }
        ],
        "hints": [
            "Đọc số thực bằng float(input()).",
            "Áp dụng công thức F = C * 1.8 + 32.",
            "Định dạng kết quả với 2 chữ số thập phân bằng f'{f:.2f}'."
        ],
        "tags": ["math", "float", "intro", "cs1"],
        "starter_code": "c = float(input())\n\n# Tính nhiệt độ F theo công thức F = C * 1.8 + 32 và in với 2 chữ số thập phân\n",
        "reference_solution": "c = float(input())\nf = c * 1.8 + 32\nprint(f\"{f:.2f}\")\n",
        "version": 1,
        "grader_version": 1,
        "time_limit": 3,
        "test_cases": [
            {"input": "0\n", "expected_output": "32.00", "public": True, "is_hidden": False, "weight": 1},
            {"input": "100\n", "expected_output": "212.00", "public": True, "is_hidden": False, "weight": 1},
            {"input": "37\n", "expected_output": "98.60", "public": False, "is_hidden": True, "weight": 1},
            {"input": "-40\n", "expected_output": "-40.00", "public": False, "is_hidden": True, "weight": 1},
            {"input": "25.5\n", "expected_output": "77.90", "public": False, "is_hidden": True, "weight": 1},
            {"input": "15\n", "expected_output": "59.00", "public": False, "is_hidden": True, "weight": 1},
            {"input": "-10\n", "expected_output": "14.00", "public": False, "is_hidden": True, "weight": 1},
            {"input": "180\n", "expected_output": "356.00", "public": False, "is_hidden": True, "weight": 1}
        ]
    },

    # ----------------------------------------------------
    # EX-PY-044: Tìm số lớn nhất trong ba số
    # ----------------------------------------------------
    {
        "id": "ex-py-044",
        "title": "Tìm số lớn nhất trong ba số",
        "chapter_id": "ch-02",
        "topic": "Nhập xuất và điều khiển",
        "difficulty": "Dễ",
        "description": "Cho ba số nguyên a, b, c. Hãy tìm và in ra giá trị lớn nhất trong ba số đó bằng cấu trúc rẽ nhánh if-elif-else.\n\nĐầu vào: Một dòng chứa ba số nguyên a, b, c cách nhau bởi dấu cách.\nĐầu ra: In một số nguyên duy nhất là giá trị lớn nhất.",
        "input_format": "Một dòng chứa ba số nguyên a, b, c (-10^9 <= a, b, c <= 10^9).",
        "output_format": "In số nguyên lớn nhất trong ba số.",
        "constraints": [
            "-10^9 <= a, b, c <= 10^9",
            "Thời gian chạy tối đa: 3.0s",
            "Bộ nhớ tối đa: 128MB"
        ],
        "examples": [
            {
                "input": "3 7 5",
                "output": "7",
                "explanation": "Trong ba số 3, 7, 5 thì số 7 lớn nhất."
            },
            {
                "input": "-5 -2 -9",
                "output": "-2",
                "explanation": "Trong các số âm -5, -2, -9 thì -2 lớn nhất."
            }
        ],
        "hints": [
            "Khởi tạo biến m = a.",
            "So sánh nếu b > m thì gán m = b.",
            "Tiếp tục so sánh nếu c > m thì gán m = c, sau đó in m."
        ],
        "tags": ["if", "branching", "comparison", "cs1"],
        "starter_code": "a, b, c = map(int, input().split())\n\n# Tìm số lớn nhất trong ba số và in kết quả\n",
        "reference_solution": "a, b, c = map(int, input().split())\nm = a\nif b > m:\n    m = b\nif c > m:\n    m = c\nprint(m)\n",
        "version": 1,
        "grader_version": 1,
        "time_limit": 3,
        "test_cases": [
            {"input": "3 7 5\n", "expected_output": "7", "public": True, "is_hidden": False, "weight": 1},
            {"input": "10 2 8\n", "expected_output": "10", "public": True, "is_hidden": False, "weight": 1},
            {"input": "-5 -2 -9\n", "expected_output": "-2", "public": False, "is_hidden": True, "weight": 1},
            {"input": "4 4 4\n", "expected_output": "4", "public": False, "is_hidden": True, "weight": 1},
            {"input": "1 9 9\n", "expected_output": "9", "public": False, "is_hidden": True, "weight": 1},
            {"input": "0 -10 10\n", "expected_output": "10", "public": False, "is_hidden": True, "weight": 1},
            {"input": "100 200 150\n", "expected_output": "200", "public": False, "is_hidden": True, "weight": 1},
            {"input": "-1 -1 0\n", "expected_output": "0", "public": False, "is_hidden": True, "weight": 1}
        ]
    },

    # ----------------------------------------------------
    # EX-PY-045: Kiểm tra năm nhuận (Leap Year)
    # ----------------------------------------------------
    {
        "id": "ex-py-045",
        "title": "Kiểm tra năm nhuận (Leap Year)",
        "chapter_id": "ch-02",
        "topic": "Nhập xuất và điều khiển",
        "difficulty": "Dễ",
        "description": "Trong lịch Gregory (Dương lịch), một năm Y được tính là năm nhuận nếu thỏa mãn một trong hai quy tắc sau:\n1. Năm Y chia hết cho 400.\n2. HOẶC năm Y chia hết cho 4 nhưng KHÔNG chia hết cho 100.\n\nCho số nguyên dương Y đại diện cho năm. Hãy kiểm tra xem năm Y có phải năm nhuận hay không.\nIn 'YES' nếu là năm nhuận, ngược lại in 'NO'.",
        "input_format": "Một dòng chứa số nguyên dương Y (1 <= Y <= 10^5).",
        "output_format": "In 'YES' hoặc 'NO'.",
        "constraints": [
            "1 <= Y <= 10^5",
            "Thời gian chạy tối đa: 3.0s",
            "Bộ nhớ tối đa: 128MB"
        ],
        "examples": [
            {
                "input": "2024",
                "output": "YES",
                "explanation": "2024 chia hết cho 4 và không chia hết cho 100 nên là năm nhuận."
            },
            {
                "input": "1900",
                "output": "NO",
                "explanation": "1900 chia hết cho 100 nhưng không chia hết cho 400 nên không phải năm nhuận."
            }
        ],
        "hints": [
            "Toán tử chia lấy dư trong Python là %.",
            "Điều kiện năm nhuận viết bằng biểu thức logic: (y % 400 == 0) or (y % 4 == 0 and y % 100 != 0).",
            "Dùng cấu trúc if-else để in 'YES' hoặc 'NO'."
        ],
        "tags": ["if", "modulo", "logic", "cs1"],
        "starter_code": "y = int(input())\n\n# Kiểm tra năm nhuận và in YES hoặc NO\n",
        "reference_solution": "y = int(input())\nif (y % 400 == 0) or (y % 4 == 0 and y % 100 != 0):\n    print(\"YES\")\nelse:\n    print(\"NO\")\n",
        "version": 1,
        "grader_version": 1,
        "time_limit": 3,
        "test_cases": [
            {"input": "2024\n", "expected_output": "YES", "public": True, "is_hidden": False, "weight": 1},
            {"input": "1900\n", "expected_output": "NO", "public": True, "is_hidden": False, "weight": 1},
            {"input": "2000\n", "expected_output": "YES", "public": False, "is_hidden": True, "weight": 1},
            {"input": "2023\n", "expected_output": "NO", "public": False, "is_hidden": True, "weight": 1},
            {"input": "2004\n", "expected_output": "YES", "public": False, "is_hidden": True, "weight": 1},
            {"input": "2100\n", "expected_output": "NO", "public": False, "is_hidden": True, "weight": 1},
            {"input": "1600\n", "expected_output": "YES", "public": False, "is_hidden": True, "weight": 1},
            {"input": "2028\n", "expected_output": "YES", "public": False, "is_hidden": True, "weight": 1}
        ]
    },

    # ----------------------------------------------------
    # EX-PY-046: Bảng cửu chương nhân N
    # ----------------------------------------------------
    {
        "id": "ex-py-046",
        "title": "In bảng cửu chương nhân của một số N",
        "chapter_id": "ch-02",
        "topic": "Vòng lặp cơ bản",
        "difficulty": "Dễ",
        "description": "Đọc một số nguyên dương N (1 <= N <= 9). Hãy in ra bảng cửu chương nhân của N từ 1 đến 10.\nMỗi phép tính được in trên một dòng riêng biệt theo đúng định dạng: `N x i = {N * i}` (có dấu cách giữa các ký tự).\n\nĐầu vào: Một dòng chứa số nguyên N.\nĐầu ra: 10 dòng tương ứng với 10 phép nhân từ 1 đến 10.",
        "input_format": "Một dòng chứa số nguyên N (1 <= N <= 9).",
        "output_format": "10 dòng theo định dạng 'N x i = {tich}' với i từ 1 đến 10.",
        "constraints": [
            "1 <= N <= 9",
            "Thời gian chạy tối đa: 3.0s",
            "Bộ nhớ tối đa: 128MB"
        ],
        "examples": [
            {
                "input": "5",
                "output": "5 x 1 = 5\n5 x 2 = 10\n5 x 3 = 15\n5 x 4 = 20\n5 x 5 = 25\n5 x 6 = 30\n5 x 7 = 35\n5 x 8 = 40\n5 x 9 = 45\n5 x 10 = 50",
                "explanation": "Bảng nhân 5 từ 1 đến 10."
            },
            {
                "input": "2",
                "output": "2 x 1 = 2\n2 x 2 = 4\n2 x 3 = 6\n2 x 4 = 8\n2 x 5 = 10\n2 x 6 = 12\n2 x 7 = 14\n2 x 8 = 16\n2 x 9 = 18\n2 x 10 = 20",
                "explanation": "Bảng nhân 2 từ 1 đến 10."
            }
        ],
        "hints": [
            "Dùng vòng lặp for i in range(1, 11) để duyệt các số từ 1 đến 10.",
            "Trong mỗi bước lặp, tính tích n * i.",
            "Dùng print(f'{n} x {i} = {n * i}') để in đúng định dạng."
        ],
        "tags": ["for", "loop", "print", "cs1"],
        "starter_code": "n = int(input())\n\n# Dùng vòng lặp for in bảng cửu chương từ 1 đến 10\n",
        "reference_solution": "n = int(input())\nfor i in range(1, 11):\n    print(f\"{n} x {i} = {n * i}\")\n",
        "version": 1,
        "grader_version": 1,
        "time_limit": 3,
        "test_cases": [
            {"input": "5\n", "expected_output": "5 x 1 = 5\n5 x 2 = 10\n5 x 3 = 15\n5 x 4 = 20\n5 x 5 = 25\n5 x 6 = 30\n5 x 7 = 35\n5 x 8 = 40\n5 x 9 = 45\n5 x 10 = 50", "public": True, "is_hidden": False, "weight": 1},
            {"input": "2\n", "expected_output": "2 x 1 = 2\n2 x 2 = 4\n2 x 3 = 6\n2 x 4 = 8\n2 x 5 = 10\n2 x 6 = 12\n2 x 7 = 14\n2 x 8 = 16\n2 x 9 = 18\n2 x 10 = 20", "public": True, "is_hidden": False, "weight": 1},
            {"input": "3\n", "expected_output": "3 x 1 = 3\n3 x 2 = 6\n3 x 3 = 9\n3 x 4 = 12\n3 x 5 = 15\n3 x 6 = 18\n3 x 7 = 21\n3 x 8 = 24\n3 x 9 = 27\n3 x 10 = 30", "public": False, "is_hidden": True, "weight": 1},
            {"input": "7\n", "expected_output": "7 x 1 = 7\n7 x 2 = 14\n7 x 3 = 21\n7 x 4 = 28\n7 x 5 = 35\n7 x 6 = 42\n7 x 7 = 49\n7 x 8 = 56\n7 x 9 = 63\n7 x 10 = 70", "public": False, "is_hidden": True, "weight": 1},
            {"input": "9\n", "expected_output": "9 x 1 = 9\n9 x 2 = 18\n9 x 3 = 27\n9 x 4 = 36\n9 x 5 = 45\n9 x 6 = 54\n9 x 7 = 63\n9 x 8 = 72\n9 x 9 = 81\n9 x 10 = 90", "public": False, "is_hidden": True, "weight": 1},
            {"input": "1\n", "expected_output": "1 x 1 = 1\n1 x 2 = 2\n1 x 3 = 3\n1 x 4 = 4\n1 x 5 = 5\n1 x 6 = 6\n1 x 7 = 7\n1 x 8 = 8\n1 x 9 = 9\n1 x 10 = 10", "public": False, "is_hidden": True, "weight": 1},
            {"input": "4\n", "expected_output": "4 x 1 = 4\n4 x 2 = 8\n4 x 3 = 12\n4 x 4 = 16\n4 x 5 = 20\n4 x 6 = 24\n4 x 7 = 28\n4 x 8 = 32\n4 x 9 = 36\n4 x 10 = 40", "public": False, "is_hidden": True, "weight": 1},
            {"input": "8\n", "expected_output": "8 x 1 = 8\n8 x 2 = 16\n8 x 3 = 24\n8 x 4 = 32\n8 x 5 = 40\n8 x 6 = 48\n8 x 7 = 56\n8 x 8 = 64\n8 x 9 = 72\n8 x 10 = 80", "public": False, "is_hidden": True, "weight": 1}
        ]
    },

    # ----------------------------------------------------
    # EX-PY-047: Tính tổng các chữ số của một số nguyên
    # ----------------------------------------------------
    {
        "id": "ex-py-047",
        "title": "Tính tổng các chữ số của một số nguyên",
        "chapter_id": "ch-02",
        "topic": "Vòng lặp cơ bản",
        "difficulty": "Dễ",
        "description": "Cho một số nguyên dương N. Hãy tính tổng tất cả các chữ số cấu thành của N.\nVí dụ với N = 1234, tổng các chữ số là 1 + 2 + 3 + 4 = 10.\n\nĐầu vào: Một dòng chứa số nguyên dương N.\nĐầu ra: In ra một số nguyên duy nhất là tổng các chữ số.",
        "input_format": "Một dòng chứa số nguyên N (1 <= N <= 10^9).",
        "output_format": "In tổng các chữ số của N.",
        "constraints": [
            "1 <= N <= 10^9",
            "Thời gian chạy tối đa: 3.0s",
            "Bộ nhớ tối đa: 128MB"
        ],
        "examples": [
            {
                "input": "1234",
                "output": "10",
                "explanation": "1 + 2 + 3 + 4 = 10."
            },
            {
                "input": "999",
                "output": "27",
                "explanation": "9 + 9 + 9 = 27."
            }
        ],
        "hints": [
            "Dùng vòng lặp while n > 0 để tách từng chữ số từ hàng đơn vị.",
            "Lấy chữ số cuối cùng bằng phép chia dư n % 10, cộng vào biến tổng.",
            "Bỏ chữ số cuối bằng phép chia nguyên n //= 10."
        ],
        "tags": ["while", "math", "digits", "cs1"],
        "starter_code": "n = int(input())\n\n# Dùng vòng lặp while tách từng chữ số và tính tổng\n",
        "reference_solution": "n = int(input())\ntotal = 0\nwhile n > 0:\n    total += n % 10\n    n //= 10\nprint(total)\n",
        "version": 1,
        "grader_version": 1,
        "time_limit": 3,
        "test_cases": [
            {"input": "1234\n", "expected_output": "10", "public": True, "is_hidden": False, "weight": 1},
            {"input": "999\n", "expected_output": "27", "public": True, "is_hidden": False, "weight": 1},
            {"input": "5\n", "expected_output": "5", "public": False, "is_hidden": True, "weight": 1},
            {"input": "1000\n", "expected_output": "1", "public": False, "is_hidden": True, "weight": 1},
            {"input": "40506\n", "expected_output": "15", "public": False, "is_hidden": True, "weight": 1},
            {"input": "8888\n", "expected_output": "32", "public": False, "is_hidden": True, "weight": 1},
            {"input": "123456789\n", "expected_output": "45", "public": False, "is_hidden": True, "weight": 1},
            {"input": "7007\n", "expected_output": "14", "public": False, "is_hidden": True, "weight": 1}
        ]
    },

    # ----------------------------------------------------
    # EX-PY-048: Tính chỉ số khối cơ thể (BMI)
    # ----------------------------------------------------
    {
        "id": "ex-py-048",
        "title": "Tính chỉ số khối cơ thể (BMI)",
        "chapter_id": "ch-01",
        "topic": "Biểu thức toán học",
        "difficulty": "Dễ",
        "description": "Chỉ số khối cơ thể BMI (Body Mass Index) được tính theo công thức:\n    BMI = w / (h * h)\nTrong đó w là cân nặng tính bằng kilogram (kg), h là chiều cao tính bằng mét (m).\nDựa vào chỉ số BMI, tình trạng thể lực được phân loại như sau:\n- BMI < 18.5: 'GAY'\n- 18.5 <= BMI < 25.0: 'BINH THUONG'\n- 25.0 <= BMI < 30.0: 'THUA CAN'\n- BMI >= 30.0: 'BEO PHI'\n\nHãy tính chỉ số BMI, làm tròn 2 chữ số thập phân và in ra cùng phân loại trên một dòng, cách nhau bởi một dấu cách.\n\nĐầu vào: Một dòng chứa hai số thực w và h.\nĐầu ra: In '{BMI:.2f} {PHAN_LOAI}'.",
        "input_format": "Một dòng chứa hai số thực w và h (10.0 <= w <= 300.0, 0.5 <= h <= 2.5).",
        "output_format": "In '{BMI:.2f} {PHAN_LOAI}' (ví dụ: '22.49 BINH THUONG').",
        "constraints": [
            "10.0 <= w <= 300.0",
            "0.5 <= h <= 2.5",
            "Thời gian chạy tối đa: 3.0s",
            "Bộ nhớ tối đa: 128MB"
        ],
        "examples": [
            {
                "input": "50 1.65",
                "output": "18.37 GAY",
                "explanation": "BMI = 50 / (1.65 * 1.65) = 18.37, nhỏ hơn 18.5 nên phân loại GAY."
            },
            {
                "input": "65 1.70",
                "output": "22.49 BINH THUONG",
                "explanation": "BMI = 65 / (1.70 * 1.70) = 22.49, trong khoảng [18.5, 25.0) nên phân loại BINH THUONG."
            }
        ],
        "hints": [
            "Đọc hai số thực bằng map(float, input().split()).",
            "Tính bmi = w / (h * h).",
            "Dùng chuỗi if-elif-else để xác định phân loại thể trạng."
        ],
        "tags": ["math", "if", "float", "cs1"],
        "starter_code": "w, h = map(float, input().split())\n\n# Tính bmi = w / (h * h) và phân loại theo 4 mức\n",
        "reference_solution": "w, h = map(float, input().split())\nbmi = w / (h * h)\nif bmi < 18.5:\n    status = \"GAY\"\nelif bmi < 25.0:\n    status = \"BINH THUONG\"\nelif bmi < 30.0:\n    status = \"THUA CAN\"\nelse:\n    status = \"BEO PHI\"\nprint(f\"{bmi:.2f} {status}\")\n",
        "version": 1,
        "grader_version": 1,
        "time_limit": 3,
        "test_cases": [
            {"input": "50 1.65\n", "expected_output": "18.37 GAY", "public": True, "is_hidden": False, "weight": 1},
            {"input": "65 1.70\n", "expected_output": "22.49 BINH THUONG", "public": True, "is_hidden": False, "weight": 1},
            {"input": "75 1.68\n", "expected_output": "26.57 THUA CAN", "public": False, "is_hidden": True, "weight": 1},
            {"input": "90 1.65\n", "expected_output": "33.06 BEO PHI", "public": False, "is_hidden": True, "weight": 1},
            {"input": "45 1.60\n", "expected_output": "17.58 GAY", "public": False, "is_hidden": True, "weight": 1},
            {"input": "70 1.75\n", "expected_output": "22.86 BINH THUONG", "public": False, "is_hidden": True, "weight": 1},
            {"input": "80 1.70\n", "expected_output": "27.68 THUA CAN", "public": False, "is_hidden": True, "weight": 1},
            {"input": "100 1.70\n", "expected_output": "34.60 BEO PHI", "public": False, "is_hidden": True, "weight": 1}
        ]
    },

    # ----------------------------------------------------
    # EX-PY-049: Tính giá trị trung bình cộng của dãy số
    # ----------------------------------------------------
    {
        "id": "ex-py-049",
        "title": "Tính giá trị trung bình cộng của danh sách số",
        "chapter_id": "ch-02",
        "topic": "Mảng và danh sách",
        "difficulty": "Dễ",
        "description": "Đọc số nguyên dương N và danh sách gồm N số nguyên.\nHãy tính giá trị trung bình cộng của N số nguyên đó và in ra kết quả làm tròn đúng 2 chữ số sau dấu phẩy.\n\nĐầu vào:\n- Dòng 1: Số nguyên dương N.\n- Dòng 2: N số nguyên cách nhau bởi dấu cách.\n\nĐầu ra: In giá trị trung bình cộng làm tròn 2 chữ số thập phân.",
        "input_format": "Dòng 1: N (1 <= N <= 10^4). Dòng 2: N số nguyên (-10^6 <= A[i] <= 10^6).",
        "output_format": "In số thực làm tròn 2 chữ số thập phân (ví dụ: '2.50').",
        "constraints": [
            "1 <= N <= 10^4",
            "-10^6 <= A[i] <= 10^6",
            "Thời gian chạy tối đa: 3.0s",
            "Bộ nhớ tối đa: 128MB"
        ],
        "examples": [
            {
                "input": "4\n1 2 3 4",
                "output": "2.50",
                "explanation": "Tổng = 1 + 2 + 3 + 4 = 10. Trung bình cộng = 10 / 4 = 2.50."
            },
            {
                "input": "3\n10 20 30",
                "output": "20.00",
                "explanation": "Tổng = 60 / 3 = 20.00."
            }
        ],
        "hints": [
            "Đọc mảng số nguyên bằng arr = list(map(int, input().split())).",
            "Tính tổng bằng sum(arr) và chia cho n.",
            "In kết quả bằng f'{avg:.2f}'."
        ],
        "tags": ["list", "math", "average", "cs1"],
        "starter_code": "n = int(input())\narr = list(map(int, input().split()))\n\n# Tính trung bình cộng và in với 2 chữ số thập phân\n",
        "reference_solution": "n = int(input())\narr = list(map(int, input().split()))\navg = sum(arr) / n\nprint(f\"{avg:.2f}\")\n",
        "version": 1,
        "grader_version": 1,
        "time_limit": 3,
        "test_cases": [
            {"input": "4\n1 2 3 4\n", "expected_output": "2.50", "public": True, "is_hidden": False, "weight": 1},
            {"input": "3\n10 20 30\n", "expected_output": "20.00", "public": True, "is_hidden": False, "weight": 1},
            {"input": "1\n7\n", "expected_output": "7.00", "public": False, "is_hidden": True, "weight": 1},
            {"input": "5\n2 4 6 8 10\n", "expected_output": "6.00", "public": False, "is_hidden": True, "weight": 1},
            {"input": "5\n-5 0 5 10 15\n", "expected_output": "5.00", "public": False, "is_hidden": True, "weight": 1},
            {"input": "3\n1 2 4\n", "expected_output": "2.33", "public": False, "is_hidden": True, "weight": 1},
            {"input": "4\n-10 -20 -30 -40\n", "expected_output": "-25.00", "public": False, "is_hidden": True, "weight": 1},
            {"input": "6\n3 3 3 3 3 4\n", "expected_output": "3.17", "public": False, "is_hidden": True, "weight": 1}
        ]
    },

    # ----------------------------------------------------
    # EX-PY-050: Đếm số lượng chữ số chẵn và lẻ
    # ----------------------------------------------------
    {
        "id": "ex-py-050",
        "title": "Đếm số lượng chữ số chẵn và lẻ trong số nguyên",
        "chapter_id": "ch-02",
        "topic": "Vòng lặp cơ bản",
        "difficulty": "Dễ",
        "description": "Cho một số nguyên dương N. Hãy đếm xem trong các chữ số cấu thành của N có bao nhiêu chữ số chẵn (0, 2, 4, 6, 8) và bao nhiêu chữ số lẻ (1, 3, 5, 7, 9).\nIn hai kết quả cách nhau đúng một dấu cách theo thứ tự: `{so_chan} {so_le}`.\n\nĐầu vào: Một dòng chứa số nguyên dương N.\nĐầu ra: In hai số nguyên cách nhau bởi dấu cách.",
        "input_format": "Một dòng chứa số nguyên dương N (1 <= N <= 10^9).",
        "output_format": "In '{so_chan} {so_le}'.",
        "constraints": [
            "1 <= N <= 10^9",
            "Thời gian chạy tối đa: 3.0s",
            "Bộ nhớ tối đa: 128MB"
        ],
        "examples": [
            {
                "input": "1234",
                "output": "2 2",
                "explanation": "Chữ số chẵn là 2, 4 (2 chữ số). Chữ số lẻ là 1, 3 (2 chữ số)."
            },
            {
                "input": "24680",
                "output": "5 0",
                "explanation": "Cả 5 chữ số đều là số chẵn, có 0 chữ số lẻ."
            }
        ],
        "hints": [
            "Đọc N dưới dạng chuỗi ký tự bằng s = input().strip().",
            "Duyệt qua từng ký tự c trong s và kiểm tra c in '02468' để tăng biến đếm chẵn.",
            "Ngược lại nếu c in '13579' thì tăng biến đếm lẻ."
        ],
        "tags": ["digits", "string", "counting", "cs1"],
        "starter_code": "s = input().strip()\n\n# Đếm số lượng chữ số chẵn và chữ số lẻ rồi in cách nhau một dấu cách\n",
        "reference_solution": "s = input().strip()\neven = sum(1 for c in s if c in \"02468\")\nodd = sum(1 for c in s if c in \"13579\")\nprint(f\"{even} {odd}\")\n",
        "version": 1,
        "grader_version": 1,
        "time_limit": 3,
        "test_cases": [
            {"input": "1234\n", "expected_output": "2 2", "public": True, "is_hidden": False, "weight": 1},
            {"input": "24680\n", "expected_output": "5 0", "public": True, "is_hidden": False, "weight": 1},
            {"input": "13579\n", "expected_output": "0 5", "public": False, "is_hidden": True, "weight": 1},
            {"input": "8\n", "expected_output": "1 0", "public": False, "is_hidden": True, "weight": 1},
            {"input": "7\n", "expected_output": "0 1", "public": False, "is_hidden": True, "weight": 1},
            {"input": "102030\n", "expected_output": "4 2", "public": False, "is_hidden": True, "weight": 1},
            {"input": "9876543210\n", "expected_output": "5 5", "public": False, "is_hidden": True, "weight": 1},
            {"input": "111222\n", "expected_output": "3 3", "public": False, "is_hidden": True, "weight": 1}
        ]
    }
]

def verify_and_append():
    print("Bắt đầu kiểm thử toàn bộ 10 bài tập CS1 mới...")
    with tempfile.TemporaryDirectory() as td:
        tmp_path = Path(td) / "ref.py"
        for ex in cs1_exercises:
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
    print("Tất cả 10 bài tập CS1 mới đều PASS 100% test cases!")

    with open(EXERCISES_FILE, "r", encoding="utf-8") as f:
        existing = json.load(f)
    print(f"Số bài hiện tại: {len(existing)}")

    # Lọc lấy 40 bài cũ (1-40) và ghép 10 bài mới (41-50)
    existing_40 = [e for e in existing if int(e["id"].split("-")[-1]) <= 40]
    combined = existing_40 + cs1_exercises
    print(f"Số bài sau khi bổ sung: {len(combined)}")

    with open(EXERCISES_FILE, "w", encoding="utf-8") as f:
        json.dump(combined, f, ensure_ascii=False, indent=2)
    print(f"Đã lưu thành công {len(combined)} bài tập vào: {EXERCISES_FILE}")

if __name__ == "__main__":
    verify_and_append()

