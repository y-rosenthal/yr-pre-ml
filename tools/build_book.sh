#!/usr/bin/env bash
# build_book.sh: build the book's website (Jupyter Book v1) into jb/_build/html, as the GitHub Action does.
# The build runs every notebook (jb/_config.yml: execute_notebooks: force). A warning fails the build.
#   tools/build_book.sh [--clean] [--open]
#   --clean     delete the old build first (do it after a change to jb/_toc.yml or jb/_config.yml)
#   --open      open jb/_build/html/index.html in the browser at the end
#   -h, --help  show this help and stop
# It uses the jb of .venv (see README.md), or of the environment in YR_PRE_ML_VENV, else the jb on PATH (as in the
# GitHub Action). It puts tools/localdata on PYTHONPATH, so the data URLs read the CSV files in data/
# (tools/localdata/sitecustomize.py).
# After the build, it copies data/*.csv into jb/_build/html/data/: the website then serves each data file at
# https://y-rosenthal.github.io/yr-pre-ml/data/NAME.csv, the address of the book's download links.
# It also writes each chapter's code as a Python file for Thonny into jb/_build/html/scripts/
# (tools/make_scripts.py): the website serves it at https://y-rosenthal.github.io/yr-pre-ml/scripts/NAME.py, the
# address of the link "Download the code of this chapter for Thonny" in each chapter.
# Last, it writes the cheat sheet as a PDF into jb/_build/html/pdf/ (tools/make_cheat_sheet_pdf.py): the website
# serves it at https://y-rosenthal.github.io/yr-pre-ml/pdf/cheat-sheet.pdf, the address of the link "Download the
# cheat sheet as a PDF" on the cheat sheet page. A problem with the PDF fails the build.
# Right after the build, it checks that the home page has exactly one button with the class primary-toggle, the
# button that hides the sidebar: with two, the theme's script connects only the hidden one, and the button that
# the reader sees does nothing (jb/_config.yml, navbar_persistent). Another count fails the build.
# It also checks the answers. In the built chapters, every answer of the notebooks (<details class="yr-answer">) must
# be a dropdown, no <details> block of an answer or of a "Going deeper" section may be left, and no code cell
# "# Write your answer here" may show (jb/_ext/yr_answers.py makes the dropdowns and leaves the cells out;
# jb/_static/yr.js and yr.css add and style their buttons). A difference fails the build.
set -euo pipefail
case "${1:-}" in -h|--help) sed -n '2,/^[^#]/{/^#/s/^# \{0,1\}//p}' "$0"; exit 0 ;; esac
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
VENV="${YR_PRE_ML_VENV:-$ROOT/.venv}"
JB="$VENV/bin/jb"
[ -x "$JB" ] || JB="$(command -v jb || true)"
[ -n "$JB" ] || { echo "build_book.sh: no jb in $VENV or on PATH: make the environment (README.md)" >&2; exit 2; }
CLEAN=0; OPEN=0
for arg in "$@"; do
  case "$arg" in
    --clean) CLEAN=1 ;;
    --open) OPEN=1 ;;
    *) echo "build_book.sh: unknown option $arg (--help)" >&2; exit 2 ;;
  esac
done
export PYTHONPATH="$ROOT/tools/localdata${PYTHONPATH:+:$PYTHONPATH}"
[ "$CLEAN" = 1 ] && "$JB" clean "$ROOT/jb"
"$JB" build "$ROOT/jb" -W -n --keep-going
TOGGLES="$(grep -o 'class="[^"]*primary-toggle' "$ROOT/jb/_build/html/intro.html" | wc -l)"
[ "$TOGGLES" -eq 1 ] || { echo "build_book.sh: the home page has $TOGGLES buttons with the class primary-toggle, not 1: the button that hides the sidebar does not work (jb/_config.yml, navbar_persistent)" >&2; exit 1; }
ANSWERS="$(cat "$ROOT"/jb/chapters/*.ipynb | grep -o 'details class=\\"yr-answer\\"' | wc -l || true)"
DROPDOWNS="$(cat "$ROOT"/jb/_build/html/chapters/*.html | grep -o 'class="dropdown yr-answer admonition"' | wc -l || true)"
LEFT="$(cat "$ROOT"/jb/_build/html/chapters/*.html | grep -c -e '<details class="yr-' -e '# Write your answer here' || true)"
[ "$ANSWERS" -eq "$DROPDOWNS" ] && [ "$LEFT" -eq 0 ] || { echo "build_book.sh: the notebooks have $ANSWERS answers, and the built chapters have $DROPDOWNS answer dropdowns and $LEFT lines with a <details> block or a cell '# Write your answer here': jb/_ext/yr_answers.py did not change every answer (jb/_config.yml, local_extensions)" >&2; exit 1; }
mkdir -p "$ROOT/jb/_build/html/data"
cp "$ROOT"/data/*.csv "$ROOT/jb/_build/html/data/"
PY="$VENV/bin/python"
[ -x "$PY" ] || PY="$(command -v python3 || command -v python)"
"$PY" "$ROOT/tools/make_scripts.py" --out "$ROOT/jb/_build/html/scripts"
"$PY" "$ROOT/tools/make_cheat_sheet_pdf.py" --out "$ROOT/jb/_build/html/pdf/cheat-sheet.pdf"
echo "The book: $ROOT/jb/_build/html/index.html"
[ "$OPEN" = 1 ] && xdg-open "$ROOT/jb/_build/html/index.html" >/dev/null 2>&1 || true
