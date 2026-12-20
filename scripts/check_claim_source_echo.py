#!/usr/bin/env python3
"""A claim must not reproduce a run of its own source's words.

Why this exists. `check_claim_echo.py` compares a claim against the **stored
quotes** in the records, which catches a writer who lifted a claim out of an
audit quote. It cannot see the other direction: a claim that reproduces a span
of the source line it cites, where no stored quote happens to carry that span.
Three independent passes found that defect by hand on 2026-12-19, in records
written that same day, and in every case `check_claim_echo` reported zero:

    TECH-318  "as a method for identifying differential splicing events"
    TECH-319  "an alternative approach for finding alternative splicing patterns"
    TECH-320  "208 patients with a panel of 117 genes"
    SCS-398   "transcription factors chromatin modifiers and rna binding proteins"
    SCS-420   "cd8 t cells from three healthy donors were"

A claim is published prose in all but name: every sentence in the book is
written from one. So an eight-word run shared with the source is the same
defect `check_overlap.py` exists to stop, arriving one step earlier in the
pipeline, where nothing was looking for it.

**This is a report, not a gate, and it cannot be one.** It reads every cited
line out of the corpus through `paperclip`, which takes a subprocess per line,
so a book-wide run is minutes rather than seconds. Run it on a block before the
block is merged, which is the moment the defect is cheap to fix:

    python3 scripts/check_claim_source_echo.py research/blocks/<block>.yml
    python3 scripts/check_claim_source_echo.py research/09-catalogs.yml --n 7
    python3 scripts/check_claim_source_echo.py <file> --ids CAT-641,CAT-642

It reuses `verify_claims.py`'s own readers, so it resolves `/fda`, `/trials`,
`/proteins` and clipboard documents exactly as the verifier does, and it reads
the cited lines **unpadded**, because a span on an uncited neighbour is a
different finding and belongs to the verifier.

Exit status is 0 whatever it finds. A run that reports a span has done its job;
deciding whether the wording has a synonym is editorial.
"""
from __future__ import annotations

import argparse
import importlib.util
import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent

_spec = importlib.util.spec_from_file_location(
    "verify_claims", ROOT / "scripts" / "verify_claims.py")
_vc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_vc)

# Terminology this project has ruled unavoidable: a gene name, an assay name, a
# cell line, a species. A shared run made only of these is not borrowed wording.
TOKEN = re.compile(r"[A-Za-z0-9'\-]+")


def shingles(text: str, n: int) -> set[tuple[str, ...]]:
    words = [w.lower() for w in TOKEN.findall(text)]
    return {tuple(words[i:i + n]) for i in range(len(words) - n + 1)}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--n", type=int, default=8,
                    help="shingle length; 8 matches check_overlap, 6 is the "
                         "threshold the hand checks used")
    ap.add_argument("--claims-only", action="store_true",
                    help="skip the note check; claims are what the book is "
                         "written from")
    ap.add_argument("--ids", default="",
                    help="comma-separated record ids to check, instead of all")
    args = ap.parse_args()
    only = {x.strip() for x in args.ids.split(",") if x.strip()}

    checked = unreadable = 0
    findings: list[str] = []
    note_echoes: list[str] = []

    for path in [pathlib.Path(f) for f in args.files]:
        doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        for claim in (doc.get("claims") or []):
            cid = claim.get("id") or "?"
            if only and cid not in only:
                continue
            text = str(claim.get("claim") or "")
            ev = claim.get("evidence") or {}
            src = claim.get("source") or {}
            doc_id, lines = src.get("doc_id"), ev.get("lines")
            if not (text and doc_id and lines):
                continue
            try:
                line_text = _vc.fetch(str(doc_id), str(lines), pad=False)
            except Exception as exc:                      # noqa: BLE001
                unreadable += 1
                findings.append(f"SKIP {path.name}:{cid} could not read "
                                f"{doc_id} {lines}: {exc}")
                continue
            checked += 1
            src_shingles = shingles(line_text, args.n)
            for span in sorted(shingles(text, args.n) & src_shingles):
                findings.append(
                    f"ECHO {path.name}:{cid} reproduces {args.n} words of "
                    f"{doc_id} {lines}:\n       \"{' '.join(span)}\"")
            # Notes are audit-only and are never published, so a run here is a
            # lesser finding than one in a claim. It is still a finding: a note
            # is where a pass records what it read, and the wording it reaches
            # for is the source's. One was found by hand on 2026-12-19, in a
            # note written the same day, by a pass that had already run this
            # script and been told zero, because this script read only claims.
            if not args.claims_only:
                for span in sorted(shingles(str(claim.get("note") or ""),
                                            args.n) & src_shingles):
                    note_echoes.append(
                        f"NOTE {path.name}:{cid} note reproduces {args.n} "
                        f"words of {doc_id} {lines}:\n       "
                        f"\"{' '.join(span)}\"")

    for line in findings:
        print(line)
    for line in note_echoes:
        print(line)
    echoes = sum(1 for f in findings if f.startswith("ECHO"))
    print(f"\n{checked} claim(s) checked against their own cited lines at "
          f"{args.n} words, {echoes} span(s) shared, {unreadable} unreadable.")
    if not args.claims_only:
        print(f"{len(note_echoes)} span(s) shared by a note, which is "
              f"audit-only and never published.")
    print("A claim is published prose in all but name. A shared run with no "
          "synonym is a finding to disclose, not to ignore.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
