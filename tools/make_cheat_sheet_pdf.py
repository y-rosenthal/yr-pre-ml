"""make_cheat_sheet_pdf.py: write the book's cheat sheet as a PDF file that a student downloads and prints.

Usage: python tools/make_cheat_sheet_pdf.py [--out FILE] [--paper letter|a4] [--html FILE] [-h | --help]

  --out FILE    the PDF file (default: jb/_build/html/pdf/cheat-sheet.pdf, which the website serves)
  --paper SIZE  the paper size, letter or a4 (default: letter)
  --html FILE   also write the HTML page that the PDF is made from, to look at it in a browser (default: not written)
  -h, --help    show this help and stop

The source is jb/chapters/17-cheat-sheet.md, the cheat sheet page of the book: the PDF has the same sections, the
same tables and the same words, so the two never differ. tools/build_book.sh runs this script after the build, so
the website serves the file at https://y-rosenthal.github.io/yr-pre-ml/pdf/cheat-sheet.pdf. The cheat sheet page
has a download link to that address (tools/check_notebooks.py checks the link). The PDF is not in the repository.

The layout of the PDF is in SHEETS, below. A sheet is a group of sections that starts on a new page. Each sheet has
its own page direction, portrait or landscape, its own number of text columns, and its own width of the "Form"
column. A sheet is meant to fill one page. To change the layout, change SHEETS:
  - a section with short forms reads well in two columns on a landscape page, and more of them fit on the page;
  - a section with long forms, or a table with more than two columns, needs the full width of a landscape page;
  - a section with long lines of code needs one column.
Every "## " section of the cheat sheet page must be in SHEETS, by its exact heading, and every heading in SHEETS
must be in the page: after you add, remove or rename a section, change SHEETS too. The script reports a
difference and writes nothing (exit status 1). tools/check_notebooks.py reports the same difference, without
making the PDF (it calls layout_problems, below).

What the PDF leaves out or changes: the paragraph with the download link to the PDF is left out; "Chapter N,
TITLE" stands on the line of its section heading; the links to the website stay links. The footer of each page has
the title of the book, its address, the license and the page number.

It prints OK, the file and the number of pages. A line "note:" names a sheet that takes more than one page:
change SHEETS (or the sizes in CSS, below) so that it fits again.

It needs the packages weasyprint, markdown-it-py, PyYAML and matplotlib (requirements.txt). The fonts are the
DejaVu fonts that matplotlib brings, so the PDF is the same on every computer. On Linux, weasyprint also needs the
system library Pango (Ubuntu: apt install libpango-1.0-0 libpangoft2-1.0-0 libharfbuzz-subset0).
"""
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "jb" / "chapters" / "17-cheat-sheet.md"
CONFIG = ROOT / "jb" / "_config.yml"
SITE = "https://y-rosenthal.github.io/yr-pre-ml/"
PDF_PATH = "pdf/cheat-sheet.pdf"       # the address of the PDF on the website, after SITE
PAPERS = {"letter": ("8.5in", "11in"), "a4": ("210mm", "297mm")}

# The layout: one entry for each sheet. "page" is portrait or landscape; "columns" is the number of text columns;
# "size" is the size of the text in points (the code, the headings and the notes change with it); "form" is the
# width of the "Form" column of the two-column tables, in percent of the table; "sections" are the headings of the
# cheat sheet page ("## ...") that the sheet holds, in the order of the page.
SHEETS = [
    {"page": "landscape", "columns": 2, "size": 8, "form": 44, "sections": [
        "NumPy: creating arrays",
        "NumPy: indexing, slicing and arithmetic",
        "NumPy: masks and summaries",
        "NumPy: two-dimensional arrays"]},
    {"page": "portrait", "columns": 1, "size": 8.7, "form": 52, "sections": [
        "pandas: Series and DataFrames",
        "pandas: reading and describing data",
        "pandas: missing values"]},
    {"page": "landscape", "columns": 1, "size": 8, "form": 44, "sections": [
        "pandas: selecting with loc and iloc",
        "pandas: filtering rows"]},
    {"page": "landscape", "columns": 1, "size": 8.5, "form": 57, "sections": [
        "pandas: new columns and sorting",
        "pandas: text, categories and dates"]},
    {"page": "landscape", "columns": 1, "size": 9.5, "form": 50, "sections": [
        "pandas: grouping and charts",
        "pandas: preparing data for machine learning"]},
    {"page": "landscape", "columns": 1, "size": 9.5, "form": 47, "sections": [
        "The model code"]},
]

