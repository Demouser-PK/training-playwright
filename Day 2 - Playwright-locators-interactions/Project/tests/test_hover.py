"""Lab 7: Hover to reveal submenu."""

from playwright.sync_api import expect, sync_playwright


def test_hover_menu():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.set_content(
            """
            <html>
                <head>
                    <style>
                        #submenu { display: none; }
                        #menu:hover #submenu { display: block; }
                    </style>
                </head>
                <body>
                    <div id="menu">
                        Products
                        <div id="submenu">Laptop</div>
                    </div>
                </body>
            </html>
            """
        )
        page.locator("#menu").hover()
        expect(page.locator("#submenu")).to_be_visible()
        expect(page.locator("#submenu")).to_have_text("Laptop")
        browser.close()
