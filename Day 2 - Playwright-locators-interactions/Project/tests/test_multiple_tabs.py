"""Lab 13: Multiple tabs in one browser context."""

from playwright.sync_api import expect, sync_playwright


def test_multiple_tabs():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page1 = context.new_page()
        page2 = context.new_page()
        page1.goto("https://example.com")
        page2.goto("https://www.python.org")
        expect(page1.locator("h1")).to_have_text("Example Domain")
        assert "Python" in page2.title()
        context.close()
        browser.close()
