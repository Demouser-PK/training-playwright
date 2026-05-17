"""Lab 15: Popup handling with page.expect_popup()."""

from playwright.sync_api import expect, sync_playwright


def test_popup_handling():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.set_content(
            """
            <html>
                <body>
                    <button onclick="window.open('https://example.com', '_blank')">
                        Open Popup
                    </button>
                </body>
            </html>
            """
        )
        with page.expect_popup() as popup_info:
            page.get_by_role("button", name="Open Popup").click()
        popup = popup_info.value
        popup.wait_for_load_state()
        expect(popup.locator("h1")).to_have_text("Example Domain")
        browser.close()
