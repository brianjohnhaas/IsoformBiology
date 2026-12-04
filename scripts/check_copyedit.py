#!/usr/bin/env python3
"""Prove a copy-editing pass changed only the words.

A copy editor run over assembled chapter prose is the one pass in this book
that rewrites sentences without reading a source, so it is the one pass that
can silently drop a citation, move a number from one clause to another, or
delete the heading identifier another chapter links to. Mean sentence length
goes down and the chapter quietly stops being true.

This compares the file before and after and reports any change in:
  - citation keys (@bibkey, @sec-, @fig-, @tbl-)
  - numeric tokens, including grouped and decimal forms (214,516 / 72.6)
  - heading and figure identifiers ({#sec-...}, {#fig-...})
  - image paths

Word changes are what a copy editor is for and are not reported. A number that
moves between sentences is not caught, and no script can catch it: that needs
a reader.

Usage:
    python3 scripts/check_copyedit.py before.qmd after.qmd
Exit 1 on any difference.
"""
from __future__ import annotations

import collections
import pathlib
import re
import sys

CITE = re.compile(r"@[A-Za-z][A-Za-z0-9_:.-]*[A-Za-z0-9]")
NUM = re.compile(r"\d[\d,.]*\d|\d")
IDENT = re.compile(r"\{#[a-z]+-[A-Za-z0-9_-]+")
IMG = re.compile(r"\]\(([^)]+)\)")


def tokens(text: str) -> dict[str, collections.Counter]:
    # Citation keys and identifiers carry digits of their own (liu2008tauexon10),
    # so blank them before counting numbers or every renamed key reports a lost
    # number too.
    prose = IDENT.sub(" ", CITE.sub(" ", text))
    return {
        "citation": collections.Counter(CITE.findall(text)),
        "number": collections.Counter(n.rstrip(".,") for n in NUM.findall(prose)),
        "identifier": collections.Counter(IDENT.findall(text)),
        "image path": collections.Counter(IMG.findall(text)),
    }


def main() -> int:
    before, after = (pathlib.Path(a) for a in sys.argv[1:3])
    a, b = tokens(before.read_text()), tokens(after.read_text())
    problems = 0
    for kind in a:
        lost = a[kind] - b[kind]
        gained = b[kind] - a[kind]
        for tok, n in sorted(lost.items()):
            problems += 1
            print(f"LOST {kind} x{n}: {tok}")
        for tok, n in sorted(gained.items()):
            problems += 1
            print(f"NEW {kind} x{n}: {tok}")
    counts = ", ".join(f"{sum(a[k].values())} {k}s" for k in a)
    print(f"\n{before.name} -> {after.name}: {counts}; {problems} difference(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
