# Lab 09 — Auto-Waiting

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_auto_waiting.py` |
| **Time** | 12 minutes |
| **Type** | Code |

> **Theory:** [Topic 2 — Auto-waiting](../../README.md#topic-2-ui-interactions--auto-waiting)

## Objective

Rely on Playwright auto-wait for delayed UI — no `time.sleep()`.

## Steps

### 1. Run the test

```bash
pytest tests/test_auto_waiting.py -v
```

### 2. Experiment

Comment out the `setTimeout` script in the HTML. Does the test still pass? Why?

## Checkpoint

Explain in one sentence why this lab passes without `time.sleep(2)`.

**Next:** [Lab 10 — Navigation](../10-Navigation/README.md)
