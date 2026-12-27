# Học liệu VivaCode Python

Cập nhật: 21/10/2026. Đây là dữ liệu học tập đã triển khai, không phải số liệu sử dụng của sinh viên.

## Nội dung có trong bản dựng

| Thành phần | Số lượng | Tệp nguồn chạy ứng dụng |
|---|---:|---|
| Bài tập Python | 24: 8 dễ, 12 trung bình, 4 khó | `backend/data/exercises.json` |
| Ca kiểm thử | 192: 48 công khai, 144 ẩn ở API | Trong từng bài tập |
| Bài học tiếng Việt | 12 (lý thuyết đầy đủ, ~11.000–16.000 ký tự/bài) | `backend/data/lessons.json` |
| Câu hỏi quiz | 96: 8 câu cho mỗi bài học | `backend/data/quizzes.json` |
| Chương học | 6, mỗi chương 2 bài học và 4 bài tập | `backend/data/learning_paths.json` |
| Đoạn kiến thức truy xuất | 60: 10 đoạn cho mỗi chương | `backend/data/knowledge_base.json` |
| Tiến độ ban đầu | Chưa hoàn thành bài nào; XP, thời gian và chuỗi ngày bằng 0 | `backend/data/user_progress.json` |

Đề bài, starter code, gợi ý, lời giải tham chiếu, quiz và đoạn kiến thức tiếng Việt được tự biên soạn cho VivaCode. Nguồn đọc thêm trỏ tới tài liệu Python chính thức; nội dung không được chép hoặc dịch nguyên một khóa học upstream. Cách phân chia bài, kiểm thử và gợi ý học từ thiết kế đã khảo sát trong futurecoder. Chi tiết ghi nhận nguồn nằm trong [THIRD_PARTY_REFERENCES.md](./THIRD_PARTY_REFERENCES.md).

## Danh mục 24 bài

Các ID giữ ổn định để URL, bản nháp, hội thoại và bài nộp cùng tham chiếu một bài. Thứ tự ID không đồng nghĩa thứ tự khó tăng dần; giao diện cần dùng `chapter_id`, độ khó và `order` của lộ trình.

| ID | Bài | Chương | Độ khó |
|---|---|---:|---|
| ex-py-001 | In dãy số từ 1 đến N | 2 | Dễ |
| ex-py-002 | Tính giai thừa | 2 | Dễ |
| ex-py-003 | Kiểm tra số nguyên tố | 2 | Trung bình |
| ex-py-004 | Đảo ngược chuỗi | 1 | Dễ |
| ex-py-005 | Phần tử lớn nhất trong danh sách | 4 | Dễ |
| ex-py-006 | Sắp xếp danh sách tăng dần | 3 | Trung bình |
| ex-py-007 | Đếm tần suất chữ cái | 4 | Trung bình |
| ex-py-008 | Số Fibonacci thứ N | 3 | Trung bình |
| ex-py-009 | Thống kê văn bản nhiều dòng | 5 | Trung bình |
| ex-py-010 | Phép chia an toàn | 5 | Trung bình |
| ex-py-011 | Tìm vị trí đầu tiên bằng tìm kiếm nhị phân | 3 | Khó |
| ex-py-012 | Bảng điểm sinh viên | 6 | Khó |
| ex-py-013 | Tổng hai số nguyên | 1 | Dễ |
| ex-py-014 | Phân loại chẵn lẻ | 1 | Dễ |
| ex-py-015 | Tổng từ 1 đến N | 2 | Dễ |
| ex-py-016 | Đếm nguyên âm tiếng Anh | 1 | Dễ |
| ex-py-017 | Ước chung lớn nhất | 3 | Trung bình |
| ex-py-018 | Loại trùng và giữ thứ tự | 4 | Trung bình |
| ex-py-019 | Từ xuất hiện nhiều nhất | 4 | Trung bình |
| ex-py-020 | Tổng điểm từ JSON | 5 | Trung bình |
| ex-py-021 | Báo cáo bán hàng CSV | 5 | Trung bình |
| ex-py-022 | Đối tượng hình chữ nhật | 6 | Trung bình |
| ex-py-023 | Quản lý kho hàng theo lệnh | 6 | Khó |
| ex-py-024 | Mô phỏng tài khoản tích lũy | 6 | Khó |

Chương 1: Nhập môn Python. Chương 2: Nhập xuất và điều khiển. Chương 3: Hàm và module. Chương 4: Cấu trúc dữ liệu. Chương 5: Dữ liệu văn bản và ngoại lệ. Chương 6: Lập trình hướng đối tượng.

