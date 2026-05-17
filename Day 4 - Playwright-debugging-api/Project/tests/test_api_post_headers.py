"""Lab 11: API POST with custom headers."""

from playwright.sync_api import sync_playwright


def test_api_post_with_headers():
    with sync_playwright() as p:
        request_context = p.request.new_context(
            base_url="https://jsonplaceholder.typicode.com",
            extra_http_headers={"Content-Type": "application/json"},
        )
        response = request_context.post(
            "/posts",
            data={
                "title": "Header Test",
                "body": "Testing headers",
                "userId": 2,
            },
        )
        assert response.status == 201
        body = response.json()
        assert body["title"] == "Header Test"
        request_context.dispose()
