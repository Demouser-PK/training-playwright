"""Lab 5: Click button with expect assertion."""

from playwright.sync_api import expect, sync_playwright


def test_click_button():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.set_content(
            """
            <html>
                <body>
                    <button onclick="document.getElementById('msg').innerText='Button clicked'">
                        Click Me
                    </button>
                    <p id="msg"></p>
                </body>
            </html>
            """
        )
        page.get_by_role("button", name="Click Me").click()
        expect(page.locator("#msg")).to_have_text("Button clicked")
        browser.close()
