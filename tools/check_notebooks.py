"""check_notebooks.py: the static checks of the book (fast; the standard library only; runs no notebook).

Usage: python tools/check_notebooks.py [NOTEBOOK ...] [-h | --help]

Without arguments it checks every page in jb/chapters/ and the table of contents. It prints OK, or one line for
each problem (exit status 1). The rules are in .claude/skills/notebook-conventions/SKILL.md.

For each notebook (jb/chapters/*.ipynb):
  - valid JSON, nbformat 4.5 or later, a kernelspec;
  - every cell has an id of 8 hexadecimal characters, and the ids are different;
  - no stored outputs: every code cell has "outputs": [] and "execution_count": null;
  - the first cell is markdown; its first line is "# TITLE". An Additions or Review page (a page in a part of
    jb/_toc.yml that is not numbered and has no caption, right after its chapter) has its number in the title:
    the number of its chapter and a letter b, c, ... in the order of jb/_toc.yml ("# 9b. TITLE"). No other
    notebook has a number in its title: Jupyter Book numbers the chapters of the numbered parts. A page whose
    title is "Additions: ..." or "Review: ..." must be such a page: in a numbered part it would take a chapter
    number and move the numbers of all the later chapters. It
    has the "Open in Colab" badge with the link to this notebook on main (BADGE below), and the download link to the chapter's code for Thonny (SCRIPT_LINK
    below; tools/make_scripts.py writes that file, and the build puts it into the website);
  - portability (Colab-first, but the code also runs in Thonny): no line that starts with % or ! (except the
    first line %%expect_error of a cell tagged raises-exception), no
    google.colab, no display(, no files.upload, no input(); read_csv reads only DATA_URL + "NAME.csv" or the
    full data URL; DATA_URL is DATA_PREFIX; each data file that a notebook reads exists in data/ (except in a cell tagged raises-exception, which may
    misspell a file name on purpose); a download link to the data file (SITE + "data/NAME.csv") is near the cell
    that reads it: in the markdown cells between the code cell before it and the code cell after it;
  - every <details> block is an answer (<details class="yr-answer"> with <summary>Answer</summary>) or a "Going
    deeper" section (<details class="yr-deeper"> with <summary>Going deeper: ...</summary>), and has a closing
    </details>;
  - a cell tagged raises-exception is a code cell; its first line is %%expect_error, and a code cell before it
    defines that cell magic (def expect_error): without the line, Colab's "Run all" stops at the error;
  - no code cell and no answer ends with a bare model.fit(...) (except a cell tagged raises-exception): a
    notebook shows the model that fit returns as a blue box under the cell, which confuses readers. End the cell
    with another line, for example print("fit worked").
For every page (notebooks and .md files in jb/chapters/, and jb/intro.md): no timing in the book (the words
"lecture" and "semester", or a season with a year); a link into the book's website (SITE + "chapters/NAME.html")
names a page that exists; a link to a data file on the website (SITE + "data/NAME.csv", the download links) or
on GitHub (DATA_VIEW + "NAME.csv") names a file in data/; the page is in jb/_toc.yml; every dollar sign in the text is written \\$ (the website
and Colab show the text between two plain $ signs as a mathematical formula, so "$5 and $7" loses its dollar
signs and its spaces). A dollar sign inside code (`...` or a ``` block) stays plain.
A chapter number in the form "Chapter 9b, [*TITLE*](link to the page)" is the page's number on the website (worked
out from jb/_toc.yml; it is not the NN of the file name).
For jb/_toc.yml: every file that it names exists.
For jb/_config.yml: it loads the extension yr_section_numbers (jb/_ext/), which numbers the sections of the
Additions and Review pages ("9b.1."), and the extension yr_answers (jb/_ext/), which makes each answer a closed
dropdown on the website; jb/_static/yr.js and jb/_static/yr.css, which add and style the buttons of the dropdowns,
exist.
For the cheat sheet (jb/chapters/17-cheat-sheet.md): it has the download link to its PDF (PDF_LINK below);
tools/build_book.sh runs tools/make_cheat_sheet_pdf.py, which writes that file into the website; and every "## "
section of the page is in SHEETS, the layout of the PDF in that script (and the other way around).
For the scripts in tools/ and data/: each has --help (it runs them with --help), except the files that are only
imported (NO_HELP).
"""
import ast
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHAPTERS = ROOT / "jb" / "chapters"
TOC = ROOT / "jb" / "_toc.yml"
DATA_PREFIX = "https://raw.githubusercontent.com/y-rosenthal/yr-pre-ml/main/data/"
SITE = "https://y-rosenthal.github.io/yr-pre-ml/"
CHAPTER_NUMBER = re.compile(r"[Cc]hapter (\w+), \[\*[^*]+\*\]\(" + re.escape(SITE) + r"chapters/([\w.-]+?)\.html\)")
SITE_LINK = re.compile(re.escape(SITE) + r"chapters/([\w.-]+?)\.html")
DATA_VIEW = "https://github.com/y-rosenthal/yr-pre-ml/blob/main/data/"
DATA_LINK = re.compile("(?:" + re.escape(SITE + "data/") + "|" + re.escape(DATA_VIEW) + r")([\w.-]*\w)")
COLAB = "https://colab.research.google.com/github/y-rosenthal/yr-pre-ml/blob/main/jb/chapters/"
BADGE = "[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](" + COLAB + "{name})"
SCRIPT_LINK = '<a href="' + SITE + 'scripts/{stem}.py" download>'
SECTION_NUMBERS = "yr_section_numbers: ./_ext"
ANSWERS_EXT = "yr_answers: ./_ext"
CHEAT_SHEET = CHAPTERS / "17-cheat-sheet.md"
PDF_TOOL = "make_cheat_sheet_pdf.py"
PDF_LINK = '<a href="' + SITE + 'pdf/cheat-sheet.pdf" download>'
NO_HELP = {"tools/localdata/sitecustomize.py"}
TIMING = re.compile(r"\b(lectures?|semesters?|(fall|spring|summer|winter)\s+(term\s+)?20\d\d)\b", re.IGNORECASE)
FENCE = re.compile(r"[ \t>]*(`{3,}|~{3,})")
CODE_SPAN = re.compile(r"(?<!`)(`+)(?!`)(.+?)(?<!`)\1(?!`)", re.DOTALL)
PLAIN_DOLLAR = re.compile(r"(?<!\\)\$")
ANSWER = re.compile(r'<details class="yr-(?:answer|deeper)">(.*?)</details>', re.DOTALL)
ANSWER_TAG, DEEPER_TAG = '<details class="yr-answer">', '<details class="yr-deeper">'
ANSWER_CODE = re.compile(r"```python\n(.*?)```", re.DOTALL)
READ_CSV = re.compile(r"read_csv\(\s*([^,)]*)")
DATA_FILE = re.compile(r"""DATA_URL\s*\+\s*["']([^"']+)["']""")
NOT_PORTABLE = [(re.compile(r"google\.colab"), "google.colab"), (re.compile(r"\bdisplay\("), "display("),
                (re.compile(r"files\.upload"), "files.upload"), (re.compile(r"\binput\("), "input(")]


