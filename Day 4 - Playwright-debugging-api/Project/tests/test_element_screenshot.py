"""Lab 4: Screenshot a single element."""

from pathlib import Path

from playwright.sync_api import sync_playwright

SCREENSHOTS_DIR = Path(__file__).resolve().parent.parent / "screenshots"


def test_element_screenshot():
    SCREENSHOTS_DIR.mkdir(exist_ok=True)
    output = SCREENSHOTS_DIR / "heading.png"
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://example.com")
        page.locator("h1").screenshot(path=str(output))
        browser.close()
    assert output.is_file()
