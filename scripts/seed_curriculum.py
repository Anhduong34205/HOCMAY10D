"""Author-owned, deterministic Vietnamese curriculum. Run to rebuild JSON seeds.

This script never executes student code or contacts an external service.
Reference programs below are written for this curriculum and are server-only data.
"""
from __future__ import annotations

import json
from pathlib import Path
from textwrap import dedent

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "backend" / "data"
EXERCISES: list[dict] = []


def exercise(number, title, chapter, difficulty, description, constraints, tags,
             starter, hints, solution, cases):
    assert len(cases) == 8
    EXERCISES.append({
        "id": f"ex-py-{number:03d}", "title": title, "chapter_id": f"ch-{chapter:02d}",
        "topic": CHAPTER_TITLES[chapter - 1], "difficulty": difficulty,
        "description": dedent(description).strip(), "constraints": constraints,
        "tags": tags, "starter_code": dedent(starter).lstrip(),
        "version": 1, "grader_version": 1, "time_limit": 3,
        "hints": hints, "reference_solution": dedent(solution).lstrip(),
        "test_cases": [
            {"input": data, "expected_output": expected, "public": i < 2,
             "is_hidden": i >= 2, "weight": 1}
            for i, (data, expected) in enumerate(cases)
        ],
    })


CHAPTER_TITLES = ["Nhập môn Python", "Nhập xuất và điều khiển", "Hàm và module",
                  "Cấu trúc dữ liệu", "Dữ liệu văn bản và ngoại lệ", "Lập trình hướng đối tượng"]

exercise(1, "In dãy số từ 1 đến N", 2, "Dễ", """
    Đọc số nguyên dương N. In các số từ 1 đến N theo thứ tự tăng dần, trên một dòng,
    cách nhau đúng một dấu cách. Không in thông báo yêu cầu nhập dữ liệu.

    Đầu vào: một dòng chứa N.
    Đầu ra: dãy số từ 1 đến N.
    Ví dụ: đầu vào `5` → đầu ra `1 2 3 4 5`.
""", ["1 ≤ N ≤ 1000"], ["for", "range", "print", "input"],
"""n = int(input())
# In các số từ 1 đến n, cách nhau một dấu cách.
""", ["Xác định số đầu và số cuối cần in.", "range không chứa cận dừng; hãy điều chỉnh cận trên.",
        "Có thể gom các số thành chuỗi rồi nối bằng một dấu cách; kiểm tra N = 1."],
"""n = int(input())
print(*range(1, n + 1))
""", [("5\n", "1 2 3 4 5"), ("1\n", "1"), ("2\n", "1 2"),
       ("3\n", "1 2 3"), ("4\n", "1 2 3 4"), ("6\n", "1 2 3 4 5 6"),
       ("9\n", "1 2 3 4 5 6 7 8 9"), ("10\n", "1 2 3 4 5 6 7 8 9 10")])

exercise(2, "Tính giai thừa", 2, "Dễ", """
    Tính N! = 1 × 2 × ... × N. Quy ước 0! = 1.
    Đầu vào: một số nguyên N. Đầu ra: giá trị nguyên của N!, không thêm nhãn.
    Ví dụ: `5` → `120`; `0` → `1`.
""", ["0 ≤ N ≤ 100"], ["for", "function", "tích lũy"],
"""def factorial(n):
    # Trả về n!; chú ý trường hợp n bằng 0.
    pass

n = int(input())
print(factorial(n))
""", ["Giá trị khởi đầu của một tích không phải 0.", "Lần lượt nhân các số từ 1 đến N.",
        "Với N = 0 vòng lặp không chạy, nhưng kết quả vẫn phải là 1."],
"""n = int(input())
answer = 1
for value in range(1, n + 1):
    answer *= value
print(answer)
""", [("5\n", "120"), ("0\n", "1"), ("1\n", "1"), ("2\n", "2"),
       ("3\n", "6"), ("7\n", "5040"), ("10\n", "3628800"), ("20\n", "2432902008176640000")])

exercise(3, "Kiểm tra số nguyên tố", 2, "Trung bình", """
    Một số nguyên tố lớn hơn 1 và có đúng hai ước dương. Đọc N và in YES nếu N là
    số nguyên tố, ngược lại in NO. N có thể âm.
    Đầu vào: một số nguyên N. Đầu ra: duy nhất YES hoặc NO (chữ hoa).
    Ví dụ: `7` → `YES`; `4` → `NO`.
""", ["-10⁹ ≤ N ≤ 10⁹"], ["if", "for", "số nguyên tố", "ước số"],
"""def is_prime(n):
    # Trả về True hoặc False.
    pass

n = int(input())
print("YES" if is_prime(n) else "NO")
""", ["Loại riêng mọi N nhỏ hơn 2.", "Nếu có ước d với d × d ≤ N thì N không nguyên tố.",
        "Sau khi gặp một ước, có thể dừng ngay; kiểm tra cả số chính phương."],
"""from math import isqrt
n = int(input())
prime = n >= 2
if prime:
    for divisor in range(2, isqrt(n) + 1):
        if n % divisor == 0:
            prime = False
            break
print("YES" if prime else "NO")
""", [("7\n", "YES"), ("4\n", "NO"), ("1\n", "NO"), ("2\n", "YES"),
       ("-11\n", "NO"), ("49\n", "NO"), ("999983\n", "YES"), ("1000000000\n", "NO")])

