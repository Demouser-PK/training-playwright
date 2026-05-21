"""Lab 5: Validate JSON array response."""


def test_json_array_validation(api_context):
    response = api_context.get("/posts")
    posts = response.json()
    assert response.status == 200
    assert isinstance(posts, list)
    assert len(posts) > 0
    first_post = posts[0]
    assert "id" in first_post
    assert "title" in first_post
    assert isinstance(first_post["id"], int)
    assert isinstance(first_post["title"], str)
