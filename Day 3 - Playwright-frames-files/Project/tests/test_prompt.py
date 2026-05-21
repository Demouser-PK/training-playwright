"""Lab 8: Enter value in prompt dialog."""

from playwright.sync_api import expect, sync_playwright


def test_prompt_dialog():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.set_content(
            """
            <html>
                <body>
                    <button onclick="
                        let name = prompt('Enter your name');
                        document.getElementById('result').innerText = name;
                    ">Enter Name</button>
                    <p id="result"></p>
                </body>
            </html>
            """
        )
        page.on("dialog", lambda dialog: dialog.accept("Varun"))
        page.get_by_role("button", name="Enter Name").click()
        expect(page.locator("#result")).to_have_text("Varun")
        browser.close()
