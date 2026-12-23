---
name: notebook-conventions
description: The rules for the book's chapter notebooks (jb/chapters/*.ipynb) and pages - audience, style, page structure, the Colab-first but Thonny-portable code, the answer and box formats, pandas 2 and 3. Load before you write, change or review any chapter.
user-invocable: true
argument-hint: "[jb/chapters/NN-name.ipynb]"
---

# The chapter notebooks: the rules

This file is **the one place for the rules of the chapters**. Other files point here. `tools/check_notebooks.py`
checks the rules that a script can check (its `--help` lists them).

## Files

- A chapter is a notebook, `jb/chapters/NN-short-name.ipynb`. `NN` gives the order of the files; it is **not**
  the chapter's number. Jupyter Book numbers the chapters itself, and `02b-decision-tree` is chapter 3, so from
  there on a chapter's number is one more than its `NN`: `11-new-columns-and-sorting` is chapter 12.
- **An Additions or Review page shows the number of its chapter and a letter** (the instructor, 2026-12-21, as
  in yrThinkPython): `# 9b. Additions: ...`, `# 12b. Review: ...`, `# 12c. Additions: ...`, with the letters b,
  c, ... in the order of `jb/_toc.yml`. The number is typed in the title, and `jb/_toc.yml` lists the page in a
  part of its own that is not numbered and has no caption, right after its chapter. So these pages take no
  number, and the chapters keep the numbers that they had when the book was made. The letter in a file name is
  only for the order (`11b-review` is page 12b). `tools/check_notebooks.py` works the numbers out from
  `jb/_toc.yml`, and checks the titles. It refuses an Additions or Review page in a numbered part.
- The sections of such a page get their numbers (`9b.1.`, `9b.2.`) when the book is built, from the extension
  `jb/_ext/yr_section_numbers.py`, which reads the number in the title. Do not type section numbers in headings. The notebook is the source: Colab opens it from GitHub, and the website is built from it.
  A page with no code (cheat sheet, further reading) is a markdown file, `jb/chapters/NN-short-name.md`.
- **The cheat sheet has a PDF to print** (the link "Download the cheat sheet as a PDF" under its title). The PDF
  is not in the repository: `tools/make_cheat_sheet_pdf.py` writes it from `jb/chapters/17-cheat-sheet.md` when the
  book is built. Change the page, never the PDF. A section of the page is `## Topic`, a line "Chapter N,
  [*Title*](link)", then a table with the columns `Form` and `Meaning`. After you add, remove or rename a section,
  change `SHEETS` in that script: it gives each page of the PDF its sections, its page direction, its columns and
  its text size (`--help` explains it). `tools/check_notebooks.py` refuses a section that `SHEETS` does not have.
  Then make the PDF and look at its pages (`build-book` skill): a line `note:` means that a sheet no longer fits
  on one page.
- **Never rename a published page.** Colab links and subjexts marks use its address.
- Every page is in `jb/_toc.yml`, in a part with a topic name.
- The notebooks have **no stored outputs** (`"outputs": []`, `"execution_count": null`). The build runs them.
- nbformat 4.5; every cell has a unique id of 8 hexadecimal characters; code cells have `"metadata": {"tags": [...]}`.
- To write or rewrite a whole chapter, draft it as a text file outside the repository and convert it:
  `python tools/nbtext.py to-ipynb DRAFT.txt jb/chapters/NN-name.ipynb` (`--help` gives the text format;
  `to-text` goes back). For a small change, edit the cell (Jupyter, or the NotebookEdit tool). Never hand-edit the
  JSON with sed.

## Audience and style

- **Readers:** business students who finished basic Python (*Think Python*): variables, lists, loops, `if`,
  functions, dictionaries. They know no statistics beyond an average, and no NumPy or pandas before this book.
- **The tone of *Think Python*:** short paragraphs, "we", friendly and plain English, concrete business examples
  (customers, stores, sales, prices). Short sentences. Define every new term the first time you use it.
- **One new idea per section.** Show a small example first, then state the general rule.
- Use only what the earlier chapters taught (the outline in `docs/PLANNING-v001.qmd`, "The book's content").
  If a page must use something new, say so ("we explain this in the chapter *Filtering rows*").
