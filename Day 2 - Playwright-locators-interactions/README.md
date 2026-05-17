# Day 2 — Locators, Interactions, Navigation & Waits

**Duration:** ~3 hours  
**Audience:** Python developers who completed [Day 1](../Day%201%20-%20Playwright-overview-setup/README.md)  
**Prerequisite:** Playwright setup, first scripts, browser contexts

---

## How to use this folder

| Location | Purpose |
|----------|---------|
| **This README** | All topic explanations (selectors through flaky-test prevention) |
| **[Labs/](Labs/README.md)** | Hands-on lab steps (**00–17**) |
| **`Project/`** | venv, `tests/`, config files |
| **`Docs/TRAINER_GUIDE.md`** | Trainer timetable and tips |

**Start here:** [Labs/00-Setup](Labs/00-Setup/README.md) → labs 01–17.

---

## Quick start

```bash
cd "Day 2 - Playwright-locators-interactions/Project"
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
Day 2 - Playwright-locators-interactions/
├── README.md              # Topics (this file)
├── Labs/                  # Lab instructions 00–17
├── Docs/                  # Trainer guide + folder template
└── Project/               # Runnable project (learners work here)
    ├── tests/
    ├── requirements.txt
    ├── pytest.ini
    ├── .gitignore
    └── venv/              # created locally
```

---

## Lab map

| Lab | Topic | Test file |
|-----|--------|-----------|
| [00](Labs/00-Setup/README.md) | Environment + Day 2 overview | — |
| [01](Labs/01-Css-Locators/README.md) | CSS selectors | `test_css_locators.py` |
| [02](Labs/02-Xpath-Locators/README.md) | XPath selectors | `test_xpath_locators.py` |
| [03](Labs/03-Recommended-Locators/README.md) | Role, label, expect | `test_recommended_locators.py` |
| [04](Labs/04-Data-Testid/README.md) | `data-testid` | `test_data_testid_locator.py` |
| [05](Labs/05-Click-Action/README.md) | Click + assertions | `test_click_action.py` |
| [06](Labs/06-Type-Fill/README.md) | `fill()` vs `type()` | `test_type_fill.py` |
| [07](Labs/07-Hover-Menu/README.md) | Hover menus | `test_hover.py` |
| [08](Labs/08-Select-Dropdown/README.md) | `<select>` options | `test_select_dropdown.py` |
| [09](Labs/09-Auto-Waiting/README.md) | Auto-wait (no sleep) | `test_auto_waiting.py` |
| [10](Labs/10-Navigation/README.md) | `goto()` + title | `test_navigation.py` |
| [11](Labs/11-Click-Navigation/README.md) | Link click + URL wait | `test_click_navigation.py` |
| [12](Labs/12-Explicit-Wait/README.md) | `wait_for()` states | `test_explicit_wait.py` |
| [13](Labs/13-Multiple-Tabs/README.md) | Two pages in one context | `test_multiple_tabs.py` |
| [14](Labs/14-New-Tab/README.md) | `context.expect_page()` | `test_new_tab.py` |
| [15](Labs/15-Popup/README.md) | `page.expect_popup()` | `test_popup.py` |
| [16](Labs/16-Dialog/README.md) | Alert / confirm dialogs | `test_dialog.py` |
| [17](Labs/17-Avoid-Flaky-Tests/README.md) | `expect()` over `sleep` | `test_avoid_flaky.py` |

---

## Topic 1: Selectors & locator strategy

### Selector vs locator

| Term | Meaning |
|------|---------|
| Selector | Pattern to find an element (`#loginBtn`, `//button`) |
| Locator | Playwright object that finds and **auto-waits** before actions |

```python
login_button = page.locator("#loginBtn")
login_button.click()  # waits until clickable
```

### CSS selectors

```python
page.locator("h1")
page.locator("#username")
page.locator(".login-button")
page.locator("input[name='email']")
```

| Selector | Meaning |
|----------|---------|
| `h1` | Tag |
| `#username` | ID |
| `.btn-primary` | Class |
| `input[name='email']` | Attribute |

### XPath

```python
page.locator("//h1")
page.locator("//button[text()='Login']")
```

Powerful but brittle when DOM depth changes — use sparingly.

### Recommended locators

```python
page.get_by_role("button", name="Login")
page.get_by_text("Welcome")
page.get_by_label("Email")
page.get_by_placeholder("Enter email")
page.get_by_test_id("save-button")
```

### Locator priority

```text
1. get_by_role()
2. get_by_label()
3. get_by_placeholder()
4. get_by_text()
5. CSS with stable id / data-testid
6. XPath only when needed
```

### Bad vs good

```python
# Bad — deep, structural
page.locator("div > div > div > button")

# Good — user-visible
page.get_by_role("button", name="Login")
```

---

