# Lab 00 — Setup & Day 3 Overview

| | |
|--|--|
| **Working directory** | `Project/` |
| **Time** | ~15 minutes |
| **Type** | Setup + discussion |

> **Theory reference:** [Day 3 README](../../README.md) — Topics 1–6.

## Objective

Confirm your environment and understand frames, dialogs, and file handling for Day 3.

## Steps

### 1. Prerequisites

Complete [Day 1](../../../Day%201%20-%20Playwright-overview-setup/README.md) and [Day 2](../../../Day%202%20-%20Playwright-locators-interactions/README.md).

### 2. Create the Day 3 project environment

```bash
cd "Day 3 - Playwright-frames-files/Project"
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
playwright install
```

### 3. Run the full suite

```bash
pytest tests/ -v
```

All **19** tests should pass. Labs use `page.set_content()` — no external sites required.

### 4. Know the asset folders

| Folder | Purpose |
|--------|---------|
| `test-files/` | Upload samples (`sample.txt`, `a.txt`, `b.txt`, …) |
| `downloads/` | Saved downloads (gitignored except `.gitkeep`) |

Paths resolve from **`Project/`** via `tests/conftest.py`.

### 5. Frame model warm-up

```text
Page → Main frame: page.locator(...)
     → iFrame:     page.frame_locator("iframe").locator(...)
```

**Question:** Why use `frame_locator` instead of `page.locator` for content inside an iframe?

## Checkpoint

- venv active; `pytest tests/ -v` passes
- You know upload samples live in `Project/test-files/`

**Next:** [Lab 01 — Read Text in iFrame](../01-Iframe-Text/README.md)
