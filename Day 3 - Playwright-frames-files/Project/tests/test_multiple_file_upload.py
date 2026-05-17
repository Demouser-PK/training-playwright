"""Lab 10: Upload multiple files."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parent.parent
TEST_FILES = ROOT / "test-files"


def test_upload_multiple_files():
    file1 = TEST_FILES / "a.txt"
    file2 = TEST_FILES / "b.txt"
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.set_content(
            """
            <html>
                <body>
                    <input id="upload" type="file" multiple>
                    <p id="count"></p>
                    <script>
                        document.getElementById('upload').addEventListener('change', function() {
                            document.getElementById('count').innerText = this.files.length + ' files selected';
                        });
                    </script>
                </body>
            </html>
            """
        )
        page.locator("#upload").set_input_files([str(file1), str(file2)])
        expect(page.locator("#count")).to_have_text("2 files selected")
        browser.close()
