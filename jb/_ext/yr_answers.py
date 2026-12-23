"""yr_answers: a Sphinx extension of this book. On the website, it makes each answer a closed dropdown.

In the notebooks, an answer is a <details class="yr-answer"> block, and a "Going deeper" section is a
<details class="yr-deeper"> block: Colab shows a MyST directive as raw text, so the notebooks cannot use one
(.claude/skills/notebook-conventions/SKILL.md). When the book is built, this extension changes the text that
Sphinx reads, not the files:

- each such block becomes a MyST admonition with the classes "dropdown" and "yr-answer" (or "yr-deeper"). The
  theme draws it as a closed box with a title bar; jb/_static/yr.js adds the buttons to the title bar, and
  jb/_static/yr.css styles them;
- each code cell that holds only "# Write your answer here" is left out: the reader of the website cannot type
  in it. The cell stays in the notebook, where the student writes an answer in Colab.

The notebooks in jb/chapters/ are never changed, and the notebook that the reader downloads or opens in Colab is
the file as it is in the repository. A <details> block that is left after the change is a warning, which fails
the build (tools/build_book.sh).

Adapted from yrThinkPython's jb/prep_notebooks.py (details_to_dropdown, process_additions), which changes copies
of the notebooks before the build; this book builds from the notebooks themselves, so the change is made here.

jb/_config.yml loads it (sphinx: local_extensions). It is imported by the build, so it has no --help.
"""
import json
import re

from sphinx.util import logging

logger = logging.getLogger(__name__)

# One block: the class (answer or deeper), the title, the text. The blank lines around the text are optional here;
# tools/check_notebooks.py checks the form of the blocks in the notebooks.
DETAILS = re.compile(r'<details class="yr-(answer|deeper)">\s*<summary>(.*?)</summary>(.*?)</details>', re.DOTALL)
CODE_TAG = re.compile(r"<code>(.*?)</code>", re.DOTALL)
ANY_TAG = re.compile(r"<[^>]+>")
COLONS = re.compile(r"^ {0,3}(:{3,})", re.MULTILINE)
PLACEHOLDER = "# Write your answer here"


def dropdown(match):
    """The MyST admonition for one <details> block."""
    kind, title, body = match.group(1), match.group(2), match.group(3).strip("\n")
    # The title is one line of markdown: <code>x</code> becomes `x`, and any other tag is dropped.
    title = " ".join(ANY_TAG.sub("", CODE_TAG.sub(r"`\1`", title)).split())
    # The fence is longer than every colon fence in the text, so that the text cannot close it.
    fence = ":" * max([3] + [len(colons) + 1 for colons in COLONS.findall(body)])
    return f"{fence}{{admonition}} {title}\n:class: dropdown yr-{kind}\n\n{body}\n\n{fence}"


def to_dropdowns(text):
    """TEXT (markdown) with each answer and each "Going deeper" section as a dropdown."""
    return DETAILS.sub(dropdown, text)


def prepare(app, docname, source):
    """Before Sphinx parses a page: change its answers into dropdowns, and leave out the placeholder cells."""
    path = str(app.env.doc2path(docname))
    if path.endswith(".ipynb"):
        notebook = json.loads(source[0])
        cells = []
        for cell in notebook.get("cells", []):
            text = "".join(cell.get("source", []))
            if cell.get("cell_type") == "code" and text.strip() == PLACEHOLDER:
                continue
            if cell.get("cell_type") == "markdown" and "<details" in text:
                text = to_dropdowns(text)
                if "<details" in text:
                    logger.warning("yr_answers: a <details> block that is not an answer or a Going deeper section "
                                   "(tools/check_notebooks.py shows the cell)", location=docname)
                cell["source"] = text
            cells.append(cell)
        notebook["cells"] = cells
        source[0] = json.dumps(notebook)
    elif path.endswith(".md") and "<details" in source[0]:
        source[0] = to_dropdowns(source[0])


def setup(app):
    app.connect("source-read", prepare)
    return {"version": "1.0", "parallel_read_safe": True, "parallel_write_safe": True}
