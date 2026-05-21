# Playwright Python Training

A **5-day, hands-on** curriculum for Python developers learning browser and API test automation with [Playwright](https://playwright.dev/python/). Each day uses the same folder layout: theory in the day README, step-by-step labs, runnable code under `Project/`, and trainer notes in `Docs/`.

**Total duration:** ~13 hours (2.5h per day)  
**API:** Sync Python (`playwright.sync_api`)  
**Prerequisites:** Python 3.9+, pip, basic pytest familiarity (covered on Day 1)

---

## Course map

| Day | Folder | Duration | Labs | Focus |
|-----|--------|----------|------|--------|
| **1** | [Day 1 - Playwright-overview-setup](Day%201%20-%20Playwright-overview-setup/) | 2.5 h | 00–12 | Architecture, install, browsers, contexts, screenshots, navigation |
| **2** | [Day 2 - Playwright-locators-interactions](Day%202%20-%20Playwright-locators-interactions/) | 3 h | 00–17 | Locators, UI actions, navigation, tabs, popups, waits, flaky tests |
| **3** | [Day 3 - Playwright-frames-files](Day%203%20-%20Playwright-frames-files/) | 2.5 h | 00–19 | Frames, dialogs, file upload/download, validation, security |
| **4** | [Day 4 - Playwright-debugging-api](Day%204%20-%20Playwright-debugging-api/) | 2.5 h | 00–15 | Headed/slow-mo, screenshots, video, trace, API GET/POST, JWT |
| **5** | [Day 5 - Playwright-api-framework](Day%205%20-%20Playwright-api-framework/) | 2.5 h | 00–15 | Status/JSON/schema validation, scalable API framework design |

**Trainers:** each day has [Docs/TRAINER_GUIDE.md](Day%201%20-%20Playwright-overview-setup/Docs/TRAINER_GUIDE.md) (timetable, lab index, common issues).

---

## Learning path

```text
Day 1  Setup & first scripts
  ↓
Day 2  Locators, interactions, navigation
  ↓
Day 3  Frames, files, dialogs
  ↓
Day 4  Debugging artifacts + API basics
  ↓
Day 5  API validation + framework structure
```

Complete days in order. Day 2 assumes Day 1; Days 4–5 assume prior UI and pytest comfort.

---

## Standard day layout

Every day follows the same structure (see [FOLDER-STRUCTURE.md](Day%201%20-%20Playwright-overview-setup/Docs/FOLDER-STRUCTURE.md)):

```text
Day N - Topic-slug/
├── README.md          # All topic theory (read first)
├── Labs/
│   ├── README.md      # Lab index
│   ├── 00-Setup/      # Environment + recap
│   └── NN-…/          # One folder per lab
├── Docs/
│   ├── TRAINER_GUIDE.md
│   ├── CONTENT-AUDIT.md
│   └── FOLDER-STRUCTURE.md
└── Project/           # Learners run all commands here
    ├── tests/
    ├── requirements.txt
    ├── pytest.ini
    └── venv/          # created locally (not in git)
```

| Path | Contains |
|------|----------|
| Root `README.md` | Concepts, diagrams, comparisons |
| `Labs/*/README.md` | Objectives, steps, checkpoints |
| `Project/` | Executable tests, config, outputs |
| `Docs/` | Trainer-only timing and troubleshooting |

---

## Quick start (Day 1)

```bash
cd "Day 1 - Playwright-overview-setup/Project"
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS/Linux
pip install -r requirements.txt
playwright install
pytest tests/ -v
```

For any other day, replace the folder name and use that day’s [Labs/00-Setup](Day%201%20-%20Playwright-overview-setup/Labs/00-Setup/README.md) instructions.

---

## Day-specific notes

| Day | `Project/` extras | Network |
|-----|-------------------|---------|
| 1 | `screenshots/` | example.com |
| 2 | — | example.com (labs 10–14) |
| 3 | `test-files/`, `downloads/` | Mostly `set_content` |
| 4 | `screenshots/`, `videos/`, `traces/` | JSONPlaceholder, example.com |
| 5 | `api/`, `data/`, `schemas/`, `utils/`, root `conftest.py` | JSONPlaceholder |

**Day 4:** Lab 7 is an intentional `xfail` (trace-on-failure demo). Lab 13 skips without `API_TOKEN`.

**Day 5:** Run `pytest` from `Project/` (not only `tests/`). Uses session-scoped `api_context` fixture.

```powershell
# Optional — Day 4 Lab 13 / Day 5 auth header
$env:API_TOKEN="my-secret-token"
```

---

## Where to go next

| Role | Start here |
|------|------------|
| **Learner** | [Day 1 README](Day%201%20-%20Playwright-overview-setup/README.md) → [Lab 00](Day%201%20-%20Playwright-overview-setup/Labs/00-Setup/README.md) |
| **Trainer** | [Day 1 Trainer Guide](Day%201%20-%20Playwright-overview-setup/Docs/TRAINER_GUIDE.md) |
| **Maintainer** | [FOLDER-STRUCTURE.md](Day%201%20-%20Playwright-overview-setup/Docs/FOLDER-STRUCTURE.md) |

---

## External references

- [Playwright Python docs](https://playwright.dev/python/docs/intro)
- [pytest](https://docs.pytest.org/)
- [API testing with Playwright](https://playwright.dev/python/docs/api-testing)
- [Trace Viewer](https://playwright.dev/python/docs/trace-viewer)
