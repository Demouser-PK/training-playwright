"""Lab 3: Playwright recommended locators (role, label) + expect."""

from playwright.sync_api import expect, sync_playwright


def test_recommended_locator_strategy():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.set_content(
            """
            <html>
                <body>
                    <label>Email</label>
                    <input aria-label="Email" type="email">
                    <button>Submit</button>
                </body>
            </html>
            """
        )
        page.get_by_label("Email").fill("test@example.com")
        page.get_by_role("button", name="Submit").click()
        expect(page.get_by_label("Email")).to_have_value("test@example.com")
        browser.close()
