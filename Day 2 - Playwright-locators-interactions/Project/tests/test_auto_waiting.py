"""Lab 9: Auto-waiting — button appears after delay."""

from playwright.sync_api import expect, sync_playwright


def test_auto_waiting_button_visible_later():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.set_content(
            """
            <html>
                <body>
                    <button id="loadBtn" style="display:none"
                        onclick="document.getElementById('msg').innerText='Loaded'">
                        Load Data
                    </button>
                    <p id="msg"></p>
                    <script>
                        setTimeout(() => {
                            document.getElementById('loadBtn').style.display = 'block';
                        }, 2000);
                    </script>
                </body>
            </html>
            """
        )
        page.locator("#loadBtn").click()
        expect(page.locator("#msg")).to_have_text("Loaded")
        browser.close()
