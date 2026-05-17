# Day 3 — Frames, Alerts & File Handling

**Duration:** 2.5 hours  
**Audience:** Python developers who completed [Day 1](../Day%201%20-%20Playwright-overview-setup/README.md) and [Day 2](../Day%202%20-%20Playwright-locators-interactions/README.md)

---

## How to use this folder

| Location | Purpose |
|----------|---------|
| **This README** | All topic explanations (frames through security) |
| **[Labs/](Labs/README.md)** | Hands-on lab steps (**00–19**) |
| **`Project/`** | venv, `tests/`, `test-files/`, `downloads/`, config |
| **`Docs/TRAINER_GUIDE.md`** | Trainer timetable and tips |

**Start here:** [Labs/00-Setup](Labs/00-Setup/README.md) → labs 01–19.

---

## Quick start

```bash
cd "Day 3 - Playwright-frames-files/Project"
python -m venv venv
venv\Scripts\activate          # Windows
pip install -r requirements.txt
playwright install
pytest tests/ -v
```

All lab commands assume your terminal is in the **`Project/`** folder.

---

## Folder structure

```text
Day 3 - Playwright-frames-files/
├── README.md              # Topics (this file)
├── Labs/                  # Lab instructions 00–19
├── Docs/                  # Trainer guide + folder template
└── Project/               # Runnable project (learners work here)
    ├── tests/
    ├── test-files/        # Upload samples
    ├── downloads/         # Saved downloads (gitignored)
    ├── requirements.txt
    ├── pytest.ini
    └── venv/              # created locally
```

---

## Lab map

| Lab | Topic | Test file |
|-----|--------|-----------|
| [00](Labs/00-Setup/README.md) | Setup + overview | — |
| [01](Labs/01-Iframe-Text/README.md) | Read text in iframe | `test_iframe_text.py` |
| [02](Labs/02-Iframe-Form/README.md) | Form inside iframe | `test_iframe_form.py` |
| [03](Labs/03-Multiple-Iframes/README.md) | Multiple frames | `test_multiple_iframes.py` |
| [04](Labs/04-Alert/README.md) | Alert accept | `test_alert.py` |
| [05](Labs/05-Alert-Message/README.md) | Read alert message | `test_alert_message.py` |
| [06](Labs/06-Confirm-Accept/README.md) | Confirm accept | `test_confirm_accept.py` |
| [07](Labs/07-Confirm-Dismiss/README.md) | Confirm dismiss | `test_confirm_dismiss.py` |
| [08](Labs/08-Prompt/README.md) | Prompt input | `test_prompt.py` |
| [09](Labs/09-File-Upload/README.md) | Single file upload | `test_file_upload.py` |
| [10](Labs/10-Multiple-File-Upload/README.md) | Multiple files | `test_multiple_file_upload.py` |
| [11](Labs/11-Clear-File-Upload/README.md) | Clear upload | `test_clear_file_upload.py` |
| [12](Labs/12-File-Download/README.md) | Download + save | `test_file_download.py` |
| [13](Labs/13-Download-Filename/README.md) | Suggested filename | `test_download_filename.py` |
| [14](Labs/14-Dynamic-Download/README.md) | Dynamic download name | `test_save_dynamic_download.py` |
| [15](Labs/15-File-Extension/README.md) | Extension validation | `test_file_extension_validation.py` |
| [16](Labs/16-File-Size/README.md) | Size validation | `test_file_size_validation.py` |
| [17](Labs/17-Download-Content/README.md) | Download content check | `test_download_content_validation.py` |
| [18](Labs/18-Secure-Upload/README.md) | Hidden input upload | `test_secure_upload_pattern.py` |
| [19](Labs/19-File-Chooser/README.md) | `expect_file_chooser` | `test_file_chooser.py` |

---

## Topic 1: Frames & iFrames

### Frame model

```text
Page
 ├── Main Frame (page.locator(...))
 └── iFrame   (page.frame_locator("iframe").locator(...))
```

Main page:

```python
page.locator("#username")
```

Inside iframe:

```python
page.frame_locator("iframe").locator("#username")
```

Playwright recommends **frame locators** for iframe content—they compose with other locators and auto-wait.

---

## Topic 2: Alerts & dialogs

### Dialog types

| Type | JS | Handler |
|------|-----|---------|
| Alert | `alert()` | `accept()` |
| Confirm | `confirm()` | `accept()` or `dismiss()` |
| Prompt | `prompt()` | `accept("text")` or `dismiss()` |
| Before unload | navigation guard | `accept()` / `dismiss()` |

### Handler pattern

Register **before** the action that opens the dialog:

```python
page.on("dialog", lambda dialog: dialog.accept())
page.get_by_role("button", name="Show Alert").click()
```

Capture message:

```python
def handle(dialog):
    messages.append(dialog.message)
    dialog.accept()
page.on("dialog", handle)
```

Prompt with input:

```python
dialog.accept("Varun")
```

Dialogs auto-dismiss by default; custom handlers override that.

---

## Topic 3: File upload

### Key API

```python
page.locator("input[type='file']").set_input_files("test-files/sample.txt")
page.locator("#upload").set_input_files([file1, file2])  # multiple
page.locator("#upload").set_input_files([])              # clear
```

Do **not** automate the OS file picker—use `set_input_files` or `expect_file_chooser()`.

### File chooser event

When upload starts from a button click:

```python
with page.expect_file_chooser() as fc_info:
    page.get_by_role("button", name="Upload File").click()
fc_info.value.set_files("path/to/file.txt")
```

Paths in this course resolve from **`Project/`** (see `tests/conftest.py`).

---

## Topic 4: File download

### Pattern

```python
with page.expect_download() as download_info:
    page.get_by_role("link", name="Download").click()
download = download_info.value
download.save_as("downloads/report.txt")
```

- Downloads are **temporary** until `save_as()`.
- Use `download.suggested_filename` for dynamic paths.

---

## Topic 5: File validation

### Common checks (before/after transfer)

```python
assert file_path.suffix == ".txt"
assert file_path.stat().st_size < 1024 * 1024
assert "UserId,Name" in content
```

Validate in test code for rules the UI may not enforce in training HTML.

---

## Topic 6: Security restrictions

### Rules for test automation

**1. No OS file picker automation**

Use `set_input_files()` or `expect_file_chooser().set_files()`.

**2. Pages cannot read arbitrary local files**

The user/test must explicitly provide files.

**3. Downloads are ephemeral**

Call `download.save_as()` before context closes.

**4. Cross-origin iframes**

Payment gateways on other domains may block some access—prefer stable frame locators and user-visible elements.

| Approach | Automates OS picker? | When to use |
|----------|----------------------|-------------|
| `set_input_files` on `<input type=file>` | No | Hidden or visible file input |
| `expect_file_chooser` | No | Button triggers chooser |

---

## References

- [Frames](https://playwright.dev/python/docs/frames)
- [Dialogs](https://playwright.dev/python/docs/dialogs)
- [Downloads](https://playwright.dev/python/docs/downloads)
