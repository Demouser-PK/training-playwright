# Lab 06 — Multiple Browser Contexts

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_multiple_contexts.py` |
| **Time** | 15 minutes |
| **Type** | Code |

> Run all commands from the **`Project/`** folder.

## Objective

Simulate two independent users in one browser with two contexts.

## Steps

### 1. Run the test

```bash
pytest tests/test_multiple_contexts.py -v
```

### 2. Observe headed mode

Set `headless=False` and observe two sessions/tabs from two contexts.

### 3. Extension — prove isolation

After `goto` on `user1_page` only:

```python
user1_page.evaluate("() => localStorage.setItem('user', 'alice')")
```

On `user2_page`:

```python
result = user2_page.evaluate("() => localStorage.getItem('user')")
assert result is None
```

## Why this is useful

Proves isolation—critical for admin/user, buyer/seller, or teacher/student flows without two full browsers.

## Checkpoint

Both pages assert `Example Domain`; you understand context isolation.

**Next:** [Lab 07 — Multiple Browsers](../07-Multiple-Browsers/README.md)
