"""Lab 2: XPath selector examples."""

from playwright.sync_api import sync_playwright


def test_xpath_locator_example():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.set_content(
            """
            <html>
                <body>
                    <h1>Product List</h1>
                    <button>Buy Now</button>
                </body>
            </html>
            """
        )
        heading = page.locator("//h1")
        button = page.locator("//button[text()='Buy Now']")
        assert heading.inner_text() == "Product List"
        assert button.inner_text() == "Buy Now"
        browser.close()
