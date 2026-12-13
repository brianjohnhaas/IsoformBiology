#!/usr/bin/env python3
"""Verify every row of the accounting tables against its OWN claim record.

check_citations.py accepts a number if it appears in a claim for *any* source
the section cites. The accounting chapter cites nine sources in one section, so
that gate would pass a row whose figure came from a different paper than the one
the row names. This check closes that hole: for each table row it takes the
bibkey in the row and requires the row's figures to appear in a claim recorded
against that bibkey.

What it cannot do, which it now says out loud: a Figure cell with no digit in
it gives this check nothing to match. Six of the twenty-two rows read "roughly a
quarter", "about seven in ten", "a fifth" and the like, and for those the gate
built an empty set, compared it against the claims, found nothing missing and
counted the row as checked. "22 rows checked, 0 mismatches" meant sixteen. A
reviewer reading the table by hand found two of those six rounding a figure its
source states to one decimal place, both under a green gate.

So the count is now split, and the digit-free rows are listed. They are not
failures: rounding a figure into words is allowed, and only a reader can say
whether the wording is faithful. They are the rows no machine here has looked
at, and the gate's output should not let them hide among the ones it has.

Usage: python3 scripts/check_accounting.py
Exit 1 on any mismatch.
"""
from __future__ import annotations

import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
TARGET = ROOT / "chapters" / "13-accounting.qmd"
NUM = re.compile(r"\d+(?:[.,]\d+)*")


def claims_by_bibkey() -> dict[str, set[str]]:
    out: dict[str, set[str]] = {}
    for p in sorted((ROOT / "research").glob("*.yml")):
        doc = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
        for c in doc.get("claims") or []:
            key = (c.get("source") or {}).get("bibkey")
            if not key:
                continue
            text = " ".join(
                str(c.get(f, "")) for f in ("claim", "topic")
            ) + " " + str((c.get("source") or {}).get("title", ""))
            out.setdefault(key, set()).update(
                n.replace(",", "") for n in NUM.findall(text))
    return out


def main() -> int:
    if not TARGET.exists():
        print(f"{TARGET.name} not present; nothing to check")
        return 0
    index = claims_by_bibkey()
    fails = []
    unverifiable: list[str] = []
    rows = 0
    for lineno, line in enumerate(TARGET.read_text(encoding="utf-8").splitlines(), 1):
        if not line.lstrip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        keys = re.findall(r"@([A-Za-z][A-Za-z0-9]+)", cells[-1] if cells else "")
        if not keys:
            continue            # header or separator row
        rows += 1
        figures = {n.replace(",", "") for n in NUM.findall(cells[0])}
        if not figures:
            # Nothing to match. Record it rather than counting it as checked.
            unverifiable.append(f"{TARGET.name}:{lineno}: {cells[0]!r} "
                                f"({', '.join(keys)}) - no digit to check")
        for key in keys:
            if key not in index:
                fails.append(f"{TARGET.name}:{lineno}: no claim records for "
                             f"{key!r}")
                continue
            missing = sorted(figures - index[key])
            if missing:
                fails.append(
                    f"{TARGET.name}:{lineno}: {missing} not in any claim for "
                    f"{key!r} - row figure and row source disagree")
    for f in fails:
        print(f"  - {f}")
    if unverifiable:
        print(f"\n  {len(unverifiable)} row(s) this check cannot verify, "
              f"because the figure is given in words:")
        for u in unverifiable:
            print(f"  - {u}")
        print("  Rounding into words is allowed. Only a reader can say whether "
              "the wording is faithful.")
    checked = rows - len(unverifiable)
    print(f"\n{rows} table row(s), {checked} verified against their own "
          f"source's claims, {len(unverifiable)} unverifiable, "
          f"{len(fails)} mismatch(es).")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