exercise(4, "Đảo ngược chuỗi", 1, "Dễ", """
    Đọc một dòng văn bản và in các ký tự theo thứ tự ngược lại. Giữ nguyên chữ hoa,
    chữ thường và dấu cách; ký tự xuống dòng dùng để kết thúc đầu vào không thuộc chuỗi.
    Đầu vào: một dòng, có thể rỗng. Đầu ra: chuỗi đảo ngược.
    Ví dụ: `Python` → `nohtyP`; `a b` → `b a`.
""", ["0 ≤ số ký tự ≤ 10000", "Chuỗi có thể chứa khoảng trắng và chữ có dấu"],
["str", "slicing", "index"], """s = input()
# In chuỗi s theo thứ tự ngược lại.
""", ["Thử viết thứ tự chỉ số từ ký tự cuối về đầu.", "Slicing cho phép chọn bước nhảy âm.",
        "Đừng dùng strip() vì thao tác đó có thể làm mất dấu cách của dữ liệu."],
"""s = input()
print(s[::-1])
""", [("Python\n", "nohtyP"), ("a b\n", "b a"), ("\n", ""), ("a\n", "a"),
       ("12345\n", "54321"), ("AbC!\n", "!CbA"), ("học\n", "cọh"), ("  ab c  \n", "  c ba  ")])

exercise(5, "Phần tử lớn nhất trong danh sách", 4, "Dễ", """
    Tìm giá trị lớn nhất của danh sách số nguyên không rỗng.
    Đầu vào: dòng 1 chứa N; dòng 2 chứa đúng N số nguyên cách nhau bởi dấu cách.
    Đầu ra: một số nguyên là giá trị lớn nhất. Bạn được phép dùng hàm có sẵn; mục
    tiêu luyện tập là tự duyệt và cập nhật giá trị tốt nhất.
    Ví dụ: `5\n3 7 2 8 1` → `8`.
""", ["1 ≤ N ≤ 10000", "-10⁹ ≤ mỗi phần tử ≤ 10⁹"], ["list", "for", "so sánh"],
"""n = int(input())
numbers = list(map(int, input().split()))
# Tìm và in phần tử lớn nhất.
""", ["Danh sách có thể chỉ chứa số âm.", "Lấy phần tử đầu tiên làm ứng viên thay vì đặt bằng 0.",
        "Duyệt các phần tử còn lại và chỉ cập nhật khi gặp giá trị lớn hơn."],
"""n = int(input())
numbers = list(map(int, input().split()))
best = numbers[0]
for number in numbers[1:]:
    if number > best:
        best = number
print(best)
""", [("5\n3 7 2 8 1\n", "8"), ("3\n-5 -2 -8\n", "-2"), ("1\n9\n", "9"),
       ("4\n0 0 0 0\n", "0"), ("4\n4 3 2 1\n", "4"), ("3\n-1000000000 0 1000000000\n", "1000000000"),
       ("5\n-1 -1 -2 -3 -1\n", "-1"), ("6\n1 2 3 4 5 6\n", "6")])

exercise(6, "Sắp xếp danh sách tăng dần", 3, "Trung bình", """
    Sắp xếp danh sách số nguyên theo thứ tự không giảm; giữ đủ số lần xuất hiện của
    mỗi giá trị. Gợi ý luyện thuật toán: cài đặt hàm bubble_sort, nhưng bộ chấm chỉ
    đánh giá đầu vào/đầu ra và chấp nhận thuật toán đúng khác.
    Đầu vào: dòng 1 chứa N; dòng 2 chứa N số (dòng rỗng nếu N = 0).
    Đầu ra: các số đã sắp xếp, cách nhau một dấu cách; N = 0 in dòng rỗng.
    Ví dụ: `4\n3 1 3 -2` → `-2 1 3 3`.
""", ["0 ≤ N ≤ 500", "-10⁶ ≤ phần tử ≤ 10⁶"], ["function", "sorting", "bubble sort"],
"""def bubble_sort(numbers):
    # Trả về danh sách đã sắp xếp.
    pass

n = int(input())
numbers = list(map(int, input().split()))
result = bubble_sort(numbers)
# In kết quả.
""", ["So sánh hai phần tử kề nhau để tìm cặp sai thứ tự.", "Sau một lượt, phần tử lớn nhất còn lại đã về cuối.",
        "Kiểm tra danh sách rỗng và phần tử trùng; chỉ đổi chỗ khi phần tử bên trái lớn hơn."],
"""n = int(input())
values = list(map(int, input().split()))
for i in range(n - 1):
    changed = False
    for j in range(n - 1 - i):
        if values[j] > values[j + 1]:
            values[j], values[j + 1] = values[j + 1], values[j]
            changed = True
    if not changed:
        break
print(*values)
""", [("4\n3 1 3 -2\n", "-2 1 3 3"), ("0\n\n", ""), ("1\n5\n", "5"),
       ("5\n5 4 3 2 1\n", "1 2 3 4 5"), ("4\n1 2 3 4\n", "1 2 3 4"),
       ("4\n2 2 2 2\n", "2 2 2 2"), ("5\n0 -1 3 -2 0\n", "-2 -1 0 0 3"),
       ("3\n1000000 -1000000 0\n", "-1000000 0 1000000")])

exercise(7, "Đếm tần suất chữ cái", 4, "Trung bình", """
    Đếm số lần xuất hiện của từng chữ cái trong chuỗi chỉ gồm a–z. In mỗi chữ xuất
    hiện cùng tần suất, theo thứ tự chữ cái tăng dần. Không in những chữ không xuất hiện.
    Đầu vào: một dòng có thể rỗng. Đầu ra: mỗi dòng có dạng `ký_tự số_lần`;
    chuỗi rỗng không tạo nội dung đầu ra.
    Ví dụ: `hello` → bốn dòng `e 1`, `h 1`, `l 2`, `o 1`.
""", ["0 ≤ độ dài chuỗi ≤ 10000", "Chỉ có chữ cái thường tiếng Anh a–z"],
["dict", "frequency", "sorted", "string"], """s = input()
counts = {}
# Đếm ký tự, rồi in theo thứ tự chữ cái.
""", ["Dùng ký tự làm khóa và số lần làm giá trị.", "get(ký_tự, 0) hỗ trợ lần xuất hiện đầu tiên.",
        "Thứ tự xuất hiện khác thứ tự chữ cái; sắp xếp các khóa trước khi in."],
"""s = input()
counts = {}
for char in s:
    counts[char] = counts.get(char, 0) + 1
for char in sorted(counts):
    print(char, counts[char])
""", [("hello\n", "e 1\nh 1\nl 2\no 1"), ("aab\n", "a 2\nb 1"), ("\n", ""),
       ("z\n", "z 1"), ("aaaa\n", "a 4"), ("zyx\n", "x 1\ny 1\nz 1"),
       ("banana\n", "a 3\nb 1\nn 2"), ("abcabc\n", "a 2\nb 2\nc 2")])

