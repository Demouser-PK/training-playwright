"""Lab 2: Fill form and submit inside an iframe."""

from playwright.sync_api import expect, sync_playwright


def test_fill_form_inside_iframe():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.set_content(
            """
            <html>
                <body>
                    <h1>Main Application</h1>
                    <iframe srcdoc="
                        <html>
                            <body>
                                <label>Username</label>
                                <input id='username' type='text'>
                                <label>Password</label>
                                <input id='password' type='password'>
                                <button onclick=&quot;document.getElementById('msg').innerText='Login Submitted'&quot;>
                                    Login
                                </button>
                                <p id='msg'></p>
                            </body>
                        </html>
                    "></iframe>
                </body>
            </html>
            """
        )
        frame = page.frame_locator("iframe")
        frame.locator("#username").fill("admin")
        frame.locator("#password").fill("password123")
        frame.get_by_role("button", name="Login").click()
        expect(frame.locator("#msg")).to_have_text("Login Submitted")
        browser.close()
