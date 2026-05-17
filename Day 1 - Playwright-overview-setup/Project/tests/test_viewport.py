"""Lab 10: Custom viewport via browser context."""

from playwright.sync_api import sync_playwright


def test_custom_viewport():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1366, "height": 768})
        page = context.new_page()
        page.goto("https://example.com")
        assert page.title() == "Example Domain"
        assert page.viewport_size == {"width": 1366, "height": 768}
        context.close()
        browser.close()
