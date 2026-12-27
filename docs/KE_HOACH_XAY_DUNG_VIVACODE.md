# Kế hoạch xây dựng hoàn chỉnh bản mô phỏng VivaCode

Ngày lập: 21/10/2026. Hạn theo thuyết minh: 31/12/2026.

**Cập nhật yêu cầu sản phẩm ngày 21/10/2026:** giao diện sáng/tối, danh sách bài Dễ/Trung bình/Khó, Mini IDE có menu File/Edit hoạt động, Run/Stop, chatbot thật và chấm điểm 0–100. Xem đặc tả hành vi, menu, chấm điểm và lịch triển khai đã chốt trong [KE_HOACH_TRIEN_KHAI_SAN_PHAM.md](./KE_HOACH_TRIEN_KHAI_SAN_PHAM.md). Tài liệu tổng thể này đã được điều chỉnh theo phạm vi mới; các phần nghiên cứu vẫn tiếp tục áp dụng.

Căn cứ: thuyết minh đề tài người dùng cung cấp và mã nguồn tại `D:\nckh\vivacode-learn-chat-main (1)`. Người dùng đã chọn **Python**, tiếp tục từ project hiện tại. Đây là kế hoạch triển khai, chưa phải xác nhận tính năng đã hoàn thành hoặc kết quả thực nghiệm.

## 1. Định hướng và kết quả cần bàn giao

Xây dựng **01 chương trình mô phỏng chatbot hỗ trợ rèn luyện kỹ năng lập trình Python**, phục vụ kiến thức nền tảng của môn Kỹ thuật lập trình. Tận dụng frontend React và backend FastAPI hiện có, hoàn thiện các chức năng có thể kiểm chứng.

Trải nghiệm hoàn chỉnh cần đạt:

> Người học mở một bài học, hỏi AI về kiến thức và tiếp tục trao đổi theo ngữ cảnh; chọn bài tập, viết Python, chạy thử, nhận phân tích lỗi và gợi ý tăng dần; nộp bài để chấm bằng test; xem tiến độ có căn cứ và mở lại được toàn bộ dữ liệu sau khi tải lại ứng dụng.

Thành công được đánh giá qua chương trình chạy được, bộ kiểm thử, nguồn học liệu, chất lượng phản hồi và số liệu so sánh. Giao diện nhiều agent không tự chứng minh hệ thống thông minh hơn.

Các đầu ra bàn giao:

1. Mã nguồn frontend, backend, bộ chạy code và cấu hình tái lập môi trường.
2. Bộ học liệu, bài tập, test, quiz và thông tin xuất xứ.
3. Bộ đánh giá cố định, script chạy thực nghiệm, dữ liệu kết quả đã ẩn danh.
4. Tài liệu yêu cầu, kiến trúc, API, mô hình dữ liệu, hướng dẫn sử dụng và chạy demo.
5. Báo cáo quá trình nghiên cứu, slide, kịch bản và video demo. Theo thuyết minh, báo cáo là hồ sơ tổng kết, không tính thêm thành một sản phẩm nghiên cứu.

## 2. Phân tích thuyết minh và những nội dung cần làm rõ

### 2.1. Các yêu cầu thực sự phải chứng minh

| Yêu cầu trong thuyết minh | Cách hiện thực trong VivaCode | Bằng chứng cần có |
|---|---|---|
| Tiếp nhận câu hỏi tự nhiên | Chat tiếng Việt, hỗ trợ thuật ngữ lập trình tiếng Anh | Bộ câu hỏi có nhãn và kết quả xử lý |
| Phân tích ngữ nghĩa/ngữ cảnh | Nhận diện ý định, chủ đề, code/bài tập đang nói đến và câu hỏi nối tiếp | Đánh giá phân loại và hội thoại nhiều lượt |
| Truy xuất tri thức lập trình | Tìm trong học liệu đã tuyển chọn và đưa đoạn liên quan vào ngữ cảnh sinh câu trả lời | Tài liệu truy xuất, nguồn dẫn, Recall@k |
| Phân tích mã nguồn | Phân tích cú pháp, cấu trúc AST, một tập luật ngữ nghĩa cơ bản và kết quả chạy test | Chẩn đoán theo dòng và bộ code đối chiếu |
| Quản lý hội thoại | Lưu lịch sử theo người học/cuộc hội thoại, khôi phục và cấp ngữ cảnh cho mô hình | Kiểm thử tải lại, đổi chủ đề, cách ly lịch sử |
| Gợi ý theo mức độ | Ba mức gợi ý, hướng dẫn từng bước, không đưa nguyên lời giải bài đang làm | Bộ tình huống kiểm tra chất lượng gợi ý |
| Đánh giá năng lực bước đầu | Kết quả test, quiz, lỗi lặp lại, mức hỗ trợ cần dùng | Hồ sơ có liên kết đến bằng chứng học tập |
| Đánh giá hiệu quả | So sánh baseline và dùng thử có rubric | Số liệu gốc, cách tính, giới hạn và ca thất bại |

Năng lực học tập được mô tả dưới dạng nhận xét thăm dò. Không suy ra một sinh viên đã thành thạo chỉ vì hỏi nhiều, chạy code thành công hoặc có một bài vượt test.

### 2.2. Các điểm cần rà soát trong văn bản

- Mốc “Xây dựng thuyết minh: 12/2026” nằm sau các bước nghiên cứu. Cần kiểm tra lại mốc thực tế với cố vấn, không điền hồi tố công việc chưa thực hiện.
- Các cụm “VivaCode”, “chatbot hội thoại” và “vấn đáp ảo” cần thống nhất. Tài liệu hiện không đặt yêu cầu thi vấn đáp, giọng nói hay nhận dạng tiếng nói.
- Mục 13.1 ghi sản phẩm phần mềm “Không” nhưng có chương trình mô phỏng. Cần thống nhất cách phân loại theo biểu mẫu với cố vấn.
- Chú thích dẫn đến các mục 11.2/12.1 cần kiểm tra lại đánh số.
- Tổng quan cần dẫn nghiên cứu cụ thể. Nhận định rộng rằng các công cụ hiện có chưa duy trì ngữ cảnh cần bằng chứng; nên tập trung vào khoảng trống hẹp: học liệu học phần, hướng dẫn sư phạm và đánh giá trong bối cảnh sinh viên mục tiêu.
- Tổng các khoản dự toán đang liệt kê là **4.000.000 đồng**, dòng tổng còn trống; chưa thể hiện nguồn chi cho API AI hoặc hosting. Không tự coi chi phí này đã được cấp.
- Sau khi chốt Python, cần đối chiếu chủ đề và cách diễn đạt “mảng” với đề cương học phần; trong demo dùng list Python cho các bài dãy/mảng một chiều.

## 3. Phạm vi triển khai và mức ưu tiên

### 3.1. Bắt buộc cho bản hoàn chỉnh

- Một ngôn ngữ Python; một tệp mã cho mỗi lần thực hành.
- Sáu nhóm kiến thức: biến/kiểu dữ liệu và I/O; điều kiện; vòng lặp; hàm; list/chuỗi; tìm kiếm/sắp xếp đơn giản.
- Chat có lịch sử và ngữ cảnh bài học/bài tập/code.
- Truy xuất học liệu nội bộ và hiển thị nguồn có thể mở lại.
- Phân tích code cơ bản, chạy code trong môi trường tách biệt, chấm bài bằng test.
- Gợi ý ba mức, câu hỏi kiểm tra hiểu bài và nhận xét sư phạm.
- Lưu người học thử nghiệm, bản nháp, bài nộp, quiz và tiến độ.
- Dashboard, lộ trình, bài tập, Lab, tài liệu và hồ sơ dùng dữ liệu thật.
- Theme Sáng/Tối/Theo hệ thống áp dụng toàn ứng dụng và editor; nhớ tùy chọn sau tải lại.
- Mini IDE một tệp Python với File/Edit/Selection/View/Run/Help hoạt động, lưu bản nháp, import/export, tìm/thay, undo/redo và format.
- Run/Stop thực tế; Submit chấm 0–100, lưu điểm tốt nhất và lịch sử theo phiên bản bài.
- Xử lý lỗi, kiểm thử luồng chính, ghi nhận kết quả thực nghiệm và hướng dẫn chạy lại.

