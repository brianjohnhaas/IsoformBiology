# Where to pick up

Paused 2026-12-06 at the user's instruction. The tree was clean, local and
remote at the same commit, all eight gates passing. Nothing is half-written.

Chapters 3, 10 and 11 are written and reviewed. Their repairs are partly done.
The highest-value remaining work, in order:

1. **Seven byline records for chapter 10 and four for chapter 11.** Both chapter
   reviews reached the same diagnosis independently: dependence facts sit in
   record notes with no claim to carry them, so writers cannot state them and
   reviewers keep re-finding them. Chapter 10 already has seven such records and
   they are the right instrument; it needs seven more. Three of chapter 11's
   four have no home in its plan's dependence table, so **what needs fixing is
   whatever assigns dependences to sections**, not the writers.

2. ~~Chapter 11's figure labels.~~ **Repaired 2026-12-12.** The three
   protein-form names are gone from `fig_rps24_microexons.py`, replaced by the
   names PRO-052's own claim uses, which is the translation the record-maker had
   already done and the figure had undone. The caption no longer promises
   published isoform names. The residue boxes stay: a one-letter amino acid code
   is standard notation, not a source's words. **`scripts/check_fig_text.py` is
   the ninth gate and now catches this class**, in CI before the render.

3. **Chapter 11's HIGH items not yet repaired.** A transcription-factor-only
   disorder figure stated for alternative isoforms at large (now citable from
   PRO-409); a per-isoform comparison joined to a gene-level one by "the same
   comparison"; two denominators on one axis in the figure whose point is
   denominators.

4. ~~Two verified chapter 10 defects.~~ **Both repaired 2026-12-12** in
   `4b09834`: the per-variant inference VAR-006 does not carry is gone, and
   VAR-168's "number of genes" is restored.

5. **Two of chapter 10's medium findings do not reproduce.** The chapter already
   carries the claim's wording at both sites: `L2533` reads "at the lower
   validated input limit", matching VAR-438, and "a rule about which patients
   are tested" appears nowhere. Reviewers are wrong sometimes too; check the
   file before editing.

6. The remaining medium findings. **Both reviewers' full reports are now in the
   repo**, extracted from the session transcript on 2026-12-12:
   `research/reviews/ch10/prose/HANDBACK.md` and
   `research/reviews/ch11/prose/HANDBACK.md`. `REPORT.md` beside the latter is
   only my own summary of it and carries no sites or record IDs; repair from the
   hand-back, which quotes both sides of every finding.

7. **Read `research/reviews/LEDGER.md` before choosing what to do.** This list
   covers chapters 10 and 11 only. The ledger holds the book as the repository
   actually shows it, and names the larger gaps: four chapters have had no prose
   review (1, 4, 5, 13), chapter 6's review was never saved out of the
   transcript and may never have been applied, seven chapters still tell the
   reader they are unreviewed when two of them are not, chapter 13's tally rows
   predate the rebuilding of chapters 10 and 11, and chapter 2 has gained
   roughly 70 records without the prose growing to match.

## Longstanding, unchanged

Three glossary terms await the user's sign-off. Four chapter 1 figures are
undrawn and `figures/WANTED.md` holds two more. Chapter 13 is written last, and
the fable-model read of the whole book last of all.
