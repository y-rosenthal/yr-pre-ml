"""make_scripts.py: write each chapter's code as one Python file that a student downloads and runs in Thonny.

Usage: python tools/make_scripts.py [NOTEBOOK ...] [--out DIR] [--check] [--python PYTHON] [-h | --help]

  NOTEBOOK         the notebooks to convert (default: every jb/chapters/*.ipynb)
  --out DIR        the folder for the files (default: jb/_build/html/scripts, which the website serves)
  --check          also run every file, and report a file that fails or that prints a line "None"
  --python PYTHON  with --check: the Python that runs the files (default: the Python that runs this script)
  -h, --help       show this help and stop

The file of jb/chapters/NAME.ipynb is DIR/NAME.py. tools/build_book.sh runs this script after the build, so the
website serves the file at https://y-rosenthal.github.io/yr-pre-ml/scripts/NAME.py. The first cell of each
chapter has a download link to that address (tools/check_notebooks.py checks the link).

The file holds the chapter's code cells, in order, with these changes, so that it runs in Thonny as it is:
  - when the last statement of a cell is an expression, it is put inside print(), because a script does not show
    the value of a bare last line. A call of print(), of a plt function (plt.show()) or of .info() stays as it
    is: it returns None;
  - in a cell tagged raises-exception (an error on purpose), the last statement is commented out, and the line
    %%expect_error is left out: in a script, an error stops the program. The statements before the last one
    stay as code, because later cells may use their variables. A cell that is not valid Python (it shows a
    SyntaxError) is commented out as a whole;
  - the setup cell that defines %%expect_error is left out;
  - the headings of the chapter (#, ##, ###) are comments, so that the student finds the code of a section. The
    other text and the answers of the practice questions are not in the file.
The comments and the layout of the code stay as they are in the chapter.

--check runs each file with MPLBACKEND=Agg (plt.show() opens no window) and with tools/localdata on PYTHONPATH
(the data URLs read data/). It prints OK and the count, or the problems (exit status 1).
"""
import ast
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://y-rosenthal.github.io/yr-pre-ml/"
FENCE = re.compile(r"[ \t>]*(`{3,}|~{3,})")
HEADING = re.compile(r"(#{1,3}) +(.*\S)")
RETURNS_NONE = {"show", "info", "title", "xlabel", "ylabel", "legend", "tight_layout"}


def headings(markdown):
    """The headings (level, text) of a markdown cell, without the lines inside ``` blocks."""
    found, fence = [], None
    for line in markdown.split("\n"):
        match = FENCE.match(line)
        if fence is None and match:
            fence = match.group(1)
        elif fence is not None:
            if match and match.group(1).startswith(fence):
                fence = None
        else:
            heading = HEADING.fullmatch(line.rstrip())
            if heading:
                found.append((len(heading.group(1)), heading.group(2).replace("`", "")))
    return found


def returns_none(node):
    """True for a call that prints or draws by itself and returns None: print(...), plt.NAME(...), X.info()."""
    if not isinstance(node, ast.Call):
        return False
    func = node.func
    if isinstance(func, ast.Name):
        return func.id == "print"
    if isinstance(func, ast.Attribute):
        return func.attr in RETURNS_NONE or (isinstance(func.value, ast.Name) and func.value.id == "plt")
    return False


def offset(lines, lineno, col):
    """The position in "\\n".join(lines) of line LINENO (from 1) and the UTF-8 byte column COL, as ast gives them."""
    before = sum(len(line) + 1 for line in lines[:lineno - 1])
    return before + len(lines[lineno - 1].encode("utf-8")[:col].decode("utf-8"))


def with_print(code, where):
    """CODE with its last statement inside print(), when that statement is an expression with a value."""
    try:
        body = ast.parse(code).body
    except SyntaxError as err:
        raise ValueError(f"{where}: not plain Python, so it does not run in Thonny ({err.msg}, line {err.lineno})")
    last = body[-1] if body else None
    if not isinstance(last, ast.Expr) or returns_none(last.value):
        return code
    lines = code.split("\n")
    start = offset(lines, last.lineno, last.col_offset)
    end = offset(lines, last.end_lineno, last.end_col_offset)
    return code[:start] + "print(" + code[start:end] + ")" + code[end:]


