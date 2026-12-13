# Book state, measured from the repo

Rebuilt 2026-12-12, evening, from `scripts/wordcount.py chapters/*.qmd` and the
record files. Not from any plan or summary. Run `wordcount.py` with explicit
paths: bare, it reports zero files.

| Chapter | Words | Records | Prose review | Records review |
|---|---|---|---|---|
| 01 foundations | 19,913 | 288 | `ch01/prose` + evening audit | 268 of 288 |
| 02 animals | 7,662 | 195 | `ch02/prose` | 125 of 195, dispatched |
| 03 plants, fungi, protists | 15,352 | 336 | `ch03` | yes |
| 04 technology arc | 10,203 | 242 | `ch04/prose` | yes |
| 05 long reads | 6,922 | 146 | `ch05/prose` | yes |
| 06 cancer | 10,436 | 163 | `ch06/prose-HANDBACK.md` | yes |
| 07 neuro and Mendelian | 13,421 | 388 | `ch07` | yes |
| 08 single cells and space | 13,541 | 282 | `ch08` | yes |
| 09 annotations and catalogues | 18,376 | 497 | `ch09` | yes |
| 10 variants and QTLs | 23,574 | 374 | `ch10` | yes |
| 11 transcript to protein | 25,571 | 353 | `ch11` + `ch11/secondread` | yes |
| 12 proteoforms and drugs | 6,424 | 137 | `ch12/prose` | no |
| 13 accounting | 928 | — | `ch13/prose` | — |
| 99 glossary | 1,335 | — | none | — |
| **total** | **173,658** | **3,401** | | |

**Every chapter in the book now has a prose review.** Chapters 2, 12 and 13 got
their first ones today, and all three reached the same verdict every other
reviewer has reached: the book is accurate about the molecules and loose about
the standing of the work that measured them. Chapter 13's reviewer put it
shortest, that the numbers are clean and the sentences about them are not, and
found both of its worst defects in the chapter's own closing disclosure.

What is **not** established is whether chapter 6's review was ever applied. It
existed only in a session transcript until today, so any repair it prompted
happened in that same lost session.

`wordcount.py` excludes table rows by design, so chapter 13's 928 words
understate a chapter that is mostly tables: 22 rows across two of them.

## The two directions of checking, and which one was missing

Every gate in this repository checks that **what the prose says is supported by
a record**. Until today nothing checked that **what the records support has been
said**. That asymmetry cost chapter 2 three weeks: its prose was last written
2026-11-22, two research passes landed 2026-12-05, and all 70 of their records
sat cited nowhere until a reviewer read the chapter end to end.

Two reporting tools now cover the other direction, and neither is a gate,
because a record may legitimately go uncited and a table row is an editorial
judgement:

- `scripts/uncited_records.py` prints records whose source no chapter cites, as
  contiguous id runs. The run is the signal: an unbroken block is one research
  pass no writer has seen, which is a writing job. Scattered singletons are
  ordinary unused material, which is a triage job. It matches **bibkeys**, so it
  will not catch a new record on a source the chapter already cites; closing
  that loop needs a per-id grep.
- `scripts/accounting_candidates.py` proposes rows for chapter 13's tables from
  the records, because `check_accounting.py` verifies every row that is present
  and cannot see one that ought to exist. On its first real use a reviewer
  rejected all fourteen of its proposals and found two it had missed, which is
  the right ratio for a tool that over-reports on purpose.
- `check_accounting.py` itself now separates the rows it verified from the rows
  it cannot. It matches a row's figures on digits, and six of the twenty-two
  Figure cells are worded rather than numbered, so it had been counting them as
  checked while testing nothing.
- `check_claim_echo.py` now compares every claim against every quote in every
  research file, not only its own file's. That found two on the first run.
- `check_xrefs.py` could not see a figure identifier that carries a width
  attribute, which is every figure here, so the book's first `@fig-` reference
  failed as undefined.

Current state of the first: chapter 2's 70 (drafts written, unmerged), chapter
7's 35 scattered singletons, chapter 3's 7, chapter 12's 6, chapters 4 and 6 two
each, chapter 8 five. Chapters 1, 5, 9, 10 and 11 are clean.

## Corrected 2026-12-12, the day it was written

Three of the four conclusions first recorded in this file were drawn from a plan
file, a word count and a directory listing rather than from the repository. All
three were wrong, and they are kept here because the failure shape recurs.

- *"Chapter 5 was never deepened."* **False.** `ALLOCATION.md` gives it no
  "Done" mark, but the marks are stale. `git log` shows the deepening commits,
  and the chapter explains EM-based quantification, internal priming and
  read-support thresholds at length.
- *"Chapter 13 is a stub."* **False as stated.** `wordcount.py` excludes table
  rows by design and chapter 13 is a chapter of tables.
- *"Five chapters have never had a prose review."* **False.** A full chapter 6
  review existed, unsaved, in a session transcript.

**Measuring from a plan file is not measuring from the repository**, and `git
log` on a file settles what a plan file only suggests.

## What is open

The ordered list is `research/reviews/PICKUP.md`. The two largest items:

**Chapter 2's two drafts, written and held.** 339 sentences covering all 70
records, waiting on a records-against-sources review of `ANM-036` to `ANM-105`
and on three editorial decisions, the largest being that the chapter's own
inclusion test excludes every one of those records.

**Chapter 2 against chapter 3 on event-class balance.** Two surveys give
opposite orderings for animals. SCHEMA requires a record stating that their
inclusion rules differ before the counts may sit side by side.

**Seven chapters still carry a "First draft, not yet reviewed by a second
reader" callout**: 02, 05, 06, 08, 09, 12, 13. For 08 and 09 that is stale, and
a stale callout is itself a false claim about the evidence, which is the defect
class these reviews keep finding.
