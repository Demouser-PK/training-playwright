"""Lab 2: First Playwright script — launch browser and assert title."""

from playwright.sync_api import sync_playwright


def test_open_example_website():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://example.com")
        assert page.title() == "Example Domain"
        browser.close()
