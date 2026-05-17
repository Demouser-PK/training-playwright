"""Lab 7: Run the same test on Chromium, Firefox, and WebKit."""

from playwright.sync_api import sync_playwright


def test_run_on_multiple_browsers():
    with sync_playwright() as p:
        browser_types = [p.chromium, p.firefox, p.webkit]
        for browser_type in browser_types:
            browser = browser_type.launch(headless=True)
            page = browser.new_page()
            page.goto("https://example.com")
            assert page.title() == "Example Domain"
            browser.close()
