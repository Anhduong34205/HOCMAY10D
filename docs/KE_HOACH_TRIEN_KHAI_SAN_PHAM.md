# Kế hoạch triển khai VivaCode: giao diện, Mini IDE, chatbot và chấm điểm

Cập nhật ngày 21/10/2026 theo yêu cầu sản phẩm mới nhất của người dùng. Project triển khai: `D:\nckh\vivacode-learn-chat-main (1)`. Ngôn ngữ học và thực thi: Python.

Tài liệu này chốt hành vi sản phẩm và thứ tự triển khai. Thiết kế nghiên cứu, bộ đánh giá và hạn 31/12/2026 tiếp tục theo [kế hoạch tổng thể](./KE_HOACH_XAY_DUNG_VIVACODE.md). Bằng chứng khảo sát repo nằm trong [bản khảo sát nguồn](./REPO_THAM_KHAO_VA_AP_DUNG.md). Đây là kế hoạch, chưa phải xác nhận giao diện/chức năng đã được triển khai.

## 1. Sản phẩm cuối cùng

VivaCode là một ứng dụng học Python trên web với trải nghiệm thực hành như một IDE nhỏ, có trợ lý AI và bộ chấm bài.

Người học phải làm được đầy đủ:

1. Đổi giao diện **Sáng / Tối / Theo hệ thống**; tải lại vẫn giữ tùy chọn.
2. Tìm bài tập, lọc **Dễ / Trung bình / Khó**, chủ đề và trạng thái học.
3. Mở một bài, đọc đề/ví dụ và viết code Python trong editor có tô màu, số dòng, thụt lề, tìm/thay và hoàn tác.
4. Dùng các menu **File / Edit / Selection / View / Run / Help** có hành động thực tế.
5. Nhập stdin nhiều dòng, chạy code, xem kết quả/lỗi và dừng chương trình đang chạy.
6. Trao đổi với chatbot thật về bài, code và lỗi hiện tại; hỏi tiếp được theo lịch sử.
7. Nhấn **Nộp chấm điểm**, nhận điểm 0–100, kết quả test, nhận xét và lịch sử nộp.
8. Mở lại ứng dụng vẫn có bản nháp, điểm, hội thoại và tiến độ của mình.

Một bài có **một tệp Python hoạt động**, mặc định `main.py`. Menu mở/lưu/tải tệp đáp ứng thao tác làm bài; phạm vi chấm vẫn là một tệp. Mục tiêu này phù hợp giới hạn phân tích một tệp trong thuyết minh.

## 2. Repo nào áp dụng vào phần nào

