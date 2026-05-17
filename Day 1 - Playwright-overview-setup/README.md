# Day 1 — Playwright Overview + Setup with Python

**Duration:** 2.5 hours  
**Audience:** Python developers starting test automation

## Tools required

- Python 3.9+
- VS Code (or any IDE)
- pip, pytest, Playwright Python

Playwright supports Chromium, Firefox, and WebKit in **headless** or **headed** mode on Windows, Linux, and macOS. This course uses the **sync API** (`playwright.sync_api`).

---

## How to use this folder

| Location | Purpose |
|----------|---------|
| **This README** | All topic explanations and concept exercises |
| **[Labs/](Labs/README.md)** | Hands-on lab steps (**00–12**) |
| **`Project/`** | venv, `tests/`, `screenshots/`, config files |
| **`Docs/TRAINER_GUIDE.md`** | Trainer timetable and tips |

**Start here:** [Labs/00-Setup](Labs/00-Setup/README.md) → labs 01–12.

---

## Quick start

```bash
cd "Day 1 - Playwright-overview-setup/Project"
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
Day 1 - Playwright-overview-setup/
├── README.md              # Topics (this file)
├── Labs/                  # Lab instructions 00–12
├── Docs/                  # Trainer guide + folder template
└── Project/               # Runnable project (learners work here)
    ├── tests/
    ├── screenshots/
    ├── requirements.txt
    ├── pytest.ini
    ├── .gitignore
    └── venv/              # created locally
```

---

## Lab map

| Lab | Topic | Test file |
|-----|--------|-----------|
| [00](Labs/00-Setup/README.md) | Setup, architecture, vs Selenium | — |
| [01](Labs/01-Pytest-Basics/README.md) | Pytest basics | `test_basic.py` |
| [02](Labs/02-First-Playwright-Script/README.md) | First script | `test_first_script.py` |
| [03](Labs/03-Headed-Mode/README.md) | Headed mode | `test_headed_mode.py` |
| [04](Labs/04-Validate-Heading/README.md) | Locators | `test_validate_heading.py` |
| [05](Labs/05-Browser-Context/README.md) | Browser context | `test_browser_context.py` |
| [06](Labs/06-Multiple-Contexts/README.md) | Multiple contexts | `test_multiple_contexts.py` |
| [07](Labs/07-Multiple-Browsers/README.md) | Browser engines | `test_multiple_browsers.py` |
| [08](Labs/08-Screenshot/README.md) | Screenshot | `test_screenshot.py` |
| [09](Labs/09-Slow-Motion/README.md) | Slow motion | `test_slow_motion.py` |
| [10](Labs/10-Viewport/README.md) | Viewport | `test_viewport.py` |
| [11](Labs/11-Link-Validation/README.md) | Link text | `test_link_validation.py` |
| [12](Labs/12-Click-Navigation/README.md) | Click & navigate | `test_click_link.py` |

---

## Topic 1: Playwright architecture

A Playwright test drives the application through stacked layers:

```text
Python Test Code
      |
      v
Playwright API
      |
      v
Browser Engine  (Chromium / Firefox / WebKit)
      |
      v
Browser
      |
      v
Browser Context  (isolated cookies, storage)
      |
      v
Page / Tab
      |
      v
Web Application
```

### Components

**Playwright API** — Python library:

```python
from playwright.sync_api import sync_playwright
```

**Browser engine** — Install with `playwright install`.

**Browser** — Running process:

```python
browser = p.chromium.launch()
```

**Browser context** — Isolated session (cookies, cache, `localStorage`):

```python
context = browser.new_context()
page = context.new_page()
```

**Page** — One tab; most actions happen here:

```python
page.goto("https://example.com")
page.locator("#email").fill("user@example.com")
```

### Concept exercise (discussion)

Label the layer for each action: API, Engine, Browser, Context, or Page.

| Action | Layer |
|--------|--------|
| `page.goto("https://example.com")` | Page |
| `browser.new_context()` | Browser → Context |
| `p.chromium.launch()` | Browser (via engine) |
| `page.locator("h1").inner_text()` | Page |
| `context.close()` | Context |

**Scenario:** Admin and normal user must be tested **at the same time** in **one** browser process → use **multiple browser contexts**, not multiple browsers.

---

## Topic 2: Playwright vs Selenium

| Feature | Playwright | Selenium |
| -------- | ---------- | -------- |
| Setup | `playwright install` bundles browsers | Separate drivers per browser |
| Speed | Generally faster | Often slower |
| Auto-wait | Built-in | Explicit waits common |
| Browsers | Chromium, Firefox, WebKit | Chrome, Firefox, Edge, Safari (via drivers) |
| Isolation | Browser contexts | Often separate sessions |
| Modern SPAs | Strong fit | Good; more wait tuning |
| Debugging | Trace, video, screenshots | Extra tooling often needed |

