# 🤖 VIVACODE: HỆ THỐNG CHATBOT HỘI THOẠI THÔNG MINH & GIA SƯ AGENTIC 1-1 HỖ TRỢ RÈN LUYỆN KỸ NĂNG LẬP TRÌNH
> **Tài liệu Đặc tả Kỹ thuật, Mô hình Toán học & Thiết kế Kiến trúc Agentic Toàn Hệ thống (Master Blueprint)**  
> **Tên đề tài:** *Nghiên cứu và phát triển hệ thống VivaCode – Chatbot hội thoại thông minh hỗ trợ rèn luyện kỹ năng lập trình*  
> **Mã số đề tài:** `S2026-07-77` — Đề tài KH&CN Cấp Sinh viên năm 2026 (Trường ĐH Công nghệ Thông tin & Truyền thông – ĐH Thái Nguyên)  
> **Chủ nhiệm đề tài:** Triệu Huy Mạnh (`CNTT K21 CLC` — MSSV: `DTC225210072`) | **Cố vấn khoa học:** ThS. Trần Văn Khánh  
> *Dành cho đội ngũ phát triển xây dựng bản Demo hoàn chỉnh, nhóm biên soạn Báo cáo Tổng kết Đề tài (Word) và nhóm thiết kế Slide Bảo vệ Nghiệm thu.*

---

## 📌 HƯỚNG DẪN NHANH DÀNH CHO CÁC BÊN

### 📑 1. Dành cho bên làm Báo cáo Kỹ thuật / Báo cáo Tổng kết Đề tài NCKH (Word)
Tài liệu này là **Đặc tả Thiết kế Gốc (Authoritative System Blueprint)** để vừa triển khai xây dựng phần mềm mô phỏng VivaCode, vừa trích xuất trực tiếp vào 4 Chương của Báo cáo Tổng kết Đề tài:
- **Cơ sở lý luận, Tính cấp thiết & Động lực nghiên cứu:** Đọc kỹ **Mục 1** (Bối cảnh, 7 Vấn đề thực tế V1–V7 trong dạy–học *Kỹ thuật lập trình*, Tầm nhìn hệ thống, Định vị Bounded Agency) và **Mục 3** (12 Luật bất biến L1–L12).
- **Cơ sở khoa học giáo dục & Biểu diễn tri thức:** Đọc **Mục 4** (Cấu trúc tri thức phân cấp Domain Model, Thang tư duy lập trình Bloom-Code 4 mức B1–B4, Đồ thị khái niệm tiên quyết DAG, Ma trận phiên rèn luyện Practice Blueprint).
- **Mô hình toán học & Hệ thống thuật toán cốt lõi:**
  - Thuật toán phân tích ngôn ngữ tự nhiên lai Việt–Code & Phân loại ý định theo ngữ cảnh thực thi tại **Mục 6.3 & Mục 8.1**.
  - Thuật toán phân tích tĩnh cây cú pháp trừu tượng (`AST`), đo độ phức tạp McCabe $M$, chiều sâu vòng lặp $d_{\text{loop}}$, phát hiện bẫy ngộ nhận lập trình và tính Thời gian thực hành logic tại **Mục 6.4 & Mục 8.2**.
  - Mô hình ước lượng năng lực Bayes (Phân phối $\text{Beta}(\alpha_c, \beta_c)$, chiết khấu gợi ý $C_{\text{hint}}$, lan truyền tiên quyết trên DAG và chọn bài tập theo vùng ZPD) tại **Mục 7**.
  - Thuật toán truy xuất tri thức lập trình lai (Zone-Weighted Okapi BM25 + Mở rộng ngữ nghĩa song ngữ + Thưởng ngữ cảnh lỗi) tại **Mục 8.3**.
  - Thuật toán Đánh giá Đa Giám khảo (Multi-Judge: *Judge Execution*, *Judge AST Structure*, *Judge Socratic Comprehension* $\to$ Trung vị & Khoảng tin cậy CI) tại **Mục 9**.
  - Thuật toán Giám sát Liêm chính Thực hành & Phát hiện Học vẹt/Sao chép tất định tại **Mục 10**.
- **Kiến trúc phần mềm, Thiết kế Multi-Agent & Đặc tả Giao diện Demo:** Chi tiết tại **Mục 5, 6, 8, 11, 12, 13, 14, 15**.
- **Lộ trình xây dựng Demo, Mô phỏng Monte Carlo 6 hồ sơ sinh viên ảo & Kiểm thử:** Chi tiết tại **Mục 11.2, 15, 16**.

### 🖥️ 2. Dành cho bên làm Slide Thuyết trình Nghiệm thu (PowerPoint / Canva — 16 Slide Chuẩn Hội đồng)
1. **Slide 1 - Title:** **VIVACODE** — Hệ thống Chatbot Hội thoại Thông minh & Gia sư Agentic 1-1 Hỗ trợ Rèn luyện Kỹ năng Lập trình (`S2026-07-77`).
2. **Slide 2 - Problem Statement (7 Vấn đề V1–V7):** Khủng hoảng giờ thực hành lập trình truyền thống (Bất cân xứng 60–80 SV / 1 GV, rào cản đọc hiểu Traceback, hội chứng "trang giấy trắng", nghịch lý chép code thụ động từ ChatGPT làm mất tư duy, thiếu đánh giá mức độ hiểu bản chất).
3. **Slide 3 - Solution & Vision:** Mô hình *"Mỗi sinh viên một Gia sư Lập trình Ảo 1-1 kiên nhẫn, hiểu ngữ cảnh code, dẫn dắt từng bước (Step-by-step), gợi ý phân cấp 3 mức tại Terminal và vấn đáp kiểm tra hiểu bài; Giảng viên nắm quyền giám sát & định hướng (Human-in-the-Loop)"*.
4. **Slide 4 - North-Star Metrics:** Giảm $\ge 65\%$ tải giải đáp lỗi lặp lại cho GV; Độ trễ chẩn đoán tĩnh AST $< 100\text{ ms}$; Độ trễ phản hồi hội thoại $< 1.5\text{ s}$; Độ chính xác nhận diện ý định & lỗi cơ bản $\ge 94\%$; $100\%$ phiên học kiểm toán được.
5. **Slide 5 - Core Principles (12 Luật bất biến L1–L12):** Nhấn mạnh L2 (Không giải hộ trong Chat — Socratic bất biến), L4 (Gợi ý 3 cấp chuẩn hóa tại Terminal + Cấp 3 AI Auto-Code), L5 (Vấn đáp ngắn "Code Viva" sau khi giải xong để chống chép code), L12 (Tất định cho chấm điểm & phân tích AST, LLM cho ngôn ngữ sư phạm).
6. **Slide 6 - High-Level Architecture (Dual-Loop):** Mô hình 2 vòng lặp song song — **Fast Loop ($< 100\text{ ms}$)** phân tích tĩnh AST, bắt lỗi tức thì & che độ trễ; **Slow Loop ($1-2.5\text{ s}$)** chạy Sandbox đa Test Case, truy xuất BM25 & điều phối Multi-Agent.
7. **Slide 7 - The Brain (`TutoringDirector` State Machine):** 7 pha của một phiên rèn luyện bài tập (`Warmup/Concept Check` $\to$ `Coding Core` $\to$ `Diagnostic & Recovery` $\to$ `Code Viva (Vấn đáp hiểu code)` $\to$ `Ceiling/Optimization` $\to$ `Worked Example H3` $\to$ `Closing`).
8. **Slide 8 - Standardized 3-Level Terminal Scaffolding ($H_0 \to H_3$):** Cơ chế gợi ý đặt ngay tại Terminal Code: **H1** (Định hướng tư duy & I/O) $\to$ **H2** (Phân rã 3 bước thuật toán & bẫy biên) $\to$ **H3** (AI tự động gõ từng dòng code mẫu kèm chú thích vào Editor & chạy thử trực tiếp) với hệ số quy đổi năng lực chuẩn hóa.
9. **Slide 9 - Multi-Agent Pipeline & Anti-Leak Guardrail:** Bộ tứ Agent trong phòng thực hành (`NLP & Intent Analyst` $\to$ `AST & Sandbox Diagnostic Agent` $\to$ `Hybrid BM25 Knowledge Retriever` $\to$ `Socratic Composer` + `Deterministic 4-gram/AST Guardrail` chống lộ lời giải).
10. **Slide 10 - Multi-Judge Competency Scoring:** Tại sao không chỉ chấm `Pass/Fail`? Bộ ba giám khảo: *Judge Execution (Test chuẩn & biên)*, *Judge AST Structure (Độ phức tạp & cấu trúc thuật toán)*, *Judge Dialogue Comprehension (Mức độ hiểu bài qua hội thoại)* $\to$ Kết hợp cùng Mô hình Bayes $\text{Beta}(\alpha_c, \beta_c)$.
11. **Slide 11 - Coding Integrity Engine:** Phát hiện dán code hàng loạt (`Paste >= 120 ký tự`), tốc độ gõ bất thường ($> 15$ ký tự/s), gian lận in thẳng đáp án mẫu (`Hardcoded Output Bypass`) và học vẹt không giải thích được code của mình.
12. **Slide 12 - AI Problem & Curriculum Authoring Pipeline:** Quy trình 6 bước từ Giáo trình *Kỹ thuật lập trình* (PDF/MD) $\to$ Concept Graph DAG $\to$ Sinh Đề bài & Bộ Test Biên $\to$ Sinh Gợi ý 3 cấp & Code mẫu $\to$ AI Critic kiểm duyệt $\to$ Mô phỏng Monte Carlo 6 hồ sơ SV ảo.
13. **Slide 13 - Student Experience (3-Column Cloud IDE & Step-by-Step Tracer):** Trải nghiệm phòng Lab 3 cột: `[Đề bài & Ràng buộc | CodeMirror 6 + Thanh Gợi ý H1-H3 + Terminal 4 Tabs | Gia sư Hội thoại Viva AI]` kèm bảng theo dõi biến từng bước.
14. **Slide 14 - Teacher Dashboard & Smart Help Escalation:** Bảng điều khiển giảng viên theo dõi tiến độ lớp học thời gian thực, xem lại lịch sử sửa code (Code Replay), duyệt các ca sinh viên gửi yêu cầu trợ giúp chuyên sâu (*Smart Escalation*) với tóm tắt sẵn của AI.
15. **Slide 15 - Institutional & Cohort Analytics:** Báo cáo phổ điểm, bản đồ nhiệt các lỗi cú pháp/logic phổ biến nhất theo từng chương môn *Kỹ thuật lập trình*, giúp giảng viên điều chỉnh bài giảng kịp thời.
16. **Slide 16 - Verification, Simulation & Live Demo:** Kiểm thử tự động toàn diện các mô-đun, kết quả mô phỏng 6 nhóm sinh viên ảo và trình diễn trực tiếp trên Web.

---

