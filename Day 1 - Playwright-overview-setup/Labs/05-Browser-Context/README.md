# Lab 05 — Browser Context

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_browser_context.py` |
| **Time** | 15 minutes |
| **Type** | Code |

> Run all commands from the **`Project/`** folder.

## Objective

Use explicit `new_context()` instead of `browser.new_page()` alone.

## Steps

### 1. Run the test

```bash
pytest tests/test_browser_context.py -v
```

### 2. Run in headed mode once

Set `headless=False` in the test file and watch the window.

### 3. Answer

What happens if you skip `context.close()` but call `browser.close()`?

## Explanation

```python
browser = p.chromium.launch()      # launches browser
context = browser.new_context()    # isolated session
page = context.new_page()          # tab in that session
```

## Checkpoint

Test passes; you can name the three layers.

**Next:** [Lab 06 — Multiple Contexts](../06-Multiple-Contexts/README.md)
