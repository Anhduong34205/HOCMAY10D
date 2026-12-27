# Nguồn tham khảo và phần tự triển khai

Cập nhật: 21/10/2026. Danh sách dưới ghi nhận nguồn thiết kế và vai trò áp dụng. Việc đọc một repository không đồng nghĩa toàn bộ repository được nhập vào VivaCode.

## Các nguồn thiết kế

| Nguồn | Giấy phép được ghi trong khảo sát | Phần áp dụng | Cách sử dụng trong bản dựng |
|---|---|---|---|
| [Iris / EduTelligence](https://github.com/ls1intum/edutelligence/tree/main/iris) | [MIT](https://github.com/ls1intum/edutelligence/blob/main/LICENSE) | Gia sư nhận đề, code, lịch sử, lỗi; phản hồi gợi mở và mức hỗ trợ | Tham khảo mô hình ngữ cảnh; prompt tiếng Việt và luồng VivaCode tự viết |
| [Towards AI Tutor](https://github.com/towardsai/ai-tutor-app) | [Apache-2.0](https://github.com/towardsai/ai-tutor-app/blob/main/LICENSE) | Tách retrieval, hội thoại, nguồn kiến thức và bộ đánh giá | Tự triển khai với FastAPI, SQLite và kho tiếng Việt; không nhập checkpoint hay corpus upstream |
| [futurecoder](https://github.com/alexmojaki/futurecoder) | [MIT](https://github.com/alexmojaki/futurecoder/blob/main/LICENSE.txt) | Luồng đọc → làm bài → kiểm thử → gợi ý, cấu trúc học liệu | 24 đề, 192 test, 12 lesson, 36 câu quiz và 60 đoạn kiến thức đều tự biên soạn cho VivaCode |
| [CodeTutor](https://github.com/AllaAndreevna/CodeTutor) | Khảo sát chưa xác minh được giấy phép tái sử dụng chuẩn | Ý tưởng tách hỏi lý thuyết, kiểm tra cú pháp, gợi ý | Chỉ tham khảo thiết kế; không sao chép mã nguồn, prompt hay dữ liệu |
| [Piston](https://github.com/engineer-man/piston) | [MIT](https://github.com/engineer-man/piston/blob/master/license) | Tách thực thi code khỏi API, hợp đồng stdin/stdout, timeout/tài nguyên | Tham khảo kiến trúc adapter. Bộ runner của VivaCode cần xem tài liệu backend để biết runtime đang cấu hình; không mặc định phụ thuộc public API Piston |

Thông tin giấy phép trong bảng xuất phát từ [bản khảo sát repo](./REPO_THAM_KHAO_VA_AP_DUNG.md). Không có mã upstream hoặc nội dung khóa học nào được vendoring bởi phần xây dựng học liệu. Các liên kết dùng để ghi nhận và đọc thêm; không có tuyên bố rằng kết quả thực nghiệm của những dự án này là kết quả của VivaCode.

## Học liệu và tài liệu Python

Nội dung tiếng Việt do VivaCode tự biên soạn. Đoạn giải thích, ví dụ và bài tập trình bày kiến thức Python cơ bản; không dịch nguyên chương hoặc nhập corpus từ một khóa học khác. Các nguồn chính thức để người học đối chiếu:

- [Python Tutorial](https://docs.python.org/3/tutorial/): kiểu dữ liệu, điều khiển, hàm, module, cấu trúc dữ liệu, ngoại lệ và class.
- [Built-in Functions](https://docs.python.org/3/library/functions.html): `input`, `print`, `int`, `len`, `max` và các hàm liên quan.
- [Built-in Types](https://docs.python.org/3/library/stdtypes.html): `str`, `list`, `dict`, `set`, `range` và phương thức.
- [Sorting HOW TO](https://docs.python.org/3/howto/sorting.html): khóa sắp xếp và cách dùng `sort`/`sorted`.
- [Standard Library: json](https://docs.python.org/3/library/json.html), [csv](https://docs.python.org/3/library/csv.html), [math](https://docs.python.org/3/library/math.html), [bisect](https://docs.python.org/3/library/bisect.html).
- [Giấy phép tài liệu Python](https://docs.python.org/3/license.html).

Metadata của mỗi bài học và đoạn kiến thức có URL phù hợp để mở nguồn trực tiếp. URL dẫn tới mục giải thích khái niệm; lời văn Việt trong corpus là bản soạn mới, không phải trích dẫn nguyên văn. Lời giải tham chiếu và dữ liệu test do project tự viết, chỉ dùng ở backend và công cụ kiểm tra học liệu.

## Dependency và việc nhập mã sau này

Danh sách dependency thực tế nằm trong manifest frontend/backend và lockfile. Không coi bảng trên là danh sách package đã cài. CodeMirror, shadcn/Radix, React và các dependency hiện có cần giữ thông báo giấy phép theo package khi phân phối; việc khảo sát repo ngoài không thay thế bước này.

Nếu sau này lấy trực tiếp tệp mã hoặc tài sản từ upstream, ghi thêm repository, commit/tag cụ thể, đường dẫn gốc, tác giả/copyright, giấy phép, phần chỉnh sửa và kiểm tra đã chạy. Giữ `LICENSE`, `NOTICE` hoặc thông báo đi kèm theo điều kiện của tệp đó. Kiểm tra riêng dữ liệu, hình ảnh và học liệu bên ngoài mà repository nhắc đến. Với CodeTutor chưa rõ giấy phép, tiếp tục tự triển khai cho tới khi quyền tái sử dụng được xác nhận.
