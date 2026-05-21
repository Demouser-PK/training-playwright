"""Lab 5: Capture alert message before accepting."""

from playwright.sync_api import sync_playwright


def test_read_alert_message():
    alert_messages = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.set_content(
            """
            <html>
                <body>
                    <button onclick="alert('Invalid username')">Login</button>
                </body>
            </html>
            """
        )

        def handle_dialog(dialog):
            alert_messages.append(dialog.message)
            dialog.accept()

        page.on("dialog", handle_dialog)
        page.get_by_role("button", name="Login").click()
        assert alert_messages[0] == "Invalid username"
        browser.close()