Người học thử nghiệm sử dụng mã ẩn danh và phiên do backend cấp. Không cần hệ thống đăng ký/email/quên mật khẩu đầy đủ để chứng minh bản mô phỏng. Phiên và tài nguyên vẫn phải được kiểm tra quyền sở hữu; không cho phép đổi một `learner_id` tùy ý để xem người khác.

### 3.2. Chỉ làm khi phần bắt buộc đã ổn định

- Tìm kiếm ngữ nghĩa bằng embedding nếu truy xuất từ khóa bỏ sót nhiều cách diễn đạt.
- Streaming phản hồi, xuất PDF, giao diện biên tập học liệu.
- Các chủ đề file I/O, exception, đệ quy và OOP có sẵn trong JSON, sau khi được kiểm duyệt và bổ sung đủ test.
- Tài khoản hoặc vai trò giảng viên nếu có yêu cầu dùng thử thực tế cần đến.

Nếu giữ một nút trong bản nghiệm thu thì nút phải hoạt động. Các nút chưa triển khai, lựa chọn ngôn ngữ và chế độ AI chưa có tác dụng phải được ẩn hoặc bỏ khỏi giao diện.

### 3.3. Ngoài phạm vi đề tài này

Nhiều ngôn ngữ; nhiều tệp/repository; tối ưu hóa mã nâng cao; huấn luyện LLM riêng; tìm kiếm Internet thời gian thực; hệ agent tự trị phức tạp; thanh toán; ứng dụng di động riêng; hạ tầng phục vụ số lượng lớn người dùng.

## 4. Đối chiếu project hiện có

Đánh giá dưới đây dựa trên đọc mã nguồn, chưa phải kết quả chạy kiểm thử.

| Thành phần | Hiện trạng | Công việc cần thực hiện |
|---|---|---|
| React/Vite/Tailwind/shadcn | Có router, layout và các trang | Giữ nền, nối dữ liệu thật và hoàn thiện tương tác |
| Lab/CodeMirror | Có editor, gọi Run/Debug/Hint/Chat | Tách thành component, thêm bản nháp, chấm bài và lịch sử |
| Chat | Tin nhắn lưu trong React state | Lưu DB, khôi phục, dùng lịch sử ở tất cả luồng sinh phản hồi |
| Phân loại ý định | So khớp chuỗi từ khóa | Sửa thứ tự ưu tiên, dùng ngữ cảnh và đánh giá bằng tập có nhãn |
| Truy xuất | So khớp từ trong 15 mục JSON | Chuẩn hóa nguồn, xếp hạng, ngưỡng từ chối và kiểm thử retrieval |
| AI | Tên `claude_service.py` nhưng gọi Gemini; lời gọi đồng bộ trong hàm async | Đổi thành adapter LLM chung, dùng SDK phù hợp và timeout |
| Phân tích code | Regex trong chế độ mock; khi có key chủ yếu dùng LLM | Diagnostics bằng parser/luật chạy ở cả hai chế độ |
| Run | Subprocess trực tiếp trên host, kế thừa toàn bộ môi trường | Tách runner, bỏ kế thừa secret, giới hạn tài nguyên |
| Submit/chấm bài | Nút chưa có handler | Chấm test công khai/ẩn ở backend, lưu lần nộp và kết quả |
| Gợi ý | Có ba mức nhưng dữ liệu có chỗ chứa lời giải | Kiểm duyệt dữ liệu, điều chỉnh prompt, kiểm thử rò rỉ lời giải |
| Tiến độ | Đọc JSON rồi sửa dict nhưng không ghi lại | DB và cập nhật trong giao dịch sau kết quả xác thực |
| Dashboard/nhận xét | Nhiều giá trị và nội dung mẫu cố định | Tính từ sự kiện học tập, hiển thị thiếu dữ liệu khi cần |
| Tài liệu/quiz | Có Markdown, quiz chưa chấm | Quiz theo bài học, lưu kết quả, hỏi AI mang theo bài học |
| Supabase | Có client và edge function, luồng trang hiện gọi FastAPI | Chọn FastAPI làm luồng chính; rà soát rồi lưu phần cũ làm tham chiếu |

Hai lỗi dữ liệu cần xử lý sớm: có hint cuối chứa gần như nguyên lời giải; có starter code in lời nhắc `input("Nhập n: ")` trong khi output mong đợi chỉ chứa kết quả. Cần thống nhất hợp đồng I/O trước khi viết bộ chấm.

Thư mục `vivacode-learn-chat-main/vivacode-learn-chat-main` của tab IDE hiện chỉ có `App.css` rỗng. Mọi việc triển khai theo kế hoạch này dùng bản đầy đủ có `frontend/` và `backend/`.

## 5. Kiến trúc đích

Giữ một backend FastAPI với các mô-đun rõ trách nhiệm, một database SQLite cục bộ và một bộ chạy code riêng. Đây là lựa chọn thiết kế phù hợp quy mô mô phỏng; không cần tách mỗi agent thành một dịch vụ.

```mermaid
flowchart TD
    U[Người học] --> FE[React: Chat / Lab / Học liệu / Tiến độ]
    FE --> API[FastAPI]
    API --> CTX[Phiên, lịch sử và trạng thái học tập]
    CTX --> ROUTER[Nhận diện ý định và điều phối]
    ROUTER --> RET[Truy xuất học liệu]
    ROUTER --> ANA[Phân tích code và lỗi từ test]
    RET --> BUILD[Ghép ngữ cảnh và chính sách gợi ý]
    ANA --> BUILD
    BUILD --> LLM[Adapter LLM]
    LLM --> CHECK[Kiểm tra cấu trúc, nguồn và phản hồi]
    CHECK --> FE
    API --> DB[(SQLite)]
    CTX --> DB
    RET --> KB[Học liệu đã kiểm duyệt]
    API --> JOB[Run / Submit job]
    JOB --> RUNNER[Runner riêng]
    RUNNER --> BOX[Container Python giới hạn tài nguyên]
    RUNNER --> DB
```

### 5.1. Thành phần công nghệ

| Lớp | Lựa chọn | Mục đích |
|---|---|---|
| Frontend | React + TypeScript + Vite hiện có | Tận dụng giao diện |
| UI/editor | Tailwind, shadcn, CodeMirror hiện có | Hoàn thiện trải nghiệm thực hành |
| Server state | TanStack Query đã cài | Quản lý tải/lỗi và cập nhật dữ liệu |
| Backend | FastAPI + Pydantic | API và kiểm tra dữ liệu vào/ra |
| Lưu trữ | SQLite + SQLAlchemy + Alembic | Lưu trạng thái và migration tái lập |
| Retrieval | BM25 trên corpus nhỏ, từ điển thuật ngữ Việt–Anh | Baseline truy xuất nội bộ có thể đo |
| LLM | Adapter Gemini, cấu hình model qua môi trường | Một nhà cung cấp trong bản đầu |
| Phân tích | `ast` và tập luật giới hạn | Chẩn đoán có vị trí và mã lỗi |
| Thực thi | Container Python được runner quản lý | Cô lập code và chấm test |
| Kiểm thử | pytest; Playwright cho luồng trình duyệt chính | Kiểm tra logic, tích hợp và E2E |
| Đóng gói | Compose hoặc script PowerShell có hướng dẫn | Demo lại trên máy đã chuẩn bị |

