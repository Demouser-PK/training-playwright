# Lab 05 — Click Action

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_click_action.py` |
| **Time** | 10 minutes |
| **Type** | Code |

> **Theory:** [Topic 2 — UI interactions](../../README.md#topic-2-ui-interactions--auto-waiting)

## Objective

Click a button and assert updated text with `expect()`.

## Steps

### 1. Run the test

```bash
pytest tests/test_click_action.py -v
```

Observe `expect(...).to_have_text()` retrying until the message updates.

### 2. Headed demo (optional)

Temporarily set `headless=False` to watch the click.

## Checkpoint

Click assertion passes without manual sleep.

**Next:** [Lab 06 — Type vs Fill](../06-Type-Fill/README.md)
