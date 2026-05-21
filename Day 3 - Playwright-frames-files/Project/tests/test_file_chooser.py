"""Lab 19: Handle file chooser event after button click."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parent.parent


def test_file_chooser_event():
    file_path = ROOT / "test-files" / "chooser-file.txt"
    file_path.write_text("Chooser file content")
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.set_content(
            """
            <html>
                <body>
                    <input id="upload" type="file" style="display:none">
                    <button onclick="document.getElementById('upload').click()">
                        Upload File
                    </button>
                    <p id="status"></p>
                    <script>
                        document.getElementById('upload').addEventListener('change', function() {
                            document.getElementById('status').innerText = this.files[0].name + ' uploaded';
                        });
                    </script>
                </body>
            </html>
            """
        )
        with page.expect_file_chooser() as file_chooser_info:
            page.get_by_role("button", name="Upload File").click()
        file_chooser = file_chooser_info.value
        file_chooser.set_files(str(file_path.resolve()))
        expect(page.locator("#status")).to_have_text("chooser-file.txt uploaded")
        browser.close()
