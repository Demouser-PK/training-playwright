"""Lab 3: Validate 404 Not Found."""


def test_status_404_not_found(api_context):
    response = api_context.get("/posts/999999")
    assert response.status == 404
    assert not response.ok
