"""Lab 11: Click link and wait for navigation."""

from playwright.sync_api import sync_playwright


def test_click_link_and_wait_for_navigation():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://example.com")
        page.locator("a").click()
        page.wait_for_url("**iana.org**")
        assert "iana.org" in page.url
        browser.close()
