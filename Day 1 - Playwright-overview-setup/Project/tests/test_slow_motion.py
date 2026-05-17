"""Lab 9: Slow motion demo for training (headed recommended)."""

from playwright.sync_api import sync_playwright


def test_slow_motion_demo():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, slow_mo=500)
        page = browser.new_page()
        page.goto("https://example.com")
        assert page.locator("h1").inner_text() == "Example Domain"
        browser.close()
