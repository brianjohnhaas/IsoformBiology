# Ruling: the ten GTEx v8 records keep the preprint DOI

Two corrections agents disagreed about `aguet2019gtex` and one escalated it,
correctly, as needing someone who owns both blocks. This is that ruling.

## What was in dispute

Ten records cite `aguet2019gtex`: VAR-004, 006, 007, 008, 024 (block A) and
VAR-161, 162, 184, 194, 195 (block C). Block A declined to re-point them,
saying `ALLOCATION.md` requires the preprint DOI. Block C made the edit,
measured that it leaves `aguet2019gtex` with two DOIs in the bibliography
whichever order the blocks merge in, took it back out, and escalated.

## Block C is right about the document and wrong about the fix

`ALLOCATION.md` line 198 says "GTEx v8 is here only as the 2019 preprint". That
is a description of what the corpus holds, not a rule about what to cite, and
the surrounding paragraph points the other way: "every number taken from one
needs re-checking against the peer-reviewed version". Block A read a
requirement into a sentence that states a fact. Block C read it correctly.

**But the proposed edit creates the defect `ALLOCATION.md` is warning about.**
It changes `doi`, `year` and `journal` while leaving `doc_id`, `lines`, `quote`
and `preprint: true` pointing at the preprint. The record would then say the
number comes from the published paper when the text it was read from is the
preprint. `ALLOCATION.md` already tracks fifteen sources in exactly that state
and lists them as a problem to be repaired, not a pattern to extend.

So: **all ten keep the preprint DOI.** Block A reached the right end state
through the wrong reasoning, and block C's reasoning was better than its
proposal.

## What has to be true for the DOI to change

Someone reads the published version, confirms each of the ten numbers is in it,
and re-anchors `doc_id`, `lines` and `quote` to the published lines. That is a
research pass against a document the corpus may not hold in full text, not a
corrections pass. Until then the honest citation is the version that was read.

Two consequences for whoever does it:

- **The ten move together or the gate fails.** One bibkey cannot carry two
  DOIs, and `build_bib.py --check` is what catches it.
- **Six notes currently explain why the DOI was not changed.** They go stale
  the moment it is, and must be rewritten in the same pass. Block C flagged
  this; it is the kind of thing `check_stale_notes.py` was written for and
  will not catch, because a note explaining a decision is not a note
  describing a figure.

## A gap neither reviewer covered

Block C found that no reviewer intersected block C's documents against block
D's, and that the GTEx v8 byline carries Hormozdiari (first author of the paper
behind VAR-227 to VAR-232), Stephens and Battle. None of those overlaps is
declared anywhere. Seven reviewers each worked one id range, so a relationship
whose two sides sit in different ranges was invisible to all of them by
construction. **That is a hole in how the review was dispatched, not in any
reviewer's work**, and chapter 11 should get one pass whose only job is the
cross-block author matrix.
