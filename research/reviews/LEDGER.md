# Book state, measured from the repo

Built 2026-12-12 from `scripts/wordcount.py` and the record files, not from any
plan or summary. The pick-up list that preceded it was written for a one-hour
tail and covers only chapters 10 and 11.

| Chapter | Words | Records | Prose review |
|---|---|---|---|
| 01 foundations | 18,702 | 268 | none |
| 02 animals | 7,522 | 195 | `ch02` (coverage) |
| 03 plants, fungi, protists | 15,352 | 336 | `ch03` |
| 04 technology arc | 9,630 | 231 | none |
| 05 long reads | 6,608 | 128 | none |
| 06 cancer | 10,436 | 163 | none |
| 07 neuro and Mendelian | 13,421 | 388 | `ch07` |
| 08 single cells and space | 13,541 | 282 | `ch08` |
| 09 annotations and catalogues | 18,376 | 497 | `ch09` |
| 10 variants and QTLs | 23,574 | 366 | `ch10` |
| 11 transcript to protein | 25,030 | 346 | `ch11` |
| 12 proteoforms and drugs | 6,262 | 137 | `ch12` |
| 13 accounting | 848 | — | none |
| 99 glossary | 1,335 | — | none |
| **total** | **170,637** | **3,337** | |

## What the table says that the pick-up list did not

**Corrected 2026-12-12, same day it was written.** Three of the four conclusions
first recorded here were drawn from a plan file, a word count and a directory
listing rather than from the repository. All three were wrong. What they said,
and what checking showed:

- *"Chapter 5 was never deepened."* **False.** `ALLOCATION.md` gives it no
  "Done" mark, but the marks are stale: the same is true of chapter 12, which
  grew from 1,426 to 6,262 words. `git log` shows "Deepen chapter 5's research",
  "Write chapter 5, and add the isoform identification section" and a re-merge
  from corrected records. The chapter explains EM-based quantification, internal
  priming and read-support thresholds at length, which is exactly what the plan
  note says it does not.
- *"Chapter 13 is a stub, unblocked for the first time."* **False as stated.**
  `wordcount.py` excludes table rows by design, and chapter 13 is a chapter of
  tables: 19 rows across two of them. The real question is a different one, below.
- *"Five chapters have never had a prose review."* **False.** A full chapter 6
  prose review exists; it had simply never been saved out of the session
  transcript, and is now at `ch06/prose-HANDBACK.md`.

## What is actually open

**A review that was never saved is a review that did not happen.** The chapter 6
review returned 60 bibkeys checked and its own summary says almost every defect
it found is in a sentence about the evidence rather than about the biology.
Whether any of it was applied is unknown and is worth establishing before
re-reviewing that chapter.

**Prose reviews, as the repository actually holds them:**

| Reviewed | Not reviewed |
|---|---|
| 03, 06, 07, 08, 09, 10, 11 | 01, 04, 05, 13 |

Chapter 2 has a coverage review and a case review but no prose review; chapter
12 has only the two BRAF rulings. Chapter 1 is the second longest chapter in the
book at 18,702 words and every other chapter cross-references its definitions.

**Seven chapters still carry a "First draft, not yet reviewed by a second
reader" callout**: 02, 05, 06, 08, 09, 12, 13. For 08 and 09 that is stale and
the callout is now a false statement to the reader, which is the kind of claim
about the evidence these reviews keep catching.

**Chapter 13's rows may be stale, and no gate would say so.**
`check_accounting.py` takes each row's bibkey and requires the row's figures to
appear in a claim recorded against that bibkey. It therefore cannot see a row
that ought to exist and does not. Chapters 10 and 11 were rebuilt from 1,979 and
2,500 words to 23,574 and 25,030 since those tables were written, and the tally
is exactly the sort of thing their new material would add rows to.

**Chapter 2 is thin for what it is.** The tree-of-life chapters are the book's
centre by instruction, and chapter 3 is twice its length. `ALLOCATION.md`
records it at 7,087 words from 125 records; it now holds 195 records against
7,522 words, so roughly 70 records arrived without the prose growing to match.
That count is worth making exactly: records whose bibkey the chapter never
cites are the day's clearest writing job.
