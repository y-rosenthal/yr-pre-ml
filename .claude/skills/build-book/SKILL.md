---
name: build-book
description: Build the book's website locally (the same build as the GitHub Action) and look at a page. Use when asked to build, preview or render the book, to see how a page looks, or to reproduce a failed build of the GitHub Action.
user-invocable: true
argument-hint: "[--clean] [--open]"
---

# Build the book locally

```bash
tools/build_book.sh            # add --clean after a change to jb/_toc.yml or jb/_config.yml; --open opens the browser
```

- It runs `jb build jb -W -n --keep-going` with the `.venv` (README.md, "Build the book on your computer"), and
  with `tools/localdata` on `PYTHONPATH`, so the data URLs read the files in `data/`: a new or changed CSV file
  works before it is pushed.
- The build runs every notebook (`execute_notebooks: force`). A cell that raises an error, without the tag
  `raises-exception` and the first line `%%expect_error` (`notebook-conventions` skill), stops the build; the log of the failed notebook is in `jb/_build/html/reports/`.
- **A warning fails the build** (`-W`). Fix it. The usual causes: a page that is not in `jb/_toc.yml`, a file in
  `jb/_toc.yml` that does not exist, a broken link to a section, a markdown cell with an unclosed code block.
- After the build, the script copies `data/*.csv` into `jb/_build/html/data/`. The website serves them at
  `https://y-rosenthal.github.io/yr-pre-ml/data/NAME.csv`: the book's download links use that address. It also runs
  `tools/make_scripts.py`, which writes each chapter's code as a Python file for Thonny into
  `jb/_build/html/scripts/`: the link "Download the code of this chapter for Thonny" in each chapter uses
  `https://y-rosenthal.github.io/yr-pre-ml/scripts/NN-name.py`. Last, it runs `tools/make_cheat_sheet_pdf.py`,
  which writes the cheat sheet page as a PDF into `jb/_build/html/pdf/cheat-sheet.pdf`: the link "Download the
  cheat sheet as a PDF" on that page uses `https://y-rosenthal.github.io/yr-pre-ml/pdf/cheat-sheet.pdf`. A plain
  `jb build jb` does none of the three, so build with the script.
- **The cheat sheet's PDF.** To make only the PDF (seconds): `.venv/bin/python tools/make_cheat_sheet_pdf.py`. It
  prints `OK` and the number of pages. Each page of the PDF has its own page direction, columns and text size:
  the list `SHEETS` in the script (its `--help` explains it). A line `note:` names a sheet that takes more than
  one page: change `SHEETS`. To look at the pages as pictures:
  `pdftoppm -r 110 -png jb/_build/html/pdf/cheat-sheet.pdf jb/_build/cheat-sheet-page`. The script needs the
  package weasyprint (`requirements.txt`) and, on Linux, the system library Pango (`--help` names the packages).
- The result is `jb/_build/html/index.html`; a chapter is `jb/_build/html/chapters/NN-name.html`. To check that a
  change is there: `grep -c "a phrase" jb/_build/html/chapters/NN-name.html`.
- Right after the build, the script checks that the home page has exactly one button with the class
  `primary-toggle`, the button that hides the sidebar (the three lines at the top of the text). With two, the
  theme's script connects only the hidden one, and the button that the reader sees does nothing. The option
  `html_theme_options: navbar_persistent: []` in `jb/_config.yml` keeps it at one (`docs/PLANNING-v001.qmd`, D15).
  If the check fails after a new theme version, read how that version makes its top bar, and test the button in
  a browser at a wide and at a narrow window.
- The script also checks the answers in the built chapters: each answer of the notebooks
  (`<details class="yr-answer">`) is a dropdown, no `<details>` block of an answer or of a "Going deeper" section
  is left, and no cell `# Write your answer here` shows. `jb/_ext/yr_answers.py` makes the dropdowns when the book
  is built, and `jb/_static/yr.js` and `jb/_static/yr.css` add and style their buttons ("Expand/Collapse",
  "Expand all", "Collapse all"); `jb/_config.yml` loads the extension (`docs/PLANNING-v001.qmd`, D16). To test the
  buttons, serve the built book (`.venv/bin/python -m http.server 8765 --directory jb/_build/html`) and open a
  chapter in a browser: the buttons need the script of sphinx-togglebutton, which the build puts on every page.
- A full build takes about a minute. Never commit `jb/_build/` (git ignores it).

Run the checks first (`check-notebooks` skill). Publishing is the `deploy-book` skill.
