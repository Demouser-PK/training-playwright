# Lab 08 — Schema Validation (From File)

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_schema_validation_file.py` |
| **Time** | ~12 minutes |
| **Type** | Code |

> **Theory:** [Topic 5](../../README.md#topic-5-schema-validation)

## Steps

```bash
pytest tests/test_schema_validation_file.py -v
```

Review shared schema in `schemas/post_schema.py`.

If validation fails because the API added fields, relax `additionalProperties` in the schema.

## Checkpoint

Schema lives in `schemas/` and is reused across tests.

**Next:** [Lab 09 — Config](../09-Config/README.md)