def ends_with_fit(code):
    """True when the last statement of the code is a bare call of a method named fit."""
    try:
        body = ast.parse(code).body
    except SyntaxError:
        return False
    last = body[-1] if body else None
    return (isinstance(last, ast.Expr) and isinstance(last.value, ast.Call)
            and getattr(last.value.func, "attr", "") == "fit")


def nearby_text(cells, i):
    """The text of the markdown cells around the code cell I: back to the code cell before, on to the one after."""
    text, j = [], i - 1
    while j >= 0 and cells[j].get("cell_type") != "code":
        text.append("".join(cells[j].get("source", [])))
        j -= 1
    j = i + 1
    while j < len(cells) and cells[j].get("cell_type") != "code":
        text.append("".join(cells[j].get("source", [])))
        j += 1
    return "\n".join(text)


def check_notebook(path, problems):
    rel = path.relative_to(ROOT).as_posix()
    try:
        nb = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as err:
        problems.append(f"{rel}: not valid JSON ({err})")
        return
    if nb.get("nbformat") != 4 or nb.get("nbformat_minor", 0) < 5:
        problems.append(f"{rel}: nbformat must be 4.5 or later")
    if "kernelspec" not in nb.get("metadata", {}):
        problems.append(f"{rel}: no kernelspec in the notebook metadata")
    cells = nb.get("cells", [])
    if not cells:
        problems.append(f"{rel}: no cells")
        return
    ids = [c.get("id", "") for c in cells]
    for i, cid in enumerate(ids):
        if not re.fullmatch(r"[0-9a-f]{8}", cid or ""):
            problems.append(f"{rel}: cell {i}: the id {cid!r} is not 8 hexadecimal characters")
    if len(set(ids)) != len(ids):
        problems.append(f"{rel}: two cells have the same id")
    first = cells[0]
    first_src = "".join(first.get("source", []))
    if first.get("cell_type") != "markdown" or not re.match(r"# \S", first_src):
        problems.append(f'{rel}: the first cell must be markdown and start with "# TITLE"')
    number = chapter_numbers().get(path.stem, "")
    numbered_title = re.match(r"# (\d+[a-z]?)\. ", first_src)
    if number and not number.isdigit():
        if not numbered_title or numbered_title.group(1) != number:
            problems.append(f'{rel}: jb/_toc.yml makes this page {number}, so the title must start with '
                            f'"# {number}. "')
        if SECTION_NUMBERS not in (ROOT / "jb" / "_config.yml").read_text(encoding="utf-8"):
            problems.append(f"jb/_config.yml: sphinx: local_extensions must load {SECTION_NUMBERS}, or the sections "
                            f"of {rel} get no numbers")
    elif re.match(r"# (\d+[a-z]?\. )?(Additions|Review):", first_src):
        problems.append(f"{rel}: an Additions or Review page must not take a chapter number: in jb/_toc.yml, put it "
                        "in a part of its own that is not numbered and has no caption, right after its chapter, "
                        'and start its title with the number of that chapter and a letter ("# 9b. ")')
    elif numbered_title:
        problems.append(f"{rel}: no number in the title (Jupyter Book numbers the chapter): "
                        f"{first_src.splitlines()[0]}")
    if BADGE.format(name=path.name) not in first_src:
        problems.append(f"{rel}: the first cell has no Colab badge for this notebook: {BADGE.format(name=path.name)}")
    if SCRIPT_LINK.format(stem=path.stem) not in first_src:
        problems.append(f"{rel}: the first cell has no download link to the chapter's code for Thonny: "
                        + SCRIPT_LINK.format(stem=path.stem) + "...</a>")
    for i, cell in enumerate(cells):
        src = "".join(cell.get("source", []))
        tags = cell.get("metadata", {}).get("tags", [])
        if cell.get("cell_type") == "code":
            if "raises-exception" not in tags:
                near = nearby_text(cells, i)
                for name in sorted(set(DATA_FILE.findall(src))):
                    if SITE + "data/" + name not in near:
                        problems.append(f"{rel}: cell {i}: no download link to {name} near the cell that reads it "
                                        f"({SITE}data/{name}, in the text right before or after the cell)")
            if cell.get("outputs") or cell.get("execution_count") is not None:
                problems.append(f"{rel}: cell {i}: stored outputs or an execution count (clear them)")
            if "raises-exception" not in tags and ends_with_fit(src):
                problems.append(f"{rel}: cell {i}: the cell ends with a bare fit(...), which shows a blue box: "
                                "end it with another line")
            body = src
            if "raises-exception" in tags:
                if src.split("\n")[0].strip() != "%%expect_error":
                    problems.append(f"{rel}: cell {i}: a cell tagged raises-exception starts with the line "
                                    "%%expect_error (without it, Colab's \"Run all\" stops at the error)")
                else:
                    body = src.split("\n", 1)[1] if "\n" in src else ""
                    if not any(c.get("cell_type") == "code" and "def expect_error(" in "".join(c.get("source", []))
                               for c in cells[:i]):
                        problems.append(f"{rel}: cell {i}: no setup cell before it defines %%expect_error")
            for line in body.split("\n"):
                if line.lstrip().startswith(("%", "!")):
                    problems.append(f"{rel}: cell {i}: a magic or shell line does not run in Thonny: {line.strip()}")
            for pattern, what in NOT_PORTABLE:
                if pattern.search(src):
                    problems.append(f"{rel}: cell {i}: {what} does not run in Thonny, or not in the build")
            for arg in READ_CSV.findall(src):
                arg = arg.strip()
                if not (arg.startswith("DATA_URL") or arg.strip("\"'").startswith(DATA_PREFIX)):
                    problems.append(f'{rel}: cell {i}: read_csv must read DATA_URL + "NAME.csv": read_csv({arg}')
            for match in re.finditer(r"""DATA_URL\s*=\s*["']([^"']*)["']""", src):
                if match.group(1) != DATA_PREFIX:
                    problems.append(f'{rel}: cell {i}: DATA_URL must be "{DATA_PREFIX}"')
            for name in DATA_FILE.findall(src) + re.findall(re.escape(DATA_PREFIX) + r"([\w.-]+)", src):
                if not (ROOT / "data" / name).is_file() and "raises-exception" not in tags:
                    problems.append(f"{rel}: cell {i}: data/{name} does not exist")
        else:
            if "raises-exception" in tags:
                problems.append(f"{rel}: cell {i}: the tag raises-exception is for code cells only")
            opened = re.findall(r"<details\b[^>]*>", src)
            for tag in opened:
                if tag not in (ANSWER_TAG, DEEPER_TAG):
                    problems.append(f"{rel}: cell {i}: an answer starts with {ANSWER_TAG}, and a Going deeper "
                                    f"section with {DEEPER_TAG}, not {tag}")
            if len(opened) != src.count("</details>"):
                problems.append(f"{rel}: cell {i}: each <details> needs one </details>")
            if opened.count(ANSWER_TAG) != src.count("<summary>Answer</summary>"):
                problems.append(f"{rel}: cell {i}: each answer needs <summary>Answer</summary>")
            if opened.count(DEEPER_TAG) != src.count("<summary>Going deeper: "):
                problems.append(f"{rel}: cell {i}: each Going deeper section needs <summary>Going deeper: "
                                "...</summary>")
            for answer in ANSWER.findall(src):
                if ends_with_fit("\n".join(ANSWER_CODE.findall(answer))):
                    problems.append(f"{rel}: cell {i}: the code of an answer ends with a bare fit(...), which shows "
                                    "a blue box: end it with another line")
            check_timing(rel, f"cell {i}: ", src, problems)


