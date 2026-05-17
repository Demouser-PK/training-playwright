# Day 4 — Debugging, Tracing & API Basics

**Duration:** 2.5 hours  
**Audience:** Python developers who completed [Day 1](../Day%201%20-%20Playwright-overview-setup/README.md)–[Day 3](../Day%203%20-%20Playwright-frames-files/README.md)

---

## How to use this folder

| Location | Purpose |
|----------|---------|
| **This README** | All topic explanations (debugging through API + UI) |
| **[Labs/](Labs/README.md)** | Hands-on lab steps (**00–15**) |
| **`Project/`** | venv, `tests/`, `screenshots/`, `videos/`, `traces/`, config |
| **`Docs/TRAINER_GUIDE.md`** | Trainer timetable and tips |

**Start here:** [Labs/00-Setup](Labs/00-Setup/README.md) → labs 01–15.

---

## Quick start

```bash
cd "Day 4 - Playwright-debugging-api/Project"
python -m venv venv
venv\Scripts\activate          # Windows
pip install -r requirements.txt
playwright install
pytest tests/ -v
```

**Lab 13** requires `API_TOKEN` (optional — skipped if unset):

```powershell
$env:API_TOKEN="my-secret-token"
pytest tests/test_api_env_token.py -v
```

**Lab 7** is marked `xfail` (intentional failure for trace demo).

Open a trace:

```bash
playwright show-trace traces/example-trace.zip
```

All lab commands assume your terminal is in **`Project/`**.

---

## Folder structure

```text
Day 4 - Playwright-debugging-api/
├── README.md
├── Labs/                  # 00–15
├── Docs/
└── Project/
    ├── tests/
    ├── screenshots/
    ├── videos/
    ├── traces/
    └── venv/
```

---

## Lab map

| Lab | Topic | Test file |
|-----|--------|-----------|
| [00](Labs/00-Setup/README.md) | Setup + API overview | — |
| [01](Labs/01-Debug-Headed/README.md) | Headed mode | `test_debug_headed.py` |
| [02](Labs/02-Debug-Slow-Motion/README.md) | Slow motion | `test_debug_slow_motion.py` |
| [03](Labs/03-Screenshot/README.md) | Full-page screenshot | `test_screenshot.py` |
| [04](Labs/04-Element-Screenshot/README.md) | Element screenshot | `test_element_screenshot.py` |
| [05](Labs/05-Video-Recording/README.md) | Video recording | `test_video_recording.py` |
| [06](Labs/06-Trace-Manual/README.md) | Record trace (success) | `test_trace_manual.py` |
| [07](Labs/07-Trace-Failure/README.md) | Trace on failure (xfail) | `test_trace_failure.py` |
| [08](Labs/08-Api-Get/README.md) | GET single resource | `test_api_get.py` |
| [09](Labs/09-Api-Get-List/README.md) | GET list | `test_api_get_list.py` |
| [10](Labs/10-Api-Post/README.md) | POST body | `test_api_post.py` |
| [11](Labs/11-Api-Post-Headers/README.md) | POST + headers | `test_api_post_headers.py` |
| [12](Labs/12-Api-Auth-Token/README.md) | Bearer token | `test_api_auth_token.py` |
| [13](Labs/13-Api-Env-Token/README.md) | Token from env | `test_api_env_token.py` |
| [14](Labs/14-Api-Ui-Combined/README.md) | API + UI combined | `test_api_ui_combined.py` |
| [15](Labs/15-Api-Debug-Response/README.md) | Debug API response | `test_api_debug_response.py` |

---

## Topic 1: Debugging tools

### Tools overview

```text
1. Headed mode
2. Slow motion
3. Screenshots
4. Videos
5. Trace Viewer
6. Console logs
7. Playwright Inspector (PWDEBUG=1)
```

### Headed mode

```python
browser = p.chromium.launch(headless=False)
```

### Slow motion

```python
browser = p.chromium.launch(headless=False, slow_mo=1000)
```

Adds delay between operations for classroom demos.

### Inspector

```bash
# Windows PowerShell
$env:PWDEBUG=1
pytest tests/test_debug_headed.py
```

---

## Topic 2: Screenshots

```python
page.screenshot(path="screenshots/home.png", full_page=True)
page.locator("h1").screenshot(path="screenshots/heading.png")
```

Use on failure (hooks) or for documentation evidence. Output paths are relative to **`Project/`**.

---

## Topic 3: Videos

Video is recorded per **browser context**:

```python
context = browser.new_context(record_video_dir="videos/")
```

Close the context (and usually the page) before the video file is finalized.

---

## Topic 4: Trace Viewer

### What traces capture

```text
Actions, screenshots, DOM snapshots, console logs,
network requests, source, timing
```

### Record trace

```python
context.tracing.start(screenshots=True, snapshots=True, sources=True)
# ... test steps ...
context.tracing.stop(path="traces/run.zip")
```

### Open trace

```bash
playwright show-trace traces/example-trace.zip
```

Ideal for debugging CI failures.

---

## Topic 5: API testing basics

### APIRequestContext

Playwright can send HTTP(S) without launching a browser:

```python
with sync_playwright() as p:
    request_context = p.request.new_context(base_url="https://api.example.com")
    response = request_context.get("/users/1")
    assert response.status == 200
    request_context.dispose()
```

### What to verify

```text
Status code, response body (JSON), headers, auth, CRUD flows
```

Use API tests for:

- Fast contract checks
- Test data setup before UI tests
- Microservice validation

---

## Topic 6: GET requests

```python
response = request_context.get("/posts/1")
body = response.json()
assert response.status == 200
```

Training labs use [JSONPlaceholder](https://jsonplaceholder.typicode.com) — requires network access.

---

## Topic 7: POST requests

```python
response = request_context.post(
    "/posts",
    data={"title": "Playwright", "body": "API testing", "userId": 1},
)
assert response.status == 201
```

### Headers on context

```python
p.request.new_context(
    base_url="...",
    extra_http_headers={"Content-Type": "application/json"},
)
```

---

## Topic 8: Auth (JWT / Bearer tokens)

### Bearer header

```python
extra_http_headers={
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json",
}
```

Configure once on `new_context()` — all requests reuse it.

### Environment variable

Never hardcode production secrets:

```python
token = os.getenv("API_TOKEN")
```

---

## Topic 9: Combined API + UI & response debug

### Combined flow

```python
api_response = request_context.get("/posts/1")
assert api_response.status == 200

page.goto("https://example.com")
expect(page.locator("h1")).to_have_text("Example Domain")
```

### Debug failed API

```python
print(response.status)
print(response.text())
```

---

## References

- [Trace Viewer](https://playwright.dev/python/docs/trace-viewer)
- [APIRequestContext](https://playwright.dev/python/docs/api/class-apirequestcontext)
- [API testing](https://playwright.dev/python/docs/api-testing)
