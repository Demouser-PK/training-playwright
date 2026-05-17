"""Lab 7: Schema validation (inline schema)."""

from jsonschema import validate

post_schema = {
    "type": "object",
    "required": ["userId", "id", "title", "body"],
    "properties": {
        "userId": {"type": "number"},
        "id": {"type": "number"},
        "title": {"type": "string"},
        "body": {"type": "string"},
    },
}


def test_post_schema_validation(api_context):
    response = api_context.get("/posts/1")
    assert response.status == 200
    validate(instance=response.json(), schema=post_schema)
