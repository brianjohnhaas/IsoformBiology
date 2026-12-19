# Where to pick up

Current as of 2026-12-18, evening. The book's measured state is in
`research/reviews/LEDGER.md`; this file is what is open. Both were rebuilt from
the repository on 2026-12-18 because the previous pair had drifted: they
disagreed with each other about whether chapters 2 and 13 had been reviewed,
said seven chapters carried a stale "not yet reviewed" callout when one did,
gave record counts low by 41, and put the sources with unresolved metadata at
four when there are 23. **Check an item here against the repo before acting on
it.** Every number below says how it was measured.

## Settled on 2026-12-18, no longer open

- **The chapter 2 merge landed.** 8,462 words to 15,003 by `wordcount.py`,
  commit `d26bbff`. That commit's headline took its before from `wc -w` and
  its after from neither method, so both figures here name one. All
  seventy records that cited nowhere are now cited; `uncited_records.py` reports
  `02-animals.yml` clean at 213. Five sentences the merge made false were
  repaired, and the callout's two placeholder counts were measured rather than
  guessed at forty-two of 114 and five.
- **Chapter 5's disclosure names the director as an author of both methods.**
  Asked of the user three times and answered on 12-18. Narrowing it back to one
  method is no longer an option on the table.
- **`TECH-123`'s note no longer calls its pair an independent replication.** The
  substrates differ, so neither experiment tests the other. Chapter 4's prose
  was already correct, which the previous version of this file had wrong.

## Open, in order

1. **Whatever the chapter 2 close read and merge audit return.** Both were
   dispatched against the merged chapter on 12-18. 5,971 words of it had never
   been read in place by anyone when they started. The close read is the first
   that chapter has ever had.

2. **The 50 records whose source no chapter cites.** Chapter 7's 34 are
   scattered singletons, chapter 12's four are one unbroken run on a single
   source, and chapters 3, 6 and 8 hold the rest. A run is a writing job and
   singletons are a triage job. Triage of all 51 was dispatched 12-18.

3. **Twelve arithmetic relations inside claims that do not close**, from
   `check_claim_arithmetic.py`. Chapters 9 and 10 print five of those numbers in
   the prose, which makes those five the urgent ones. `VAR-427` is the worst
   shape: a total of 517 split into 292 and 237, which sum to 529. Verification
   against the sources was dispatched 12-18.

4. **The register of records owed by the 12-12 reviews.** Perhaps eighty
   findings across chapters 5 and 7 to 13 are of the shape "the prose states
   something no record supports". They exist only inside review reports, so each
   one vanishes when its session ends. A register was dispatched 12-18, and it
   must mark each item open or closed, because several were closed the same day
   they were raised.

5. **23 sources whose `authors` or `journal` is the literal
   `RESOLVE_FROM_DOI`.** This blocks byline work, which is the method this book
   uses to decide whether two results are independent: a source with a
   placeholder author list cannot be compared with anything. Chapter 3 holds ten
   of them and chapter 2 four. `scripts/resolve_metadata.py --check` was run
   12-18; it queries Crossref with a User-Agent carrying no name, address or URL,
   which was audited that day and is clean.

6. **`scripts/merge_blocks.py` has two defects**, and parallel record passes
   will meet both. A merge run against copies in a scratch directory rewrites
   the repository's real `references.bib`, because `build_bib.py` resolves paths
   from the script's own location. And the shared-anchor report misses a pair
   when one side writes `L55-L55` where the other writes `L55`. A fix was
   dispatched 12-18.

7. **Chapter 2's severity-2 and -3 findings**, in `ch02/prose/HANDBACK.md`.
   Severity 1 is repaired. Still open: two reviews cited for primary findings at
   five sites, with `holzmann2011fgfrigiiisplicing` the worse of the two; a
   byline overlap behind the Bcl-x disagreement that no record carries; and
   fifteen dropped qualifiers.

8. **Chapter 12's severity-2 list**, in `ch12/prose/HANDBACK.md`.

9. **Chapter 5's section 2 and section 4.** Section 3's promotion pass landed as
   `LR-129` to `LR-146`. Section 4 is now a table of 70 platform figures with
   whether each carries a date and a chemistry. **Twenty carry neither**, not
   the eight this file used to say, and 29 if a bare platform name is not
   counted as a chemistry, which is how the chapter's own callout reads.
   Fourteen of the twenty sit outside `#sec-platforms`, and the callout's
   warning is met inside it.

10. **Chapter 2 against chapter 3 on event-class balance.** `ANM-117` now
    exists and states the relation: the later survey cites the earlier one as an
    instance of the evidence type its own detection explanation is about, so the
    two are not independent measurements of one quantity. What is still owed is
    the chapter-3 side — a reciprocal note on `PFO-427` and a record for the
    expressed-sequence half, which belongs in
    `research/03-plants-fungi-other.yml`. Neither chapter may say the other is
    wrong and neither may average them.

11. **`research/ALLOCATION.md` has no row for the dung-beetle version split**,
    confirmed by grep on 12-18 for the bibkey, the author name and the
    preprint's doc id. `ANM-088`'s note claims the arrangement is the one that
    file records. Either the row was never written or it is under a name nobody
    has guessed. Chapter 2 states the split in its own voice meanwhile.

12. **Fourteen proposed rows for chapter 13**, from `accounting_candidates.py`.
    The tool over-reports on purpose: last time a reviewer rejected all fourteen
    and found two the tool had missed.

13. **Figures.** Fifteen in 186,872 words, against 544 `figure_idea` fields, so
    there is no list worth keeping. Chapter 1 carries one figure in 20,094
    words. Draw one where the prose has a comparison a reader cannot hold in
    mind, and remember that `check_fig_text.py` checks words against claims and
    cannot check what the words assemble into: a figure in chapter 1 passed it
    three times while misleading three different ways.

14. **Three glossary terms await a reader's sign-off**, which the glossary says
    itself at `chapters/99-glossary.qmd:17`. The glossary has had no prose
    review and no close read.

15. **One heading level.** `## Why a spliced-out segment changes stiffness` in
    chapter 2 is a `##` sitting under the titin section and reads as a sibling
    of it. It predates the merge.

## Reviews in the repository

Twelve chapters have a `fable-read-2026-12-12.md`; chapter 2's is dated 12-18.
Every chapter has a prose review. Chapters 7 and 8 have four and five readers'
reports each, chapters 9, 10 and 11 have whole directories. Chapter 13 has both.

**Repair from the hand-back, never from a summary.** A hand-back quotes both
sides of every finding and gives the site; a summary of one has produced a wrong
repair on this project more than once. The three reports that corrected
*themselves* on 12-12 are the reason this instruction is in capitals nowhere
else.
