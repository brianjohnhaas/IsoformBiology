# Chapter 9: what the corrections pass could not fix

Written 2026-12-04 from the corrections agents' hand-backs. Each item needs a
decision plus a source read, so none was guessed at.

## 1. Five pairs whose quotes actually overlap

SCHEMA was widened today to let two records share a `(doc_id, lines)` anchor
when the line is long enough to hold two findings, **on the condition that the
quotes do not overlap**. One reviewer reported that all ten pairs in its range
met that condition. Extended past its inventory, five pairs do not, and these
were found by comparing offsets in the line text rather than by reading the
records:

| pair | document, line | relation |
|---|---|---|
| CAT-217 ↔ CAT-359 | PMC4339237 L39 | **identical** spans |
| CAT-214 ↔ CAT-362 | PMC4062061 L53 | **identical** spans |
| CAT-214 ↔ CAT-131 | PMC4062061 L53 | overlapping |
| CAT-216 ↔ CAT-367 | PMC4502323 L45 | CAT-216's **nested inside** CAT-367's |
| CAT-181 ↔ CAT-378 | PMC10614308 L43 | nested, and the same two biotype counts |
| CAT-173 ↔ CAT-379 | PMC8501603 L44 | CAT-173's **contains** CAT-379's, same threshold |

Two of these are identical spans, which is double counting by any reading of
the rule, not a borderline case.

**The decision rule, which still needs applying per pair.** If the two records
state genuinely different findings, re-slice one quote to a non-overlapping span
of the same line, which is what the rule asks for and what the other ten pairs
already do. If they state the same finding, drop one and point the survivor at
whichever chapter owns it. Do not resolve this from the records alone: the line
has to be read, because whether two findings are different is exactly the thing
a record's own claim sentence can be wrong about.

Note that CAT-181/CAT-378 carrying the same two biotype counts and
CAT-173/CAT-379 the same threshold both look like the same finding twice.

### Consolidated, after both corrections agents reported independently

Two agents found overlapping sets by comparing offsets in the line text. Four
pairs were found by both, which is what raises confidence in them. The union is
eight pairs, and the two marked **identical** are double counting under any
reading of the rule:

| pair | document, line | relation | found by |
|---|---|---|---|
| CAT-217 ↔ CAT-359 | PMC4339237 L39 | **identical** figures | both |
| CAT-214 ↔ CAT-362 | PMC4062061 L53 | **identical** spans | one |
| CAT-214 ↔ CAT-131 | PMC4062061 L53 | overlapping | one |
| CAT-216 ↔ CAT-367 | PMC4502323 L45 | one quote a substring of the other | both |
| CAT-173 ↔ CAT-379 | PMC10614308 L44 | same threshold and provenance | both |
| CAT-181 ↔ CAT-378 | PMC10614308 L43 | nested, same two biotype counts | one |
| CAT-290 ↔ CAT-382 | PMC11543605 L206 | overlapping, same finding | one |
| CAT-323 ↔ CAT-205 | L138 | different spans, same three group sizes and rates | one |

The agents declared each on their own side with a recommendation to keep one.
The out-of-range partners still need the decision.

**One of these is not like the others.** CAT-323 and CAT-205 quote different
spans, so they pass the written rule; what they duplicate is the content. That
is a judgement about whether two findings are the same finding, which is exactly
what the rule cannot mechanise, and it argues for reading the line rather than
trusting the offsets alone in either direction.

## 2. Anchor declarations owed by records outside the corrected ranges

SCHEMA now requires **both** sides of a shared anchor to declare it, because a
reviewer meeting the undeclared side cannot tell a legitimate pair from a double
count, and that is what cost four reviewers their time. One agent added the
declaration to all 34 records in its own range. These sides are still
undeclared and sit in other ranges: CAT-032, CAT-038, CAT-039, CAT-043,
CAT-044, CAT-115, CAT-120, CAT-146, CAT-323, CAT-355, CAT-356, CAT-360,
CAT-361, CAT-368.

## 3. Three facts demoted from claims, with nowhere yet to go

The caption ruling removed these from their claims. A reviewer may not write
`leads`, so they are parked here with the lines that hold them, and a research
pass should make each a `leads` entry or re-anchor it to body text:

- CAT-219's 100-base read length, `PMC8501603` L81, Figure 2 legend.
- **CAT-180's readthrough-loci exclusion, `PMC9825462` L90**, which no reviewer
  caught and which the legend is the only place in that paper to state.
- CAT-181's scaffold-inclusive counting region, `PMC10614308` L37.

## 4. Two readings that could not be checked, and were scoped rather than written

A corrections agent declined to write a note from a reviewer's reading when its
own grep could not find the statement. Both are now scoped in the record to say
the claim is unanchored and must be re-derived:

- That one annotation release comes out close to another on genes common to all
  three annotations, and was worst in every microarray comparison. The lines
  that would support it are not the ones the record cites.
- That a consortium's methods discarded ORFs already annotated as protein-coding
  before its catalogue was formed. A within-document grep found no such
  statement, so the note is scoped to what the cited line does support.

This is the right instinct and worth recording as the convention: **a reviewer's
"source says" sentence is a pointer to a line, never text to paraphrase.** The
same agent found it had reproduced reviewer paraphrase in about twenty notes and
source wording in six on its first pass, caught it with a six-word shingle check
against the lines, the reviews and each record's own stored quote, and reworked
all of it. Every corrections pass from here runs that check on itself.


