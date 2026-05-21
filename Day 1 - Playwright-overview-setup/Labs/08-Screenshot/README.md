# Lab 08 — Screenshot

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_screenshot.py` |
| **Time** | 15 minutes |
| **Type** | Code |

> Run all commands from the **`Project/`** folder.

## Objective

Capture a screenshot to `screenshots/example-homepage.png`.

## Steps

### 1. Run the test

```bash
pytest tests/test_screenshot.py -v
```

### 2. Verify file

Open `screenshots/example-homepage.png` in an image viewer.

### 3. Extension

Add `full_page=True` in the test or a copy:

```python
page.screenshot(path="screenshots/example-full.png", full_page=True)
```

## Expected

File exists: `screenshots/example-homepage.png`

## Checkpoint

Screenshot saved under `Project/screenshots/`.

**Next:** [Lab 09 — Slow Motion](../09-Slow-Motion/README.md)
