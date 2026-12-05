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

**Measured precision, so nobody trusts the count.** It reports 19 sentences on
chapter 7, 10 on chapter 8 and 16 on chapter 9, and two of chapter 9's are
genuine. Both are the kind no agent found by hand all day. One note said two
records "state the same figures from it: the 21,958 common genes", after a
corrections pass had deliberately removed that total from the record it names,
because the source gives that count three different ways. The other spoke of
"the 100, 90 and 50 per cent figures" of a record whose claim says it validated
all consistently detected isoforms, which is the authors' wording about a
selected set and not a rate; the 90 and 50 are real and the 100 is not. That is
a difference a reader would not notice and a writer would propagate.

So read the hits and expect some to be fine, but the rate is now good. Across
all twelve research files it reports 35 sentences, between zero and nine per
chapter, and run against a snapshot taken before the two genuine finds were
fixed it still reports both, among ten candidates rather than twenty-six. Four
chapters report nothing at all.

**Two of its filters are about what a figure and an id even are**, and both were
wrong at first. The number pattern had no left boundary, so it matched the 7
inside SRSF7, the 293 inside HEK293 and the 47 inside v47. And the id pattern
demanded exactly three letters, which simultaneously matched HEK-293 as a record
missing from every file and failed to match chapter 5's two-letter ids at all,
so that chapter was never checked. A prefix now counts as a prefix only if some
research file uses it.

**The last large filter is about attribution between several records.** A note
sentence routinely names several records and several figures, and testing every
figure against every id reported one record's numbers against another's id.
Each figure is now tested only against the record mentioned closest to it in the
text, which is what took chapter 9 from fourteen hits to two.

**The rest of this script is subtraction, and each piece of it was the dominant
noise at some point.** The first draft reported 267 on one chapter, every early
hit being the digits of an id or line label it had just matched. Stripping those
left document identifiers; then lead numbers, PMIDs, reference numbers,
developmental stages and the exon numbers in drug names; then file paths, which
contributed an "08" to almost every shared-anchor declaration. The single
largest gain, about two and a half times, came from requiring the sentence to
say that the named record *holds* the figure, because most notes mentioning a
record and a number are not attributing one to the other. Both genuine finds
survive every one of those filters, which is the only reason to trust them.

