# Trainer Guide — Day 3: Frames, Alerts & Files

**Duration:** 2.5 hours  
**Folder:** `Day 3 - Playwright-frames-files`  
**Prerequisites:** Day 1 and Day 2 complete

## Layout

```text
Day 3 - Playwright-frames-files/
├── README.md       # All topics
├── Labs/           # 00–19
├── Docs/           # This guide
└── Project/        # tests, test-files, downloads
```

Learners run all commands from **`Project/`**.

## Timetable

| Time | Topic | Labs |
|------|--------|------|
| 0:00–0:15 | Setup + frames theory recap | **00** |
| 0:15–0:50 | iFrame labs | **01–03** |
| 0:50–1:20 | Dialogs | **04–08** |
| 1:20–1:55 | Upload | **09–11**, **19** |
| 1:55–2:25 | Download | **12–14** |
| 2:25–2:40 | Validation | **15–17** |
| 2:40–2:50 | Security | **18** |

## Before class

```bash
cd "Day 3 - Playwright-frames-files/Project"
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
| 01 | `Labs/01-Iframe-Text` | `test_iframe_text.py` |
| 02 | `Labs/02-Iframe-Form` | `test_iframe_form.py` |
| 03 | `Labs/03-Multiple-Iframes` | `test_multiple_iframes.py` |
| 04 | `Labs/04-Alert` | `test_alert.py` |
| 05 | `Labs/05-Alert-Message` | `test_alert_message.py` |
| 06 | `Labs/06-Confirm-Accept` | `test_confirm_accept.py` |
| 07 | `Labs/07-Confirm-Dismiss` | `test_confirm_dismiss.py` |
| 08 | `Labs/08-Prompt` | `test_prompt.py` |
| 09 | `Labs/09-File-Upload` | `test_file_upload.py` |
| 10 | `Labs/10-Multiple-File-Upload` | `test_multiple_file_upload.py` |
| 11 | `Labs/11-Clear-File-Upload` | `test_clear_file_upload.py` |
| 12 | `Labs/12-File-Download` | `test_file_download.py` |
| 13 | `Labs/13-Download-Filename` | `test_download_filename.py` |
| 14 | `Labs/14-Dynamic-Download` | `test_save_dynamic_download.py` |
| 15 | `Labs/15-File-Extension` | `test_file_extension_validation.py` |
| 16 | `Labs/16-File-Size` | `test_file_size_validation.py` |
| 17 | `Labs/17-Download-Content` | `test_download_content_validation.py` |
| 18 | `Labs/18-Secure-Upload` | `test_secure_upload_pattern.py` |
| 19 | `Labs/19-File-Chooser` | `test_file_chooser.py` |

## Teaching notes

- All labs use `set_content` — no external sites.
- Paths resolve from `Project/` via `Path(__file__).parent.parent` or `conftest.py`.
- `downloads/` is gitignored except `.gitkeep`.
- Lab 16 may create `test-files/size-test.txt` at runtime.
- For headed demos, set `headless=False` in one file.

## Common issues

| Symptom | Fix |
|---------|-----|
| File not found | Run pytest from `Project/`; check `test-files/` |
| Dialog timeout | Register `page.on("dialog")` before click |
| Download empty | Use `expect_download` before click |
| iframe locator fails | Use `frame_locator`, not `page.locator` |

## Assessment

- Practical: pass Labs 2, 8, 9, 12, 19 in 45 minutes
- Written: frame_locator vs page.locator; upload patterns without OS picker

See [FOLDER-STRUCTURE.md](FOLDER-STRUCTURE.md).