exercise(8, "Số Fibonacci thứ N", 3, "Trung bình", """
    Dãy Fibonacci có F(0) = 0, F(1) = 1 và F(N) = F(N-1) + F(N-2) khi N ≥ 2.
    Tính F(N) chính xác bằng số nguyên. Đầu vào: một số nguyên N.
    Đầu ra: F(N). Ví dụ: `6` → `8`; `0` → `0`.
    Có thể dùng vòng lặp hoặc đệ quy có lưu kết quả để tránh tính lại.
""", ["0 ≤ N ≤ 1000"], ["function", "Fibonacci", "vòng lặp", "memoization"],
"""def fibonacci(n):
    # Trả về số Fibonacci thứ n.
    pass

n = int(input())
print(fibonacci(n))
""", ["Chỉ cần nhớ hai số liên tiếp gần nhất.", "Sau mỗi bước, số hiện tại và số kế tiếp cùng đổi vai trò.",
        "Đệ quy không lưu kết quả tính lại rất nhiều lần; hãy kiểm tra N = 0 và N = 1."],
"""n = int(input())
a, b = 0, 1
for _ in range(n):
    a, b = b, a + b
print(a)
""", [("6\n", "8"), ("0\n", "0"), ("1\n", "1"), ("2\n", "1"), ("10\n", "55"),
       ("20\n", "6765"), ("50\n", "12586269025"), ("100\n", "354224848179261915075")])

exercise(9, "Thống kê văn bản nhiều dòng", 5, "Trung bình", """
    Thực hành xử lý nội dung văn bản qua stdin (không mở tệp trên máy). Đọc N dòng,
    đếm số dòng, tổng số từ và tổng số ký tự. Một từ là một nhóm ký tự liên tiếp
    không phải khoảng trắng, như kết quả str.split(). Ký tự xuống dòng không được
    tính vào số ký tự; các dấu cách trong từng dòng vẫn được tính.
    Đầu vào: dòng 1 chứa N; tiếp theo đúng N dòng văn bản, có thể có dòng rỗng.
    Đầu ra: ba số `số_dòng số_từ số_ký_tự` trên một dòng.
    Ví dụ: `2\nHello World\nPython` → `2 3 17`.
""", ["0 ≤ N ≤ 1000", "Tổng số ký tự ≤ 100000", "Không tính ký tự xuống dòng vào độ dài"],
["stdin", "text", "split", "len", "file-like"], """n = int(input())
# Đọc đúng n dòng và tính thống kê.
""", ["Đếm dòng theo N, kể cả dòng rỗng.", "len(dòng) và len(dòng.split()) phục vụ hai mục đích khác nhau.",
        "Không strip() toàn dòng trước khi đếm ký tự, vì dấu cách cũng là ký tự."],
"""n = int(input())
words = characters = 0
for _ in range(n):
    line = input()
    words += len(line.split())
    characters += len(line)
print(n, words, characters)
""", [("2\nHello World\nPython\n", "2 3 17"), ("0\n", "0 0 0"), ("1\n\n", "1 0 0"),
       ("1\n a  b \n", "1 2 6"), ("3\na\n\nb c\n", "3 3 4"),
       ("2\nx y z\n12\n", "2 4 7"), ("2\nXin chào\nViệt Nam\n", "2 4 16"),
       ("2\n   \nA\n", "2 1 4")])

exercise(10, "Phép chia an toàn", 5, "Trung bình", """
    Đọc hai dòng A và B, chuyển mỗi dòng thành số thực rồi tính A / B.
    Nếu một dòng không phải số hợp lệ, in INVALID_NUMBER. Nếu cả hai hợp lệ nhưng
    B bằng 0, in DIVISION_BY_ZERO. Trường hợp còn lại in thương với đúng hai chữ
    số sau dấu chấm. Ưu tiên INVALID_NUMBER nếu có lỗi chuyển đổi.
    Đầu vào: hai dòng chuỗi. Đầu ra: một dòng theo quy tắc trên.
    Ví dụ: `10\n2` → `5.00`; `abc\n0` → `INVALID_NUMBER`.
""", ["Số hợp lệ có giá trị tuyệt đối ≤ 10⁶", "Không có NaN hoặc Infinity", "Đầu vào luôn có hai dòng"],
["try", "except", "ValueError", "ZeroDivisionError", "f-string"],
"""raw_a = input()
raw_b = input()
# Chuyển kiểu, chia và xử lý lỗi theo đề.
""", ["Hai dòng phải được đọc trước khi bắt đầu tính toán.", "Tách lỗi chuyển sang float khỏi trường hợp mẫu số bằng 0.",
        "Định dạng .2f giúp in đủ hai chữ số thập phân; kiểm tra đầu vào không phải số."],
"""raw_a = input()
raw_b = input()
try:
    a, b = float(raw_a), float(raw_b)
except ValueError:
    print("INVALID_NUMBER")
else:
    if b == 0:
        print("DIVISION_BY_ZERO")
    else:
        print(f"{a / b:.2f}")
""", [("10\n2\n", "5.00"), ("abc\n0\n", "INVALID_NUMBER"), ("10\n0\n", "DIVISION_BY_ZERO"),
       ("1\n3\n", "0.33"), ("-7\n2\n", "-3.50"), ("2.5\n0.5\n", "5.00"),
       ("4\nabc\n", "INVALID_NUMBER"), ("0\n5\n", "0.00")])

