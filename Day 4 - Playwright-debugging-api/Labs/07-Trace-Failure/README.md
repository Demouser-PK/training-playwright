# Lab 07 — Trace on Failure (xfail)

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_trace_failure.py` |
| **Time** | ~12 minutes |
| **Type** | Code |

> **Theory:** [Topic 4](../../README.md#topic-4-trace-viewer)

> **Note:** This test uses `@pytest.mark.xfail` — intentional failure for trace demo.

## Steps

### 1. Run (expect XFAIL)

```bash
pytest tests/test_trace_failure.py -v
```

### 2. Open failure trace

```bash
playwright show-trace traces/failure-trace.zip
```

Find the failed assertion in the trace.

## Checkpoint

You can debug failures from a trace zip.

**Next:** [Lab 08 — API GET](../08-Api-Get/README.md)
