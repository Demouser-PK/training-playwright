"""Lab 16: Validate file size before upload."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parent.parent


def test_file_size_validation_before_upload():
    file_path = ROOT / "test-files" / "size-test.txt"
    file_path.write_text("Small file content")
    file_size = file_path.stat().st_size
    assert file_size > 0
    assert file_size < 1024
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.set_content(
            """
            <html>
                <body>
                    <input id="upload" type="file">
                    <p id="status"></p>
                    <script>
                        document.getElementById('upload').addEventListener('change', function() {
                            document.getElementById('status').innerText = 'File accepted';
                        });
                    </script>
                </body>
            </html>
            """
        )
        page.locator("#upload").set_input_files(str(file_path.resolve()))
        expect(page.locator("#status")).to_have_text("File accepted")
        browser.close()
