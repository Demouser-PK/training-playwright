"""Lab 12: API request with Bearer token (training dummy token)."""

from playwright.sync_api import sync_playwright


def test_api_with_bearer_token():
    token = "dummy-token-for-training"
    with sync_playwright() as p:
        request_context = p.request.new_context(
            base_url="https://jsonplaceholder.typicode.com",
            extra_http_headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json",
            },
        )
        response = request_context.get("/posts/1")
        assert response.status == 200
        body = response.json()
        assert body["id"] == 1
        request_context.dispose()
