# Chapter 11's records read against their sources

Eight passes, 316 records, 2026-12-05. Seven blocks (`A.md` to `G.md`) plus the
cross-block matrix (`MATRIX.md`). `CROSS-BLOCK.md` holds what no single-block
reviewer could see; `DISPATCH-NOTE.md` says why the eighth pass exists.

| block | records | ok | defects |
|---|---|---|---|
| A | 46 | 25 | 21 |
| B | 46 | 27 | 19 |
| C | 46 | 27 | 19 |
| D | 46 | 34 | 12 |
| E | 46 | 39 | 7 |
| F | 46 | 39 | 7 |
| G | 40 | 23 | 17 |
| **total** | **316** | **214** | **102** |

## No claim figure in the file is wrong

**Every reviewer checked and every reviewer reported the same.** Each figure sits
on its cited line with the source's own denominator, unit, cohort and arm. The
handful of number verdicts are of other kinds: a correct pair of figures attached
to the wrong comparison arm, a proportion that exists only in a note, a source's
own arithmetic error faithfully reproduced, and a library span misread from
Kozak numbering in an abstract when the methods give the real one.

That is the sixth chapter where this holds. The defect is never the arithmetic.
It is the sentence about the evidence.

## The eighth pass earned its place, and the numbers say how

Seven reviewers each took one id block, so a relationship with a side in each of
two blocks was invisible to all of them by construction. That was a dispatch
error on chapter 10, so chapter 11 got a pass whose only job was the matrix.

- 316 records cite **80 distinct documents**.
- **65 document pairs share at least one author name**, rebuilt byline-first
  rather than from the records' metadata fields. Three pairs the metadata
  asserts are contradicted by the documents; two real pairs are invisible in
  the metadata.
- **12 of the 65 are not one person. 53 are real.**
- **36 of the 53 are undeclared**, and **exactly one pair in the whole file is
  declared from both sides**, which is what the schema asks for.

## What the matrix found that the blocks could not

- **The chapter's sceptical pole is three sources by one group.** Two notes had
  recorded this as unanswerable and told writers not to present them as
  independent until checked. The matrix closed it from documents rather than
  metadata: the full author lists appear verbatim in five reference entries
  across the corpus. One record's note saying the overlap "was not established"
  is now stale.
- **A standard that is the judged group's own work.** One record passes on a
  paper's agreement with a reference set that paper's own abstract calls
  completely orthogonal. That reference set is co-authored by the paper's first
  author and two others.
- **A five-tool benchmark runs on its own senior author's data and recommends
  his own tool.** It does award the highest accuracy elsewhere, which is why
  this is a disclosure and not an accusation.
- **A long-read validation's truth set was produced by four of its own
  authors**, established from the paper's own author-contribution line.
- **Two results the records weigh against each other share seven authors**,
  including the earlier paper's last author.
- **A reference catalogue pools a dataset the chapter cites separately**, and
  takes its scoring metric from that same project.

## The half that keeps this honest

The matrix reports, in full, the overlaps it judged to carry no consequence. The
standard a chapter 9 reviewer set holds here: in a field this small, author
overlap is near-constant, and a constant carries no information.

**Three apparent overlaps are not overlaps at all**, resolved only by opening
both bylines: three pairs of different people sharing a surname. One of those
matters most, because a record calls that paper "the independent version of the
chapter's own observation" — and it is independent. A regex would have destroyed
that claim.

Eight more were declined as surname-plus-initial matches where one side has no
readable byline, all of them consortium roster entries. One is not a person at
all. And a dozen are real but reach nothing.

## Two process findings worth more than most of the defects

**Two of the highest-ranked findings exist only because the leads were read.**
Both were recorded in this project's own leads as unanswerable questions, and
both are now answered. A pass that read only the records' notes would have
reported them as discoveries rather than as closures, and nobody would have
known the project had already asked.

**The declaration column was hand-read, not matched by pattern.** A keyword scan
scored two non-declarations as declarations and one true declaration as false.
Every non-silent pair was read on both sides.

## The method cost

Six of the eight reviewers disclosed truncating a corpus read against
instructions. In at least three cases the truncated view produced a finding that
reading the line whole then destroyed, and in one case replaced with a better
finding about a methods line rather than a figure caption. **Every one was caught
by the agent that made it**, which is what makes these reports usable.

## SCOPE, added 2026-12-05 by a planner that checked

**Everything in this file is established for 316 records, not the 334 the file now holds.** The remaining 18 were added by later corrections and promotion passes and have **never been read against their sources by a block reviewer**. Each verifies byte-exact and each was written from lines its own pass dumped and read, which is not the same as a second reader checking the claim against the source.

That matters most where those late records carry an argument. In chapter 10 seven of them are byline comparisons on which the chapter's whole dependence case rests.