## Hợp đồng bài tập

Một chương trình một tệp `main.py`, đọc stdin, in stdout, không hỏi nhập bằng lời nhắc và không cần tệp phụ. Bài văn bản, CSV và JSON cũng nhận dữ liệu qua stdin. Mọi ví dụ và ca kiểm thử đều xác định được kết quả, không dùng thời gian hệ thống, số ngẫu nhiên hay mạng.

```json
{
  "id": "ex-py-001",
  "title": "In dãy số từ 1 đến N",
  "chapter_id": "ch-02",
  "topic": "Nhập xuất và điều khiển",
  "difficulty": "Dễ",
  "description": "Đề đầy đủ: yêu cầu, đầu vào, đầu ra, ví dụ.",
  "constraints": ["1 ≤ N ≤ 1000"],
  "tags": ["for", "range", "print", "input"],
  "starter_code": "n = int(input())\n# Hoàn thành chương trình.\n",
  "version": 1,
  "grader_version": 1,
  "time_limit": 3,
  "hints": ["Gợi hướng", "Chỉ kỹ thuật", "Nêu ca biên cần thử"],
  "test_cases": [
    {"input": "5\n", "expected_output": "1 2 3 4 5", "public": true, "is_hidden": false, "weight": 1}
  ],
  "reference_solution": "Lời giải tham chiếu chỉ dành cho máy chủ."
}
```

Đoạn trên minh họa một ca; dữ liệu thật luôn có đúng tám ca, hai ca đầu công khai và sáu ca sau ẩn. `constraints` là mảng chuỗi; `time_limit` tính bằng giây cho mỗi ca. `public` và `is_hidden` luôn đối nhau. Trọng số hiện bằng 1 nhưng schema cho phép trọng số nguyên dương khác.

Đề không áp đặt việc cấm `max`, `sorted`, `sum` hoặc bắt buộc class khi bộ chấm chỉ kiểm tra I/O. Các bài liên quan OOP và thuật toán nói rõ mục tiêu luyện tập, đồng thời công bố cách chấm. Đánh giá cấu trúc class hoặc chất lượng thiết kế cần rubric đọc code riêng; điểm I/O không tự xác nhận điều đó.

Hai ca công khai phục vụ ví dụ và giải thích. Ca ẩn kiểm tra thêm rỗng, âm, 0, giá trị biên, phần tử trùng, phá hòa, Unicode, CSV có ô đặt ngoặc kép và chuỗi lệnh thất bại không thay đổi trạng thái. 192 ca là bộ kiểm thử của phiên bản này, chưa phải chứng minh đúng với mọi đầu vào hợp lệ.

Với tám ca trọng số bằng nhau, điểm khi đạt từ 0 đến 8 ca lần lượt là **0, 12, 25, 37, 50, 62, 75, 87, 100** theo phép lấy phần nguyên. Chỉ đủ tám ca mới Accepted. Lỗi hạ tầng và hủy job không có điểm; quyết định này do backend, không do LLM hoặc dữ liệu seed.

## Bài học, quiz và lộ trình

Mỗi bài học có `id`, `title`, `chapter_id`, `chapter`, `order`, `summary`, Markdown `content`, `duration_minutes`, `exercise_ids`, `source_url`, `source_title`, `version`. Thời lượng 12 phút là ước lượng gợi ý đọc, không phải thống kê thời gian học thật. Mỗi bài học gắn hai bài tập cùng chương.

Mỗi quiz có dạng:

```json
{
  "id": "quiz-py-001",
  "lesson_id": "lesson-py-001",
  "title": "Tự kiểm tra: Biến, số và dữ liệu vào ra",
  "version": 1,
  "questions": [{
    "id": "q-py-001-1",
    "prompt": "input() trả về kiểu dữ liệu nào?",
    "question": "input() trả về kiểu dữ liệu nào?",
    "options": ["int", "str", "float", "bool"],
    "correct_index": 1,
    "explanation": "input đọc một dòng dưới dạng str."
  }]
}
```

`prompt` và `question` cùng nội dung để tương thích hợp đồng frontend/backend. Chỉ số đáp án bắt đầu từ 0. Mỗi câu có bốn lựa chọn khác nhau và một đáp án. API công khai chỉ gửi ID, nội dung và lựa chọn trước khi nộp; đáp án và giải thích thuộc dữ liệu chấm ở server. Quiz hiện đo nhớ và hiểu kiến thức cơ bản; kết quả quiz không thay điểm bài lập trình.