exercise(11, "Tìm vị trí đầu tiên bằng tìm kiếm nhị phân", 3, "Khó", """
    Cho danh sách đã sắp xếp không giảm và số X. Tìm chỉ số (bắt đầu từ 0) của lần
    xuất hiện đầu tiên của X, hoặc -1 nếu không có. Danh sách có thể rỗng hoặc chứa
    nhiều phần tử bằng nhau. Đề khuyến khích tìm kiếm nhị phân; bộ chấm đánh giá I/O.
    Đầu vào: dòng 1 chứa `N X`; dòng 2 chứa N số (dòng rỗng khi N = 0).
    Đầu ra: một chỉ số nguyên. Ví dụ: `5 3\n1 3 3 3 7` → `1`.
""", ["0 ≤ N ≤ 100000", "-10⁹ ≤ X, phần tử ≤ 10⁹", "Danh sách đã sắp xếp không giảm"],
["binary search", "function", "while", "lower bound"], """def first_position(numbers, target):
    # Tìm vị trí đầu tiên hoặc trả về -1.
    pass

n, target = map(int, input().split())
numbers = list(map(int, input().split()))
print(first_position(numbers, target))
""", ["Khi tìm thấy X, vẫn có thể còn X ở bên trái.", "Ghi nhận vị trí tìm được rồi tiếp tục thu hẹp về nửa trái.",
        "Mỗi nhánh phải làm khoảng tìm kiếm nhỏ lại; kiểm tra danh sách rỗng và toàn phần tử bằng X."],
"""n, target = map(int, input().split())
numbers = list(map(int, input().split()))
left, right, answer = 0, n - 1, -1
while left <= right:
    mid = (left + right) // 2
    if numbers[mid] >= target:
        if numbers[mid] == target:
            answer = mid
        right = mid - 1
    else:
        left = mid + 1
print(answer)
""", [("5 3\n1 3 3 3 7\n", "1"), ("5 6\n1 3 5 7 9\n", "-1"), ("0 2\n\n", "-1"),
       ("1 8\n8\n", "0"), ("4 2\n2 2 2 2\n", "0"), ("5 9\n1 3 5 7 9\n", "4"),
       ("5 -3\n-5 -3 -3 0 2\n", "1"), ("3 1\n2 4 6\n", "-1")])

exercise(12, "Bảng điểm sinh viên", 6, "Khó", """
    Xây bảng điểm từ các bản ghi sinh viên; có thể tổ chức bằng class SinhVien.
    Mỗi bản ghi có dạng `mã|họ tên|điểm1 điểm2 ...`. Điểm trung bình là tổng chia
    số môn. Xếp loại theo giá trị chưa làm tròn: từ 8 là Gioi, từ 6.5 là Kha,
    từ 5 là Trung binh, thấp hơn 5 là Yeu.
    Sắp xếp theo điểm trung bình giảm dần; nếu bằng nhau thì mã tăng dần.
    Đầu vào: N, sau đó N bản ghi. Mã không trùng; tên không chứa ký tự |.
    Đầu ra: mỗi sinh viên một dòng `mã|họ tên|trung_bình|xếp_loại`, trung bình
    có đúng hai chữ số sau dấu chấm. Bộ chấm kiểm tra hành vi I/O, không áp đặt class.
    Ví dụ: `1\nSV01|An|8 9 7` → `SV01|An|8.00|Gioi`.
""", ["1 ≤ N ≤ 500", "1 ≤ số môn ≤ 50", "Điểm là số nguyên từ 0 đến 10"],
["class", "object", "sorting", "average", "method"], """class SinhVien:
    def __init__(self, code, name, scores):
        self.code = code
        self.name = name
        self.scores = scores

    def average(self):
        pass

n = int(input())
# Đọc n bản ghi, tính trung bình, sắp xếp và in kết quả.
""", ["Tách bản ghi theo | trước, rồi mới tách dãy điểm theo dấu cách.",
        "Dùng cặp khóa gồm âm của trung bình và mã để xử lý hai tiêu chí.",
        "Xếp loại bằng trung bình gốc; chỉ định dạng hai số thập phân ở bước in."],
"""class SinhVien:
    def __init__(self, code, name, scores):
        self.code, self.name = code, name
        self.average = sum(scores) / len(scores)

    def classification(self):
        if self.average >= 8:
            return "Gioi"
        if self.average >= 6.5:
            return "Kha"
        if self.average >= 5:
            return "Trung binh"
        return "Yeu"

students = []
for _ in range(int(input())):
    code, name, raw_scores = input().split("|")
    students.append(SinhVien(code, name, list(map(int, raw_scores.split()))))
students.sort(key=lambda s: (-s.average, s.code))
for student in students:
    print(f"{student.code}|{student.name}|{student.average:.2f}|{student.classification()}")
""", [
    ("1\nSV01|An|8 9 7\n", "SV01|An|8.00|Gioi"),
    ("2\nB02|Binh|5 6\nA01|An|9 9\n", "A01|An|9.00|Gioi\nB02|Binh|5.50|Trung binh"),
    ("2\nB|B|7 6\nA|A|6 7\n", "A|A|6.50|Kha\nB|B|6.50|Kha"),
    ("1\nS|Mai|0\n", "S|Mai|0.00|Yeu"),
    ("1\nS|Nam|5\n", "S|Nam|5.00|Trung binh"),
    ("1\nS|Linh|10 10 10\n", "S|Linh|10.00|Gioi"),
    ("3\nC|Chi|4 5\nB|Bao|6 7\nA|Anh|8\n", "A|Anh|8.00|Gioi\nB|Bao|6.50|Kha\nC|Chi|4.50|Yeu"),
    ("1\nSV01|Nguyễn An|7 8 8\n", "SV01|Nguyễn An|7.67|Kha"),
])

