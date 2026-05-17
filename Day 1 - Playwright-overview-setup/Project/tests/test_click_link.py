"""Lab 12: Click link and verify navigation."""

from playwright.sync_api import sync_playwright


def test_click_more_information_link():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://example.com")
        page.locator("a").click()
        assert "iana.org" in page.url
        browser.close()
