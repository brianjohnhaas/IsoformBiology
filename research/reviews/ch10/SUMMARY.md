# Chapter 10's records read against their sources

Seven reviewers, 355 records, 2026-12-05. Reports `A.md` to `G.md`; the
dispatch error that affected two of them is in `DISPATCH-NOTE.md`.

| block | records | defects |
|---|---|---|
| A, VAR-001..036 | 36 | 17 |
| B, VAR-101..159 | 59 | 40 |
| C, VAR-161..219 | 59 | 25 |
| D, VAR-221..274 | 54 | 5 |
| E, VAR-281..327 | 47 | 12 |
| F, VAR-341..385 | 45 | 16 |
| G, VAR-401..455 | 55 | 17 |
| **total** | **355** | **132** |

## The arithmetic is clean and that is the finding

**Across all 355 records, every number in every claim sits on a cited line with
the right denominator, units, cohort and arm, with two exceptions in 355.** No
reversed direction. No proposal written as a finding. One reviewer tested the
new year rule with a script rather than by eye and printed the match count so it
could not pass by matching nothing.

So 132 defects are almost entirely **sentences about the evidence**: who did the
work, whether two results are independent, what a comparison's referee had at
stake. That is the fifth chapter running where this holds, and chapter 10 is the
worst of the five.

## What a chapter written from these records would have got wrong

- **A claim calls an assay independent where its document shows the opposite.**
  Thirty-two authors, one affiliation, the company that makes the assay, and the
  text says "our LDT".
- **A validation arm was pre-selected by the device under test**, so a composite
  reference was asked to confirm that device's own positives. One of the two
  records involved is the one a chapter would use for a raw false-positive count.
- **The study the notes offer as the clean case does not hold platform
  constant.** Its isoform associations are long-read; its gene-level ones come
  from a short-read companion study, first-authored by the isoform paper's own
  second author.
- **A comparison's referee is one of the players, twice over.** The reference
  justifying one method choice resolves to a paper sharing three authors with
  the analysis, and the method chosen is a co-author's own.
- **A chapter-level disagreement has the wrong sides.** The one record declaring
  a conflict names an opposition that another record — whose numbers sit on the
  other side — shares four authors and an affiliation block with.
- **A threshold is not a flag.** A score of one means ten supporting reads, and
  the notes build "binary, single-junction reporting" on the opposite reading.
- **Eight undeclared dependence pairings cover 23 rows in one block alone**, and
  that block has three genuinely unconnected islands where the notes assume
  five.

## Where a note denies something that is true

Two cases, and both are the dangerous direction. One note says an abstract-only
record carries no author list so an overlap "must not be assumed" — true of the
document's metadata, false of the record's own resolved author field, which
shares four names including the first author. Another note calls its record the
sharpest available bound on every colocalisation fraction the chapter prints,
where the cited line ends by saying the limitation is **not inherent to the
method** — the inference those authors explicitly decline.

A note that forbids a true statement is worse than one that permits a false
one, because nobody goes back to check a prohibition.

## Provenance: "no journal version located" is wrong five times

Across two works, five notes say no journal version was found. Both are in the
corpus. One published abstract gives no counts, so those records must keep the
preprint lines and only the metadata and the notes need fixing. A third record's
published version gives **1,284** where the claim gives 1,052.

And a practical trap: one record's stored quote carries thousands separators the
published version drops, so re-pointing it without re-slicing would fail
verification. A blanket "update the DOIs" instruction would break it.

## Two things the oldest block shares with chapter 9's

**It declares no tier at all** — 319 tier strings in the file, none in those 36
ids — and its notes are nearly absent, seven records of 36, three of those
saying only that a claim was restated. Reported once as an absence rather than
as 36 failures, which is why the dispatch asked for it.

## The method cost, stated plainly

Three reviewers disclosed piping a corpus read through a truncating command
after being told not to. All three re-ran clean and all three disclosed it; two
had produced a false finding that way. The running count is eight wrong
conclusions from truncation across five passes, and the brief now asks for a
grep pattern chosen so the match fits rather than a wide read cut down.

Four reviewers also reported catching and correcting their own earlier errors
before handing back — a flag the source cut against, a "cannot check" an
abstracts grep refuted, a no-shared-authors claim an intersection disproved.
That is the pass working as intended.

## SCOPE, added 2026-12-05 by a planner that checked

**Everything in this file is established for 355 records, not the 366 the file now holds.** The remaining 11 were added by later corrections and promotion passes and have **never been read against their sources by a block reviewer**. Each verifies byte-exact and each was written from lines its own pass dumped and read, which is not the same as a second reader checking the claim against the source.

That matters most where those late records carry an argument. In chapter 10 seven of them are byline comparisons on which the chapter's whole dependence case rests.