exercise(13, "Tổng hai số nguyên", 1, "Dễ", """
    Đọc hai số nguyên A và B trên cùng một dòng, tính và in A + B.
    Đầu vào: một dòng `A B`, cách nhau bởi khoảng trắng.
    Đầu ra: duy nhất tổng dưới dạng số nguyên. Không in lời nhắc hoặc nhãn kết quả.
    Ví dụ: `3 5` → `8`; `-2 2` → `0`.
""", ["-10⁹ ≤ A, B ≤ 10⁹"], ["int", "input", "split", "print"],
"""a, b = map(int, input().split())
# In tổng a và b.
""", ["input() trả về chuỗi; cần đổi hai thành phần sang số nguyên.",
        "Phép + với hai int thực hiện phép cộng số học.", "Kết quả phải chỉ có tổng, kể cả khi tổng bằng 0 hoặc âm."],
"""a, b = map(int, input().split())
print(a + b)
""", [("3 5\n", "8"), ("-2 2\n", "0"), ("0 0\n", "0"), ("-5 -7\n", "-12"),
       ("1000000000 1000000000\n", "2000000000"), ("7 -3\n", "4"),
       ("-1000000000 1\n", "-999999999"), (" 12   8 \n", "20")])

exercise(14, "Phân loại chẵn lẻ", 1, "Dễ", """
    Đọc số nguyên N, in EVEN nếu N chẵn, ODD nếu N lẻ. Số 0 là số chẵn và số âm
    cũng được phân loại như số dương. Đầu vào: một số nguyên N.
    Đầu ra: một trong hai chuỗi EVEN hoặc ODD, viết hoa.
    Ví dụ: `8` → `EVEN`; `-3` → `ODD`.
""", ["-10⁹ ≤ N ≤ 10⁹"], ["int", "if", "modulo"], """n = int(input())
# In EVEN hoặc ODD.
""", ["Số chẵn chia hết cho 2.", "Toán tử % cho biết phần dư.",
        "Kiểm tra điều kiện phần dư bằng 0 rồi dùng hai nhánh; đừng bỏ qua N âm."],
"""n = int(input())
print("EVEN" if n % 2 == 0 else "ODD")
""", [("8\n", "EVEN"), ("-3\n", "ODD"), ("0\n", "EVEN"), ("1\n", "ODD"),
       ("-4\n", "EVEN"), ("999999999\n", "ODD"), ("1000000000\n", "EVEN"), ("-1\n", "ODD")])

exercise(15, "Tổng từ 1 đến N", 2, "Dễ", """
    Tính tổng 1 + 2 + ... + N. Với N = 0, tổng bằng 0.
    Đầu vào: một số nguyên N. Đầu ra: tổng dưới dạng số nguyên.
    Có thể dùng vòng lặp hoặc công thức. Ví dụ: `5` → `15`; `0` → `0`.
""", ["0 ≤ N ≤ 1000000"], ["for", "sum", "tích lũy"], """n = int(input())
# Tính tổng các số từ 1 đến n.
""", ["Khởi tạo tổng bằng 0.", "Chú ý range không lấy cận cuối.",
        "Công thức N(N+1)/2 luôn là số nguyên; nếu dùng công thức, chọn phép chia nguyên."],
"""n = int(input())
print(n * (n + 1) // 2)
""", [("5\n", "15"), ("0\n", "0"), ("1\n", "1"), ("2\n", "3"),
       ("10\n", "55"), ("100\n", "5050"), ("999\n", "499500"), ("1000000\n", "500000500000")])

exercise(16, "Đếm nguyên âm tiếng Anh", 1, "Dễ", """
    Đếm số ký tự thuộc nhóm a, e, i, o, u trong một dòng, không phân biệt chữ hoa
    chữ thường. Các ký tự khác, kể cả y và chữ có dấu, không được tính.
    Đầu vào: một dòng, có thể rỗng. Đầu ra: số lượng nguyên âm.
    Ví dụ: `Hello Python` → `3`; `AEIOU` → `5`.
""", ["0 ≤ số ký tự ≤ 10000"], ["string", "lower", "in", "for"], """text = input()
# Đếm a, e, i, o, u, không phân biệt hoa thường.
""", ["Chuẩn hóa về chữ thường sẽ giảm số trường hợp phải xét.",
        "Kiểm tra từng ký tự có thuộc một nhóm nguyên âm hay không.", "Tăng bộ đếm theo từng lần xuất hiện, không phải theo số loại nguyên âm khác nhau."],
"""text = input().lower()
print(sum(char in "aeiou" for char in text))
""", [("Hello Python\n", "3"), ("AEIOU\n", "5"), ("\n", "0"), ("rhythm\n", "0"),
       ("aaaaa\n", "5"), ("Education\n", "5"), ("123 !\n", "0"), ("aAeEiIoOuUy\n", "10")])

exercise(17, "Ước chung lớn nhất", 3, "Trung bình", """
    Tính ước chung lớn nhất không âm của hai số nguyên A, B. Quy ước gcd(0, 0) = 0.
    Đầu vào: một dòng `A B`. Đầu ra: ước chung lớn nhất của |A| và |B|.
    Khuyến khích viết hàm theo thuật toán Euclid; cũng có thể dùng math.gcd.
    Ví dụ: `18 24` → `6`; `-8 12` → `4`.
""", ["-10¹² ≤ A, B ≤ 10¹²"], ["function", "module", "math", "Euclid", "while"],
"""def gcd(a, b):
    # Trả về ước chung lớn nhất không âm.
    pass

a, b = map(int, input().split())
print(gcd(a, b))
""", ["Đưa hai số về giá trị tuyệt đối.", "Ước chung lớn nhất không đổi khi thay cặp (a, b) bằng (b, a % b).",
        "Khi số thứ hai bằng 0, số thứ nhất là kết quả; thử cả hai số ban đầu bằng 0."],
"""a, b = map(int, input().split())
a, b = abs(a), abs(b)
while b:
    a, b = b, a % b
print(a)
""", [("18 24\n", "6"), ("-8 12\n", "4"), ("0 0\n", "0"), ("0 7\n", "7"),
       ("-9 0\n", "9"), ("17 13\n", "1"), ("1000000000000 250000000000\n", "250000000000"),
       ("-42 -56\n", "14")])

