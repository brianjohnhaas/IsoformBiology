#!/usr/bin/env python3
"""Two records that hold the same claim must declare each other, and stay equal.

Why this exists. Eleven records in `research/03-plants-fungi-other.yml` are
byte-for-byte copies of eleven in `research/09-catalogs.yml`, placed there
deliberately on 2026-12-05 because two chapters needed the same facts about how
much of the tree of life carries an annotation. The decision is recorded in each
record's note, in both directions, and it carries its own maintenance rule, which
CAT-540's note states: "A change to this record must be made to PFO-470 as well,
or the two will drift apart."

Nothing enforced that rule. A pass amending one twin would satisfy every gate in
the book while leaving the other saying something the first no longer says, and
the next chapter to be written from the stale copy would print it. Measured on
2026-12-19 the eleven pairs are still identical in every field but the note,
which differs by design because each note names the other record. So this gate
starts from a clean state, which is the only time a gate of this kind can be
trusted.

Two rules, and the first is the one with teeth:

1. **A declared twin must still match.** Where a record's note names another
   record id and the two claims are equal, they must remain equal in `claim`,
   `evidence.quote`, `evidence.lines` and every `source` field. Notes are exempt,
   since a note has to say which record it is twinned with.
2. **An undeclared twin is a defect.** Two records holding the same claim text
   with neither note naming the other are a duplicate nobody decided on. The fix
   is either to delete one or to declare both, and this gate does not choose.

Ids inside a note are evidence of intent, not of correctness, so the gate reads
them only to pair records up. What it compares is the records themselves.

Usage:
    python3 scripts/check_twin_records.py            # every research file
    python3 scripts/check_twin_records.py research/09-catalogs.yml
"""
from __future__ import annotations

import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
ID = re.compile(r"\b([A-Z]{3,4}-\d{3})\b")
COMPARED = ("claim", "topic", "confidence")
SOURCE_FIELDS = ("doc_id", "doi", "bibkey", "year", "title", "authors",
                 "journal", "preprint")
EVIDENCE_FIELDS = ("lines", "quote", "anchor", "text_access")


def norm(value) -> str:
    return re.sub(r"\s+", " ", str(value if value is not None else "")).strip()


def load(paths):
    out = {}
    for path in paths:
        doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        for claim in (doc.get("claims") or []):
            cid = claim.get("id")
            if cid:
                out[cid] = (path.name, claim)
    return out


def fields_differing(a, b) -> list[str]:
    diffs = [f for f in COMPARED if norm(a.get(f)) != norm(b.get(f))]
    ea, eb = a.get("evidence") or {}, b.get("evidence") or {}
    diffs += ["evidence." + f for f in EVIDENCE_FIELDS
              if norm(ea.get(f)) != norm(eb.get(f))]
    sa, sb = a.get("source") or {}, b.get("source") or {}
    diffs += ["source." + f for f in SOURCE_FIELDS
              if norm(sa.get(f)) != norm(sb.get(f))]
    return diffs


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    paths = ([pathlib.Path(a) for a in args]
             or sorted((ROOT / "research").glob("*.yml")))
    records = load(paths)

    # Pair records up by claim text. A record with no twin is the normal case.
    by_claim: dict[str, list[str]] = {}
    for cid, (_, claim) in records.items():
        text = norm(claim.get("claim"))
        if text:
            by_claim.setdefault(text, []).append(cid)
    groups = [sorted(ids) for ids in by_claim.values() if len(ids) > 1]

    declared = undeclared = drifted = 0
    problems: list[str] = []

    for ids in groups:
        notes = {cid: norm(records[cid][1].get("note")) for cid in ids}
        for i, left in enumerate(ids):
            for right in ids[i + 1:]:
                lf, lc = records[left]
                rf, rc = records[right]
                names = (right in ID.findall(notes[left]),
                         left in ID.findall(notes[right]))
                if not any(names):
                    undeclared += 1
                    problems.append(
                        f"FAIL {lf}:{left} and {rf}:{right} hold the same claim "
                        f"and neither note names the other")
                    continue
                declared += 1
                if not all(names):
                    silent = right if names[0] else left
                    problems.append(
                        f"FAIL {records[silent][0]}:{silent} is a declared twin "
                        f"and its own note does not name the other record, so a "
                        f"pass amending it would not learn it has one")
                diffs = fields_differing(lc, rc)
                if diffs:
                    drifted += 1
                    problems.append(
                        f"FAIL {lf}:{left} and {rf}:{right} are declared twins "
                        f"and have drifted: {', '.join(diffs)}")

    for line in problems:
        print(line)
    print(f"\n{len(groups)} claim text(s) held by more than one record, "
          f"{declared} declared pair(s), {undeclared} undeclared, "
          f"{drifted} drifted.")
    print("A note names a twin to pair records up; what is compared is the "
          "records.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
