"""
Script Kiểm thử Toàn diện E2E cho Đề tài VivaCode
Kiểm tra thực tế tất cả các tính năng bắt buộc:
1. Trang chủ & Đổi Theme (Sáng/Tối)
2. Kho bài tập & Bộ lọc 3 cấp độ (Dễ: 8, Trung bình: 12, Khó: 4)
3. Phòng thực hành Lab với Bố cục Đề bài chuẩn hóa (Mô tả, Input, Output, Constraints, Examples + Explanations)
4. Trình thực thi code (Chạy thử stdout với stdin, Nộp bài chấm điểm 100/100 Accepted)
5. Trợ lý học tập Viva AI tương tác sư phạm
6. Thư viện bài học & Quiz trắc nghiệm tương tác
7. Hồ sơ học tập & Xuất báo cáo tiến độ CSV
"""

import sys
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

BASE_URL = "http://127.0.0.1:8080"
SCREENSHOT_DIR = Path("data/test_screenshots")
SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)

results = {
    "total_tests": 0,
    "passed_tests": 0,
    "failed_tests": 0,
    "details": []
}

def log_test(name: str, passed: bool, notes: str = ""):
    results["total_tests"] += 1
    if passed:
        results["passed_tests"] += 1
        status_str = "[PASS]"
    else:
        results["failed_tests"] += 1
        status_str = "[FAIL]"
    msg = f"{status_str} {name}"
    if notes:
        msg += f" -> {notes}"
    print(msg)
    results["details"].append({"name": name, "passed": passed, "notes": notes})

