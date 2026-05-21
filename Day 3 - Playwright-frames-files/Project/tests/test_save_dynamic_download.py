"""Lab 14: Save download using suggested filename."""

from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent


def test_save_download_with_dynamic_name():
    download_dir = ROOT / "downloads"
    download_dir.mkdir(exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.set_content(
            """
            <html>
                <body>
                    <a href="data:text/plain,Invoice Data"
                       download="invoice-2026.txt">
                       Export Invoice
                    </a>
                </body>
            </html>
            """
        )
        with page.expect_download() as download_info:
            page.get_by_text("Export Invoice").click()
        download = download_info.value
        save_path = download_dir / download.suggested_filename
        download.save_as(str(save_path))
        assert save_path.exists()
        assert save_path.read_text() == "Invoice Data"
        browser.close()
