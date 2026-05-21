"""Lab 5: Record video on browser context."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

VIDEOS_DIR = Path(__file__).resolve().parent.parent / "videos"


def test_record_video():
    VIDEOS_DIR.mkdir(exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(record_video_dir=str(VIDEOS_DIR))
        page = context.new_page()
        page.goto("https://example.com")
        expect(page.locator("h1")).to_have_text("Example Domain")
        page.close()
        context.close()
        browser.close()
    video_files = list(VIDEOS_DIR.glob("*.webm"))
    assert len(video_files) >= 1, "Expected a .webm file in videos/ after context.close()"
