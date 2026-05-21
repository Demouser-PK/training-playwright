"""Labs 13–15: Framework-based API tests using fixtures and PostsAPI."""

from jsonschema import validate

from api.posts_api import PostsAPI
from data.post_payloads import create_post_payload
from schemas.post_schema import post_schema


def test_get_post_by_id(api_context):
    posts_api = PostsAPI(api_context)
    response = posts_api.get_post_by_id(1)
    assert response.status == 200
    body = response.json()
    assert body["id"] == 1
    validate(instance=body, schema=post_schema)


def test_get_all_posts(api_context):
    posts_api = PostsAPI(api_context)
    response = posts_api.get_all_posts()
    assert response.status == 200
    posts = response.json()
    assert isinstance(posts, list)
    assert len(posts) > 0


def test_create_post(api_context):
    posts_api = PostsAPI(api_context)
    response = posts_api.create_post(create_post_payload)
    assert response.status == 201
    body = response.json()
    assert body["title"] == create_post_payload["title"]
    assert body["body"] == create_post_payload["body"]
    assert body["userId"] == create_post_payload["userId"]
    assert "id" in body
