"""Lab 1: Basic API GET validation."""


def test_get_post_validation(api_context):
    response = api_context.get("/posts/1")
    assert response.status == 200
    body = response.json()
    assert body["id"] == 1
    assert body["userId"] == 1
    assert isinstance(body["title"], str)
    assert isinstance(body["body"], str)
