"""Lab 8: API GET request."""

from playwright.sync_api import sync_playwright


def test_api_get_request():
    with sync_playwright() as p:
        request_context = p.request.new_context(
            base_url="https://jsonplaceholder.typicode.com"
        )
        response = request_context.get("/posts/1")
        assert response.status == 200
        body = response.json()
        assert body["id"] == 1
        assert body["userId"] == 1
        assert "title" in body
        request_context.dispose()
