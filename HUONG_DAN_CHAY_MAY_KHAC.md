# HƯỚNG DẪN MỞ VÀ CHẠY DỰ ÁN VIVACODE TRÊN MÁY TÍNH MỚI

Tài liệu này hướng dẫn chi tiết cách giải nén, cài đặt và khởi chạy hệ thống **VivaCode (Nền tảng học lập trình Python có Trợ lý AI sư phạm)** trên một máy tính khác (Windows).

---

## 1. YÊU CẦU MÔI TRƯỜNG TRÊN MÁY MỚI

Để chạy dự án, máy tính mới cần cài sẵn 2 công cụ cơ bản sau:
1. **Python 3.10 trở lên** (Khuyên dùng Python 3.11 hoặc 3.12, 3.13):
   - Tải từ trang chủ: [https://www.python.org/downloads/](https://www.python.org/downloads/)
   - ⚠️ **LƯU Ý QUAN TRỌNG:** Khi cài đặt, hãy tích chọn ô **"Add Python to PATH"** (hoặc "Add python.exe to PATH") ở màn hình đầu tiên.
2. **Node.js LTS (18 trở lên)**:
   - Tải từ trang chủ: [https://nodejs.org/](https://nodejs.org/) (chọn bản LTS).

---

## 2. CÁCH KHỞI CHẠY NHANH NHẤT (1-CLICK)

Sau khi giải nén tệp zip vào một thư mục trên máy mới:

### Cách 1: Chạy file cài đặt tự động (Khuyên dùng lần đầu)
1. Nhấp đúp chuột vào file:
   ```text
   cai-dat.bat
   ```
   *File này sẽ tự động kiểm tra Python, cài các thư viện backend (`fastapi`, `uvicorn`, `google-genai`...), kiểm tra Node.js và cài thư viện frontend (`npm install`).*
2. Sau khi cài đặt hoàn tất, nhấp đúp vào:
   ```text
   run-demo.bat
   ```
   *Hệ thống sẽ tự động bật Backend (cổng 8000), bật Frontend (cổng 8080) và tự động mở trình duyệt web lên địa chỉ `http://127.0.0.1:8080`.*

### Cách 2: Chạy trực tiếp `run-demo.bat`
Nếu máy đã có sẵn các thư viện (hoặc bạn dùng bản zip đầy đủ `vivacode-full-offline.zip`), bạn chỉ cần nhấp đúp:
```text
run-demo.bat
```
Script sẽ tự động kiểm tra và khởi động cả 2 server.

---

## 3. CÁCH CHẠY THỦ CÔNG QUA TERMINAL (NẾU CẦN)

Nếu bạn muốn mở từng cửa sổ dòng lệnh riêng biệt:

### Bước 1: Khởi động Backend API (Cửa sổ Terminal 1)
```powershell
cd backend
pip install -r requirements.txt
python -m uvicorn main:app --host 127.0.0.1 --port 8000 --reload
```
- Server API sẽ chạy tại: `http://127.0.0.1:8000`
- Xem tài liệu Swagger UI: `http://127.0.0.1:8000/docs`

### Bước 2: Khởi động Frontend Web (Cửa sổ Terminal 2)
```powershell
cd frontend
npm install
npm run dev
```
- Giao diện web sẽ chạy tại: `http://127.0.0.1:8080`

---

## 4. CÁC ĐỊA CHỈ TRUY CẬP HỆ THỐNG

| Tính năng | Đường dẫn (URL) | Mô tả |
| :--- | :--- | :--- |
| **Giao diện chính** | [http://127.0.0.1:8080](http://127.0.0.1:8080) | Trang chủ, tổng quan tiến độ, bong bóng chat AI toàn cục. |
| **Phòng thực hành Lab** | [http://127.0.0.1:8080/lab](http://127.0.0.1:8080/lab) | IDE 2 cột, chạy code stdin, nộp chấm điểm, gợi ý Socratic. |
| **Kho bài tập** | [http://127.0.0.1:8080/exercises](http://127.0.0.1:8080/exercises) | 50 bài tập chuẩn (26 Dễ, 16 Trung bình, 8 Khó + QuixBugs). |
| **Lộ trình học** | [http://127.0.0.1:8080/learning-path](http://127.0.0.1:8080/learning-path) | 6 chương từ Nhập môn đến Cấu trúc dữ liệu & Thuật toán. |
| **Thư viện tài liệu** | [http://127.0.0.1:8080/documents](http://127.0.0.1:8080/documents) | 12 bài học lý thuyết & 36 câu trắc nghiệm Quiz chấm điểm ngay. |
| **Hồ sơ năng lực** | [http://127.0.0.1:8080/profile](http://127.0.0.1:8080/profile) | Thống kê bài giải, biểu đồ kỹ năng, xuất báo cáo CSV. |
| **Swagger API Docs** | [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) | Kiểm thử trực tiếp 20+ API endpoints. |

---

## 5. CÁC TỆP ĐÓNG GÓI TRONG THƯ MỤC

1. `vivacode-clean-src.zip`:
   - Bản gọn nhẹ (~2.5 MB).
   - Đã loại bỏ các tệp rác, cache, `node_modules` và `.venv`.
   - Cực kỳ thuận tiện để gửi qua Zalo, Email, USB, Google Drive, giải nén siêu nhanh không lo lỗi đường dẫn dài.
   - Khi sang máy mới chỉ cần chạy `cai-dat.bat` là xong.

2. `vivacode-full-offline.zip`:
   - Bản đầy đủ (~68 MB).
   - Đã đóng gói sẵn toàn bộ `frontend/node_modules`.
   - Có thể mở và chạy trực tiếp mà không cần chờ `npm install`.

