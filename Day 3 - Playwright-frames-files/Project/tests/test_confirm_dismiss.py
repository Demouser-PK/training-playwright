"""Lab 7: Dismiss confirm dialog."""

from playwright.sync_api import expect, sync_playwright


def test_confirm_dismiss():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.set_content(
            """
            <html>
                <body>
                    <button onclick="
                        if(confirm('Are you sure?')) {
                            document.getElementById('result').innerText='Deleted';
                        } else {
                            document.getElementById('result').innerText='Cancelled';
                        }
                    ">Delete</button>
                    <p id="result"></p>
                </body>
            </html>
            """
        )
        page.on("dialog", lambda dialog: dialog.dismiss())
        page.get_by_role("button", name="Delete").click()
        expect(page.locator("#result")).to_have_text("Cancelled")
        browser.close()
