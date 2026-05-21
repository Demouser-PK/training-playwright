"""Lab 2: Debug using slow motion (use headless=False + slow_mo for demos)."""

from playwright.sync_api import expect, sync_playwright


def test_debug_with_slow_motion():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, slow_mo=200)
        page = browser.new_page()
        page.goto("https://example.com")
        expect(page.locator("h1")).to_have_text("Example Domain")
        browser.close()