exercise(18, "Loại trùng và giữ thứ tự", 4, "Trung bình", """
    Từ danh sách số nguyên, giữ lần xuất hiện đầu tiên của mỗi giá trị và loại các
    lần xuất hiện sau. Giữ nguyên thứ tự tương đối của các giá trị được giữ.
    Đầu vào: N ở dòng 1; N số ở dòng 2 (rỗng nếu N = 0).
    Đầu ra: các số sau xử lý cách nhau một dấu cách, hoặc dòng rỗng.
    Ví dụ: `6\n3 1 3 2 1 4` → `3 1 2 4`.
""", ["0 ≤ N ≤ 100000", "-10⁹ ≤ phần tử ≤ 10⁹"], ["list", "set", "order", "duplicate"],
"""n = int(input())
numbers = list(map(int, input().split()))
# Loại trùng nhưng giữ thứ tự lần đầu xuất hiện.
""", ["Cần nhớ giá trị đã xuất hiện và danh sách kết quả riêng.", "Set giúp kiểm tra đã gặp; list lưu thứ tự cần in.",
        "Chỉ thêm một số vào kết quả khi nó chưa có trong tập đã gặp; không sắp xếp lại."],
"""n = int(input())
numbers = list(map(int, input().split()))
seen, answer = set(), []
for value in numbers:
    if value not in seen:
        seen.add(value)
        answer.append(value)
print(*answer)
""", [("6\n3 1 3 2 1 4\n", "3 1 2 4"), ("0\n\n", ""), ("1\n0\n", "0"),
       ("4\n7 7 7 7\n", "7"), ("4\n4 3 2 1\n", "4 3 2 1"),
       ("6\n-1 0 -1 1 0 1\n", "-1 0 1"), ("5\n2 1 2 3 1\n", "2 1 3"),
       ("4\n1000000000 -1000000000 1000000000 0\n", "1000000000 -1000000000 0")])

exercise(19, "Từ xuất hiện nhiều nhất", 4, "Trung bình", """
    Cho một dòng chỉ gồm các từ tiếng Anh và khoảng trắng. Không phân biệt hoa
    thường. Tìm từ có tần suất cao nhất; nếu hòa, chọn từ nhỏ nhất theo thứ tự từ điển.
    Đầu vào: một dòng, có thể rỗng. Đầu ra: `từ số_lần`; nếu không có từ in EMPTY.
    Ví dụ: `Cat dog cat` → `cat 2`; `b a` → `a 1`.
""", ["Tổng số ký tự ≤ 100000", "Mỗi từ chỉ có các chữ A–Z hoặc a–z"],
["dict", "split", "lower", "tie break"], """words = input().lower().split()
# Đếm từ và xử lý trường hợp hòa tần suất.
""", ["Chuẩn hóa hoa thường trước khi đếm.", "Kết quả cần ưu tiên tần suất, sau đó mới đến thứ tự từ điển.",
        "Xử lý danh sách từ rỗng trước khi tìm giá trị lớn nhất."],
"""words = input().lower().split()
counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1
if not counts:
    print("EMPTY")
else:
    best = min(counts, key=lambda word: (-counts[word], word))
    print(best, counts[best])
""", [("Cat dog cat\n", "cat 2"), ("b a\n", "a 1"), ("\n", "EMPTY"),
       ("   \n", "EMPTY"), ("Python\n", "python 1"), ("B b A a\n", "a 2"),
       ("z y z x y\n", "y 2"), ("one one one two two\n", "one 3")])

exercise(20, "Tổng điểm từ JSON", 5, "Trung bình", """
    Đọc một dòng JSON biểu diễn danh sách bản ghi, mỗi bản ghi có khóa name (chuỗi)
    và score (số nguyên). In số bản ghi và tổng score. JSON hợp lệ, đúng cấu trúc;
    các khóa khác nếu có được bỏ qua. Không dùng eval để phân tích dữ liệu.
    Đầu vào: một dòng JSON. Đầu ra: hai số `số_bản_ghi tổng_điểm`.
    Ví dụ: `[{"name":"An","score":8},{"name":"Binh","score":7}]` → `2 15`.
""", ["0 ≤ số bản ghi ≤ 1000", "-1000 ≤ score ≤ 1000", "Đọc từ stdin, không cần tệp phụ"],
["json", "module", "dict", "data"], """import json

raw = input()
# Phân tích JSON bằng thư viện chuẩn rồi tính tổng điểm.
""", ["json.loads chuyển chuỗi JSON thành cấu trúc Python.", "Kết quả ngoài cùng là list, mỗi phần tử là dict.",
        "Tổng của danh sách rỗng phải bằng 0; không dùng eval cho dữ liệu JSON."],
"""import json
records = json.loads(input())
print(len(records), sum(record["score"] for record in records))
""", [('[{"name":"An","score":8},{"name":"Binh","score":7}]\n', "2 15"),
       ("[]\n", "0 0"), ('[{"name":"A","score":0}]\n', "1 0"),
       ('[{"score":-5,"name":"A"},{"score":3,"name":"B"}]\n', "2 -2"),
       ('[{"name":"Nguyễn An","score":10}]\n', "1 10"),
       ('[{"name":"A","score":1000},{"name":"B","score":-1000}]\n', "2 0"),
       ('[{"name":"","score":4,"active":true}]\n', "1 4"),
       ('[ { "name": "A", "score": 1 }, { "name": "A", "score": 2 }, { "name": "C", "score": 3 } ]\n', "3 6")])

