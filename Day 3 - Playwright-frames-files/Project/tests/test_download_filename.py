"""Lab 13: Validate suggested download filename."""

from playwright.sync_api import sync_playwright


def test_validate_download_file_name():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.set_content(
            """
            <html>
                <body>
                    <a href="data:text/plain,Hello Download"
                       download="invoice-1001.txt">
                       Download Invoice
                    </a>
                </body>
            </html>
            """
        )
        with page.expect_download() as download_info:
            page.get_by_text("Download Invoice").click()
        download = download_info.value
        assert download.suggested_filename == "invoice-1001.txt"
        browser.close()
