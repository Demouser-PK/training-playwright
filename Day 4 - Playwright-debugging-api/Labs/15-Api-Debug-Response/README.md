# Lab 15 — Debug API Response

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_api_debug_response.py` |
| **Time** | ~10 minutes |
| **Type** | Code |

> **Theory:** [Topic 9](../../README.md#topic-9-combined-api--ui--response-debug)

## Steps

```bash
pytest tests/test_api_debug_response.py -v -s
```

See printed status and body in the terminal.

### Final suite

```bash
pytest tests/ -v
```

Expect: **14 passed**, **1 xfailed** (Lab 7), **0–1 skipped** (Lab 13 without token).

## Day 4 completion checklist

- [ ] Screenshot + trace zip created
- [ ] Opened trace in Trace Viewer
- [ ] GET + POST against JSONPlaceholder
- [ ] Bearer header on request context
- [ ] Combined API + UI test passes
