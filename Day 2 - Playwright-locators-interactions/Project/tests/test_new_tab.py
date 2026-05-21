"""Lab 14: Handle new tab opened by link (context.expect_page)."""

from playwright.sync_api import expect, sync_playwright


def test_handle_new_tab():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()
        page.set_content(
            """
            <html>
                <body>
                    <a href="https://example.com" target="_blank">Open Example</a>
                </body>
            </html>
            """
        )
        with context.expect_page() as new_page_info:
            page.get_by_text("Open Example").click()
        new_page = new_page_info.value
        new_page.wait_for_load_state()
        expect(new_page.locator("h1")).to_have_text("Example Domain")
        context.close()
        browser.close()