def mask_code(text):
    """The markdown text with its code (``` blocks and `...` spans) replaced by spaces, at the same positions."""
    lines, fence = [], None
    for line in text.split("\n"):
        match = FENCE.match(line)
        if fence is None and match:
            fence = match.group(1)
            lines.append(" " * len(line))
        elif fence is not None:
            if match and match.group(1).startswith(fence) and not line[match.end():].strip():
                fence = None
            lines.append(" " * len(line))
        else:
            lines.append(line)
    masked = "\n".join(lines)
    paragraphs = re.split(r"(\n[ \t>]*\n)", masked)
    for i in range(0, len(paragraphs), 2):
        paragraphs[i] = CODE_SPAN.sub(lambda m: " " * len(m.group(0)), paragraphs[i])
    return "".join(paragraphs)


def plain_dollars(text):
    """The positions of the dollar signs in markdown text that are not in code and are not written \\$."""
    return [m.start() for m in PLAIN_DOLLAR.finditer(mask_code(text))]


def check_timing(rel, where, text, problems):
    """No timing words (D4), every link into the book's website names a page that exists, no plain $ in text."""
    for match in TIMING.finditer(text):
        problems.append(f"{rel}: {where}no timing in the book (D4): {match.group(0)!r}")
    for position in plain_dollars(text):
        line = text[text.rfind("\n", 0, position) + 1:].split("\n")[0].strip()
        problems.append(f"{rel}: {where}write \\$ for a dollar sign in text (a plain $ can show as math): {line[:70]}")
    for name in SITE_LINK.findall(text):
        if not any((CHAPTERS / (name + ext)).is_file() for ext in (".ipynb", ".md")):
            problems.append(f"{rel}: {where}the link to {SITE}chapters/{name}.html names no page in jb/chapters/")
    for number, page in CHAPTER_NUMBER.findall(text):
        right = chapter_numbers().get(page)
        if right and number != right:
            problems.append(f"{rel}: {where}chapter {number} must be chapter {right}: {page} is {right} on the "
                            "website (jb/_toc.yml)")
    for name in DATA_LINK.findall(text):
        if not (ROOT / "data" / name).is_file():
            problems.append(f"{rel}: {where}the link to the data file {name} names no file in data/")


