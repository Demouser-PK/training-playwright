"""Lab 4: Validate JSON fields."""


def test_json_field_validation(api_context):
    response = api_context.get("/posts/1")
    body = response.json()
    assert "userId" in body
    assert "id" in body
    assert "title" in body
    assert "body" in body
    assert body["id"] == 1
    assert isinstance(body["title"], str)