def build_script(notebook):
    """The text of the Thonny file of NOTEBOOK."""
    nb = json.loads(notebook.read_text(encoding="utf-8"))
    cells = nb["cells"]
    title = next((text for level, text in headings("".join(cells[0].get("source", []))) if level == 1),
                 notebook.stem)
    parts = [
        f"# {title}\n"
        "#\n"
        "# The code of this chapter of the book \"What is Machine Learning?\", for Thonny or another Python editor.\n"
        f"# The chapter: {SITE}chapters/{notebook.stem}.html\n"
        "#\n"
        "# The code cells of the chapter are here in order, with two changes:\n"
        "#   - the last line of a cell is inside print(), so that you see its value;\n"
        "#   - code that raises an error on purpose is commented out (it starts with \"# \").\n"
        "# The packages numpy, pandas, scikit-learn and matplotlib must be installed (Tools > Manage packages...).\n"
        "# A chart opens in a window: close the window, and the program goes on."]
    for i, cell in enumerate(cells):
        src = "".join(cell.get("source", [])).rstrip()
        if cell["cell_type"] != "code":
            for level, text in headings(src):
                if level == 2:
                    parts.append("# " + "=" * 70 + f"\n# {text}\n# " + "=" * 70)
                elif level == 3:
                    parts.append(f"# ----- {text} -----")
            continue
        tags = cell.get("metadata", {}).get("tags", [])
        if "def expect_error(" in src or not src:
            continue
        if "raises-exception" in tags:
            lines = src.split("\n")
            if lines[0].strip() == "%%expect_error":
                lines = lines[1:]
            try:
                body = ast.parse("\n".join(lines)).body
            except SyntaxError:     # the cell shows a SyntaxError: no line of it can stay
                body = []
            keep = body[-1].lineno - 1 if body else 0    # the lines before the last statement stay as code
            parts.append("\n".join(
                lines[:keep] +
                ["# An error on purpose: take away the \"# \" to see it. The program stops at the error."] +
                [("# " + line).rstrip() for line in lines[keep:]]))
        else:
            parts.append(with_print(src, f"cell {i}"))
    return "\n\n".join(parts) + "\n"


def main(argv):
    if "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0
    out, check, python, notebooks = ROOT / "jb" / "_build" / "html" / "scripts", False, sys.executable, []
    args = iter(argv)
    for arg in args:
        if arg in ("--out", "--python"):
            value = next(args, None)
            if value is None:
                print(f"make_scripts.py: {arg} needs a value", file=sys.stderr)
                return 2
            if arg == "--out":
                out = Path(value).resolve()
            else:
                python = os.path.abspath(value) if os.sep in value else value
        elif arg == "--check":
            check = True
        elif arg.startswith("-"):
            print(f"make_scripts.py: unknown option {arg} (--help)", file=sys.stderr)
            return 2
        else:
            notebooks.append(Path(arg).resolve())
    notebooks = notebooks or sorted((ROOT / "jb" / "chapters").glob("*.ipynb"))
    out.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, MPLBACKEND="Agg", PYTHONPATH=str(ROOT / "tools" / "localdata"))
    problems = []
    for notebook in notebooks:
        rel = notebook.relative_to(ROOT).as_posix() if notebook.is_relative_to(ROOT) else str(notebook)
        try:
            script = build_script(notebook)
        except ValueError as err:
            problems.append(f"{rel}: {err}")
            continue
        path = out / (notebook.stem + ".py")
        path.write_text(script, encoding="utf-8")
        if not check:
            continue
        try:
            run = subprocess.run([python, "-W", "ignore:FigureCanvasAgg is non-interactive", str(path)],
                                 capture_output=True, text=True, cwd=out, env=env, timeout=600)
        except subprocess.TimeoutExpired:
            problems.append(f"{rel}: {path.name} did not finish in 600 seconds")
            continue
        if run.returncode != 0:
            tail = "\n    ".join(run.stderr.strip().split("\n")[-6:])
            problems.append(f"{rel}: {path.name} failed:\n    {tail}")
        if "None" in [line.strip() for line in run.stdout.split("\n")]:
            problems.append(f"{rel}: {path.name} prints a line \"None\": a cell ends with a call that returns None "
                            "(add its name to RETURNS_NONE in tools/make_scripts.py)")
    for problem in problems:
        print(problem)
    if problems:
        print(f"{len(problems)} problem(s)")
        return 1
    print(f"OK: {len(notebooks)} file(s) in {out}" + (", and each one ran" if check else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
