"""Lab 16: JavaScript alert dialog handling."""

from playwright.sync_api import expect, sync_playwright


def test_alert_dialog():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.set_content(
            """
            <html>
                <body>
                    <button onclick="alert('Hello from alert')">Show Alert</button>
                    <p id="status">Waiting</p>
                </body>
            </html>
            """
        )
        page.on("dialog", lambda dialog: dialog.accept())
        page.get_by_role("button", name="Show Alert").click()
        expect(page.locator("#status")).to_have_text("Waiting")
        browser.close()
