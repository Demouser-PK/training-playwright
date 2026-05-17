# Lab 12 — Click Link and Navigation

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_click_link.py` |
| **Time** | 15 minutes |
| **Type** | Code |

> Run all commands from the **`Project/`** folder.

## Objective

Click the link and assert URL contains `iana.org`.

## Steps

### 1. Run the test

```bash
pytest tests/test_click_link.py -v
```

Use `headless=False` once to see navigation.

### 2. Extension — explicit navigation wait

```python
with page.expect_navigation():
    page.locator("a").click()
assert "iana.org" in page.url
```

### Safety note

example.com redirects to IANA—use staging URLs in corporate projects.

## Final suite

```bash
cd Project
pytest tests/ -v
```

## Day 1 completion checklist

- [ ] Labs 00–12 complete  
- [ ] All tests pass from `Project/`  
- [ ] Can draw architecture diagram  
- [ ] Can explain browser vs context vs page  
- [ ] Screenshot in `screenshots/`  
- [ ] Multi-browser test (Lab 07) passed  

**Next course:** Day 2 — Locators & interactions (to be reorganized to same folder pattern).
