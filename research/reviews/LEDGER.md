# Book state, measured from the repo

Chapter 11's row and the total row were remeasured 2026-12-21 by the same
commands, after a pass added 24 records and one section to that chapter. Every
other row still carries its 2026-12-19 measurement.

Rebuilt 2026-12-19, late, from `scripts/wordcount.py chapters/*.qmd index.qmd`,
a record count taken with `yaml.safe_load` over `research/*.yml`,
`scripts/uncited_records.py`, the citation extractor inside
`scripts/check_own_counts.py`, and a listing of `research/reviews/`. Not from
any plan, summary or earlier copy of this file.

Three of the four conclusions in the first version of this file came from a plan
file rather than the repository and all three were wrong, which is why the
provenance of every number here is stated.

Two measurement rules this file now obeys, both learned the hard way on
2026-12-19:

- **Enumerate records with `yaml.safe_load`, never a line pattern.** Thirty
  records in this book do not have `id` as their first key, all of them in
  `09-catalogs.yml`, so a `^- id:` count is short by thirty.
- **Count a chapter's sources with the gate's own extractor, not a fresh
  regex.** A chapter cites sources whose records live in other chapters' files,
  so a per-file count is not a per-chapter count. Recomputing chapter 5's
  preprint figure by hand gave 16 where the gate gives 18, and the gate is
  right.

Run `wordcount.py` with explicit paths: bare, it reports zero files, and it
excludes table rows by design.

| Chapter | Words | Records | Leads | Sources cited | Abstract-only | Preprint | Uncited records | Close read |
|---|---|---|---|---|---|---|---|---|
| 01 foundations | 20,695 | 302 | 75 | 166 | 48 | 15 | 0 | 12-12 |
| 02 animals | 16,237 | 225 | 64 | 114 | 42 | 5 | 0 | 12-18, first ever |
| 03 plants, fungi, protists | 16,825 | 367 | 95 | 149 | 41 | 8 | 5 | 12-12 |
| 04 technology arc | 11,206 | 253 | 61 | 125 | 81 | 1 | 0 | 12-12 |
| 05 long reads | 8,346 | 171 | 55 | 69 | 2 | 18 | 0 | 12-12 |
| 06 cancer | 12,916 | 206 | 53 | 115 | 21 | 9 | 0 | 12-12, new section 12-19 unread |
| 07 neuro and Mendelian | 18,854 | 391 | 107 | 150 | 27 | 20 | 2 | 12-19, merged chapter |
| 08 single cells and space | 17,669 | 344 | 78 | 91 | 8 | 23 | 5 | 12-12, new section 12-19 unread |
| 09 annotations and catalogues | 19,034 | 512 | 100 | 76 | 4 | 12 | 0 | 12-12 |
| 10 variants and QTLs | 25,052 | 398 | 95 | 102 | 23 | 19 | 0 | 12-12 |
| 11 transcript to protein | 27,995 | 389 | 76 | 81 | 23 | 13 | 0 | 12-12, new section 12-21 unread |
| 12 proteoforms and drugs | 7,533 | 156 | 55 | 61 | 7 | 2 | 4 | 12-12 |
| 13 accounting | 1,272 | — | — | 28 bibkeys in rows | — | — | — | 12-12, reconciled 12-19 |
| 99 glossary | 2,141 | — | — | — | — | — | — | none |
| index | 779 | — | — | — | — | — | — | — |
| **total** | **206,679** | **3,714** | **914** | **1,243 distinct** | — | — | **16** | |

The source columns are per chapter and double-count a source two chapters cite.
`Abstract-only` counts a cited source with at least one record read from an
abstract. `Preprint` counts a cited source with at least one record read in a
preprint, which is **not** the same as a source with no journal version: see
the comment in `check_own_counts.py`, which was written after a chapter 7
callout reasoned from one to the other and was false for five sources.

## What changed on 2026-12-21

Two commits, `e719f03` and `666c05f`, both on `main` and neither pushed.
Chapter 11 gained `PRO-437` to `PRO-460`, five leads and one section,
`#sec-curated-list`, 1,597 words placed after `#sec-functional-evidence`. All
24 records are cited. Three sources that the book held and cited nowhere are
now cited: `rodriguez2020tissuespecific`, `pozo2021trifid` and
`titus2021spliceform`. `bhuiyan2018fdsi` was already cited and its second table
was not used; it is now, including the 23 human gene names.

All 13 gates pass. `uncited_records.py` still reports 16 and chapter 11 is
clean within it.

