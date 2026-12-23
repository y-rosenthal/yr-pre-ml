# What is Machine Learning?

*Prerequisite material for getting started*

The source of a free online book, a Jupyter Book. It teaches business students the NumPy and pandas that they
need before machine learning. Each chapter is a notebook that opens in Google Colab. One chapter shows how to run
the same code in Thonny and in other Python editors.

- The book: <https://y-rosenthal.github.io/yr-pre-ml/>
- License: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

## Layout

| Path | What it holds |
|---|---|
| `jb/_config.yml`, `jb/_toc.yml`, `jb/intro.md` | The Jupyter Book (v1) |
| `jb/_ext/yr_section_numbers.py` | An extension for the build: it numbers the sections of the Additions and Review pages (`9b.1.`) |
| `jb/_ext/yr_answers.py` | An extension for the build: on the website, it makes each answer and each "Going deeper" section a closed dropdown, and leaves out the cells `# Write your answer here`. It does not change the notebooks |
| `jb/_static/yr.js`, `jb/_static/yr.css` | The buttons of the dropdowns on the website ("Expand/Collapse", "Expand all", "Collapse all"), and their style |
| `jb/chapters/NN-short-name.ipynb` | The chapters, one notebook each, with no stored outputs; `.md` pages for the appendices without code |
| `data/` | The datasets (CSV files) and `make_data.py`, which makes them (except `stocks.csv`). The build copies the CSV files into the website (`data/NAME.csv`), for the book's download links. It also puts each chapter's code as a Python file for Thonny there (`scripts/NN-name.py`, written by `tools/make_scripts.py`), and the cheat sheet as a PDF (`pdf/cheat-sheet.pdf`, written by `tools/make_cheat_sheet_pdf.py`) |
| `tools/` | The checks (`check_notebooks.py`, `run_as_script.py`), the build (`build_book.sh`), `make_scripts.py`, which writes each chapter's code as a file for Thonny, `make_cheat_sheet_pdf.py`, which writes the cheat sheet page as a PDF to print (it holds the layout of the PDF's pages), and `nbtext.py` for drafting a chapter |
| `.claude/skills/` | The procedures, for people and AI agents: `notebook-conventions` (the rules of the chapters), `check-notebooks`, `build-book`, `add-page`, `deploy-book`, and the yrProject skills |
| `requirements.txt` | The Python packages: Colab's versions of the packages that the chapters use, and the tools that build the book |
| `.github/workflows/deploy-book.yml` | Checks, builds and publishes the book to GitHub Pages on every push to `main` |
| `docs/` | The project documents (a Quarto book: `quarto preview docs`). The plan for the book: `docs/PLANNING-v001.qmd` |

## Build and check the book on your computer

Use Python 3.11, 3.12 or 3.13 (Colab has 3.13; pandas 2.2.3 does not support 3.14).

```bash
python3 -m venv .venv && .venv/bin/pip install --no-cache-dir -r requirements.txt   # once
.venv/bin/python tools/check_notebooks.py       # static checks
.venv/bin/python tools/run_as_script.py         # every chapter as a Thonny script, and every answer
.venv/bin/python tools/make_scripts.py --out jb/_build/scripts-check --check   # each chapter's code file for Thonny runs
tools/build_book.sh                             # the website, in jb/_build/html/index.html
```

`tools/build_book.sh` also writes the cheat sheet's PDF (`jb/_build/html/pdf/cheat-sheet.pdf`), with the package
weasyprint. On Linux, weasyprint needs the system library Pango, which a desktop Ubuntu has
(`sudo apt install libpango-1.0-0 libpangoft2-1.0-0 libharfbuzz-subset0`). For macOS and Windows, see
<https://doc.courtbouillon.org/weasyprint/stable/first_steps.html>.

The `check-notebooks` and `build-book` skills give the details.

<!-- begin yrProject setup: written by yrProject.sh; "yrProject.sh update" replaces this block -->
**This repository uses yrProject** (yrProject v0.9.3; parts: rules, yrIssues, yrRenewals, docs, subjexts). yrProject is the templates and the tool that give a project one base for AI-assisted work (rules for AI agents, skills, hooks, GitHub issues for work to do later, project docs).
Its repository: https://github.com/y-rosenthal/yrProject (if the link does not open, the repository is private: ask the owner of this project).

- What yrProject is, which files come from it and which belong to this repository: `.yrProject/README.md`. Every
  file that yrProject installed starts with a comment that names yrProject. The tool `yrProject.sh` runs on the
  owner's computer; without it, all these files are ordinary files.
- The yrProject version and the installed parts (bash and git only): `bash .claude/skills/yrProject/scripts/yrProject-notice.sh facts`
<!-- end yrProject setup -->