def chapter_numbers():
    """The number that each page of jb/chapters/ has on the website, from jb/_toc.yml: {"08b-...": "9b", ...}.
    Jupyter Book counts the pages of the numbered parts 1, 2, 3, ... across the parts. The pages of a part that
    is not numbered and has no caption, after a chapter, are that chapter's Additions and Review pages: they get
    its number and a letter b, c, ... in order. A page with no number (an appendix) is not in the result."""
    numbers, count, letter, numbered, caption = {}, 0, "b", False, True
    for line in TOC.read_text(encoding="utf-8").split("\n"):
        if line.startswith("- "):    # a new part
            numbered, caption = False, False
        if re.match(r"-?\s*caption:", line.strip()):
            caption = True
        if re.match(r"-?\s*numbered:\s*true\s*$", line.strip(), flags=re.IGNORECASE):
            numbered = True
        match = re.match(r"\s*-\s*file:\s*chapters/(\S+)\s*$", line)
        if match and numbered:
            count, letter = count + 1, "b"
            numbers[match.group(1)] = str(count)
        elif match and not caption and count:
            numbers[match.group(1)] = str(count) + letter
            letter = chr(ord(letter) + 1)
    return numbers


def toc_files():
    return re.findall(r"^\s*-?\s*file:\s*(\S+)\s*$", TOC.read_text(encoding="utf-8"), flags=re.MULTILINE)


