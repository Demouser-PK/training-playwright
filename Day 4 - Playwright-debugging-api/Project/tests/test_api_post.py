"""Lab 10: API POST request."""

from playwright.sync_api import sync_playwright


def test_api_post_request():
    with sync_playwright() as p:
        request_context = p.request.new_context(
            base_url="https://jsonplaceholder.typicode.com"
        )
        response = request_context.post(
            "/posts",
            data={
                "title": "Playwright Python",
                "body": "API testing using Playwright",
                "userId": 1,
            },
        )
        assert response.status == 201
        body = response.json()
        assert body["title"] == "Playwright Python"
        assert body["body"] == "API testing using Playwright"
        assert body["userId"] == 1
        request_context.dispose()
