#!/usr/bin/env python3
"""Find a note that names another record and a figure that record no longer has.

Why this exists. A `note:` routinely points at a sibling record by id and says
what that sibling carries: "CAT-038 holds the just-under-100,000 figure",
"SCS-105 is the paper behind this", "the 27-to-52 range at CAT-032". When a
corrections pass then changes the sibling's claim, the note that described it
becomes false, and nothing notices. Three such notes were found by hand on
2026-12-04 and only because an agent happened to remember what it had changed.

A stale note is worse than an inert one. `research/SCHEMA.md` tells every
writing pass to obey the notes, so a note describing a figure that no longer
exists sends a writer looking for it, and in the worst case the writer states it
from the note, which is how a note becomes a false attribution. That has
happened on this book.

What this checks. For every note that names a record id other than its own, and
every number in the sentence around that id, it asks whether the named record's
own `claim` carries that number. If not, the note is describing something the
record does not say.

    python3 scripts/check_stale_notes.py                      # every area
    python3 scripts/check_stale_notes.py research/09-catalogs.yml

LOCAL, and a reading list rather than a gate. Expect false positives of three
kinds and read every hit: a note may name a record and a number in the same
breath without claiming the record holds it; a note may be correctly recording
that a figure was REMOVED from the named record, which is the opposite of stale;
and a number may be the project's own arithmetic over the named record. Exit
status is 0 on findings for that reason.

**Measured precision, so nobody trusts the count.** On chapter 9's 318 records
it reports 26 sentences, of which two were genuine and are the kind no agent
found by hand all day. One note said two records "state the same figures from
it: the 21,958 common genes", after a corrections pass had removed that total
from the record it names. Another spoke of "the 100, 90 and 50 per cent figures"
of a record whose claim says "validated all consistently detected" rather than
100 per cent, which is a difference a reader would not notice and a writer
would propagate. The rest are the first false-positive class above. Across the
whole project it reports 283, which is a measure of how often notes name a
record and a number together, not of how much is stale.

The first draft reported 267 on one chapter because it counted the digits of the
ids and line labels it had just matched. Those, document identifiers and dates
are now stripped before any figure is looked for, which is most of what this
script is.

Cross-file ids are resolved, because a note in one chapter's file legitimately
names a record in another's.
"""
from __future__ import annotations

import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
ID = re.compile(r"\b([A-Z]{3})-(\d{3})\b")
NUM = re.compile(r"\d[\d,]*(?:\.\d+)?")
# A note saying a figure is gone, or was never there, is doing its job.
NEGATED = re.compile(
    r"\b(no longer|not|never|removed|dropped|withdrew|withdrawn|gone|was|"
    r"previously|used to|stale|superseded|instead of|rather than)\b", re.I)
SKIP = {"0", "1", "2", "3", "4", "5"}


def claims_by_id() -> dict[str, dict]:
    out = {}
    for path in sorted((ROOT / "research").glob("[0-9][0-9]-*.yml")):
        doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        for c in doc.get("claims") or []:
            out[c["id"]] = c
    return out


def sentences(text: str) -> list[str]:
    return re.split(r"(?<=[.;])\s+", " ".join(text.split()))


def main() -> int:
    everything = claims_by_id()
    paths = [pathlib.Path(a) for a in sys.argv[1:]] or sorted(
        (ROOT / "research").glob("[0-9][0-9]-*.yml"))
    hits = 0
    for path in paths:
        doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        found = []
        for c in doc.get("claims") or []:
            note = c.get("note") or ""
            if not note:
                continue
            for sent in sentences(note):
                named = {f"{p}-{n}" for p, n in ID.findall(sent)} - {c["id"]}
                if not named:
                    continue
                # Strip what is not a figure before looking for figures. The
                # first draft of this check reported 267 hits on one chapter
                # and every one of the first dozen was the digits of an id it
                # had just matched ("CAT-362" giving "362"), a line label, or a
                # date. Those are the vocabulary of a note, not its content.
                bare = ID.sub(" ", sent)
                bare = re.sub(r"\bL\d+(?:[-,]L?\d+)*", " ", bare)
                bare = re.sub(r"\b20\d\d-\d\d-\d\d\b", " ", bare)
                bare = re.sub(r"\b\d+-word\b", " ", bare)
                # Document identifiers: PMC1234567, bio_0a1b, med_..., usr_...,
                # and the bare numeric ids of abstract-only records. A note
                # declaring a shared anchor names one, and its digits are not a
                # figure. This was the second-largest source of noise.
                bare = re.sub(r"\b(?:PMC|GSE|SRP|PRJ)\d+\b", " ", bare)
                bare = re.sub(r"\b(?:bio|med|usr|tri)_[0-9a-f]+\b", " ", bare)
                bare = re.sub(r"\bdoc_id\b[^.;]{0,40}?\b\d{6,}\b", " ", bare)
                nums = [t.strip(".,") for t in NUM.findall(bare)]
                nums = [t for t in nums if t and t not in SKIP]
                if not nums:
                    continue
                for other in sorted(named):
                    target = everything.get(other)
                    if target is None:
                        found.append((c["id"], other, "names a record that does "
                                      "not exist in any research file", sent))
                        continue
                    have = {t.strip(".,") for t in NUM.findall(target.get("claim") or "")}
                    have |= {t.replace(",", "") for t in have}
                    missing = [t for t in nums
                               if t not in have and t.replace(",", "") not in have]
                    if missing and not NEGATED.search(sent):
                        found.append((c["id"], other,
                                      "not in that record's claim: "
                                      + ", ".join(missing), sent))
        if found:
            print(f"\n## {path.name}")
            for cid, other, why, sent in found:
                hits += 1
                print(f"  [{cid}] -> {other}: {why}")
                print(f"      note: {sent[:200]}")
    print(f"\n{hits} note sentence(s) describing a figure the record they name "
          f"does not carry.")
    print("Read each one. A note correctly recording that a figure was removed "
          "is not stale, and this cannot always tell the difference.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