## 5. Added after the second and third corrections passes

- **A reviewer's own correction was wrong, and it weakens a chapter argument.**
  One reviewer corrected a note's figure for an annotation's size from 33,673 to
  33,625. That table's columns are genes, transcripts and average, so 33,625 is
  a **gene** count and the annotation holds 74,216 transcripts. Its successor's
  82,190 is therefore about a tenth larger, not two and a half times. The
  "smaller transcriptome won" framing is much weaker than either the note or the
  reviewer supposed, and a second record inherited the same error.
- **A third study on the isoform-count question lives nowhere citable.** One
  record's own source names a study that found no trend, which makes that
  question two results against two rather than one against one. It is currently
  only in a note. **No chapter sentence may call the question settled until it
  is a claim.**
- **One record now rests entirely on a table caption** and has no body anchor
  under today's ruling, but a second record's counts depend on the rule that
  caption states. Left in place with the ruling flagged, because removing it
  would break the dependent record.
- **Three more caption-only facts**, each flagged and the claim left standing: a
  release month, a readthrough exclusion, and a counting convention that is also
  that record's own quote. One further caption-sourced fact turned out to be in
  body prose in the methods after all, and was re-anchored rather than demoted.
- **Stale notes in other records, now false because of this pass**: two notes
  describe figures that two corrected records no longer carry, and a third
  frames a pair as carrying a DOI the file never held.
- **A tier ruling went against a reviewer's, twice, on a stated principle.** The
  line drawn was whether the standard was fixed and known before the method's
  output was scored. An assay run afterwards on the method's own output is
  orthogonal evidence generated by the measurement, not a prior truth, and the
  file already had the right string for it. Two records moved on that basis and
  a third was found straddling, with each half now stated separately.

## 6. A project-wide metadata question, raised and deliberately not acted on

`resolve_metadata.py --check` on 2026-12-04 reports, across all twelve research
files: 1,145 of 1,145 DOIs resolved, no blank author fields, 9 explicit
placeholders, **35 first-author mismatches against Crossref**, and 86
unresolvable.

The rulings pass asked for `--write` so that one new record's provenance would
match the rest of the file. **That was not done, and should not be done on this
report alone.** `--write` takes files, not record ids, so the narrowest useful
scope is a whole chapter, and it would rewrite those 35 author fields on
Crossref's word. Crossref is not automatically right: this project already
carries records whose `metadata_source` records a correction *to* Crossref from
PubMed, and one whose authors came from a reference list because the abstract-
only record holds none.

So the 35 need reading before anything is written. Until someone does that, the
new record says what was actually done rather than claiming a Crossref query
that was never made: its `metadata_source` records that its author list and
journal came from that document's `meta.json`.

**Why this matters more than it looks.** A byline supplied from the wrong place
credits the wrong people, and it is the one metadata error nothing downstream
can detect. It is also the field this chapter's independence findings all rest
on: 31 hidden dependences were established by reading author lists, and if 35 of
those lists disagree with Crossref, some of the independence work may rest on
the wrong names. That is the reason to read the 35 rather than to resolve them
in bulk.

## 7. Left open by the contradictions pass, 2026-12-04

Each needs a source read and a decision, and none was guessed at.

- **CAT-368's claim is wrong**, and it is the highest-value item here: it reads a
  set of ratios as whole-set sizes, which the methods line does not support, and
  it chains two different pairwise comparisons. It is also a content duplicate
  of CAT-135, which the same pass corrected.
- **CAT-364** duplicates CAT-132's finding, carries the comparative reading
  unanchored, and owes the reciprocal declaration on its shared line.
- **CAT-392 is now the only record asserting a framing it inherited.** It still
  carries CAT-218's old topic string, "a bigger annotation quantified worse",
  which is the framing CAT-218 lost when its unanchored size claim was removed.
  The pass kept the family prefix on CAT-218 so the group stays together, which
  left CAT-392 holding the assertion alone. Decide whether that framing survives
  anywhere.
- **CAT-354's note mis-locates CAT-352's quote**, naming one line where it sits
  on another.
- **A promotable missing fact fell out of CAT-168.** GENCODE's own
  characterisation of its three-way consensus as independent validation by three
  different strategies is now attributed on CAT-168, but CAT-161 is built on the
  same line and says only that the strategies "agreed", so that characterisation
  is in no claim of its own.
- **CAT-218 against CAT-356** on the growth figure remains a content duplicate,
  deliberately left for a decision about which record owns it.

## 8. One thing the pass resolved that this file had flagged as a blocker

Item 1 of the rulings worklist warned that a qualifier would be lost when a
record was dropped, because the record inheriting its 44 per cent did not carry
it. **That is done**: the rulings pass moved the qualifier, and the inheriting
record's note now carries it. No action.

## 9. A trap in check_review_leak.py worth knowing before the next pass

The script globs `*.md` in the review directory it is given. Once a corrections
pass writes its own report into that directory, the script reads that report as
one of the reports to compare against, so the pass's own output matches its own
write-up and strict mode reports hits for that reason alone. Run it against a
copy of the directory with the pass's own report removed.

This is the second way that check has been found to report a number that means
nothing: the first was a stale `--base` naming a file the corrections were
already merged into, which exempts every leak as prior wording. Both are now
recorded in the script's docstring.
