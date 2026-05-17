"""Lab 1: Debug using headed mode (set headless=False to see browser)."""

from playwright.sync_api import expect, sync_playwright


def test_debug_with_headed_mode():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://example.com")
        expect(page.locator("h1")).to_have_text("Example Domain")
        browser.close()
