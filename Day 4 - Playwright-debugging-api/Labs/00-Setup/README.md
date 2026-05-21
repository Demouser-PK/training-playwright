# Lab 00 — Setup & Day 4 Overview

| | |
|--|--|
| **Working directory** | `Project/` |
| **Time** | ~20 minutes |
| **Type** | Setup + discussion |

> **Theory reference:** [Day 4 README](../../README.md) — Topics 1–9.

## Objective

Set up the Day 4 project and review debugging tools plus API testing concepts.

## Steps

### 1. Prerequisites

Complete [Day 1](../../../Day%201%20-%20Playwright-overview-setup/README.md) through [Day 3](../../../Day%203%20-%20Playwright-frames-files/README.md).

### 2. Create environment

```bash
cd "Day 4 - Playwright-debugging-api/Project"
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
playwright install
```

### 3. Run the suite

```bash
pytest tests/ -v
```

Expected: **14 passed**, **1 xfailed** (Lab 7), **0–1 skipped** (Lab 13 without `API_TOKEN`). Requires internet for API labs (jsonplaceholder.typicode.com, example.com).

### 4. Output folders

| Folder | Used by |
|--------|---------|
| `screenshots/` | Labs 03–04 |
| `videos/` | Lab 05 |
| `traces/` | Labs 06–07 |

### 5. API testing discussion (no code)

1. When is API-only testing enough vs needing a browser?
2. How can `request` context prepare data before `page.goto()`?
3. What is `base_url` for?

See [Topic 5](../../README.md#topic-5-api-testing-basics) in the day README.

## Checkpoint

Environment ready; you know where artifacts are saved under `Project/`.

**Next:** [Lab 01 — Debug Headed](../01-Debug-Headed/README.md)
