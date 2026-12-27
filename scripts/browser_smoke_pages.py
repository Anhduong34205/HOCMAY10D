"""Exercise the real VivaCode pages against an already running frontend/backend.

Usage: python scripts/browser_smoke_pages.py --url http://127.0.0.1:8080
Requires the existing Python Playwright installation and Chromium. This creates
one fresh anonymous learner, completes one lesson and saves one quiz attempt.
It never starts servers and does not require a configured model or code runner.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from playwright.sync_api import expect, sync_playwright


def run(url: str, screenshots: Path | None = None) -> dict:
    errors: list[str] = []
    checks: list[str] = []
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1440, "height": 1000}, accept_downloads=True)
        page = context.new_page()
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.set_default_timeout(20000)

        page.goto(url, wait_until="networkidle")
        expect(page.get_by_role("heading", level=1)).to_contain_text("Một ngày mới")
        page.get_by_role("button", name="Thay đổi giao diện sáng tối").click()
        page.get_by_role("menuitemradio", name="Tối", exact=True).click()
        expect(page.locator("html")).to_have_class("dark")
        page.reload(wait_until="networkidle")
        expect(page.locator("html")).to_have_class("dark")
        if screenshots:
            screenshots.mkdir(parents=True, exist_ok=True)
            page.screenshot(path=str(screenshots / "home-dark.png"), full_page=True)
        page.get_by_role("button", name="Thay đổi giao diện sáng tối").click()
        page.get_by_role("menuitemradio", name="Sáng", exact=True).click()
        expect(page.locator("html")).to_have_class("light")
        checks.append("Theme changes and survives reload")

        page.goto(url + "/exercises", wait_until="networkidle")
        expect(page.get_by_role("heading", level=1)).to_contain_text("Luyện tập")
        exercise_links = page.locator('main a[href^="/lab?exercise="]')
        expect(exercise_links.first).to_be_visible()
        first_exercise = exercise_links.first.get_attribute("href")
        search = page.get_by_role("textbox", name="Tìm kiếm bài tập")
        search.fill("__no_such_vivacode_exercise__")
        expect(page.get_by_text("Chưa tìm thấy bài tập phù hợp", exact=True)).to_be_visible()
        page.get_by_role("button", name="Xóa bộ lọc", exact=True).click()
        expect(search).to_have_value("")
        page.get_by_role("button", name="Dễ", exact=True).click()
        expect(page.get_by_role("button", name="Dễ", exact=True)).to_have_attribute("aria-pressed", "true")
        page.get_by_label("Sắp xếp bài tập").select_option("name")
        expect(page.locator('main a[href^="/lab?exercise="]').first).to_be_visible()
        page.get_by_role("button", name="Tất cả", exact=True).click()
        page.get_by_label("Lọc trạng thái").select_option("completed")
        expect(page.get_by_text("Chưa tìm thấy bài tập phù hợp", exact=True)).to_be_visible()
        page.get_by_role("button", name="Xóa bộ lọc", exact=True).click()
        if screenshots:
            page.screenshot(path=str(screenshots / "exercises-light.png"), full_page=True)
        checks.append("Exercise search, difficulty, status, sorting and reset work")

        page.goto(url + "/documents", wait_until="networkidle")
        expect(page.locator("article h1").first).to_be_visible()
        page.get_by_role("button", name="Đánh dấu đã đọc", exact=True).click()
        expect(page.get_by_role("button", name="Đã đọc", exact=True)).to_be_disabled()
        quiz_questions = page.locator("article fieldset")
        assert quiz_questions.count() > 0, "First lesson needs a quiz for the smoke test"
        for question in quiz_questions.all():
            question.get_by_role("radio").first.check()
        page.get_by_role("button", name="Kiểm tra đáp án", exact=True).click()
        expect(page.get_by_text("Điểm ôn tập:", exact=False)).to_be_visible()
        page.get_by_role("button", name="Làm lại", exact=True).click()
        expect(page.get_by_role("button", name="Kiểm tra đáp án", exact=True)).to_be_disabled()
        page.reload(wait_until="networkidle")
        expect(page.get_by_role("button", name="Đã đọc", exact=True)).to_be_disabled()
        checks.append("Lesson completion persists; quiz submits and resets")

        page.goto(url + "/learning-path", wait_until="networkidle")
        expect(page.get_by_role("heading", level=1)).to_contain_text("Từ những bước đầu")
        chapter = page.locator('main button[aria-controls^="chapter-"]').first
        if chapter.get_attribute("aria-expanded") != "true":
            chapter.click()
        chapter.click()
        expect(chapter).to_have_attribute("aria-expanded", "false")
        chapter.click()
        expect(chapter).to_have_attribute("aria-expanded", "true")
        expect(page.locator('main a[href^="/documents?lesson="]').first).to_be_visible()
        checks.append("Roadmap chapter expansion and lesson links work")

        page.goto(url + "/profile", wait_until="networkidle")
        expect(page.get_by_role("heading", level=1)).to_have_text("Hành trình của tôi")
        with page.expect_download() as result:
            page.get_by_role("link", name="Tải báo cáo CSV").click()
        download = result.value
        assert download.failure() is None
        assert download.suggested_filename.endswith(".csv")
        assert "submission_id" in Path(download.path()).read_text(encoding="utf-8-sig")
        checks.append("Profile displays API data and exports CSV")

        page.set_viewport_size({"width": 390, "height": 844})
        for route in ("/", "/exercises", "/documents", "/learning-path", "/profile"):
            page.goto(url + route, wait_until="networkidle")
            assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1"), "Horizontal overflow on " + route
            expect(page.locator("main")).to_be_visible()
        checks.append("Five pages fit a 390px mobile viewport")
        assert not errors, "Browser errors: " + "; ".join(errors)
        context.close()
        browser.close()
    return {"ok": True, "checks": checks, "exercise_link": first_exercise, "browser_errors": errors}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", default="http://127.0.0.1:8080")
    parser.add_argument("--screenshots", type=Path)
    args = parser.parse_args()
    print(json.dumps(run(args.url.rstrip("/"), args.screenshots), ensure_ascii=False, indent=2))
