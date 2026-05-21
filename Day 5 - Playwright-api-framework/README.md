# Day 5 — API Validation + Framework Design

**Duration:** 2.5 hours  
**Audience:** Python developers who completed [Day 4](../Day%204%20-%20Playwright-debugging-api/README.md) (API basics)

---

## How to use this folder

| Location | Purpose |
|----------|---------|
| **This README** | All topic explanations (validation through framework design) |
| **[Labs/](Labs/README.md)** | Hands-on lab steps (**00–15**) |
| **`Project/`** | Framework code, tests, schemas, config |
| **`Docs/TRAINER_GUIDE.md`** | Trainer timetable and tips |

**Start here:** [Labs/00-Setup](Labs/00-Setup/README.md) → labs 01–15.

---

## Quick start

```bash
cd "Day 5 - Playwright-api-framework/Project"
python -m venv venv
venv\Scripts\activate          # Windows
pip install -r requirements.txt
playwright install
pytest
```

Labs 1–8 use the shared `api_context` fixture from `Project/conftest.py` so all tests run in one session without Playwright sync conflicts.

Optional token (Lab 15 / fixture auth header):

```powershell
$env:API_TOKEN="my-real-token"
pytest tests/test_posts_api.py -v
```

All commands assume your terminal is in **`Project/`**.

---

## Folder structure

```text
Day 5 - Playwright-api-framework/
├── README.md
├── Labs/                  # 00–15
├── Docs/
└── Project/
    ├── api/               # API client classes
    ├── data/              # Test payloads
    ├── schemas/           # JSON schemas
    ├── utils/             # Config (BASE_URL, token)
    ├── tests/             # Lab + framework tests
    ├── conftest.py        # Session fixtures
    ├── pytest.ini
    └── venv/
```

---

## Lab map

| Lab | Topic | Artifact |
|-----|--------|----------|
| [00](Labs/00-Setup/README.md) | Setup + framework overview | — |
| [01](Labs/01-Api-Get-Validation/README.md) | Basic GET validation | `tests/test_api_get_validation.py` |
| [02](Labs/02-Status-200/README.md) | Status 200 | `tests/test_status_200.py` |
| [03](Labs/03-Status-404/README.md) | Status 404 | `tests/test_status_404.py` |
| [04](Labs/04-Json-Fields/README.md) | JSON object fields | `tests/test_json_fields.py` |
| [05](Labs/05-Json-Array/README.md) | JSON array | `tests/test_json_array.py` |
| [06](Labs/06-Post-Validation/README.md) | POST validation | `tests/test_post_validation.py` |
| [07](Labs/07-Schema-Simple/README.md) | Inline schema | `tests/test_schema_validation_simple.py` |
| [08](Labs/08-Schema-File/README.md) | Schema from file | `tests/test_schema_validation_file.py` |
| [09](Labs/09-Config/README.md) | Central config | `utils/config.py` |
| [10](Labs/10-Test-Data/README.md) | Test payloads | `data/post_payloads.py` |
| [11](Labs/11-Posts-Api-Client/README.md) | API client | `api/posts_api.py` |
| [12](Labs/12-Fixtures/README.md) | Session fixtures | `conftest.py` |
| [13](Labs/13-Framework-Tests/README.md) | Framework tests | `tests/test_posts_api.py` |
| [14](Labs/14-Full-Suite/README.md) | Full pytest run | `pytest.ini` |
| [15](Labs/15-Api-Token/README.md) | Env token | `API_TOKEN` in config |

---

## Topic 1: API validation overview

### What we validate

```text
Status code, response body, JSON fields, data types,
headers, schema, errors, authentication
```

### Basic pattern

```python
response = request_context.get("/posts/1")
assert response.status == 200
body = response.json()
assert body["id"] == 1
```

---

## Topic 2: Status code validation

| Code | Meaning |
|------|---------|
| 200 | OK |
| 201 | Created |
| 204 | No Content |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 500 | Internal Server Error |

### Playwright helpers

```python
assert response.status == 200
assert response.ok          # True for 2xx
assert not response.ok      # False for 4xx/5xx
```

---

## Topic 3: JSON response validation

Check:

```text
Field exists, correct value, correct type,
array length, required keys present
```

### Object vs array

```python
body = response.json()       # object
posts = response.json()      # list
assert isinstance(posts, list)
```

---

## Topic 4: POST API validation

```python
response = request_context.post("/posts", data=payload)
assert response.status == 201
body = response.json()
assert body["title"] == payload["title"]
```

Validate echoed fields and that the server assigns `id`.

---

## Topic 5: Schema validation

JSON Schema checks structure: required fields, types, allowed values.

```python
from jsonschema import validate
validate(instance=body, schema=post_schema)
```

Schema file: `schemas/post_schema.py` — reusable across tests.

---

## Topic 6: Framework design

### Goals

Separate concerns for maintainability:

```text
tests/     → assertions only
api/       → HTTP calls (PostsAPI)
schemas/   → JSON Schema
data/      → payloads
utils/     → BASE_URL, tokens
conftest.py → fixtures
```

### Bad vs good

| Bad | Good |
|-----|------|
| All code in one file | API client class |
| Repeated base URL | `utils/config.py` |
| Inline payloads everywhere | `data/post_payloads.py` |
| New context per test | Session `api_context` fixture |

### Scalable structure

```text
tests → api → Playwright request context
      → schemas → jsonschema
      → data → payloads
      → utils → config
```

---

## References

- [API testing](https://playwright.dev/python/docs/api-testing)
- [jsonschema](https://python-jsonschema.readthedocs.io/)
