#!/usr/bin/env python3
"""Report claim records no chapter cites, per chapter, newest first.

The failure this exists for: chapter 2's prose was last written on 2026-11-22,
two research passes landed on 2026-12-05, and seventy records sat cited nowhere
for three weeks. Nothing in the repository could see it. Every gate checks that
what the prose says is supported; none checks that what the records support has
been said.

A record may legitimately go uncited, so this is a reporting tool and not a
gate. What it is good at is the shape that actually went wrong: a contiguous
block of ids from one research pass, none of them cited, which means no writer
has seen that pass.

    python3 scripts/uncited_records.py
    python3 scripts/uncited_records.py research/02-animals.yml   # one file, ids listed
    python3 scripts/uncited_records.py --ids                     # list every id

Exit status is always 0.
"""
from __future__ import annotations

import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
CITE = re.compile(r"@([A-Za-z][A-Za-z0-9]*)")
IDNUM = re.compile(r"^([A-Za-z]+)-(\d+)$")


def cited_everywhere() -> set[str]:
    """Every bibkey cited in any .qmd in the book, not just the matching chapter.

    A record's source may legitimately be cited from another chapter, and
    scoping this per chapter reported dozens of false positives.
    """
    keys: set[str] = set()
    for d in ("chapters", "walkthroughs", "."):
        for p in sorted((ROOT / d).glob("*.qmd")):
            keys |= set(CITE.findall(p.read_text(encoding="utf-8")))
    return keys


def runs(ids: list[str]) -> list[str]:
    """Collapse sorted ids into contiguous ranges, which is the signal."""
    buckets: dict[str, list[int]] = {}
    loose: list[str] = []
    for i in ids:
        m = IDNUM.match(i)
        if m:
            buckets.setdefault(m.group(1), []).append(int(m.group(2)))
        else:
            loose.append(i)
    out: list[str] = []
    for prefix, nums in sorted(buckets.items()):
        nums.sort()
        start = prev = nums[0]
        for n in nums[1:] + [None]:
            if n is not None and n == prev + 1:
                prev = n
                continue
            width = len(prefix) and 3
            if start == prev:
                out.append(f"{prefix}-{start:0{width}d}")
            else:
                out.append(f"{prefix}-{start:0{width}d} to {prefix}-{prev:0{width}d}")
            if n is not None:
                start = prev = n
    return out + sorted(loose)


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    show_ids = "--ids" in sys.argv[1:] or len(args) == 1
    cited = cited_everywhere()
    paths = [ROOT / a for a in args] if args else sorted((ROOT / "research").glob("*.yml"))

    total = 0
    for path in paths:
        doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        claims = doc.get("claims") or []
        missing = [c for c in claims
                   if (c.get("source") or {}).get("bibkey")
                   and (c["source"]["bibkey"] not in cited)]
        if not missing:
            print(f"  ok   {path.name}  ({len(claims)} records, all sources cited)")
            continue
        total += len(missing)
        ids = [c.get("id", "?") for c in missing]
        bibkeys = sorted({c["source"]["bibkey"] for c in missing})
        print(f"\n  {path.name}: {len(missing)} of {len(claims)} records cite nowhere, "
              f"{len(bibkeys)} source(s)")
        for r in runs(ids):
            print(f"      {r}")
        if show_ids:
            for k in bibkeys:
                print(f"      source: {k}")

    print(f"\n{total} record(s) whose source no chapter cites.")
    if total:
        print("A contiguous run means a whole research pass no writer has seen.")
        print("Triage each: unused material, superseded, or out of the chapter's scope.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
