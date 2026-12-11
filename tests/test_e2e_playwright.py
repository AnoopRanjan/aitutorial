"""Optional Playwright end-to-end browser test suite (runs when playwright is installed)."""

from __future__ import annotations

import os

import pytest

playwright = pytest.importorskip("playwright.sync_api")

BASE_URL = os.environ.get("PLAYWRIGHT_BASE_URL", "http://127.0.0.1:5000")


def test_light_theme_toggle_search_and_quiz_e2e():
    with playwright.sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        errors: list[str] = []
        page.on("pageerror", lambda err: errors.append(str(err)))

        page.goto(BASE_URL, wait_until="domcontentloaded")
        assert page.locator("html").get_attribute("data-theme") == "light"

        page.click("#theme-toggle-btn")
        assert page.locator("html").get_attribute("data-theme") == "dark"
        page.click("#theme-toggle-btn")
        assert page.locator("html").get_attribute("data-theme") == "light"

        page.fill("#global-search-input", "Bedrock")
        page.locator("#global-search-results a").first.wait_for(state="visible", timeout=5000)
        page.locator("#global-search-results a").first.click()
        page.wait_for_url("**/service/**")

        page.goto(f"{BASE_URL}/quiz", wait_until="domcontentloaded")
        first_form = page.locator("form.quiz-form").first
        first_form.locator("fieldset").nth(0).locator("input[type='radio']").nth(0).check()
        first_form.locator("fieldset").nth(1).locator("input[type='radio']").nth(1).check()
        first_form.locator("fieldset").nth(2).locator("input[type='radio']").nth(2).check()
        first_form.locator("button[type='submit']").click()
        page.locator("#quiz-result-quiz-multi-cloud-foundations").wait_for(state="visible", timeout=5000)
        assert "100" in page.locator("#quiz-result-quiz-multi-cloud-foundations").inner_text()

        assert errors == [], f"Browser console errors: {errors}"
        browser.close()
