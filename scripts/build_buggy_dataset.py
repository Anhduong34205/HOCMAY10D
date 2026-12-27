import json
import difflib
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parents[1]
QB = ROOT / "data" / "benchmarks" / "quixbugs"
CORRECT_DIR = QB / "correct_python_programs"
BUGGY_DIR = QB / "python_programs"
TEST_DIR = QB / "json_testcases"

OUTPUT_FILE = ROOT / "data" / "evaluation" / "buggy_code_benchmark.json"
OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

# Từ điển ánh xạ phân loại lỗi và mô tả tiếng Việt
META = {
    "bitcount": {
        "title": "Đếm số bit 1 trong biểu diễn nhị phân (Kernighan's Algorithm)",
        "topic": "Xử lý bit",
        "error_type": "Bitwise Operator Misuse",
        "explanation": "Toán tử ^= (XOR) làm đảo bit thay vì xóa bit 1 thấp nhất như phép &= (AND n & (n - 1)).",
        "hints": [
            "Thuật toán Brian Kernighan dùng phép toán bit nào để xóa bit 1 thấp nhất ở mỗi bước?",
            "Kiểm tra sự khác nhau giữa toán tử XOR (^) và toán tử AND (&) với (n - 1).",
            "Sửa phép toán 'n ^= n - 1' thành 'n &= n - 1' để tiến trình kết thúc khi n về 0."
        ]
    },
    "bucketsort": {
        "title": "Sắp xếp theo thùng (Bucket Sort)",
        "topic": "Thuật toán sắp xếp",
        "error_type": "Index / Accumulation Error",
        "explanation": "Thiếu bước tích lũy số đếm hoặc khởi tạo mảng phụ dẫn đến đặt sai vị trí phần tử.",
        "hints": [
            "Xem xét cách mảng đếm tần suất chuyển thành vị trí bắt đầu của từng thùng.",
            "Các phần tử cùng giá trị cần được đặt nối tiếp nhau trong danh sách kết quả.",
            "Cần duyệt qua danh sách các thùng và gom tuần tự các phần tử vào mảng trả về."
        ]
    },
    "find_first_in_sorted": {
        "title": "Tìm vị trí đầu tiên của phần tử trong mảng đã sắp xếp",
        "topic": "Tìm kiếm nhị phân",
        "error_type": "Boundary / Infinite Loop / Off-by-one",
        "explanation": "Điều kiện lặp 'lo <= hi' gây ra lỗi lặp vô hạn hoặc vượt biên khi tìm cận trái.",
        "hints": [
            "Khi tìm vị trí xuất hiện đầu tiên (cận trái), điều kiện dừng giữa lo và hi là gì?",
            "Nếu arr[mid] == target, ta muốn tiếp tục thu hẹp về nửa bên trái hay dừng lại?",
            "Sửa điều kiện 'while lo <= hi' thành 'while lo < hi' và gán hi = mid khi tìm thấy phần tử."
        ]
    },
    "find_in_sorted": {
        "title": "Tìm kiếm nhị phân cơ bản trong mảng đã sắp xếp",
        "topic": "Tìm kiếm nhị phân",
        "error_type": "Recursive Step Off-by-one",
        "explanation": "Gọi đệ quy với 'mid' thay vì 'mid + 1' gây lặp vô hạn khi target lớn hơn arr[mid].",
        "hints": [
            "Nếu arr[mid] < x, phần tử cần tìm nằm ở nửa bên phải, biên trái mới bắt đầu từ đâu?",
            "Nếu tiếp tục gọi đệ quy với mid, đoạn tìm kiếm có thực sự thu nhỏ lại không?",
            "Sửa lời gọi đệ quy thành binsearch(mid + 1, end) để tránh lặp vô hạn."
        ]
    },
    "flatten": {
        "title": "Làm phẳng danh sách lồng nhau (Flatten List Generator)",
        "topic": "Cấu trúc dữ liệu & Đệ quy",
        "error_type": "Recursion / Yield Logic",
        "explanation": "Yield nhầm danh sách con thay vì yield từng phần tử cơ sở khi đệ quy.",
        "hints": [
            "Hàm generator flatten cần trả về từng phần tử nguyên tử hay trả về cả list con?",
            "Nếu phần tử không phải list, ta yield chính nó; nếu là list, ta cần duyệt và yield từng phần tử từ flatten(x).",
            "Dùng cú pháp 'yield from flatten(x)' hoặc 'for y in flatten(x): yield y'."
        ]
    },
    "gcd": {
        "title": "Ước số chung lớn nhất (Thuật toán Euclid)",
        "topic": "Toán học & Đệ quy",
        "error_type": "Argument Order Error",
        "explanation": "Thứ tự truyền tham số đệ quy sai (gcd(a % b, b) thay vì gcd(b, a % b)).",
        "hints": [
            "Trong thuật toán Euclid, giá trị b mới ở bước tiếp theo sẽ là gì?",
            "Bước lặp đúng của Euclid là: gcd(a, b) = gcd(b, a % b).",
            "Đảo lại thứ tự đối số thành: return gcd(b, a % b)."
        ]
    },
    "get_factors": {
        "title": "Phân tích số nguyên ra thừa số nguyên tố",
        "topic": "Toán học & Vòng lặp",
        "error_type": "Base Case / Missing Prime Factor",
        "explanation": "Khi n là số nguyên tố (không chia hết cho số nào), hàm trả về rỗng [] thay vì [n].",
        "hints": [
            "Nếu số n > 1 không có ước số nào nhỏ hơn hoặc bằng căn bậc 2 của nó thì n là số gì?",
            "Số nguyên tố phải có thừa số là chính nó.",
            "Thay 'return []' ở cuối hàm bằng 'return [n]' để giữ lại thừa số nguyên tố cuối cùng."
        ]
    },
    "hanoi": {
        "title": "Bài toán tháp Hà Nội (Tower of Hanoi)",
        "topic": "Đệ quy",
        "error_type": "Logic / Peg Role Confusion",
        "explanation": "Ghi nhận bước di chuyển sang cọc trung gian (helper) thay vì cọc đích (end).",
        "hints": [
            "Bước chuyển đĩa lớn nhất từ cọc xuất phát (start) phải chuyển trực tiếp sang cọc nào?",
            "Cọc helper chỉ đóng vai trò cọc đệm cho n - 1 đĩa phía trên.",
            "Sửa bước ghi nhận di chuyển thành (start, end) thay vì (start, helper)."
        ]
    },
    "is_valid_parenthesization": {
        "title": "Kiểm tra tính hợp lệ của chuỗi ngoặc",
        "topic": "Cấu trúc dữ liệu chuỗi & Ngăn xếp",
        "error_type": "Boundary / Unclosed Parentheses",
        "explanation": "Chỉ kiểm tra độ sâu không bị âm trong vòng lặp, thiếu điều kiện độ sâu phải về 0 khi kết thúc.",
        "hints": [
            "Nếu chuỗi ngoặc là '(((' thì trong suốt vòng lặp độ sâu không âm, nhưng chuỗi có hợp lệ không?",
            "Chuỗi hợp lệ khi và chỉ khi số ngoặc đóng bằng số ngoặc mở và không bao giờ đóng thừa.",
            "Hàm phải trả về 'depth == 0' thay vì luôn trả về True khi thoát vòng lặp."
        ]
    },
    "kheapsort": {
        "title": "Sắp xếp mảng k-sorted bằng Heap (K-HeapSort)",
        "topic": "Cấu trúc dữ liệu Heap",
        "error_type": "Slice / Duplication Error",
        "explanation": "Đẩy lại toàn bộ mảng 'arr' vào heap thay vì chỉ phần còn lại 'arr[k:]', gây trùng lặp phần tử.",
        "hints": [
            "K phần tử đầu tiên đã được nạp vào heap từ trước vòng lặp chưa?",
            "Nếu duyệt lại toàn bộ x trong arr thì k phần tử đầu sẽ bị đưa vào heap hai lần.",
            "Đổi vòng lặp thành 'for x in arr[k:]:'."
        ]
    },
    "knapsack": {
        "title": "Bài toán cái túi (0/1 Knapsack Problem)",
        "topic": "Quy hoạch động",
        "error_type": "Boundary Condition Off-by-one",
        "explanation": "Điều kiện 'weight < j' bỏ qua trường hợp trọng lượng đồ vật bằng đúng sức chứa còn lại j.",
        "hints": [
            "Khi trọng lượng món đồ bằng đúng dung lượng túi hiện tại j, ta có được phép chọn món đồ đó không?",
            "Điều kiện chọn đồ vật khi dung lượng j đủ là weight <= j.",
            "Sửa điều kiện so sánh thành 'if weight <= j:'."
        ]
    },
    "lis": {
        "title": "Dãy con tăng dài nhất (Longest Increasing Subsequence)",
        "topic": "Quy hoạch động",
        "error_type": "Greedy / Max Value Omission",
        "explanation": "Gán trực tiếp độ dài mới 'longest = length + 1' thay vì lấy giá trị lớn nhất 'max(longest, length + 1)'.",
        "hints": [
            "Khi duyệt qua các phần tử trước đó có giá trị nhỏ hơn arr[i], ta cần chọn phương án có độ dài lớn nhất hay lấy phần tử cuối cùng?",
            "Cần so sánh và cập nhật giá trị lớn nhất trong số các nhánh hợp lệ.",
            "Dùng 'longest = max(longest, length + 1)'."
        ]
    },
    "longest_common_subsequence": {
        "title": "Xâu con chung dài nhất (Longest Common Subsequence)",
        "topic": "Đệ quy & Quy hoạch động",
        "error_type": "Recursive Slicing Error",
        "explanation": "Khi 2 ký tự đầu bằng nhau, quên cắt ký tự đó ở xâu b khi gọi đệ quy.",
        "hints": [
            "Khi a[0] == b[0], ký tự này đã được tính vào kết quả. Ở bước tiếp theo cần xét phần còn lại của cả 2 chuỗi hay chỉ một chuỗi?",
            "Cần loại bỏ ký tự đã ghép ở cả xâu a và xâu b.",
            "Gọi đệ quy: a[0] + longest_common_subsequence(a[1:], b[1:])."
        ]
    },
    "max_sublist_sum": {
        "title": "Tổng đoạn con liên tiếp lớn nhất (Thuật toán Kadane)",
        "topic": "Mảng & Quy hoạch động",
        "error_type": "Reset Missing / Negative Sum Accumulation",
        "explanation": "Cộng dồn liên tục mà không reset về 0 khi tổng cục bộ bị âm.",
        "hints": [
            "Nếu tổng đoạn con tích lũy đến hiện tại nhỏ hơn 0, ta có nên giữ lại để kéo giảm các phần tử phía sau không?",
            "Thuật toán Kadane quy định: nếu tổng tạm thời âm, ta bắt đầu đoạn con mới từ 0.",
            "Cập nhật: max_ending_here = max(0, max_ending_here + x)."
        ]
    },
    "mergesort": {
        "title": "Sắp xếp trộn (Merge Sort)",
        "topic": "Chia để trị & Sắp xếp",
        "error_type": "Base Case Infinite Recursion",
        "explanation": "Điều kiện dừng 'len(arr) == 0' làm mảng 1 phần tử tiếp tục bị chia đôi thành 0 và 1, dẫn đến đệ quy vô hạn.",
        "hints": [
            "Một mảng có 1 phần tử thì đã được coi là sắp xếp xong chưa?",
            "Nếu chỉ dừng khi len(arr) == 0, mảng 1 phần tử chia đôi sẽ tiếp tục sinh ra mảng 1 phần tử và đệ quy không bao giờ dừng.",
            "Sửa điều kiện dừng thành: if len(arr) <= 1: return arr."
        ]
    },
    "pascal": {
        "title": "Tam giác Pascal (Pascal's Triangle)",
        "topic": "Mảng hai chiều",
        "error_type": "Loop Boundary Off-by-one",
        "explanation": "Vòng lặp cột 'range(0, r)' bỏ sót phần tử cuối cùng của hàng (chỉ số r).",
        "hints": [
            "Hàng thứ r trong tam giác Pascal có bao nhiêu phần tử (từ cột 0 đến cột mấy)?",
            "Cột cuối cùng có chỉ số bằng r, nhưng hàm range(0, r) chỉ chạy đến r - 1.",
            "Sửa vòng lặp thành 'for c in range(0, r + 1):'."
        ]
    },
    "quicksort": {
        "title": "Sắp xếp nhanh (QuickSort)",
        "topic": "Chia để trị & Sắp xếp",
        "error_type": "Comparison / Missing Duplicate Values",
        "explanation": "Điều kiện so sánh 'x > pivot' bỏ sót các phần tử có giá trị bằng đúng pivot.",
        "hints": [
            "Điều gì xảy ra nếu mảng đầu vào có nhiều số trùng nhau, ví dụ [3, 1, 3]?",
            "Các phần tử bằng pivot cần được gom vào nhánh bên phải hoặc bên trái.",
            "Sửa điều kiện lọc thành 'x >= pivot' (hoặc x <= pivot) để không làm mất phần tử trùng lặp."
        ]
    },
    "sieve": {
        "title": "Sàng nguyên tố Eratosthenes",
        "topic": "Thuật toán số học",
        "error_type": "Quantifier Inversion (any vs all)",
        "explanation": "Dùng 'any' thay vì 'all': chỉ cần không chia hết cho MỘT số nguyên tố thì đã vội coi là số nguyên tố.",
        "hints": [
            "Một số là nguyên tố khi nó không chia hết cho MỌI số nguyên tố đứng trước nó hay chỉ cần không chia hết cho một số?",
            "Số 9 không chia hết cho 2 (đúng) nhưng chia hết cho 3 (sai). Nếu dùng 'any' thì 9 sẽ bị coi nhầm là số nguyên tố.",
            "Đổi hàm 'any(...)' thành 'all(n % p > 0 for p in primes)'."
        ]
    },
    "sqrt": {
        "title": "Tính căn bậc hai bằng phương pháp Newton-Raphson",
        "topic": "Thuật toán tính toán xấp xỉ",
        "error_type": "Formula / Equation Formulation Error",
        "explanation": "So sánh abs(x - approx) thay vì so sánh sai số bình phương abs(x - approx ** 2).",
        "hints": [
            "Giá trị approx là căn bậc 2 của x, vậy approx mũ 2 phải xấp xỉ giá trị nào?",
            "Sai số đo lường là khoảng cách giữa x và approx bình phương.",
            "Sửa điều kiện dừng thành 'while abs(x - approx ** 2) > epsilon:'."
        ]
    },
    "to_base": {
        "title": "Chuyển đổi số nguyên sang hệ cơ số bất kỳ (Base Conversion)",
        "topic": "Xử lý chuỗi & Hệ đếm",
        "error_type": "String Concatenation Order",
        "explanation": "Cộng chuỗi thuận 'result + alphabet[i]' thay vì cộng ngược 'alphabet[i] + result' làm đảo lộn thứ tự chữ số.",
        "hints": [
            "Trong phép chia lấy phần dư chuyển đổi cơ số, chữ số tìm được đầu tiên là chữ số hàng thấp nhất (bên phải cùng) hay hàng cao nhất?",
            "Chữ số tìm ra sau phải nằm ở bên trái các chữ số tìm ra trước.",
            "Đổi phép ghép chuỗi thành 'result = alphabet[i] + result'."
        ]
    }
}

