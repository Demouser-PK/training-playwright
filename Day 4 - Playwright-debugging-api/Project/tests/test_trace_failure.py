"""Lab 7: Generate trace on intentional failure (xfail so full suite passes)."""

from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
TRACES_DIR = ROOT / "traces"


@pytest.mark.xfail(reason="Intentional failure to demo Trace Viewer")
def test_trace_for_failed_test():
    TRACES_DIR.mkdir(exist_ok=True)
    trace_path = TRACES_DIR / "failure-trace.zip"
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        context.tracing.start(screenshots=True, snapshots=True, sources=True)
        page = context.new_page()
        page.goto("https://example.com")
        try:
            assert page.locator("h1").inner_text() == "Wrong Heading"
        finally:
            context.tracing.stop(path=str(trace_path))
            context.close()
            browser.close()
    assert trace_path.is_file()
