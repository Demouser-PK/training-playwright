"""Lab 3: Work with multiple iframes on one page."""

from playwright.sync_api import expect, sync_playwright


def test_multiple_iframes():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.set_content(
            """
            <html>
                <body>
                    <iframe id="user-frame" srcdoc="
                        <html><body>
                            <h2>User Frame</h2>
                            <button>User Action</button>
                        </body></html>
                    "></iframe>
                    <iframe id="admin-frame" srcdoc="
                        <html><body>
                            <h2>Admin Frame</h2>
                            <button>Admin Action</button>
                        </body></html>
                    "></iframe>
                </body>
            </html>
            """
        )
        user_frame = page.frame_locator("#user-frame")
        admin_frame = page.frame_locator("#admin-frame")
        expect(user_frame.locator("h2")).to_have_text("User Frame")
        expect(admin_frame.locator("h2")).to_have_text("Admin Frame")
        browser.close()
