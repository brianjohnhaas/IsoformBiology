# Chapter 9: what is still open before the writers

Written 2026-12-05 after the last rulings pass. Four items, none guessed at.

## 1. CAT-365 should be dropped and CAT-133 should survive

The pass computed both quotes' offsets inside the line itself: CAT-133 at
130–233, CAT-365 at 268–336, so they do not overlap. **Non-overlap is not what
fails here.** Both quotes are halves of one sentence and both claims state the
whole comparison, and CAT-365's figures are a strict subset of CAT-133's. No
measurement in CAT-365's claim is absent from CAT-133's.

CAT-133 survives on four discriminators: the superset of figures; more of its
claim sitting on its own cited lines, since its L57 is the methods paragraph
carrying both releases, the assembly restriction and the set definitions, while
CAT-365's "one tool" is on an uncited line and its gloss on a table row; eight
records and a lead name CAT-133 against one and one for CAT-365; and no chapter
9 prose exists yet to disturb. Chapter 9 owns it either way, that document being
in no other research file.

**A drop needs a hand, and these go with it.** The merge tool has no syntax for
a drop, and the survivor's note has to be written knowing the other is gone.
CAT-133's note must absorb the call sets, the per-pair denominator, the
discordant-against-unique distinction and the one-project-assessing-itself
relation. CAT-498's note says "Written for CAT-365". Lead 57 names a
"CAT-365 to CAT-368" range. CAT-366 and CAT-368 have dangling antecedents. And
the two records carry **different `topic:` strings**, so dropping CAT-365 leaves
one topic without this finding.

## 2. One structural tally remains, on a question with no ruling

`CAT-299`'s claim opens "A second benchmark of long-read isoform detection". It
is the same defect that was fixed on three records tonight — an ordinal over
results, in a claim, where a writer will use it — but on a different question,
and no bar has been ruled for that one. Either rule it or rewrite the opener.

## 3. A record goes in while a metadata run is pending on it

`CAT-391` was replaced as a whole record while `resolve_metadata.py` is still
outstanding on it, so its `source` block is this pass's. Different fields, so
either order works, but if the metadata run has already been applied, that
record needs it again. The wider metadata question is in
`corrections/RULINGS-OUTSTANDING.md` section 6: 35 first-author mismatches
against Crossref, which must be read rather than resolved in bulk, because the
byline is what this chapter's independence findings rest on.

## 4. Thirty-seven pre-existing digit findings

`check_claim_digits.py` reports 37 across chapter 9's 283 numeric claims as the
file stands. None is on a record any of tonight's passes touched. Each is a
question rather than a verdict: widen `lines:` to the line carrying the figure,
or say in the claim that the arithmetic is the book's own. Worth a pass of its
own before the chapter is written, since the gate is now trustworthy and the
findings are cheap to read.

## What the last pass settled, so it is not reopened

- The bar on the isoform-count question is **no count of results, and no
  pooling**. A wider version, barring any two of the four being set against each
  other as agreement or disagreement, was drafted, found to be in no record, and
  **removed**, because it would contradict two records' own attributed findings.
  It stays a proposal and is written into nothing.
- The manatee gene counts cannot be reconciled from the document: two genes plus
  six is eight, against a seven stated elsewhere, and the body nowhere relates
  them. The negative is scoped as "not in the document body, supplements unread
  because the corpus does not hold them".
- Both records describing "two genes" in that experiment describe them in
  opposite terms, many predicted models against a single consistently called
  isoform, so a writer holding both could merge them. Neither record asserts
  they are disjoint, because the document does not say.
