# Lab 02 — First Playwright Script

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_first_script.py` |
| **Time** | 20 minutes |
| **Type** | Code |

> Run all commands from the **`Project/`** folder.

## Objective

Launch Chromium, open https://example.com, validate the page title.

## Steps

### 1. Ensure browsers are installed

```bash
playwright install chromium
```

### 2. Run the test

```bash
pytest tests/test_first_script.py -v
```

**Expected:** `1 passed`

### 3. Trace the architecture

In your notebook, list which lines touch: API, Browser, Page (see [Topic 5](../../README.md#topic-5-first-playwright-script)).

### 4. Modify (guided)

Keep example.com and assert the URL:

```python
assert "example.com" in page.url
```

### 5. Break and fix

Comment out `browser.close()` and run twice. Discuss resource leaks. Restore `close()`.

## Starter template

```python
from playwright.sync_api import sync_playwright


def test_open_example_website():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://example.com")
        assert page.title() == "Example Domain"
        browser.close()
```

## Checkpoint

Title assertion passes in headless Chromium.

**Next:** [Lab 03 — Headed Mode](../03-Headed-Mode/README.md)
