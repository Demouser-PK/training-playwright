# Lab 01 — Pytest Basics

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_basic.py` |
| **Time** | 15 minutes |
| **Type** | Code |

> Run all commands from the **`Project/`** folder.

## Objective

Confirm pytest runs in your environment before adding Playwright.

## Prerequisites

Complete [Lab 00 — Setup](../00-Setup/README.md).

## Steps

### 1. Ensure venv is active

Your prompt should show `(venv)`.

### 2. Install dependencies (if not done)

```bash
pip install -r requirements.txt
```

### 3. Open `tests/test_basic.py`

```python
def test_basic_math():
    assert 10 + 20 == 30
```

### 4. Run pytest

```bash
pytest tests/test_basic.py -v
```

**Expected:** `1 passed`

### 5. Run entire tests folder

```bash
pytest tests/ -v
```

## Extension

Add a failing test on purpose:

```python
def test_intentional_fail():
    assert 1 == 2
```

Run pytest and read the failure report. Remove or fix before continuing.

## Checkpoint

- `pytest --version` works  
- `test_basic_math` passes  

Then install browsers: `playwright install`

**Next:** [Lab 02 — First Playwright Script](../02-First-Playwright-Script/README.md)
