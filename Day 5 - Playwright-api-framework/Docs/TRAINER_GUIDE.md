# Trainer Guide — Day 5: API Validation & Framework

**Duration:** 2.5 hours  
**Folder:** `Day 5 - Playwright-api-framework`  
**Prerequisite:** Day 4 complete

## Layout

```text
Day 5 - Playwright-api-framework/
├── README.md
├── Labs/           # 00–15
├── Docs/
└── Project/        # api, data, schemas, utils, tests, conftest.py
```

Learners run all commands from **`Project/`**.

## Timetable

| Time | Topic | Labs |
|------|--------|------|
| 0:00–0:15 | Setup | **00** |
| 0:15–0:35 | API validation overview + status | **01–03** |
| 0:35–1:05 | JSON + POST | **04–06** |
| 1:05–1:35 | Schema | **07–08** |
| 1:35–2:30 | Framework walkthrough | **09–15** |

## Before class

```bash
cd "Day 5 - Playwright-api-framework/Project"
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
playwright install
pytest
```

Requires network to jsonplaceholder.typicode.com.

## Lab index

| Lab | Folder | Focus |
|-----|--------|-------|
| 00 | `00-Setup` | — |
| 01 | `01-Api-Get-Validation` | `test_api_get_validation.py` |
| 02 | `02-Status-200` | `test_status_200.py` |
| 03 | `03-Status-404` | `test_status_404.py` |
| 04 | `04-Json-Fields` | `test_json_fields.py` |
| 05 | `05-Json-Array` | `test_json_array.py` |
| 06 | `06-Post-Validation` | `test_post_validation.py` |
| 07 | `07-Schema-Simple` | `test_schema_validation_simple.py` |
| 08 | `08-Schema-File` | `test_schema_validation_file.py` |
| 09 | `09-Config` | `utils/config.py` |
| 10 | `10-Test-Data` | `data/post_payloads.py` |
| 11 | `11-Posts-Api-Client` | `api/posts_api.py` |
| 12 | `12-Fixtures` | `conftest.py` |
| 13 | `13-Framework-Tests` | `test_posts_api.py` |
| 14 | `14-Full-Suite` | `pytest.ini` |
| 15 | `15-Api-Token` | `API_TOKEN` env |

## Teaching flow (framework section)

1. Show monolithic Lab 01 test  
2. Extract config → client → fixture → thin tests  
3. Run `pytest tests/test_posts_api.py -v`  
4. Show how new endpoint = one method + one test file  

## Common issues

| Issue | Fix |
|-------|-----|
| Import errors | Run from `Project/`; check `pythonpath = .` in pytest.ini |
| 404 lab fails | JSONPlaceholder behavior changed; see Lab 03 docstring |
| Schema fails | Remove `additionalProperties: False` if API adds fields |
| jsonschema missing | `pip install jsonschema` |

## Assessment

- Practical: pass Labs 1, 6, 8, 13 in 30 minutes  
- Written: explain folder roles: `api`, `schemas`, `data`, `utils`

See [FOLDER-STRUCTURE.md](FOLDER-STRUCTURE.md).
