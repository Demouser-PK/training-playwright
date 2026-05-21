# Lab 01 — Debug Headed Mode

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_debug_headed.py` |
| **Time** | ~12 minutes |
| **Type** | Code |

> **Theory:** [Topic 1 — Debugging tools](../../README.md#topic-1-debugging-tools)

## Objective

Run a test in headed mode and optionally with Playwright Inspector.

## Steps

### 1. Run the test

```bash
pytest tests/test_debug_headed.py -v
```

### 2. Headed demo

Set `headless=False` in the file and re-run to watch the browser.

### 3. Inspector (optional)

```powershell
$env:PWDEBUG="1"
pytest tests/test_debug_headed.py
```

## Checkpoint

You know when to use headed vs headless.

**Next:** [Lab 02 — Debug Slow Motion](../02-Debug-Slow-Motion/README.md)
