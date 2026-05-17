"""Lab 4: Accept a JavaScript alert."""

from playwright.sync_api import sync_playwright


def test_handle_alert():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.set_content(
            """
            <html>
                <body>
                    <button onclick="alert('Data saved successfully')">Show Alert</button>
                </body>
            </html>
            """
        )
        page.on("dialog", lambda dialog: dialog.accept())
        page.get_by_role("button", name="Show Alert").click()
        browser.close()
