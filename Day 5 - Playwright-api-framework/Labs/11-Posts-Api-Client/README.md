# Lab 11 — Posts API Client

| | |
|--|--|
| **Working directory** | `Project/` |
| **Artifact** | `api/posts_api.py` |
| **Time** | ~10 minutes |
| **Type** | Walkthrough |

## Steps

### 1. Open `api/posts_api.py`

Review `PostsAPI`: `get_post_by_id`, `get_all_posts`, `create_post`.

### 2. Discussion

How does this class hide URL paths from test assertions?

## Exercise (stretch)

Add `update_post(post_id, payload)` for PUT and a new test.

## Checkpoint

HTTP verbs live in `api/`, tests stay thin.

**Next:** [Lab 12 — Fixtures](../12-Fixtures/README.md)
