#!/usr/bin/env python3
"""Does "fourteen years later" match the years of the works it sits between?

A close read of chapter 6 found this sentence: "A third property came from a
mouse study fourteen years later." The two works are 2011 and 2015, both in the
records' own `source.year`. It is four. Three reviews and eleven gates had
passed over it, because the error is in a relation between two numbers that
appear nowhere near each other: one is a word in the prose, the others are a
metadata field in two different YAML records.

So this reads every "<n> years later" in the chapters, collects the publication
years of the sources cited in the same paragraph, and asks whether any pair of
them is <n> apart.

It still over-reports, and is a reporting tool rather than a gate: a gap can be
between two events rather than two papers, which is what both of its remaining
hits on this book are. "The patient died three years after treatment began" is
not a claim about two publication dates.

But it says nothing where it knows nothing. A paragraph citing one work, or
none, cannot contradict a gap at all, and reporting those was eight of its first
nine hits. It speaks only when two or more publication years sit in front of it.

Usage: python3 scripts/check_year_gaps.py [chapters/*.qmd ...]
Exit status is always 0.
"""
from __future__ import annotations

import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent

WORDS = {
    "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6,
    "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11,
    "twelve": 12, "thirteen": 13, "fourteen": 14, "fifteen": 15,
    "sixteen": 16, "seventeen": 17, "eighteen": 18, "nineteen": 19,
    "twenty": 20, "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60,
}
GAP = re.compile(
    r"\b(" + "|".join(WORDS) + r"|\d{1,2})\s+years\s+"
    r"(later|earlier|after|before|apart|afterwards)\b", re.I)
CITE = re.compile(r"@([A-Za-z][A-Za-z0-9]*)")


def years_by_bibkey() -> dict[str, set[int]]:
    out: dict[str, set[int]] = {}
    for p in sorted((ROOT / "research").glob("*.yml")):
        doc = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
        for rec in doc.get("claims") or []:
            src = rec.get("source") or {}
            key, yr = src.get("bibkey"), src.get("year")
            if key and isinstance(yr, int):
                out.setdefault(key, set()).add(yr)
    return out


def value(token: str) -> int:
    return int(token) if token.isdigit() else WORDS[token.lower()]


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    files = [pathlib.Path(a) for a in args] or sorted(
        (ROOT / "chapters").glob("*.qmd"))
    years = years_by_bibkey()

    checked = 0
    flagged: list[str] = []
    for path in files:
        text = path.read_text(encoding="utf-8")
        # Paragraphs, so a gap is read against the works beside it.
        offset = 0
        for para in text.split("\n\n"):
            start = text.index(para, offset)
            offset = start + len(para)
            hits = list(GAP.finditer(para))
            if not hits:
                continue
            keys = [k for k in CITE.findall(para)
                    if not k.startswith(("sec", "fig", "tbl"))]
            seen = sorted({y for k in keys for y in years.get(k, ())})
            gaps = {abs(a - b) for a in seen for b in seen if a != b}
            for m in hits:
                n = value(m[1])
                # Silence where there is no evidence. A paragraph citing one
                # work, or none, cannot contradict a gap, and saying so anyway
                # was eight of this check's first nine hits. It speaks only
                # when two or more publication years are in front of it.
                if len(seen) < 2:
                    continue
                checked += 1
                if n in gaps:
                    continue
                line = text[:start].count("\n") + 1
                flagged.append(
                    f"{path.name}:~{line}: {m[0]!r}\n"
                    f"      years of the works cited in that paragraph: "
                    f"{seen if seen else 'none recorded'}\n"
                    f"      gaps available: "
                    f"{sorted(gaps) if gaps else 'none'}")

    for f in flagged:
        print(f"  - {f}")
    print(f"\n{checked} '<n> years later' phrase(s) checked, "
          f"{len(flagged)} where no pair of cited works is that far apart.")
    if flagged:
        print("Over-reports by construction: the gap may be between two events "
              "rather than two papers.\nEach hit needs a reader.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
