# Lab 01 — API GET Validation

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_api_get_validation.py` |
| **Time** | ~12 minutes |
| **Type** | Code |

> **Theory:** [Topic 1](../../README.md#topic-1-api-validation-overview)

## Steps

```bash
pytest tests/test_api_get_validation.py -v
```

Uses the `api_context` fixture from `conftest.py`.

**Extension:** Add assertion that `body["title"]` is a non-empty string.

## Checkpoint

You validate status, types, and key fields in one test.

**Next:** [Lab 02 — Status 200](../02-Status-200/README.md)
