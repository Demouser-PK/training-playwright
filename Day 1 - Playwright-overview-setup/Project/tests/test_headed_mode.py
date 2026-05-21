"""Lab 3: Launch browser in headed (visible) mode."""

from playwright.sync_api import sync_playwright


def test_open_browser_in_headed_mode():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://example.com")
        assert "Example" in page.title()
        browser.close()
