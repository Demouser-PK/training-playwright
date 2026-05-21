# Lab 12 — Explicit Wait

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_explicit_wait.py` |
| **Time** | 12 minutes |
| **Type** | Code |

> **Theory:** [Topic 5 — Explicit waits](../../README.md#topic-5-explicit-waits)

## Objective

Use `locator.wait_for(state=...)` for delayed elements.

## Steps

### 1. Run the test

```bash
pytest tests/test_explicit_wait.py -v
```

Compare with Lab 09: both wait for delayed UI — Lab 12 uses explicit `wait_for()`, Lab 09 relies on action/assertion auto-wait.

### 2. Exercise A

Change `state="visible"` to wait for `hidden` on a disappearing loader (add a loader `<div id="loader">` in HTML).

### 3. Exercise B

Remove `wait_for()` and keep only `expect(...).to_have_text()`. Does the test still pass? Discuss.

## Checkpoint

Name two APIs you would use after a form submit that redirects to a dashboard.

**Next:** [Lab 13 — Multiple Tabs](../13-Multiple-Tabs/README.md)