exercise(21, "Báo cáo bán hàng CSV", 5, "Trung bình", """
    Đọc bảng CSV từ stdin, dòng đầu là tiêu đề `name,quantity,price`; các dòng còn
    lại là tên hàng, số lượng và đơn giá nguyên. Tên có thể chứa dấu phẩy, khi đó
    được bao bằng dấu ngoặc kép theo CSV. Tính tổng quantity × price cho mọi dòng.
    Đầu vào: toàn bộ CSV có tiêu đề, không có dòng rỗng. Đầu ra: tổng tiền nguyên.
    Khuyến khích dùng csv.DictReader để xử lý dấu phẩy trong tên đúng cách.
    Ví dụ: `name,quantity,price\nPen,2,3000` → `6000`.
""", ["0 ≤ số dòng dữ liệu ≤ 1000", "0 ≤ quantity, price ≤ 1000000", "Dữ liệu CSV hợp lệ; không có xuống dòng trong tên"],
["csv", "DictReader", "stdin", "data"], """import csv
import sys

# Đọc CSV từ sys.stdin và tính tổng tiền.
""", ["Tách thô bằng dấu phẩy sẽ sai khi tên hàng chứa dấu phẩy.",
        "DictReader dùng dòng đầu làm tên khóa cho từng bản ghi.", "quantity và price ban đầu là chuỗi; đổi sang int trước khi nhân."],
"""import csv
import sys
total = 0
for row in csv.DictReader(sys.stdin):
    total += int(row["quantity"]) * int(row["price"])
print(total)
""", [("name,quantity,price\nPen,2,3000\n", "6000"),
       ('name,quantity,price\n"Book, blue",3,100\nPen,2,50\n', "400"),
       ("name,quantity,price\n", "0"), ("name,quantity,price\nA,0,5\nB,3,0\n", "0"),
       ("name,quantity,price\nA,1,1\nB,2,2\nC,3,3\n", "14"),
       ("name,quantity,price\nA,1000000,1000000\n", "1000000000000"),
       ("name,quantity,price\nBút,4,2500\n", "10000"),
       ('name,quantity,price\n"A ""special"" item",2,17\n', "34")])

exercise(22, "Đối tượng hình chữ nhật", 6, "Trung bình", """
    Đọc kích thước các hình chữ nhật, tính chu vi và diện tích của mỗi hình.
    Khuyến khích tạo class Rectangle có thuộc tính width, height và hai phương thức
    perimeter, area. Bộ chấm đánh giá kết quả I/O, không áp đặt cách tổ chức class.
    Đầu vào: N, sau đó N dòng, mỗi dòng chứa chiều rộng và chiều cao nguyên dương.
    Đầu ra: N dòng `chu_vi diện_tích` theo thứ tự nhập.
    Ví dụ: `2\n3 4\n1 1` → `14 12\n4 1`.
""", ["1 ≤ N ≤ 1000", "1 ≤ rộng, cao ≤ 10⁶"], ["class", "self", "method", "object"],
"""class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        pass

    def perimeter(self):
        pass

n = int(input())
# Tạo đối tượng cho từng dòng rồi in chu vi và diện tích.
""", ["Mỗi hình có kích thước riêng, không dùng biến chung cho mọi đối tượng.",
        "Chu vi dùng tổng hai kích thước; diện tích dùng tích.", "Phương thức đọc dữ liệu qua self; in theo đúng thứ tự chu vi rồi diện tích."],
"""class Rectangle:
    def __init__(self, width, height):
        self.width, self.height = width, height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

for _ in range(int(input())):
    width, height = map(int, input().split())
    rectangle = Rectangle(width, height)
    print(rectangle.perimeter(), rectangle.area())
""", [("2\n3 4\n1 1\n", "14 12\n4 1"), ("1\n2 5\n", "14 10"),
       ("1\n1 1\n", "4 1"), ("1\n10 10\n", "40 100"), ("1\n1000000 1000000\n", "4000000 1000000000000"),
       ("2\n1 9\n9 1\n", "20 9\n20 9"), ("3\n2 3\n3 4\n4 5\n", "10 6\n14 12\n18 20"),
       ("1\n7 8\n", "30 56")])

exercise(23, "Quản lý kho hàng theo lệnh", 6, "Khó", """
    Xây mô hình kho hàng ban đầu rỗng; có thể đóng gói bằng class Warehouse.
    Xử lý Q lệnh theo đúng thứ tự:
    - `NHAP mã k`: tăng tồn của mã thêm k, không in gì.
    - `XUAT mã k`: nếu tồn đủ k, giảm k và in OK; nếu không, giữ nguyên và in NOT_ENOUGH.
    - `TON mã`: in số tồn hiện tại; mã chưa có được xem là tồn 0.
    Mã phân biệt hoa thường. k là số nguyên không âm, vì vậy xuất 0 luôn thành công.
    Đầu vào: Q, sau đó Q dòng lệnh. Đầu ra: một dòng cho mỗi XUAT hoặc TON, theo
    thứ tự xử lý. Bộ chấm kiểm tra hành vi I/O, không yêu cầu class cụ thể.
    Ví dụ: `3\nNHAP A 5\nXUAT A 2\nTON A` → `OK\n3`.
""", ["1 ≤ Q ≤ 10000", "0 ≤ k ≤ 10⁹", "Mã gồm chữ cái và chữ số, không chứa khoảng trắng"],
["OOP", "class", "dict", "state", "transaction"], """class Warehouse:
    def __init__(self):
        self.stock = {}

    # Bổ sung hành vi nhập, xuất, xem tồn.

q = int(input())
# Đọc và xử lý q lệnh.
""", ["Mỗi mã cần một số tồn độc lập, lưu bằng dictionary.",
        "Kiểm tra đủ hàng trước khi trừ; lệnh thất bại không được thay đổi tồn.",
        "Dùng mặc định 0 cho mã chưa có; phân biệt lệnh có in và không in kết quả."],
"""class Warehouse:
    def __init__(self):
        self.stock = {}

    def execute(self, parts):
        operation, code = parts[:2]
        current = self.stock.get(code, 0)
        if operation == "TON":
            return str(current)
        quantity = int(parts[2])
        if operation == "NHAP":
            self.stock[code] = current + quantity
            return None
        if current < quantity:
            return "NOT_ENOUGH"
        self.stock[code] = current - quantity
        return "OK"

warehouse = Warehouse()
for _ in range(int(input())):
    answer = warehouse.execute(input().split())
    if answer is not None:
        print(answer)
""", [
    ("3\nNHAP A 5\nXUAT A 2\nTON A\n", "OK\n3"),
    ("3\nXUAT X 1\nTON X\nXUAT X 0\n", "NOT_ENOUGH\n0\nOK"),
    ("1\nNHAP A 3\n", ""),
    ("4\nNHAP A 2\nXUAT A 3\nTON A\nXUAT A 2\n", "NOT_ENOUGH\n2\nOK"),
    ("5\nNHAP A 4\nNHAP B 7\nXUAT B 2\nTON A\nTON B\n", "OK\n4\n5"),
    ("4\nNHAP a 1\nTON A\nTON a\nXUAT A 0\n", "0\n1\nOK"),
    ("4\nNHAP A 1000000000\nNHAP A 1000000000\nXUAT A 1\nTON A\n", "OK\n1999999999"),
    ("5\nNHAP X 0\nTON X\nXUAT X 0\nNHAP X 2\nTON X\n", "0\nOK\n2"),
])

