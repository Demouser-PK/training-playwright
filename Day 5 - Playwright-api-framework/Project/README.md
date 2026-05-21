# Day 5 — API Framework Project (learner workspace)

All **install** and **pytest** commands run from this folder.

## Setup

Follow [Lab 00 — Setup](../Labs/00-Setup/README.md).

## Commands

```bash
cd "Day 5 - Playwright-api-framework/Project"
venv\Scripts\activate
pytest                          # full suite
pytest tests/test_posts_api.py -v
```

## Layout

| Path | Role |
|------|------|
| `tests/` | Assertions only |
| `api/` | HTTP client (`PostsAPI`) |
| `schemas/` | JSON Schema definitions |
| `data/` | Request payloads |
| `utils/` | `BASE_URL`, `API_TOKEN` |
| `conftest.py` | Session `api_context` fixture |
| `pytest.ini` | `pythonpath = .` for imports |

Theory and labs: [Day 5 README](../README.md) and [Labs index](../Labs/README.md).
