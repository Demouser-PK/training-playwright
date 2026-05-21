# Lab 07 — Multiple Browser Engines

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_multiple_browsers.py` |
| **Time** | 20 minutes |
| **Type** | Code |

> Run all commands from the **`Project/`** folder.

## Objective

Run the same assertion on Chromium, Firefox, and WebKit.

## Prerequisites

```bash
playwright install
```

## Steps

### 1. Read the test

Notice the loop over `p.chromium`, `p.firefox`, and `p.webkit`.

### 2. Run the test

```bash
pytest tests/test_multiple_browsers.py -v
```

**Expected:** `1 passed` (one test, three browsers).

### 3. Experiment

Break the assertion temporarily and observe which engine fails first.

### 4. Debug output

```bash
pytest tests/test_multiple_browsers.py -v -s
```

Add `print(browser_type.name)` inside the loop.

## Challenge (stretch)

Parametrized pytest version:

```python
import pytest
from playwright.sync_api import sync_playwright

@pytest.mark.parametrize("engine", ["chromium", "firefox", "webkit"])
def test_example_on_engine(engine):
    with sync_playwright() as p:
        browser = getattr(p, engine).launch(headless=True)
        ...
```

## Checkpoint

All three engines open example.com and assert title `Example Domain`.

**Next:** [Lab 08 — Screenshot](../08-Screenshot/README.md)
