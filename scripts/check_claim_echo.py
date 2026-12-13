#!/usr/bin/env python3
"""No claim record may reuse 8 consecutive words from any audit quote in its file.

This is the upstream half of `check_overlap.py`, and it exists because that gate
alone is not enough.

A record's `claim:` is meant to be the researcher's own sentence. The `quote:`
beside it is a byte-exact fragment of the source, kept only so a later reader can
audit the claim, and never published. The writing pass works from a digest that
withholds the quotes, so the writer cannot copy a source sentence directly. What
the writer can do is copy a claim, and if that claim carries the source's wording
then the source's wording reaches the book through a field nobody was watching.

That is not hypothetical. When this check was first run across the whole book it
found 75 such records in nine of the twelve research files. The three files it
found nothing in are the three whose passes had already run it by hand.

It checks each claim against EVERY quote in EVERY research file, not only its
own and not only its file's, because each narrower version missed the thing the
gate exists to catch. A records editor found a claim sharing an eleven-word run
with a DIFFERENT record's quote and said so; widening the check within the file
then found another, and that one turned out to be two records of one finding
read from a preprint copy and a published copy of the same work. The haystack
was widened again on 2026-12-12, to every file, because sources are cited from
more than one chapter: chapter 5 relies on a claim recorded in the catalogues
file, and the chapter 2 and chapter 3 files share surveys. A claim carrying
another record's quote launders the source's wording exactly as efficiently as
a claim carrying its own, and the file it sits in makes no difference to that.

The haystack is the whole repository even when one file is named on the command
line. Narrowing it with the needle would reintroduce the bug: four defects on
this project have come from a gate whose haystack was scoped to match the thing
it was checking rather than the thing that could leak.

What it still cannot see is source wording we never stored. A claim can
reproduce a span of a cited line that no record happens to quote, and nothing
mechanical here will know. One such span was found by a human reviewer reading
the line, in `ANM-062`, on 2026-12-12.

A numeral and the noun it counts are exempt in practice rather than in code: a
list of probe counts cannot be said another way, and the few records that trip
the check for that reason carry a note saying so. Prefer restating the claim.

Usage:
    scripts/check_claim_echo.py                 # every research/*.yml
    scripts/check_claim_echo.py research/06-cancer.yml
"""
from __future__ import annotations

import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
N = 8
WORD = re.compile(r"[a-z0-9']+")

# Records whose shared span is a run of numerals and the nouns they count, where
# restating would mean altering a figure. Each must carry a note saying so.
EXEMPT = {
    "TECH-004",   # two mRNA sizes in kilobases
    "TECH-017",   # three probe and gene counts in one list
}


def words(text: str) -> list[str]:
    return WORD.findall(text.lower())


def main() -> int:
    # Three writers on two chapters independently found source wording reaching
    # their prose through a *claim* at six and seven words, below this gate's
    # eight. Each rewrote the sentence and reported the near-miss. The threshold
    # is a floor, not a definition of the defect, so it is now settable: run at
    # six to see how far the claims have drifted toward the quotes beside them.
    global N
    argv = list(sys.argv[1:])
    if "--n" in argv:
        i = argv.index("--n")
        N = int(argv[i + 1])
        del argv[i:i + 2]
    paths = [pathlib.Path(a) for a in argv] or sorted(
        (ROOT / "research").glob("*.yml"))
    bad = 0
    checked = 0

    # The haystack is every quote in every research file, regardless of which
    # files were named to check. See the module docstring.
    #
    # It is one index rather than a list of per-record sets: checking every
    # claim against every record's set is quadratic, and widening the haystack
    # from one file to twelve took the whole-book run past two minutes, which
    # is long enough that somebody would have narrowed it again to make CI
    # quick. One dict keyed by n-gram is linear in the corpus.
    haystack: dict[tuple[str, ...], tuple[str, str]] = {}
    for qpath in sorted((ROOT / "research").glob("*.yml")):
        qdoc = yaml.safe_load(qpath.read_text(encoding="utf-8")) or {}
        for other in qdoc.get("claims") or []:
            qw = words((other.get("evidence") or {}).get("quote", "") or "")
            oid = str(other.get("id", "?"))
            for i in range(len(qw) - N + 1):
                haystack.setdefault(tuple(qw[i:i + N]), (oid, qpath.name))

    for path in paths:
        doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        records = doc.get("claims") or []
        for claim in records:
            cid = str(claim.get("id", "?"))
            if cid in EXEMPT:
                continue
            checked += 1
            cw = words(claim.get("claim", "") or "")
            found: dict[tuple[str, str], list[str]] = {}
            for i in range(len(cw) - N + 1):
                gram = tuple(cw[i:i + N])
                owner = haystack.get(gram)
                if owner is not None:
                    found.setdefault(owner, []).append(" ".join(gram))
            for (other_id, other_file), hits in found.items():
                bad += 1
                if other_id == cid:
                    whose = "its own quote"
                elif other_file == path.name:
                    whose = f"the quote stored against {other_id}"
                else:
                    whose = (f"the quote stored against {other_id} "
                             f"in {other_file}")
                print(f"[{path.name} {cid}] claim reuses {len(hits)} "
                      f"{N}-word span(s) from {whose}:")
                for hit in dict.fromkeys(hits):
                    print(f"    {hit}")
    print(f"\n{checked} claims checked, {bad} reusing a stored quote at "
          f"{N} words ({len(EXEMPT)} exempt).")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
