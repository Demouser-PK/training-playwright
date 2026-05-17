"""Lab 2: Validate 200 OK."""


def test_status_200_ok(api_context):
    response = api_context.get("/posts/1")
    assert response.status == 200
    assert response.ok
