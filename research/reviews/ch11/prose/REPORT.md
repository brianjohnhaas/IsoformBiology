# Chapter 11 review: prose against records

**Saved by the orchestrator**; the harness blocks subagents from writing report
files. The full report is the reviewer's hand-back in the session transcript at
`.claude/projects/-home-unix-bhaas-projects-GITHUB-MDL-IsoformBiology/4f6be56d-8db6-4eb1-8900-d1eca34f3bc6.jsonl`.
Nine HIGH, fourteen MODERATE, twelve LOW, plus five gate bugs.

## Its judgement, which is the part to keep

> The chapter understates its evidence about the biology and overstates it in
> exactly one place: when it describes itself.

On the biology it found nothing misreported. Fourteen dependences are declared
in the prose, each in the book's own voice, with the metadata-against-document
distinction respected. **The failures cluster in two places.**

**The figures.** All three carry a statement the prose would not allow: a false
absence, a mixed denominator on one axis, and a denominator named as pairs. One
publishes five label strings whose only source is a stored audit quote, which
the schema says is never published. **Figures left the writers' hands before the
prose did, and no gate reads a caption against a claim or a figure label against
a claim.**

**Independence in two sections.** Four real dependences are recorded in notes
and absent from the prose, while the chapter declares the other fourteen. Its
diagnosis:

> The pattern is not carelessness: three of those four had no home in the plan's
> dependence table. **Whatever assigns dependences to sections is the thing to
> fix, not the writers.**

## What was repaired on the strength of it

- **The `fig-rps24` caption, which the orchestrator had itself broken two hours
  earlier.** The repair had generalised the section's narrow refusal — *this
  book publishes no single table mapping each exon combination to each protein
  end* — into an absence about the sources: *no source read for this book makes
  that join*. **One group does make it, and the chapter says so forty lines
  later.** The caption now says the book reports that group's correspondence as
  theirs rather than publishing a mapping of its own.
- **Three bugs in `check_overlap.py`**, below.

## The gate bugs, and the worst one

1. **The plagiarism gate crashed exactly when it found something.** Its path
   label raised `ValueError` for any file outside the project root, including a
   path given on the command line through a different symlink view of the same
   tree. A clean run printed fine; **a run with a real finding died in a
   traceback.** Fixed, and verified by forcing a finding on an absolute path.
2. It printed the first ten of N hits while the summary line gave N. Now prints
   all of them.
3. **It blanked every heading line, so no heading in this book had ever been
   checked against a source quote** — and three of this chapter's defects live
   in headings. Now strips the marker and the identifier and keeps the words.
   The book is still clean at eight words with headings included.
4. It accepts any path as a chapter, so passing a records file silently checks
   the records against their own quotes. Not fixed; worth a guard.
5. `check_xrefs.py` on a single file reports false failures for cross-chapter
   targets, because the targets are defined in files it was not given. Inherent
   to taking paths; run it over the chapters together.

## Still open, in the reviewer's order

**HIGH.** A transcription-factor-only disorder figure stated for alternative
isoforms at large, now citable from a promoted record. Five figure labels whose
only source is an audit quote, three of them protein-form names. A dependence
between two domain-loss sources that no section owns. A self-assessment
presented as a test against outside data. A one-laboratory count that omits a
third paper in the same section. "A further study" that is the same laboratory
extending itself. A per-isoform comparison and a gene-level one joined by "the
same comparison". Two denominators on one axis in the figure whose point is
denominators.

**MODERATE.** Five captions or headings that drop a scope the prose carries; two
undeclared overlaps in one section; three cross-references from other chapters
that promise what their target cannot deliver, one of which performs the exact
unit slide its target forbids; a word attributed to authors who used a different
one.

**Counts to correct in the next brief.** Thirty records, not eighteen, have never
been read against their sources by a second reader: the twelve promoted this
evening are also unreviewed. The reviewer re-indexed mid-review because both
files moved under it, and said so.
