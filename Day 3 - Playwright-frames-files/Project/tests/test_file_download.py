"""Lab 12: Download file and save to downloads folder."""

from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent


def test_file_download():
    download_path = ROOT / "downloads" / "report.txt"
    download_path.parent.mkdir(exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.set_content(
            """
            <html>
                <body>
                    <a id="download"
                       href="data:text/plain,This is report content"
                       download="report.txt">
                       Download Report
                    </a>
                </body>
            </html>
            """
        )
        with page.expect_download() as download_info:
            page.locator("#download").click()
        download = download_info.value
        download.save_as(str(download_path))
        assert download_path.exists()
        assert download_path.read_text() == "This is report content"
        browser.close()
