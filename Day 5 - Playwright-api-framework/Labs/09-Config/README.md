# Lab 09 — Central Config

| | |
|--|--|
| **Working directory** | `Project/` |
| **Artifact** | `utils/config.py` |
| **Time** | ~8 minutes |
| **Type** | Walkthrough |

> **Theory:** [Topic 6 — Framework design](../../README.md#topic-6-framework-design)

## Objective

Single place for `BASE_URL` and `API_TOKEN`.

## Steps

### 1. Open `utils/config.py`

Note `BASE_URL` and `API_TOKEN` from environment with a safe default.

### 2. Discussion

Why not repeat `https://jsonplaceholder.typicode.com` in every test file?

## Checkpoint

Config is imported by `conftest.py`, not duplicated in tests.

**Next:** [Lab 10 — Test Data](../10-Test-Data/README.md)
