"""Lab 3: Capture full-page screenshot."""

from pathlib import Path

from playwright.sync_api import sync_playwright

SCREENSHOTS_DIR = Path(__file__).resolve().parent.parent / "screenshots"


def test_capture_screenshot():
    SCREENSHOTS_DIR.mkdir(exist_ok=True)
    output = SCREENSHOTS_DIR / "example-page.png"
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://example.com")
        page.screenshot(path=str(output), full_page=True)
        browser.close()
    assert output.is_file()