## Topic 2: UI interactions + auto-waiting

### UI actions

| Action | Use case |
|--------|----------|
| `click()` | Buttons, links, checkboxes |
| `fill()` | Set input value quickly (preferred) |
| `type()` | Type character-by-character (keyboard events) |
| `hover()` | Menus, tooltips |
| `select_option()` | `<select>` dropdowns |
| `check()` / `uncheck()` | Checkboxes |

```python
page.get_by_role("button", name="Login").click()
page.locator("#email").fill("test@example.com")
page.locator("#country").select_option("in")
page.locator("#menu").hover()
```

### Auto-waiting

Before `click()`, Playwright waits until the element is:

- Attached to DOM
- Visible
- Stable (not animating)
- Enabled
- Able to receive events

You usually **do not** need `time.sleep(5)`.

---

## Topic 3: Navigation, windows & waits

### Navigation

```python
page.goto("https://example.com")
page.locator("a").click()
```

Navigation happens via URL, links, forms, redirects, new tabs, or popups.

### Wait strategies

**1. Auto-wait (default)**

```python
page.get_by_role("button", name="Submit").click()
expect(page.locator("#success")).to_be_visible()
```

**2. Explicit wait**

```python
page.wait_for_url("**/dashboard")
page.wait_for_load_state("networkidle")
page.locator("#success").wait_for(state="visible")
```

**3. Avoid hard wait**

```python
page.wait_for_timeout(5000)  # demo/debug only
```

Each `Page` is one tab or popup window.

---

## Topic 4: Multiple tabs

### Multiple pages in one context

```python
context = browser.new_context()
page1 = context.new_page()
page2 = context.new_page()
page1.goto("https://example.com")
page2.goto("https://www.python.org")
```

Each page is independent for navigation but shares context storage (cookies, etc.).

### New tab from link

```python
with context.expect_page() as new_page_info:
    page.get_by_text("Open Example").click()
new_page = new_page_info.value
new_page.wait_for_load_state()
```

Use **`context.expect_page()`** when any page in the context may open a new tab.

| API | Typical source |
|-----|----------------|
| `context.expect_page()` | `target="_blank"` link in same context |
| `page.expect_popup()` | `window.open()` from current page |

---

## Topic 5: Explicit waits

### Explicit wait API

```python
page.locator("#message").wait_for(state="visible")
page.locator("#spinner").wait_for(state="hidden")
```

States include: `attached`, `detached`, `visible`, `hidden`.

### Other explicit patterns

```python
page.wait_for_url("**/checkout")
page.wait_for_load_state("domcontentloaded")
page.wait_for_function("() => window.ready === true")
```

### When to use

- Custom UI that never triggers a standard action (e.g. polling panel)
- Coordinating with non-DOM conditions
- After navigation when you need a specific load state

---

## Topic 6: Popup handling

### Popup (`window.open`)

```python
with page.expect_popup() as popup_info:
    page.get_by_role("button", name="Open Popup").click()
popup = popup_info.value
popup.wait_for_load_state()
```

### JavaScript dialogs

Alert, confirm, prompt, and `beforeunload` must be handled or the action stalls:

```python
page.on("dialog", lambda dialog: dialog.accept())
page.get_by_role("button", name="Show Alert").click()
```

For confirm:

```python
def handle(dialog):
    assert dialog.message == "Are you sure?"
    dialog.accept()
page.on("dialog", handle)
```

---

## Topic 7: Avoiding flaky tests

### Bad pattern

```python
import time
time.sleep(5)
assert page.locator("#message").inner_text() == "Success"
```

Sleep is a fixed duration: too short → flaky; too long → slow.

### Better pattern

```python
page.get_by_role("button", name="Load").click()
expect(page.locator("#result")).to_have_text("Success")
```

`expect` polls until timeout with smart intervals.

### Guidelines

```text
Prefer locator over element handle
Prefer get_by_role over complex CSS
Prefer expect assertion over sleep
Prefer wait_for_url when navigation happens
Prefer expect_popup for popup
Prefer expect_page for new tab
Use data-testid for custom components
Avoid brittle XPath
Avoid fixed timeout
```

---

## Key ideas (summary)

- Prefer **locators** (`page.locator`, `get_by_role`) over one-shot element handles — they auto-wait and retry.
- Locator priority: `get_by_role` → `get_by_label` → `get_by_placeholder` → `get_by_text` → stable CSS/`data-testid` → XPath last.
- Use **`expect()`** assertions instead of `time.sleep()`.
- New tabs: `context.expect_page()`; popups: `page.expect_popup()`.

## References

- [Page API](https://playwright.dev/python/docs/api/class-page)
- [Pages & popups](https://playwright.dev/python/docs/pages)
- [Dialogs](https://playwright.dev/python/docs/dialogs)
