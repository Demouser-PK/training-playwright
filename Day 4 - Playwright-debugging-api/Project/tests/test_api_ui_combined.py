"""Lab 14: Combine API validation with UI test."""

from playwright.sync_api import expect, sync_playwright


def test_api_and_ui_combined():
    with sync_playwright() as p:
        request_context = p.request.new_context(
            base_url="https://jsonplaceholder.typicode.com"
        )
        api_response = request_context.get("/posts/1")
        assert api_response.status == 200
        api_body = api_response.json()
        assert api_body["id"] == 1

        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://example.com")
        expect(page.locator("h1")).to_have_text("Example Domain")
        browser.close()
        request_context.dispose()
