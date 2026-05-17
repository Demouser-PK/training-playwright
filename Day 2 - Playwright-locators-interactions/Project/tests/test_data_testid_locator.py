"""Lab 4: Stable locator using data-testid."""

from playwright.sync_api import expect, sync_playwright


def test_data_testid_locator():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.set_content(
            """
            <html>
                <body>
                    <button data-testid="save-button">Save</button>
                </body>
            </html>
            """
        )
        save_button = page.get_by_test_id("save-button")
        expect(save_button).to_have_text("Save")
        browser.close()
