# Repo tham khảo và cách áp dụng vào VivaCode

Ngày khảo sát: 21/10/2026. Phạm vi: VivaCode dạy Python, tiếp tục React/Vite + FastAPI hiện có và khung đề tài đã lập.

Đã tìm kiếm trên Internet, đọc README, giấy phép và các file triển khai được dẫn bên dưới. **Chưa clone, cài dependency hoặc chạy kiểm thử các repo.** Nhận xét về khả năng áp dụng là đánh giá thiết kế dựa trên phần mã đã đọc, không phải xác nhận chúng chạy ổn trên máy này.

## 1. Đề xuất lựa chọn

Giữ VivaCode làm project chính. Chọn ba nguồn tham khảo với vai trò riêng:

1. **Iris / EduTelligence:** mẫu sư phạm cho chatbot hướng dẫn lập trình theo bài tập và bằng chứng từ code/test.
2. **Towards AI Tutor:** mẫu kỹ thuật cho RAG, context hội thoại, nguồn dẫn và bộ thực nghiệm.
3. **futurecoder:** mẫu thiết kế bài học Python, bài tập, test, lỗi thường gặp và gợi ý tăng dần.

**Piston tự host** là ứng viên dịch vụ thực thi code để thử nghiệm riêng; chỉ chốt sau khi kiểm tra môi trường runner. **CodeTutor** là ví dụ nhỏ rất sát ý tưởng nhưng chưa đủ làm nền thay thế toàn project.

Đây là đề xuất của cuộc khảo sát. Không có repo nào trong danh sách đã được kiểm chứng đáp ứng đầy đủ cùng lúc toàn bộ yêu cầu VivaCode và bộ thực nghiệm của đề tài.

## 2. So sánh nhanh

