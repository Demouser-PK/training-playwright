# Lab 16 — Dialog

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_dialog.py` |
| **Time** | 12 minutes |
| **Type** | Code |

> **Theory:** [Topic 6 — JavaScript dialogs](../../README.md#topic-6-popup-handling)

## Objective

Register `page.on("dialog", ...)` before triggering alert/confirm.

## Steps

### 1. Run the test

```bash
pytest tests/test_dialog.py -v
```

### 2. Extension

Change to `confirm()` and use `dialog.dismiss()` — assert page state unchanged.

## Checkpoint

You know a dialog listener must call `accept()` or `dismiss()`.

**Next:** [Lab 17 — Avoid Flaky Tests](../17-Avoid-Flaky-Tests/README.md)
