# Day 5 — Content audit (consolidated)

**Status:** Complete. Legacy `day15-playwright-api-framework` removed.  
**Canonical folder:** `Day 5 - Playwright-api-framework`

## Structure compliance

| Rule | Status |
|------|--------|
| Theory in root `README.md` | Yes (Topics 1–6) |
| Labs in `Labs/NN-Name/README.md` | Yes (00–15) |
| Framework code in `Project/` | Yes (`api`, `data`, `schemas`, `utils`, `tests`, `conftest.py`) |
| Trainer docs in `Docs/` | Yes |

## Migration from day15

| Legacy path | New path |
|-------------|----------|
| `modules/*/README.md` | Root `README.md` |
| `modules/*/LAB.md` | `Labs/NN-…/README.md` |
| Root project files | `Project/` (unchanged layout inside) |

## All labs accounted for

| Lab | Type | Location |
|-----|------|----------|
| 00 | Setup | `Labs/00-Setup/` |
| 01–08 | Code | `Project/tests/` + `Labs/01-08/` |
| 09–12 | Walkthrough | `Project/` framework files + `Labs/09-12/` |
| 13–15 | Code + config | `test_posts_api.py`, full suite, token |

No lab exercises missing.
