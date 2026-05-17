# Lab 05 — Video Recording

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_video_recording.py` |
| **Time** | ~12 minutes |
| **Type** | Code |

> **Theory:** [Topic 3 — Videos](../../README.md#topic-3-videos)

## Steps

```bash
pytest tests/test_video_recording.py -v
```

Check `videos/*.webm` after the test.

**Important:** `context.close()` must run before asserting the file exists.

## Checkpoint

Video is tied to browser context, not bare `browser.new_page()`.

**Next:** [Lab 06 — Trace Manual](../06-Trace-Manual/README.md)
