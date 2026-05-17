"""Lab 6: Record trace manually."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

TRACES_DIR = Path(__file__).resolve().parent.parent / "traces"


def test_record_trace_manually():
    TRACES_DIR.mkdir(exist_ok=True)
    trace_path = TRACES_DIR / "example-trace.zip"
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        context.tracing.start(screenshots=True, snapshots=True, sources=True)
        page = context.new_page()
        page.goto("https://example.com")
        expect(page.locator("h1")).to_have_text("Example Domain")
        context.tracing.stop(path=str(trace_path))
        context.close()
        browser.close()
    assert trace_path.is_file()
