# Lab 11 — Link Validation

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_link_validation.py` |
| **Time** | 15 minutes |
| **Type** | Code |

> Run all commands from the **`Project/`** folder.

## Objective

Verify link text on example.com (currently **Learn more**).

## Steps

### 1. Run the test

```bash
pytest tests/test_link_validation.py -v
```

### 2. Refactor

```python
link = page.get_by_role("link", name="Learn more")
assert link.is_visible()
```

### 3. If the test fails

Inspect the live page—example.com copy may change. Update the assertion to match.

## Checkpoint

Link assertion passes.

**Next:** [Lab 12 — Click Navigation](../12-Click-Navigation/README.md)
