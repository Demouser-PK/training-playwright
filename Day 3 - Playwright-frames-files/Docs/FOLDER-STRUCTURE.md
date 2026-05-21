# Playwright Training — Standard Folder Structure

Use this layout for **every day** (Day 1, Day 2, …). Day 1 is the reference implementation.

## Naming convention

| Item | Rule | Example |
|------|------|---------|
| Day folder | `Day N - Topic-slug` | `Day 3 - Playwright-frames-files` |
| Lab folders | `NN-Kebab-Case` | `09-File-Upload` |
| Setup lab | `00-Setup` | `00-Setup` |
| Top-level dirs | `Labs`, `Project`, `Docs` (PascalCase) | — |
| Test files | `test_snake_case.py` | `test_iframe_text.py` |
| Theory | Single root `README.md` | Not scattered in `modules/` |

## Standard tree

```text
Day N - Topic-slug/
├── README.md
├── Labs/
│   ├── README.md
│   └── NN-…/README.md
├── Project/
│   ├── README.md
│   ├── tests/
│   ├── test-files/       # Day 3+ when needed
│   ├── downloads/        # Day 3+ when needed
│   ├── requirements.txt
│   ├── pytest.ini
│   └── venv/
└── Docs/
    ├── TRAINER_GUIDE.md
    └── FOLDER-STRUCTURE.md
```

## Commands (always from Project)

```bash
cd "Day N - …/Project"
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
playwright install
pytest tests/ -v
```

## Reference implementations

- [Day 1 — Playwright overview + setup](../../Day%201%20-%20Playwright-overview-setup/)
- [Day 2 — Locators & interactions](../../Day%202%20-%20Playwright-locators-interactions/)
- [Day 3 — Frames & files](../) (this day)
