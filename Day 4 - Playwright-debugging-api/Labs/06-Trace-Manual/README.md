# Lab 06 — Trace Manual (Success)

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_trace_manual.py` |
| **Time** | ~15 minutes |
| **Type** | Code |

> **Theory:** [Topic 4 — Trace Viewer](../../README.md#topic-4-trace-viewer)

## Steps

### 1. Record trace

```bash
pytest tests/test_trace_manual.py -v
```

### 2. Open Trace Viewer

```bash
playwright show-trace traces/example-trace.zip
```

Explore: actions timeline, DOM snapshot, network tab.

## Checkpoint

Success-path trace zip created and viewable.

**Next:** [Lab 07 — Trace Failure](../07-Trace-Failure/README.md)
