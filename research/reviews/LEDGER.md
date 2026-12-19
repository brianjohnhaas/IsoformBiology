# Book state, measured from the repo

Rebuilt 2026-12-18 from `scripts/wordcount.py chapters/*.qmd index.qmd`, a record
count over `research/*.yml`, `scripts/uncited_records.py`, and a listing of
`research/reviews/`. Not from any plan, summary or earlier copy of this file.
Three of the four conclusions in the first version of this file came from a plan
file rather than the repository and all three were wrong, which is why the
provenance of every number here is stated. Run `wordcount.py` with explicit
paths: bare, it reports zero files, and it excludes table rows by design.

| Chapter | Words | Records | Uncited | Prose review | Close read |
|---|---|---|---|---|---|
| 01 foundations | 20,094 | 288 | 0 | yes, + disclosures audit | 12-12 |
| 02 animals | 14,656 | 213 | 0 | yes | dispatched 12-18 |
| 03 plants, fungi, protists | 15,830 | 336 | 6 | yes | 12-12 |
| 04 technology arc | 10,800 | 242 | 0 | yes | 12-12 |
| 05 long reads | 7,703 | 146 | 0 | yes | 12-12 |
| 06 cancer | 10,670 | 177 | 2 | yes, + applied | 12-12 |
| 07 neuro and Mendelian | 14,506 | 388 | 34 | yes, four readers | 12-12 |
| 08 single cells and space | 13,550 | 282 | 5 | yes, five readers | 12-12 |
| 09 annotations and catalogues | 18,496 | 497 | 0 | yes | 12-12 |
| 10 variants and QTLs | 23,955 | 374 | 0 | yes | 12-12 |
| 11 transcript to protein | 26,020 | 353 | 0 | yes, + second read | 12-12 |
| 12 proteoforms and drugs | 7,090 | 146 | 4 | yes | 12-12 |
| 13 accounting | 1,235 | — | — | yes | 12-12 |
| 99 glossary | 1,488 | — | — | none | — |
| index | 779 | — | — | — | — |
| **total** | **186,872** | **3,442** | **51** | | |

## What changed on 2026-12-18

**Chapter 2 doubled.** The two drafts of 12-12 merged, taking it from 8,685
words to 14,656 and closing all seventy of its uncited records. It had been the
second-smallest chapter in the book while being half of the material this
project holds to the higher standard, and it was a list of bilaterian worked
cases in a part of the book called "Across the tree of life". It now has an
animal tree, an arthropod and vertebrate case set, and a section on isoform
identity arrived at without choosing between splice sites.

**Chapter 2 was also the one chapter with no close read.** It was held back on
12-12 because its records were mid-correction and was never re-dispatched. The
read is running against the merged chapter rather than the 8,685-word one.

**Chapter 5 states the director's authorship plainly**, for both methods rather
than one, answering a question that had been put to the user three times. The
callout keeps what the hedge was protecting: both facts are this project's own
record of who directs it, and the assembler's author list is Crossref metadata
rather than a byline read in a document.

## The two directions of checking

Every gate in this repository checks that **what the prose says is supported by
a record**. Nothing checks that **what the records support has been said**. That
asymmetry cost chapter 2 three weeks, and closing it is what the 12-18 merge
did. The tools for the other direction are reports, not gates, because a record
may legitimately go uncited and a table row is an editorial judgement:

- `uncited_records.py` prints records whose source no chapter cites, as
  contiguous id runs. **The run is the signal.** An unbroken block is one
  research pass no writer has seen, which is a writing job; scattered singletons
  are ordinary unused material, which is a triage job. It matches **bibkeys**,
  so it cannot see a new record on a source the chapter already cites.
- `accounting_candidates.py` proposes rows for chapter 13 from the records,
  because `check_accounting.py` verifies every row present and cannot see one
  that ought to exist. On its first real use a reviewer rejected all fourteen
  proposals and found two it had missed, which is the right ratio for a tool
  that over-reports on purpose. It currently offers fourteen again.
- `check_claim_arithmetic.py` finds numbers inside one claim that do not close
  against each other. Twelve of 74 relations do not close, and chapters 9 and 10
  print five of those numbers in the prose.
- `check_year_gaps.py` and `check_uncited_figures.py` stand at two and one hit.

## Where the uncited 51 sit

Chapter 7's 34 are scattered singletons and chapter 12's four are one unbroken
run on a single source, so the two need different work. Chapters 1, 2, 4, 5, 9,
10 and 11 are clean. Triage of all 51 was dispatched 12-18.

## The failure shapes this project keeps finding

**The book is accurate about the molecules and loose about the standing of the
work that measured them.** Every reader of every chapter has reached this, in
those terms or close to them. The defects are in sentences about the evidence:
who did the work, whether two results are independent, how much of a kind of
experiment exists, how deep a measurement went. No gate can see any of them.

**A repair pass works through the prose and under-fixes the table, the heading
or the second half beside it.** Found independently in chapters 6 and 13, then
committed in 13 by the person who had just written it down.

**A gate can report a pass over something it never checked.** Three did.
`check_accounting.py` counted six worded Figure cells as verified while testing
nothing, `check_xrefs.py` could not see a figure id carrying a width attribute,
and `check_claim_echo.py` compared each claim only against its own file's
quotes. All three are fixed, and the lesson is that a passing gate is evidence
only about what it looked at.

**Measuring from a plan file is not measuring from the repository.** `git log`
on a file settles what a plan file only suggests.

## What is open

`research/reviews/PICKUP.md`, rebuilt the same day as this file.
