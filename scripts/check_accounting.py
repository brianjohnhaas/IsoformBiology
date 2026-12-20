#!/usr/bin/env python3
"""Verify every row of the accounting tables against its OWN claim record.

check_citations.py accepts a number if it appears in a claim for *any* source
the section cites. The accounting chapter cites nine sources in one section, so
that gate would pass a row whose figure came from a different paper than the one
the row names. This check closes that hole: for each table row it takes the
bibkey in the row and requires the row's figures to appear in a claim recorded
against that bibkey.

What it cannot do, which it now says out loud: a Figure cell with no digit in
it gives this check nothing to match. Several rows read "roughly a quarter",
"about seven in ten", "a fifth" and the like, and for those the gate built an
empty set, compared it against the claims, found nothing missing and counted
the row as checked. "22 rows checked, 0 mismatches" meant sixteen. A reviewer
reading the table by hand found two of those rounding a figure its source
states to one decimal place, both under a green gate.

So the count is now split, and the digit-free rows are listed. They are not
failures: rounding a figure into words is allowed, and only a reader can say
whether the wording is faithful. They are the rows no machine here has looked
at, and the gate's output should not let them hide among the ones it has.

**The provenance tag is now checked too, added 2026-12-19.** The Source cell
carries the bibkey and, where it applies, the words "preprint" or "abstract
only". Nothing compared those words against the records, so a row could carry a
figure read from a preprint and say nothing, or carry a tag no record supports.
A tag present must be borne out by some record on that bibkey. A tag absent is
a failure only where EVERY record on the bibkey is a preprint, or every one is
abstract-only, because a source read both ways legitimately carries the figure
from whichever reading the row's record used, and the gate cannot tell which.

**What it still does not check, measured on 2026-12-19 and recorded so the next
reader does not have to rediscover it.** It reads the first cell and the last
and nothing between, so every assay figure, cohort size and denominator in the
What-it-counts, Assay and Home columns is unchecked. It cannot see running
prose, which is how a sentence counting the table's own preprint rows stood at
eight while the table held nine. It skips spelled numbers everywhere. It
accepts a range such as "11 to 25 per cent" when 11 and 25 sit in two unrelated
records on that bibkey. It pools claim, topic and source title across every
record on a bibkey, so a figure can match a number from an entirely different
finding. And chapter 13 carries no own-count declaration, so the one gate that
recomputes a chapter's statements about the corpus never looks at it.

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


def provenance_by_bibkey() -> dict[str, dict[str, int]]:
    """How each source was read, counted per bibkey.

    `any_pre` and `any_abs` are what a tag present must be borne out by.
    `all_pre` and `all_abs` are what makes a missing tag a failure: a source
    read both ways carries its figure from whichever reading the row's record
    used, and this gate cannot tell which.
    """
    out: dict[str, dict[str, int]] = {}
    for p in sorted((ROOT / "research").glob("*.yml")):
        doc = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
        for c in doc.get("claims") or []:
            src = c.get("source") or {}
            key = src.get("bibkey")
            if not key:
                continue
            rec = out.setdefault(key, {"n": 0, "pre": 0, "abs": 0})
            rec["n"] += 1
            if src.get("preprint"):
                rec["pre"] += 1
            if "abstract_only" in str((c.get("evidence") or {}).get(
                    "text_access", "")):
                rec["abs"] += 1
    return out


def main() -> int:
    if not TARGET.exists():
        print(f"{TARGET.name} not present; nothing to check")
        return 0
    index = claims_by_bibkey()
    prov = provenance_by_bibkey()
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
        source_cell = (cells[-1] if cells else "").lower()
        for key in keys:
            if key not in index:
                fails.append(f"{TARGET.name}:{lineno}: no claim records for "
                             f"{key!r}")
                continue
            p = prov.get(key, {"n": 0, "pre": 0, "abs": 0})
            tagged_pre = "preprint" in source_cell
            tagged_abs = "abstract" in source_cell
            if tagged_pre and not p["pre"]:
                fails.append(f"{TARGET.name}:{lineno}: row tags {key!r} as a "
                             f"preprint and no record on it is flagged one")
            if tagged_abs and not p["abs"]:
                fails.append(f"{TARGET.name}:{lineno}: row tags {key!r} as "
                             f"abstract only and no record on it was read that "
                             f"way")
            if p["n"] and p["pre"] == p["n"] and not tagged_pre:
                fails.append(f"{TARGET.name}:{lineno}: every record on {key!r} "
                             f"was read in a preprint and the row does not say "
                             f"so")
            if p["n"] and p["abs"] == p["n"] and not tagged_abs:
                fails.append(f"{TARGET.name}:{lineno}: every record on {key!r} "
                             f"was read from an abstract and the row does not "
                             f"say so")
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
