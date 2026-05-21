"""Lab 9: API GET list request."""

from playwright.sync_api import sync_playwright


def test_api_get_list_request():
    with sync_playwright() as p:
        request_context = p.request.new_context(
            base_url="https://jsonplaceholder.typicode.com"
        )
        response = request_context.get("/posts")
        assert response.status == 200
        posts = response.json()
        assert len(posts) > 0
        assert posts[0]["id"] == 1
        request_context.dispose()
