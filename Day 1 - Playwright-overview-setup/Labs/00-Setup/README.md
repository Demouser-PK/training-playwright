# Lab 00 — Setup, Architecture & Playwright vs Selenium

| | |
|--|--|
| **Working directory** | `Project/` (for setup steps) |
| **Time** | ~55 minutes total |
| **Type** | Discussion + environment setup (no Playwright test yet) |

> **Theory reference:** [Topic 1](../../README.md#topic-1-playwright-architecture) and [Topic 2](../../README.md#topic-2-playwright-vs-selenium) in the day README.

---

## Part A — Architecture concept review (~10 min)

**Objective:** Map Playwright concepts before writing code.

### Exercise 1: Label the stack

For each action, write which layer is involved (API, Engine, Browser, Context, or Page):

| Action | Layer |
|--------|--------|
| `page.goto("https://example.com")` | |
| `browser.new_context()` | |
| `p.chromium.launch()` | |
| `page.locator("h1").inner_text()` | |
| `context.close()` | |

<details>
<summary>Answers</summary>

| Action | Layer |
|--------|--------|
| `page.goto(...)` | Page |
| `browser.new_context()` | Browser → Context |
| `p.chromium.launch()` | Browser (via engine) |
| `page.locator(...)` | Page |
| `context.close()` | Context |

</details>

### Exercise 2: Scenario design

A test must verify admin and normal user dashboards **at the same time**, using **one** browser process.

**Question:** Multiple browsers or multiple contexts? Why?

<details>
<summary>Answer</summary>

Use **multiple browser contexts** in one browser — isolated cookies and storage per context.

</details>

### Exercise 3: Draw the diagram

Redraw the architecture flow and add one example method per layer (`launch`, `new_context`, `goto`).

**Checkpoint:** Explain **browser**, **context**, and **page** in one sentence each.

---

## Part B — Playwright vs Selenium worksheet (~15 min)

### Fill in the blanks

1. Selenium typically requires a separate __________ for each browser brand.  
2. Playwright reduces flaky tests partly through built-in __________.  
3. Testing admin + student in one browser process fits Playwright __________.  

<details>
<summary>Answers</summary>

1. driver (or WebDriver)  
2. auto-waiting  
3. browser contexts  

</details>

### Scenario pick

Choose **Playwright**, **Selenium**, or **Either** (justify in one line):

| Scenario | Your choice | Reason |
|----------|-------------|--------|
| New Python team, React SPA, no Selenium grid | | |
| Huge legacy suite on Selenium Grid | | |
| Trace + screenshot on every CI failure | | |
| Safari only on real macOS hardware | | |

### Migration story (optional)

500 Selenium tests — would you rewrite all on day one? Write a 3-bullet incremental strategy.

**Sample:** New features → Playwright; stabilize critical paths; run both in CI until smoke parity.

**Checkpoint:** Name **two** advantages of Playwright for a new Python + SPA project.

---

## Part C — Project setup (~30 min)

**Objective:** Create the environment and verify the `Project/` folder layout.

### 1. Open the project folder

```bash
cd "Day 1 - Playwright-overview-setup/Project"
```

All **code** labs (01–12) run from **`Project/`**.

### 2. Virtual environment

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

Your shell prompt should show `(venv)`.

### 3. Install Python packages

```bash
pip install -r requirements.txt
```

Or manually:

```bash
pip install pytest playwright
```

### 4. Install browsers

```bash
playwright install
```

Faster option (Chromium only):

```bash
playwright install chromium
```

### 5. Verify toolchain

```bash
python --version    # 3.9+
pytest --version
playwright --version
```

### 6. Project layout

```text
Day 1 - Playwright-overview-setup/
├── README.md       # Topic theory
├── Labs/           # Lab steps (00–12)
├── Docs/
└── Project/        # ← you are here
    ├── tests/
    ├── screenshots/
    ├── requirements.txt
    ├── pytest.ini
    └── .gitignore
```

**Checklist:**

- [ ] `tests/` exists  
- [ ] `screenshots/` exists  
- [ ] `requirements.txt` present  
- [ ] `pytest.ini` present  
- [ ] Virtual environment created and activated  

```bash
mkdir screenshots
```

**PowerShell — verify layout:**

```powershell
Get-ChildItem -Name
```

### 7. Confirm pytest discovery

```bash
pytest --collect-only
```

You should see all tests under `tests/` listed.

### Troubleshooting

| Issue | Fix |
|-------|-----|
| `playwright: command not found` | Activate venv; `pip install playwright` |
| Browser download fails | Check proxy/firewall; retry `playwright install` |
| Wrong Python version | Use Python 3.9+ |
| Tests not found | Run commands from `Project/`, not the day folder root |

---

## Lab 00 completion checklist

- [ ] Part A: architecture exercises done  
- [ ] Part B: Selenium comparison worksheet done  
- [ ] Part C: venv active, packages installed, browsers installed  
- [ ] `pytest --collect-only` works from `Project/`  

**Next:** [Lab 01 — Pytest Basics](../01-Pytest-Basics/README.md)