| Nguồn | Vai trò trong VivaCode | Phần cụ thể triển khai | Cách kế thừa |
|---|---|---|---|
| [Iris / EduTelligence](https://github.com/ls1intum/edutelligence/tree/main/iris) | Gia sư lập trình | Context đề + code + lịch sử + lỗi; ba mức hint; rà soát phản hồi | Tham khảo cấu trúc và chọn thành phần phù hợp theo MIT; viết prompt tiếng Việt |
| [Towards AI Tutor](https://github.com/towardsai/ai-tutor-app) | Backend hội thoại/RAG và thực nghiệm | Retrieval có nguồn, ghép context, quản lý hội thoại, log và bộ đánh giá | Tham khảo/chuyển phần thích hợp theo Apache-2.0; dùng SQLite và học liệu riêng |
| [futurecoder](https://github.com/alexmojaki/futurecoder) | Bài học và bài tập Python | Schema bài, test, lỗi thường gặp, hint, phản hồi theo kết quả | Tham khảo/chuyển bài phù hợp theo MIT và ghi xuất xứ; chuẩn hóa về I/O VivaCode |
| [CodeTutor](https://github.com/AllaAndreevna/CodeTutor) | Ví dụ pipeline học tập nhỏ | Ý tưởng phân tách kiểm tra cú pháp, hỏi lý thuyết và gợi ý theo lần thử | Tham khảo thiết kế, tự viết phần triển khai; giấy phép hiện chưa rõ |
| [Piston](https://github.com/engineer-man/piston) | Dịch vụ thực thi code | Hợp đồng code/stdin/output, timeout và giới hạn tài nguyên | Ưu tiên thử self-host qua adapter; chỉ dùng nếu đạt kiểm tra môi trường và hủy job |
| CodeMirror / shadcn / next-themes hiện có | Giao diện và Mini IDE | Editor, menu, panel, sáng/tối | Tiếp tục thư viện đang dùng; bổ sung tính năng vào project hiện tại |

Kết quả là một ứng dụng VivaCode thống nhất. Mỗi nguồn cung cấp phần phù hợp với yêu cầu; các repo khảo sát bổ sung như CodeHelp/CodeAid dùng cho đối chiếu nghiên cứu khi cần, không tạo thêm backend Flask/Node song song.

Trước khi nhập code upstream: chốt commit/version, xác định file cần dùng, ghi nguồn/giấy phép và kiểm tra bằng test của VivaCode. Với thành phần chỉ tham khảo ý tưởng, ghi rõ tự triển khai. Không coi kết quả thực nghiệm của repo nguồn là kết quả VivaCode.

## 3. Thiết kế giao diện

### 3.1. Hướng thiết kế

- Giao diện tiếng Việt, thao tác chính có chữ kèm icon, khoảng cách thoáng.
- Màu chính xanh dương; trạng thái đạt xanh lá, cảnh báo vàng và lỗi đỏ có nhãn đi kèm.
- Font giao diện Inter, code JetBrains Mono theo project hiện có.
- Sáng: nền xám xanh rất nhạt, card trắng, chữ đậm dễ đọc.
- Tối: nền xanh đen, panel khác nhau đủ nhận biết, chữ sáng dịu.
- Bảng màu áp dụng cho toàn bộ sidebar, editor, chat, menu, dialog, stdin, output và điểm.
- Focus bàn phím rõ; chuyển động ngắn, tôn trọng tùy chọn giảm chuyển động; không chỉ dùng màu để phân biệt test đạt/sai.

### 3.2. Layout Lab

```text
┌──────────────────────────────────────────────────────────────────────────┐
│ VivaCode   Bài tập đang mở        Đã lưu       Sáng / Tối / Hệ thống      │
├──────────────────────────────────────────────────────────────────────────┤
│ File   Edit   Selection   View   Run   Help                              │
├────────────────────┬──────────────────────────┬──────────────────────────┤
│ ĐỀ BÀI             │ main.py                  │ TRỢ LÝ AI                │
│ Độ khó, chủ đề      │ [Chạy] [Dừng] [Nộp bài] │ Giải thích / Gợi ý / Debug│
│ Mô tả, I/O         │                          │                          │
│ Ví dụ công khai    │ Editor Python            │ Lịch sử hội thoại        │
│ Giới hạn           │                          │ Nguồn kiến thức          │
│                    ├──────────────────────────┤                          │
│                    │ Input | Output | Lỗi     │                          │
│                    │ Chấm bài | Lịch sử nộp  │ Nhập câu hỏi      [Gửi] │
├────────────────────┴──────────────────────────┴──────────────────────────┤
│ Python   Dòng/cột   UTF-8       Trạng thái chạy/lưu        Điểm tốt nhất │
└──────────────────────────────────────────────────────────────────────────┘
```

- Desktop rộng: ba panel đề/editor/chat, kéo đổi kích thước và ghi nhớ bố cục.
- Màn hình vừa: đề có thể thu gọn hoặc nằm trong tab, giữ editor/chat đủ rộng.
- Điện thoại: tab Đề bài / Code / AI / Kết quả; thao tác Chạy/Nộp vẫn dễ tìm.
- Khi ẩn một panel bằng View, có nút/menu mở lại. Reset Layout đưa về bố cục mặc định.
- Ưu tiên khả năng sử dụng tại các viewport 1440, 1024 và 390 px trong kiểm thử.

### 3.3. Theme thật

Dùng `ThemeProvider` của `next-themes` đã cài, class theme gắn trên HTML, CSS variables cho các bề mặt. Chọn theme editor theo resolved theme. Gỡ cấu hình cố định dark hiện tại trong HTML/editor khi triển khai.

Lưu tùy chọn theme và thiết lập editor ở trình duyệt; lần đầu theo hệ thống. Chuyển theme không xóa code, undo history hoặc hội thoại. Thư viện hỗ trợ theme/system preference và hook đổi theme: [next-themes](https://github.com/pacocoursey/next-themes).

## 4. Trang danh sách bài tập

Mỗi bài hiển thị: mã, tên, chủ đề, độ khó, trạng thái, điểm cao nhất và nút Bắt đầu/Tiếp tục/Xem lại.

Tính năng bắt buộc:

- Ô tìm kiếm theo tên/mã.
- Bộ lọc Dễ / Trung bình / Khó; chủ đề; Chưa làm / Đang làm / Đã đạt.
- Sắp xếp theo thứ tự học hoặc độ khó; có thao tác xóa bộ lọc.
- Số bài theo bộ lọc, trạng thái tải, lỗi có thử lại và trường hợp không có kết quả.
- Mở đúng đề và bản nháp của người học; URL có exercise ID để tải lại được.
- Điểm/trạng thái lấy từ backend, không hiển thị điểm mẫu khi API lỗi.

Quy mô mục tiêu 24 bài:

| Chủ đề | Dễ | Trung bình | Khó | Tổng |
|---|---:|---:|---:|---:|
| Biến, kiểu dữ liệu, I/O | 3 | 1 | 0 | 4 |
| Điều kiện | 2 | 2 | 0 | 4 |
| Vòng lặp | 1 | 2 | 1 | 4 |
| Hàm | 1 | 2 | 1 | 4 |
| List và chuỗi | 1 | 2 | 1 | 4 |
| Tìm kiếm/sắp xếp đơn giản | 0 | 3 | 1 | 4 |
| **Tổng** | **8** | **12** | **4** | **24** |

“Khó” là mức khó trong học phần cơ bản, vẫn thực hành một tệp Python. Mức sàn khi cần giảm khối lượng nội dung: 18 bài, phân bố 6 dễ / 9 trung bình / 3 khó; vẫn giữ chức năng sản phẩm.

Mỗi bài phải có đề/I/O rõ, ví dụ, starter code phù hợp, ba hint, test riêng tư, lời giải tham chiếu và version. Các test cần bắt được những cách làm sai phổ biến, không chỉ kiểm ví dụ trên màn hình.

## 5. Mini IDE và menu hoạt động

### 5.1. Editor

Tiếp tục CodeMirror 6 hiện có; xây thanh menu và command registry dùng chung cho menu/phím tắt. Editor có số dòng, tô màu Python, đánh dấu dòng hiện tại, cặp ngoặc, thụt lề, gấp khối, tìm kiếm và undo/redo.

Các command undo/redo/comment và search có API riêng trong CodeMirror: [commands](https://github.com/codemirror/commands/blob/main/src/commands.ts), [search](https://github.com/codemirror/search/blob/main/src/search.ts). Bổ sung dependency trực tiếp khi sử dụng module, không phụ thuộc việc chúng tình cờ có trong dependency gián tiếp.

Không lấy tính năng autocomplete cơ bản để hứa hỗ trợ đầy đủ phân tích kiểu hoặc debug breakpoint Python. Các tính năng IDE được bàn giao là những mục cụ thể dưới đây.

### 5.2. File

| Mục menu | Hành động thực tế | Điều kiện/kiểm tra |
|---|---|---|
| Bản nháp mới | Lưu snapshot bản hiện tại rồi tạo nội dung trống của bài hiện tại | Có xác nhận thay bản làm; không xóa lịch sử nộp |
| Mở tệp Python | Chọn `.py` bằng file picker và nạp code vào editor | UTF-8, giới hạn kích thước; lỗi đọc giữ nguyên code cũ |
| Lưu — Ctrl+S | Ghi bản nháp cục bộ và gửi đồng bộ backend | Hiển thị Đã lưu / Chờ đồng bộ / Lỗi đúng thực tế |
| Đổi tên tệp | Đổi tên hiển thị trong bản nháp và tên tải xuống | Chỉ tên `.py` hợp lệ; bài vẫn có một entry point khi chạy |
| Tải mã nguồn | Tải đúng code hiện tại thành tệp `.py` | Không lấy nhầm starter code hoặc bản nộp cũ |
| Đặt lại bài làm | Lấy starter code theo version bài sau xác nhận | Giữ snapshot trước reset và mọi bài nộp |

Ứng dụng không mặc định có quyền truy cập cả thư mục máy người học. File picker và download là đường đi tiêu chuẩn để mở/xuất tệp; Save ghi bản nháp ứng dụng. Giao diện dùng nhãn này để tránh hiểu Save luôn ghi đè tệp gốc trên máy.

### 5.3. Edit và Selection

| Mục | Hành vi |
|---|---|
| Undo / Redo | Gọi lịch sử editor; vô hiệu hóa khi không có bước phù hợp |
| Cut / Copy / Paste | Tác động đúng selection; Cut chỉ xóa sau khi copy thành công và bản code/selection còn phù hợp |
| Find / Replace | Tìm/thay trong editor, hỗ trợ hoa/thường; không tác động vùng chat |
| Toggle Comment | Bật/tắt comment các dòng đang chọn |
| Indent / Outdent | Tăng/giảm thụt lề vùng chọn |
| Format Document | Gửi code tới formatter Python, thay bằng một transaction có Undo |
| Select All | Chọn code trong editor |
| Select Line / Duplicate Line | Chọn hoặc nhân đôi dòng tại con trỏ/vùng chọn |

Format dùng Ruff formatter có phiên bản cố định qua endpoint backend. Đây là tác vụ định dạng, không chạy chương trình người học. Giới hạn độ dài/thời gian; code lỗi parse hoặc formatter lỗi giữ nguyên nội dung. Nếu người học đã sửa code lúc request đang chờ, không ghi đè bản mới bằng kết quả cũ. Nguồn: [Ruff formatter](https://docs.astral.sh/ruff/formatter/).

Clipboard trên web có ràng buộc quyền/secure context. Khi trình duyệt từ chối, thông báo cách dùng Ctrl+C/X/V, giữ code và không giả báo Paste/Cut thành công. Căn cứ: [MDN Clipboard API](https://developer.mozilla.org/en-US/docs/Web/API/Clipboard_API).

### 5.4. View, Run và Help

| Menu | Mục và hành vi |
|---|---|
| View | Hiện/ẩn đề, AI, kết quả; word wrap; cỡ chữ; Sáng/Tối/Hệ thống; Reset Layout |
| Run | Chạy thử, Dừng, Nộp chấm điểm, Xóa output cũ |
| Help | Phím tắt thực tế, cách nhập stdin, cách chấm điểm và hướng dẫn sử dụng AI |

Phím tắt mặc định: Ctrl+S lưu; Ctrl+Z hoàn tác; Ctrl+Y/Ctrl+Shift+Z làm lại theo nền tảng; Ctrl+F tìm; Ctrl+H thay; Ctrl+/ comment; Shift+Alt+F format; Ctrl+Enter chạy. Chỉ bắt phím thuộc vùng làm việc phù hợp; không chặn phím trong ô chat hoặc nội dung ngoài Lab. Menu luôn là đường thao tác thay thế nếu trình duyệt giữ một tổ hợp phím.

Command registry lưu ID, nhãn, phím tắt, điều kiện enabled và handler. Khi menu mở làm mất focus editor, command vẫn dùng đúng selection đã ghi nhận. Không tạo hai implementation khác nhau cho click menu và phím tắt.

## 6. Lưu bản nháp và đồng bộ

Draft tách theo người học + bài tập + phiên bản bài. Lưu code, tên tệp, stdin, revision và thời điểm; cấu hình editor/theme lưu riêng.

- Tự lưu có debounce, Ctrl+S đồng bộ ngay.
- Giữ bản cục bộ khi mất mạng; hiển thị “Đã lưu trên máy này, chờ đồng bộ”.
- API ghi có revision/kiểm tra xung đột; response cũ không được ghi đè revision mới.
- Đổi bài tải đúng draft; mở lại vẫn khôi phục được. Không trộn dữ liệu giữa phiên người học.
- Mở/đặt lại/new draft có snapshot phục hồi; không xóa submission hoặc chat.
- Tác vụ Run/Submit/AI/Format dùng snapshot cùng code hash. Nếu editor đổi, kết quả ghi rõ thuộc bản code trước.

## 7. Chạy Python và dừng thật

### 7.1. Luồng Run

1. Chụp code, stdin nhiều dòng và hash tại thời điểm nhấn Chạy.
2. Backend tạo job có owner; worker gửi sang runner.
3. Giao diện hiển thị Đang chờ/Đang chạy, cho nhấn Dừng.
4. Nhận stdout/stderr, exit status và thời gian; mở tab phù hợp.
5. Ghi nhận job và dọn tài nguyên. Run không cộng điểm/hoàn thành bài.

### 7.2. Luồng Stop

`POST /api/jobs/{id}/cancel` kiểm tra owner và trạng thái. Job chờ được hủy khỏi hàng đợi; job đang chạy phải dừng môi trường thực thi và giải phóng tài nguyên. Frontend chỉ báo “Đã dừng” khi backend xác nhận, không chỉ dừng request HTTP.

Hủy và hoàn thành dùng chuyển trạng thái có điều kiện trong giao dịch. Nếu job đã hoàn thành khi yêu cầu Stop đến, trả kết quả đã chấm và giữ nguyên điểm/tiến độ; không đổi một kết quả terminal hợp lệ thành `cancelled` hoặc `score = null`.

### 7.3. Chốt runner trong tuần đầu

Ưu tiên PoC Piston tự host qua adapter. Public API hiện có chính sách authorization; đề tài không dựa vào endpoint công khai. Xem [Piston Public API](https://github.com/engineer-man/piston#public-api).

PoC phải chứng minh: Python chạy được, stdin/output đúng, timeout/output limit, không có secret/backend mount, giới hạn tài nguyên và cancel thật. Với service upstream chỉ có execute đồng bộ, đóng request phía client không đủ chứng minh Stop; cần lớp quản lý hủy job có quyền điều khiển môi trường thực thi.

Nếu Piston không đáp ứng môi trường/Stop trong mốc PoC, dùng runner container Python riêng có job/container ID và quyền hủy theo thiết kế tổng thể. Quyết định ghi trong `docs/ADR_RUNNER.md`; chỉ duy trì một runner hoạt động trong bản đầu, chung interface Run/Submit/Cancel. Không quay lại chạy code trên host API.

## 8. Chatbot thật và đúng ngữ cảnh

Khung AI luôn có trong Lab và mở được ở màn hình nhỏ. Các chế độ: **Giải thích / Gợi ý / Phân tích lỗi**; lựa chọn phải đi xuống request backend.

Context thống nhất tham khảo Iris:

- Conversation ID thuộc phiên người học.
- Bài tập/version, mục tiêu học và đề công khai.
- Code snapshot hiện tại hoặc phần người học đang hỏi.
- Lịch sử hội thoại và mức hint đã dùng.
- Diagnostics/parser và kết quả test công khai gần nhất.
- Các đoạn học liệu truy xuất có ID nguồn.

Tham khảo cách tổ chức RAG/context của Towards AI, thêm lưu trữ SQLite bền vững cho VivaCode. Adapter LLM dùng Gemini đã chọn, API key chỉ ở backend và model được smoke test thực tế.

Yêu cầu hoạt động:

- Trả lời tiếng Việt, hiểu câu hỏi nối tiếp và code mới nhất.
- Render Markdown/code block, có copy và nguồn kiến thức mở lại được.
- Gợi ý ba mức, hỗ trợ theo bước; ghi số lần dùng hint nhưng không tự trừ điểm bài làm.
- Phản hồi dựa trên diagnostics/test; không tự đổi điểm hoặc đánh dấu hoàn thành.
- Khi provider lỗi, giữ câu hỏi/code, báo lỗi và cho thử lại; không trả mock response như AI đã xử lý thật.
- Đổi bài không dùng nhầm context bài trước; gửi lại request không nhân đôi tin nhắn.
- Không truyền lời giải tham chiếu hoặc dữ liệu test ẩn cho mô hình. Với test ẩn, loại cả input/expected/stdout/stderr/exception raw khỏi payload cho client/AI vì code người học có thể tự in lại input.

## 9. Chấm điểm 0–100

### 9.1. Quy tắc mặc định

Người học nhấn **Nộp chấm điểm** để tạo bài nộp bất biến. Judge chạy test ở backend, so sánh output ngoài chương trình người học và tính điểm.

```text
điểm = floor(100 × tổng trọng số test đạt / tổng trọng số tất cả test)
```

- Trọng số test là số nguyên dương; mặc định bằng nhau.
- Ví dụ 8 test bằng nhau, đạt 4 test → 50/100; 5 test bằng nhau, đạt 3 test → 60/100.
- Mặc định toàn bộ test dùng tính điểm đều bắt buộc. **Đạt/Accepted** khi tất cả test đều đạt; 100 điểm tương ứng Accepted. Không làm tròn điểm một phần thành 100.
- Mọi điều kiện bắt buộc ngoài I/O, nếu có trong đề, phải có rule/test xác định được kết quả. Rule bắt buộc không đạt thì bài chưa hợp lệ để tính điểm test: trả 0 và chỉ rõ điều kiện vi phạm. Không để LLM tự thêm điều kiện hoặc sinh trường hợp 100 điểm nhưng chưa đạt.
- Code sai cú pháp: 0 điểm kèm vị trí lỗi.
- Runtime/time/memory/output error của chương trình: test tương ứng không đạt; giữ điểm của các test đã chấm hợp lệ.
- Lỗi hạ tầng, runner mất kết nối, test chưa chạy đủ do hạ tầng hoặc người học hủy: `score = null`, có trạng thái rõ và có thể nộp lại; không tính thành 0 điểm.
- Run không chấm chính thức; chatbot không quyết định điểm; dùng hint không bị trừ điểm ở bản học tập đầu tiên.

Với chương trình vượt hạn tổng do tiêu thụ tài nguyên của bài làm, cần chính sách chấm công bố trước. Bản đầu ưu tiên mỗi test một môi trường sạch/hạn riêng; đặt hạn toàn job đủ cho số test và chi phí khởi tạo để tránh loại các test chưa kịp chạy do cấu hình sai.

### 9.2. Màn hình kết quả

Hiển thị điểm `/100`, trạng thái, số test đạt/tổng, thời gian, ngày nộp, phiên bản code và nhận xét có thể thực hiện tiếp.

- Test công khai: input, expected, actual và lỗi được phép hiển thị.
- Test ẩn: chỉ số lượng/loại thất bại và nhận xét đã lọc; không trả dữ liệu raw.
- Có nút Xem code đã nộp, Hỏi AI về kết quả này và Làm lại.
- Hiển thị riêng điểm lần này, điểm tốt nhất và trạng thái đã đạt. Một lần nộp sai sau khi đã đạt không xóa thành tích trước.

### 9.3. Dữ liệu điểm và tính nhất quán

Submission lưu code/hash, exercise version, test suite version, runtime version, score/verdict, kết quả test và thời điểm. Test/lời giải đã dùng không bị ghi đè khi sửa đề.

Tạo submission có idempotency key theo người học. Retry cùng request trả cùng submission; kết quả và tiến độ chốt trong một transaction; worker chạy lại không cộng trùng thành tích. Best score tính theo version bài và chỉ từ kết quả chấm hợp lệ. Bài đã đạt phiên bản cũ hiển thị rõ khi đề thay đổi.

## 10. Component và API cần triển khai

### Frontend

```text
src/components/theme/     ThemeProvider, ThemeToggle
src/components/exercises/ ExerciseFilters, ExerciseList, ExerciseStatus
src/components/lab/       LabLayout, ProblemPanel, EditorPanel
                          EditorMenuBar, EditorStatusBar, StdinPanel
                          RunOutput, SubmissionResult, SubmissionHistory
src/components/chat/      ChatPanel, ChatMessage, ChatComposer, SourceCard
src/hooks/                useEditorCommands, useDraft, useExecutionJob
                          useConversation, useSubmissions
src/services/             apiService và các kiểu dữ liệu
```

Tách `Lab.tsx` thành nơi ghép các panel, không để toàn bộ editor/chat/run/grading trong một component lớn. Dùng TanStack Query cho dữ liệu server; editor state và trạng thái panel quản lý riêng.

### Backend

Giữ kiến trúc module trong kế hoạch tổng thể; bổ sung contract sản phẩm:

| API | Hành vi |
|---|---|
| `GET /api/exercises` | Lọc/tìm/sắp xếp và trạng thái điểm của owner |
| `GET /api/exercises/{id}` | Đề công khai, ví dụ, starter và version |
| `GET/PUT /api/exercises/{id}/draft` | Bản nháp có revision |
| `POST /api/code/format` | Format snapshot, trả formatted code/hash hoặc lỗi |
| `POST /api/code/analyze` | Diagnostics và giải thích tùy chọn |
| `POST /api/runs` | Tạo job Run bằng code/stdin snapshot |
| `GET /api/jobs/{id}` | Trạng thái/kết quả job của owner |
| `POST /api/jobs/{id}/cancel` | Hủy thật và trả trạng thái xác nhận |
| `POST /api/exercises/{id}/submissions` | Tạo bài nộp và job chấm idempotent |
| `GET /api/exercises/{id}/submissions` | Lịch sử, điểm cao nhất và phiên bản |
| `GET /api/submissions/{id}` | Chi tiết bài nộp, kết quả đã lọc |
| `GET/POST /api/conversations` | Cuộc hội thoại của người học |
| `GET/POST /api/conversations/{id}/messages` | Lịch sử và chat với mode/context |
| `GET /api/progress` | Tiến độ dựa trên kết quả đã lưu |

Phiên, authorization, giới hạn request, cấu hình API URL và health check theo kế hoạch tổng thể. Mọi ID bài nộp/job/conversation đều kiểm tra owner ở backend.

## 11. Thứ tự và lịch triển khai

Mốc quan trọng đầu tiên: **hai bài mẫu chạy xuyên suốt chọn bài → sửa code → Run → chat → Submit → điểm → reload**. Giao diện và chức năng được phát triển trên cùng luồng này, sau đó mở rộng nội dung.

| Tuần | Thời gian | Phần triển khai | Điều kiện hoàn thành |
|---|---|---|---|
| 1 | 21–27/10 | Theme/design system, layout Lab, schema/API, PoC runner và provider | Sáng/tối đổi được; bố cục được review; xác nhận runner/Stop khả thi |
| 2 | 28/10–03/11 | Danh sách bài, DB/phiên/draft, File/Edit, chat cơ bản gọi AI thật | Import/lưu/undo/find hoạt động; reload còn code/chat; bộ lọc có dữ liệu thật |
| 3 | 04–10/11 | Run/Stop, stdin nhiều dòng, judge hai bài mẫu, điểm và retry | Hai bài đạt luồng xuyên suốt; code sai có điểm đúng; Stop hủy thật |
| 4 | 11–17/11 | RAG có nguồn, context chat đầy đủ, ba hint, diagnostics và format | AI hiểu code/bài/lịch sử; không nhận test ẩn; Format có Undo |
| 5 | 18–24/11 | Mở rộng 24 bài theo ba mức, test/version, lịch sử và best score | Mỗi bài có test/lời giải đã kiểm; không lộ test ẩn; retry không cộng trùng |
| 6 | 25/11–01/12 | Dashboard/lộ trình/quiz, responsive, View/Selection/Help và polish | Không còn nút chết; editor/chat/menu/bảng điểm đúng cả hai theme |
| 7 | 02–08/12 | E2E, lỗi mạng, accessibility, pilot và cố định cấu hình | Feature freeze; checklist sản phẩm đạt; bộ đánh giá sẵn sàng |
| 8 | 09–15/12 | Thực nghiệm kỹ thuật, đánh giá chuyên môn và dùng thử | Dữ liệu gốc và cấu hình có thể tái lập |
| 9 | 16–22/12 | Phân tích, sửa lỗi quan trọng và báo cáo | Bảng kết quả, ca thất bại, giới hạn và bản thảo |
| 10 | 23–29/12 | Dựng lại môi trường, README/slide/video và diễn tập | Gói chạy thử và hồ sơ bàn giao |
| Dự phòng | 30–31/12 | Xử lý sự cố và bàn giao | Snapshot cuối, không thêm tính năng lớn |

Ước lượng cho phạm vi cập nhật: khoảng **290 giờ công**, dự phòng 20% thành khoảng **350 giờ**. Khoảng 30–35 giờ/tuần trong 10 tuần tùy khả năng tận dụng mã nguồn. Đây là ước lượng triển khai, chưa phải cam kết thời gian đã đo. Phần cần tính đủ gồm biên tập dữ liệu, kiểm thử menu/browser và đánh giá thủ công, không chỉ thời gian viết code.

Nếu quỹ thời gian thấp hơn, giảm kho bài về mức sàn và cắt streaming, PDF, admin, đa tệp, terminal shell, debugger breakpoint. Giữ toàn bộ trải nghiệm lõi người dùng yêu cầu; cần tính lại lịch thay vì mặc định 20 giờ/tuần đủ cho mọi tính năng.

## 12. Checklist nghiệm thu sản phẩm

- [ ] Sáng/tối/hệ thống áp dụng cả editor, chat, menu, bảng điểm và nhớ sau reload.
- [ ] Danh sách có đủ ba mức độ; tìm/lọc/sắp xếp/trạng thái/điểm dùng dữ liệu backend.
- [ ] Chọn bài → đúng đề và bản nháp, đổi bài không mất/trộn code.
- [ ] File mở/lưu/đổi tên/tải/đặt lại hoạt động đúng; lỗi import giữ code cũ.
- [ ] Undo/redo/find/replace/comment/indent/selection/format tác động đúng editor.
- [ ] Ctrl+S hoạt động trong Lab; menu và phím tắt dùng cùng handler; lỗi clipboard có phương án thay thế.
- [ ] Run nhận stdin nhiều dòng, stdout/stderr đúng, kết quả gắn đúng snapshot.
- [ ] Stop xác nhận dừng sandbox, không chỉ đổi UI; vòng lặp vô hạn/output quá lớn bị giới hạn.
- [ ] Chat gọi provider thật, nhớ lịch sử và hiểu bài/code mới nhất; mode có tác dụng.
- [ ] Chat/trace/API không nhận test ẩn/lời giải tham chiếu; provider lỗi không trả câu trả lời giả.
- [ ] Submit chấm test backend; ví dụ 4/8 test bằng nhau được 50 và toàn bộ test được 100/Accepted.
- [ ] Lỗi hạ tầng/hủy là chưa có điểm, không bị chuyển thành 0.
- [ ] Retry không tạo nộp kép; điểm/lịch sử/tiến độ còn sau reload và restart.
- [ ] Hai người học không truy cập draft/chat/job/bài nộp của nhau.
- [ ] View/Help/responsive hoạt động; các mục menu được phát hành đều có handler và test phù hợp.
- [ ] Chạy kiểm thử tích hợp backend và E2E trình duyệt; có bằng chứng ảnh hai theme ở các viewport mục tiêu.

Mỗi tính năng chỉ được đánh dấu hoàn thành khi tương tác đúng trên giao diện và dữ liệu/backend tương ứng đúng. Trạng thái demo hoặc API mock không được dùng làm bằng chứng nghiệm thu.