# The look of the PDF. {width}, {height}: the paper; {fonts}: the folder of matplotlib's fonts; {footer}, {license}:
# the text of the footer, on the left and on the right. A doubled brace is a plain brace of the CSS.
CSS = """
@font-face {{ font-family: "YR Sans"; src: url("{fonts}/DejaVuSans.ttf"); }}
@font-face {{ font-family: "YR Sans"; font-weight: bold; src: url("{fonts}/DejaVuSans-Bold.ttf"); }}
@font-face {{ font-family: "YR Sans"; font-style: italic; src: url("{fonts}/DejaVuSans-Oblique.ttf"); }}
@font-face {{ font-family: "YR Sans"; font-weight: bold; font-style: italic;
              src: url("{fonts}/DejaVuSans-BoldOblique.ttf"); }}
@font-face {{ font-family: "YR Mono"; src: url("{fonts}/DejaVuSansMono.ttf"); }}
@font-face {{ font-family: "YR Mono"; font-weight: bold; src: url("{fonts}/DejaVuSansMono-Bold.ttf"); }}

@page {{
    margin: 0.45in 0.5in 0.55in 0.5in;
    @bottom-left {{ content: "{footer}"; }}
    @bottom-right {{ content: "{license} · Page " counter(page) " of " counter(pages); }}
    @bottom-left, @bottom-right {{ font: 6pt "YR Sans"; color: #667; vertical-align: top; padding-top: 6pt; }}
}}
@page portrait {{ size: {width} {height}; }}
@page landscape {{ size: {height} {width}; }}

html {{ font: 8pt/1.3 "YR Sans"; color: #1b1f24; }}
body {{ margin: 0; }}
a {{ color: inherit; text-decoration: none; }}
code, pre {{ font-family: "YR Mono"; }}
code {{ overflow-wrap: anywhere; }}

.sheet.portrait {{ page: portrait; }}
.sheet.landscape {{ page: landscape; }}
.sheet + .sheet {{ break-before: page; }}
.columns {{ column-gap: 0.3in; }}

/* The title and the introduction, on the first sheet. */
.title {{ border-bottom: 1.5pt solid #1b1f24; padding-bottom: 3pt; margin-bottom: 6pt; }}
.title h1 {{ display: inline; font-size: 2.1em; margin: 0 8pt 0 0; }}
.title .book {{ font-size: 1.1em; color: #445; }}
.intro {{ columns: 2; column-gap: 0.3in; margin-bottom: 4pt; font-size: 0.94em; }}
.intro p {{ margin: 0 0 4pt 0; }}
.intro blockquote {{ margin: 0 0 4pt 0; padding: 4pt 6pt; background: #f1f3f6; border-left: 2.5pt solid #8a94a3;
                     break-inside: avoid; }}
.intro blockquote p:last-child {{ margin-bottom: 0; }}
.intro a, .ref a {{ color: #1f4f8f; }}

/* A section: the heading with its chapter on one line, then the tables. */
.topic {{ break-inside: avoid; margin: 0 0 9pt 0; }}
.head {{ border-bottom: 1pt solid var(--accent); padding-bottom: 1.5pt; margin-bottom: 1pt; }}
.head h2 {{ display: inline; font-size: 1.3em; margin: 0 6pt 0 0; color: var(--accent); }}
.head .ref {{ display: inline; font-size: 0.92em; color: #445; }}
.topic {{ --accent: #7a4a00; }}
.topic.numpy {{ --accent: #1f4f8f; }}
.topic.pandas {{ --accent: #0d6650; }}
.topic > p, .topic > ul {{ margin: 5pt 0 3pt 0; }}
.topic > ul {{ padding-left: 12pt; columns: 2; column-gap: 0.3in; }}
.topic li {{ margin-bottom: 1.5pt; break-inside: avoid; }}

table {{ border-collapse: collapse; width: 100%; margin: 0 0 2pt 0; }}
table.forms {{ table-layout: fixed; }}
th {{ font-size: 0.8em; font-weight: normal; text-transform: uppercase; letter-spacing: 0.06em; color: #667;
      text-align: left; padding: 2pt 8pt 1pt 0; }}
th code {{ text-transform: none; letter-spacing: 0; color: #1b1f24; }}
td {{ vertical-align: top; padding: 1.8pt 8pt 1.8pt 0; border-top: 0.4pt solid #c9ced6; }}
tr {{ break-inside: avoid; }}
td:last-child, th:last-child {{ padding-right: 0; }}
/* More room after the comma between two forms. Inside a form, the spaces keep the width of the code font. */
table.forms td:first-child {{ word-spacing: 0.3em; }}
table.forms td:first-child code {{ word-spacing: 0; }}
code {{ font-size: 0.96em; }}
th code, pre code {{ font-size: 1em; }}
td + td code, li code, .topic > p code, .intro code {{ background: #eef0f3; padding: 0 1.5pt; border-radius: 1.5pt; }}
table.wide td + td code {{ background: none; padding: 0; }}
table.wide td:first-child {{ font-weight: bold; }}
table.wide tbody tr:nth-child(even) td {{ background: #f5f6f8; }}
table.wide td, table.wide th {{ padding-left: 4pt; }}

pre {{ font-size: 0.97em; line-height: 1.35; margin: 5pt 0 6pt 0; padding: 6pt 8pt; background: #f1f3f6;
       border-left: 2.5pt solid var(--accent); white-space: pre-wrap; break-inside: avoid; }}
pre code {{ overflow-wrap: normal; }}
"""


