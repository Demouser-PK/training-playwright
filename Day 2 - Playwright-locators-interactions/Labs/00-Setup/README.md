# Lab 00 — Setup & Day 2 Overview

| | |
|--|--|
| **Working directory** | `Project/` |
| **Time** | ~15 minutes |
| **Type** | Setup + discussion (no new test file) |

> **Theory reference:** [Day 2 README](../../README.md) — Topics 1–7.

---

## Objective

Confirm your Playwright environment and understand how Day 2 builds on Day 1.

---

## Steps

### 1. Prerequisite check

You should have completed [Day 1 — Playwright Overview + Setup](../../../Day%201%20-%20Playwright-overview-setup/README.md).

### 2. Create the Day 2 project environment

```bash
cd "Day 2 - Playwright-locators-interactions/Project"
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
playwright install
```

### 3. Run the full suite

```bash
pytest tests/ -v
```

All **17** tests should pass (labs 01–17). Labs 1–9 use `page.set_content()` — no external site required except 10–14.

### 4. Concept warm-up (~5 min)

Rank these locator types from **most** to **least** preferred (see [Topic 1](../../README.md#topic-1-selectors--locator-strategy)):

- XPath deep path
- `get_by_role("button", name="Login")`
- `get_by_test_id("save-button")`
- `div > div > div > button`

<details>
<summary>Answer</summary>

1. `get_by_role`
2. `get_by_test_id` (stable contract with devs)
3. `div > div > div > button` (structural CSS — brittle)
4. Deep XPath — last resort

</details>

---

## Checkpoint

- venv active, `pytest tests/ -v` passes
- You know labs run from **`Project/`**, instructions live in **`Labs/`**

**Next:** [Lab 01 — CSS Locators](../01-Css-Locators/README.md)
