#!/usr/bin/env python3
"""Propose rows the accounting tables ought to carry and do not.

check_accounting.py verifies every row that is present against its own claim
record. It cannot see a row that ought to exist and does not, which is the
failure that actually happened: chapters 10 and 11 were rebuilt after the
tables were written, and six results that belong in them sat in the research
files for weeks with nothing to notice.

This is a reporting tool, not a gate. It over-reports on purpose: a claim about
gene-level and isoform-level counts is not always a tally row, and deciding
takes a reader. Run it after any pass that adds records, and triage the output.

    python3 scripts/accounting_candidates.py
    python3 scripts/accounting_candidates.py --all   # include bibkeys already cited

Exit status is always 0. Nothing here fails a build.
"""
from __future__ import annotations

import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
TARGET = ROOT / "chapters" / "13-accounting.qmd"

# An isoform-level quantity set against the gene level, where the gene level
# shows less. These are the tally table's rows.
TALLY = re.compile(
    r"no gene-level|not differentially expressed|absent from the gene-level"
    r"|no significant gene-level|no gene-expression association"
    r"|not by gene-level|and not by summing|missed by summing"
    r"|no significant change in gene|not explained by the gene"
    r"|not shared by all isoforms|invisible at (?:the )?gene"
    r"|gene-level-invisible|opposite directions",
    re.I)

# The other side: an isoform-level yield that is partly an artefact of how it
# was counted, or a majority of output sitting in one transcript.
DEFLATE = re.compile(
    r"bookkeeping|partly an artefact|is an artefact"
    r"|gain in effective sample size|far smaller than"
    r"|major transcript|dominant transcript|one transcript carries"
    r"|unconserved|probably inconsequential",
    re.I)

ISOFORMY = re.compile(r"isoform|transcript|splic|three-prime|exon", re.I)
HAS_NUMBER = re.compile(r"\d")


def cited_bibkeys() -> set[str]:
    if not TARGET.exists():
        return set()
    return set(re.findall(r"@([A-Za-z][A-Za-z0-9]*)", TARGET.read_text(encoding="utf-8")))


def main() -> int:
    show_all = "--all" in sys.argv[1:]
    have = cited_bibkeys()
    rows: list[tuple[str, str, str, str, str]] = []
    for path in sorted((ROOT / "research").glob("*.yml")):
        doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        for claim in doc.get("claims") or []:
            text = claim.get("claim") or ""
            if not HAS_NUMBER.search(text) or not ISOFORMY.search(text):
                continue
            which = "tally" if TALLY.search(text) else "deflationary" if DEFLATE.search(text) else None
            if which is None:
                continue
            key = (claim.get("source") or {}).get("bibkey") or "(no bibkey)"
            if key in have and not show_all:
                continue
            rows.append((which, path.name, claim.get("id", "?"), key, text))

    if not rows:
        print("no candidate rows: every matching claim's source is already cited in the chapter")
        return 0

    for which in ("tally", "deflationary"):
        group = [r for r in rows if r[0] == which]
        if not group:
            continue
        print(f"\n=== candidates for the {which} table ({len(group)}) ===")
        for _, fname, cid, key, text in group:
            print(f"\n{fname}  {cid}  [{key}]")
            print(f"  {text[:300]}")
    print(f"\n{len(rows)} candidate(s). This tool over-reports; triage before adding a row.")
    print("Every row must give the figure as its source states it, and check_accounting.py")
    print("requires each number in the row to appear in a claim for the row's own bibkey.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
