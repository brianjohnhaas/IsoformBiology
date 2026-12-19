#!/usr/bin/env python3
"""Flag chapter prose that overlaps verbatim with recorded source quotes.

The audit quotes in research/*.yml are the only source text we ever store, so
this is the one place a close paraphrase can be caught mechanically. Any shared
span of N+ consecutive words between a chapter and a quote gets flagged.

This is a smoke alarm, not a plagiarism detector. It cannot see text we never
recorded. A clean run means "no overlap with what we stored", nothing stronger.

Usage:
    python3 scripts/check_overlap.py [--n 8] [--quiet]
Exit status 1 if anything is flagged, so CI can gate on it.
"""
from __future__ import annotations

import argparse
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

# Shared technical phrasing that is not plagiarism -- names of things, standard
# terms of art. Overlap consisting only of these is noise.
STOPSPANS = re.compile(
    r"^(?:(?:the|of|and|in|a|an|to|for|with|by|from|that|is|are|was|were|"
    r"alternative|splicing|isoform|isoforms|transcript|transcripts|rna|mrna|"
    r"pre-mrna|gene|genes|exon|exons|intron|introns|sequencing|long-read|"
    r"single-cell|expression|human|mouse)\s*)+$",
    re.I,
)


# A number is one word. Splitting 203,672 into "203" and "672", or 2.7 into
# "2" and "7", let a short shared phrase reach the 8-word threshold on digits
# alone and reported overlap where there was none.
TOKEN = re.compile(r"\d+\.\d+|[A-Za-z0-9'\-]+")

# Typographic punctuation, folded to ASCII before tokenising.
#
# Why this is here. The token pattern above accepts a straight apostrophe and
# not a curly one, so a stored quote carrying U+2019 tokenised "gene's" as two
# words while a chapter carrying U+0027 tokenised it as one. Every shingle
# across that point then failed to align, and an eight-word span copied
# verbatim out of an audit quote scored zero shared 8-grams. The glossary's DTU
# entry had exactly that and this gate reported the file clean. Sources and
# publishers use curly quotation marks as a matter of course, so the defect
# fires precisely where the text came from a document rather than from a
# keyboard, which is the case this gate exists for.
PUNCT = str.maketrans({
    "\u2018": "'", "\u2019": "'", "\u201a": "'", "\u201b": "'",
    "\u2032": "'", "\u00b4": "'", "\u0060": "'",
    "\u2010": "-", "\u2011": "-", "\u2012": "-", "\u2013": "-",
    "\u2014": "-", "\u2015": "-", "\u2212": "-",
    "\u00a0": " ", "\u2009": " ", "\u202f": " ",
})


def words(text: str) -> list[str]:
    text = text.translate(PUNCT)
    text = re.sub(r"(?<=\d),(?=\d\d\d)", "", text.lower())
    return TOKEN.findall(text)


def shingles(ws: list[str], n: int) -> set[tuple[str, ...]]:
    return {tuple(ws[i : i + n]) for i in range(len(ws) - n + 1)}


def load_quotes() -> list[tuple[str, str, str]]:
    """Return (area_file, claim_id, quote), parsed as YAML.

    This used to be a hand-rolled line scanner, to avoid depending on pyyaml.
    It read only the FIRST line of any quote that pyyaml had wrapped across
    several, so most stored quotes were being compared at a fraction of their
    length and the gate passed on overlaps that were really there. One was
    found the day this was fixed: a chapter sentence shared eight words with a
    quote whose match fell on the second line. CI already installs pyyaml.
    """
    import yaml

    out = []
    for path in sorted((ROOT / "research").glob("*.yml")):
        doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        for claim in doc.get("claims") or []:
            quote = ((claim.get("evidence") or {}).get("quote") or "").strip()
            if quote:
                out.append((path.name, str(claim.get("id", "?")), quote))
    return out


def strip_markup(text: str) -> str:
    text = re.sub(r"```.*?```", " ", text, flags=re.S)          # code blocks
    # Callout fences carry no prose; drop them whole.
    text = re.sub(r"^\s*:::.*$", " ", text, flags=re.M)
    # A heading IS prose and is read first. Blanking the whole line meant no
    # heading in this book was ever checked against a source quote, and a
    # review found three defects living in headings. Strip the marker and the
    # {#id} attribute, keep the words.
    text = re.sub(r"^\s*#+\s*", " ", text, flags=re.M)
    text = re.sub(r"\{#[^}]*\}", " ", text)
    text = re.sub(r"\[[^\]]*\]\([^)]*\)", " ", text)            # links
    text = re.sub(r"\[@[^\]]*\]|@[a-z]+-[\w-]+", " ", text)     # citations, xrefs
    text = re.sub(r"\"[^\"]{0,400}\"", " ", text)               # explicit quotations
    return text


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=8, help="shared-word span to flag")
    ap.add_argument("--quiet", action="store_true")
    # Without this, the only way to check a draft was to put it where the glob
    # looks, which means appending it to a chapter other agents are using. A
    # writer did exactly that so it could check its own prose, the orchestrator's
    # blanket commit swept 241 lines of draft into the chapter stub, and the
    # chapter was only correct again two commits later. The gate's interface was
    # the reason: a check that cannot be pointed at a file forces unsafe
    # behaviour from anyone who wants to be careful.
    ap.add_argument("paths", nargs="*", type=pathlib.Path,
                    help="files to check; default is every chapter and index.qmd")
    args = ap.parse_args()

    quotes = load_quotes()
    if not quotes:
        print("No audit quotes found in research/*.yml -- nothing to check against.")
        return 0

    qshingles: dict[tuple[str, ...], tuple[str, str]] = {}
    for area, cid, q in quotes:
        for sh in shingles(words(q), args.n):
            qshingles.setdefault(sh, (area, cid))

    flagged = 0
    if args.paths:
        chapters = [pathlib.Path(p) for p in args.paths]
    else:
        chapters = sorted((ROOT / "chapters").glob("*.qmd")) + [ROOT / "index.qmd"]
    for ch in chapters:
        if not ch.exists():
            continue
        ws = words(strip_markup(ch.read_text(encoding="utf-8")))
        hits = []
        for sh in shingles(ws, args.n):
            if sh in qshingles and not STOPSPANS.match(" ".join(sh)):
                hits.append((" ".join(sh), qshingles[sh]))
        if hits:
            flagged += len(hits)
            try:
                label = ch.relative_to(ROOT)
            except ValueError:
                # A path given on the command line, or reached through a
                # different symlink view of the same tree. Before this, the
                # gate raised here and died in a traceback *only when it had
                # found something*, which is the worst possible moment.
                label = ch
            print(f"\n{label}: {len(hits)} overlapping span(s)")
            for span, (area, cid) in sorted(hits):
                print(f'  "{span}"\n    <- {area} {cid}')

    if flagged:
        print(
            f"\n{flagged} span(s) of {args.n}+ words match recorded source text.\n"
            "Restate in your own words, or make it an explicit attributed quotation."
        )
        return 1
    if not args.quiet:
        print(
            f"OK: no {args.n}+ word overlap between "
            f"{len(chapters)} chapter(s) and {len(quotes)} recorded quote(s)."
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
