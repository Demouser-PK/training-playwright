"""Lab 18: Secure upload via hidden input (no OS file picker)."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parent.parent


def test_secure_file_upload_pattern():
    file_path = ROOT / "test-files" / "secure-upload.txt"
    file_path.write_text("Secure upload file")
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.set_content(
            """
            <html>
                <body>
                    <input id="real-upload" type="file" style="display:none">
                    <button onclick="document.getElementById('real-upload').click()">
                        Choose File
                    </button>
                    <p id="selected-file"></p>
                    <script>
                        document.getElementById('real-upload').addEventListener('change', function() {
                            document.getElementById('selected-file').innerText = this.files[0].name;
                        });
                    </script>
                </body>
            </html>
            """
        )
        page.locator("#real-upload").set_input_files(str(file_path.resolve()))
        expect(page.locator("#selected-file")).to_have_text("secure-upload.txt")
        browser.close()
