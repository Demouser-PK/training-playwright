"""Lab 1: Read heading text inside an iframe."""

from playwright.sync_api import expect, sync_playwright


def test_read_text_inside_iframe():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.set_content(
            """
            <html>
                <body>
                    <h1>Main Page</h1>
                    <iframe srcdoc="
                        <html>
                            <body>
                                <h2 id='frame-heading'>Login Frame</h2>
                            </body>
                        </html>
                    "></iframe>
                </body>
            </html>
            """
        )
        frame_heading = page.frame_locator("iframe").locator("#frame-heading")
        expect(frame_heading).to_have_text("Login Frame")
        browser.close()
