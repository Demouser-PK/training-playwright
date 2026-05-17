# Lab 11 — Click Navigation

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_click_navigation.py` |
| **Time** | 12 minutes |
| **Type** | Code |

> **Theory:** [Topic 3 — Wait strategies](../../README.md#topic-3-navigation-windows--waits)

## Objective

Click a link and wait for URL change with `wait_for_url`.

## Steps

### 1. Run the test

```bash
pytest tests/test_click_navigation.py -v
```

### 2. Alternative pattern

```python
with page.expect_navigation():
    page.locator("a").click()
```

## Checkpoint

Link click navigates and URL wait succeeds.

**Next:** [Lab 12 — Explicit Wait](../12-Explicit-Wait/README.md)
