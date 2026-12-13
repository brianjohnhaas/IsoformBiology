#!/usr/bin/env python3
"""A paragraph that prints figures and cites nothing.

`check_citations.py` checks that the citation keys which *are* present resolve,
and that a section carrying numbers carries a citation somewhere in it. Neither
reaches the case a chapter 7 reader found by reading: a paragraph of clinical
percentages with **no citation at all** — 83.5, 16.5, 17.5, 27, an 18 to 39
interval and a 35 to 40 per cent under-ascertainment — sitting in a section that
cites plenty elsewhere.

So this looks for the narrow shape: **a paragraph with two or more figures in it
and no citation key at all.** Two rather than one, because one number in an
uncited sentence is usually a count the book is making about itself, and the
chapter 7 paragraph had six.

Three kinds of digit are not figures and are taken out first, because leaving
them in produced nine hits where four were real and nobody keeps a check at that
ratio:

- **Prime notation.** `3'` and `5'` are ends of a molecule, not quantities.
- **Digits inside a name.** `SF3B1`, `RNA004`, `R9.4.1`, `CD45RA`. The same
  `NAMEY` test `check_fig_text.py` uses, and for the same reason: names have to
  come out before numbers, or `TECH-010` yields a figure `010`.
- **Single digits.** Exon 6, splice site 4, intron 2. A real figure in this book
  is almost always two or more digits, and the few that are not are not worth
  the noise the rest make.

On the book as it stands this reports two paragraphs, both of them a summary
whose figures are cited in the paragraph immediately below. That is a legitimate
way to write and the fix is still to cite the summary, because a reader meeting
the summary alone meets uncited numbers.

Reporting tool, not a gate: it exits 0.

Usage: python3 scripts/check_uncited_figures.py [chapters/*.qmd ...]
"""
from __future__ import annotations

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

PRIME = re.compile(r"\b[35]\s*(?:'|′|-prime)")
NAMEY = re.compile(r"\b(?=[A-Za-z0-9-]*[0-9])(?=[A-Za-z0-9-]*[A-Za-z])"
                   r"[A-Za-z][A-Za-z0-9]*(?:-[A-Za-z0-9]+)*\b")
NUM = re.compile(r"(?<![\w.'′])\d+(?:[.,]\d+)*(?![\w'′])")
CITE = re.compile(r"@([A-Za-z][A-Za-z0-9]*)")
SKIP_START = ("|", ":::", "#", "!", "<!--", "```", "~~~", "- [")


def figures(text: str) -> set[str]:
    text = PRIME.sub(" ", text)
    text = NAMEY.sub(" ", text)          # names out before numbers
    out = set()
    for n in NUM.findall(text):
        bare = n.replace(",", "")
        if len(bare.replace(".", "")) >= 2:
            out.add(bare)
    return out


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    files = [pathlib.Path(a) for a in args]
    if not files:
        files = sorted((ROOT / "chapters").glob("*.qmd"))
        idx = ROOT / "index.qmd"
        if idx.exists():
            files.append(idx)

    checked = 0
    flagged: list[str] = []
    for path in files:
        text = path.read_text(encoding="utf-8")
        offset = 0
        for para in text.split("\n\n"):
            start = text.index(para, offset)
            offset = start + len(para)
            stripped = para.lstrip()
            if stripped.startswith(SKIP_START):
                continue
            nums = figures(para)
            if len(nums) < 2:
                continue
            checked += 1
            if CITE.findall(para):
                continue
            line = text[:start].count("\n") + 1
            one_line = " ".join(stripped.split())
            flagged.append(
                f"{path.name}:{line}: {len(nums)} figures, no citation\n"
                f"      {sorted(nums)}\n"
                f"      {one_line[:120]}...")

    for f in flagged:
        print(f"  - {f}")
    print(f"\n{checked} paragraph(s) carrying two or more figures, "
          f"{len(flagged)} of them citing nothing.")
    if flagged:
        print("A summary whose figures are cited in the next paragraph still "
              "reads as uncited\nto anyone who meets the summary on its own.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
