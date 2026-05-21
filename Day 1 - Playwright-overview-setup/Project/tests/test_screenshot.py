"""Lab 8: Capture screenshot after navigation."""

from pathlib import Path

from playwright.sync_api import sync_playwright

SCREENSHOT_DIR = Path(__file__).resolve().parent.parent / "screenshots"


def test_take_screenshot():
    SCREENSHOT_DIR.mkdir(exist_ok=True)
    output = SCREENSHOT_DIR / "example-homepage.png"
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://example.com")
        page.screenshot(path=str(output))
        browser.close()
    assert output.is_file()
