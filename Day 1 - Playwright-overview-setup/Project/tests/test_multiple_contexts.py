"""Lab 6: Multiple browser contexts — simulate two users."""

from playwright.sync_api import sync_playwright


def test_multiple_browser_contexts():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        user1_context = browser.new_context()
        user2_context = browser.new_context()
        user1_page = user1_context.new_page()
        user2_page = user2_context.new_page()
        user1_page.goto("https://example.com")
        user2_page.goto("https://example.com")
        assert user1_page.title() == "Example Domain"
        assert user2_page.title() == "Example Domain"
        user1_context.close()
        user2_context.close()
        browser.close()
