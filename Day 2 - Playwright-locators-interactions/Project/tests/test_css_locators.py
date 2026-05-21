"""Lab 1: CSS selector examples."""

from playwright.sync_api import sync_playwright


def test_css_locator_example():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.set_content(
            """
            <html>
                <body>
                    <h1 id="main-heading">Welcome to Playwright</h1>
                    <button class="login-btn">Login</button>
                </body>
            </html>
            """
        )
        heading = page.locator("#main-heading")
        button = page.locator(".login-btn")
        assert heading.inner_text() == "Welcome to Playwright"
        assert button.inner_text() == "Login"
        browser.close()