- **No timing:** no dates, semesters, course sections or lecture numbers. Not "in Lecture 3", not "this week".
- Write new text. **Never copy text** from McKinney's or VanderPlas's books (NoDerivatives licenses). The NumPy and
  pandas documentation (BSD) and Downey's *Elements of Data Science* (CC BY-NC-SA) may be adapted, with a link.
- When the text gives a chapter's number, give the number on the website ("Chapter 9b"), in the form
  `Chapter 9b, [*Title*](link)`: `tools/check_notebooks.py` checks the number in this form. The title in a link has
  no number.
- Name another chapter by its title in italics: "the chapter *Filtering rows*". Link the first mention of a
  title in each markdown cell (in each section of a `.md` page). Give the full website address, so that the link
  also works in Colab:
  `[*Filtering rows*](https://y-rosenthal.github.io/yr-pre-ml/chapters/10-filtering-rows.html)`
  (`tools/check_notebooks.py` checks that the page exists).
- **Write a dollar sign in text as `\$`**: the source of "the price is $19.99" is `the price is \$19.99`. The
  website and Colab show the text between two plain `$` signs as a mathematical formula: "$5 and $7" loses its
  dollar signs and its spaces. A dollar sign inside code (`` `...` `` or a ```` ``` ```` block, for example an
  f-string) stays plain. The book has no formulas: write a formula in words, such as *spending = a + b × visits*.
  `tools/check_notebooks.py` reports a plain `$` in text.
- A word that the book defines also goes into the glossary (`jb/chapters/20-glossary.md`), in alphabetical order,
  with the chapter that explains it.

## The structure of a chapter

1. **The first cell** (markdown): the title line `# Title` (no number; an Additions or Review page: `# 9b. Additions: Topic`), a blank line, the Colab badge for this
   notebook, a blank line, the download link to the chapter's code for Thonny, a blank line, one or two sentences
   that say what the chapter is about, and the learning goals:

   ```markdown
   # Filtering rows

   [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/y-rosenthal/yr-pre-ml/blob/main/jb/chapters/10-filtering-rows.ipynb)

   <a href="https://y-rosenthal.github.io/yr-pre-ml/scripts/10-filtering-rows.py" download>Download the code of this chapter for Thonny</a> (a `.py` file)

   A manager rarely wants every row. ...

   **In this chapter, you will learn to:**

   - ...
   ```

   The file behind the download link is not in the repository. `tools/make_scripts.py` writes it from the
   notebook, and the build puts it into the website (`build-book` skill). It holds the code cells in order, ready
   for Thonny: the last expression of a cell is inside `print()`, the statement that raises an error on purpose
   is commented out, and the headings are comments. `tools/check_notebooks.py` checks the link.
2. **The first code cell:** every import of the chapter (`import numpy as np`, `import pandas as pd`,
   `import matplotlib.pyplot as plt`, the scikit-learn imports), and `DATA_URL` if the chapter reads data:

   ```python
   DATA_URL = "https://raw.githubusercontent.com/y-rosenthal/yr-pre-ml/main/data/"
   ```

   Read data in a later cell: `sales = pd.read_csv(DATA_URL + "sales.csv")`.
3. **Sections** (`##`), each with one idea: a short explanation, a small code cell, its output, then what the
   output shows. Keep code cells short (1 to 6 lines, usually). Every cell runs after the cells above it, in order.
4. **Boxes** are block quotes with one of these four labels (they look right on the website and in Colab):

   ```markdown
   > **Try it:** change `0.2` to `0.5` and run the cell again. What changes?

   > **Common mistake:** writing `df["Region"]` when the column is `region`. Column names are case-sensitive.

   > **In Thonny:** the last line of a cell shows its value only in Colab. In Thonny, write `print(sales.head())`.

   > **Note:** ...
   ```

   Do not use MyST directives (`:::{note}`, `{admonition}`) or `<div>` boxes: Colab shows them as raw text.
   The chapters before *Series and DataFrames* have an "In Thonny" box at the first cell whose last line shows a
   value.
   **"Going deeper"** is a collapsed section, for an explanation that a curious student may want and that the
   chapter does not need (the instructor, 2026-12-16). The student clicks on its title to open it. Keep the blank
   lines, as in an answer:

   ````markdown
   <details class="yr-deeper">
   <summary>Going deeper: why does <code>iloc</code> need <code>.to_numpy()</code> here?</summary>

   The explanation, with code blocks if it needs them.

   </details>
   ````

   Do not use the class `yr-answer` for it: the subjexts tutor does not see the answers, but it may see this text.
   `tools/run_as_script.py` runs its `python` blocks, as it does for an answer.
5. `## Summary`: a short list of what the chapter taught, with the code forms.
6. `## Further reading` (optional): one to three links, never needed for the chapter.
7. `## Practice questions`: about six to ten questions, in this order: Easy, Medium, Hard, and at most one
   Challenge. Each question is one markdown cell with its answer, followed by an empty code cell for the student:

   ````markdown
   ### Question 3 (Medium)

   Which stores sold more than 100 units on one day? ...

   <details class="yr-answer">
   <summary>Answer</summary>

   One or two sentences that explain the answer.

   ```python
   big = sales[sales["units"] > 100]
   big["store"].unique()
   ```

   </details>
   ````

   The code cell after it holds only `# Write your answer here`: in Colab, the student writes an answer there.
   Keep the blank lines exactly as shown: they let the website and Colab format the text inside. On the website
   and in Colab the answer stays closed until the student clicks "Answer". The subjexts tutor does not see the
   answers.
   **On the website, each answer and each "Going deeper" section is a closed dropdown** (the instructor,
   2026-12-23: the same look and buttons as in yrThinkPython). It is a box with a title bar. The title bar has
   the button "Expand/Collapse", and on an answer also "Expand all" and "Collapse all", which open or close all
   the answers of the page. The website does not show the cells `# Write your answer here`: a reader cannot type
   in them there. The build does both, and does not change the notebook: `jb/_ext/yr_answers.py` changes each
   `<details>` block into a MyST dropdown and leaves the cells out, and `jb/_static/yr.js` and `jb/_static/yr.css`
   add and style the buttons. So write `<details>` blocks in the notebooks, never a MyST dropdown: Colab shows a
   MyST directive as raw text. When the text of a page names the empty cell, say "in Colab" ("in Colab, in the
   empty cell under it"): the website has no such cell. `tools/build_book.sh` fails the build when a built
   chapter has an answer that is not a dropdown.
   `tools/run_as_script.py` runs the code of every answer after the chapter's code, in a copy of the chapter's
   variables: an answer may use the chapter's variables, and must define everything else that it uses. An answer
   must not need the output of another answer.

## Code that runs in Colab and in Thonny

The book is Colab-first. The only changes a Thonny user makes are "wrap the last line in `print()`" and "leave
out the line `%%expect_error`". So:

- A bare expression on the last line of a cell, to show its value, is fine (Colab shows it). Do not end a line
  with `;` to hide a value.
- **Do not end a cell, or the code of an answer, with a bare `model.fit(...)`.** `fit` returns the model, and a
  notebook shows it under the cell as a blue box with the model's name, which confuses readers (the instructor,
  2026-12-02). End the cell with another line: `print("fit worked")`, or the line that uses the model. A cell
  tagged `raises-exception` may end with `fit`: it shows the error. `tools/check_notebooks.py` checks this.
- No `%` or `!` lines, except `%%expect_error` (below) (no `!pip install`: Colab has numpy, pandas, scikit-learn and matplotlib), no
  `google.colab`, no `files.upload()`, no `display()`, no `input()`.
- Data comes only from `DATA_URL + "NAME.csv"` (the files in `data/`, described in
  `jb/chapters/18-datasets.md`), never from a local or Google Drive path. A local path may appear in a markdown
  code block (not run), for example in the chapter about Thonny.
- **Links to a data file** (not for code: the code reads `DATA_URL + "NAME.csv"`). Near **every** code cell that
  reads a data file (in the text right before or right after the cell), and in `jb/chapters/18-datasets.md`, give
  two links, so that students can look at the file and keep a copy. Where the chapter does not introduce the
  file, one line is enough:
  `> **Note:** the data file: [download sales.csv](...), or [view sales.csv on GitHub](...) as a table.`
  The two links are
  the download link `https://y-rosenthal.github.io/yr-pre-ml/data/NAME.csv` (the build copies `data/*.csv` into
  the website) and the view link `https://github.com/y-rosenthal/yr-pre-ml/blob/main/data/NAME.csv` (GitHub shows
  the file as a table). Do not give `DATA_URL` or a `raw.githubusercontent.com` address as a link to click: the
  folder address gives a 404, and a raw file opens as plain text. `tools/check_notebooks.py` checks that the
  links name a file in `data/`, and that the download link is near each cell that reads the file.
- **Charts:** end every chart cell with `plt.show()`. In Thonny, the chart opens in a window, and the program
  waits until the window is closed.
- **An error on purpose:** give the code cell the tag `raises-exception` (in a draft: `%% code
  tags=raises-exception`), and make `%%expect_error` its first line. Jupyter and the build obey the tag, but Colab
  does not: without the line, Colab's "Run all" stops at the error and does not run the cells after it (the
  instructor, 2026-12-07). The line is a cell magic, as in yrThinkPython: it runs the cell's code, the error
  message shows, and the cell itself ends without an error. A chapter with such a cell has a setup cell as its
  first code cell, which defines the magic, and a markdown cell before it, which explains it (copy both from
  `jb/chapters/03-lists-and-arrays.ipynb`). A Thonny user leaves the line `%%expect_error` out. Then explain the
  last line of the error message. Keep such cells few. `tools/check_notebooks.py` checks the line and the setup
  cell; `tools/run_as_script.py` leaves the line out.
