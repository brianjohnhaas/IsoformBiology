#!/usr/bin/env python3
"""Chapter prose must not transcribe the claim it was written from.

Why this exists. `check_overlap.py` compares published prose against the stored
audit quotes, which are the source's own words. It never sees the claims. So the
one artefact every sentence in this book is written from is the one artefact
nothing compares the prose against, and a writer who transcribes a claim instead
of writing from it passes every gate.

Measured on 2026-12-19, on two sections written that evening from records
written the same day. One pass shingled its own first draft against the 18
claims behind it and found **157 shared spans at eight words**, with
`check_overlap.py` green on that same draft. One of its six-word runs came from
a stored audit quote, which is the source's own words arriving on the page
through two hops: source to quote, quote to claim, claim to prose. The other
pass found the same shape in its own draft. Both rewrote.

Some overlap is unavoidable and is not a defect. A gene name, an assay name, a
cell line, a species, a figure and its unit have no synonym, and a sentence
reporting "19,722 of 54,185 assembled transcripts" shares words with its claim
because both name the same quantities. What the eight-word threshold catches is
a clause carried over whole.

**This is a report, not a gate.** It runs in seconds, but the book was written
over weeks without it, so the backlog it reports is a reading list rather than a
build failure. Run it on a chapter after writing into it:

    python3 scripts/check_prose_echo.py chapters/06-cancer.qmd
    python3 scripts/check_prose_echo.py chapters/*.qmd --n 10
    python3 scripts/check_prose_echo.py chapters/08-singlecell-spatial.qmd --fields claim,note,quote

By default it compares against `claim` text only, which is what prose is written
from. `--fields` adds `topic`, `note` and the stored `quote`; a hit against a
quote is the worst kind here, because it is the source's words.

Exit status is always 0.
"""
from __future__ import annotations

import argparse
import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
TOKEN = re.compile(r"[A-Za-z0-9'\-]+")
# Strip what is not running prose: fenced blocks, HTML comments, callout
# markers, headings, table rows, and the citation keys themselves.
FENCE = re.compile(r"^```.*?^```", re.M | re.S)
COMMENT = re.compile(r"<!--.*?-->", re.S)
CITE = re.compile(r"\[?@[A-Za-z][A-Za-z0-9:_-]*\]?")


def prose_of(path: pathlib.Path) -> str:
    text = COMMENT.sub(" ", FENCE.sub(" ", path.read_text(encoding="utf-8")))
    kept = []
    for line in text.splitlines():
        s = line.strip()
        if not s or s.startswith(("#", "|", ":::", ">", "---")):
            continue
        kept.append(s)
    return CITE.sub(" ", " ".join(kept))


def shingles(text: str, n: int) -> dict[tuple[str, ...], int]:
    words = [w.lower() for w in TOKEN.findall(text)]
    out: dict[tuple[str, ...], int] = {}
    for i in range(len(words) - n + 1):
        out[tuple(words[i:i + n])] = i
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--n", type=int, default=8)
    ap.add_argument("--fields", default="claim",
                    help="comma-separated: claim, topic, note, quote")
    args = ap.parse_args()
    fields = {f.strip() for f in args.fields.split(",") if f.strip()}

    index: dict[tuple[str, ...], str] = {}
    for p in sorted((ROOT / "research").glob("*.yml")):
        doc = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
        for c in doc.get("claims") or []:
            cid = c.get("id") or "?"
            parts = []
            if "claim" in fields:
                parts.append(str(c.get("claim") or ""))
            if "topic" in fields:
                parts.append(str(c.get("topic") or ""))
            if "note" in fields:
                parts.append(str(c.get("note") or ""))
            if "quote" in fields:
                parts.append(str((c.get("evidence") or {}).get("quote") or ""))
            for span in shingles(" ".join(parts), args.n):
                index.setdefault(span, cid)

    total = 0
    for f in args.files:
        path = pathlib.Path(f)
        words = [w.lower() for w in TOKEN.findall(prose_of(path))]
        # Coalesce overlapping shingles into maximal runs. One transcribed
        # sentence of twenty words otherwise reports as thirteen separate
        # eight-word spans, and the count stops meaning anything.
        runs: list[tuple[int, int, str]] = []
        i = 0
        while i <= len(words) - args.n:
            span = tuple(words[i:i + args.n])
            cid = index.get(span)
            if cid is None:
                i += 1
                continue
            end = i + args.n
            while (end < len(words)
                   and index.get(tuple(words[end - args.n + 1:end + 1]))
                   == cid):
                end += 1
            runs.append((i, end, cid))
            i = end - args.n + 1
        runs.sort(key=lambda r: r[1] - r[0], reverse=True)
        total += len(runs)
        print(f"{path.name}: {len(runs)} run(s) of {args.n} words or more "
              f"shared with a record")
        for start, end, cid in runs:
            print(f"    {end - start:3d} words  {cid}: "
                  f"\"{' '.join(words[start:end])}\"")
    print(f"\n{total} run(s) in all, against fields {sorted(fields)}.")
    print("A name or a figure has no synonym. A clause carried over whole is a "
          "transcription, and the prose should be written instead.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
