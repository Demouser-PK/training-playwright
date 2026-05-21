# Lab 03 — Recommended Locators

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_recommended_locators.py` |
| **Time** | 12 minutes |
| **Type** | Code |

> **Theory:** [Topic 1 — Recommended locators](../../README.md#topic-1-selectors--locator-strategy)

## Objective

Use `get_by_role`, `get_by_label`, and `expect()` for resilient tests.

## Steps

### 1. Run the test

```bash
pytest tests/test_recommended_locators.py -v
```

### 2. Extension

Add `get_by_placeholder` for a second field.

## Checkpoint

Role- and label-based locators pass with `expect()` assertions.

**Next:** [Lab 04 — data-testid](../04-Data-Testid/README.md)