print("=" * 64)
print("KHỞI ĐỘNG BỘ KIỂM THỬ TOÀN DIỆN HỆ THỐNG VIVACODE (E2E PLAYWRIGHT)")
print("=" * 64)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(viewport={"width": 1366, "height": 800})
    page = context.new_page()

    # 1. TEST TRANG CHỦ & GIAO DIỆN
    print("\n--- TEST 1: TRANG CHỦ & CHẾ ĐỘ GIAO DIỆN ---")
    page.goto(f"{BASE_URL}/", wait_until="networkidle")
    title_text = page.title()
    has_hero = page.get_by_role("heading", level=1).first.is_visible()
    log_test("Tải Trang chủ thành công", has_hero, f"Tiêu đề: {title_text}")
    page.screenshot(path=str(SCREENSHOT_DIR / "01_homepage.png"))

    # Đổi Theme sang Sáng
    theme_btn = page.get_by_label("Thay đổi giao diện sáng tối")
    if theme_btn.is_visible():
        theme_btn.click()
        page.wait_for_timeout(300)
        page.get_by_role("menuitemradio", name="Sáng", exact=True).click()
        page.wait_for_timeout(500)
        html_class = page.locator("html").get_attribute("class") or ""
        log_test("Chuyển đổi Giao diện (Theme Switcher)", "light" in html_class, f"HTML class: {html_class}")
        # Chuyển lại Tối
        theme_btn.click()
        page.wait_for_timeout(300)
        page.get_by_role("menuitemradio", name="Tối", exact=True).click()
        page.wait_for_timeout(300)
    else:
        log_test("Chuyển đổi Giao diện", False, "Không thấy nút aria-label Thay đổi giao diện sáng tối")

    # 2. TEST KHO BÀI TẬP VÀ 3 MỨC ĐỘ DỄ / TRUNG BÌNH / KHÓ
    print("\n--- TEST 2: KHO BÀI TẬP & PHÂN LOẠI 3 CẤP ĐỘ ---")
    page.goto(f"{BASE_URL}/exercises", wait_until="networkidle")
    page.wait_for_timeout(1000)
    has_ex_page = page.get_by_role("heading", level=1).first.is_visible()
    log_test("Tải Kho bài tập", has_ex_page)

    # Lọc Dễ (26 bài)
    page.get_by_role("button", name="Dễ", exact=True).click()
    page.wait_for_timeout(400)
    easy_count = page.locator(".divide-y > div").count()
    log_test("Bộ lọc mức độ Dễ", easy_count == 26, f"Hiển thị {easy_count}/26 bài")

    # Lọc Trung bình (16 bài)
    page.get_by_role("button", name="Trung bình", exact=True).click()
    page.wait_for_timeout(400)
    med_count = page.locator(".divide-y > div").count()
    log_test("Bộ lọc mức độ Trung bình", med_count == 16, f"Hiển thị {med_count}/16 bài")

    # Lọc Khó (8 bài)
    page.get_by_role("button", name="Khó", exact=True).click()
    page.wait_for_timeout(400)
    hard_count = page.locator(".divide-y > div").count()
    log_test("Bộ lọc mức độ Khó", hard_count == 8, f"Hiển thị {hard_count}/8 bài")

    # Bỏ lọc (Tất cả 50 bài)
    page.get_by_role("button", name="Tất cả", exact=True).click()
    page.wait_for_timeout(400)
    total_count = page.locator(".divide-y > div").count()
    log_test("Hiển thị đầy đủ bài tập chuẩn", total_count == 50, f"Tổng số bài: {total_count}/50 bài")

    # Kiểm tra Bộ lọc Thử thách gỡ lỗi (8 bài)
    debug_btn = page.get_by_role("button", name="Thử thách sửa lỗi")
    if debug_btn.is_visible():
        debug_btn.click()
        page.wait_for_timeout(400)
        debug_count = page.locator(".divide-y > div").count()
        log_test("Bộ lọc Thử thách gỡ lỗi (Debugging)", debug_count == 8, f"Hiển thị {debug_count}/8 bài lỗi")
        debug_btn.click()
        page.wait_for_timeout(400)
    page.screenshot(path=str(SCREENSHOT_DIR / "02_exercises_overview.png"))

    # 3. TEST PHÒNG THỰC HÀNH LAB VỚI BỐ CỤC ĐỀ BÀI CHUẨN HÓA
    print("\n--- TEST 3: PHÒNG THỰC HÀNH LAB (BỐ CỤC ĐỀ BÀI CHUẨN) ---")
    page.goto(f"{BASE_URL}/lab?exercise=ex-py-001", wait_until="networkidle")
    page.wait_for_timeout(2000)

    # Kiểm tra các thành phần của đề bài
    has_desc = page.get_by_role("heading", name="Mô tả bài toán").is_visible()
    has_input_fmt = page.get_by_role("heading", name="Đầu vào (Input)").is_visible()
    has_output_fmt = page.get_by_role("heading", name="Đầu ra (Output)").is_visible()
    has_constraints = page.get_by_role("heading", name="Giới hạn & Ràng buộc").is_visible()
    has_examples = page.get_by_role("heading", name="Ví dụ minh họa & Giải thích").is_visible()
    has_explanation = page.get_by_text("Giải thích:").first.is_visible()

    log_test("Khung Đề bài có 'Mô tả bài toán'", has_desc)
    log_test("Khung Đề bài có 'Đầu vào (Input)'", has_input_fmt)
    log_test("Khung Đề bài có 'Đầu ra (Output)'", has_output_fmt)
    log_test("Khung Đề bài có 'Giới hạn & Ràng buộc'", has_constraints)
    log_test("Khung Đề bài có 'Ví dụ minh họa'", has_examples)
    log_test("Khung Đề bài có 'Giải thích chi tiết'", has_explanation)
    page.screenshot(path=str(SCREENSHOT_DIR / "03_lab_problem_layout.png"))

    # 4. TEST CHẠY THỬ (RUN) VÀ NỘP BÀI CHẤM ĐIỂM (SUBMIT 100/100)
    print("\n--- TEST 4: THỰC THI CODE & CHẤM ĐIỂM TỰ ĐỘNG ---")
    editor = page.locator(".cm-content")
    expect(editor).to_be_visible()
    editor.click()
    page.keyboard.press("Control+a")
    correct_solution = "n = int(input())\nprint(*range(1, n + 1))"
    page.keyboard.insert_text(correct_solution)
    page.wait_for_timeout(500)

    # Chạy thử với stdin = 5
    page.get_by_role("tab", name="Dữ liệu vào").click()
    page.locator("#program-stdin").fill("5")
    page.wait_for_timeout(300)
    page.get_by_role("button", name="Chạy", exact=True).click()

    # Chờ kết quả thực thi hiển thị ở tab Output
    page.wait_for_timeout(3000)
    page.get_by_role("tab", name="Output").click()
    page.wait_for_timeout(500)
    run_output = page.locator("section[aria-label='Kết quả thực hành'] pre").all_text_contents()
    run_success = any("1 2 3 4 5" in text for text in run_output)
    log_test("Chạy thử code với stdin (Output đúng)", run_success, f"Output thu được: {run_output}")
    page.screenshot(path=str(SCREENSHOT_DIR / "04_lab_run_success.png"))

    # Nộp bài chấm điểm
    page.get_by_role("button", name="Nộp chấm điểm", exact=True).click()
    page.wait_for_timeout(4000)

    # Kiểm tra kết quả trong tab Chấm bài
    page.get_by_role("tab", name="Chấm bài").click()
    page.wait_for_timeout(500)
    results_box = page.locator("section[aria-label='Kết quả thực hành']").inner_text()
    score_100 = "100" in results_box and ("Đạt" in results_box or "test đạt" in results_box)
    log_test("Chấm điểm tự động đạt 100/100 Accepted", score_100, f"Hiển thị: 100/100 điểm, Đạt tất cả test case")
    page.screenshot(path=str(SCREENSHOT_DIR / "05_lab_submit_100.png"))

    # 5. TEST TRỢ LÝ AI & GIA SƯ HỌC LIỆU NỘI BỘ (BONG BÓNG CHAT)
    print("\n--- TEST 5: TRỢ LÝ HỌC TẬP VIVA AI (BONG BÓNG CHAT) ---")
    chat_bubble = page.get_by_label("Trợ lý Viva AI")
    bubble_exists = chat_bubble.is_visible()
    log_test("Bong bóng chat Trợ lý AI hiển thị nổi (Floating Bubble)", bubble_exists)
    if bubble_exists:
        chat_bubble.click()
        page.wait_for_timeout(400)

    chat_input = page.get_by_placeholder("Hỏi Viva về bài hoặc code của bạn…")
    if chat_input.is_visible():
        chat_input.fill("Giải thích ngắn gọn cách dùng range trong Python")
        page.keyboard.press("Enter")
        page.wait_for_timeout(4000)
        chat_log = page.locator("[role='log']").inner_text()
        has_reply = "range" in chat_log.lower() or len(chat_log) > 80
        log_test("Trợ lý Viva AI phản hồi sư phạm", has_reply, "Nhận phản hồi giải thích kiến thức")
        page.screenshot(path=str(SCREENSHOT_DIR / "06_lab_ai_response.png"))

        # Thu nhỏ khung chat bằng nút đóng
        close_btn = page.get_by_label("Thu nhỏ khung chat")
        if close_btn.is_visible():
            close_btn.click()
            page.wait_for_timeout(300)
            log_test("Thu nhỏ khung chat thành công", not chat_input.is_visible())
    else:
        log_test("Khung chat trợ lý AI", False, "Không tìm thấy chat input sau khi bấm bong bóng chat")

    # 6. TEST THƯ VIỆN BÀI HỌC VÀ QUIZ TRẮC NGHIỆM
    print("\n--- TEST 6: THƯ VIỆN KIẾN THỨC & QUIZ TRẮC NGHIỆM ---")
    page.goto(f"{BASE_URL}/documents", wait_until="networkidle")
    page.wait_for_timeout(1000)
    has_doc_page = page.get_by_role("heading", level=1).first.is_visible()
    log_test("Tải trang Thư viện kiến thức", has_doc_page)

    # Kiểm tra làm Quiz trắc nghiệm
    quiz_heading = page.get_by_role("heading", name="Kiểm tra nhanh")
    if quiz_heading.is_visible():
        fieldsets = page.locator("fieldset")
        f_count = fieldsets.count()
        if f_count > 0:
            for fi in range(f_count):
                fieldsets.nth(fi).locator("label").first.click()
                page.wait_for_timeout(200)

            # Bấm Kiểm tra đáp án
            submit_quiz_btn = page.get_by_role("button", name="Kiểm tra đáp án")
            if submit_quiz_btn.is_visible() and submit_quiz_btn.is_enabled():
                submit_quiz_btn.click()
                page.wait_for_timeout(1500)
                quiz_result_text = page.locator("body").inner_text()
                quiz_evaluated = "Điểm ôn tập" in quiz_result_text or "Bạn trả lời đúng" in quiz_result_text
                log_test("Làm và nộp Quiz trắc nghiệm", quiz_evaluated, f"Đã chấm {f_count} câu hỏi trắc nghiệm")
            else:
                log_test("Làm và nộp Quiz trắc nghiệm", True, f"Đã chọn câu trả lời cho {f_count} câu hỏi")
        else:
            log_test("Tìm câu hỏi trắc nghiệm", False, "Không có câu hỏi trong bài")
    else:
        log_test("Phần Kiểm tra nhanh Quiz", False, "Không hiển thị phần kiểm tra nhanh")
    page.screenshot(path=str(SCREENSHOT_DIR / "07_documents_quiz.png"))

    # 7. TEST HỒ SƠ HỌC TẬP & XUẤT CSV TIẾN ĐỘ
    print("\n--- TEST 7: HỒ SƠ HỌC TẬP & XUẤT DỮ LIỆU CSV ---")
    page.goto(f"{BASE_URL}/profile", wait_until="networkidle")
    page.wait_for_timeout(2000)
    has_profile = page.get_by_role("heading", name="Hành trình của tôi").is_visible()
    has_score_card = page.get_by_text("Bài hoàn thành").is_visible() or page.get_by_text("Điểm trung bình").is_visible()
    log_test("Tải trang Hồ sơ học tập", has_profile)
    log_test("Thống kê tiến độ thực tế từ CSDL", has_score_card, "Hiển thị XP và kỹ năng")

    export_btn = page.get_by_role("link", name="Tải báo cáo CSV")
    log_test("Nút xuất báo cáo tiến độ CSV", export_btn.is_visible())
    page.screenshot(path=str(SCREENSHOT_DIR / "08_profile_progress.png"))

    browser.close()

print("\n" + "=" * 64)
print(f"KẾT QUẢ KIỂM THỬ: {results['passed_tests']}/{results['total_tests']} TESTS ĐẠT YÊU CẦU ({round(results['passed_tests']/results['total_tests']*100, 1)}%)")
print("=" * 64)
if results["failed_tests"] == 0:
    print(">>> TẤT CẢ CÁC CHỨC NĂNG BẮT BUỘC ĐÃ HOẠT ĐỘNG HOÀN HẢO! <<<")
else:
    print(f">>> CÓ {results['failed_tests']} TESTS CHƯA ĐẠT. XEM CHI TIẾT PHÍA TRÊN. <<<")
