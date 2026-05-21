# Lab 15 — API Token from Environment

| | |
|--|--|
| **Working directory** | `Project/` |
| **Artifact** | `utils/config.py` + `conftest.py` headers |
| **Time** | ~10 minutes |
| **Type** | Config |

## Steps

```powershell
$env:API_TOKEN="my-real-token"
pytest tests/test_posts_api.py -v
```

Verify `Authorization` header uses your token (inspect `conftest.py`).

## Final checklist

- [ ] All 11 tests pass
- [ ] Schema imported from `schemas/`
- [ ] No duplicate `base_url` in test files
- [ ] `api_context` fixture used in framework tests
- [ ] Can explain folder roles: `api`, `schemas`, `data`, `utils`

## Course complete

You have finished Days 1–5 of the Playwright Python training path.
