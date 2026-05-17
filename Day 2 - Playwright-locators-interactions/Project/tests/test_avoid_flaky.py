"""Lab 17: Avoid flaky tests — use expect instead of sleep."""

from playwright.sync_api import expect, sync_playwright


def test_avoid_flaky_test():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.set_content(
            """
            <html>
                <body>
                    <button onclick="loadData()">Load</button>
                    <p id="result"></p>
                    <script>
                        function loadData() {
                            setTimeout(() => {
                                document.getElementById('result').innerText = 'Success';
                            }, 2000);
                        }
                    </script>
                </body>
            </html>
            """
        )
        page.get_by_role("button", name="Load").click()
        expect(page.locator("#result")).to_have_text("Success")
        browser.close()
