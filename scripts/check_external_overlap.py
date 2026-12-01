#!/usr/bin/env python3
"""Shared-wording check against source text the CI gates cannot see.

check_overlap.py compares the chapters against the audit quotes stored in
research/*.yml, and check_claim_echo.py compares each claim against the quotes
in its own file. Both are blind to any source text that was read but not stored,
which is exactly the situation when a paper arrives as a PDF from outside the
corpus: the reading pass sees the whole paper and the gates see twenty-five
words of it.

This script closes that hole for one case at a time. Give it the files to check
and a directory of plain-text sources, and it reports every run of N or more
shared words. Hits inside a stored `quote:` are expected and are reported
separately, because those are deliberate.

    scripts/check_external_overlap.py --sources <dir> [--n 8] <file> [<file>...]

Exit status is 1 if anything outside a stored quote matches, so it can gate a
commit. Expect some noise from standard terminology: gene and cell line names,
"alternative splicing", "resistance to BRAF inhibitors". Judge each hit; a span
that carries the source's phrasing rather than its vocabulary is the defect.
"""
from __future__ import annotations
import argparse, pathlib, re, sys

WORD = re.compile(r"[A-Za-z0-9']+")


def words(text: str) -> list[str]:
    return [w.lower() for w in WORD.findall(text)]


def grams(ws: list[str], n: int) -> dict[tuple[str, ...], int]:
    return {tuple(ws[i:i + n]): i for i in range(len(ws) - n + 1)}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sources", required=True)
    ap.add_argument("--n", type=int, default=8)
    ap.add_argument("files", nargs="+")
    a = ap.parse_args()

    src_dir = pathlib.Path(a.sources)
    src_files = sorted(p for p in src_dir.iterdir()
                       if p.suffix in {".txt", ".lines", ".md"})
    if not src_files:
        print(f"no source text in {src_dir}", file=sys.stderr)
        return 2

    source: dict[tuple[str, ...], str] = {}
    for p in src_files:
        for g in grams(words(p.read_text(errors="replace")), a.n):
            source.setdefault(g, p.name)

    print(f"{len(source)} distinct {a.n}-grams from {len(src_files)} sources\n")

    bad = expected = 0
    for f in a.files:
        path = pathlib.Path(f)
        text = path.read_text()
        # Spans inside a stored audit quote are deliberate. Collect them so a
        # hit can be attributed rather than counted against the file.
        # A record's title: and authors: fields are SUPPOSED to reproduce the
        # paper's own title and byline, and a reference list reproduces both.
        # Counting those as copied wording buries the real signal, so they are
        # collected alongside the stored quotes as expected matches.
        quoted = set()
        pat = r"(?:quote|title|authors):\s*(?:\n\s+)?(.+?)(?=\n\s*\w+:|\n- |\Z)"
        for m in re.finditer(pat, text, re.S):
            for g in grams(words(m.group(1)), a.n):
                quoted.add(g)

        ws = words(text)
        hits = []
        i = 0
        gs = grams(ws, a.n)
        for g, pos in sorted(gs.items(), key=lambda kv: kv[1]):
            if g in source:
                hits.append((pos, g, source[g], g in quoted))
        # Collapse overlapping hits into maximal runs.
        runs = []
        for pos, g, src, inq in hits:
            if runs and pos <= runs[-1][1] + 1 and runs[-1][3] == inq:
                runs[-1][1] = pos
            else:
                runs.append([pos, pos, src, inq])

        print(f"--- {f}")
        if not runs:
            print("    clean\n")
            continue
        for start, last, src, inq in runs:
            span = " ".join(ws[start:last + a.n])
            tag = "in stored quote" if inq else "OUTSIDE QUOTE"
            if inq:
                expected += 1
            else:
                bad += 1
            print(f"    [{tag}] {src}  ({last + a.n - start} words)")
            print(f"      {span}")
        print()

    print(f"{bad} run(s) outside a stored quote, {expected} inside one.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
