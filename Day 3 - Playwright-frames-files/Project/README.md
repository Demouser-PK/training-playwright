# Day 3 — Playwright Project (learner workspace)

All **install** and **pytest** commands run from this folder.

## Setup

Follow [Lab 00 — Setup](../Labs/00-Setup/README.md).

## Commands

```bash
cd "Day 3 - Playwright-frames-files/Project"
venv\Scripts\activate
pytest tests/ -v
```

## Contents

| Path | Purpose |
|------|---------|
| `tests/` | Lab 01–19 pytest files |
| `test-files/` | Sample files for upload labs |
| `downloads/` | Saved downloads (gitignored except `.gitkeep`) |
| `requirements.txt` | Dependencies |
| `pytest.ini` | Pytest config |

Shared paths are defined in `tests/conftest.py` (`PROJECT_ROOT`, `TEST_FILES_DIR`, `DOWNLOADS_DIR`).

Theory and lab steps: [Day 3 README](../README.md) and [Labs index](../Labs/README.md).
