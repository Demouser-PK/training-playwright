# Lab 10 — Navigation

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_navigation.py` |
| **Time** | 10 minutes |
| **Type** | Code |

> **Theory:** [Topic 3 — Navigation](../../README.md#topic-3-navigation-windows--waits)

## Objective

Navigate with `goto()` and validate page content.

## Steps

### 1. Run the test

```bash
pytest tests/test_navigation.py -v
```

### 2. Extension

Use `expect(page).to_have_title(...)` instead of only checking `h1`.

## Checkpoint

Navigation to example.com succeeds with content assertion.

**Next:** [Lab 11 — Click Navigation](../11-Click-Navigation/README.md)