def find_fonts():
    """The folder of the DejaVu fonts that matplotlib brings."""
    import matplotlib
    folder = Path(matplotlib.get_data_path()) / "fonts" / "ttf"
    if not (folder / "DejaVuSansMono.ttf").is_file():
        raise RuntimeError(f"no DejaVu fonts in {folder}")
    return folder


def book_facts():
    """The title, the author and the copyright year of the book, from jb/_config.yml."""
    import yaml
    config = yaml.safe_load(CONFIG.read_text(encoding="utf-8"))
    return str(config["title"]), str(config["author"]), str(config.get("copyright", ""))


def page_headings(markdown):
    """The headings of the "## " sections of the cheat sheet page, in order, without the lines inside ``` blocks."""
    found, fence = [], False
    for line in markdown.split("\n"):
        if line.lstrip().startswith("```"):
            fence = not fence
        elif not fence and re.match(r"## +\S", line):
            found.append(line[2:].strip())
    return found


def layout_problems():
    """The differences between SHEETS and the sections of the cheat sheet page: a list of lines, empty when there
    are none. It uses the standard library only: tools/check_notebooks.py calls it too."""
    found = page_headings(SOURCE.read_text(encoding="utf-8"))
    placed = [name for sheet in SHEETS for name in sheet["sections"]]
    source, tool = SOURCE.relative_to(ROOT).as_posix(), "tools/make_cheat_sheet_pdf.py"
    problems = [f'{source}: the section "## {name}" is not in SHEETS ({tool}), so the PDF cannot place it: add it '
                "to a sheet there" for name in found if name not in placed]
    problems += [f'{tool}: SHEETS names the section "{name}", which {source} does not have'
                 for name in placed if name not in found]
    problems += [f'{tool}: SHEETS names the section "{name}" twice'
                 for name in sorted(set(placed)) if placed.count(name) > 1]
    problems += [f'{source}: two sections have the heading "## {name}"'
                 for name in sorted(set(found)) if found.count(name) > 1]
    if not problems and placed != found:
        problems.append(f"{tool}: the sections in SHEETS are not in the order of {source}")
    for number, sheet in enumerate(SHEETS, start=1):
        if sheet["page"] not in ("portrait", "landscape"):
            problems.append(f'{tool}: sheet {number} of SHEETS: "page" is portrait or landscape, not {sheet["page"]}')
    return problems


