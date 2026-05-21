# Lab 08 — API GET Single

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_api_get.py` |
| **Time** | ~10 minutes |
| **Type** | Code |

> **Theory:** [Topic 5–6 — API basics & GET](../../README.md#topic-6-get-requests)

Requires network access to jsonplaceholder.typicode.com.

## Steps

```bash
pytest tests/test_api_get.py -v
```

**Extension:** Assert `response.headers["content-type"]` contains `json`.

## Checkpoint

GET with `base_url` + path returns 200 and JSON body.

**Next:** [Lab 09 — API GET List](../09-Api-Get-List/README.md)
