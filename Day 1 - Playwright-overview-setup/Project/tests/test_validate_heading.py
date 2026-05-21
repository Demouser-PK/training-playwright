"""Lab 4: Validate page heading with a locator."""

from playwright.sync_api import sync_playwright


def test_validate_heading():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://example.com")
        heading = page.locator("h1")
        assert heading.inner_text() == "Example Domain"
        browser.close()
