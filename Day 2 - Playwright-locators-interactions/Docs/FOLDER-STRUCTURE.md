# Playwright Training — Standard Folder Structure

Use this layout for **every day** (Day 1, Day 2, …). Day 1 is the reference implementation.

## Naming convention

| Item | Rule | Example |
|------|------|---------|
| Day folder | `Day N - Topic-slug` | `Day 2 - Playwright-locators-interactions` |
| Lab folders | `NN-Kebab-Case` | `03-Recommended-Locators` |
| Setup lab | `00-Setup` includes optional concept sections | `00-Setup` |
| Top-level dirs | `Labs`, `Project`, `Docs` (PascalCase) | — |
| Test files | `test_snake_case.py` | `test_css_locators.py` |
| Theory | Single root `README.md` | Not scattered in `modules/` |

## Standard tree

```text
Day N - Topic-slug/
├── README.md                 # All topics + concept exercises (theory only)
├── Labs/
│   ├── README.md             # Lab index + run instructions
│   ├── 00-Setup/
│   │   └── README.md         # concepts + venv, pip, playwright install
│   ├── 01-…/
│   │   └── README.md         # Lab steps
│   └── NN-…/
├── Project/                  # Learners run commands here
│   ├── README.md
│   ├── tests/
│   ├── requirements.txt
│   ├── pytest.ini
│   ├── .gitignore
│   └── venv/                 # local only, not committed
└── Docs/
    ├── TRAINER_GUIDE.md
    └── FOLDER-STRUCTURE.md   # this file (copy to new days)
```

## Responsibilities

| Path | Contains | Does not contain |
|------|----------|------------------|
| Root `README.md` | Concepts, diagrams, comparison tables | Step-by-step lab commands |
| `Labs/*/README.md` | Objectives, steps, checkpoints, extensions | Long theory (link to root README) |
| `Project/tests/` | Executable pytest code | Markdown instructions |
| `Docs/` | Trainer timing, troubleshooting | Student-facing labs |

## Commands (always from Project)

```bash
cd "Day N - …/Project"
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
playwright install
pytest tests/ -v
```

## Migrating an old `dayNN-…` folder

1. Create `Day N - …/` with `Labs`, `Project`, `Docs`.  
2. Merge all `modules/*/README.md` → root `README.md`.  
3. Merge all `modules/*/LAB.md` → `Labs/NN-…/README.md`.  
4. Move `tests/`, `requirements.txt`, `pytest.ini`, outputs → `Project/`.  
5. Delete old `modules/` and duplicate `dayNN` folder.  
6. Update course `README.md` index.

## Reference implementations

- [Day 1 — Playwright overview + setup](../../Day%201%20-%20Playwright-overview-setup/)
- [Day 2 — Locators & interactions](../) (this day)
