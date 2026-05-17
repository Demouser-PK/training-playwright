"""Lab 6: type() vs fill() on inputs."""

from playwright.sync_api import expect, sync_playwright


def test_type_and_fill():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.set_content(
            """
            <html>
                <body>
                    <input id="name" placeholder="Enter name">
                    <input id="email" placeholder="Enter email">
                </body>
            </html>
            """
        )
        page.locator("#name").type("Varun")
        page.locator("#email").fill("varun@example.com")
        expect(page.locator("#name")).to_have_value("Varun")
        expect(page.locator("#email")).to_have_value("varun@example.com")
        browser.close()
