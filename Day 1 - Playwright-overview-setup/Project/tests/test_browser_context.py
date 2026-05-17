"""Lab 5: Browser context — isolated session."""

from playwright.sync_api import sync_playwright


def test_browser_context():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()
        page.goto("https://example.com")
        assert page.title() == "Example Domain"
        context.close()
        browser.close()
