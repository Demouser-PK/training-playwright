# Lab 14 — New Tab

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_new_tab.py` |
| **Time** | 12 minutes |
| **Type** | Code |

> **Theory:** [Topic 4 — expect_page()](../../README.md#topic-4-multiple-tabs)

## Objective

Capture a new tab opened by a link with `context.expect_page()`.

## Steps

### 1. Run the test

```bash
pytest tests/test_new_tab.py -v
```

### 2. Discussion

Difference between `context.expect_page()` and `page.expect_popup()`?

### 3. Challenge

After opening the new tab, close it with `new_page.close()` and assert `context.pages` count returns to 1.

## Checkpoint

You can open two tabs and assert different titles on each.

**Next:** [Lab 15 — Popup](../15-Popup/README.md)
