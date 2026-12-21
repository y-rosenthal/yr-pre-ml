"""yr_section_numbers: a Sphinx extension of this book. It numbers the sections of the Additions and Review pages.

Sphinx numbers the sections of a page ("9.1.", "9.2.") only when it numbers the page itself. An Additions or
Review page is in a part of jb/_toc.yml that is not numbered, and its title holds its number ("9b. Additions:
..."), so Sphinx gives its sections no numbers. For each page whose title starts with a number and a letter, this
extension gives the sections the numbers "9b.1.", "9b.2.", "9b.2.1.", ... in the page and in its list of
contents, in the same form as on the other pages. It does not change the title, and it does nothing on a page
that Sphinx numbered or on a page whose title has no such number.

jb/_config.yml loads it (sphinx: local_extensions). It is imported by the build, so it has no --help.
"""
import re

from docutils import nodes
from sphinx import addnodes

LETTERED = re.compile(r"(\d+[a-z]+)\. ")    # the start of a title such as "9b. Additions: missing values"


def number_list(sections, prefix, numbers):
    """Number the entries of SECTIONS (a bullet list of a page's contents tree): PREFIX + [1], PREFIX + [2], ...
    Each entry's own sections get one more number. NUMBERS gets {anchor of the section: its number}."""
    count = 0
    for item in sections.children:
        if not isinstance(item, nodes.list_item):
            continue
        count += 1
        for part in item.children:
            if isinstance(part, addnodes.compact_paragraph):
                reference = part[0]
                reference["secnumber"] = prefix + [count]    # for the list of contents at the side of the page
                numbers[reference["anchorname"]] = tuple(prefix + [count])    # for the heading in the page
            elif isinstance(part, nodes.bullet_list):
                number_list(part, prefix + [count], numbers)


def number_sections(app, env):
    """After Sphinx made its own numbers: give the sections of every lettered page their numbers. It returns
    no page names: Sphinx writes every page again when the numbers of a page changed."""
    for docname, toc in env.tocs.items():
        title = env.titles.get(docname)
        match = LETTERED.match(title.astext()) if title is not None else None
        if not match or env.toc_secnumbers.get(docname):
            continue    # no number and letter in the title, or Sphinx numbered the page itself
        numbers = {}
        for item in toc.children:    # the entry of the title: it keeps the number that is typed in it
            for part in item.children:
                if isinstance(part, nodes.bullet_list):
                    number_list(part, [match.group(1)], numbers)
        env.toc_secnumbers[docname] = numbers
    return []


def setup(app):
    # Sphinx makes its own section numbers in this event (its handler has the default priority, 500), and starts
    # from an empty list each time. So this handler must run in the same event, after Sphinx's.
    app.connect("env-get-updated", number_sections, priority=900)
    return {"version": "1.0", "parallel_read_safe": True, "parallel_write_safe": True}