def split_page(markdown):
    """The cheat sheet page as (introduction tokens, [(heading, tokens of the section), ...], the parser)."""
    from markdown_it import MarkdownIt
    md = MarkdownIt("commonmark", {"typographer": True}).enable(["table", "replacements", "smartquotes"])
    tokens = md.parse(markdown)
    intro, sections, current = [], [], None
    i = 0
    while i < len(tokens):
        token = tokens[i]
        if token.type == "heading_open" and token.tag == "h2" and token.level == 0:
            current = []
            sections.append((tokens[i + 1].content.strip(), current))
            i += 3      # heading_open, inline, heading_close
            continue
        (intro if current is None else current).append(token)
        i += 1
    return intro, sections, md


def blocks(tokens):
    """The top-level blocks of TOKENS: a list of token lists, one for each paragraph, table, list, ..."""
    result, start = [], 0
    for i, token in enumerate(tokens):
        if token.level == 0 and token.nesting <= 0:     # the closing token of a block, or a block of one token
            result.append(tokens[start:i + 1])
            start = i + 1
    return result


def render_section(md, heading, tokens):
    """The HTML of one section: the heading with "Chapter N, TITLE" on its line, then the other blocks."""
    kind = heading.split(":")[0].strip().lower() if ":" in heading else "other"
    parts = blocks(tokens)
    ref = ""
    if parts and parts[0][0].type == "paragraph_open" and parts[0][1].content.startswith("Chapter"):
        ref = '<span class="ref">' + md.renderer.render(parts[0][1:2], md.options, {}) + "</span>"
        parts = parts[1:]
    body = []
    for part in parts:
        if part[0].type == "table_open":
            columns = sum(1 for token in part if token.type == "th_open")
            part[0].attrSet("class", "forms" if columns == 2 else "wide")
        body.append(md.renderer.render(part, md.options, {}))
    slug = re.sub(r"[^a-z0-9]+", "-", heading.lower()).strip("-")
    kind = kind if kind in ("numpy", "pandas") else "other"
    return (f'<section class="topic {kind}" id="{slug}">\n<div class="head"><h2>{html.escape(heading)}</h2>{ref}</div>\n'
            + "".join(body) + "</section>\n")


def render_intro(md, tokens, book_title):
    """The HTML of the top of the first sheet: the title, then the introduction of the page."""
    title, body = "Cheat sheet", []
    for part in blocks(tokens):
        if part[0].type == "heading_open":
            title = part[1].content.strip()
        elif PDF_PATH in "".join(token.content for token in part):
            continue                        # the download link to this PDF
        else:
            body.append(md.renderer.render(part, md.options, {}))
    return (f'<div class="title"><h1>{html.escape(title)}</h1>'
            f'<span class="book">{html.escape(book_title)} &nbsp;·&nbsp; <a href="{SITE}">{SITE}</a></span></div>\n'
            '<div class="intro">\n' + "".join(body) + "</div>\n")


