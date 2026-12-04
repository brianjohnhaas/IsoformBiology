#!/usr/bin/env python3
"""Find source wording that a corrections pass copied out of a reviewer's report.

The gap this closes. A records reviewer reads the paper and reports each defect
as a pair: "claim says: <the record's words>" and "source says: <what the lines
actually support>", the second often quoting the paper verbatim. Whoever then
writes the corrected claim is reading that report, not the paper, so the
research/writing separation holds in form. It does not hold in substance: a
corrected claim drafted close to the reviewer's quotation carries the paper's
own wording into the record, and from the record into the book.

No other check in this project can see it:

  check_claim_echo.py compares a claim against the quotes stored in its own file.
  check_overlap.py   compares the chapters against those same stored quotes.

Neither knows the reviewer reports exist, and the reviewer's quotation is not a
stored quote. Four passages in the chapter 7 corrections shared eight or more
words with text a reviewer had marked as the source's, and all four were found
by this check and restated.

    python3 scripts/check_review_leak.py REVIEWDIR research/07-neuro-mendelian.yml
    python3 scripts/check_review_leak.py REVIEWDIR corrected.yml --base research/08-singlecell-spatial.yml

Without --base, only text the reviewer introduced with "source says:" and
wrapped in quotation marks is treated as the source's. A blunter version
compared whole reports and was useless, because a report quotes the record
under review verbatim and so almost every record matched itself.

--base is the strict mode, and it is the one to use on a corrections pass. It
compares every corrected field against the WHOLE report, and subtracts the
spans that record already had in the pre-correction file named by --base. That
removes the self-match the blunt version drowned in, while covering the whole
report rather than its quoted fragments. A chapter 8 corrections agent built
this check by hand, found 173 spans its own first draft had taken from the
report, and rewrote every one. The quoted-fragment mode had found two, both
pre-existing. So the narrow mode sees a small fraction of the real exposure.

Expect false positives of two kinds, and read every hit rather than trusting the
count: this project's own tier strings, which reviewers quote back, and spans
that were already in the record before the review. Both are fine. What is not
fine is a span that entered the record in the corrections pass.
"""
from __future__ import annotations

import pathlib
import re
import sys

import yaml

N = 8
# Strings that are the project's own vocabulary, not any source's.
HOUSE = ("isoform specific biochemical", "correlation of isoform ratio",
         "isoform specific perturbation with phenotype",
         "none of the three tiers applies", "cohort measurement of assay performance")


def words(text: str | None) -> list[str]:
    return re.findall(r"[a-z0-9]+", (text or "").lower())


def record_spans(rec: dict) -> set[str]:
    """Every N-gram a record already carries, across claim and note."""
    out: set[str] = set()
    for field in ("claim", "note"):
        w = words(rec.get(field))
        out |= {" ".join(w[i:i + N]) for i in range(len(w) - N + 1)}
    return out


def main() -> int:
    argv = [a for a in sys.argv[1:] if a != "--base"]
    base_path = None
    if "--base" in sys.argv:
        base_path = pathlib.Path(sys.argv[sys.argv.index("--base") + 1])
        argv = [a for a in argv if a != str(base_path)]
    revdir, target = pathlib.Path(argv[0]), pathlib.Path(argv[1])
    blob = " ".join(p.read_text(encoding="utf-8", errors="replace")
                    for p in sorted(revdir.rglob("*.md")))

    quoted: list[str] = []
    for m in re.finditer(r"source says:(.{0,900}?)"
                         r"(?=\n\s*(?:lines read|also|Also|claim says|note says|\Z))",
                         blob, re.S):
        quoted += re.findall(r'"([^"]{15,700})"', m.group(1))
        quoted += re.findall(r"“([^”]{15,700})”", m.group(1))

    spans: dict[str, str] = {}
    for q in quoted:
        w = words(q)
        for i in range(len(w) - N + 1):
            spans.setdefault(" ".join(w[i:i + N]), q[:110])

    if base_path is not None:
        # Strict mode: the whole report is the source text, and each record's
        # own prior wording is subtracted instead of the report being narrowed.
        spans = {}
        w = words(blob)
        for i in range(len(w) - N + 1):
            spans.setdefault(" ".join(w[i:i + N]), "(whole report)")
        base = {r["id"]: r for r in
                yaml.safe_load(base_path.read_text(encoding="utf-8"))["claims"]}
        print(f"strict mode: {len(spans)} span(s) across the whole of {revdir}, "
              f"minus each record's own prior wording from {base_path.name}")
    else:
        base = {}

    doc = yaml.safe_load(target.read_text(encoding="utf-8"))
    hits = 0
    for c in doc["claims"]:
        already = record_spans(base[c["id"]]) if c["id"] in base else set()
        for field in ("claim", "note"):
            w = words(c.get(field))
            found = [(" ".join(w[i:i + N]), spans[" ".join(w[i:i + N])])
                     for i in range(len(w) - N + 1)
                     if " ".join(w[i:i + N]) in spans]
            found = [(s, q) for s, q in found if not any(h in s for h in HOUSE)]
            found = [(s, q) for s, q in found if s not in already]
            if found:
                hits += 1
                print(f"[{c['id']}.{field}] {len(found)} span(s)")
                print(f"    RECORD: {found[0][0]}")
                print(f"    SOURCE: {found[0][1]}")
    print(f"\n{len(spans)} source span(s) from {len(quoted)} quotation(s) in "
          f"{revdir}; {hits} field(s) in {target.name} share one.")
    print("Read each. A span already in the record before the review is fine; "
          "one the corrections pass introduced is not.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
