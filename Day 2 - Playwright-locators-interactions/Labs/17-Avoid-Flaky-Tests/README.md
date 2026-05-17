# Lab 17 — Avoid Flaky Tests

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_avoid_flaky.py` |
| **Time** | 15 minutes |
| **Type** | Code |

> **Theory:** [Topic 7 — Avoiding flaky tests](../../README.md#topic-7-avoiding-flaky-tests)

## Objective

Replace `time.sleep()` with `expect()` for stable tests.

## Steps

### 1. Run the test

```bash
pytest tests/test_avoid_flaky.py -v
```

### 2. Break it on purpose

Add `import time` and `time.sleep(1)` before click (too short). Run several times manually.

### 3. Fix it

Remove sleep; keep only `expect()`. Confirm stable passes.

### 4. Code review exercise

Rewrite this flaky snippet:

```python
page.click("#load")
time.sleep(3)
text = page.locator("#result").inner_text()
assert text == "Success"
```

**Improved:**

```python
page.locator("#load").click()
expect(page.locator("#result")).to_have_text("Success")
```

### 5. Final suite

```bash
pytest tests/ -v
```

All 17 labs should pass.

## Day 2 completion checklist

- [ ] Labs 01–17 pass
- [ ] Can explain locator priority list
- [ ] Can choose `expect_page` vs `expect_popup`
- [ ] No `time.sleep` in your test code
