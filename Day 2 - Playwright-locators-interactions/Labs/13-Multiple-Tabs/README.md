# Lab 13 — Multiple Tabs

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_multiple_tabs.py` |
| **Time** | 12 minutes |
| **Type** | Code |

> **Theory:** [Topic 4 — Multiple tabs](../../README.md#topic-4-multiple-tabs)

## Objective

Open two `Page` objects in one `BrowserContext` and assert different URLs.

## Steps

### 1. Run the test

```bash
pytest tests/test_multiple_tabs.py -v
```

### 2. Exercise

Print `page1.url` and `page2.url` with `pytest -s`.

## Checkpoint

Two tabs load with independent content.

**Next:** [Lab 14 — New Tab](../14-New-Tab/README.md)
