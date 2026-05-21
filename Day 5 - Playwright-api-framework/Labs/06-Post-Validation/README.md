# Lab 06 — POST Validation

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_post_validation.py` |
| **Time** | ~12 minutes |
| **Type** | Code |

> **Theory:** [Topic 4](../../README.md#topic-4-post-api-validation)

## Steps

```bash
pytest tests/test_post_validation.py -v
```

**Extension:** Move payload to `data/post_payloads.py` and import it (preview of Lab 10).

## Checkpoint

You assert **201** and response mirrors request payload.

**Next:** [Lab 07 — Schema Simple](../07-Schema-Simple/README.md)