Lộ trình gồm `ch-01` đến `ch-06`, mỗi chương có `lesson_ids`, `exercise_ids` và bốn `sub_goals`. Mỗi mục tiêu liên kết một `lesson_id` với một `exercise_id`; trạng thái seed là `available`, tiến độ bằng 0. Backend phủ tiến độ thật từ dữ liệu người học; seed không giả lập bài đã hoàn thành.

## Kho truy xuất và dữ liệu riêng

60 đoạn kiến thức có `id`, `title`, `content`, `category`, `chapter_id`, `tags`, `source_url`, `source_title`, `source_type`, `author`, `language`, `version`. Nội dung tiếng Việt tự soạn; nguồn đọc thêm đều dùng miền `docs.python.org`. Kho này chứa giải thích khái niệm và lỗi thường gặp, không chứa `reference_solution` hay `test_cases` của bài tập.

`exercises.json` và `quizzes.json` là dữ liệu của server. API cần tạo đối tượng công khai có chủ đích; không trả trực tiếp toàn bộ JSON. Không đưa lời giải tham chiếu, ca ẩn hoặc đáp án quiz chưa nộp vào frontend, context LLM, log chat hay chỉ mục retrieval. Dữ liệu seed có trong mã nguồn để phát triển và kiểm chứng; “ẩn” ở đây mô tả quyền nhìn thấy qua API của người học, không phải bí mật đối với người có quyền đọc repository.

## Tái sinh và kiểm tra

Chạy từ thư mục gốc project, bằng Python 3.10 trở lên, không cần dependency ngoài thư viện chuẩn:

```powershell
python scripts/seed_curriculum.py
python scripts/seed_learning_material.py
python scripts/validate_content.py
python scripts/validate_content.py --run-references
```

Hai lệnh seed ghi đè **chỉ sáu tệp JSON học liệu/tiến độ mẫu** trong `backend/data`; không xóa hoặc sửa database của người học. Chỉ tái sinh sau khi đã lưu thay đổi nội dung cần giữ. Các bản chỉnh sửa nên cập nhật trong script seed để không mất khi tái sinh.

Validator mặc định chỉ đọc và kiểm tra JSON/schema/ID/liên kết/số lượng/quiz/public–hidden/tiến độ rỗng, đồng thời parse starter và reference bằng AST. Cờ `--run-references` chạy **lời giải tham chiếu do project tự biên soạn và đã xem xét** trong thư mục tạm, dùng đúng stdin của mỗi ca, timeout ba giây và môi trường tối thiểu không sao chép API key. Đây là công cụ kiểm tra học liệu, không phải sandbox chạy code sinh viên. Không dùng nó với JSON từ nguồn không tin cậy. Việc chạy code người học phải qua runner riêng của backend.

Kết quả kiểm tra ngày 21/10/2026: schema/liên kết PASS, **192/192 ca** của 24 lời giải tham chiếu PASS. Kiểm tra này xác nhận reference khớp dữ liệu mong đợi; nó không thay kiểm thử runner Docker, API hay giao diện.

## Khi cập nhật một bài

1. Chốt rõ hợp đồng stdin/stdout, ca rỗng, cách phá hòa và điều kiện đầu vào.
2. Cập nhật nguồn trong `scripts/seed_curriculum.py`; thêm ca biên với kết quả được tính độc lập bằng tay hoặc phương pháp khác.
3. Giữ ID nếu vẫn là cùng bài. Tăng `version` và `grader_version` khi đổi hợp đồng hoặc bộ test của một bản đã phát hành; không diễn giải lại điểm cũ theo test mới.
4. Điều chỉnh lesson/quiz/lộ trình liên quan trong `scripts/seed_learning_material.py`.
5. Tái sinh và chạy hai chế độ validator. Kiểm tra API tiếp tục lọc trường riêng.
6. Trước phát hành, chạy thêm test backend và một luồng chọn bài → chạy → nộp → xem điểm trong giao diện.

Đây là bản seed phát triển đầu tiên thay dữ liệu demo trước đó. Các ID đầu vẫn giữ chủ đề quen thuộc nhưng hợp đồng đầu vào đã chuẩn hóa; hệ thống đã triển khai trước khi thay seed cần quản lý phiên bản/migration riêng.
