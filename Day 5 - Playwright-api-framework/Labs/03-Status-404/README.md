# Lab 03 — Status 404

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_status_404.py` |
| **Time** | ~10 minutes |
| **Type** | Code |

> **Theory:** [Topic 2](../../README.md#topic-2-status-code-validation)

## Steps

```bash
pytest tests/test_status_404.py -v
```

JSONPlaceholder returns **404** for `/posts/999999`. Read the test docstring if behavior changes.

**Extension:** Spike test with [httpbin.org/status/404](https://httpbin.org/status/404) for guaranteed status codes.

## Checkpoint

You assert negative paths with `response.ok` / status code.

**Next:** [Lab 04 — JSON Fields](../04-Json-Fields/README.md)
