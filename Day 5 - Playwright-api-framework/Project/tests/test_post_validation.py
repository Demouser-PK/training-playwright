"""Lab 6: Validate POST response."""


def test_post_api_validation(api_context):
    payload = {
        "title": "Playwright API",
        "body": "API validation using Python",
        "userId": 10,
    }
    response = api_context.post("/posts", data=payload)
    assert response.status == 201
    body = response.json()
    assert body["title"] == payload["title"]
    assert body["body"] == payload["body"]
    assert body["userId"] == payload["userId"]
    assert "id" in body
