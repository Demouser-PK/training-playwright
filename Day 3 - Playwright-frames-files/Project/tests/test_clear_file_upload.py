"""Lab 11: Clear selected files from file input."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parent.parent


def test_clear_uploaded_file():
    file_path = ROOT / "test-files" / "sample.txt"
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.set_content(
            """
            <html>
                <body>
                    <input id="upload" type="file">
                    <p id="status">No file selected</p>
                    <script>
                        const input = document.getElementById('upload');
                        input.addEventListener('change', function() {
                            document.getElementById('status').innerText =
                                this.files.length === 0 ? 'No file selected' : this.files[0].name;
                        });
                    </script>
                </body>
            </html>
            """
        )
        upload = page.locator("#upload")
        upload.set_input_files(str(file_path.resolve()))
        expect(page.locator("#status")).to_have_text("sample.txt")
        upload.set_input_files([])
        expect(page.locator("#status")).to_have_text("No file selected")
        browser.close()