def build_html(paper):
    """The HTML page of the PDF, and the problems of SHEETS (a list of lines; empty when there are none)."""
    problems = layout_problems()
    if problems:
        return "", problems
    intro, sections, md = split_page(SOURCE.read_text(encoding="utf-8"))
    book_title, author, year = book_facts()
    found = dict(sections)
    missing = [name for sheet in SHEETS for name in sheet["sections"] if name not in found]
    if missing:      # the markdown parser and page_headings do not agree about a heading
        return "", [f'{SOURCE.relative_to(ROOT).as_posix()}: cannot read the section "## {name}"' for name in missing]
    width, height = PAPERS[paper]
    footer = f"{book_title} · Cheat sheet · {SITE}".replace('"', '\\"')
    license = f"© {year} {author} · CC BY-NC-SA 4.0".replace('"', '\\"')
    css = CSS.format(width=width, height=height, fonts=find_fonts().as_uri(), footer=footer, license=license)
    body = []
    for number, sheet in enumerate(SHEETS, start=1):
        css += (f"#sheet-{number} {{ font-size: {sheet['size']}pt; }}\n"
                f"#sheet-{number} .columns {{ columns: {sheet['columns']}; }}\n"
                f"#sheet-{number} table.forms th:first-child {{ width: {sheet['form']}%; }}\n")
        body.append(f'<section class="sheet {sheet["page"]}" id="sheet-{number}">\n')
        if number == 1:
            body.append(render_intro(md, intro, book_title))
        body.append('<div class="columns">\n')
        body += [render_section(md, name, found[name]) for name in sheet["sections"]]
        body.append("</div>\n</section>\n")
    page = ('<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            f"<title>Cheat sheet: {html.escape(book_title)}</title>\n"
            f'<meta name="author" content="{html.escape(author)}">\n'
            f"<style>{css}</style>\n</head>\n<body>\n" + "".join(body) + "</body>\n</html>\n")
    return page, []


def main(argv):
    if "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0
    out, paper, html_out = ROOT / "jb" / "_build" / "html" / PDF_PATH, "letter", None
    args = iter(argv)
    for arg in args:
        if arg in ("--out", "--paper", "--html"):
            value = next(args, None)
            if value is None:
                print(f"make_cheat_sheet_pdf.py: {arg} needs a value", file=sys.stderr)
                return 2
            if arg == "--out":
                out = Path(value).resolve()
            elif arg == "--html":
                html_out = Path(value).resolve()
            elif value.lower() in PAPERS:
                paper = value.lower()
            else:
                print(f"make_cheat_sheet_pdf.py: --paper is letter or a4, not {value}", file=sys.stderr)
                return 2
        else:
            print(f"make_cheat_sheet_pdf.py: unknown option {arg} (--help)", file=sys.stderr)
            return 2
    try:
        from weasyprint import HTML
        from weasyprint.text.fonts import FontConfiguration
        page, problems = build_html(paper)
    except (ImportError, OSError, RuntimeError) as err:
        print(f"make_cheat_sheet_pdf.py: {err}\n(the packages are in requirements.txt; --help names the system "
              "library that weasyprint needs)", file=sys.stderr)
        return 2
    if problems:
        for problem in problems:
            print(problem)
        print(f"{len(problems)} problem(s)")
        return 1
    if html_out:
        html_out.parent.mkdir(parents=True, exist_ok=True)
        html_out.write_text(page, encoding="utf-8")
    document = HTML(string=page, base_url=str(ROOT)).render(font_config=FontConfiguration())
    starts = [next(i for i, pdf_page in enumerate(document.pages) if f"sheet-{number}" in pdf_page.anchors)
              for number in range(1, len(SHEETS) + 1)] + [len(document.pages)]
    for number, sheet in enumerate(SHEETS, start=1):
        pages = starts[number] - starts[number - 1]
        if pages > 1:
            print(f'note: sheet {number} of SHEETS ("{sheet["sections"][0]}", ...) takes {pages} pages, not 1: '
                  "move a section to another sheet, or change its columns")
    out.parent.mkdir(parents=True, exist_ok=True)
    document.write_pdf(out)
    shown = out.relative_to(ROOT).as_posix() if out.is_relative_to(ROOT) else str(out)
    print(f"OK: {shown}, {len(document.pages)} page(s), {paper} paper")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
