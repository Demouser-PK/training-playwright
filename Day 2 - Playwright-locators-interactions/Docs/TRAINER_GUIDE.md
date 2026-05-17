# Trainer Guide — Day 2: Locators & Interactions

**Duration:** ~3 hours  
**Folder:** `Day 2 - Playwright-locators-interactions`  
**Prerequisite:** Day 1 complete

## Layout

```text
Day 2 - Playwright-locators-interactions/
├── README.md       # All topics
├── Labs/           # 00–17
├── Docs/           # This guide
└── Project/        # venv, tests
```

Learners run all commands from **`Project/`**.

## Timetable

| Time | Topic | Labs |
|------|--------|------|
| 0:00–0:15 | Setup + locator recap | **00** |
| 0:15–1:00 | Selectors | **01–04** |
| 1:00–1:50 | UI interactions + auto-wait | **05–09** |
| 1:50–2:25 | Navigation + explicit wait | **10–12** |
| 2:25–2:50 | Tabs + popups | **13–16** |
| 2:50–3:00 | Flaky tests + suite run | **17** |

## Before class

```bash
cd "Day 2 - Playwright-locators-interactions/Project"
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
| 01 | `Labs/01-Css-Locators` | `test_css_locators.py` |
| 02 | `Labs/02-Xpath-Locators` | `test_xpath_locators.py` |
| 03 | `Labs/03-Recommended-Locators` | `test_recommended_locators.py` |
| 04 | `Labs/04-Data-Testid` | `test_data_testid_locator.py` |
| 05 | `Labs/05-Click-Action` | `test_click_action.py` |
| 06 | `Labs/06-Type-Fill` | `test_type_fill.py` |
| 07 | `Labs/07-Hover-Menu` | `test_hover.py` |
| 08 | `Labs/08-Select-Dropdown` | `test_select_dropdown.py` |
| 09 | `Labs/09-Auto-Waiting` | `test_auto_waiting.py` |
| 10 | `Labs/10-Navigation` | `test_navigation.py` |
| 11 | `Labs/11-Click-Navigation` | `test_click_navigation.py` |
| 12 | `Labs/12-Explicit-Wait` | `test_explicit_wait.py` |
| 13 | `Labs/13-Multiple-Tabs` | `test_multiple_tabs.py` |
| 14 | `Labs/14-New-Tab` | `test_new_tab.py` |
| 15 | `Labs/15-Popup` | `test_popup.py` |
| 16 | `Labs/16-Dialog` | `test_dialog.py` |
| 17 | `Labs/17-Avoid-Flaky-Tests` | `test_avoid_flaky.py` |

## Teaching notes

- Labs 1–9 use `page.set_content()` — no external site required except 10–14.
- Labs 9, 12, 17 include 2s delays — total suite ~30–60s with network tests.
- For headed demos, temporarily set `headless=False` in a single file.
- Lab 11: `wait_for_url("**iana.org**")` — adjust if example.com redirect changes.

## Common issues

| Issue | Fix |
|-------|-----|
| No tests collected | `cd Project` first |
| Hover lab fails | Ensure `#menu` wraps `#submenu`; run headed |
| New tab timeout | Use `context.expect_page()`, not `page` only |
| Dialog stalls test | Register `page.on("dialog", ...)` before click |
| Popup test fails | Use `page.expect_popup()` before click |

## Assessment

- Practical: pass Labs 3, 9, 11, 14, 17 in 40 minutes
- Written: locator priority + when to use `expect_page` vs `expect_popup`

See [FOLDER-STRUCTURE.md](FOLDER-STRUCTURE.md) for the course-wide template.
