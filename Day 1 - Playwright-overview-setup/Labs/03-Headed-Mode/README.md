# Lab 03 — Headed Mode

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_headed_mode.py` |
| **Time** | 15 minutes |
| **Type** | Code |

> Run all commands from the **`Project/`** folder.

## Objective

See the browser window while the test runs (`headless=False`).

## Steps

### 1. Run headed test

Set `headless=False` in `tests/test_headed_mode.py`, then:

```bash
pytest tests/test_headed_mode.py -v
```

Watch the Chromium window open and close.

### 2. Compare with headless

Run Lab 02 again with `headless=True`. Note there is no visible window.

### 3. Exercise (optional)

Add before `browser.close()`:

```python
page.wait_for_timeout(2000)  # training only — avoid in production
```

Discuss: why is `wait_for_timeout` discouraged? (Flaky, not event-based.)

## Reference code

```python
from playwright.sync_api import sync_playwright


def test_open_browser_in_headed_mode():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://example.com")
        assert "Example" in page.title()
        browser.close()
```

## Checkpoint

You observed a visible browser and the test passed.

**Next:** [Lab 04 — Validate Heading](../04-Validate-Heading/README.md)
