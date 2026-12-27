# Tiến độ triển khai ngày 21/10/2026

Project: `D:\nckh\vivacode-learn-chat-main (1)`.

## Đã tiếp tục trong phiên này

- Thay trang Lab cũ đang import API không còn tồn tại (làm build thất bại) bằng trang ghép các component ChatPanel, LabResults và hook useLabDraft đã có.
- Kết nối đề bài, bản nháp theo phiên/bài/version, tự lưu máy chủ, snapshot trước import/reset, mở tệp UTF-8 và tải code.
- Editor đổi sáng/tối theo theme, giữ editor khi đổi panel; stdin nhiều dòng, Ctrl+S và Ctrl+Enter trong editor.
- Nối tạo job, polling, dừng, nộp với idempotency key khi retry cùng code, lịch sử nộp và cảnh báo kết quả thuộc code cũ.
- Nối hội thoại lưu theo bài và chế độ giải thích/gợi ý/debug; format bỏ qua phản hồi nếu code đã thay đổi.
- Sửa dấu ngoặc dư trong LabResults vốn chưa được trang cũ sử dụng.
- Bản Lab trước thay đổi giữ ở `frontend/src/pages/Lab.tsx.bak`.

## Bằng chứng kiểm tra

- `npm.cmd run build`: đạt; còn cảnh báo bundle lớn và dữ liệu Browserslist cũ.
- `npx.cmd tsc -p tsconfig.app.json --noEmit`: đạt.
- `../.venv/Scripts/python.exe -m unittest discover -s tests -v` từ backend: 20/20 đạt. Các test API dùng runner giả lập, không chứng minh Docker hoạt động.
- `.venv/Scripts/python.exe scripts/browser_smoke_lab.py`: đạt trên browser thật; code/stdin còn sau reload, panel đề/AI mở được, request Run được xử lý, viewport 1440/1024/390 không tràn ngang, không có pageerror.

## Chưa nghiệm thu

- `/api/health`: Docker Linux chưa sẵn sàng. Chưa kiểm chứng Run/Stop/Submit thật trên sandbox. Mở Docker Desktop với Linux containers, build image bằng `docker build -t vivacode-python:local backend/runner`, sau đó chạy kiểm thử runtime.
- AI báo đã cấu hình; phiên này chưa gọi provider thật để kiểm chứng câu trả lời.
- Đã bổ sung menu Tệp/Chỉnh sửa/Lựa chọn/Xem/Chạy/Trợ giúp và bố cục desktop ba panel có thanh kéo; màn nhỏ tiếp tục dùng tab. Cần kiểm tra tương tác trực tiếp trên trình duyệt.
- Cần kiểm thử thao tác import/reset/format/clipboard, conflict nhiều tab, theme trong Lab và luồng hai bài mẫu thật trước khi đánh dấu checklist sản phẩm.

## Mở ứng dụng

Backend (từ thư mục backend): `../.venv/Scripts/python.exe -m uvicorn main:app --host 127.0.0.1 --port 8000`.
Frontend (từ frontend): `npm.cmd run dev`.
Địa chỉ: http://127.0.0.1:8080/.

## Tiếp tục ngày 26/10/2026

- Tích hợp menu IDE vào Lab: Tệp (mở, tải, lưu, đặt lại), Chỉnh sửa (hoàn tác, làm lại, chọn tất cả), Xem (đề/code/trợ lý), Chạy (chạy, dừng, nộp, định dạng) và Trợ giúp (phím tắt).
- Các mục menu gọi lại cùng thao tác của thanh công cụ; hoàn tác/làm lại và chọn tất cả tác động trực tiếp lên CodeMirror.
- Kiểm tra `npm.cmd run build` và `npx.cmd tsc -p tsconfig.app.json --noEmit`: đạt. Build còn cảnh báo dữ liệu Browserslist cũ và bundle JavaScript lớn.
- Hoàn thiện desktop ba panel kéo chỉnh; thêm menu Lựa chọn, tìm/thay thế, chú thích, thụt lề, chọn dòng và nhân đôi dòng.


## Tiếp tục ngày 26/10/2026 (bố cục Lab)

- Desktop hiển thị đồng thời đề bài, editor/kết quả và trợ lý; hai thanh kéo điều chỉnh tỉ lệ cột. Màn nhỏ dùng lại các tab để chuyển từng panel.
- Menu có các lệnh cơ bản cho Tệp, Chỉnh sửa, Lựa chọn, Xem, Chạy và Trợ giúp; lệnh thao tác editor được nối với CodeMirror.
- 
pm.cmd run build và 
px.cmd tsc -p tsconfig.app.json --noEmit đạt sau khi sửa lỗi tên lệnh thụt lề. Build còn cảnh báo Browserslist cũ và bundle lớn.
- Còn cần kiểm chứng tương tác trên trình duyệt và môi trường Docker/provider thật theo checklist nghiệm thu.

