"""Lab 11: Verify link text on example.com."""

from playwright.sync_api import sync_playwright


def test_verify_more_information_link():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://example.com")
        link = page.locator("a")
        assert link.inner_text() == "Learn more"
        browser.close()
