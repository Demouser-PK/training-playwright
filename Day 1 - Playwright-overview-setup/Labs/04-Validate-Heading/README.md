# Lab 04 — Validate Heading (Locators)

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_validate_heading.py` |
| **Time** | 20 minutes |
| **Type** | Code |

> Run all commands from the **`Project/`** folder.

## Objective

Use a locator to validate visible page content.

## Steps

### 1. Run the test

```bash
pytest tests/test_validate_heading.py -v
```

### 2. Refactor challenge

Rewrite using `get_by_role`:

```python
heading = page.get_by_role("heading", level=1)
assert heading.inner_text() == "Example Domain"
```

### 3. Negative test (optional)

Assert wrong text on purpose and read Playwright’s error message.

## Reference implementation

```python
from playwright.sync_api import sync_playwright


def test_validate_heading():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://example.com")
        heading = page.locator("h1")
        assert heading.inner_text() == "Example Domain"
        browser.close()
```

## Checkpoint

Heading text assertion passes in headless mode.

**Next:** [Lab 05 — Browser Context](../05-Browser-Context/README.md)
