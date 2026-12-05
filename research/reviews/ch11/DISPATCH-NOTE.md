# How chapter 11's review is dispatched, and the hole in how chapter 10's was

316 records, **zero tiers declared on any of them**, 277 notes, 85 preprints
(27 per cent, the highest share of any chapter). Seven reviewers over seven
balanced id blocks, plus one pass whose only job is the cross-block matrix.

| block | ids | records |
|---|---|---|
| A | PRO-001..056 | 46 |
| B | PRO-057..137 | 46 |
| C | PRO-138..184 | 46 |
| D | PRO-185..231 | 46 |
| E | PRO-232..277 | 46 |
| F | PRO-278..346 | 46 |
| G | PRO-347..386 | 40 |

## Why there is an eighth pass

Chapter 10's review used seven reviewers on seven id blocks, and that design has
a hole which only showed up afterwards: **a relationship whose two sides sit in
different blocks was invisible to every reviewer by construction.** A corrections
agent found real cases, including three authors of one consortium paper
appearing on other papers the chapter cites, none of it declared anywhere.

That was my dispatch error, not any reviewer's. So chapter 11 gets a pass whose
only job is to compute the author, affiliation and input-data overlap matrix
across **all** 316 records at once, and to check which overlaps are declared.

## What five chapters of this have taught

**The arithmetic is almost never the defect.** Across chapters 7 to 10 the
numbers in the claims sat on their cited lines with the right denominators,
units, cohorts and arms, with a handful of exceptions in well over a thousand
records. Every reviewer who went looking for bad arithmetic found a clean file
and then found its real defects somewhere else.

**The defect is the sentence about the evidence.** Who did the work, whether two
results are independent, what a comparison's referee had at stake, which arm of
a study a figure came from, whether a score is a threshold or a flag.

**A note can be wrong about the study it names.** Four times now. Promoting one
verbatim writes a false characterisation into a claim, so a note is a question
to take to the paper, never a fact to transcribe.

**A note that forbids a true statement is worse than one that permits a false
one**, because nobody goes back to check a prohibition. Two such were found in
chapter 10.

**Read whole, never truncated.** Eight wrong conclusions in this project came
from a `paperclip` read piped through `head` or `cut`, and a ninth from the
orchestrator truncating a gate's own output. Dump each line you need to a file
in your scratch directory once, then work from that.
