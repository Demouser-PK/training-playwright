# Lab 12 — Session Fixtures

| | |
|--|--|
| **Working directory** | `Project/` |
| **Artifact** | `conftest.py` |
| **Time** | ~10 minutes |
| **Type** | Walkthrough |

## Steps

### 1. Open `conftest.py`

Review `playwright_instance` and `api_context` (session scope).

Note headers: `Content-Type`, `Authorization: Bearer {API_TOKEN}`.

### 2. Discussion

Why session scope instead of a new context per test?

## Checkpoint

One `api_context` shared across labs 1–8 and framework tests.

**Next:** [Lab 13 — Framework Tests](../13-Framework-Tests/README.md)
