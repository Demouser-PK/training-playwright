# Lab 08 — Select Dropdown

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_select_dropdown.py` |
| **Time** | 10 minutes |
| **Type** | Code |

> **Theory:** [Topic 2 — select_option()](../../README.md#topic-2-ui-interactions--auto-waiting)

## Objective

Select an option from a native `<select>` element.

## Steps

### 1. Run the test

```bash
pytest tests/test_select_dropdown.py -v
```

### 2. Extension

Try `select_option(label="India")` as an alternative to value `"in"`.

## Checkpoint

Selected option value is asserted correctly.

**Next:** [Lab 09 — Auto-Waiting](../09-Auto-Waiting/README.md)
