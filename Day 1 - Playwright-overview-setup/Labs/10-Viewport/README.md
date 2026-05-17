# Lab 10 — Viewport Configuration

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_viewport.py` |
| **Time** | 20 minutes |
| **Type** | Code |

> Run all commands from the **`Project/`** folder.

## Objective

Open the site with viewport 1366×768 via `browser.new_context(viewport=...)`.

## Steps

### 1. Run the test

```bash
pytest tests/test_viewport.py -v
```

### 2. Inspect viewport

Add temporarily:

```python
print(page.viewport_size)
```

Run with `pytest -s`.

### 3. Extension — mobile

```python
context = browser.new_context(viewport={"width": 375, "height": 667})
```

Compare with Lab 08 screenshots.

## Checkpoint

Viewport assertion passes.

**Next:** [Lab 11 — Link Validation](../11-Link-Validation/README.md)
