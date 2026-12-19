#!/usr/bin/env python3
"""Every chapter that leans on preprints or abstracts has to say so.

Why this exists. On 2026-12-18 a sweep found four chapters citing sources this
book read in a preprint, or read only as an abstract, with no disclosure
anywhere in the file. The worst was chapter 7, the book's most clinical
chapter, where the word "preprint" appeared nowhere while 15 of its 125
sources were read in one and 14 of those have no journal version in this
corpus. None of the four could have been found by reading a chapter: each
looked complete on its own, and the gap is only visible by joining the
chapter's citations to the records' `source.preprint` and
`evidence.text_access` fields.

This is a REPORT, not a gate, and it exits 0. Whether a chapter's disclosure
is adequate is an editorial judgement, and a chapter may reasonably name its
preprints inline instead of counting them in a callout. What the tool can say
is that a chapter leaning on either kind of source and never using the word is
not making a judgement at all.

The test is deliberately crude: does the word appear anywhere in the file. A
chapter that passes this can still disclose badly. A chapter that fails it is
silent.

Usage:
    python3 scripts/check_source_disclosure.py
"""
from __future__ import annotations

import collections
import pathlib
import re

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
CITE = re.compile(r"@([A-Za-z][A-Za-z0-9]+)")
NOT_A_SOURCE = ("sec", "fig", "tbl", "eq")


def source_index() -> tuple[dict, dict]:
    preprint: dict[str, int] = collections.Counter()
    access: dict[str, set] = collections.defaultdict(set)
    for f in sorted((ROOT / "research").glob("*.yml")):
        data = yaml.safe_load(f.read_text())
        recs = data if isinstance(data, list) else data.get(
            "claims", data.get("records", []))
        for r in recs or []:
            s = r.get("source") or {}
            bk = s.get("bibkey")
            if not bk:
                continue
            if s.get("preprint"):
                preprint[bk] += 1
            ta = (r.get("evidence") or {}).get("text_access")
            if ta:
                access[bk].add(ta)
    return preprint, access


def main() -> int:
    preprint, access = source_index()
    silent = 0
    for path in sorted((ROOT / "chapters").glob("*.qmd")):
        text = path.read_text()
        cited = {k for k in CITE.findall(text)
                 if not k.startswith(NOT_A_SOURCE)}
        pp = sorted(k for k in cited if preprint.get(k))
        ab = sorted(k for k in cited if "abstract_only" in access.get(k, set()))
        low = text.lower()
        gaps = []
        if pp and "preprint" not in low:
            gaps.append(f"{len(pp)} preprint source(s), never says 'preprint'")
        if ab and "abstract" not in low:
            gaps.append(f"{len(ab)} abstract-only source(s), never says 'abstract'")
        state = "SILENT" if gaps else "ok    "
        print(f"{state} {path.name:34} {len(cited):4} cited, "
              f"{len(pp):3} preprint, {len(ab):3} abstract-only")
        for g in gaps:
            print(f"         - {g}")
            silent += 1
    print(f"\n{silent} undisclosed reliance(s) across "
          f"{len(list((ROOT / 'chapters').glob('*.qmd')))} chapters.")
    print("A chapter that passes this can still disclose badly; one that fails "
          "it is silent.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
