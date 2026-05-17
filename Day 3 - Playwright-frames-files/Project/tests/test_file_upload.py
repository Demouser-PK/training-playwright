"""Lab 9: Upload a single file."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parent.parent


def test_upload_single_file():
    file_path = (ROOT / "test-files" / "sample.txt").resolve()
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.set_content(
            """
            <html>
                <body>
                    <input id="upload" type="file">
                    <p id="file-name"></p>
                    <script>
                        document.getElementById('upload').addEventListener('change', function() {
                            document.getElementById('file-name').innerText = this.files[0].name;
                        });
                    </script>
                </body>
            </html>
            """
        )
        page.locator("#upload").set_input_files(str(file_path))
        expect(page.locator("#file-name")).to_have_text("sample.txt")
        browser.close()
