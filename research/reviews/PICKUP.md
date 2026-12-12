# Where to pick up

Current as of 2026-12-12, midday. The book's measured state is in
`research/reviews/LEDGER.md`; this file is what is open.

## Reviews now in the repository

Every prose review ever run on this book is now saved here. Three of them had
existed only in a session transcript, which means their findings were being
applied, if at all, from a summary. Repair from the hand-back, never from a
summary: it quotes both sides of every finding and gives the site.

| chapter | report |
|---|---|
| 01 | `ch01/prose/HANDBACK.md` — ~77 findings, run 2026-12-12 |
| 05 | `ch05/prose/HANDBACK.md` — run 2026-12-12 |
| 06 | `ch06/prose-HANDBACK.md` — returned earlier, never saved until now |
| 10 | `ch10/prose/HANDBACK.md` |
| 11 | `ch11/prose/HANDBACK.md`, plus `ch11/secondread/` |
| 03, 07, 08, 09 | their own directories |

Chapter 4's review is running. Chapters 2, 12 and 13 have never had one.

## Open, in order

1. **Independence disclosure, the book's largest single defect.** Three reviews
   reached it independently: facts about whether two sources are independent sit
   in record notes, where nothing can cite them. Chapter 1's review calls it the
   defect most worth fixing first, because the chapter's closing section commits
   the whole book to a disclosure practice the body applies twice and omits in a
   dozen places a note calls for. **Byline-record passes are running for chapters
   1, 10 and 11** and will leave blocks in the scratchpad to merge with
   `merge_blocks.py`. Chapter 10's eleven existing byline records are the model.
   **Until those land, chapter 1's closing promise is still a promise the body
   does not keep.** If the passes do not land, weaken the promise rather than
   leave it false.

2. **Chapter 5's repair list**, in `ch05/prose/HANDBACK.md`. Section 2 is long.
   Section 3 lists seventeen qualifiers that live only in notes and need a
   promotion pass, not a prose change. Section 4 is a table of every platform
   figure with whether it carries a date and a chemistry; eight carry neither and
   five comparisons are in the present tense, under a heading that promises a
   date on every comparison.

3. **A question for the user, not for an agent.** Chapter 5 discloses that the
   person directing this book is an author of LRAA. The same name stands on the
   byline of a second method the same chapter describes, Trinity, and the
   research file's own lead says a disclosure naming one of two methods reads as
   partial. `ALLOCATION.md` instructs one disclosure for one method. Whether to
   extend it is the user's call.

4. **Chapter 11's remaining HIGH items**: H4, H5, H6, H7 all need the byline
   records now being built. H1, H2, H3, H8, H9 are repaired.

5. **`PRO-414` is still defective.** A second reader found half its claim rests
   on a document it does not cite. The byline pass was asked to settle it.

6. Chapter 13's tally rows predate the rebuilding of chapters 10 and 11, and
   `check_accounting.py` cannot see a row that ought to exist and does not.

7. Longstanding: three glossary terms await sign-off; four chapter 1 figures
   undrawn, two more in `figures/WANTED.md`; the fable-model read of the whole
   book last of all.

## Done 2026-12-12

Two chapter 10 sentences that outran their records. A ninth gate,
`check_fig_text.py`, which reads the words and numbers drawn inside every figure
against the claims, in CI before the render. Three protein-form names removed
from a figure that was publishing stored audit quotes. The denominator figure,
which had one axis label for two denominators. Three cross-chapter pointers.
Chapter 11's H2 and H8. A second read of all thirty never-reviewed chapter 11
records, finding eight defective, seven now repaired. Chapter 5's false
universal and two overreaches in its conflict-of-interest disclosure. Chapter
1's closing commitments and seven sentences that restated what a records review
had struck.
