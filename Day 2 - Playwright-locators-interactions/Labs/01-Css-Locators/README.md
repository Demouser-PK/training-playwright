# Lab 01 — CSS Locators

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_css_locators.py` |
| **Time** | 10 minutes |
| **Type** | Code |

> **Theory:** [Topic 1 — CSS selectors](../../README.md#topic-1-selectors--locator-strategy)

## Objective

Locate elements with tag, ID, class, and attribute CSS selectors.

## Steps

### 1. Run the test

```bash
pytest tests/test_css_locators.py -v
```

### 2. Modify the HTML

Change the heading text in `set_content` and update the assertion.

### 3. Extension

Add a third element located by attribute: `input[name='user']`.

## Checkpoint

CSS locator assertions pass for heading and button.

**Next:** [Lab 02 — XPath Locators](../02-Xpath-Locators/README.md)