**Takeaway:** Selenium is mature and widely used. Playwright is newer, faster to bootstrap, and strong for modern UIs. Many teams use both.

### Concept exercise (discussion)

1. Selenium needs a separate __________ per browser brand. → **driver**  
2. Playwright reduces flakiness with built-in __________. → **auto-waiting**  
3. Two users in one browser → Playwright __________. → **browser contexts**

---

## Topic 3: Browser engines

| Engine | Used by / for |
|--------|----------------|
| **Chromium** | Chrome, Edge, Brave, Opera |
| **Firefox** | Gecko / Firefox |
| **WebKit** | Safari-like testing |

```python
browser = p.chromium.launch()
browser = p.firefox.launch()
browser = p.webkit.launch()
```

Cross-browser loop (see [Lab 07](Labs/07-Multiple-Browsers/README.md)):

```python
for browser_type in [p.chromium, p.firefox, p.webkit]:
    browser = browser_type.launch(headless=True)
    # ...
    browser.close()
```

In CI, run Chromium on every build; full cross-browser on nightly jobs if needed.

---

## Topic 4: Installation

Covered in **[Lab 00 — Setup](Labs/00-Setup/README.md)**.

Summary:

```bash
cd Project
python -m venv venv && venv\Scripts\activate
pip install -r requirements.txt
playwright install
playwright --version && pytest --version
```

---

## Topic 5: First Playwright script

```python
from playwright.sync_api import sync_playwright

def test_open_example_website():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://example.com")
        assert page.title() == "Example Domain"
        browser.close()
```

- `with sync_playwright()` manages Playwright lifecycle.  
- `browser.new_page()` uses a default context (fine for simple tests).  
- Use `headless=True` in CI; `headless=False` when learning.

**Lab:** [02 — First Playwright Script](Labs/02-First-Playwright-Script/README.md)

---

## Topic 6: Headless vs headed mode

| Mode | Code | Use |
|------|------|-----|
| Headless | `headless=True` | CI, speed, servers |
| Headed | `headless=False` | Debug, training, demos |

**Lab:** [03 — Headed Mode](Labs/03-Headed-Mode/README.md)

---

## Topic 7: Locators and validation

```python
heading = page.locator("h1")
assert heading.inner_text() == "Example Domain"
```

Playwright **auto-waits** before reading or clicking. Prefer `get_by_role` in real projects:

```python
page.get_by_role("heading", name="Example Domain")
```

**Lab:** [04 — Validate Heading](Labs/04-Validate-Heading/README.md)

---

## Topic 8: Browser context

Isolated storage per context — ideal for multi-user scenarios:

```python
context = browser.new_context()
page = context.new_page()
# ...
context.close()
browser.close()
```

| Code | Layer |
|------|--------|
| `p.chromium.launch()` | Browser |
| `browser.new_context()` | Context |
| `context.new_page()` | Page |

**Labs:** [05 — Browser Context](Labs/05-Browser-Context/README.md), [06 — Multiple Contexts](Labs/06-Multiple-Contexts/README.md)

---

## Topic 9: Screenshots and slow motion

```python
page.screenshot(path="screenshots/example-homepage.png")
browser = p.chromium.launch(headless=False, slow_mo=1000)
```

`slow_mo` is for demos only—not for production CI.

**Labs:** [08 — Screenshot](Labs/08-Screenshot/README.md), [09 — Slow Motion](Labs/09-Slow-Motion/README.md)

---

## Topic 10: Viewport configuration

```python
context = browser.new_context(viewport={"width": 1366, "height": 768})
page = context.new_page()
```

Mobile presets: `browser.new_context(**p.devices["iPhone 13"])`.

**Lab:** [10 — Viewport](Labs/10-Viewport/README.md)

---

## Topic 11: Links and navigation

```python
link = page.get_by_role("link", name="Learn more")
page.locator("a").click()
assert "iana.org" in page.url
```

**Labs:** [11 — Link Validation](Labs/11-Link-Validation/README.md), [12 — Click Navigation](Labs/12-Click-Navigation/README.md)

---

## Learning outcomes

After Day 1 you can:

- Explain architecture: API → engine → browser → context → page  
- Compare Playwright with Selenium  
- Install Playwright and browsers  
- Run tests headless and headed  
- Use contexts for isolation  
- Take screenshots and set viewport  
- Validate content and follow link navigation  

---

## References

- [Playwright Python — Installation](https://playwright.dev/python/docs/intro)
- [Browsers](https://playwright.dev/python/docs/browsers)
- [BrowserContext](https://playwright.dev/python/docs/api/class-browsercontext)