**The distinct-source total does not reconcile with the 2026-12-19 figure and
is left unreconciled.** Recounting today with `check_own_counts.py`'s own
extractor over `chapters/*.qmd` and `index.qmd` gives 1,243, where this file
recorded 1,252 two days ago, and three sources have been added since. The
direction is wrong for an addition, so one of the two measurements used a
different set and nobody has found which. The per-chapter source columns above
are unaffected: each was taken with that same extractor on its own chapter.

**A truncated read reached a committed claim, and was caught in the second
commit.** `PRO-448` was written from a 1,143-character source line displayed
through a 900-character window, and the cut clause was the one naming the
classifier's evolutionary features. Nine further defects of that family were
fixed with it. The pass's own review is at
`research/reviews/ch11/as-function-reviews-2026-12-21.md`, with every finding
marked FIXED, OPEN or REFUSED and the truncation disclosed.

## What changed on 2026-12-19

Thirty-two commits. The book went from about 188,000 words to 204,254 and from
3,455 records to 3,690. Eleven chapters took work, nine of them from an agent
holding that chapter alone.

**Chapter 7's draft landed, and the landing dropped a block.** The 12-18 draft
of 21 blocks went in, taking the chapter from 14,591 words to 18,854. One block
never landed: it was the only directive asking for an insertion inside an
existing paragraph rather than between two, and the lander worked on
paragraphs. A mid-paragraph insert adds no paragraphs, so the block arithmetic
reconciled exactly and `check_own_counts` agreed with the chapter *because* the
block was missing. Found by the merge audit, landed after.

**The landing also went around the draft's own recheck.** A reviewer had filed
23 sentence-level findings on that exact draft the night before, including one
saying a particular finding should be settled before the corrected count
landed. The landing applied one of the 23. A later pass applied the rest and
refused two of the prescriptions on evidence.

**A research gap the book did not know it had.** A question about isoform
function at scale found no mention of Perturb-seq anywhere in 2,800 records.
Four papers in the corpus, all 2025 or 2026, are now 62 records across chapters
6, 8 and 11, and the four are four different experiments: a gene perturbed and
isoforms sequenced, a promoter perturbed, genes perturbed with splicing
inferred and no isoform measured, and a splice site perturbed. A
records-against-sources review of the block found 41 sound and 21 carrying a
defect, one of which inverted the authors' own account of why their library was
small. No prose is written from any of it.

**The two sections the evening's research earned.** The perturbation material
was written into chapters 6 and 8 the same night the records were made and
reviewed, 5,110 words in all. Neither section has had a reader other than its
writer, which the ledger's close-read column now says.

**A second wording path, measured and partly closed.** `check_prose_echo.py`
compares a chapter's prose against the claims it was written from, which
`check_overlap.py` never does. Book-wide: 5,808 runs of eight words or more,
263 of them thirty words or longer. Of the 233 records behind the long runs,
eleven also shared eight words with their own source line, and those eleven are
repaired at both ends. The rest is the book repeating its own records, which is
a quality matter and not a provenance one.

**Three new tools.** `check_twin_records.py` is the thirteenth gate and holds
the eleven deliberately duplicated records to their declared equality.
`check_claim_source_echo.py` is a report, not a gate, and catches a claim
reproducing a run of its own source's words, which three passes found by hand
in one evening with `check_claim_echo` reporting zero on every one.
`check_accounting.py` gained a provenance-tag check.

**The register of owed records was wrong in nine chapters.** Stale sites,
counts off by nearly a factor of two, and premises that were simply false,
including one that called a byline check impossible for a consortium record
where the document prints 161 names. Every pass that checked before obeying
found this, and that checking is the most valuable thing the passes produced.

## Where the uncited records are

`scripts/uncited_records.py` reports **16**, down from 66 earlier the same day.
The 45 that were the perturbation block in chapter 8 are gone, because both
perturbation sections were written: 3,336 words in chapter 8 citing all 41 of
its records, and 1,774 in chapter 6 citing all 18. What remains is scattered
singletons across chapters 3, 7, 8 and 12.

## Reviews on disk

`research/reviews/` holds a directory per chapter plus `bylines`, `glossary`
and the three registers. Three reviews were written to disk on 2026-12-19 that
had previously existed only in a session transcript, after a repair pass
reported that it had been given a summary of two reviews rather than the
reviews: `ch07/merge-audit-2026-12-19.md`, `ch07/close-read-2026-12-19.md` and
`ch08/perturb-records-review-2026-12-19.md`. Each marks every finding FIXED,
OPEN or REFUSED, and the audit file records that one of its own statements was
overstated and by how much.
