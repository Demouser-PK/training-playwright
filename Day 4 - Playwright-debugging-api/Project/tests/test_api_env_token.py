"""Lab 13: Read Bearer token from environment variable."""

import os

import pytest
from playwright.sync_api import sync_playwright


@pytest.mark.skipif(not os.getenv("API_TOKEN"), reason="Set API_TOKEN to run this lab")
def test_api_token_from_environment_variable():
    token = os.getenv("API_TOKEN")
    with sync_playwright() as p:
        request_context = p.request.new_context(
            base_url="https://jsonplaceholder.typicode.com",
            extra_http_headers={"Authorization": f"Bearer {token}"},
        )
        response = request_context.get("/posts/1")
        assert response.status == 200
        request_context.dispose()
