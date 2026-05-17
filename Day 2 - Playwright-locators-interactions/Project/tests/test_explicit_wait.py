"""Lab 12: Explicit wait for element visibility."""

from playwright.sync_api import expect, sync_playwright


def test_explicit_wait_for_element():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.set_content(
            """
            <html>
                <body>
                    <p id="message" style="display:none">Data Loaded Successfully</p>
                    <script>
                        setTimeout(() => {
                            document.getElementById('message').style.display = 'block';
                        }, 2000);
                    </script>
                </body>
            </html>
            """
        )
        page.locator("#message").wait_for(state="visible")
        expect(page.locator("#message")).to_have_text("Data Loaded Successfully")
        browser.close()
