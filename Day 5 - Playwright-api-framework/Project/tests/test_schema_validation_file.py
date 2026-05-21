"""Lab 8: Schema validation from schemas/post_schema.py."""

from jsonschema import validate

from schemas.post_schema import post_schema


def test_schema_validation_from_file(api_context):
    response = api_context.get("/posts/1")
    assert response.status == 200
    validate(instance=response.json(), schema=post_schema)
