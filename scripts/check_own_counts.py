#!/usr/bin/env python3
"""Recompute every count a chapter makes about this book's own corpus.

THE HOLE THIS CLOSES. A chapter may state facts about the corpus it was built
from -- how many sources it cites, how many were read as abstracts, how many
in a preprint. No source says those things, so `check_citations.py` cannot
license them from a claim, and the chapter declares them instead:

    <!-- own-count: cited=125 preprint=15 abstract=21 preprint_only=14 -->

That gate then does `found -= declared`, which means **it passes whatever the
declaration says**. On 2026-12-18 six chapters gained such declarations in one
evening and nothing in the repository could check one of them. A writer who
mistypes a count, or whose count was right last month, gets a green gate.

This tool recomputes each named quantity from the chapter's own citations and
the records' `source.preprint` and `evidence.text_access` fields, and reports
every declaration that does not reproduce. It is a GATE: a wrong number here
is a false statement in the book with no editorial judgement attached.

The names, each counted over the distinct bibkeys a chapter cites:
    cited          every one of them
    preprint       those with at least one record flagged `preprint`
    preprint_only  those whose records are ALL flagged `preprint`
    abstract       those with at least one record at `text_access:
                   abstract_only`

An unlabelled number in a declaration cannot be checked and is reported as
unverifiable rather than passed in silence, which is the failure mode this
whole file exists to argue against.

Usage:
    python3 scripts/check_own_counts.py [chapters/...]
Exit 1 on any mismatch.
"""
from __future__ import annotations

import collections
import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
DECL = re.compile(r"<!--\s*own-count:\s*(.*?)\s*-->")
PAIR = re.compile(r"([a-z_]+)\s*=\s*([0-9][0-9,]*)")
BARE = re.compile(r"(?<![\w=])([0-9][0-9,]*)(?![\w=])")
CITE = re.compile(r"@([A-Za-z][A-Za-z0-9]+)")
NOT_A_SOURCE = ("sec", "fig", "tbl", "eq")


def index() -> tuple[dict, dict, dict]:
    pre = collections.Counter()
    journal = collections.Counter()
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
                pre[bk] += 1
            else:
                journal[bk] += 1
            ta = (r.get("evidence") or {}).get("text_access")
            if ta:
                access[bk].add(ta)
    return pre, journal, access


def main(argv: list[str]) -> int:
    pre, journal, access = index()
    paths = [pathlib.Path(a) for a in argv] or sorted(
        (ROOT / "chapters").glob("*.qmd"))
    bad = unverifiable = checked = 0
    for path in paths:
        text = path.read_text()
        decls = list(DECL.finditer(text))
        if not decls:
            continue
        cited = {k for k in CITE.findall(text)
                 if not k.startswith(NOT_A_SOURCE)}
        truth = {
            "cited": len(cited),
            "preprint": sum(1 for k in cited if pre[k]),
            # NOT "no journal version exists". `journal[bk]` counts records
            # on that bibkey NOT flagged preprint, so `preprint_only` means
            # every record on the source was read as a preprint, and says
            # nothing about whether a journal version exists or is held. Five
            # of chapter 7's nineteen carry a journal name and a journal DOI
            # and are counted here all the same. A callout reasoned from this
            # number to "it holds no journal version at all" on 2026-12-19 and
            # was false for those five. The name is kept because seventeen
            # declarations use it; the meaning is here.
            "preprint_only": sum(1 for k in cited if pre[k] and not journal[k]),
            "abstract": sum(1 for k in cited
                            if "abstract_only" in access.get(k, set())),
        }
        for m in decls:
            line = text[:m.start()].count("\n") + 1
            body = m.group(1)
            pairs = PAIR.findall(body)
            for name, raw in pairs:
                want = int(raw.replace(",", ""))
                if name not in truth:
                    print(f"FAIL {path.name}:{line}  unknown count name "
                          f"'{name}'; known: {', '.join(sorted(truth))}")
                    bad += 1
                    continue
                checked += 1
                if want != truth[name]:
                    print(f"FAIL {path.name}:{line}  {name} declared {want}, "
                          f"recomputed {truth[name]}")
                    bad += 1
            labelled = {r for _, r in pairs}
            for raw in BARE.findall(PAIR.sub(" ", body)):
                if raw in labelled:
                    continue
                print(f"  ?  {path.name}:{line}  unlabelled number {raw} "
                      f"cannot be checked; write it as name=value")
                unverifiable += 1
    print(f"\n{checked} declared count(s) recomputed, {bad} that do not "
          f"reproduce, {unverifiable} unverifiable.")
    if unverifiable and not bad:
        print("An unlabelled number is not a pass. Label it or remove it.")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
