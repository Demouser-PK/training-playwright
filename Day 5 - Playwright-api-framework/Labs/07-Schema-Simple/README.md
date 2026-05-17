# Lab 07 — Schema Validation (Inline)

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_schema_validation_simple.py` |
| **Time** | ~12 minutes |
| **Type** | Code |

> **Theory:** [Topic 5](../../README.md#topic-5-schema-validation)

## Steps

```bash
pytest tests/test_schema_validation_simple.py -v
```

**Exercise:** Remove `title` from `required` in the inline schema and observe `ValidationError`.

## Checkpoint

You can call `jsonschema.validate()` on API responses.

**Next:** [Lab 08 — Schema File](../08-Schema-File/README.md)
