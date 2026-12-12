#!/usr/bin/env python3
"""Catch prose that restates wording a records review removed from a claim.

A records review reads a claim against its source and narrows it: a hedge the
source kept is restored, a scope that had widened is pulled back, an absolute
becomes the source's qualified form. The correction is written into the
record's `note:` in a regular shape, quoting the wording that was withdrawn:

    'cannot establish' becomes the source's 'may not be sufficient'
    'a good deal was known' is replaced by the source's 'increasing information'
    the gloss that the earlier assays could identify the site 'only as a region'
    is dropped from the claim as the researcher's own

And then the prose says the withdrawn thing anyway. Chapter 4's review found
thirteen of these in one chapter and called grepping for them the single most
productive thing a later pass could do. Chapter 1's review found more. Nothing
caught them, because every gate checks the prose against the claim as it stands
now, and a withdrawn phrase is precisely what the claim no longer contains.

Scope, which is the part that makes this usable. A withdrawn phrase is matched
only inside a section that cites the record's own bibkey. Several withdrawn
phrases are ordinary English -- "did not", "the same conclusion" -- and a
book-wide search for them would drown the real hits. This project has been
bitten three times by a gate whose haystack was wider than the thing it
licensed; the fix each time was to narrow the haystack to the thing that
licenses it, and that is what the bibkey scoping does here. Phrases shorter
than three words are skipped for the same reason.

A sentence that legitimately needs the withdrawn wording -- quoting it to
discuss it, say -- declares itself on the line:

    <!-- withdrawn-ok: only as a region  the chapter is discussing the phrase -->

Usage:
    python3 scripts/check_withdrawn.py [chapters/*.qmd ...]
Exit 1 on any failure.
"""
from __future__ import annotations

import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
Q = r"[\"'‘“]([^\"'‘’“”]{6,90})[\"'’”]"
WITHDRAWN = [
    re.compile(Q + r"\s+(?:becomes|is replaced by|is narrowed to|gives way to"
               r"|is dropped|is removed|no longer)"),
    re.compile(r"(?:dropped|removed|replaced|withdrew|struck|no longer says)\s+" + Q),
]
CITE = re.compile(r"@([A-Za-z][\w:-]*)")
HEADING = re.compile(r"^#{1,6}\s")
OK = re.compile(r"<!--\s*withdrawn-ok:\s*([^-]+?)\s{2,}")


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip().lower()


def withdrawn_phrases() -> dict[str, list[tuple[str, str]]]:
    """bibkey -> [(record id, withdrawn phrase)]"""
    out: dict[str, list[tuple[str, str]]] = {}
    for p in sorted((ROOT / "research").glob("*.yml")):
        doc = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
        if not isinstance(doc, dict):
            continue
        for c in doc.get("claims") or []:
            key = (c.get("source") or {}).get("bibkey")
            note = c.get("note") or ""
            if not key or not note:
                continue
            for pat in WITHDRAWN:
                for m in pat.finditer(note):
                    phrase = m.group(1).strip()
                    if len(phrase.split()) >= 3:
                        out.setdefault(key, []).append(
                            (str(c.get("id", "?")), phrase))
    return out


def sections(text: str) -> list[tuple[int, str]]:
    """Split a chapter into (first line number, text) at every heading."""
    lines = text.split("\n")
    cuts = [i for i, l in enumerate(lines) if HEADING.match(l)] or [0]
    if cuts[0] != 0:
        cuts.insert(0, 0)
    out = []
    for a, b in zip(cuts, cuts[1:] + [len(lines)]):
        out.append((a + 1, "\n".join(lines[a:b])))
    return out


def main(argv: list[str]) -> int:
    paths = [pathlib.Path(a) for a in argv[1:]] or sorted(
        (ROOT / "chapters").glob("*.qmd"))
    phrases = withdrawn_phrases()
    n = sum(len(v) for v in phrases.values())
    fails: list[str] = []

    for path in paths:
        text = path.read_text(encoding="utf-8")
        allowed = {norm(m) for m in OK.findall(text)}
        for line_no, sec in sections(text):
            cited = set(CITE.findall(sec))
            body = norm(sec)
            for key in cited & phrases.keys():
                for rid, phrase in phrases[key]:
                    if norm(phrase) in allowed:
                        continue
                    if norm(phrase) in body:
                        fails.append(
                            f"{path.name}:{line_no}: the section citing "
                            f"@{key} contains {phrase!r}, which a records "
                            f"review withdrew from {rid}'s claim. The record "
                            f"no longer says it, so neither may the prose.")

    for f in fails:
        print("FAIL: " + f)
    print(f"\n{len(paths)} chapter(s) against {n} withdrawn wording(s) from "
          f"{len(phrases)} source(s); {len(fails)} failure(s).")
    if fails:
        print("A correction that the prose undoes is worse than no correction, "
              "because the record now certifies the opposite of what is printed.")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
