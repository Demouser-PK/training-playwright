# Day 4 — Playwright Project (learner workspace)

All **install** and **pytest** commands run from this folder.

## Setup

Follow [Lab 00 — Setup](../Labs/00-Setup/README.md).

## Commands

```bash
cd "Day 4 - Playwright-debugging-api/Project"
venv\Scripts\activate
pytest tests/ -v
playwright show-trace traces/example-trace.zip
```

## Contents

| Path | Purpose |
|------|---------|
| `tests/` | Lab 01–15 pytest files |
| `screenshots/` | Lab 03–04 PNG output |
| `videos/` | Lab 05 `.webm` recordings |
| `traces/` | Lab 06–07 trace zip files |
| `requirements.txt` | Dependencies |

Shared paths: `tests/conftest.py` (`SCREENSHOTS_DIR`, `VIDEOS_DIR`, `TRACES_DIR`).

Theory and lab steps: [Day 4 README](../README.md) and [Labs index](../Labs/README.md).