| Repo | Phần sát với VivaCode | Phần cần bổ sung/điều chỉnh | Vai trò đề xuất |
|---|---|---|---|
| [Iris trong EduTelligence](https://github.com/ls1intum/edutelligence/tree/main/iris) | Gia sư bài tập lập trình, ngữ cảnh, mức hỗ trợ và feedback từ test | Phụ thuộc hệ Artemis; cần chuyển về học liệu và API riêng | Khung sư phạm chính |
| [towardsai/ai-tutor-app](https://github.com/towardsai/ai-tutor-app) | FastAPI, chatbot RAG, nguồn dẫn, context và đánh giá | Frontend Next.js; phần lưu hội thoại trong process; corpus/cấu hình phức tạp | Tham khảo backend AI và thực nghiệm |
| [alexmojaki/futurecoder](https://github.com/alexmojaki/futurecoder) | Học Python tương tác, bài/test/hint, phản hồi cách làm sai | Không có chatbot LLM/RAG; engine Pyodide riêng | Khung bài tập và trải nghiệm học |
| [AllaAndreevna/CodeTutor](https://github.com/AllaAndreevna/CodeTutor) | Python, RAG, hint theo lần thử, kiểm tra cú pháp | Chưa chấm logic bằng test; nguồn dẫn và lưu lịch sử cần bổ sung; giấy phép chưa rõ | Đọc để hiểu một pipeline nhỏ |
| [engineer-man/piston](https://github.com/engineer-man/piston) | Dịch vụ thực thi code độc lập | Không có chatbot, kho bài hay bộ so sánh test của VivaCode | PoC cho runner tự host |

Không dùng số sao GitHub làm tiêu chí chính. Tiêu chí ở đây là đúng chức năng, có source đọc được, giấy phép rõ, mức độ phụ thuộc và phần việc còn phải xây dựng.

## 3. Iris / EduTelligence: sát mục tiêu gia sư lập trình

Repo chính hiện tại: [ls1intum/edutelligence](https://github.com/ls1intum/edutelligence), phần `iris/`. Nền tảng học tập tích hợp là [Artemis](https://github.com/ls1intum/Artemis). Giấy phép repo EduTelligence: [MIT](https://github.com/ls1intum/edutelligence/blob/main/LICENSE).

Điểm đáng học là tổ chức phản hồi từ **đề bài + câu hỏi + lịch sử + bài làm + feedback kiểm thử**. Đây là kiểu ngữ cảnh mà VivaCode đang cần nối đầy đủ, thay vì gửi câu hỏi và code rồi nhận một đoạn trả lời chung. Xem [tài liệu prompt Iris](https://ls1intum.github.io/edutelligence/iris/docs/developer/prompts/) và [code_feedback_prompt.txt](https://github.com/ls1intum/edutelligence/blob/main/iris/src/iris/pipeline/prompts/code_feedback_prompt.txt).

File [exercise_chat_guide_prompt.j2](https://github.com/ls1intum/edutelligence/blob/main/iris/src/iris/pipeline/prompts/templates/exercise_chat_guide_prompt.j2) có mức hỗ trợ `low/high` và bước xem lại bản nháp để hạn chế tiết lộ lời giải. Đây là cơ chế hướng dẫn bằng prompt; chưa thể suy ra nó bảo đảm không bao giờ lộ đáp án. File này cũng không kiểm chứng độ đúng của câu trả lời thay cho bộ test.

**Áp dụng vào VivaCode:**

- Tạo một cấu trúc context thống nhất: người học, bài tập, câu hỏi, code mới nhất, lỗi/test công khai gần nhất, mức hint và lịch sử.
- Chia ba mức hỗ trợ theo kế hoạch VivaCode; viết prompt tiếng Việt và ví dụ minh họa cho sáu chủ đề.
- Phản hồi ưu tiên một vấn đề quan trọng và một bước tiếp theo để người học tự làm tiếp.
- Rà soát chính sách không đưa nguyên lời giải; kiểm thử riêng các tình huống xin đáp án trực tiếp.
- Chỉ chuyển bằng chứng được phép công khai cho LLM; test ẩn và lời giải tham chiếu giữ ở backend.

Chỉ lấy mô hình ngữ cảnh và nguyên tắc phản hồi cần thiết. Triển khai toàn bộ Artemis/EduTelligence sẽ kéo thêm nhiều dịch vụ ngoài phạm vi bản mô phỏng.

Nguồn bổ sung cho phần nghiên cứu liên quan: [Iris: An AI-Driven Virtual Tutor For Computer Science Education](https://arxiv.org/abs/2405.08008).

## 4. Towards AI Tutor: phù hợp tham khảo backend RAG và đánh giá

Repo: [towardsai/ai-tutor-app](https://github.com/towardsai/ai-tutor-app). Giấy phép: [Apache-2.0](https://github.com/towardsai/ai-tutor-app/blob/main/LICENSE). README mô tả frontend Next.js và backend FastAPI; không phải template Vite có thể thay trực tiếp frontend VivaCode.

Các điểm đã đối chiếu với source:

| File nguồn | Nội dung nên đọc | Áp dụng vào VivaCode |
|---|---|---|
| [app/api.py](https://github.com/towardsai/ai-tutor-app/blob/main/app/api.py) | Request hội thoại, thread, lịch sử và response | Chuẩn hóa API chat; giữ API VivaCode đơn giản trước |
| [app/chat_service.py](https://github.com/towardsai/ai-tutor-app/blob/main/app/chat_service.py) | Điều phối chat và context | Một pipeline nhận đủ lịch sử/học liệu/diagnostics |
| [app/chroma_rag.py](https://github.com/towardsai/ai-tutor-app/blob/main/app/chroma_rag.py) | Truy xuất, xếp hạng và giới hạn ngữ cảnh | BM25 với nguồn rõ trước; embedding/rerank khi có bằng chứng cần |
| [app/memory_presets.py](https://github.com/towardsai/ai-tutor-app/blob/main/app/memory_presets.py) | Các cấu hình giữ/tóm tắt lịch sử | Thí nghiệm full history và cửa sổ/tóm tắt phù hợp |
| [app/prompts.py](https://github.com/towardsai/ai-tutor-app/blob/main/app/prompts.py) | Ghép system prompt theo tác vụ/tool | Prompt riêng cho Python và chính sách hint của VivaCode |
| [evals.md](https://github.com/towardsai/ai-tutor-app/blob/main/evals.md) | Dataset, cấu hình chạy, trace và báo cáo | Lưu câu hỏi, nguồn, response, model/prompt version, token và thời gian |

**Các điều chỉnh cần thiết:**

- `chat_service.py` đang dùng `InMemorySaver`/`InMemoryStore`; VivaCode vẫn phải xây lưu trữ SQLite và kiểm tra quyền sở hữu cuộc hội thoại để đáp ứng mở lại sau restart. Có context nhiều lượt không đồng nghĩa đã lưu bền vững.
- Corpus đầy đủ có thành phần riêng tư; README/tài liệu kiến trúc có mô tả bundle công khai thay thế. VivaCode nên dùng học liệu Python của mình, không phụ thuộc quyền truy cập khóa học bên ngoài. Xem [mô tả kiến trúc upstream](https://github.com/towardsai/ai-tutor-app/blob/main/AGENTS.md).
- Trong `chroma_rag.py`, tokenizer BM25 có regex thiên về ký tự Latin/thuật ngữ tiếng Anh. Cần kiểm tra token tiếng Việt có dấu và bổ sung từ điển Việt–Anh trên tập dev.
- Các giá trị context/model, provider và dịch vụ bên ngoài phải được chọn lại theo dữ liệu, tài khoản và máy demo. Bản đầu không cần KB shell, tìm kiếm web và tất cả cấu hình memory của upstream.
- Prompt trợ giảng tổng quát chưa thay thế chính sách ba mức gợi ý của đề tài. Ghép cách tổ chức backend này với mô hình sư phạm tham khảo từ Iris.

Nếu cần chọn một nguồn đọc code backend đầu tiên, chọn repo này; bắt đầu từ API/context/retrieval/evals, giữ giao diện và cơ sở dữ liệu VivaCode đang dự kiến.

## 5. futurecoder: phù hợp phần luyện Python và học liệu

Repo: [alexmojaki/futurecoder](https://github.com/alexmojaki/futurecoder). Giấy phép: [MIT](https://github.com/alexmojaki/futurecoder/blob/main/LICENSE.txt).

Đây là khóa học Python tương tác. Các file triển khai cho thấy mô hình bài có test, hint và thông điệp lỗi; runtime phía trình duyệt dùng Pyodide worker. Repo không cung cấp sẵn chatbot LLM/RAG của VivaCode.

File đáng đọc:

- [core/text.py](https://github.com/alexmojaki/futurecoder/blob/main/core/text.py): tổ chức `Page`, `Step`, `ExerciseStep` và các điều kiện bài làm.
- [core/chapters/c06_lists.py](https://github.com/alexmojaki/futurecoder/blob/main/core/chapters/c06_lists.py): ví dụ bài list có gợi ý, lời giải tham chiếu, test và tình huống làm sai.
- [core/checker.py](https://github.com/alexmojaki/futurecoder/blob/main/core/checker.py): chạy/kiểm tra bài và trả trạng thái cùng các nhóm thông điệp.
- [frontend/src/Worker.js](https://github.com/alexmojaki/futurecoder/blob/main/frontend/src/Worker.js): giao tiếp với Python qua worker.
- [Tổng quan hệ thống](https://github.com/alexmojaki/futurecoder/blob/main/how_to_contribute.md#system-overview): quan hệ giữa React, Pyodide và nội dung Python.

**Áp dụng:** thiết kế một schema bài tập riêng trong JSON/SQLite với đề, chủ đề, mục tiêu học, quy ước I/O, test công khai/ẩn, ba hint và danh sách lỗi thường gặp. Lời giải tham chiếu dùng để xác minh test và giữ riêng phía backend.

Đề xuất cách phản hồi sau khi nộp bài: kết quả test xác định đúng/sai → rule nhận diện lỗi phổ biến nếu có bằng chứng → chatbot giải thích vấn đề bằng mức hint phù hợp. Như vậy LLM diễn giải kết quả, không tự quyết định bài đã đúng.

Giữ CodeMirror và React/Vite hiện tại. Port toàn bộ engine/chapter/build pipeline của futurecoder sẽ làm thay đổi kiến trúc nhiều hơn nhu cầu hiện tại.

## 6. CodeTutor: ví dụ nhỏ gần đề tài nhưng chưa đủ làm base

Repo: [AllaAndreevna/CodeTutor](https://github.com/AllaAndreevna/CodeTutor). Công nghệ theo README và source: Gradio, Python, LangGraph, Ollama và ChromaDB.

- [src/agents.py](https://github.com/AllaAndreevna/CodeTutor/blob/main/src/agents.py) có gợi ý theo số lần thử và kết hợp kiến thức truy xuất.
- [src/code_checker.py](https://github.com/AllaAndreevna/CodeTutor/blob/main/src/code_checker.py) chỉ `compile`/`ast.parse`; `test_passed` trong pipeline đang biểu thị qua cú pháp, chưa chứng minh giải đúng bài.
- [src/rag.py](https://github.com/AllaAndreevna/CodeTutor/blob/main/src/rag.py) có retrieval, nhưng cần bổ sung metadata nguồn để hiển thị trích dẫn.
- [README, mục License](https://github.com/AllaAndreevna/CodeTutor#license) ghi thông tin đồ án học thuật; trong phần đã kiểm tra chưa thấy giấy phép tái sử dụng chuẩn.

Dùng để hiểu pipeline nhỏ và so sánh thiết kế. Chưa chọn sao chép code vào VivaCode khi điều kiện tái sử dụng chưa rõ. VivaCode phải bổ sung chấm hành vi, hội thoại lưu bền vững, nguồn dẫn và bộ đánh giá riêng.

## 7. Runner: Piston tự host là một phương án cần PoC

Repo: [engineer-man/piston](https://github.com/engineer-man/piston), giấy phép [MIT](https://github.com/engineer-man/piston/blob/master/license).

Cách dùng phù hợp là FastAPI gọi service thực thi nội bộ với code/stdin, nhận kết quả rồi bộ chấm VivaCode so sánh test. Piston không thay cho bảng bài tập, bộ test, chính sách hoàn thành hay chatbot.

Theo [README hiện tại](https://github.com/engineer-man/piston#public-api), public API đã yêu cầu authorization từ 15/02/2026 và liệt kê các trường hợp không cấp key, trong đó có đồ án/bài tập đại học và dự án cá nhân. Vì vậy kế hoạch này chỉ xét **self-host**, không phụ thuộc endpoint miễn phí công khai.

[Compose upstream](https://github.com/engineer-man/piston/blob/master/docker-compose.yaml) dùng `privileged: true`; yêu cầu cgroup và môi trường Linux/Docker cần kiểm tra trên máy đích. Đây là quyết định hạ tầng cụ thể phải PoC, không bật nguyên cấu hình lên máy demo rồi coi là đã đủ cô lập.

Quyết định runner sau PoC:

1. Thử container/Piston trên môi trường Linux hoặc VM đã chuẩn bị; chỉ cài Python runtime cần thiết.
2. Kiểm tra timeout, CPU/RAM/output, tắt truy cập mạng và cách ly file/secret theo thiết kế runner đã lập.
3. Nếu đáp ứng, FastAPI dùng adapter gọi Piston qua mạng nội bộ; không để client truy cập trực tiếp service quản trị/runtime.
4. Nếu không phù hợp, giữ phương án runner Python/container tối giản trong kế hoạch chính. Cả hai phương án đều phải qua cùng checklist; không fallback về subprocess trực tiếp trên host API.

[Pyodide](https://github.com/pyodide/pyodide) là lựa chọn bổ sung để Run nhanh trong browser. Nếu dùng, giới hạn vai trò chạy thử; chấm test ẩn và tiến độ vẫn cần kết quả backend. Chưa cần triển khai hai runtime trong bản đầu.

## 8. Áp dụng vào khung VivaCode hiện tại

Các đường dẫn cột cuối là vị trí hiện có hoặc vị trí mới cần tạo, chưa phải xác nhận đã triển khai.

| Yêu cầu | Học từ đâu | Phần VivaCode cần làm |
|---|---|---|
| Nhận câu hỏi và điều phối | Towards AI + Iris | Sửa `backend/agents/orchestrator.py`; dùng context thống nhất thay phân loại từ khóa đơn lẻ |
| Hội thoại nhiều lượt | Towards AI memory/thread | Thêm conversation/messages trong DB; sửa `frontend/src/services/apiService.ts` và `backend/main.py` |
| Tri thức có nguồn | Towards AI retrieval | Thay/mở rộng `backend/services/knowledge_search.py`; mỗi chunk có source ID và metadata |
| Gia sư gợi mở | Iris support/review | Viết lại prompt `tutor.py`, `coding_practice.py`; đưa ba mức hint và rubric vào dữ liệu |
| Phân tích Python | futurecoder + parser chuẩn | Thêm diagnostics AST/luật; phân biệt cú pháp, lỗi hành vi và nghi vấn |
| Bài tập/test/lỗi phổ biến | futurecoder | Chuẩn hóa `backend/data/exercises.json`, bổ sung comparator và test riêng tư |
| Chạy/chấm bài | Piston self-host hoặc runner riêng | Adapter thực thi + endpoint Submit + bảng bài nộp/test results |
| Giao diện luyện tập | futurecoder về luồng học | Hoàn thiện `frontend/src/pages/Lab.tsx`: stdin, Stop, Submit, kết quả test, hint và chat |
| Tiến độ thực | Kết quả học trong VivaCode | Thay JSON mock trong `backend/agents/progress.py`; tính từ submission/quiz |
| Đánh giá khoa học | Towards AI eval organization + rubric của đề tài | Thêm script A/B/C/D theo tác vụ, dataset cố định và chấm chuyên môn |

```mermaid
flowchart LR
    I[Iris: hướng dẫn theo ngữ cảnh] --> V[VivaCode React + FastAPI]
    T[Towards AI: RAG, memory, evals] --> V
    F[futurecoder: bài, test, gợi ý] --> V
    V --> D[SQLite: chat, bài nộp, tiến độ]
    V --> R[Runner qua adapter]
    R --> P[Piston tự host hoặc container Python]
```

## 9. Thứ tự áp dụng đề xuất

### Bước 1 — Chốt một bài mẫu hoàn chỉnh

Chọn bài tính tổng các số chẵn trong list. Tự soạn đề tiếng Việt, input/output, 5 test gồm ca biên, ba hint và hai lỗi thường gặp. Học cách phân chia nội dung từ futurecoder, lưu theo schema VivaCode.

Điều kiện đạt: lời giải tham chiếu qua mọi test; code sai cú pháp được phân biệt với code hợp lệ nhưng sai kết quả. Chưa có runner thì chỉ kiểm tra dữ liệu và parser, chưa chạy code người học trên host.

### Bước 2 — Nối gia sư với context và dữ liệu thật

Theo cách tổ chức Iris: ghép đề, code mới nhất, câu hỏi, hint level, lịch sử và diagnostics. Dùng adapter Gemini của VivaCode; không bắt buộc cài Ollama hoặc dùng provider của repo mẫu.

Điều kiện đạt: hỏi tiếp “vì sao dòng đó sai?” vẫn tham chiếu được đúng code; reload mở lại được hội thoại; hint không đưa nguyên lời giải bài mẫu.

### Bước 3 — Truy xuất có nguồn

Theo cách chia trách nhiệm của Towards AI: ingest tài liệu riêng → chunk/source IDs → retrieval → context → response có nguồn. Bắt đầu bằng BM25 trên kho nhỏ và kiểm tra câu hỏi tiếng Việt.

Điều kiện đạt: câu hỏi có nguồn mở lại được; câu ngoài kho được xử lý rõ; không chèn lời giải tham chiếu hoặc test ẩn vào index.

### Bước 4 — Chấm bài và tiến độ

Sau PoC runner, Run cho stdin người học; Submit chấm test backend, lưu snapshot và kết quả. Cập nhật tiến độ từ kết quả xác định. Nối dashboard/hồ sơ vào dữ liệu này.

Điều kiện đạt: nộp cùng bài nhiều lần không cộng trùng; lỗi runner không bị tính là sai kiến thức; mở lại ứng dụng vẫn có kết quả.

### Bước 5 — Mở rộng và đánh giá

Mở rộng bộ bài theo sáu chủ đề và quy mô đã chốt trong kế hoạch. Dùng cấu trúc thí nghiệm của Towards AI làm tham khảo, tự xây câu hỏi/rubric Python và chạy các so sánh A/B/C/D đã định nghĩa. Kết quả của repo khác chỉ là tài liệu liên quan, không được coi là kết quả của VivaCode.

## 10. Ghi nhận phần kế thừa và công việc riêng

Khi bắt đầu tái sử dụng code, cố định commit/version và lập bảng: upstream, đường dẫn gốc, giấy phép, phần lấy, phần sửa, bài kiểm thử tương ứng. Giữ license/copyright/NOTICE liên quan theo file đã dùng. Nội dung khóa học, thư viện phụ thuộc và dataset cần kiểm tra riêng; license của repo không tự cấp quyền cho mọi tài liệu bên ngoài mà nó truy cập.

Phần đóng góp VivaCode cần thể hiện cụ thể: học liệu tiếng Việt theo học phần; context gắn bài/code của hệ thống; chính sách ba mức hint; diagnostics và chấm Python trong phạm vi xác định; tiến độ từ bằng chứng; bộ đánh giá và kết quả thử nghiệm tại bối cảnh của đề tài.

Các ứng viên đã xem nhưng chưa chọn làm nền:

- [daivikpurani/AI-Tutor](https://github.com/daivikpurani/AI-Tutor): gần stack React/Vite + FastAPI; [query_handler.py](https://github.com/daivikpurani/AI-Tutor/blob/main/backend_python/services/query_handler.py) có nhánh Q&A demo hardcode và chưa thấy LICENSE root trong phần kiểm tra. Chưa chọn làm baseline để đo chất lượng AI.
- [sgkul2000/CodeTutor](https://github.com/sgkul2000/CodeTutor): có [tutor_service.py](https://github.com/sgkul2000/CodeTutor/blob/main/ai-tutor-backend/app/services/tutor_service.py) lưu history và stream hint thật; README ghi MIT nhưng chưa xác minh được LICENSE riêng. Cần kiểm tiếp runner và toàn luồng trước khi dùng làm base.
- [CodeHelp / Gen-Ed](https://github.com/liffiton/Gen-Ed): hữu ích cho tổng quan nghiên cứu và tổ chức trợ giảng; [pyproject.toml](https://github.com/liffiton/Gen-Ed/blob/main/pyproject.toml) ghi Flask và AGPL-3.0-only. Chưa có nhu cầu đổi backend VivaCode sang Flask. Có thể đọc [bài nghiên cứu CodeHelp](https://arxiv.org/abs/2308.06921) cho phần related work.

Kết quả hiện tại là tài liệu lựa chọn và kế hoạch áp dụng; chưa nhập code upstream vào ứng dụng và chưa thay cấu hình chạy của project.