exercise(24, "Mô phỏng tài khoản tích lũy", 6, "Khó", """
    Quản lý nhiều tài khoản, ban đầu chưa có tài khoản nào. Có thể dùng class Account
    và lớp quản lý. Xử lý lần lượt Q lệnh:
    - `OPEN mã`: tạo tài khoản số dư 0, in OK; mã đã tồn tại in EXISTS và giữ số dư.
    - `DEPOSIT mã k`: tài khoản tồn tại thì cộng k và in OK; chưa có thì in UNKNOWN.
    - `WITHDRAW mã k`: chưa có thì UNKNOWN; có nhưng không đủ thì INSUFFICIENT;
      đủ thì trừ k và in OK. Lệnh thất bại giữ nguyên số dư.
    - `BALANCE mã`: in số dư nguyên nếu tồn tại, ngược lại UNKNOWN.
    k không âm; mã phân biệt hoa thường. Mỗi lệnh sinh đúng một dòng kết quả.
    Đầu vào: Q, sau đó Q lệnh hợp lệ. Đầu ra: Q dòng theo các quy tắc trên.
    Ví dụ: `3\nOPEN A\nDEPOSIT A 50\nBALANCE A` → `OK\nOK\n50`.
    Bộ chấm kiểm tra I/O, không áp đặt việc sử dụng class hay tính năng kế thừa.
""", ["1 ≤ Q ≤ 10000", "0 ≤ k ≤ 10⁹", "Mã gồm chữ cái và chữ số, không có khoảng trắng"],
["OOP", "class", "encapsulation", "state", "dict"], """class Account:
    def __init__(self):
        self.balance = 0

accounts = {}
q = int(input())
# Xử lý q lệnh và in một kết quả cho mỗi lệnh.
""", ["Tách kiểm tra tài khoản tồn tại khỏi kiểm tra số dư.",
        "OPEN lặp lại phải giữ số dư cũ; giao dịch thất bại cũng giữ trạng thái.",
        "Mỗi nhánh lệnh phải tạo đúng một kết quả; thử rút 0, tài khoản không tồn tại và nhiều tài khoản."],
"""class Account:
    def __init__(self):
        self.balance = 0

accounts = {}
for _ in range(int(input())):
    parts = input().split()
    operation, code = parts[:2]
    if operation == "OPEN":
        if code in accounts:
            print("EXISTS")
        else:
            accounts[code] = Account()
            print("OK")
        continue
    if code not in accounts:
        print("UNKNOWN")
        continue
    account = accounts[code]
    if operation == "BALANCE":
        print(account.balance)
        continue
    amount = int(parts[2])
    if operation == "DEPOSIT":
        account.balance += amount
        print("OK")
    elif account.balance < amount:
        print("INSUFFICIENT")
    else:
        account.balance -= amount
        print("OK")
""", [
    ("3\nOPEN A\nDEPOSIT A 50\nBALANCE A\n", "OK\nOK\n50"),
    ("3\nBALANCE X\nWITHDRAW X 0\nDEPOSIT X 2\n", "UNKNOWN\nUNKNOWN\nUNKNOWN"),
    ("5\nOPEN A\nDEPOSIT A 8\nOPEN A\nBALANCE A\nWITHDRAW A 8\n", "OK\nOK\nEXISTS\n8\nOK"),
    ("4\nOPEN A\nWITHDRAW A 1\nBALANCE A\nWITHDRAW A 0\n", "OK\nINSUFFICIENT\n0\nOK"),
    ("6\nOPEN A\nOPEN B\nDEPOSIT A 9\nDEPOSIT B 4\nBALANCE B\nBALANCE A\n", "OK\nOK\nOK\nOK\n4\n9"),
    ("4\nOPEN a\nBALANCE A\nDEPOSIT a 0\nBALANCE a\n", "OK\nUNKNOWN\nOK\n0"),
    ("5\nOPEN A\nDEPOSIT A 1000000000\nDEPOSIT A 1000000000\nWITHDRAW A 1\nBALANCE A\n", "OK\nOK\nOK\nOK\n1999999999"),
    ("6\nOPEN A\nDEPOSIT A 4\nWITHDRAW A 5\nBALANCE A\nWITHDRAW A 4\nBALANCE A\n", "OK\nOK\nINSUFFICIENT\n4\nOK\n0"),
])


def write_json(name, value):
    DATA.mkdir(parents=True, exist_ok=True)
    (DATA / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    EXERCISES.sort(key=lambda item: item["id"])
    write_json("exercises.json", EXERCISES)
    print(f"Wrote {len(EXERCISES)} exercises; lesson seeds are maintained separately.")
