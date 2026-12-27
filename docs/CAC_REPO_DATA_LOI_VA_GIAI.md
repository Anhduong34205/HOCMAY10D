# 📚 Tổng Hợp Các Repo GitHub Về Bài Tập, Lời Giải Chuẩn Và Mã Lỗi Sinh Viên (Bug Datasets) Cho Nghiên Cứu Khoa Học

Tài liệu này tổng hợp các kho dữ liệu (benchmark & datasets) mã nguồn mở uy tín nhất trên thế giới về **mã nguồn có lỗi của sinh viên (buggy student code)**, **lời giải chuẩn (correct solutions)**, **loại lỗi (error categories)** và **bộ kiểm thử (test cases)** phục vụ trực tiếp cho đề tài Nghiên cứu khoa học **VivaCode**.

---

## 🏆 Bảng So Sánh Các Repo / Benchmark Hàng Đầu

| Tên Repo / Dataset | Tổ chức / Tác giả | Đặc điểm dữ liệu | Loại lỗi hỗ trợ | Giấy phép | Trạng thái tích hợp |
|---|---|---|---|:---:|:---:|
| **[QuixBugs](https://github.com/jkoppel/QuixBugs)** | MIT / James Koppel | 40 thuật toán kinh điển; mỗi bài có 1 bản lỗi 1 dòng + 1 bản chuẩn + test cases | Lỗi ngữ nghĩa, logic, biên, điều kiện dừng, phép toán | MIT | **Đã tải về & trích xuất vào dự án** |
| **[Refactory](https://github.com/nus-apr/refactory)** | ĐH Quốc gia Singapore (NUS) | 4.225 bài nộp sinh viên thật (1.783 bài lỗi, 2.442 bài đúng) của 361 sinh viên CS1 | Lỗi tư duy sinh viên, cú pháp, logic, sai kiểu dữ liệu | Học thuật (ASE '19) | Đã có tài liệu & kịch bản trích xuất |
| **[futurecoder](https://github.com/alexmojaki/futurecoder)** | Alex Hall | Khóa học Python tương tác, bài tập, tests, hint và bảng nhận diện lỗi thường gặp | Lỗi người mới bắt đầu (Syntax, Off-by-one, NameError) | MIT | Tham khảo kiến trúc sư phạm |
| **[Project CodeNet](https://github.com/IBM/Project_CodeNet)** | IBM Research | Hàng triệu bài nộp Python phân nhãn Accepted, Wrong Answer, Runtime Error, Compile Error | Phổ lỗi rộng từ cơ bản đến thuật toán nâng cao | Apache-2.0 | Khảo sát cho nghiên cứu mở rộng |
| **[ErrorCLR / COJ2022](https://github.com/SiqiHan/ErrorCLR)** | Siqi Han et al. | Dataset các bài tập nhập môn lập trình có phân loại lỗi ngữ nghĩa và sửa lỗi | Semantic Errors, sửa lỗi tự động | MIT | Nghiên cứu liên quan |

---

## 🔍 Chi Tiết Từng Nguồn Dữ Liệu Và Cách Khai Thác

### 1. QuixBugs (`jkoppel/QuixBugs`) — Đã tích hợp sẵn vào VivaCode
- **Địa chỉ:** `https://github.com/jkoppel/QuixBugs`
- **Bài báo gốc:** *“QuixBugs: A Multi-Lingual Program Repair Benchmark Set Based on the Quixey Challenge”* (ICSE Companion 2018).
- **Vị trí trong dự án VivaCode:**
  - Kho gốc đã clone: `data/benchmarks/quixbugs/`
  - Bộ dữ liệu chuẩn hoá JSON: `data/evaluation/buggy_code_benchmark.json`
- **Đặc điểm dữ liệu:**
  - Gồm 40 thuật toán lập trình cơ bản và trung bình bằng Python: `quicksort`, `mergesort`, `gcd`, `bitcount`, `pascal`, `sieve`, `knapsack`, `lis`, `find_first_in_sorted`, `max_sublist_sum`, v.v.
  - Mỗi bài toán có:
    1. **Code lỗi điển hình (`python_programs/`):** Chỉ chứa 1 khiếm khuyết logic vi tế (single-line bug) mà sinh viên hay mắc phải.
    2. **Lời giải chuẩn (`correct_python_programs/`):** Code chuẩn mực để đối sánh.
    3. **Bộ test cases JSON (`json_testcases/`):** Đầu vào và kết quả mong đợi để kiểm chứng việc sửa lỗi.
- **Giá trị đối với đề tài VivaCode:**
  - Dùng làm **bộ kiểm thử chuẩn (Gold Standard Benchmark)** để đánh giá khách quan chế độ **Debug AI** và **Gợi ý 3 mức độ (Hint 1/2/3)** của Chatbot.
  - Kiểm tra xem Chatbot có chỉ đúng dòng lỗi và nguyên nhân mà không để lộ lời giải hoàn chỉnh hay không.

---

### 2. Refactory Dataset (`nus-apr/refactory`) — Dữ liệu sinh viên thật từ NUS
- **Địa chỉ:** `https://github.com/nus-apr/refactory`
- **Bài báo gốc:** *“Re-factoring based Program Repair applied to Programming Assignments”* (IEEE/ACM ASE 2019).
- **Đặc điểm dữ liệu:**
  - Thu thập từ **361 sinh viên năm nhất** môn Lập trình Python (CS1010S) tại Đại học Quốc gia Singapore (NUS).
  - Gồm 5 bài toán nền tảng (tính toán, xử lý chuỗi, lặp danh sách) với:
    - **1.783 bài nộp bị lỗi (Buggy attempts)** thực tế của sinh viên.
    - **2.442 bài nộp đạt điểm tối đa (Correct attempts)** của sinh viên.
    - Bộ test suite chính xác từ giảng viên (`input_x.txt` và `output_x.txt`).
- **Giá trị đối với đề tài VivaCode:**
  - Là minh chứng thực nghiệm có giá trị học thuật cao nhất để đưa vào báo cáo NCKH: chứng minh hệ thống VivaCode có khả năng chẩn đoán các lỗi thực tế do sinh viên viết ra chứ không chỉ lỗi giả định.

---

### 3. futurecoder (`alexmojaki/futurecoder`) — Gợi ý sư phạm & Bắt lỗi thường gặp
- **Địa chỉ:** `https://github.com/alexmojaki/futurecoder`
- **Đặc điểm:**
  - Cung cấp các bài tập kèm theo cơ chế phát hiện **Misconceptions (hiểu lầm phổ biến)** của người mới học Python.
  - Ví dụ: Sinh viên viết `input("Nhập n: ")` thay vì `input()`, viết `list = [1, 2]` đè từ khóa chuẩn, nhầm lẫn giữa `=` và `==`, nhầm thụt lề trong vòng lặp `for`.
- **Áp dụng vào VivaCode:**
  - Đã tích hợp các quy tắc phân tích tĩnh AST trong `backend/intelligence.py` để phát hiện cảnh báo sớm cho người học.

---

## 🛠️ Hướng Dẫn Sử Dụng Bộ Dữ Liệu Benchmark Trong Dự Án

### 1. Xem dữ liệu mẫu vừa trích xuất
Tệp dữ liệu đã được tạo sẵn tại:
```text
data/evaluation/buggy_code_benchmark.json
```
Mỗi mục trong tệp JSON bao gồm:
```json
{
  "id": "bench-qb-quicksort",
  "name": "quicksort",
  "title": "Sắp xếp nhanh (QuickSort)",
  "topic": "Chia để trị & Sắp xếp",
  "error_type": "Comparison / Missing Duplicate Values",
  "bug_explanation": "Điều kiện so sánh 'x > pivot' bỏ sót các phần tử có giá trị bằng đúng pivot.",
  "buggy_code": "def quicksort(arr):\n    ...",
  "correct_code": "def quicksort(arr):\n    ...",
  "diff_summary": [
    "-    greater = quicksort([x for x in arr[1:] if x > pivot])",
    "+    greater = quicksort([x for x in arr[1:] if x >= pivot])"
  ],
  "pedagogical_hints": [
    "Điều gì xảy ra nếu mảng đầu vào có nhiều số trùng nhau, ví dụ [3, 1, 3]?",
    "Các phần tử bằng pivot cần được gom vào nhánh bên phải hoặc bên trái.",
    "Sửa điều kiện lọc thành 'x >= pivot' để không làm mất phần tử trùng lặp."
  ],
  "test_cases": [...]
}
```

### 2. Chạy lại script trích xuất hoặc mở rộng thêm bài
Khi cần cập nhật hoặc trích xuất thêm các bài toán mới:
```powershell
python scripts/build_buggy_dataset.py
```
Script sẽ tự động đọc từ kho QuixBugs, tổng hợp diff lỗi, phân loại và sinh tệp JSON tiếng Việt chuẩn hóa.

### 3. Đưa vào báo cáo và thuyết minh đề tài NCKH
Trong Báo cáo tổng kết đề tài hoặc Slide thuyết trình trước Hội đồng:
- **Tại Chương 3 (Cơ sở dữ liệu & Tri thức hệ thống):** Nêu rõ VivaCode kế thừa và tích hợp các bộ benchmark chuẩn quốc tế (`QuixBugs Benchmark` và `Refactory CSEd Dataset`).
- **Tại Chương 4 (Thực nghiệm & Đánh giá kết quả):** Sử dụng 20 thuật toán có lỗi trong `buggy_code_benchmark.json` để thử nghiệm khả năng phát hiện lỗi của Chatbot:
  - Tỷ lệ phát hiện đúng dòng lỗi.
  - Tỷ lệ gợi ý giải pháp tăng dần 3 mức độ (Hint 1/2/3) mà không để lộ đáp án.
  - So sánh thời gian phản hồi và độ chính xác giữa chế độ có Retrieval (RAG) và chế độ LLM thuần.

