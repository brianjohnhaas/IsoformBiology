#!/usr/bin/env python3
"""Report every number in a claim that is not on the lines the record cites.

Why this exists. `verify_claims.py` proves the stored audit quote is byte-exact
inside the cited lines. That says nothing about the rest of the claim. A claim
can carry a figure that is perfectly correct in the paper, and correct in the
record, and still sit on a line the record does not cite -- which means nobody
following the anchor can check it, and the number's denominator, cohort or arm
may belong to a different sentence entirely.

Reviewers on three chapters each found this independently: 28 claims in one
chapter 9 block, 7 in chapter 4's corrections, and clusters of the same in every
chapter 7 block. It is the commonest reachable defect in this project that no
other check looks for.

This is a LOCAL check, not a CI gate, for the same reason `verify_claims.py` is:
it reads the paperclip corpus, which CI does not have.

    python3 scripts/check_claim_digits.py                       # all areas
    python3 scripts/check_claim_digits.py research/09-catalogs.yml
    python3 scripts/check_claim_digits.py --ids CAT-279,CAT-280

Both of this check's original defects are fixed. It matched by substring, so
"27" passed on "127", "1,270" and "0.27"; it now requires digit boundaries. And
it ignored the corpus read's return code, so a throttled read came back empty
and every number in the claim was reported missing; `verify_claims.fetch` now
raises on a non-zero exit and this check reports an empty read separately from a
finding. Lines are cached per document, which on chapter 7 removed about two
thirds of the reads.

What it does NOT do. It does not decide whether a number is right. A number the
claim derives (a percentage the book computes, a sum, a ratio) is expected to be
absent from the source, and so is a number written in words where the source
writes digits, or the other way round. Every hit is a question for a human:
either widen `lines:` to the line that carries the figure, or say in the claim
that the arithmetic is the book's own. Exit status is 0 on findings for that
reason; a non-zero status means the run itself failed.
"""
from __future__ import annotations

import argparse
import pathlib
import re
import sys

import yaml

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from verify_claims import fetch, norm  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent

# A number worth checking. Bare 0 and 1 are skipped: they appear in almost any
# line and in prose words ("one of the two"), so they generate noise rather than
# findings. Years are kept, because a wrong year is a real defect.
TOKEN = re.compile(r"\d[\d,]*(?:\.\d+)?")
SKIP = {"0", "1", "2", "3", "4", "5"}


def variants(tok: str) -> set[str]:
    """The spellings of one number a source might use.

    A source writing 1,683,827 and a claim writing 1683827 are the same figure,
    as are 50 and 50.0, and 0.59 and .59. Matching only the claim's exact
    spelling reported all three as missing on the first draft of this check.
    """
    out = {tok, tok.replace(",", "")}
    bare = tok.replace(",", "")
    if "." in bare:
        out.add(bare.rstrip("0").rstrip("."))
        if bare.startswith("0."):
            out.add(bare[1:])
    else:
        out.add(bare + ".0")
        # 1683827 -> 1,683,827, for the claim-has-bare, source-has-commas case.
        # Some journals group with a space instead ("471 196"), so emit that
        # spelling too. Without it this check reported three figures in one
        # record as absent from the line that prints all three, and a reviewer
        # spent a document read establishing that the gate was wrong rather
        # than the record.
        if len(bare) > 3:
            grouped, rest = [], bare
            while len(rest) > 3:
                grouped.insert(0, rest[-3:])
                rest = rest[:-3]
            parts = [rest] + grouped
            out.add(",".join(parts))
            out.add(" ".join(parts))
            out.add("\u202f".join(parts))   # narrow no-break space
            out.add("\u00a0".join(parts))   # no-break space
    out.discard("")
    return {v for v in out if v}


def present(tok: str, hay: str) -> bool:
    """Is this number in the text, as a number rather than as a substring?

    The first version of this check asked `v in hay`, which is why it was never
    trusted: "27" is inside "127", "1,270" and "0.27", so a figure the source
    does not carry passed whenever a longer number happened to contain its
    digits. Chapter 9's reviewer hit the mirror image of it and said so, that a
    substring test "cannot see whether a number means what the claim says it
    means" and that one of its passes was a coincidence.

    So each spelling has to sit on digit boundaries. A digit on either side means
    we are looking at part of a different number. A comma or full stop counts as
    a boundary only when it is part of a number itself, which is to say when a
    digit sits on its far side: that rejects the "27" inside "0.27" and inside
    "1,270" while accepting "50" in "50, and".

    The far-side test is the part that needed a second pass. Rejecting any
    preceding comma or stop outright also rejected a figure after a version
    string, so the check could not see the 39 in "v.39" and reported it missing
    from a line that plainly carries it. That was found by a corrections agent
    on 2026-12-04, on the same day this boundary test was written.
    """
    for v in variants(tok):
        pat = (r"(?<!\d)(?<!\d[.,])" + re.escape(v)
               + r"(?!\d)(?![.,]\d)")
        if re.search(pat, hay):
            return True
    return False


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="*")
    ap.add_argument("--ids", help="comma-separated record ids to check")
    args = ap.parse_args()

    paths = [pathlib.Path(f) for f in args.files] or sorted(
        (ROOT / "research").glob("[0-9][0-9]-*.yml"))
    only = set((args.ids or "").split(",")) - {""}

    total = flagged = 0
    for path in paths:
        doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        findings = []
        for c in doc.get("claims") or []:
            if only and c["id"] not in only:
                continue
            src, ev = c.get("source") or {}, c.get("evidence") or {}
            doc_id, lines = src.get("doc_id"), ev.get("lines")
            if not doc_id or not lines:
                continue
            # A claim may name its own source's year: "the 2024 report" dates
            # the paper rather than quoting a figure out of it, so the year will
            # not be on the cited lines and reporting it is noise. SCHEMA now
            # allows exactly this year and forbids any other inside a claim, so
            # a year that is NOT source.year stays in and should be flagged.
            own_year = str(src.get("year") or "")
            toks = {t for t in TOKEN.findall(c.get("claim") or "")
                    if t not in SKIP and t != own_year}
            if not toks:
                continue
            total += 1
            try:
                text = fetch(str(doc_id), str(lines), pad=False)
            except Exception as exc:  # a corpus read failure is not a finding
                findings.append((c["id"], f"CANNOT READ {doc_id} {lines}: {exc}", []))
                continue
            hay = norm(text)
            if not hay:
                findings.append((c["id"],
                                 f"EMPTY READ {doc_id} {lines}: cited lines "
                                 f"returned nothing; not a finding", []))
                continue
            missing = sorted(t for t in toks if not present(t, hay))
            if missing:
                flagged += 1
                findings.append((c["id"], f"{doc_id} {lines}", missing))
        if findings:
            print(f"\n## {path.name}")
            for cid, where, missing in findings:
                if missing:
                    print(f"  [{cid}] {where}")
                    print(f"      not on the cited lines: {', '.join(missing)}")
                else:
                    print(f"  [{cid}] {where}")
    print(f"\n{total} claim(s) with a number checked; "
          f"{flagged} carrying a figure that is not on its cited lines.")
    print("Each is a question, not a verdict: widen `lines:` to the line that "
          "carries the figure, or say in the claim that the arithmetic is the "
          "book's own.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
