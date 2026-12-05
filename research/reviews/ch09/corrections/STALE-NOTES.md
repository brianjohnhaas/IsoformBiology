# Two stale notes in chapter 9, found mechanically

Found 2026-12-04 by `scripts/check_stale_notes.py`, after three corrections
passes and six record reviewers had read the same file by hand without catching
either. Both are notes describing a figure the record they name no longer
carries, because today's corrections changed that record.

**To be applied after the rulings block is merged**, since that agent is editing
some of the same records.

## CAT-359's note names a total CAT-217 no longer states

The note says the two records "state the same figures from it: the 21,958 common
genes, the 16.3 per cent identical, the 28.1 per cent differing". Today's
corrections removed the total from CAT-217 on purpose: its source gives the
common-gene count three ways, 21,958, 21,598 and 25,958, so the corrected claim
names no total at all. CAT-217 still carries the 16.3 and 28.1 per cent.

This matters beyond the note. CAT-359 and CAT-217 are one of the eight
overlapping-quote pairs under decision, and the note is the evidence for calling
them the same finding. That evidence is now partly false, so the pair must be
judged on the line rather than on the note.

## CAT-321's note turns "all" into 100 per cent

The note speaks of "the 100, 90 and 50 per cent figures of existing record
CAT-028". CAT-028's claim says targeted PCR "validated all consistently
detected novel isoforms and still validated 90 per cent of poorly reproducible
novel-in-catalog and 50 per cent of novel-not-in-catalog isoforms". It carries
90 and 50. It does not carry 100.

"All consistently detected" and "100 per cent" are not the same statement: the
first is the authors' wording about a selected set, the second is a rate. A
writer obeying this note would print a figure the record does not hold, which is
how a note becomes a false attribution, and this project has done that before.

## Why this is worth a script

Both notes were written by careful agents and read by careful reviewers. Neither
is wrong about the biology and neither involves a misread source. They became
false when a sibling record changed, which is a thing no reader of either record
alone can see, and which nothing in the pipeline was watching for.
