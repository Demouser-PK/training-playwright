# Trainer Guide — Day 1: Playwright Overview + Setup

**Duration:** 2.5 hours  
**Folder:** `Day 1 - Playwright-overview-setup`

## Layout

```text
Day 1 - Playwright-overview-setup/
├── README.md       # All topics
├── Labs/           # 00–12
├── Docs/           # This guide
└── Project/        # venv, tests, screenshots
```

Learners run all commands from **`Project/`**.

## Timetable

| Time | Topic | Lab |
|------|--------|-----|
| 0:00–0:55 | Lab 00 (architecture, vs Selenium, setup) | **00** |
| 0:55–1:00 | Engines preview | Discuss → **07** later |
| 1:00–1:10 | Pytest | **01** |
| 1:10–1:30 | First script, headed | **02**, **03** |
| 1:30–1:50 | Locators | **04** |
| 1:50–2:05 | Contexts | **05**, **06** |
| 2:05–2:15 | Engines + screenshot | **07**, **08** |
| 2:15–2:30 | Slow-mo, viewport, links | **09**–**12** |

## Before class

```bash
cd "Day 1 - Playwright-overview-setup/Project"
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
playwright install
pytest tests/ -v
```

## Lab index

| Lab | Folder | Test |
|-----|--------|------|
| 00 | `Labs/00-Setup` | — |
| 01 | `Labs/01-Pytest-Basics` | `test_basic.py` |
| 02 | `Labs/02-First-Playwright-Script` | `test_first_script.py` |
| 03 | `Labs/03-Headed-Mode` | `test_headed_mode.py` |
| 04 | `Labs/04-Validate-Heading` | `test_validate_heading.py` |
| 05 | `Labs/05-Browser-Context` | `test_browser_context.py` |
| 06 | `Labs/06-Multiple-Contexts` | `test_multiple_contexts.py` |
| 07 | `Labs/07-Multiple-Browsers` | `test_multiple_browsers.py` |
| 08 | `Labs/08-Screenshot` | `test_screenshot.py` |
| 09 | `Labs/09-Slow-Motion` | `test_slow_motion.py` |
| 10 | `Labs/10-Viewport` | `test_viewport.py` |
| 11 | `Labs/11-Link-Validation` | `test_link_validation.py` |
| 12 | `Labs/12-Click-Navigation` | `test_click_link.py` |

## Common issues

| Symptom | Fix |
|---------|-----|
| No tests collected | `cd Project` first |
| `Executable doesn't exist` | `playwright install` |
| Link text fails | example.com may show `Learn more` |
| Headed fails on Linux CI | Use `headless=True` |

See [FOLDER-STRUCTURE.md](FOLDER-STRUCTURE.md) for the template used on future days.