def check_toc(pages, problems):
    listed = toc_files()
    for name in listed:
        if not any((ROOT / "jb" / (name + ext)).is_file() for ext in ("", ".md", ".ipynb")):
            problems.append(f"jb/_toc.yml: the file {name} does not exist")
    for page in pages:
        name = page.relative_to(ROOT / "jb").with_suffix("").as_posix()
        if name not in listed:
            problems.append(f"{page.relative_to(ROOT).as_posix()}: not in jb/_toc.yml")


def check_cheat_sheet_pdf(problems):
    """The cheat sheet links to its PDF, the build writes the PDF, and the layout of the PDF has every section."""
    rel = CHEAT_SHEET.relative_to(ROOT).as_posix()
    if PDF_LINK not in CHEAT_SHEET.read_text(encoding="utf-8"):
        problems.append(f"{rel}: no download link to the PDF of the cheat sheet: {PDF_LINK}...</a>")
    if PDF_TOOL not in (ROOT / "tools" / "build_book.sh").read_text(encoding="utf-8"):
        problems.append(f"tools/build_book.sh: it must run tools/{PDF_TOOL}, or the download link of {rel} opens "
                        "no file")
    sys.path.insert(0, str(ROOT / "tools"))
    try:
        import make_cheat_sheet_pdf       # its top level imports the standard library only
        problems.extend(make_cheat_sheet_pdf.layout_problems())
    except Exception as err:              # a mistake in SHEETS, for example a sheet without "sections"
        problems.append(f"tools/{PDF_TOOL}: cannot check SHEETS against {rel} ({type(err).__name__}: {err})")
    finally:
        sys.path.pop(0)


def check_answer_dropdowns(problems):
    """The build makes the answers dropdowns (jb/_ext/yr_answers.py), and the files of their buttons exist."""
    if ANSWERS_EXT not in (ROOT / "jb" / "_config.yml").read_text(encoding="utf-8"):
        problems.append(f"jb/_config.yml: sphinx: local_extensions must load {ANSWERS_EXT}, or the website shows the "
                        "answers as plain <details> blocks, and the cells \"# Write your answer here\"")
    for name in ("yr.js", "yr.css"):
        if not (ROOT / "jb" / "_static" / name).is_file():
            problems.append(f"jb/_static/{name}: missing: the dropdowns of the answers need it for their buttons")


def check_help(problems):
    scripts = sorted(list((ROOT / "tools").rglob("*.py")) + list((ROOT / "tools").rglob("*.sh"))
                     + list((ROOT / "data").glob("*.py")))
    for script in scripts:
        rel = script.relative_to(ROOT).as_posix()
        if rel in NO_HELP:
            continue
        command = (["bash", str(script)] if script.suffix == ".sh" else [sys.executable, str(script)]) + ["--help"]
        try:
            run = subprocess.run(command, capture_output=True, text=True, timeout=60, cwd=ROOT)
        except subprocess.TimeoutExpired:
            problems.append(f"{rel}: --help did not finish in 60 seconds")
            continue
        if run.returncode != 0 or not run.stdout.strip():
            problems.append(f"{rel}: --help must print the help and exit with status 0")


def main(argv):
    if "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0
    problems = []
    if argv:
        notebooks = [Path(a).resolve() for a in argv]
    else:
        notebooks = sorted(CHAPTERS.glob("*.ipynb"))
        pages = notebooks + sorted(CHAPTERS.glob("*.md"))
        for page in sorted(CHAPTERS.glob("*.md")):
            check_timing(page.relative_to(ROOT).as_posix(), "", page.read_text(encoding="utf-8"), problems)
        check_toc(pages, problems)
        check_help(problems)
        check_cheat_sheet_pdf(problems)
        check_answer_dropdowns(problems)
        check_timing("jb/intro.md", "", (ROOT / "jb" / "intro.md").read_text(encoding="utf-8"), problems)
    for nb in notebooks:
        check_notebook(nb, problems)
    for problem in problems:
        print(problem)
    if problems:
        print(f"{len(problems)} problem(s)")
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
