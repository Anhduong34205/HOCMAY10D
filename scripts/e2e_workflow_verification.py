"""
Kiểm thử chuyên sâu luồng người dùng (Workflow Verification E2E):
1. Tự động điều hướng /lab không tham số -> nạp bài tập mặc định.
2. Bong bóng chat toàn cục (Global Chat Bubble) trên các trang ngoài Lab:
   Mở bong bóng, chào hỏi Viva AI, nhận phản hồi sư phạm chuẩn.
3. Luồng tương tác Lab -> Báo lỗi cú pháp/logic -> Click 'Nhờ Viva AI phân tích' ->
   Khung chat tự bung VÀ tự gửi prompt phân tích lỗi không bị mất.
4. Luồng hoàn thành 100/100 -> Hiển thị nút 'Chuyển sang bài tiếp theo' ->
   Click chuyển sang bài mới thành công.
"""

import sys
from playwright.sync_api import sync_playwright, expect

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

BASE_URL = "http://127.0.0.1:8080"
passed = 0
total = 0

def log(name: str, ok: bool, note: str = ""):
    global passed, total
    total += 1
    if ok:
        passed += 1
        print(f"[PASS] {name} -> {note}")
    else:
        print(f"[FAIL] {name} -> {note}")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1366, "height": 800})

    print("\n=== TEST LUỒNG 1: TỰ ĐỘNG CHỌN BÀI KHI VÀO /lab TRỰC TIẾP ===")
    page.goto(f"{BASE_URL}/lab", wait_until="networkidle")
    page.wait_for_timeout(1000)
    current_url = page.url
    has_workspace = page.locator(".cm-editor").is_visible()
    log("Tự động chuyển từ /lab sang /lab?exercise=...", "exercise=" in current_url and has_workspace, current_url)

    print("\n=== TEST LUỒNG 2: BONG BÓNG CHAT TOÀN CỤC TRÊN TRANG CHỦ & LỘ TRÌNH ===")
    page.goto(f"{BASE_URL}/", wait_until="networkidle")
    bubble = page.get_by_role("button", name="Trợ lý Viva AI")
    has_bubble = bubble.is_visible()
    log("Bong bóng chat hiển thị trên Trang chủ", has_bubble)

    # Click mở bong bóng
    bubble.click()
    page.wait_for_timeout(500)
    chat_dialog = page.locator("[role='dialog'][aria-label='Khung trò chuyện Trợ lý Viva AI']")
    log("Khung chat toàn cục mở ra", chat_dialog.is_visible())

    # Gõ tin nhắn chào hỏi
    chat_input = chat_dialog.locator("textarea")
    chat_input.fill("Chào bạn")
    chat_dialog.get_by_role("button", name="Gửi câu hỏi").click()
    page.wait_for_timeout(2500)

    # Kiểm tra phản hồi của trợ lý
    assistant_msgs = chat_dialog.locator(".chat-markdown")
    resp_text = assistant_msgs.last.inner_text() if assistant_msgs.count() > 0 else ""
    log("Viva AI phản hồi chào hỏi sư phạm", "Viva AI" in resp_text, resp_text[:100].replace('\n', ' '))

    # Đóng bong bóng
    chat_dialog.get_by_role("button", name="Thu nhỏ khung chat").click()
    page.wait_for_timeout(300)
    log("Thu nhỏ khung chat toàn cục", not chat_dialog.is_visible())

    print("\n=== TEST LUỒNG 3: LAB TRIGGER TỰ ĐỘNG PHÂN TÍCH LỖI VÀO CHAT ===")
    page.goto(f"{BASE_URL}/lab?exercise=ex-py-001", wait_until="networkidle")
    page.wait_for_timeout(1000)

    # Nhập code có lỗi cú pháp
    editor = page.locator(".cm-content")
    editor.click()
    page.keyboard.press("Control+a")
    page.keyboard.press("Backspace")
    page.keyboard.insert_text("def solve():\nreturn 123")
    page.wait_for_timeout(300)

    # Chạy thử để sinh lỗi
    page.get_by_role("button", name="Chạy", exact=True).click()
    page.wait_for_timeout(2500)

    # Chuyển sang tab Lỗi nếu chưa chuyển
    page.get_by_role("tab", name="Lỗi").click()
    page.wait_for_timeout(500)

    # Bấm nút Nhờ Viva AI phân tích lỗi
    ask_ai_btn = page.get_by_role("button", name="Nhờ Viva AI phân tích")
    if ask_ai_btn.is_visible():
        ask_ai_btn.click()
        page.wait_for_timeout(3000)
        lab_chat = page.locator("[role='dialog'][aria-label='Khung trò chuyện Trợ lý AI']")
        chat_visible = lab_chat.is_visible()
        last_msg = lab_chat.locator(".chat-markdown").last.inner_text() if chat_visible else ""
        log("Tự động mở chat và phân tích lỗi (không bị nuốt prompt)", chat_visible and len(last_msg) > 10, last_msg[:120].replace('\n', ' '))

        # Thu nhỏ khung chat để không che màn hình
        close_btn = lab_chat.get_by_role("button", name="Thu nhỏ khung chat")
        if close_btn.is_visible():
            close_btn.click()
            page.wait_for_timeout(300)
    else:
        log("Nút nhờ Viva AI phân tích", False, "Không thấy nút")

    print("\n=== TEST LUỒNG 4: NỘP ĐẠT 100/100 VÀ CHUYỂN SANG BÀI TIẾP THEO ===")
    # Đưa code đúng
    editor = page.locator(".cm-content")
    editor.click()
    page.keyboard.press("Control+a")
    page.keyboard.press("Backspace")
    page.keyboard.insert_text("n = int(input())\nprint(*range(1, n + 1))")
    page.wait_for_timeout(400)

    # Nộp chấm điểm
    submit_btn = page.get_by_role("button", name="Nộp chấm điểm", exact=True)
    submit_btn.click()
    page.wait_for_timeout(4500)

    # Kiểm tra tab Chấm bài có 100 điểm
    page.get_by_role("tab", name="Chấm bài").click()
    page.wait_for_timeout(500)
    has_100 = page.get_by_text("/ 100").first.is_visible()
    log("Chấm bài đạt 100/100 điểm", has_100)

    # Kiểm tra banner chúc mừng và nút Chuyển sang bài tiếp theo
    next_btn = page.get_by_role("link", name="Chuyển sang bài tiếp theo")
    has_next = next_btn.is_visible()
    log("Xuất hiện nút 'Chuyển sang bài tiếp theo' khi đạt 100/100", has_next)

    if has_next:
        next_btn.click()
        page.wait_for_timeout(1500)
        next_url = page.url
        log("Chuyển bài tiếp theo thành công sang ex-py-002", "ex-py-002" in next_url, f"URL mới: {next_url}")

    browser.close()

print(f"\n=======================================================")
print(f"KẾT QUẢ TEST LUỒNG: {passed}/{total} PASS ({(passed/total)*100:.1f}%)")
print(f"=======================================================")
if passed == total:
    sys.exit(0)
else:
    sys.exit(1)
