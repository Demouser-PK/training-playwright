# Lab 00 — Setup & Day 5 Overview

| | |
|--|--|
| **Working directory** | `Project/` |
| **Time** | ~15 minutes |
| **Type** | Setup |

> **Theory:** [Day 5 README](../../README.md) — Topics 1–6.

## Objective

Set up the API framework project and understand the folder roles.

## Steps

### 1. Prerequisites

Complete [Day 4](../../../Day%204%20-%20Playwright-debugging-api/README.md) (API basics).

### 2. Environment

```bash
cd "Day 5 - Playwright-api-framework/Project"
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
playwright install
```

### 3. Run full suite

```bash
pytest
```

Requires network to jsonplaceholder.typicode.com. Expect **11 tests passed** (9 files, including 3 in `test_posts_api.py`).

### 4. Framework folders

| Folder | Role |
|--------|------|
| `api/` | HTTP calls |
| `schemas/` | JSON Schema |
| `data/` | Payloads |
| `utils/` | Config |
| `tests/` | Assertions |
| `conftest.py` | Shared `api_context` fixture |

## Checkpoint

`pytest` passes from `Project/`; you can name each folder's purpose.

**Next:** [Lab 01 — API GET Validation](../01-Api-Get-Validation/README.md)
