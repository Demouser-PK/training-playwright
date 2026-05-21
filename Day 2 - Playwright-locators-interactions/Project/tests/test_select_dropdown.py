"""Lab 8: Select dropdown option."""

from playwright.sync_api import expect, sync_playwright


def test_select_dropdown():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.set_content(
            """
            <html>
                <body>
                    <select id="country">
                        <option value="">Select Country</option>
                        <option value="in">India</option>
                        <option value="us">USA</option>
                        <option value="uk">UK</option>
                    </select>
                </body>
            </html>
            """
        )
        page.locator("#country").select_option("in")
        expect(page.locator("#country")).to_have_value("in")
        browser.close()