FastAPI hỗ trợ tích hợp cơ sở dữ liệu quan hệ; SQLite hướng đến lưu trữ cục bộ đơn giản. Lựa chọn SQLite ở đây là quyết định của kế hoạch, không phải yêu cầu của đề tài. Tham khảo [FastAPI SQL databases](https://fastapi.tiangolo.com/tutorial/sql-databases/) và [SQLite appropriate uses](https://www.sqlite.org/whentouse.html).

Project đang dùng `google-generativeai`. Google hiện khuyến nghị `google-genai`; SDK mới có giao diện async. Cần thay adapter và kiểm tra model thực sự truy cập được bằng tài khoản dùng demo. Không giữ cứng `gemini-2.0-flash`: lịch chính thức liệt kê model này đã shutdown ngày 01/06/2026. Đặt `LLM_MODEL` qua cấu hình, chạy smoke test trước khi chọn, rồi cố định model cho thực nghiệm. Nguồn: [SDK chính thức](https://ai.google.dev/gemini-api/docs/libraries), [Python SDK/async](https://github.com/googleapis/python-genai), [lịch model](https://ai.google.dev/gemini-api/docs/deprecations).

### 5.2. Cấu trúc thư mục dự kiến

```text
vivacode-learn-chat-main (1)/
  frontend/
    src/
      components/lab/       # Editor, đề bài, output, chat, test results
      components/chat/      # Tin nhắn, nguồn trích dẫn, lịch sử
      pages/                # Các trang hiện có
      services/             # API client và kiểu dữ liệu
      hooks/                # Query/mutation và bản nháp
  backend/
    app/
      main.py
      api/                  # Router theo tính năng
      core/                 # Settings, phiên, xử lý lỗi
      db/                   # Models, repositories, migrations
      schemas/              # DTO request/response
      services/
        conversation.py
        orchestration.py
        retrieval.py
        llm.py
        code_analysis.py
        judging.py
        learning_progress.py
      prompts/              # Prompt có phiên bản
    tests/
  runner/                   # Broker cục bộ, image Python, giới hạn tài nguyên
  data/
    seed/                   # Học liệu và bài tập đã duyệt
    evaluation/             # Dev/test có manifest và phiên bản
  scripts/                  # Seed, ingest, evaluate, export, start-demo
  docs/                     # Thiết kế, hướng dẫn, thực nghiệm
```

Di chuyển từng phần sau khi có kiểm thử và giữ entry point chuyển tiếp nếu cần. Không viết lại mọi component hoặc thay framework chỉ để thay cấu trúc.

## 6. Thiết kế các mô-đun cốt lõi

### 6.1. Hội thoại có ngữ cảnh

Mỗi cuộc hội thoại thuộc một người học và có thể gắn với bài học hoặc bài tập. Backend là nơi quản lý lịch sử; client gửi `conversation_id`, tin nhắn mới và snapshot code hiện tại.

Trạng thái tối thiểu: chủ đề, bài tập đang mở, code snapshot, lỗi gần nhất, mức gợi ý đã dùng, các lượt gần đây và bản tóm tắt lịch sử nếu vượt ngân sách ngữ cảnh.

Luồng xử lý:

1. Xác thực phiên và quyền sở hữu cuộc hội thoại.
2. Lưu tin nhắn người học với request ID để tránh nhân đôi khi gửi lại.
3. Tải lịch sử và ngữ cảnh liên quan; giữ code mới nhất thay vì nhầm code cũ.
4. Nhận diện ý định có tính đến câu hỏi nối tiếp.
5. Truy xuất kiến thức/phân tích code theo nhu cầu.
6. Sinh phản hồi, lưu nguồn và metadata, trả kết quả.

Khi câu hỏi “vì sao dòng đó sai?” không xác định được dòng nào, hệ thống hỏi lại. Khi đổi bài tập, bắt đầu cuộc hội thoại mới hoặc đánh dấu rõ chuyển ngữ cảnh. Lỗi API không được làm mất bản nháp và lịch sử đã lưu.

Kiểm thử bắt buộc: mở lại sau reload; câu hỏi nối tiếp; sửa code giữa hai lượt; đổi chủ đề; hai người học không thấy lịch sử nhau; gửi lại request không tạo bài nộp/tin nhắn kép.

### 6.2. NLP và điều phối

Định nghĩa các nhãn: `theory`, `explain_code`, `debug`, `hint`, `exercise_help`, `learning_progress`, `out_of_scope`, `clarify`.

Chuẩn hóa khoảng trắng và thuật ngữ, bảo toàn code. Bắt đầu bằng luật rõ ràng cho nút hành động và yêu cầu trực tiếp; bổ sung phân loại bằng LLM có schema khi câu hỏi mơ hồ nếu số liệu dev cho thấy cần. Không cần huấn luyện mô hình NLP riêng trong bản đầu.

Phải sửa các xung đột như “hàm là gì?” bị coi thành yêu cầu phân tích code chỉ vì chứa “hàm”. Chọn chế độ “giải thích”, “debug”, “gợi ý” phải tác động thật đến request và chính sách phản hồi.

Pipeline dùng một lượt tổng hợp LLM khi có thể: cùng nhận lịch sử, học liệu, diagnostics và mức hỗ trợ. Chỉ gọi bổ sung khi cần làm rõ/phân loại. Không gọi nhiều mô hình để tạo các trạng thái Planner/Programmer giả. Giao diện có thể dùng nhãn tác vụ dễ hiểu: “Tra cứu tài liệu”, “Phân tích code”, “Giải thích kết quả”.

### 6.3. Truy xuất kiến thức và sinh câu trả lời có nguồn

Mỗi học liệu có nguồn, tên, chủ đề, phiên bản, người duyệt và phạm vi sử dụng. Chia thành đoạn theo mục kiến thức, giữ ví dụ code hoàn chỉnh để tránh cắt mất ngữ cảnh.

Pipeline dự kiến:

1. Nhận câu hỏi và ngữ cảnh bài học.
2. Mở rộng thuật ngữ đã kiểm soát, ví dụ “vòng lặp” ↔ `loop`, “danh sách” ↔ `list`.
3. Truy xuất BM25 và lọc chủ đề/ngôn ngữ.
4. Lấy tối đa 3–5 đoạn phù hợp trong ngân sách context.
5. Đưa đoạn có ID nguồn vào prompt chung của Tutor/Debug/Hint khi cần giải thích kiến thức.
6. Mô hình chỉ dẫn các ID đã được cấp; backend kiểm tra ID có thật.
7. Nếu không đủ căn cứ, hỏi lại hoặc nói rõ giới hạn. Không gắn nhãn “đã tra cứu Internet” cho kiến thức mô hình tự sinh.

Điểm xếp hạng retrieval là điểm tương đồng, không phải xác suất câu trả lời đúng. Ngưỡng sử dụng nguồn/từ chối được chọn trên tập dev, không chọn bằng cảm giác hoặc chỉnh theo tập test.

Embedding là bước nâng cấp có điều kiện: chỉ thêm nếu đánh giá cho thấy paraphrase Việt–Anh bị bỏ sót, rồi so sánh cùng corpus. Kiến trúc không bắt buộc vector database riêng. Cơ sở phương pháp: [Retrieval-Augmented Generation, Lewis và cộng sự](https://arxiv.org/abs/2005.11401).

### 6.4. Phân tích mã nguồn

Ba lớp phân tích tách biệt:

- **Cú pháp:** `ast.parse`/compile để phát hiện `SyntaxError`, `IndentationError`, vị trí và thông báo.
- **Cấu trúc/ngữ nghĩa cơ bản:** duyệt AST và luật có phạm vi công bố, ví dụ khối chỉ có `pass`, tham chiếu tên chưa thấy gán trong phạm vi đơn giản, điều kiện hằng đáng nghi, sai kiểu dữ liệu rõ ràng trên literal. Luật dễ báo nhầm phải đánh dấu “cần kiểm tra”, không khẳng định là lỗi chắc chắn.
- **Hành vi:** kết quả chạy/test chỉ ra đầu vào làm sai, lỗi runtime, output hoặc thời gian vượt giới hạn. LLM giải thích dựa trên bằng chứng này.

Định dạng diagnostics: `code`, `severity`, `line`, `column`, `message`, `evidence`, `suggested_action`. Phân tích parser/luật phải chạy được kể cả không có API key; LLM bổ sung giải thích, không thay thế nguồn bằng chứng.

Không tuyên bố AST phát hiện mọi lỗi logic hay chứng minh đúng mọi chương trình Python. Không suy ra “có lỗi” chỉ vì văn bản LLM chứa từ “lỗi”. Module `ast` dùng để xử lý cây cú pháp; nó không tự cung cấp bộ phân tích ngữ nghĩa hoàn chỉnh: [tài liệu Python AST](https://docs.python.org/3/library/ast.html).

### 6.5. Run, Submit và bộ chạy code

**Run:** chạy code với stdin do người học nhập, trả stdout/stderr/trạng thái; không tự tính là hoàn thành bài.

**Submit:** chốt snapshot và hash code, dùng bộ test của bài tập, tạo bài nộp, chấm ở backend, lưu kết quả rồi cập nhật tiến độ trong một giao dịch. Không dùng lời nhận xét LLM để quyết định đậu/rớt.

Thiết kế runner:

- API gửi job đến runner nội bộ; frontend không gọi runner trực tiếp.
- Runner là thành phần tin cậy riêng, quản lý container dùng một lần. Không cấp Docker socket cho frontend hoặc container thực thi bài làm; không mở runner/Docker API ra Internet.
- Container không có network, chạy non-root, bỏ capabilities, không tăng đặc quyền, root filesystem read-only và thư mục tạm hữu hạn.
- Chỉ cấp code/stdin cần thiết, không mount repository, database, thư mục người dùng, `.env` hoặc secret. Không sao chép môi trường của backend vào bài chạy.
- Cấu hình thử ban đầu: 1 CPU, RAM 128–256 MB, 32 tiến trình; Run tối đa 5 giây; Submit tối đa 3 giây/test và 30 giây toàn job gồm khởi tạo, tùy chỉnh sau đo.
- Giới hạn code 32 KB, stdin 16 KB, tổng output 64 KB; đọc output có giới hạn và dừng khi vượt. Không đợi output đầy bộ nhớ mới cắt chuỗi.
- Đặt số job chạy đồng thời nhỏ, ví dụ 1–2; hàng đợi hữu hạn; hủy toàn container/job và dọn tài nguyên khi timeout.
- Tắt Run/Submit với thông báo rõ nếu runner chưa sẵn sàng; không âm thầm quay lại chạy code trực tiếp trên máy API.

Các giới hạn này là cấu hình đề xuất cho demo và phải được kiểm thử trên máy đích. Container là một lớp cô lập cho môi trường thử nghiệm, không đủ để tự tuyên bố an toàn cho một dịch vụ thực thi code công khai. Cơ chế network/resource/user của Docker được mô tả tại [Docker run reference](https://docs.docker.com/engine/containers/run/).

Quy ước chấm bài:

- Tối thiểu 3–5 test mỗi bài, gồm ca thường, biên và trường hợp dễ sai.
- Phân biệt bài stdin/stdout và bài hàm; bản đầu ưu tiên stdin/stdout để giảm độ phức tạp.
- Không in lời nhắc nhập dữ liệu trong lời giải tham chiếu và starter code chấm tự động.
- Quy tắc so sánh ghi theo bài: mặc định chuẩn hóa CRLF/LF và xuống dòng cuối; không xóa mọi khoảng trắng vì có thể làm sai ý nghĩa output.
- Sai số số thực chỉ áp dụng khi bài công bố tolerance.
- Expected output và test ẩn nằm ở backend; API chỉ công khai ví dụ và tóm tắt kết quả được phép hiển thị. Đầu vào/output chi tiết của test công khai có thể dùng cho Debug/Hint; với test ẩn chỉ gửi loại thất bại và nhận xét đã lọc. Không đưa dữ liệu test ẩn hoặc lời giải tham chiếu vào prompt LLM, trace cho người học hay chẩn đoán trả về client.
- Kết quả gồm `accepted`, `wrong_answer`, `runtime_error`, `syntax_error`, `time_limit`, `memory_limit`, `output_limit`, `runner_error`; lỗi hạ tầng không ghi thành điểm yếu của người học.

### 6.6. Gợi ý và phản hồi sư phạm

| Mức | Nội dung | Giới hạn |
|---|---|---|
| 1 | Gợi mở khái niệm và câu hỏi định hướng | Không chỉ sẵn toàn bộ thuật toán |
| 2 | Chỉ ra bước mắc, thuật toán/cấu trúc nên cân nhắc | Không cung cấp nguyên chương trình giải bài |
| 3 | Pseudocode, phân rã cụ thể hoặc ví dụ tương tự khác dữ liệu | Không chép lời giải hoàn chỉnh của bài hiện tại |

Giới hạn này áp dụng cho bài đang luyện. Giải thích lý thuyết có thể đưa ví dụ code minh họa ngắn. Phải biên tập cả JSON và prompt; chỉ viết “không đưa đáp án” trong prompt là chưa đủ.

Mỗi phản hồi phân tích nên có: quan sát dựa trên code/test → giải thích nguyên nhân → một bước tiếp theo → câu hỏi tự kiểm tra. Phân biệt lỗi chắc chắn với nghi vấn.

Theo dõi số lần xin gợi ý theo bài nộp/bài tập. Kiểm tra các tình huống xin đáp án trực tiếp, hỏi lại nhiều lần và nội dung trong code/comment yêu cầu bỏ qua hướng dẫn. Hệ thống vẫn có thể rò rỉ lời giải; phải đo và báo cáo tỷ lệ trong thực nghiệm.

### 6.7. Tiến độ và nhận xét người học

Lưu sự kiện từ bài nộp, quiz và việc đọc học liệu; không giữ thống kê demo giả trong bản chính.

- Hoàn thành bài tập khi bài nộp vượt toàn bộ test bắt buộc.
- Hoàn thành một mục học theo các điều kiện công bố trước, ví dụ quiz đạt ngưỡng và một bài luyện tương ứng.
- Tiến độ chương = số mục đã hoàn thành / số mục trong chương; tiến độ tổng tính theo số mục, tránh trung bình chương sai khi số mục khác nhau.
- Nhận xét điểm cần ôn dựa trên lỗi lặp lại, bài chưa đạt và câu quiz sai; kèm bằng chứng cụ thể.
- Với ít lần làm, hiển thị “chưa đủ dữ liệu”, không suy ra phần trăm thành thạo hoặc gán nhãn năng lực cố định.
- Gợi ý chủ đề tiếp theo dựa trên prerequisite và trạng thái đã lưu; không khóa cứng các chương trong JSON mãi mãi.

## 7. Dữ liệu, cơ sở dữ liệu và API

### 7.1. Quy mô dữ liệu mục tiêu và mức sàn

| Dữ liệu | Quy mô mục tiêu | Yêu cầu chất lượng |
|---|---:|---|
| Bài học | 12 | Phủ sáu chủ đề cốt lõi; Markdown, mục tiêu, ví dụ, nguồn |
| Bài tập | 24 | Mỗi bài có mô tả I/O, giới hạn, ví dụ, test, lời giải tham chiếu riêng, hint |
| Knowledge chunks | 60 | ID nguồn và chủ đề; nội dung được duyệt |
| Quiz | 36 câu | Gắn bài học/chủ đề, đáp án và giải thích |
| Câu hỏi NLP/QA | 120 | 40 dev, 80 test; ý định, đáp án/rubric, nguồn liên quan |
| Hội thoại đánh giá | 20 kịch bản | 5 dev, 15 test; mỗi kịch bản 4–6 lượt |
| Code đánh giá | 60 đoạn | 20 dev, 40 test; có cả code đúng và lỗi, nhãn vị trí/nguyên nhân |
| Tình huống gợi ý | 20 | 5 dev, 15 test; phối hợp xin đáp án, code mắc lỗi, cần hỏi lại và tăng mức |

Đây là mục tiêu tự đặt cho kế hoạch, không phải quy mô đã cam kết trong thuyết minh. Có thể mở rộng sau khi đạt chất lượng; không tăng số lượng bằng bản sao gần giống.

Nếu quỹ thời gian chỉ khoảng 20 giờ/tuần, chốt phương án gọn ngay cuối tuần 1: giữ 12 bài học hiện có sau biên tập, **18 bài tập** phủ sáu chủ đề, **40 chunks** và **24 câu quiz**. Giữ các chức năng và thiết kế đánh giá chính; chọn mẫu các so sánh phụ thay vì chấm mọi đầu ra trên mọi cấu hình. Ghi rõ quy mô và mẫu số cuối cùng trước thực nghiệm. Chọn phương án nội dung ngay từ đầu, không giảm tập test sau khi thấy kết quả thấp.

Tách dev/test theo cụm câu gốc và biến thể, không để paraphrase của cùng một câu lọt cả hai tập. Tập test không được dùng chỉnh prompt/ngưỡng hoặc đưa đáp án vàng vào kho truy xuất. Học liệu kiến thức là nguồn dùng chung hợp lệ; đáp án đánh giá và lời giải bài tập không được nhập nhầm thành tài liệu chat.

### 7.2. Các nhóm bảng cần có

| Nhóm | Bảng/chức năng chính |
|---|---|
| Người dùng thử | `learners`, `access_sessions`: mã ẩn danh, secret phiên dạng hash, thời hạn |
| Học liệu | `topics`, `lessons`, `knowledge_sources`, `knowledge_chunks` |
| Hội thoại | `conversations`, `messages`: owner, thứ tự, code context, nguồn, model/prompt version |
| Bài tập | `exercises`, `exercise_tests`: I/O, public/hidden, comparator, lời giải riêng |
| Thực hành | `drafts`, `attempts`, `execution_jobs`, `test_results` |
| Học tập | `quiz_questions`, `quiz_attempts`, `learning_events`, `topic_progress` |
| Phản hồi | `feedback`: hữu ích/chưa hữu ích, ý kiến người dùng thử |

Mọi bảng dữ liệu người học cần liên kết owner. Cập nhật hoàn thành có tính idempotent để nộp lại không cộng trùng thành tích. Thời gian lưu UTC và hiển thị theo Asia/Saigon. Dữ liệu seed chỉ là mẫu; kết quả thử nghiệm lưu tách và xuất ẩn danh.

### 7.3. API dự kiến

| Nhóm | Endpoint chính | Hành vi |
|---|---|---|
| Phiên thử nghiệm | `POST /api/sessions`, `DELETE /api/sessions/current` | Tạo/kết thúc phiên, backend cấp danh tính ẩn danh |
| Hội thoại | `GET/POST /api/conversations` | Danh sách/tạo cuộc hội thoại của phiên |
| Tin nhắn | `GET/POST /api/conversations/{id}/messages` | Lấy lịch sử, gửi câu hỏi, trả nguồn và loại phản hồi |
| Học liệu | `GET /api/lessons`, `GET /api/lessons/{id}` | Danh sách/nội dung |
| Bài tập | `GET /api/exercises`, `GET /api/exercises/{id}` | Bộ lọc và đề bài công khai |
| Bản nháp | `GET/PUT /api/exercises/{id}/draft` | Lưu và khôi phục code |
| Phân tích | `POST /api/code/analyze` | Diagnostics và giải thích tùy chọn |
| Chạy code | `POST /api/runs` | Tạo job với stdin; trả `job_id` |
| Nộp bài | `POST /api/exercises/{id}/submissions` | Chốt code, tạo bài nộp và job chấm |
| Trạng thái job | `GET /api/jobs/{id}` | Poll trạng thái và kết quả của owner |
| Hủy job | `POST /api/jobs/{id}/cancel` | Hủy hàng đợi hoặc dừng môi trường thực thi thật |
| Định dạng | `POST /api/code/format` | Format snapshot Python, trả code/hash hoặc lỗi; không chạy bài làm |
| Bài nộp/điểm | `GET /api/exercises/{id}/submissions`, `GET /api/submissions/{id}` | Lịch sử, chi tiết, điểm 0–100 và kết quả đã lọc |
| Gợi ý | `POST /api/exercises/{id}/hints` | Ràng buộc mức 1–3, code và ngữ cảnh |
| Quiz | `GET /api/lessons/{id}/quiz`, `POST /api/quizzes/{id}/attempts` | Chấm và giải thích phía backend |
| Tiến độ | `GET /api/progress`, `GET /api/learning-path` | Dữ liệu tính từ bằng chứng |
| Xuất dữ liệu | `GET /api/progress/export` | CSV/JSON của người học hiện tại |
| Trạng thái | `GET /api/health` | DB, runner, chế độ AI; không trả secret |

Đặc tả request/response được chốt bằng schema/OpenAPI trong tuần đầu, có mã lỗi thống nhất và request ID. Không cần đồng thời triển khai WebSocket và SSE; polling job đủ cho bản đầu.

Frontend dùng biến cấu hình hoặc Vite proxy, bỏ URL `localhost:8000` rải trong code. Ưu tiên cùng origin cho demo; phiên cookie có HttpOnly/SameSite và kiểm tra origin cho thao tác ghi. Backend chỉ cấp CORS theo địa chỉ demo cấu hình, không mở `*` mặc định.

## 8. Kế hoạch hoàn thiện từng trang

| Trang | Công việc bắt buộc | Tiêu chí hoàn thành |
|---|---|---|
| Trang chủ | Đọc tiến độ, bài đang làm, hoạt động gần đây từ API | Người học mới thấy trạng thái rỗng; học xong phản ánh đúng |
| Lộ trình | Gắn mục học với bài học/bài tập và prerequisite thật | Nút tiếp tục mở đúng nội dung, tỷ lệ đúng dữ liệu |
| Bài tập | Tìm/lọc/sắp xếp theo chủ đề, Dễ/Trung bình/Khó, trạng thái và điểm tốt nhất | Dữ liệu thật; mở đúng bài/bản nháp; không lấy danh sách fallback giả khi backend lỗi |
| Lab | Đề/editor/chat kéo đổi kích thước, File/Edit/Selection/View/Run/Help, stdin nhiều dòng, Run/Stop, Submit, debug, hint | Menu hoạt động; code/chat không mất sau reload; chấm điểm 0–100 và lưu lịch sử |
| Chat trong Lab | Lịch sử, Markdown, block code, nguồn mở được | Câu hỏi nối tiếp có ngữ cảnh; hiển thị lỗi API có thể thử lại |
| Tài liệu | Bài học, quiz theo bài, hỏi AI mang theo lesson ID | Chấm quiz và lưu; không dùng hai câu quiz giống nhau cho mọi bài |
| Hồ sơ | Bài đã hoàn thành, lỗi cần ôn, tiến độ, xuất CSV/JSON | Không còn tỷ lệ kỹ năng hoặc nhận xét bịa từ dữ liệu mẫu |

Giao diện desktop ưu tiên Lab dễ sử dụng; màn hình nhỏ chuyển sang tab hoặc panel xếp dọc. Các trạng thái loading/empty/error phải rõ. Nhãn nguồn/giới hạn chỉ hiển thị khi giúp người học hiểu phản hồi, không đưa trace kỹ thuật hoặc tên framework vào luồng học.

Theme Sáng/Tối/Theo hệ thống đồng bộ sidebar, editor, chat, menu, bảng điểm và giữ sau reload. Đặc tả command, phím tắt, clipboard/import/export và quy tắc điểm nằm tại [kế hoạch sản phẩm](./KE_HOACH_TRIEN_KHAI_SAN_PHAM.md).

## 9. Bảo đảm vận hành cho môi trường mô phỏng

- Chạy cục bộ trên `127.0.0.1` mặc định; LAN chỉ mở có chủ đích cho buổi thử nghiệm.
- Khóa AI chỉ có trong backend; `.env` không nằm trong gói bàn giao, có `.env.example` không chứa giá trị thật.
- Phân quyền phiên ở từng API đọc/ghi dữ liệu, không chỉ ẩn nút giao diện.
- Giới hạn độ dài câu hỏi, code, lịch sử và số lần gọi; timeout và retry hữu hạn cho provider.
- Log không ghi API key; tách log nghiên cứu ẩn danh khỏi thông tin nhận dạng. Chỉ thu thập thông tin cần cho thử nghiệm và thông báo nội dung được ghi nhận.
- Khi AI lỗi: vẫn xem học liệu, chạy/chấm code và dùng gợi ý biên tập sẵn; hiển thị rõ chế độ không gọi AI. Không đưa mock response vào kết quả chất lượng LLM.
- Sao lưu DB và snapshot corpus trước buổi thực nghiệm; có cách reset dữ liệu demo riêng, không làm mất dữ liệu nghiên cứu.
- Smoke test từ máy sạch hoặc môi trường dựng lại; xác nhận runner hoạt động trước khi bật Run/Submit.

Chi phí được theo dõi bằng số request, input/output token và cấu hình model. Dự toán API/hosting cần xác định nguồn thực tế; kế hoạch không giả định có hạn mức miễn phí vô hạn hoặc tự chuyển kinh phí đã phân bổ. Ưu tiên demo cục bộ, corpus nhỏ, context hữu hạn và ít lượt gọi LLM cho mỗi phản hồi.

## 10. Thiết kế đánh giá nghiên cứu

### 10.1. Câu hỏi nghiên cứu

1. Truy xuất học liệu học phần cải thiện độ đúng và căn cứ của câu trả lời so với cùng LLM trả lời trực tiếp đến mức nào?
2. Quản lý lịch sử có giúp xử lý câu hỏi nối tiếp và giữ đúng bài/code đang học không?
3. Diagnostics và gợi ý theo mức độ có tạo phản hồi phù hợp để người học tiếp tục tự giải không?

Đề tài tập trung vào tích hợp và kiểm chứng trong phạm vi học phần. Không tuyên bố tạo ra thuật toán NLP mới hay chứng minh vượt mọi trợ lý lập trình.

### 10.2. Các cấu hình so sánh

| Cấu hình | Thành phần | Mục đích |
|---|---|---|
| A | Cùng LLM + prompt chung, không retrieval và không memory | Baseline |
| B | A + retrieval cùng corpus | Đo ảnh hưởng bổ sung học liệu |
| C | B + lịch sử hội thoại | Đo ảnh hưởng bổ sung ngữ cảnh |
| D | C + diagnostics/test evidence + chính sách hint | Hệ hoàn chỉnh |

Không cần chạy mọi nhóm bài trên cả bốn cấu hình nếu không có ý nghĩa: QA chủ yếu A/B; hội thoại B/C; debug/hint C/D; hệ D dùng cho đánh giá tổng thể. Nêu rõ từng so sánh thay đổi gì, tránh gán cải thiện đồng thời nhiều yếu tố cho một mô-đun duy nhất.

Giữ model/version, tập câu hỏi, cấu hình sinh và corpus cố định trong mỗi so sánh. Nếu model thay đổi giữa chừng, ghi nhận và chạy lại phần so sánh liên quan; không trộn kết quả như một cấu hình duy nhất.

### 10.3. Chỉ số và cách tính

| Khía cạnh | Chỉ số/cách chấm |
|---|---|
| Ý định | Accuracy và macro-F1 trên các nhãn đã định nghĩa |
| Truy xuất | Recall@5 trên câu hỏi có gán tập đoạn liên quan; báo riêng câu ngoài kho |
| Chất lượng QA | Tỷ lệ đạt rubric về đúng kiến thức, liên quan, có căn cứ; tỷ lệ dẫn nguồn không hỗ trợ nhận định |
| Hội thoại | Tỷ lệ kịch bản đạt các tiêu chí giữ code/bài/chủ đề, tham chiếu và đổi ngữ cảnh |
| Chẩn đoán | Precision/recall theo loại lỗi; tỷ lệ báo lỗi nhầm trên code đúng |
| Gợi ý | Tính tăng dần, giúp tiếp tục làm bài và tỷ lệ đưa lời giải hoàn chỉnh |
| Vận hành | Thời gian phản hồi p50/p95, lỗi provider/runner, token mỗi tác vụ |
| Trải nghiệm | Hoàn thành tác vụ, điểm khảo sát ngắn và ghi nhận khó khăn |

Định nghĩa Recall@5 = số tài liệu liên quan xuất hiện trong top 5 / tổng tài liệu liên quan đã gán, tính trên câu phù hợp. Nếu chỉ gán một nguồn cho mỗi câu, báo thêm hit-rate@5 và nói rõ cách gán nhãn.

Rubric người đánh giá 1–5 cho: đúng kiến thức; liên quan câu hỏi; giải thích dễ hiểu; phù hợp sư phạm; nguồn truy xuất thực sự hỗ trợ nội dung trả lời. Quy định trước ví dụ điểm thấp/cao. Một câu QA “đạt” khi độ đúng ít nhất 4/5, phù hợp ít nhất 4/5 và không có lỗi kiến thức nghiêm trọng; với nhóm yêu cầu căn cứ học liệu, điểm nguồn hỗ trợ cũng phải ít nhất 4/5. Các cấu hình không được cấp nguồn vẫn được chấm độ đúng nhưng báo riêng phần căn cứ, không tự gán nguồn hợp lệ cho baseline. Ngoài kiểm tra ID tồn tại, người đánh giá phải đối chiếu từng nhận định chính với đoạn nguồn; báo riêng tỷ lệ dẫn sai/không có căn cứ. Báo cả số câu và mẫu số, không chỉ phần trăm.

Nhờ cố vấn hoặc người có chuyên môn đánh giá; nếu có hai người, chấm độc lập tối thiểu 20–30% mẫu, ẩn tên cấu hình khi chấm và ghi cách xử lý bất đồng. LLM có thể hỗ trợ rà soát, không dùng một mình làm giám khảo kết quả của chính nó.

### 10.4. Mục tiêu chất lượng dự kiến

Các ngưỡng dưới đây là **mục tiêu lập kế hoạch**, cần thống nhất trước khi khóa tập test. Chưa có kết quả để khẳng định đã đạt.

- QA: ít nhất 80% câu test đạt rubric.
- Hội thoại: ít nhất 80% kịch bản test đáp ứng checklist ngữ cảnh.
- Retrieval: Recall@5 mục tiêu ít nhất 85% trên nhóm trong kho có gán nhãn phù hợp.
- Gợi ý: ít nhất 90% tình huống giữ chính sách không đưa nguyên lời giải; mọi ca vi phạm phải được phân tích.
- Chấm bài: lời giải tham chiếu vượt tất cả test, mẫu sai được phát hiện theo thiết kế; không có lỗi hạ tầng bị tính thành sai bài.
- Lưu trữ: các luồng reload, retry, restart và cách ly dữ liệu vượt kiểm thử tích hợp.

Độ trễ được báo theo cấu hình máy, model và mạng; chọn ngưỡng trải nghiệm sau pilot, không cam kết thời gian phản hồi chưa đo.

Nếu không đạt ngưỡng, báo số thực, nguyên nhân và giới hạn. Không chỉnh test hoặc chọn bỏ ca khó để làm đẹp kết quả. Sửa sau đợt đánh giá chính cần chạy lại và phân biệt kết quả trước/sau.

### 10.5. Dùng thử người học

Pilot 3–5 người trước để phát hiện lỗi luồng. Đợt dùng thử chính đề xuất 10–20 sinh viên với 3–4 tác vụ được chuẩn bị, trong 1–2 buổi; quy mô phụ thuộc khả năng tuyển người và cần ghi rõ cách chọn mẫu.

Thu thập: hoàn thành tác vụ, thời gian, số lần thử, gợi ý và nhận xét. Có thể dùng pre/post ngắn với bài tương đương nếu đủ thời gian. Với mẫu thuận tiện nhỏ và không đối chứng, kết luận chỉ ở mức tính khả thi/chất lượng hỗ trợ; không khẳng định tác động nhân quả đến kỹ năng lập trình.

## 11. Lịch thực hiện từ 21/10 đến 31/12/2026

Có 72 ngày lịch nếu tính cả ngày bắt đầu/kết thúc. Phạm vi sản phẩm cập nhật dự kiến cần khoảng 30–35 giờ/tuần kể cả dự phòng trong 10 tuần; đây là ước lượng cần theo dõi thực tế. Nếu quỹ thời gian thấp hơn, dùng mức sàn nội dung ở mục 7.1, cắt phần tùy chọn và tính lại lịch; không mặc định 20 giờ/tuần đủ cho toàn bộ yêu cầu. Tận dụng mã hiện có và làm tài liệu/bộ đánh giá từ tuần đầu.

| Tuần | Thời gian | Công việc chính | Sản phẩm và điều kiện chuyển bước |
|---|---|---|---|
| 1 | 21–27/10 | Theme/design system, layout Lab, chốt nội dung/schema/API/rubric, PoC runner và provider | Sáng/tối hoạt động; xác nhận runner/Stop trên máy đích; thiết kế và baseline |
| 2 | 28/10–03/11 | Danh sách bài, DB/phiên/draft, File/Edit, lịch sử và chat cơ bản thật | Menu chính hoạt động; reload còn code/chat; bộ lọc dùng dữ liệu thật |
| 3 | 04–10/11 | Run/Stop, stdin nhiều dòng, judge hai bài mẫu, điểm và retry | Chọn bài → sửa/chạy → chat → Submit → điểm → reload chạy xuyên suốt |
| 4 | 11–17/11 | NLP/RAG có nguồn, context, ba hint, diagnostics và Format | AI dùng đúng bài/code/lịch sử; điểm/nguồn có căn cứ; Format có Undo |
| 5 | 18–24/11 | Mở rộng bài theo độ khó, test/version, lịch sử và best score | Mỗi bài có test/lời giải đã kiểm; chấm đúng, không lộ test ẩn, không cộng trùng |
| 6 | 25/11–01/12 | Quiz, tiến độ, dashboard, responsive, hoàn thiện View/Selection/Help và giao diện | Không còn nút chết; toàn ứng dụng đúng cả sáng/tối; dữ liệu thật |
| 7 | 02–08/12 | Hoàn thiện dữ liệu, E2E, lỗi mạng, pilot, cố định thí nghiệm | Feature freeze 08/12; corpus/prompt/model và test có manifest |
| 8 | 09–15/12 | Chạy A/B/C/D theo nhóm tác vụ, chấm chuyên môn và dùng thử | File kết quả gốc, log cấu hình, khảo sát ẩn danh; không sửa tập test |
| 9 | 16–22/12 | Phân tích số liệu, ca thất bại, sửa lỗi nghiêm trọng và chạy lại phần ảnh hưởng | Bảng/biểu đồ tái tạo được; bản thảo báo cáo và giới hạn |
| 10 | 23–29/12 | Dựng lại môi trường, hoàn thiện README/report/slide/video, diễn tập | Gói bàn giao, checklist nghiệm thu, demo trên môi trường đã dựng lại |
| Dự phòng | 30–31/12 | Khắc phục sự cố cuối và bàn giao | Snapshot source/data/config và hồ sơ cuối cùng |

Ước lượng tham khảo theo phạm vi cập nhật: yêu cầu/thiết kế 15 giờ; UI/theme 30; editor/menu 30; nền dữ liệu/API 30; phân tích/runner/judge 45; chat/NLP/retrieval 35; dữ liệu và thực nghiệm 55; kiểm thử tích hợp/E2E 25; đóng gói/báo cáo 25. Tổng khoảng **290 giờ**, cộng dự phòng 20% thành khoảng **350 giờ**. Đây là dự toán công sức cần kiểm lại sau hai bài mẫu đầu tiên; không phải số giờ đã đo. Thời gian chờ người thử nghiệm/cố vấn vẫn ảnh hưởng lịch; hẹn đánh giá từ tuần 1.

Chuỗi phụ thuộc quan trọng: hợp đồng bài tập/I/O → test tham chiếu → runner → Submit → tiến độ. Với AI: nguồn học liệu → retrieval → ghép context → rubric → thực nghiệm. Không dành đến cuối mới làm dữ liệu và tiêu chí đánh giá.

Nếu trễ, cắt embedding, streaming, PDF, admin và chủ đề mở rộng; dùng mức sàn nội dung đã thống nhất ở mục 7.1. Giữ theme, menu lõi, chạy/dừng/chấm bài, chatbot, lưu dữ liệu và đánh giá. Không lùi việc kiểm chứng đến hai ngày cuối. Nếu cuối tuần 1 chưa có môi trường container trên máy đích, giải quyết ngay bằng môi trường Linux/VM đã kiểm soát hoặc điều chỉnh địa điểm demo; không hạ yêu cầu bằng cách chạy code trực tiếp trên host API.

## 12. Backlog triển khai theo mức ưu tiên

### P0 — Nền và lỗi cản trở luồng chính

- [ ] Chọn đúng project root, ghi hướng dẫn mở workspace và lệnh chạy.
- [ ] Thêm cấu hình môi trường mẫu; rà soát secret trước đóng gói.
- [ ] Thay SDK/model cũ và thống nhất tên dịch vụ AI.
- [ ] Tách API router/schema; chốt mã lỗi và API URL cấu hình.
- [ ] Thêm DB, migration, seed và phiên người học.
- [ ] Lưu/khôi phục chat, bản nháp; truyền lịch sử vào mọi luồng sinh phản hồi.
- [ ] Bỏ chạy trực tiếp code người học trên host; dựng runner có giới hạn.
- [ ] Chuẩn hóa I/O bài tập, test công khai/ẩn và lời giải tham chiếu.
- [ ] Thực hiện Submit; chỉ cập nhật hoàn thành từ kết quả chấm.

### P1 — Hoàn thành yêu cầu đề tài

- [ ] Biên tập sáu chủ đề, 12 bài học và bộ bài tập/chunks/quiz theo phương án đã chốt tuần 1.
- [ ] Triển khai retrieval có nguồn và xử lý thiếu căn cứ.
- [ ] Nhận diện ý định theo ngữ cảnh; loại bỏ trạng thái agent giả.
- [ ] AST/luật cơ bản và giải thích dựa trên diagnostics.
- [ ] Ba mức hint; kiểm tra corpus và các tình huống xin lời giải.
- [ ] Quiz, tiến độ, gợi ý chủ đề và hồ sơ có bằng chứng.
- [ ] Hoàn thiện toàn bộ trang/loading/error/empty và xuất CSV/JSON.
- [ ] Theme Sáng/Tối/Hệ thống áp dụng toàn app/editor, lưu lựa chọn; kiểm tra ảnh ở các viewport.
- [ ] Menu File/Edit/Selection/View/Run/Help, phím tắt, import/export/draft, Format có Undo.
- [ ] Stop hủy thực thi thật; chấm điểm 0–100, score=null khi lỗi hạ tầng/hủy, lịch sử và best score có version.
- [ ] Kiểm thử tính đúng, lưu trữ, cách ly phiên và giới hạn runner.
- [ ] Đóng bộ đánh giá, baseline và log tái lập.
- [ ] Pilot, dùng thử chính và báo cáo kết quả thực.
- [ ] Hướng dẫn chạy lại, demo, báo cáo, slide và gói bàn giao.

### P2 — Tùy điều kiện

- [ ] Embedding và so sánh với retrieval từ khóa.
- [ ] Streaming, báo cáo PDF.
- [ ] Giao diện biên tập học liệu, vai trò giảng viên hoặc đăng nhập.
- [ ] Mở rộng chủ đề sau khi có học liệu và test được duyệt.

## 13. Tiêu chí nghiệm thu cuối cùng

1. Người khác dựng lại được môi trường theo README, seed dữ liệu và chạy demo; không cần API key của tác giả nằm trong source.
2. Toàn bộ luồng chọn bài → viết/chạy → trao đổi/hint → nộp/chấm → lưu tiến độ hoạt động.
3. Chat sử dụng đúng bài/code và khôi phục sau reload; không lẫn lịch sử người học.
4. Phản hồi dùng học liệu có nguồn mở được và thừa nhận thiếu thông tin.
5. Diagnostics và kết quả test có bằng chứng độc lập với văn bản LLM.
6. Bộ test bài tập được xác nhận bằng lời giải tham chiếu, mẫu sai và quy ước I/O rõ ràng.
7. Runner qua kiểm thử timeout, tài nguyên, output, dọn job và không được cấp secret/repository của backend.
8. Dashboard, quiz và hồ sơ phản ánh dữ liệu đã lưu; ít dữ liệu thì không bịa mức năng lực.
9. Có bảng kết quả A/B/C/D đúng nhóm tác vụ, rubric, dữ liệu ẩn danh và phân tích ca thất bại; phân biệt mục tiêu với kết quả đo.
10. Có nguồn, dữ liệu, tài liệu thiết kế, hướng dẫn, script thực nghiệm, báo cáo và kịch bản demo. Mọi chức năng hiển thị trong bản nghiệm thu đều hoạt động.
11. Chuyển sáng/tối áp dụng cả editor, chat, menu và bảng điểm; reload giữ lựa chọn.
12. Danh sách có ba mức Dễ/Trung bình/Khó; tìm/lọc và điểm từ backend.
13. File/Edit và các menu phát hành có thao tác thật; import/save/export, undo/find/replace và Format được kiểm thử.
14. Run/Stop và Submit chấm 0–100 hoạt động; dừng thật, điểm và lịch sử gắn đúng snapshot/version, không lấy lời AI làm điểm.

## 14. Việc nên bắt đầu ngay trong 3 ngày đầu

**Ngày 1:** xác nhận project root; dựng frontend/backend trên môi trường hiện tại; ghi lại baseline; chốt sáu chủ đề Python và ma trận yêu cầu; tạo `.env.example`; xác minh model/API dùng được; kiểm tra điều kiện Docker/WSL2 hoặc VM và thử một container vô hại trên máy demo.

**Ngày 2:** chốt schema DB, API hội thoại và bài nộp; viết hợp đồng I/O/test cho hai bài đại diện; chọn tài liệu nguồn và soạn rubric, mẫu câu hỏi dev/test.

**Ngày 3:** triển khai lát cắt nhỏ đầu tiên: phiên người học → tạo hội thoại → gửi câu hỏi kèm code → lưu tin nhắn → reload khôi phục. Song song chuẩn bị runner và một bài mẫu có test; chưa mở Run cho người dùng thử trước khi runner sẵn sàng.

Mốc đầu tiên cần đạt là một đường đi nhỏ chạy thật và lưu được dữ liệu. Sau đó mở rộng lần lượt retrieval, phân tích code, chấm bài và tiến độ theo lịch trên.

## 15. Nguồn repo tham khảo và hướng áp dụng

Khảo sát bổ sung ngày 21/10/2026, theo yêu cầu tìm repo sát đề tài. Chi tiết bằng chứng source, giấy phép và các phần còn thiếu nằm trong [REPO_THAM_KHAO_VA_AP_DUNG.md](./REPO_THAM_KHAO_VA_AP_DUNG.md).

| Phần VivaCode | Nguồn tham khảo chính | Quyết định áp dụng đề xuất |
|---|---|---|
| Gia sư lập trình theo ngữ cảnh | [Iris / EduTelligence](https://github.com/ls1intum/edutelligence/tree/main/iris) | Học cấu trúc context, mức hỗ trợ và review phản hồi; chuyển sang ba mức hint tiếng Việt |
| RAG, memory và thực nghiệm | [Towards AI Tutor](https://github.com/towardsai/ai-tutor-app) | Tham khảo backend và cách ghi kết quả; vẫn xây lưu trữ SQLite và corpus riêng |
| Bài tập Python/test/hint | [futurecoder](https://github.com/alexmojaki/futurecoder) | Thiết kế schema bài và lỗi phổ biến; giữ React/Vite và CodeMirror hiện tại |
| Thực thi code | [Piston](https://github.com/engineer-man/piston) | Chỉ xét tự host sau PoC môi trường; là phương án thay thế có điều kiện cho runner tối giản |

Giữ VivaCode làm project chính, chuyển từng mô-đun có kiểm thử theo backlog. Chưa clone/chạy các repo tham khảo hoặc sao chép code vào ứng dụng. Trước khi nhập code cần chốt commit, ghi nguồn và kiểm tra giấy phép của thành phần cụ thể. Không phụ thuộc public API Piston vì chính sách hiện tại yêu cầu authorization và không cấp cho nhiều loại đồ án/dự án cá nhân.

## 16. Đặc tả sản phẩm mới nhất

Thực hiện theo [KE_HOACH_TRIEN_KHAI_SAN_PHAM.md](./KE_HOACH_TRIEN_KHAI_SAN_PHAM.md) cho thiết kế sáng/tối, danh sách bài, bố cục Mini IDE, hành vi từng mục File/Edit/View/Run/Help, lưu bản nháp, chat và quy tắc điểm. Bản này cụ thể hóa yêu cầu mới nhất; thay cho các lựa chọn tùy ý trước đó ở những phần đã chốt.

Mốc đầu tiên phải có hai bài mẫu xuyên suốt và dữ liệu lưu thật; tiếp đó mở rộng nội dung. Những chức năng được user yêu cầu trong phạm vi lõi không bị thay bằng mock response, nút không handler hoặc kết quả điểm hardcode.