benchmark_items = []

for algo_name, info in META.items():
    c_path = CORRECT_DIR / f"{algo_name}.py"
    b_path = BUGGY_DIR / f"{algo_name}.py"
    t_path = TEST_DIR / f"{algo_name}.json"

    if not c_path.exists() or not b_path.exists():
        continue

    correct_code = c_path.read_text(encoding="utf-8")
    buggy_code = b_path.read_text(encoding="utf-8")

    c_lines = correct_code.splitlines()
    b_lines = buggy_code.splitlines()
    diff = [d for d in difflib.unified_diff(b_lines, c_lines, lineterm="")
            if d.startswith(("+", "-")) and not d.startswith(("+++", "---"))]

    test_cases = []
    if t_path.exists():
        try:
            raw_tests = [json.loads(line) for line in t_path.read_text(encoding="utf-8").strip().splitlines() if line.strip()]
            for t in raw_tests[:5]:
                test_cases.append({"input": str(t[0]), "expected_output": str(t[1])})
        except Exception:
            pass

    item = {
        "id": f"bench-qb-{algo_name}",
        "name": algo_name,
        "title": info["title"],
        "topic": info["topic"],
        "difficulty": "Trung bình",
        "error_type": info["error_type"],
        "bug_explanation": info["explanation"],
        "buggy_code": buggy_code.strip(),
        "correct_code": correct_code.strip(),
        "diff_summary": diff[:4],
        "pedagogical_hints": info["hints"],
        "test_cases": test_cases,
        "source": "QuixBugs Multi-lingual Program Repair Benchmark (MIT License)"
    }
    benchmark_items.append(item)

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(benchmark_items, f, ensure_ascii=False, indent=2)

print(f"Đã tạo thành công bộ dữ liệu {len(benchmark_items)} bài toán benchmark có bug và giải:")
print(f"File lưu tại: {OUTPUT_FILE}")

