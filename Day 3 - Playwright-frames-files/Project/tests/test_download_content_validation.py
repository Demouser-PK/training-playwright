"""Lab 17: Validate downloaded file content."""

from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent


def test_downloaded_file_content_validation():
    save_path = ROOT / "downloads" / "data.txt"
    save_path.parent.mkdir(exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.set_content(
            """
            <html>
                <body>
                    <a href="data:text/plain,UserId,Name\\n1,Varun"
                       download="data.txt">
                       Download CSV
                    </a>
                </body>
            </html>
            """
        )
        with page.expect_download() as download_info:
            page.get_by_text("Download CSV").click()
        download = download_info.value
        download.save_as(str(save_path))
        content = save_path.read_text()
        assert "UserId,Name" in content
        assert "Varun" in content
        browser.close()
