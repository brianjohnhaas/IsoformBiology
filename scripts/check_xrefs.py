#!/usr/bin/env python3
"""Check that every cross-reference in the book resolves to a defined target.

A Quarto cross-reference to an identifier nobody defined does not fail the
render. It renders as "?sec-catalogs" in the finished book, which is a visibly
broken link that every other gate passes over. Three such references shipped in
this book before anyone looked: one pointed at a chapter whose title carried no
identifier, and two promised figures that were never drawn.

The gap is specific. check_figures.py checks figures/ against its manifest, so
it never sees a reference; check_citations.py checks @bibkey references, and its
own regex is written to ignore @sec-, @fig- and @tbl- precisely so they do not
look like missing bibliography keys. Nothing was left to check the thing the
reader actually clicks.

Checks:
  - every @sec-/@fig-/@tbl- reference resolves to a {#...} defined somewhere
  - no identifier is defined twice, since the second definition silently wins

Usage:
    python3 scripts/check_xrefs.py
Exit 1 on any failure.
"""
from __future__ import annotations

import collections
import pathlib
import re
import sys

KIND = r"(?:sec|fig|tbl)"
# The id may be followed by other attributes inside the same brace, which is
# how every figure in this book is written: {#fig-x width=100%}. Requiring the
# closing brace immediately after the id meant no figure id was ever seen as
# defined, so the first @fig- reference anyone wrote failed as "defined
# nowhere". It went unnoticed because the book had figures and no figure
# references. Found 2026-12-12 by writing one.
DEFINE = re.compile(r"\{#(" + KIND + r"-[A-Za-z0-9_-]+)(?=[\s}])")
# A reference, but not a bibliography key and not an email-like string.
REFER = re.compile(r"(?<![A-Za-z0-9_])@(" + KIND + r"-[A-Za-z0-9_-]+)")
FENCE = re.compile(r"^\s*(```|~~~)")


def qmd_files() -> list[pathlib.Path]:
    seen: dict[pathlib.Path, None] = {}
    for pat in ("chapters/*.qmd", "*.qmd", "walkthroughs/*.qmd"):
        for p in sorted(pathlib.Path(".").glob(pat)):
            seen.setdefault(p.resolve(), None)
    return [pathlib.Path(p).relative_to(pathlib.Path(".").resolve())
            for p in seen]


def outside_code(text: str) -> str:
    keep, in_code = [], False
    for ln in text.split("\n"):
        if FENCE.match(ln):
            in_code = not in_code
            continue
        if not in_code:
            keep.append(ln)
    return "\n".join(keep)


def main() -> int:
    # Paths, for the same reason check_overlap.py takes them: a writer drafting
    # a block cannot otherwise check its own cross-references, and the only
    # alternative is to put the draft where the glob looks, inside a file other
    # writers are using. Several writers reported their pointers as unverified
    # for exactly this reason. With paths, "defined nowhere" becomes "defined
    # nowhere in the files given", so the run prints what it searched.
    import sys
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    files = [pathlib.Path(a) for a in args] if args else qmd_files()

    defined: dict[str, list[str]] = collections.defaultdict(list)
    used: dict[str, list[str]] = collections.defaultdict(list)

    for p in files:
        body = outside_code(p.read_text(encoding="utf-8"))
        for m in DEFINE.finditer(body):
            defined[m.group(1)].append(p.name)
        for m in REFER.finditer(body):
            used[m.group(1)].append(p.name)

    fails = []
    for ident in sorted(used):
        if ident not in defined:
            where = ", ".join(sorted(set(used[ident])))
            fails.append(f"@{ident} is referenced in {where} and defined nowhere")
    for ident in sorted(defined):
        if len(set(defined[ident])) > 1 or len(defined[ident]) > 1:
            where = ", ".join(sorted(defined[ident]))
            fails.append(f"{{#{ident}}} is defined more than once: {where}")

    print(f"  {len(defined)} identifiers defined, {len(used)} referenced, "
          f"across {len(files)} file(s)")
    if fails:
        for f in fails:
            print(f"FAIL {f}")
        print(f"\n{len(fails)} cross-reference issue(s).")
        return 1
    print("\n0 cross-reference issues.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
