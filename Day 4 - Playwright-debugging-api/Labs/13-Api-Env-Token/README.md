# Lab 13 — API Token from Environment

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_api_env_token.py` |
| **Time** | ~10 minutes |
| **Type** | Code |

> **Theory:** [Topic 8](../../README.md#topic-8-auth-jwt--bearer-tokens)

## Steps

### 1. Without token (skipped)

```bash
pytest tests/test_api_env_token.py -v
```

Test **skips** if `API_TOKEN` is unset — full suite still green.

### 2. With token

```powershell
$env:API_TOKEN="my-secret-token"
pytest tests/test_api_env_token.py -v
```

## Checkpoint

Secrets loaded from environment, not hardcoded in source.

**Next:** [Lab 14 — API + UI Combined](../14-Api-Ui-Combined/README.md)