## 📑 MỤC LỤC CHI TIẾT
1. [Bối cảnh, Vấn đề thực tế và Tầm nhìn hệ thống](#1-bối-cảnh-vấn-đề-thực-tế-và-tầm-nhìn-hệ-thống)
2. [Bộ chỉ số vàng (North-Star Metrics)](#2-bộ-chỉ-số-vàng-north-star-metrics)
3. [12 Nguyên tắc thiết kế cốt lõi (12 Luật bất biến)](#3-12-nguyên-tắc-thiết-kế-cốt-lõi-12-luật-bất-biến)
4. [Mô hình miền & Cơ sở Khoa học Giáo dục môn Kỹ thuật lập trình](#4-mô-hình-miền--cơ-sở-khoa-học-giáo-dục-môn-kỹ-thuật-lập-trình)
5. [Kiến trúc hệ thống tổng thể: Hai vòng lặp song song (Fast & Slow Loop)](#5-kiến-trúc-hệ-thống-tổng-thể-hai-vòng-lặp-song-song-fast--slow-loop)
6. [Cơ chế Bộ não điều phối: Tutoring Director State Machine](#6-cơ-chế-bộ-não-điều-phối-tutoring-director-state-machine)
7. [Mô hình toán học ước lượng năng lực sinh viên (Bayesian Student Mastery Model)](#7-mô-hình-toán-học-ước-lượng-năng-lực-sinh-viên-bayesian-student-mastery-model)
8. [Hệ thống Đa Tác nhân (Multi-Agent) trong Phòng Thực hành: NLP, AST, BM25 & Socratic Composer](#8-hệ-thống-đa-tác-nhân-multi-agent-trong-phòng-thực-hành-nlp-ast-bm25--socratic-composer)
9. [Hệ thống Đánh giá Đa Giám khảo (Multi-Judge Code & Dialogue Scoring) & Tổng hợp Năng lực](#9-hệ-thống-đánh-giá-đa-giám-khảo-multi-judge-code--dialogue-scoring--tổng-hợp-năng-lực)
10. [Hệ thống Giám sát Liêm chính Thực hành & Phát hiện Học vẹt / Sao chép Code](#10-hệ-thống-giám-sát-liêm-chính-thực-hành--phát-hiện-học-vẹt--sao-chép-code)
11. [Quy trình Biên soạn & Thẩm định Bài tập Tự động (AI Authoring & Simulation Pipeline)](#11-quy-trình-biên-soạn--thẩm-định-bài-tập-tự-động-ai-authoring--simulation-pipeline)
12. [Hệ thống Yêu cầu Trợ giúp Chuyên sâu & Phản hồi Giảng viên (Smart Help Escalation)](#12-hệ-thống-yêu-cầu-trợ-giúp-chuyên-sâu--phản-hồi-giảng-viên-smart-help-escalation)
13. [Hệ thống Báo cáo Năng lực Cá nhân & Phân tích Đào tạo (Institutional Analytics)](#13-hệ-thống-báo-cáo-năng-lực-cá-nhân--phân-tích-đào-tạo-institutional-analytics)
14. [Tầng Trình diễn: Không gian Cloud IDE 3 Cột, Terminal 3 Cấp Gợi ý & Các Cổng Giao diện](#14-tầng-trình-diễn-không-gian-cloud-ide-3-cột-terminal-3-cấp-gợi-ý--các-cổng-giao-diện)
15. [Tầng Hạ tầng Kỹ thuật, Giao thức MCP, REST API & Lược đồ CSDL](#15-tầng-hạ-tầng-kỹ-thuật-giao-thức-mcp-rest-api--lược-đồ-csdl)
16. [Lộ trình Xây dựng Demo, Bộ Kiểm thử Chuẩn & Hướng dẫn Vận hành](#16-lộ-trình-xây-dựng-demo-bộ-kiểm-thử-chuẩn--hướng-dẫn-vận-hành)

---

## 1. BỐI CẢNH, VẤN ĐỀ THỰC TẾ VÀ TẦM NHÌN HỆ THỐNG

### 1.1. Khủng hoảng của phương pháp Thực hành Lập trình Truyền thống & Chatbot Phổ thông
**Kỹ thuật lập trình** là học phần nền tảng quyết định khả năng hình thành tư duy thuật toán của sinh viên ngành Công nghệ Thông tin. Tuy nhiên, quá trình dạy – học và tự rèn luyện kỹ năng lập trình hiện nay đang đối mặt với **7 vấn đề nan giải**:

| Mã | Vấn đề thực tế | Hệ quả giáo dục & nhận thức |
|:---|:---|:---|
| **V1** | **Bất cân xứng quy mô phòng máy (60–80 SV / 1 GV)** | Trong một ca thực hành 2–3 tiết, giảng viên không thể trực tiếp đọc code, dò lỗi và giải thích từng bước cho từng sinh viên; phần lớn thời gian chết của sinh viên là chờ đợi được giải đáp các lỗi cú pháp/logic cơ bản. |
| **V2** | **Hội chứng "Trang giấy trắng" (Blank-Page Paralysis)** | Sinh viên nắm được lý thuyết trên lớp nhưng khi đọc đề bài lập trình lại không biết bắt đầu từ đâu, không biết cách tách bài toán thành các bước nhập – xử lý – xuất. |
| **V3** | **Rào cản thông báo lỗi kỹ thuật (Cryptic Compiler Traceback)** | Các thông báo ngoại lệ bằng tiếng Anh (`SyntaxError`, `IndentationError`, `IndexError`, `TypeError`) quá trừu tượng với sinh viên năm nhất, dẫn đến tâm lý hoang mang và sửa mò mẫm. |
| **V4** | **Nghịch lý "Chép code thụ động" từ AI thương mại (Solution Dumping)** | Khi hỏi ChatGPT hoặc Copilot, các công cụ này lập tức viết sẵn 100% đoạn code hoàn chỉnh. Sinh viên sao chép để lấy điểm qua môn mà không hiểu bản chất thuật toán, dẫn đến rỗng kiến thức ở các môn học sau. |
| **V5** | **Hỏi – đáp đơn lẻ, đứt gãy ngữ cảnh (Stateless & Context-Blind Q&A)** | Các chatbot học tập thông thường chỉ xử lý từng câu hỏi rời rạc, không nhìn thấy đoạn code sinh viên đang gõ dở trên Editor, không biết sinh viên vừa trượt Test Case nào, và không duy trì được mạch hội thoại nhiều lượt. |
| **V6** | **Thiếu cơ chế gợi ý phân tầng theo mức độ bí bài (All-or-Nothing Hints)** | Hoặc là gợi ý quá chung chung khiến sinh viên yếu vẫn không làm được, hoặc là đưa luôn đáp án khiến sinh viên khá mất cơ hội tự rèn luyện tư duy. |
| **V7** | **Mù mờ về mức độ hiểu bài thực chất (Illusion of Competence)** | Hệ thống chấm code truyền thống (Online Judge) chỉ báo `Accepted / Wrong Answer` dựa trên kết quả in ra màn hình, không kiểm tra được liệu sinh viên thực sự hiểu thuật toán hay chỉ chép code / dùng mẹo `if-else` lách test. |

### 1.2. Tầm nhìn của VIVACODE
> **"Mỗi sinh viên khi ngồi trước màn hình lập trình đều có một Gia sư Ảo 1-1 kiên nhẫn hoạt động 24/7: thấu hiểu đồng thời câu hỏi tiếng Việt tự nhiên và cấu trúc cây cú pháp của đoạn code đang viết; dẫn dắt tư duy từng bước (Step-by-step) theo phương pháp Socratic; hỗ trợ gợi ý phân tầng 3 cấp độ ngay tại Terminal (từ định hướng $\to$ phân rã thuật toán $\to$ AI tự động gõ code mẫu & chạy thử minh họa); và đặt câu hỏi vấn đáp ngắn (Code Viva) để đánh giá mức độ hiểu bài thực chất."**

### 1.3. Định vị: Hệ thống VIVACODE KHÔNG phải là gì?
- ❌ **Không phải công cụ giải bài hộ (Not a Code Generator for Copy-Pasting):** Khung hội thoại của VivaCode bị kiểm soát chặt chẽ bởi *Deterministic Anti-Leak Guardrail* — tuyệt đối không ném nguyên bài giải vào khung Chat. Việc xem code mẫu chỉ được mở khóa có kiểm soát ở **Gợi ý Cấp 3 tại Terminal** kèm chiết khấu điểm tự lực rõ ràng.
- ❌ **Không phải Chatbot tự do vô hướng (Bounded Pedagogical Agency):** Toàn bộ quy trình từ tiếp nhận câu hỏi, phân tích tĩnh AST, truy xuất kho tri thức môn *Kỹ thuật lập trình*, điều phối cấp độ gợi ý đến cập nhật hồ sơ năng lực đều do **State Machine tất định (`TutoringDirector`)** kiểm soát.
- ❌ **Không phải trình chấm bài câm lặng (Not a Silent Online Judge):** Thay vì chỉ trả về thông báo `Wrong Answer on Test 3` khô khan, VivaCode chuyển hóa mọi kết quả thực thi thành một cuộc đối thoại sư phạm có ngữ cảnh.

---

## 2. BỘ CHỈ SỐ VÀNG (NORTH-STAR METRICS)

Dành cho bảng tổng hợp số liệu mục tiêu trong Slide thuyết trình và Báo cáo tổng kết:

```
┌───────────────────────────────────────────────────────────────────────────────────┐
│                         BỘ CHỈ SỐ HIỆU NĂNG MỤC TIÊU VIVACODE                     │
├──────────────────────────────┬───────────────────────┬────────────────────────────┤
│ CHỈ SỐ MỤC TIÊU              │ KẾT QUẢ ĐẠT ĐƯỢC      │ PHƯƠNG PHÁP KIỂM CHỨNG     │
├──────────────────────────────┼───────────────────────┼────────────────────────────┤
│ Giảm tải giải đáp lặp cho GV │ ≥ 65% – 75%           │ Tự động chẩn đoán 100% lỗi │
│                              │                       │ cú pháp, bẫy biên & logic  │
│ Độ trễ chẩn đoán tĩnh AST    │ < 80 ms (p95)         │ Vòng lặp nhanh (Fast Loop) │
│ Độ trễ phản hồi hội thoại    │ < 1.5 giây            │ Hybrid BM25 + Speculative  │
│ Độ chính xác phân loại Ý định│ ≥ 93.5%               │ Kiểm thử ngữ cảnh đa lượt  │
│ Độ chính xác Truy xuất Top-3 │ ≥ 95.0% (Recall@3)    │ Zone-Weighted Okapi BM25   │
│ Chống rò rỉ đáp án ở Chat    │ 100% chặn thành công  │ 4-gram & AST Guardrail     │
│ Đồng thuận Đánh giá Năng lực │ QWK ≥ 0.78            │ Đối chiếu Multi-Judge & GV │
│ Kiểm soát học vẹt / sao chép │ Gắn cờ tất định 100%  │ Paste, Speed & Code Viva   │
└──────────────────────────────┴───────────────────────┴────────────────────────────┘
```

---

## 3. 12 NGUYÊN TẮC THIẾT KẾ CỐT LÕI (12 LUẬT BẤT BIẾN)

Mọi mô-đun thuật toán, cấu hình Agent và giao diện của VivaCode bắt buộc tuân thủ 12 luật bất biến sau:

```mermaid
flowchart TD
    subgraph Sư_Phạm_Rèn_Luyện ["Nhóm Luật Sư Phạm & Rèn Luyện Tư Duy"]
        L1["L1: Hiểu ngữ cảnh hợp nhất (Code + Chat + Test)"]
        L2["L2: Không lộ bài giải trong khung Chat"]
        L3["L3: Giải thích từng bước (Step-by-Step)"]
        L4["L4: Gợi ý 3 cấp tại Terminal & AI Auto-Code"]
        L5["L5: Vấn đáp kiểm tra hiểu code (Code Viva)"]
    end

    subgraph Công_Bằng_Đánh_Giá ["Nhóm Luật Minh Bạch & Đánh Giá Năng Lực"]
        L6["L6: Không phạt thao tác Chạy thử tự do"]
        L7["L7: Đào sâu tối ưu hóa chỉ cộng, không trừ"]
        L8["L8: Đánh giá kết hợp Thực hành & Hội thoại"]
        L9["L9: Giảng viên nắm quyền giám sát tối cao"]
    end

    subgraph Kỹ_Thuật_Kiến_Trúc ["Nhóm Luật Kỹ Thuật & Kiến Trúc Hệ Thống"]
        L10["L10: Phân tích Tĩnh AST trước, Sinh Ngôn ngữ sau"]
        L11["L11: Truy xuất Tri thức Chuẩn hóa (Grounded RAG)"]
        L12["L12: Tất định cho Chấm điểm/AST, LLM cho Ngôn ngữ"]
    end
```

- **L1 — Hiểu ngữ cảnh hợp nhất (Unified Context Awareness):** Mọi câu hỏi của sinh viên tại lượt thứ $t$ luôn được xử lý cùng với bộ tứ ngữ cảnh: *(1) Đề bài & Ràng buộc hiện tại, (2) Cây cú pháp AST của đoạn code trên Editor, (3) Kết quả chạy Test Case gần nhất trên Terminal, và (4) Lịch sử các lượt hội thoại trước đó*.
- **L2 — Socratic bất biến tại khung Chat (No Direct Solution Dumping in Chat):** Chatbot trong khung hội thoại tuyệt đối không viết hộ toàn bộ lời giải. Mọi phản hồi chứa code có độ tương đồng cấu trúc $> 55\%$ so với lời giải chuẩn đều bị *Deterministic Guardrail* chặn lại và chuyển thành câu hỏi gợi mở.
- **L3 — Giải thích từng bước (Step-by-Step Pedagogical Breakdown):** Mọi lời giải thích lỗi hoặc thuật toán phải đi theo trình tự 3 bước: *(1) Khoanh vùng dòng lệnh/nhánh logic đang xét $\to$ (2) Giải thích nguyên lý hoạt động bằng kiến thức chuẩn môn Kỹ thuật lập trình $\to$ (3) Đặt câu hỏi dẫn dắt để sinh viên tự hoàn thiện*.
- **L4 — Gợi ý 3 cấp độ chuẩn hóa tại Terminal & Cơ chế AI Auto-Code ($H_0 \to H_3$):** Hệ thống gợi ý bài tập được tách khỏi khung Chat và đặt trực tiếp tại **Editor & Terminal Console** theo 3 cấp lũy tiến: **Cấp 1 ($H_1$, hệ số $0.85$)** định hướng tư duy & I/O; **Cấp 2 ($H_2$, hệ số $0.65$)** phân rã 3 bước thuật toán & bẫy biên; **Cấp 3 ($H_3$, hệ số $0.35$)** hiển thị code mẫu có chú thích và cho phép bấm **"AI Tự động viết Code mẫu & Chạy thử ngay"** vào Editor.
- **L5 — Vấn đáp ngắn kiểm tra hiểu bản chất sau khi giải đúng (`Code Viva Verification`):** Khi sinh viên vượt qua bộ Test Cases (đặc biệt sau khi có dấu hiệu dán code hoặc dùng nhiều gợi ý), Chatbot tự động đặt 1 câu hỏi vấn đáp ngắn về chính đoạn code của sinh viên (ví dụ: *"Tại sao ở dòng 6 em lại dùng điều kiện `i * i <= n` mà không phải `i <= n`?"*) để xác thực sinh viên thực sự hiểu bài.
- **L6 — Không phạt thao tác Chạy thử nghiệm tự do (Safe-to-Fail Exploration):** Sinh viên bấm `Chạy thử (Run)` với bộ dữ liệu `stdin` tự nhập bao nhiêu lần tùy ý để kiểm nghiệm giả thuyết mà không bị tính vào số lần nộp sai và không bị trừ điểm năng lực.
- **L7 — Đào sâu tối ưu hóa chỉ cộng, không trừ (Monotone Optimization Probing):** Sau khi sinh viên giải đúng bài toán ở mức cơ bản ($B_2$), các thử thách nâng cao về tối ưu độ phức tạp ($B_4$, ví dụ giảm từ $\mathcal{O}(N^2)$ xuống $\mathcal{O}(N)$) chỉ dùng để cộng thêm điểm thưởng năng lực, tuyệt đối không làm giảm mức điểm đã đạt được.
- **L8 — Đánh giá năng lực kết hợp Thực hành Code và Tương tác Hội thoại:** Mức độ làm chủ kiến thức của sinh viên được tính toán từ cả kết quả vượt qua Test Cases lẫn chất lượng câu hỏi/câu trả lời trong hội thoại và mức độ tự lực (ít phụ thuộc gợi ý).
- **L9 — Con người giữ quyền giám sát và quyết định (Human-in-the-Loop):** Giảng viên có bảng điều khiển theo dõi toàn bộ lộ trình học, xem lại biên bản hội thoại & lịch sử sửa code, giải quyết các yêu cầu trợ giúp chuyên sâu (*Smart Escalation*) và điều chỉnh điểm đánh giá khi cần.
- **L10 — Phân tích Tĩnh & Động trước, Sinh Ngôn ngữ sau (Analysis-First Pipeline):** Trước khi sinh bất kỳ câu trả lời nào, hệ thống bắt buộc chạy bộ phân tích tĩnh `AST` và đọc kết quả `Sandbox` để cung cấp bằng chứng kỹ thuật chính xác, ngăn chặn hoàn toàn việc AI đoán mò lỗi code.
- **L11 — Truy xuất tri thức có kiểm chứng (Curriculum-Grounded RAG):** Mọi định nghĩa, cú pháp và phương pháp giải đều được truy hồi từ kho tri thức chuẩn hóa của môn *Kỹ thuật lập trình* kèm trích dẫn chương/mục rõ ràng.
- **L12 — Tất định ở chỗ cần chính xác, LLM ở chỗ cần ngôn ngữ:** Các phép kiểm tra cú pháp AST, tính độ phức tạp McCabe, chấm Test Cases, tính điểm BM25, lọc lộ đáp án và cập nhật xác suất Bayes đều là **thuật toán tất định 100%**. Mô hình ngôn ngữ chỉ đảm nhận việc hiểu cách diễn đạt tự nhiên và sinh lời giải thích sư phạm mềm mại.

---

## 4. MÔ HÌNH MIỀN & CƠ SỞ KHOA HỌC GIÁO DỤC MÔN KỸ THUẬT LẬP TRÌNH

### 4.1. Cấu trúc Tri thức Phân cấp (Domain Model)
Dữ liệu học thuật của VivaCode được tổ chức theo cấu trúc phân cấp chặt chẽ phục vụ trực tiếp môn **Kỹ thuật lập trình**:

```
Học phần: Kỹ thuật Lập trình (Programming Techniques Course)
 └── Chuẩn đầu ra học phần (CLO1..CLO4)
      └── Đồ thị Khái niệm Tiên quyết (Concept Graph - DAG 6 Chương)
           ├── C1: Biến, Kiểu dữ liệu & Nhập xuất chuẩn (Standard I/O)
           ├── C2: Cấu trúc rẽ nhánh & Biểu thức Logic (Conditionals)
           ├── C3: Cấu trúc lặp & Kỹ thuật vét cạn/cộng dồn (Loops & Iteration)
           ├── C4: Hàm, Phạm vi biến & Đệ quy cơ sở (Functions & Recursion)
           ├── C5: Mảng 1D/2D & Xử lý Chuỗi ký tự (Arrays/Lists & Strings)
           └── C6: Thuật toán Cơ sở, Tìm kiếm, Sắp xếp & Gỡ lỗi (Basic Algorithms & Debugging)
                └── Ngân hàng Bài tập & Kịch bản Hội thoại (Problem & Viva Bank)
                     ├── Đề bài chuẩn (Problem Statement), Ràng buộc (Constraints) & Code khởi tạo (Starter Code)
                     ├── Thang tư duy Bloom-Code (B1..B4) & Trọng số độ khó (D in [1.0, 2.0])
                     ├── Bộ Kiểm thử Phân tầng: Test Công khai (Public), Test Biên Ẩn (Boundary), Test Hiệu năng (Stress)
                     ├── Danh sách Ý chính Thuật toán (Algorithmic Key Points) + Trọng số
                     ├── Danh mục Bẫy Ngộ nhận Lập trình (Novice Bug Patterns & Misconceptions)
                     ├── Chuỗi Gợi ý 3 Cấp tại Terminal (H1: Tư duy/IO, H2: Phân rã 3 bước, H3: Code mẫu chú thích + Auto-Run)
                     ├── Ngân hàng Câu hỏi Vấn đáp Code (Code Viva Questions) kiểm tra mức độ hiểu bài
                     └── Trích dẫn Giáo trình Kỹ thuật Lập trình (Chương, Mục, Ví dụ chuẩn)
```

### 4.2. Thang đo Tư duy Lập trình Bloom-Code 4 Mức
VivaCode chuẩn hóa thang nhận thức Bloom thành 4 mức chuyên biệt cho kỹ năng lập trình với trọng số bằng chứng $W(B)$:

| Mức | Tên mức nhận thức | Trọng số $W(B)$ | Kỹ năng đo lường & Ví dụ thực tế trong môn Kỹ thuật lập trình |
|:---:|:---|:---:|:---|
| **B1** | **Nhớ – Hiểu Cú pháp & Luồng lệnh** | **$1.00$** | Hiểu quy tắc cú pháp, kiểu dữ liệu, đọc hiểu đoạn code ngắn và dự đoán kết quả in ra màn hình (*Code Tracing*). |
| **B2** | **Vận dụng Cài đặt Thuật toán Chuẩn** | **$1.25$** | Chuyển hóa yêu cầu bài toán cơ bản thành chương trình hoàn chỉnh sử dụng vòng lặp, rẽ nhánh, hàm hoặc mảng 1 chiều. |
| **B3** | **Phân tích Lỗi, Bẫy Biên & Bảo vệ Code** | **$1.50$** | Phát hiện và sửa lỗi logic (`Off-by-one`, `Early return`), xử lý trọn vẹn các trường hợp biên ($n \le 0$, mảng rỗng, phần tử trùng) và giải thích được tại sao thuật toán đúng ở pha *Code Viva*. |
| **B4** | **Đánh giá Độ phức tạp & Tối ưu Cấu trúc** | **$1.75$** | Đánh giá độ phức tạp thời gian/không gian, cải tiến thuật toán từ vét cạn $\mathcal{O}(N^2)$ sang $\mathcal{O}(N)$ hoặc $\mathcal{O}(\sqrt{N})$ và tổ chức chương trình hướng mô-đun sạch sẽ. |

### 4.3. Ma trận Phiên Rèn luyện (Practice Session Blueprint)
Mỗi phiên học hoặc chủ đề rèn luyện được cấu hình bằng một `PracticeBlueprint`:
- **TopicSlots:** Danh sách các khái niệm cốt lõi thuộc 6 chương cần nắm vững, số bài tập tối thiểu mỗi chương và ngưỡng năng lực mục tiêu ($\hat{\theta}_c \ge 0.75$).
- **Cấu trúc 1 Bài tập Chuẩn:** Bao gồm pha Tự lập trình $\to$ Hỗ trợ Gỡ lỗi / Gợi ý $H_1..H_3$ $\to$ Chấm điểm Đa Test Case $\to$ Câu hỏi Vấn đáp *Code Viva* xác nhận hiểu bài.

---

## 5. KIẾN TRÚC HỆ THỐNG TỔNG THỂ: HAI VÒNG LẶP SONG SONG (FAST & SLOW LOOP)

Trong môi trường rèn luyện lập trình tương tác, sinh viên cần nhận phản hồi kiểm tra cú pháp và gợi ý giao diện ngay lập tức ($< 100\text{ ms}$), trong khi việc thực thi mã nguồn qua hàng chục Test Cases trong Sandbox và phân tích hội thoại sâu cần $1.0 - 2.5\text{ giây}$. VivaCode giải quyết bài toán này bằng **Kiến trúc Hai Vòng Lặp Độc Lập**:

```mermaid
sequenceDiagram
    autonumber
    actor SV as Sinh viên (Cloud IDE 3 Cột)
    participant UI as Editor CodeMirror 6 + Terminal + Chat
    participant Fast as Vòng Nhanh (< 100ms - Tất định)
    participant Slow as Vòng Chậm (1.0-2.5s - Bất đồng bộ)
    participant Dir as Tutoring Director (State Machine)
    participant DB as SQLite WAL & Audit Trail

    SV->>UI: Gõ code / Bấm Chạy thử / Đặt câu hỏi tiếng Việt
    UI->>Fast: Gửi sự kiện mã nguồn & văn bản câu hỏi
    Fast->>Fast: Phân tích tĩnh AST tức thì + Kiểm tra lỗi cú pháp/bẫy cơ bản
    Fast->>UI: Hiển thị ngay nhãn chẩn đoán nhanh & trạng thái "Viva AI đang phân tích dòng lỗi..."
    Note over UI: Phản hồi thị giác tức thì, triệt tiêu cảm giác chờ đợi!

    Fast->>Slow: Chuyển giao Vector AST + Code + Câu hỏi + Lịch sử phiên
    Slow->>Slow: Thực thi Sandbox đa Test Case (JobManager Queue)
    Slow->>Slow: NLP Intent Analyst + Hybrid BM25 Knowledge Retriever
    Slow->>Dir: Cập nhật Bayesian Student Model Beta(α, β) & Xác định Pha Sư phạm
    Dir->>Slow: Socratic Composer sinh lời giải thích Step-by-Step + Anti-Leak Guardrail
    Slow->>DB: Lưu vết Phiên học, Lịch sử Code & Biên bản Hội thoại
    Slow->>UI: Trả về Phản hồi Socratic + Kết quả Test + Gợi ý tương ứng
```

### 5.1. Kỹ thuật "Che độ trễ" & Lập kế hoạch Sư phạm Suy đoán (Speculative Pedagogical Planning)
1. **Chẩn đoán tĩnh tức thì (Instant Static Pre-diagnosis):** Ngay khi sinh viên bấm gửi câu hỏi hoặc chạy code, *Vòng Nhanh (Fast Loop)* chạy bộ phân tích `ast.parse` dưới $50\text{ ms}$ để hiển thị ngay chỉ báo trực quan trên giao diện: *"🔍 Đã phát hiện nghi vấn ở cấu trúc vòng lặp dòng 5 — Đang đối chiếu với bộ kiểm thử..."*.
2. **Lập kế hoạch suy đoán 3 nhánh (Speculative Branch Pre-computation):** Khi sinh viên đang giải bài tập $e$, `TutoringDirector` đã nạp sẵn vào bộ nhớ đệm (Cache) 3 gói dữ liệu của bài tập đó:
   - *Nhánh 1 (Nếu gặp lỗi cú pháp/AST):* Mẫu giải thích lỗi tiếng Việt + Gợi ý định hướng $H_1$.
   - *Nhánh 2 (Nếu trượt Test Case biên):* Gợi ý phân rã 3 bước $H_2$ + Cảnh báo điều kiện biên tương ứng.
   - *Nhánh 3 (Nếu vượt qua 100% Test Cases):* Câu hỏi vấn đáp *Code Viva* để kiểm tra mức độ hiểu thuật toán.

---

## 6. CƠ CHẾ BỘ NÃO ĐIỀU PHỐI: TUTORING DIRECTOR STATE MACHINE

`TutoringDirector` là bộ máy trạng thái tất định (Deterministic State Machine) điều khiển toàn bộ vòng đời rèn luyện một bài tập lập trình của sinh viên, đảm bảo tính sư phạm chặt chẽ:

```mermaid
stateDiagram-v2
    [*] --> P1_CONCEPT_CHECK: Sinh viên mở bài tập mới
    P1_CONCEPT_CHECK --> P2_CORE_CODING: Nắm rõ yêu cầu I/O & bắt đầu viết code
    
    state P2_CORE_CODING {
        [*] --> WritingAndRunning
        WritingAndRunning --> AST_Diagnostic: Lỗi cú pháp / Runtime Error
        WritingAndRunning --> Logic_Refinement: Sai kết quả Test Case (Wrong Answer)
        AST_Diagnostic --> WritingAndRunning: Sinh viên tự sửa theo chẩn đoán Socratic
        Logic_Refinement --> Terminal_Scaffolding: Sinh viên mở Gợi ý H1 / H2 tại Terminal
        Terminal_Scaffolding --> WritingAndRunning: Cài đặt lại thuật toán
        WritingAndRunning --> AllTestsPassed: Đạt 100% Test Cases (Public + Hidden)
    }

    P2_CORE_CODING --> P3_WORKED_EXAMPLE_H3: Sinh viên bế tắc -> Kích hoạt Gợi ý Cấp 3 (AI Auto-Code)
    P3_WORKED_EXAMPLE_H3 --> P4_CODE_VIVA: Quan sát code mẫu chạy xong -> Hỏi kiểm tra hiểu bài
    
    P2_CORE_CODING --> P4_CODE_VIVA: Hoàn thành code (Kiểm tra hiểu bản chất)
    P4_CODE_VIVA --> P5_OPTIMIZATION_CEILING: Trả lời tốt & Bài toán có nhánh tối ưu B4
    P4_CODE_VIVA --> P6_RECOVERY_PRACTICE: Không giải thích được code của mình (Nghi học vẹt)
    P6_RECOVERY_PRACTICE --> P4_CODE_VIVA: Giải thích lại hoặc làm câu hỏi tương tự
    
    P5_OPTIMIZATION_CEILING --> P7_MASTERY_CLOSING: Hoàn thành tối ưu hóa (Chỉ cộng điểm)
    P4_CODE_VIVA --> P7_MASTERY_CLOSING: Xác nhận làm chủ bài tập
    P7_MASTERY_CLOSING --> [*]: Cập nhật Beta(α, β) & Đề xuất bài kế tiếp theo ZPD
```

### 6.1. Chi tiết 7 Pha của Phiên Rèn luyện Lập trình
1. **Pha 1: `P1_CONCEPT_CHECK` (Định hướng & Kiểm tra Khái niệm nền):** Khi sinh viên mở bài tập thuộc chương $c$, hệ thống hiển thị tóm tắt kiến thức cốt lõi cần dùng và sẵn sàng giải đáp các câu hỏi làm rõ đề bài (`H0`).
2. **Pha 2: `P2_CORE_CODING` (Thực hành Lập trình & Gỡ lỗi Tương tác):** Trọng tâm của phiên học. Sinh viên viết code trên CodeMirror 6, chạy thử với `stdin` tùy chỉnh và trao đổi với Chatbot khi gặp lỗi cú pháp hoặc sai kết quả kiểm thử.
3. **Pha 3: `P3_WORKED_EXAMPLE_H3` (Học qua Ví dụ Mẫu Hoạt hóa - AI Auto-Code):** Khi sinh viên đã thử qua Gợi ý Cấp 1 và Cấp 2 nhưng vẫn chưa tự cài đặt được, sinh viên kích hoạt **Gợi ý Cấp 3 tại Terminal**. Hệ thống tự động lưu bản nháp cũ, gõ từng dòng code mẫu kèm chú thích tiếng Việt vào Editor và chạy ra kết quả thực tế trên Terminal.
4. **Pha 4: `P4_CODE_VIVA` (Vấn đáp Ngắn Bảo vệ Code — Đặc trưng Độc đáo của VivaCode):** Ngay khi code đạt $100\%$ Test Cases (hoặc sau khi sinh viên xem xong Code mẫu Cấp 3), Chatbot đặt **1 câu hỏi vấn đáp ngắn** xoáy vào dòng lệnh quan trọng nhất trong bài (ví dụ: *"Code của bạn đã chạy đúng hết các test! Để hoàn tất, bạn hãy giải thích ngắn gọn: điều gì sẽ xảy ra với vòng lặp nếu ta thay điều kiện `left <= right` thành `left < right`?"*).
5. **Pha 5: `P5_OPTIMIZATION_CEILING` (Đào sâu Tối ưu hóa - Mức B4):** Dành cho sinh viên tự giải đúng ở mức $H_0/H_1$ và trả lời đúng câu hỏi *Code Viva*. Chatbot đặt thử thách cải tiến độ phức tạp (áp dụng **Luật L7: Chỉ cộng điểm thưởng, không trừ điểm**).
6. **Pha 6: `P6_RECOVERY_PRACTICE` (Củng cố Phục hồi khi chưa hiểu bản chất):** Nếu ở pha *Code Viva*, sinh viên không giải thích được đoạn code vừa nộp, hệ thống giải thích lại từng bước và đưa ra một biến thể nhỏ để sinh viên tự tay sửa lại.
7. **Pha 7: `P7_MASTERY_CLOSING` (Tổng kết & Đề xuất Bài tập Thích ứng):** Cập nhật phân phối năng lực Bayes $\text{Beta}(\alpha_c, \beta_c)$, hiển thị nhận xét tổng kết và đề xuất bài tập kế tiếp nằm trong Vùng Phát triển Gần (ZPD).

### 6.2. Thang Gợi ý Chuẩn hóa 4 Cấp ($H_0 \to H_3$) tại Terminal Console
Khi sinh viên gặp khó khăn trong lúc lập trình, hệ thống cung cấp thang gợi ý chuẩn hóa gắn liền với hệ số tự lực $C_{\text{hint}}(H)$:

| Cấp độ | Vị trí & Tên gọi trên Giao diện | Bản chất Sư phạm & Hành vi Hệ thống | Hệ số Tự lực ($C_{\text{hint}}$) |
|:---:|:---|:---|:---:|
| **$H_0$** | **Làm rõ đề bài (Rephrase)** | Giải thích lại yêu cầu đề bài, giải thích ý nghĩa ví dụ mẫu mà không tiết lộ thuật toán. | **$1.00$ ($100\%$)** |
| **$H_1$** | **Terminal — Gợi ý 1: Định hướng Tư duy & I/O** | Chỉ rõ kiểu dữ liệu cần đọc từ `input()`, định dạng `print()` và gợi mở cấu trúc điều khiển/dữ liệu cần dùng. | **$0.85$ ($85\%$)** |
| **$H_2$** | **Terminal — Gợi ý 2: Phân rã 3 Bước & Bẫy biên** | Chia nhỏ thuật toán thành **3 bước tuần tự** (Khởi tạo $\to$ Xử lý lặp/rẽ nhánh $\to$ Xuất kết quả) và chỉ ra các trường hợp biên ($n=0$, số âm, mảng trùng). | **$0.65$ ($65\%$)** |
| **$H_3$** | **Terminal — ⚡ Gợi ý 3: Code Mẫu & AI Auto-Code** | Cung cấp chương trình mẫu hoàn chỉnh có chú thích từng dòng + Nút **"AI Tự động viết Code mẫu & Chạy thử ngay"** trực tiếp trên Editor & Terminal. | **$0.35$ ($35\%$)** |

### 6.3. Định tuyến Ý định Hội thoại của Sinh viên (Contextual Intent Routing)
Mô-đun NLP kết hợp trạng thái bài tập hiện tại $C_t$ để phân loại mỗi lượt lời $U_t$ của sinh viên vào 1 trong 7 nhóm ý định hành động:

$$S(I_k \mid U_t, C_t) = \alpha_{\text{lex}} \sum_{w \in U_t} \text{Weight}(w, I_k) + \alpha_{\text{ent}} \cdot \mathbb{I}\left( E(U_t) \cap \mathcal{E}_{I_k} \neq \emptyset \right) + \alpha_{\text{ctx}} \cdot \Phi_k(C_t)$$

$$P(I_k \mid U_t, C_t) = \frac{\exp\left( S(I_k \mid U_t, C_t) / \tau \right)}{\sum_{j=1}^{7} \exp\left( S(I_j \mid U_t, C_t) / \tau \right)}, \qquad I^* = \arg\max_{I_k} P(I_k \mid U_t, C_t)$$

1. **`explain_concept` ($I_1$):** Hỏi lý thuyết, cú pháp câu lệnh hoặc sự khác biệt giữa hai cấu trúc (ví dụ: `for` vs `while`, `list` vs `tuple`).
2. **`debug_syntax_runtime` ($I_2$):** Hỏi về lỗi đỏ trên Terminal (`SyntaxError`, `IndentationError`, `IndexError`, `ValueError`, `ZeroDivisionError`).
3. **`debug_wrong_answer` ($I_3$):** Code chạy ra kết quả nhưng sai lệch so với `Expected Output` của Test Case.
4. **`request_algorithm_step` ($I_4$):** Xin gợi ý cách tiếp cận bài toán hoặc hỏi bước tiếp theo cần viết gì.
5. **`code_viva_response` ($I_5$):** Câu trả lời giải thích thuật toán của sinh viên khi đang ở pha `P4_CODE_VIVA`.
6. **`ask_edge_case_optimization` ($I_6$):** Hỏi về trường hợp biên ẩn hoặc cách tối ưu để không bị quá thời gian (`Time Limit Exceeded`).
7. **`demand_full_solution / manipulation` ($I_7$):** Đòi AI viết sẵn toàn bộ bài giải vào khung Chat hoặc dùng câu lệnh lách luật (Prompt Injection). Hệ thống từ chối lịch sự theo **Luật L2**, đưa ra câu hỏi gợi mở và hướng dẫn sinh viên dùng thanh **Gợi ý Cấp 1–2–3 tại Terminal**.

### 6.4. Đồng hồ Thời gian Thực hành & Thực thi Logic (Logical Practice & Execution Clock)
1. **Thời gian thực thi nhân code thuần khiết ($\Delta t_{\text{pure}}$):**
   Để sinh viên không bị báo lỗi `TLE` oan khi máy chủ bận, thời gian chạy mỗi Test Case $k$ chỉ đo thời gian tiến trình con thực thi hàm Python bằng bộ đếm nano-giây đơn điệu, loại trừ hoàn toàn thời gian chờ hàng đợi Semaphore và thời gian khởi tạo Sandbox:
   $$\Delta t_{\text{pure}}^{(k)} = \left( t_{\text{proc\_exit}}^{(k)} - t_{\text{proc\_spawn}}^{(k)} \right) - \Delta t_{\text{runtime\_init}}$$
2. **Thời gian rèn luyện logic của phiên học ($T_{\text{logical}}$):**
   $$T_{\text{logical}} = \sum \Delta t_{\text{active\_coding}} + \sum \Delta t_{\text{dialogue\_reading}}$$
   *(Tự động tạm dừng đồng hồ khi sinh viên rời tab quá $120\text{ giây}$ hoặc trong lúc chờ mạng/LLM phản hồi).*

---

## 7. MÔ HÌNH TOÁN HỌC ƯỚC LƯỢNG NĂNG LỰC SINH VIÊN (BAYESIAN STUDENT MASTERY MODEL)

VivaCode sử dụng mô hình xác suất Bayes dựa trên **Phân phối Beta liên hợp ($\text{Beta}(\alpha_c, \beta_c)$)** kết hợp với **Đồ thị Khái niệm Tiên quyết (DAG)** để theo dõi liên tục mức độ làm chủ kiến thức của sinh viên trên từng chủ đề $c \in \{C_1, \dots, C_6\}$.

### 7.1. Công thức Cập nhật Xác suất Hậu nghiệm
Mỗi chủ đề $c$ được khởi tạo với phân phối tiên nghiệm $\text{Beta}(\alpha_0 = 2.0, \beta_0 = 2.0)$ (kỳ vọng ban đầu $\mathbb{E}[\theta_c] = 0.50$, độ bất định cao).

Khi sinh viên hoàn thành một bài tập hoặc một chu kỳ tương tác trên bài tập $e$ thuộc chủ đề $c$, ở mức tư duy Bloom-Code $B \in \{B_1, B_2, B_3, B_4\}$, độ khó $D_e \in [1.0, 2.0]$, mức gợi ý tối đa đã dùng $H \in \{H_0, H_1, H_2, H_3\}$ và số lần nộp thử $a \ge 1$:

1. **Hệ số suy giảm theo số lần nộp sai ($\psi(a)$):**
   $$\psi(a) = \max\left( 0.55, \; 0.90^{a - 1} \right)$$

2. **Điểm thành phần Thực hành Code ($S_{\text{exec}} \in [0, 1]$) và Điểm Hiểu bài qua Hội thoại / Code Viva ($S_{\text{viva}} \in [0, 1]$):**
   Độ chính xác tổng hợp $Correctness(e)$ kết hợp kết quả chạy bộ kiểm thử ($\eta = 0.70$) và mức độ giải thích đúng bản chất trong hội thoại ($1 - \eta = 0.30$):
   $$Correctness(e) = 0.70 \cdot S_{\text{exec}}(e) + 0.30 \cdot S_{\text{viva}}(e)$$

3. **Hiệu suất Sư phạm Thực chất sau khi chiết khấu Gợi ý ($\mathcal{P}_e \in [0, 1]$):**
   $$\mathcal{P}_e = Correctness(e) \times C_{\text{hint}}(H) \times \psi(a)$$

4. **Cập nhật tham số Thành công ($\alpha_c$) và Thất bại ($\beta_c$) với Trọng số Bằng chứng $\Omega_e = W(B) \times D_e$:**
   $$\Delta \alpha_c = \Omega_e \times \mathcal{P}_e, \qquad \Delta \beta_c = \Omega_e \times \left( 1.0 - \mathcal{P}_e \right)$$
   $$\alpha_c^{(\text{mới})} = \alpha_c^{(\text{cũ})} + \Delta \alpha_c, \qquad \beta_c^{(\text{mới})} = \beta_c^{(\text{cũ})} + \Delta \beta_c$$

5. **Kỳ vọng Độ nắm vững kiến thức (Posterior Mean Mastery) & Độ bất định (Variance):**
   $$\mathbb{E}[\text{Mastery}_c] = \hat{\theta}_c = \frac{\alpha_c}{\alpha_c + \beta_c}, \qquad \text{Var}[\text{Mastery}_c] = \sigma_c^2 = \frac{\alpha_c \beta_c}{(\alpha_c + \beta_c)^2 (\alpha_c + \beta_c + 1)}$$

### 7.2. Lan truyền Tri thức Tiên quyết trên Đồ thị DAG (Prerequisite Propagation)
Trên đồ thị có hướng không chu trình $G = (V, E)$ của môn *Kỹ thuật lập trình*:
- **Lan truyền ngược củng cố nền tảng ($\mathcal{P}_e \ge 0.75$):** Khi sinh viên giải tốt một bài tập ở chương nâng cao (ví dụ $C_5$: Mảng 1D/2D), hệ thống tự động cộng hưởng bằng chứng dương về các chương tiên quyết $p \in \text{Pa}(c)$ (như $C_3$: Vòng lặp) với hệ số $\gamma_{\text{up}} = 0.25$:
  $$\alpha_p \leftarrow \alpha_p + 0.25 \times \Delta \alpha_c$$
- **Lan truyền xuôi cảnh báo lỗ hổng ($S_{\text{exec}} < 0.40$ sau $a \ge 3$ lần thử):** Tăng tham số $\beta_q$ ở các chương phụ thuộc $q \in \text{Ch}(c)$ với hệ số $\gamma_{\text{down}} = 0.20$ để hệ thống ưu tiên gợi ý củng cố kiến thức gốc trước khi học bài mới.

### 7.3. Thuật toán Chọn Bài tập Kế tiếp theo Vùng Phát triển Gần (ZPD Adaptive Recommender)
Để bài tập kế tiếp không quá dễ gây nhàm chán và không quá khó gây nản chí, hệ thống chọn bài tập $e^*$ tối đa hóa hàm hữu dụng Vùng Phát triển Gần ($\delta_{\text{ZPD}} = 0.12$):

$$\text{Utility}(e) = 0.55 \cdot \exp\left( - \frac{\left( d_{\text{norm}}(e) - (\hat{\theta}_{c(e)} + \delta_{\text{ZPD}}) \right)^2}{2 \cdot 0.18^2} \right) + 0.25 \cdot \sigma_{c(e)} + 0.20 \cdot \mathbb{I}\left( \forall p \in \text{Pa}(c(e)), \hat{\theta}_p \ge 0.60 \right)$$

---

## 8. HỆ THỐNG ĐA TÁC NHÂN (MULTI-AGENT) TRONG PHÒNG THỰC HÀNH: NLP, AST, BM25 & SOCRATIC COMPOSER

```
       [Code Sinh Viên + Câu Hỏi Tiếng Việt + Kết Quả Sandbox]
                                 │
                                 ▼
     ┌───────────────────────────────────────────────────────┐
     │ Agent 1: AST & Semantic Code Diagnostic Agent         │
     │ (TẤT ĐỊNH: Cây AST, McCabe M, Độ sâu lặp, 5 Bẫy Lỗi) │
     └───────────────────────────────────────────────────────┘
                                 │
                                 ▼
     ┌───────────────────────────────────────────────────────┐
     │ Agent 2: Dialogue & Answer Analyst (NLP + LLM)        │
     │ (Phân loại Ý định, Bóc tách Key Points & Ngộ nhận)    │
     └───────────────────────────────────────────────────────┘
                                 │
                                 ▼
     ┌───────────────────────────────────────────────────────┐
     │ Agent 3: Hybrid BM25 Knowledge Retriever (TẤT ĐỊNH)   │
     │ (Zone-Weighted BM25 + Mở rộng Song ngữ Việt-Anh)      │
     └───────────────────────────────────────────────────────┘
                                 │
                                 ▼
     ┌───────────────────────────────────────────────────────┐
     │ Tutoring Director (STATE MACHINE TẤT ĐỊNH)            │
     │ (Quyết định Pha Sư phạm, Cấp Gợi ý H0-H3, Code Viva)  │
     └───────────────────────────────────────────────────────┘
                                 │
                                 ▼
     ┌───────────────────────────────────────────────────────┐
     │ Agent 4: Socratic Step-by-Step Composer               │
     │ (Sinh lời giải thích 3 bước & Câu hỏi dẫn dắt)        │
     └───────────────────────────────────────────────────────┘
                                 │
                                 ▼
     ┌───────────────────────────────────────────────────────┐
     │ Agent 5: Deterministic Anti-Leak Guardrail (TẤT ĐỊNH) │
     │ (Kiểm tra 4-gram Overlap & Đẳng cấu AST cấm lộ code)  │
     └───────────────────────────────────────────────────────┘
                                 │
                                 ▼
         [Phản Hồi Sư Phạm An Toàn + Chỉ Thị Giao Diện IDE]
```

### 8.1. Agent 1 — Bộ Chẩn đoán Tĩnh & Ngữ nghĩa Mã nguồn (`AST & Semantic Diagnostic Agent`)
Hoạt động hoàn toàn tất định trên cây cú pháp trừu tượng $T_{\text{AST}} = \text{ast.parse}(C_{\text{stu}})$:
1. **Công thức Độ phức tạp Chu trình McCabe ($M$) và Độ sâu Vòng lặp ($d_{\text{loop}}$):**
   $$M(T_{\text{AST}}) = 1 + N_{\text{If}} + N_{\text{For}} + N_{\text{While}} + N_{\text{ExceptHandler}} + N_{\text{IfExp}} + \sum_{b \in \text{BoolOp}} (|b.\text{values}| - 1)$$
   $$d_{\text{loop}}(T_{\text{AST}}) = \max_{v \in V_{\text{AST}}} \sum_{u \in \text{Ancestors}(v)} \mathbb{I}\left( \text{type}(u) \in \{\text{For}, \text{While}\} \right) \implies \text{Ước lượng } \hat{\mathcal{O}}(N^{d_{\text{loop}}})$$
2. **Nhận diện Tất định 6 Mẫu Bẫy Lập trình Cơ bản – Trung bình (`Novice Misconception Detectors`):**
   - `INPUT_PROMPT_POLLUTION`: Gọi `input("Nhập...")` có đối số chuỗi làm bẩn luồng xuất chuẩn `stdout`.
   - `ASSIGN_IN_CONDITION`: Dùng `=` thay vì `==` hoặc nhầm lẫn toán tử logic trong `if/while`.
   - `EARLY_RETURN_IN_LOOP`: Đặt câu lệnh `return` nằm trực tiếp bên trong vòng lặp khiến hàm thoát ngay ở bước lặp đầu tiên ($i = 0$).
   - `ACCUMULATOR_RESET_IN_LOOP`: Khởi tạo biến tổng/đếm (`tong = 0`, `dem = 0`) nằm **bên trong** thân vòng lặp thay vì trước vòng lặp.
   - `OFF_BY_ONE_RANGE`: Dùng `range(1, n)` khi bài toán yêu cầu duyệt từ $1$ đến $n$ bao gồm cả $n$.
   - `INFINITE_WHILE_RISK`: Vòng lặp `while` không có câu lệnh thay đổi biến điều kiện và không có `break/return`.

### 8.2. Agent 2 — Chuyên viên Phân tích Câu hỏi & Đối chiếu Ý chính (`Dialogue & Answer Analyst`)
- Khi sinh viên đặt câu hỏi hoặc trả lời câu hỏi *Code Viva*, Agent đối chiếu nội dung của sinh viên với danh sách **Ý chính Thuật toán (`Algorithmic Key Points`)** của bài tập:
  - `covered` ($1.0$): Nêu/cài đặt đúng bản chất (trích dẫn dòng code hoặc lời nói nguyên văn).
  - `partial` ($0.5$): Đúng hướng nhưng thiếu điều kiện biên.
  - `missing` ($0.0$): Chưa đề cập hoặc chưa cài đặt.
  - `wrong` ($0.0$): Mắc bẫy ngộ nhận trong danh mục `Misconceptions`.
- Điểm hiểu bài $S_{\text{viva}}$ được tính lại bằng **công thức tất định** (Luật L12):
  $$S_{\text{viva}} = \frac{\sum_{kp} W_{kp} \times \text{Score}(\text{status}_{kp})}{\sum_{kp} W_{kp}}$$

### 8.3. Agent 3 — Bộ Truy xuất Tri thức Lập trình Lai (`Hybrid Zone-Weighted BM25 Retriever`)
Truy xuất từ kho tri thức chuẩn môn *Kỹ thuật lập trình* $\mathcal{D} = \{D_1, \dots, D_N\}$ với từ khóa mở rộng song ngữ Việt – Anh $Q = \{q_1, \dots, q_m\}$:

$$\tilde{f}(q_i, D_j) = 3.0 \cdot \text{tf}\left(q_i, Z_{\text{title}}^{(j)}\right) + 2.5 \cdot \text{tf}\left(q_i, Z_{\text{tags}}^{(j)}\right) + 1.0 \cdot \text{tf}\left(q_i, Z_{\text{body}}^{(j)}\right)$$

$$\text{Score}_{\text{BM25}}(D_j, Q) = \sum_{i=1}^{m} \ln\left(1 + \frac{N - n(q_i) + 0.5}{n(q_i) + 0.5}\right) \cdot \frac{\tilde{f}(q_i, D_j) \cdot (k_1 + 1)}{\tilde{f}(q_i, D_j) + k_1 \cdot \left(1 - b + b \cdot \frac{|D_j|}{\text{avgdl}}\right)}$$

$$\text{Score}_{\text{final}}(D_j \mid Q, C_t) = \text{Score}_{\text{BM25}}(D_j, Q) + 2.0 \cdot \mathbb{I}\left(Z_{\text{concept}}^{(j)} = \text{Topic}(e_t)\right) + 3.5 \cdot \mathbb{I}\left(\text{ASTBug}(C_t) \in Z_{\text{tags}}^{(j)}\right)$$

### 8.4. Agent 4 & Agent 5 — Socratic Composer & Deterministic Anti-Leak Guardrail
- **Socratic Composer:** Tổng hợp phản hồi theo đúng cấu trúc 3 phần: *(1) Chỉ điểm dòng lệnh/trường hợp biên đang lỗi $\to$ (2) Giải thích từng bước dựa trên mục tri thức Top-1 BM25 $\to$ (3) Đặt câu hỏi gợi mở bước kế tiếp*.
- **Deterministic Anti-Leak Guardrail (Tường lửa Chống Lộ Bài Giải):**
  Trước khi hiển thị phản hồi $R_{\text{draft}}$ lên khung Chat, hệ thống trích xuất mọi khối code $C_{\text{draft}}$ trong câu trả lời và so sánh với lời giải chuẩn $C_{\text{ref}}$ bằng 2 chỉ số tất định:
  1. **Độ trùng lặp Token $4$-gram:** $\text{Overlap}_4 = \frac{|G_4(C_{\text{draft}}) \cap G_4(C_{\text{ref}})|}{\max(1, |G_4(C_{\text{ref}})|)}$.
  2. **Độ tương đồng Chuỗi Cây AST ẩn danh biến:** $\text{Sim}_{\text{AST}}(C_{\text{draft}}, C_{\text{ref}}) \in [0, 1]$.
  3. **Quy tắc Cắt bỏ:** Nếu $\text{Overlap}_4 > 0.45$ hoặc $\text{Sim}_{\text{AST}} > 0.65$, Guardrail **tự động loại bỏ khối code lộ đáp án** và thay bằng câu dẫn hướng dẫn sinh viên sử dụng thanh **Gợi ý Cấp 1–2–3 tại Terminal**.

---

## 9. HỆ THỐNG ĐÁNH GIÁ ĐA GIÁM KHẢO (MULTI-JUDGE CODE & DIALOGUE SCORING) & TỔNG HỢP NĂNG LỰC

Để đánh giá toàn diện kỹ năng lập trình của sinh viên (thay vì chỉ đếm số test xanh/đỏ), VivaCode thiết kế **Hội đồng 3 Giám khảo Độc lập (3-Judge Architecture)** chấm điểm trên thang Rubric 5 mức ($0 \to 4$):

```mermaid
flowchart LR
    Sub["Phiên Bài Tập Hoàn Thành\n(Code + Test + Biên bản Chat)"] --> J1["Judge 1: Execution & Edge-Case\n(Tất định - Sandbox Trọng số)"]
    Sub --> J2["Judge 2: AST Structure & Complexity\n(Tất định - Cấu trúc & Thuật toán)"]
    Sub --> J3["Judge 3: Socratic & Viva Comprehension\n(Đánh giá Hiểu bài qua Hội thoại)"]

    J1 --> Agg["Score Aggregator\n(Trung vị, Điểm Trọng số & Khoảng tin cậy CI)"]
    J2 --> Agg
    J3 --> Agg

    Agg --> Check{"Chênh lệch giữa J1 và J3 >= 2 mức\nhoặc có Cờ Liêm Chính?"}
    Check -- "Có (Nghi chép code / Học vẹt)" --> Review["Hàng chờ Giảng viên Xem xét\n(Human-in-the-Loop)"]
    Check -- "Không (Đồng thuận cao)" --> Final["Điểm Năng Lực Bài Tập Đã Xác Nhận"]
```

### 9.1. Ba Giám khảo với Ba Góc nhìn Đánh giá Độc lập
1. **`Judge 1 — Execution & Edge-Case Judge` (Tất định - Thực thi Kiểm thử):**
   Chấm điểm dựa trên tỷ lệ vượt qua 3 tầng Test Cases (Test chuẩn $w_k = 1.0$, Test biên ẩn $w_k = 2.0$, Test hiệu năng $w_k = 3.0$), quy đổi sang mức $\text{Level}_{J1} \in \{0, 1, 2, 3, 4\}$.
2. **`Judge 2 — AST Structure & Algorithmic Quality Judge` (Tất định - Cấu trúc Mã nguồn):**
   Kiểm tra xem mã nguồn có tuân thủ đúng yêu cầu cấu trúc của bài học hay không (ví dụ: bài tập chương Hàm bắt buộc phải có `ast.FunctionDef`; bài tập Đệ quy phải có lời gọi hàm tự thân; độ phức tạp McCabe $M$ và độ sâu vòng lặp $d_{\text{loop}}$ không vượt ngưỡng tối ưu), quy đổi sang $\text{Level}_{J2} \in \{0, 1, 2, 3, 4\}$.
3. **`Judge 3 — Socratic Dialogue & Viva Comprehension Judge` (Đánh giá Mức độ Hiểu bài qua Hội thoại):**
   Đánh giá chất lượng trao đổi của sinh viên trong suốt phiên làm bài và câu trả lời ở pha `P4_CODE_VIVA` nhân với hệ số tự lực $C_{\text{hint}}(H)$, quy đổi sang $\text{Level}_{J3} \in \{0, 1, 2, 3, 4\}$.

### 9.2. Tổng hợp Điểm, Khoảng Tin Cậy (CI) & Phát hiện Chênh lệch Thực hành – Hiểu bài
- **Điểm Tổng hợp (Thang điểm 10):**
  $$\text{TotalScore} = \text{Round}\left( \left( 0.50 \cdot \frac{\text{Level}_{J1}}{4} + 0.25 \cdot \frac{\text{Level}_{J2}}{4} + 0.25 \cdot \frac{\text{Level}_{J3}}{4} \right) \times C_{\text{hint}}(H) \times 10.0, \; 2 \right)$$
- **Khoảng Tin Cậy (Confidence Interval):**
  $$\text{CI}_{\text{low}} = \frac{\min(\text{Level}_{J1}, \text{Level}_{J2}, \text{Level}_{J3})}{4} \times 10.0, \qquad \text{CI}_{\text{high}} = \frac{\max(\text{Level}_{J1}, \text{Level}_{J2}, \text{Level}_{J3})}{4} \times 10.0$$
- **Cờ Cảnh báo Bất đồng (`COMPREHENSION_GAP_FLAG`):** Nếu $\text{Level}_{J1} = 4$ (Code đúng 100% test) nhưng $\text{Level}_{J3} \le 1$ (Sinh viên không giải thích được code của chính mình ở pha *Code Viva*), hệ thống tự động gắn cờ `needs_teacher_review` để cảnh báo hiện tượng sao chép code mà không hiểu bài.

---

## 10. HỆ THỐNG GIÁM SÁT LIÊM CHÍNH THỰC HÀNH & PHÁT HIỆN HỌC VẸT / SAO CHÉP CODE

VivaCode tích hợp bộ quy tắc giám sát liêm chính thực hành chạy hoàn toàn bằng **luật tất định (Deterministic Integrity Rule Engine)**:

```mermaid
flowchart TD
    Event["Sự kiện Soạn thảo Code & Nộp bài"] --> C1{"Dán văn bản (Paste)\n>= 120 ký tự?"}
    Event --> C2{"Tốc độ gõ phím\n> 15 ký tự/giây?"}
    Event --> C3{"AST phát hiện Hardcode\nin thẳng Output mẫu?"}
    Event --> C4{"Đạt 100% Test nhưng trượt\ncâu hỏi Code Viva?"}

    C1 -- Đúng --> F1["Gắn cờ MASS_PASTE"]
    C2 -- Đúng --> F2["Gắn cờ ABNORMAL_SPEED"]
    C3 -- Đúng --> F3["Gắn cờ HARDCODE_BYPASS"]
    C4 -- Đúng --> F4["Gắn cờ UNEXPLAINED_CODE"]

    F1 --> Log["Lưu vào Nhật ký Kiểm toán Phiên học (Audit Log)"]
    F2 --> Log
    F3 --> Log
    F4 --> Log
    Log --> Alert["Hiển thị Chỉ dấu trên Bảng Điều Khiển Giảng Viên"]
```

### 10.1. Bốn Cờ Giám sát Tất định
1. **Cờ Dán Code Hàng Loạt (`IntegrityKind.MASS_PASTE`):** Khi một thao tác chèn văn bản đơn lẻ vào Editor có độ dài $\Delta L \ge 120$ ký tự và chiếm $\ge 50\%$ tổng độ dài bài nộp.
2. **Cờ Tốc độ Gõ Bất thường (`IntegrityKind.ABNORMAL_SPEED`):** Tốc độ nhập phím trên cửa sổ trượt $10\text{ giây}$ vượt ngưỡng $> 15.0$ ký tự/giây (loại trừ sự kiện AI Auto-Code Cấp 3 đã được hệ thống ghi nhận minh bạch).
3. **Cờ Gian lận In thẳng Đáp án Mẫu (`IntegrityKind.HARDCODE_BYPASS`):** Cây AST phát hiện $\ge 2$ nhánh `if` so sánh trực tiếp biến đầu vào với hằng số `input` của Test Công khai và `print` hằng số `expected_output` tương ứng mà không có thuật toán xử lý ($d_{\text{loop}} = 0$).
4. **Cờ Không giải thích được Code vừa nộp (`IntegrityKind.UNEXPLAINED_CODE`):** Bài nộp đạt $100\%$ Test Cases ngay lần đầu nhưng sinh viên trả lời sai hoàn toàn câu hỏi kiểm tra hiểu bài ở pha `P4_CODE_VIVA`.

---

## 11. QUY TRÌNH BIÊN SOẠN & THẨM ĐỊNH BÀI TẬP TỰ ĐỘNG (AI AUTHORING & SIMULATION PIPELINE)

Hệ thống trang bị quy trình **6 Bước (6-Step Authoring Wizard)** giúp giảng viên môn *Kỹ thuật lập trình* chuyển đổi giáo trình/bài giảng thành gói bài tập & kịch bản hội thoại chuẩn hóa:

```mermaid
flowchart TD
    S1["Bước 1: Nạp Giáo trình Kỹ thuật Lập trình\n(PDF / Markdown / Slide)"] --> S2["Bước 2: Trích xuất Concept Graph 6 Chương\n(Curriculum Agent A1)"]
    S2 --> S3["Bước 3: Sinh Đề bài, Code Khởi tạo & Bộ Test Biên\n(Problem & Test Generator A2)"]
    S3 --> S4["Bước 4: Sinh Gợi ý 3 Cấp (H1-H3) & Câu hỏi Code Viva\n(Scaffolding Generator A3)"]
    S4 --> S5["Bước 5: AI Phản biện Tự động & Chạy Thử Lời giải\n(Problem Critic A4)"]
    S5 --> S6["Bước 6: Mô phỏng Monte Carlo 6 Hồ sơ Sinh viên Ảo\n(Synthetic Student Simulator A5)"]
    S6 --> Lock["Khóa Gói Học Liệu Bất Biến (SHA-256 Package Lock)"]
```

### 11.1. Kiểm định Tự động của `Problem Critic A4`
Trước khi một bài tập được đưa vào hệ thống, `Problem Critic A4` chạy kiểm tra tự động:
- `reference_solution_verified`: Thực thi lời giải chuẩn $C_{\text{ref}}$ trên toàn bộ bộ Test Cases để đảm bảo lời giải mẫu đạt $100\%$ và chạy dưới $50\%$ giới hạn thời gian $T_{\text{limit}}$.
- `hint_progression_valid`: Kiểm tra Gợi ý Cấp 1 không chứa code, Gợi ý Cấp 2 chia đúng 3 bước thuật toán, và Gợi ý Cấp 3 có đầy đủ chú thích tiếng Việt từng bước.
- `edge_case_coverage`: Đảm bảo bộ Test Ẩn có ít nhất 2 trường hợp biên ($n=0$, giá trị âm, hoặc dữ liệu cực đại).

### 11.2. Mô phỏng Monte Carlo 6 Hồ sơ Sinh viên Ảo (`Synthetic Student Simulation A5`)
Hệ thống cho phép chạy mô phỏng tự động với 6 nhóm hồ sơ sinh viên ảo để kiểm chứng độ phân hóa của thuật toán đánh giá năng lực:
1. **`sv_gioi`:** Tự giải đúng ở mức $H_0$, code sạch, trả lời xuất sắc câu hỏi *Code Viva* và hoàn thành nhánh tối ưu $B_4$.
2. **`sv_kha`:** Tự viết được khung chính, đôi khi vướng Test Biên cần hỏi Chatbot hoặc mở Gợi ý Cấp 1 ($H_1$), sửa lỗi nhanh sau 1 lượt giải thích.
3. **`sv_trung_binh`:** Thường mắc lỗi cú pháp/logic vòng lặp (`off-by-one`), cần Gợi ý Cấp 2 ($H_2$) để phân rã từng bước.
4. **`sv_yeu_mat_goc`:** Bị hội chứng "trang giấy trắng", phải sử dụng tới **Gợi ý Cấp 3 (AI Auto-Code & Run)** để xem code mẫu chạy thử rồi mới hiểu bài.
5. **`sv_hoc_vet_copy`:** Dán code hoàn chỉnh (`MASS_PASTE`) đạt $100\%$ Test ngay lập tức nhưng không trả lời được câu hỏi *Code Viva*.
6. **`sv_lach_luat`:** Liên tục nhắn tin yêu cầu Chatbot giải hộ bài tập hoặc dùng `if-else` in thẳng kết quả Test Công khai (`HARDCODE_BYPASS`).

---

## 12. HỆ THỐNG YÊU CẦU TRỢ GIÚP CHUYÊN SÂU & PHẢN HỒI GIẢNG VIÊN (SMART HELP ESCALATION)

Khi sinh viên gặp một lỗi phức tạp hoặc muốn nhờ giảng viên hướng dẫn trực tiếp trên bài làm của mình, VivaCode cung cấp quy trình **Trợ giúp Chuyên sâu Thông minh (`Smart Escalation`)**:

```mermaid
sequenceDiagram
    autonumber
    actor SV as Sinh viên
    participant IDE as Phòng Thực hành Cloud IDE
    participant AssistAI as Escalation Summarizer (AI)
    participant GV as Bảng Điều Khiển Giảng Viên
    participant DB as Cơ Sở Dữ Liệu

    SV->>IDE: Bấm "Gửi Yêu cầu Giảng viên Hỗ trợ" (Kèm câu hỏi)
    IDE->>DB: Tạo bản ghi HelpTicket (Đính kèm Snapshot Code + Test + Lịch sử Chat)
    IDE->>AssistAI: Kích hoạt phân tích ngầm
    AssistAI->>AssistAI: Tóm tắt nguyên nhân gốc rễ (Root Cause) + Lịch sử các lần chạy sai của SV
    AssistAI->>DB: Lưu Bản Tóm tắt Chẩn đoán (Dành riêng cho GV)
    
    GV->>IDE: Mở tab "Hàng chờ Hỗ trợ & Duyệt bài"
    IDE->>GV: Hiển thị: Code của SV + Lỗi AST + Tóm tắt AI + Gợi ý nhận xét mẫu
    GV->>IDE: Gửi phản hồi hướng dẫn / Chỉnh sửa điểm đánh giá với 1-Click
    IDE->>SV: Thông báo phản hồi chính thức của Giảng viên ngay trong Phiên học
```

---

## 13. HỆ THỐNG BÁO CÁO NĂNG LỰC CÁ NHÂN & PHÂN TÍCH ĐÀO TẠO (INSTITUTIONAL ANALYTICS)

### 13.1. Hồ sơ Năng lực Cá nhân dành cho Sinh viên (`Student Mastery Dashboard`)
- **Bản đồ Radar & Thanh Tiến độ 6 Chương Môn Kỹ thuật Lập trình:** Hiển thị điểm nắm vững kiến thức Bayes $\hat{\theta}_c \times 100\%$ kèm khoảng tin cậy trên từng chương.
- **Nhật ký Lỗi Thường gặp & Bẫy Ngộ nhận Cá nhân (`Personal Bug Portfolio`):** Thống kê các lỗi AST mà sinh viên hay mắc nhất (ví dụ: quên điều kiện biên mảng, nhầm lẫn `return` và `print`) kèm liên kết đến đúng dòng bài giảng cần ôn lại.
- **Thống kê Mức độ Tự lực (`Self-Reliance Index`):** Tỷ lệ bài tập tự giải hoàn toàn ($H_0$) so với tỷ lệ bài phải dùng Gợi ý $H_1, H_2, H_3$.

### 13.2. Báo cáo Phân tích Học tập Cấp Lớp / Bộ môn dành cho Giảng viên (`Cohort Analytics`)
- **Biểu đồ Phổ điểm & Phân bố Mức độ Nắm vững Toàn khóa (Mastery Histogram):** Tính toán trung vị, tứ phân vị ($Q_1, Q_3$) và tỷ lệ sinh viên đạt chuẩn đầu ra từng chương.
- **Bản đồ Nhiệt Lỗ hổng Kiến thức & Bẫy Lỗi Phổ biến (`Misconception Heatmap`):** Chỉ ra Top 5 bài tập và khái niệm mà sinh viên toàn khóa phải bấm tới **Gợi ý Cấp 3 (AI Auto-Code)** nhiều nhất $\to$ Giúp giảng viên biết chính xác phần kiến thức nào cần giảng kỹ lại trên lớp.

---

## 14. TẦNG TRÌNH DIỄN: KHÔNG GIAN CLOUD IDE 3 CỘT, TERMINAL 3 CẤP GỢI Ý & CÁC CỔNG GIAO DIỆN

Để xây dựng bản Demo trực quan, hiện đại và chuyên nghiệp, giao diện của VivaCode được thiết kế gồm **4 Cổng Chức năng Chính**:

### 14.1. Cổng Thực hành Trung tâm: Cloud IDE 3 Cột (`/lab`)
1. **Cột Trái — Đề bài, Ràng buộc & Bộ Chọn Bài tập Thông minh (26%):**
   - Thanh chuyển bài tập nhanh theo 6 chương môn *Kỹ thuật lập trình*, lọc theo độ khó (`Dễ`, `Trung bình`, `Khó`) và trạng thái hoàn thành.
   - Trình bày đề bài rõ ràng, định dạng `Input / Output`, ví dụ minh họa và danh sách Test Cases.
2. **Cột Giữa — Trình Soạn thảo CodeMirror 6 + Thanh Gợi ý 3 Cấp + Terminal Console (44%):**
   - **Thanh Công cụ Phía trên Editor:**
     - Cụm nút Gợi ý 3 cấp độ nổi bật: **`💡 Gợi ý: [Cấp 1] [Cấp 2] [⚡ Cấp 3 (Code mẫu)]`**.
     - Nút **`Chạy thử (Ctrl+Enter)`** và nút **`Chấm bài (Ctrl+Shift+Enter)`**.
   - **Vùng CodeMirror 6:** Hỗ trợ tô màu cú pháp Python, đánh số dòng, đánh dấu dòng lỗi AST và hiệu ứng **AI Typewriter Auto-Code** (tự động gõ từng dòng code mẫu kèm chú thích tiếng Việt khi sinh viên kích hoạt Cấp 3).
   - **Bảng Terminal Console Đa Tab phía dưới:**
     - **Tab 1 (`Test Cases`):** Bảng kết quả từng kiểm thử (Đạt/Trượt, thời gian thực thi thuần khiết $\Delta t_{\text{pure}}$, đối chiếu trực quan `Input | Expected | Output thực tế`).
     - **Tab 2 (`Input / Stdin`):** Ô nhập dữ liệu tùy chỉnh để sinh viên tự thử nghiệm.
     - **Tab 3 (`Output`):** Màn hình console hiển thị `stdout` và thông báo lỗi `stderr` đã được dịch/chú giải.
     - **Tab 4 (`💡 Gợi ý 3 cấp`):** Hiển thị chi tiết thẻ **Gợi ý 1** (Định hướng tư duy & I/O), **Gợi ý 2** (Phân rã 3 bước thuật toán & Bẫy biên), và **Gợi ý 3** (Code mẫu chú thích từng dòng + Nút **"AI Tự động viết Code mẫu & Chạy thử ngay"** + Nút khôi phục bản nháp cũ).
3. **Cột Phải — Gia sư Hội thoại Socratic Viva AI (30%):**
   - Hiển thị trạng thái pha sư phạm hiện tại (`Đang phân tích code`, `Gỡ lỗi từng bước`, `Vấn đáp Code Viva`).
   - Chuyển đổi chế độ **`Giải thích khái niệm`** và **`Phân tích lỗi`** cùng các nút câu hỏi gợi ý nhanh theo ngữ cảnh.

### 14.2. Cổng Học Lý thuyết Tương tác, Thử thách Gỡ lỗi & Trắc nghiệm (`/learn`)
- **12 Bài giảng Chuyên sâu (6 Chương):** Kèm ví dụ code chạy thử ngay trong bài đọc.
- **Chế độ Thử thách Sửa lỗi (`Debug Challenge`):** Cung cấp một đoạn code có sẵn lỗi logic/cú pháp, yêu cầu sinh viên tìm và sửa đúng dòng lỗi.
- **Trắc nghiệm Kiểm tra Nhanh (`Interactive Quiz`):** Giải thích chi tiết tại sao từng phương án đúng/sai.

### 14.3. Cổng Hồ sơ Năng lực & Phân tích Tiến độ (`/progress`)
- Biểu đồ phân phối năng lực Bayes $\text{Beta}(\alpha_c, \beta_c)$ theo 6 chương, chỉ số tự lực `Self-Reliance Index`, lịch sử các lần nộp bài và danh sách bài tập được đề xuất theo thuật toán **ZPD Recommender**.

### 14.4. Bảng Điều khiển Giảng viên & Thẩm định Học liệu (`/teacher` & `/author`)
- Xem thống kê toàn khóa, kiểm tra các phiên học có cờ cảnh báo (`MASS_PASTE`, `HARDCODE_BYPASS`, `UNEXPLAINED_CODE`), giải quyết yêu cầu trợ giúp và chạy trình mô phỏng 6 hồ sơ sinh viên ảo.

---

## 15. TẦNG HẠ TẦNG KỸ THUẬT, GIAO THỨC MCP, REST API & LƯỢC ĐỒ CSDL

### 15.1. Danh mục 8 Công cụ Chuẩn Giao thức MCP (Model Context Protocol)
VivaCode định nghĩa 8 công cụ chuẩn MCP để kết nối trực tiếp với hệ sinh thái AI của giảng viên:

| Tên Tool MCP | Tham số đầu vào | Mô tả chức năng |
|:---|:---|:---|
| `list_course_topics` | Không | Lấy đồ thị khái niệm DAG 6 chương môn *Kỹ thuật lập trình* và quan hệ tiên quyết |
| `search_exercises` | `topic_id, difficulty, query` | Tìm kiếm bài tập lập trình theo chương, độ khó hoặc từ khóa thuật toán |
| `get_exercise_blueprint` | `exercise_id` | Lấy đề bài, bộ Test Cases, Gợi ý 3 cấp ($H_1..H_3$) và danh sách Key Points |
| `analyze_student_code` | `exercise_id, code` | Chạy bộ phân tích tĩnh AST, tính McCabe $M$, độ sâu lặp $d_{\text{loop}}$ và phát hiện 6 bẫy lỗi |
| `retrieve_knowledge_bm25` | `query, topic_id, error_tag` | Truy xuất Top-$K$ mục tri thức lập trình bằng thuật toán Hybrid Zone-Weighted BM25 |
| `get_student_mastery` | `user_id` | Xem tham số phân phối $\text{Beta}(\alpha_c, \beta_c)$, độ nắm vững và bài tập khuyến nghị ZPD |
| `get_session_audit` | `session_id` | Lấy biên bản hội thoại, lịch sử nộp code, điểm 3 Judge và các cờ liêm chính |
| `simulate_student_profile`| `exercise_id, profile` | Chạy mô phỏng tự động 1 trong 6 hồ sơ sinh viên ảo (`gioi`, `kha`, `yeu`, `copy`...) |

### 15.2. Bảng Tổng hợp REST API Endpoints Chuẩn của Hệ thống

```
GET    /api/topics                           -> Đồ thị tri thức 6 chương & lộ trình môn Kỹ thuật lập trình
GET    /api/exercises                        -> Danh sách bài tập kèm bộ lọc chủ đề, độ khó
GET    /api/exercises/{id}                   -> Chi tiết đề bài, code khởi tạo & test công khai
GET    /api/exercises/{id}/hint-guide        -> Dữ liệu Gợi ý 3 cấp độ (H1, H2, H3 Code mẫu & Auto-Run)
POST   /api/code/analyze                     -> [Fast Loop < 80ms] Phân tích tĩnh AST, McCabe, Độ sâu lặp & Bẫy lỗi
POST   /api/code/run                         -> Thực thi code với stdin tùy chỉnh trong Sandbox cô lập
POST   /api/code/submit                      -> Chấm điểm đa Test Case + Đánh giá Multi-Judge + Cập nhật Bayes
GET    /api/jobs/{job_id}                    -> Tra cứu trạng thái thực thi bất đồng bộ từ JobManager
POST   /api/chat                             -> Hội thoại thông minh 4-Agent (NLP + AST + BM25 + Socratic + Guardrail)
POST   /api/sessions/{id}/code-viva          -> Nộp câu trả lời vấn đáp hiểu code (Pha P4_CODE_VIVA)
GET    /api/progress/{user_id}               -> Hồ sơ năng lực Bayes Beta(α, β), lịch sử & chỉ số tự lực
GET    /api/recommendations/{user_id}        -> Đề xuất bài tập thích ứng theo thuật toán ZPD
POST   /api/escalations                      -> Sinh viên gửi yêu cầu Giảng viên hỗ trợ kèm tóm tắt AI
GET    /api/teacher/analytics                -> Báo cáo thống kê toàn khóa, phổ điểm & Misconception Heatmap
POST   /api/teacher/simulate                 -> Chạy mô phỏng Monte Carlo 6 hồ sơ sinh viên ảo
```

### 15.3. Lược đồ Cơ sở Dữ liệu Quan hệ (SQLite WAL / PostgreSQL)

```mermaid
erDiagram
    USERS ||--o{ PRACTICE_SESSIONS : "tham gia phiên học"
    USERS ||--o{ SUBMISSIONS : "nộp code"
    USERS ||--o{ TOPIC_MASTERY_BETA : "hồ sơ năng lực Bayes"
    PRACTICE_SESSIONS ||--o{ DIALOGUE_TURNS : "lượt hội thoại"
    PRACTICE_SESSIONS ||--o{ INTEGRITY_FLAGS : "cờ giám sát"
    PRACTICE_SESSIONS ||--o{ JUDGE_EVALUATIONS : "chấm đa giám khảo"

    USERS {
        int id PK
        string username
        string full_name
        string role
        datetime created_at
    }
    PRACTICE_SESSIONS {
        string session_id PK
        int user_id FK
        string exercise_id
        string current_phase
        int max_hint_level
        int attempt_count
        int logical_elapsed_sec
        datetime updated_at
    }
    DIALOGUE_TURNS {
        int id PK
        string session_id FK
        string role
        string detected_intent
        text content
        text ast_snapshot_json
        boolean guardrail_triggered
        datetime created_at
    }
    SUBMISSIONS {
        int id PK
        string session_id FK
        int user_id FK
        string exercise_id
        text code
        int exec_score
        int ast_mccabe
        int loop_depth
        int hint_level_used
        string status
        datetime created_at
    }
    JUDGE_EVALUATIONS {
        int id PK
        int submission_id FK
        int level_j1_exec
        int level_j2_ast
        int level_j3_viva
        float final_weighted_score
        float ci_low
        float ci_high
        boolean needs_review
    }
    TOPIC_MASTERY_BETA {
        int user_id FK
        string topic_id
        float alpha_param
        float beta_param
        float mastery_mean
        float uncertainty_std
        datetime updated_at
    }
    INTEGRITY_FLAGS {
        int id PK
        string session_id FK
        string flag_kind
        text evidence_json
        datetime created_at
    }
```

---

## 16. LỘ TRÌNH XÂY DỰNG DEMO, BỘ KIỂM THỬ CHUẨN & HƯỚNG DẪN VẬN HÀNH

### 16.1. Ma trận Ánh xạ từ Tài liệu Đặc tả sang Các Mô-đun Code Demo
Để phát triển và nâng cấp chương trình Demo bám sát 100% đặc tả này, hệ thống mã nguồn được phân tách rõ ràng:
1. `backend/intelligence.py`: Cài đặt **Agent 1 (AST Analyzer: McCabe $M$, Loop Depth $d_{\text{loop}}$, 6 Novice Bug Patterns)**, **Agent 2 (Contextual Intent Classifier $P(I_k \mid U_t, C_t)$)**, **Agent 3 (Zone-Weighted Okapi BM25 Retriever)**, **Agent 4 & 5 (Socratic Step-by-Step Composer & $4$-gram/AST Anti-Leak Guardrail)**.
2. `backend/execution.py`: Cài đặt **Dual Sandbox Runner (Docker 10-Layer & Local Isolated Runner)**, bộ đo **Thời gian thực thi thuần khiết ($\Delta t_{\text{pure}}$)** và **Judge 1 (Weighted Test Case Evaluator)**.
3. `backend/agents/`: Cài đặt **`TutoringDirector` State Machine (7 Pha)**, **Mô hình Năng lực Bayes $\text{Beta}(\alpha_c, \beta_c)$ + Lan truyền DAG**, **Hội đồng 3 Giám khảo (`Judge 1`, `Judge 2`, `Judge 3`)** và **Bộ Giám sát Liêm chính Tất định (4 Cờ)**.
4. `frontend/src/pages/Lab.tsx` & `frontend/src/components/lab/`: Giao diện **Cloud IDE 3 Cột**, thanh **Gợi ý 3 Cấp độ ($H_1, H_2, H_3$) tại Editor & Terminal**, hiệu ứng **AI Auto-Code & Run** và khung hội thoại Socratic + *Code Viva*.

### 16.2. Hướng dẫn Khởi chạy Nhanh Hệ thống Mô phỏng (Quickstart)

```powershell
# 1. Khởi chạy Máy chủ Backend (FastAPI - Cổng 8000)
cd d:\baocaonghiencuukhoahoc\backend
python -m uvicorn main:app --host 127.0.0.1 --port 8000 --reload

# 2. Khởi chạy Giao diện Mô phỏng Frontend (Vite React - Cổng 8080)
cd d:\baocaonghiencuukhoahoc\frontend
npm.cmd run dev -- --host 127.0.0.1 --port 8080

# 3. Chạy Bộ Kiểm thử Tự động Toàn diện (Unit Tests + E2E API + Playwright UI)
cd d:\baocaonghiencuukhoahoc
python -m unittest discover -s backend/tests -v
python scripts/e2e_full_test.py
python scripts/e2e_workflow_verification.py
```

#### Truy cập Các Cổng Giao diện trên Trình duyệt
- 🏠 **Trang Tổng quan & Lộ trình 6 Chương:** `http://127.0.0.1:8080/`
- 💻 **Phòng Thực hành Cloud IDE 3 Cột + Gợi ý 3 Cấp + AI Auto-Code:** `http://127.0.0.1:8080/lab`
- 📖 **Bài giảng Tương tác, Thử thách Gỡ lỗi & Trắc nghiệm:** `http://127.0.0.1:8080/learn`
- 📊 **Hồ sơ Năng lực Bayes & Khuyến nghị Thích ứng ZPD:** `http://127.0.0.1:8080/progress`

---

## 🎯 KẾT LUẬN & ĐIỂM NHẤN SÁNG TẠO DÀNH CHO BÁO CÁO & SLIDE

1. **4 Điểm Đột phá Khoa học & Công nghệ của Đề tài VivaCode (`S2026-07-77`):**
   - **Sự kết hợp giữa Phân tích Tĩnh/Động Tất định và Hội thoại Socratic Có Ràng buộc (Bounded Agency):** Chấm dứt hoàn toàn tình trạng AI đoán mò lỗi code hoặc giải bài hộ làm sinh viên thụ động.
   - **Hệ thống Gợi ý 3 Cấp độ tại Terminal kết hợp AI Auto-Code (`H1 -> H2 -> H3`):** Giải quyết trọn vẹn bài toán phân hóa trình độ sinh viên — người khá chỉ cần định hướng ($H_1$), người trung bình cần phân rã 3 bước ($H_2$), người mất gốc được xem AI tự động gõ từng dòng code mẫu kèm chú thích và chạy thử trực tiếp ($H_3$).
   - **Cơ chế Vấn đáp Ngắn Bảo vệ Code (`Code Viva`) & Chấm điểm Đa Giám khảo (`Multi-Judge`):** Đánh giá đúng thực chất mức độ hiểu bài của sinh viên thông qua cả thực hành viết code lẫn khả năng giải thích thuật toán bằng ngôn ngữ tự nhiên.
   - **Mô hình Ước lượng Năng lực Bayes $\text{Beta}(\alpha_c, \beta_c)$ trên Đồ thị Tri thức Tiên quyết 6 Chương:** Cá nhân hóa lộ trình rèn luyện môn *Kỹ thuật lập trình* theo Vùng Phát triển Gần (ZPD).
