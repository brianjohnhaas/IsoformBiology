#!/usr/bin/env python3
"""A heading with no blank line above it is not a heading.

Pandoc needs a blank line before an ATX heading. Without one the line is
swallowed into the paragraph above and rendered as literal text, so a reader
sees `## RNA sequencing as a diagnostic {#sec-rnaseq-diagnosis}` in the middle
of a paragraph, and **the section id is never created**. Every `@sec-` reference
to that section then dangles in the rendered book.

Verified rather than assumed, with plain pandoc on a two-line sample:

    Some prose [@key2020].
    ## A heading {#sec-target}

becomes `<p>Some prose [@key2020]. ## A heading {#sec-target}</p>`, where the
blank-line version becomes `<h2 id="sec-target">`.

`check_xrefs.py` cannot see this, and that is the point worth keeping: it
matches the `{#sec-...}` string wherever it appears in the source, so a
definition that pandoc will never honour looks exactly like one it will. The
defect is invisible to every other check here, it survives a clean `git diff`
review because the missing thing is a blank line, and the rendered book in
`_book/` can be months stale. A fable-model read of chapter 1 found six of them
by reading, on 2026-12-12.

**A callout title is not a defect.** In Quarto the heading on the line straight
after `::: {.callout-note}` is the callout's title and must have no blank line
above it. Seventeen of the nineteen hits on the first run of this check were
that, so a version without the exception would have been noise and would have
been switched off.

Usage: python3 scripts/check_headings.py [paths...]
Exit 1 if any heading would be swallowed.
"""
from __future__ import annotations

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
HEADING = re.compile(r"^#{1,6} ")
FENCE = re.compile(r"^\s*(```|~~~)")
DIV_OPEN = re.compile(r"^\s*:::+\s*\{")


def qmd_files() -> list[pathlib.Path]:
    out: list[pathlib.Path] = []
    for d in ("chapters", "walkthroughs"):
        out += sorted((ROOT / d).glob("*.qmd"))
    idx = ROOT / "index.qmd"
    if idx.exists():
        out.append(idx)
    return out


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    files = [pathlib.Path(a) for a in args] if args else qmd_files()

    fails: list[str] = []
    checked = 0
    for p in files:
        lines = p.read_text(encoding="utf-8").split("\n")
        fenced = False
        for i, line in enumerate(lines):
            if FENCE.match(line):
                fenced = not fenced
                continue
            if fenced or not HEADING.match(line):
                continue
            checked += 1
            if i == 0:
                continue
            prev = lines[i - 1]
            if prev.strip() == "":
                continue
            if DIV_OPEN.match(prev):
                continue          # a callout title, which is correct Quarto
            fails.append(
                f"{p.as_posix()}:{i + 1}: heading has no blank line above it, "
                f"so pandoc will fold it into the paragraph and create no id\n"
                f"      above: {prev.strip()[:72]!r}\n"
                f"      here:  {line.strip()[:72]!r}")

    for f in fails:
        print(f"  - {f}")
    print(f"\n{checked} heading(s) checked in {len(files)} file(s), "
          f"{len(fails)} that pandoc would not render as a heading.")
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
