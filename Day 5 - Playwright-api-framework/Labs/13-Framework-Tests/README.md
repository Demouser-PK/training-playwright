# Lab 13 — Framework Tests

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_posts_api.py` |
| **Time** | ~15 minutes |
| **Type** | Code |

## Steps

```bash
pytest tests/test_posts_api.py -v
```

### Walkthrough

1. `PostsAPI` wraps HTTP calls  
2. `post_schema` validates GET response  
3. `create_post_payload` drives POST test  

Compare with Lab 01 monolithic style — same checks, cleaner layers.

## Checkpoint

Framework test uses client + schema + fixture.

**Next:** [Lab 14 — Full Suite](../14-Full-Suite/README.md)