Cross-file ids are resolved, because a note in one chapter's file legitimately
names a record in another's.
"""
from __future__ import annotations

import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
ID = re.compile(r"\b([A-Z]{2,4})-(\d{3})\b")
# A left boundary on the number. Without one this matched the 7 inside SRSF7,
# the 293 inside HEK293 and the 47 inside v47.
NUM = re.compile(r"(?<![A-Za-z0-9])\d[\d,]*(?:\.\d+)?")
# Filled from the research files at run time. A letters-plus-number token is not
# a record id unless some file actually uses that prefix: HEK-293 is a cell line
# and was reported as a record missing from every research file until this
# existed. Two-letter prefixes are included because chapter 5 uses one, and
# while the pattern demanded three its records were never matched at all.
PREFIXES: set[str] = set()
# A note saying a figure is gone, or was never there, is doing its job.
# The note has to be SAYING the named record holds the figure. Without this,
# precision was about one in twenty: most notes that mention a record and a
# number in one sentence are not attributing the number to it, which is the
# first false-positive class in the docstring and by far the commonest. Both of
# the genuine finds carry a cue from this list.
# A note complaining that the other side of a shared anchor has not declared it.
# Seven of these were stale in one chapter: each named a neighbour that now does
# declare, because today's passes added the missing halves. A stale complaint is
# the same hazard as a stale figure, and it sends a reader looking for a defect
# that has been fixed.
UNDECLARED = re.compile(
    r"\b(does not declare|do not declare|does not name|do not name|"
    r"fails? to declare|undeclared|not declared|needs? the matching|"
    r"still needs?|only one side|one-sided|owes? the)\b", re.I)
ATTRIB = re.compile(
    r"\b(states?|stating|carries|carry|carrying|gives|giving|holds?|holding|"
    r"reports?|reporting|records?|recording|has|have|figures? of|count of|"
    r"value of|number of|same figures|puts? it at)\b", re.I)
NEGATED = re.compile(
    r"\b(no longer|not|never|removed|dropped|withdrew|withdrawn|gone|was|"
    r"previously|used to|stale|superseded|instead of|rather than|"
    r"before this pass|until this pass|had divided|this one on|this record's|"
    r"without|lacks|lacking|omits|does not carry|did not carry)\b",
    re.I)
SKIP = {"0", "1", "2", "3", "4", "5"}


def claims_by_id() -> dict[str, dict]:
    out = {}
    global PREFIXES
    for path in sorted((ROOT / "research").glob("[0-9][0-9]-*.yml")):
        doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        for c in doc.get("claims") or []:
            out[c["id"]] = c
            PREFIXES.add(c["id"].split("-")[0])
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
                named = {f"{p}-{n}" for p, n in ID.findall(sent)
                         if p in PREFIXES} - {c["id"]}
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
                # The rest of a note's own vocabulary. Each of these was the
                # dominant false positive on some chapter: LEAD 26, pmid
                # 33258917, "its reference eighteen" and "reference 7", a
                # developmental stage E14.5, and a drug whose name ends in the
                # exon it skips (Exondys 51). Chapter 7's notes are full of the
                # last kind and chapter 8's of the second.
                bare = re.sub(r"\bLEADS?\s+\d+", " ", bare, flags=re.I)
                # File paths and chapter folders. "research/reviews/ch08/..."
                # contributed an "08" to almost every shared-anchor declaration.
                bare = re.sub(r"\b(?:research|scripts|chapters|figures)/[\w./-]+",
                              " ", bare)
                bare = re.sub(r"\bch\d\d\b", " ", bare)
                bare = re.sub(r"\b\d\d-[a-z][\w-]*", " ", bare)
                bare = re.sub(r"\bchapters?\s+\d+", " ", bare, flags=re.I)
                bare = re.sub(r"\b[a-z]{3,}\d{4}[a-z]*\b", " ", bare)
                # Character offsets inside a shared-anchor declaration. SCHEMA's
                # both-sides rule asks each record to declare the pair, and the
                # honest way to declare it is to say where in the line each
                # quote sits, having checked. Those offsets are not figures from
                # any paper, so this gate and that rule pulled against each
                # other: every careful declaration tripped it. Predicted by the
                # pass that wrote the declarations, which is why it is here.
                bare = re.sub(r"\b(?:offsets?|characters?\s+into|at)\s+"
                              r"\d[\d,]*(?:\s*(?:and|,)\s*\d[\d,]*)*", " ",
                              bare, flags=re.I)
                bare = re.sub(r"\b(?:by|overlapping by|run to)\s+\d[\d,]*\s+"
                              r"(?:of their\s+)?characters?\b", " ", bare,
                              flags=re.I)
                bare = re.sub(r"\b(?:pmid|pmcid|doi|accession)\b[^.;]{0,20}?"
                              r"\b[\d.]{4,}\b", " ", bare, flags=re.I)
                bare = re.sub(r"\breferences?\s+\d+", " ", bare, flags=re.I)
                bare = re.sub(r"\bE\d+\.\d+\b", " ", bare)
                bare = re.sub(r"\b[A-Z][a-z]{3,}(?:dys|sen|nersen|plam)\s+\d+",
                              " ", bare)
                if not ATTRIB.search(sent):
                    continue
                figures = [(m.group(0).strip(".,"), m.start())
                           for m in NUM.finditer(bare)]
                figures = [(v, i) for v, i in figures if v and v not in SKIP]
                if not figures:
                    continue
                # A note sentence routinely names several records and several
                # figures. Attributing every figure to every id was the last
                # large source of noise: "LR-098 records a three-read floor,
                # LR-099 the effect of 5, 10 and 20 read filters" was reported
                # against LR-098 for LR-099's figures. So each figure is tested
                # only against the record mentioned closest to it in the text.
                sites = [(f"{m.group(1)}-{m.group(2)}", m.start())
                         for m in ID.finditer(bare)
                         if m.group(1) in PREFIXES and
                         f"{m.group(1)}-{m.group(2)}" != c["id"]]
                mine: dict[str, list[str]] = {}
                for val, at in figures:
                    if sites:
                        rid = min(sites, key=lambda s: abs(s[1] - at))[0]
                    elif len(named) == 1:
                        rid = next(iter(named))
                    else:
                        continue
                    mine.setdefault(rid, []).append(val)
                for other in sorted(named):
                    nums = mine.get(other) or []
                    if not nums:
                        continue
                    target = everything.get(other)
                    if target is None:
                        # A note recording that a record WAS dropped names a
                        # dropped id on purpose, which is the opposite of stale.
                        if not NEGATED.search(sent):
                            found.append((c["id"], other,
                                          "names a record that does not exist "
                                          "in any research file", sent))
                        continue
                    have = {t.strip(".,") for t in NUM.findall(target.get("claim") or "")}
                    have |= {t.replace(",", "") for t in have}
                    missing = [t for t in nums
                               if t not in have and t.replace(",", "") not in have]
                    if missing and not NEGATED.search(sent):
                        found.append((c["id"], other,
                                      "not in that record's claim: "
                                      + ", ".join(missing), sent))
        # Second check: a note saying the other side has not declared a
        # shared anchor, where the other side now does.
        for c in doc.get("claims") or []:
            note = c.get("note") or ""
            for sent in sentences(note):
                if not UNDECLARED.search(sent):
                    continue
                for other in sorted({f"{a}-{b}" for a, b in ID.findall(sent)
                                      if a in PREFIXES} - {c["id"]}):
                    target = everything.get(other)
                    if target is None:
                        continue
                    if c["id"] in (target.get("note") or ""):
                        found.append((c["id"], other,
                                      "says that record has not declared the "
                                      "shared anchor; it now names this one",
                                      sent))
        if found:
            print(f"\n## {path.name}")
            for cid, other, why, sent in found:
                hits += 1
                print(f"  [{cid}] -> {other}: {why}")
                print(f"      note: {sent[:200]}")
    print(f"\n{hits} note sentence(s) describing a figure the record they name "
          f"does not carry, or complaining of a declaration that now exists.")
    print("Read each one. A note correctly recording that a figure was removed "
          "is not stale, and this cannot always tell the difference.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
