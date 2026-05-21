"""Session-scoped Playwright API fixtures (Labs 12–15)."""

import pytest
from playwright.sync_api import sync_playwright

from utils.config import API_TOKEN, BASE_URL


@pytest.fixture(scope="session")
def playwright_instance():
    with sync_playwright() as p:
        yield p


@pytest.fixture(scope="session")
def api_context(playwright_instance):
    request_context = playwright_instance.request.new_context(
        base_url=BASE_URL,
        extra_http_headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {API_TOKEN}",
        },
    )
    yield request_context
    request_context.dispose()
