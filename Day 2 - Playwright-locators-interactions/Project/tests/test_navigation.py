"""Lab 10: Navigate to URL and verify title/heading."""

from playwright.sync_api import expect, sync_playwright


def test_open_url_and_verify_title():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://example.com")
        expect(page.locator("h1")).to_have_text("Example Domain")
        assert "example.com" in page.url
        browser.close()
