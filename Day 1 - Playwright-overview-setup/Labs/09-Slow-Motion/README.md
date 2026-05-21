# Lab 09 — Slow Motion Demo

| | |
|--|--|
| **Working directory** | `Project/` |
| **Test file** | `tests/test_slow_motion.py` |
| **Time** | 10 minutes |
| **Type** | Code |

> Run all commands from the **`Project/`** folder.

## Objective

Use `slow_mo` for visible training demos.

## Steps

### 1. Configure headed + slow motion

In `tests/test_slow_motion.py`:

```python
browser = p.chromium.launch(headless=False, slow_mo=1000)
```

### 2. Run

```bash
pytest tests/test_slow_motion.py -v -s
```

### 3. Discussion

| `slow_mo` helps | `slow_mo` hurts |
|-----------------|-----------------|
| Live demos | CI runtime |
| Debugging timing | Masks race bugs |

## Checkpoint

Slow-motion test passes visibly.

**Next:** [Lab 10 — Viewport](../10-Viewport/README.md)