- **No regular expressions:** they are beyond the scope of the book (the instructor, 2026-12-16). Always write
  `.str.contains("text", regex=False)`. `.str.replace()` searches for plain text by default, so it needs no
  `regex=`. The chapter *Additions: text methods and categorical data* has the one note about regular expressions,
  with a link for students who want to learn them.
- **Randomness:** give every random step a seed (`random_state=42`, `np.random.default_rng(42)`), so the output on
  the website is the output students get.
- **What the reader sees** is the notebook form of a value, not its `print()` form: an array shows as
  `array([20. ,  8.5])`, a NumPy number as `np.int64(9012)` or `np.float64(12.0)` (also a pandas result such as
  `sales["units"].sum()`), a dtype as `dtype('float64')`. `tools/run_as_script.py -v` prints the `print()` form
  (what a Thonny script shows; Thonny's Shell shows the notebook form). Text that quotes an output must match the notebook form: look at the built page.
- **Small outputs:** show at most about 10 rows (`head()`), and tables of about six columns, so they fit in 80
  characters (Thonny's Shell).

## pandas 2 and pandas 3

Colab has pandas 2.2. A student who installs the newest pandas in Thonny gets pandas 3. The code must work in both
(the build checks both versions):

- Change values only with `df.loc[mask, "col"] = value` or `df["col"] = ...`. Never chained assignment
  (`df[mask]["col"] = value`): it changes nothing in pandas 3.
- No `inplace=True`. Write `df["col"] = df["col"].fillna(value)` and `df = df.dropna()`.
- Text columns have the dtype `object` in pandas 2 and `str` in pandas 3. When the text names the dtype, name
  both: "`object` (or `str` in pandas 3)". Do not write code that tests the dtype name.
- Before `mean()` or `sum()` over a whole DataFrame or a `groupby`, select the number columns
  (`sales.groupby("store")["units"].sum()`), or pass `numeric_only=True`.
- Do not use removed or deprecated features: `append`, `applymap`, `fillna(method=...)`, `swapaxes`.

## After you write or change a chapter

1. `python tools/check_notebooks.py` must print `OK`.
2. `.venv/bin/python tools/run_as_script.py jb/chapters/NN-name.ipynb` must print `OK` (the Thonny check and the
   answers check), and so must `.venv/bin/python tools/make_scripts.py --out jb/_build/scripts-check --check
   jb/chapters/NN-name.ipynb` (the file of the download link runs).
3. `tools/build_book.sh` must build the book with no warning. Look at the page in `jb/_build/html/chapters/`.
