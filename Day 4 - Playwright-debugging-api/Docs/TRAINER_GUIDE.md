# Trainer Guide — Day 4: Debugging & API

**Duration:** 2.5 hours  
**Folder:** `Day 4 - Playwright-debugging-api`  
**Prerequisites:** Days 1–3 complete

## Layout

```text
Day 4 - Playwright-debugging-api/
├── README.md
├── Labs/           # 00–15
├── Docs/
└── Project/        # tests, screenshots, videos, traces
```

Learners run all commands from **`Project/`**.

## Timetable

| Time | Topic | Labs |
|------|--------|------|
| 0:00–0:20 | Setup + API discussion | **00** |
| 0:20–0:45 | Headed, slow-mo, screenshots | **01–04** |
| 0:45–1:05 | Video | **05** |
| 1:05–1:35 | Trace Viewer | **06–07** |
| 1:35–2:10 | API GET/POST | **08–11** |
| 2:10–2:30 | JWT / env token | **12–13** |
| 2:30–2:50 | Combined + debug | **14–15** |

## Before class

```bash
cd "Day 4 - Playwright-debugging-api/Project"
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
playwright install
pytest tests/ -v
```

Ensure internet for jsonplaceholder.typicode.com and example.com.

## Lab index

| Lab | Folder | Test | Notes |
|-----|--------|------|--------|
| 00 | `00-Setup` | — | API discussion |
| 01 | `01-Debug-Headed` | `test_debug_headed.py` | headless=False for demo |
| 02 | `02-Debug-Slow-Motion` | `test_debug_slow_motion.py` | slow_mo=1000 |
| 03 | `03-Screenshot` | `test_screenshot.py` | full_page |
| 04 | `04-Element-Screenshot` | `test_element_screenshot.py` | locator |
| 05 | `05-Video-Recording` | `test_video_recording.py` | videos/*.webm |
| 06 | `06-Trace-Manual` | `test_trace_manual.py` | example-trace.zip |
| 07 | `07-Trace-Failure` | `test_trace_failure.py` | **xfail** |
| 08 | `08-Api-Get` | `test_api_get.py` | network |
| 09 | `09-Api-Get-List` | `test_api_get_list.py` | network |
| 10 | `10-Api-Post` | `test_api_post.py` | network |
| 11 | `11-Api-Post-Headers` | `test_api_post_headers.py` | network |
| 12 | `12-Api-Auth-Token` | `test_api_auth_token.py` | dummy token |
| 13 | `13-Api-Env-Token` | `test_api_env_token.py` | skip if no API_TOKEN |
| 14 | `14-Api-Ui-Combined` | `test_api_ui_combined.py` | network |
| 15 | `15-Api-Debug-Response` | `test_api_debug_response.py` | use `-s` |

## Trace demo script

1. Run Lab 6 → `playwright show-trace traces/example-trace.zip`
2. Run Lab 7 → show failure step in `failure-trace.zip`

## Common issues

| Issue | Fix |
|-------|-----|
| No video file | Close page + context before assert |
| Empty trace | Call `tracing.stop(path=...)` before close |
| API timeout | Check firewall / proxy |
| Lab 13 skipped | Set `$env:API_TOKEN` |

See [FOLDER-STRUCTURE.md](FOLDER-STRUCTURE.md).
