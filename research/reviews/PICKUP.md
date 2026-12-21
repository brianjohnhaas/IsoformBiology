# Where to pick up

Rebuilt 2026-12-19, late, from the hand-backs of eleven passes run that day and
from measurement of the repository. `research/reviews/LEDGER.md` holds the
book's measured state; this file is what is open.

**Check an item here against the repo before acting on it.** On 2026-12-19 the
register of owed records was found wrong in nine chapters, in both directions:
stale sites whose sentence no longer exists, counts off by nearly a factor of
two, and premises that were simply false. Every pass that checked before obeying
found this. This file is written by the same kind of process and deserves the
same treatment.

## Rules settled on 2026-12-19 that bind every item below

- **A supplement cannot be anchored.** `verify_claims.py` resolves a `doc_id` to
  that document's own `content.lines`, so a supplementary table is a different
  document and no line of one can be cited. With a caption already barred as a
  sole anchor, every number living only in a supplement is outside what a claim
  may carry. Go back to the body or write nothing.
- **A claim may not reproduce a run of its own source's words.** Run
  `scripts/check_claim_source_echo.py` on a block before merging it. Three
  passes found this by hand in one evening with `check_claim_echo` reporting
  zero, because that gate compares claims against stored quotes.
- **Enumerate records with `yaml.safe_load`, never `^- id:`.** Thirty records do
  not have `id` as their first key.
- **A corpus search is not a grep.** `grep PATTERN /papers/` returns a
  ~250-character window and can never establish an absence. Dump the document
  with `paperclip cat papers/<id>/content.lines --full` and read the file. Never
  cluster short flags: `grep -ni X` discards the whole group and runs
  case-sensitive.

## Open, in order

1. **Twenty-two open findings on the two perturbation sections**, from the two
   close reads at `research/reviews/ch06/perturbation-section-read-2026-12-19.md`
   and `research/reviews/ch08/perturbation-section-read-2026-12-19.md`. Each
   finding is marked FIXED or OPEN and names its records. Both severity-1
   findings and five severity-2 findings were repaired the same night; what
   remains is twelve in chapter 6 and ten in chapter 8.

   Two are worth doing first because they are the same defect in both sections:
   **a judgement in the book's voice with no audible marker**, four of eight in
   chapter 6 and five of sixteen in chapter 8. The 2026-12-12 ruling allows such
   a sentence in the book's voice provided the voice is audible, and forbids
   saying it flatly as though a source had said it. And **a kind-2 note's rule
   stated as prose instead of obeyed**, nine times in chapter 6 and four in
   chapter 8; one of the nine puts the correction behind a citation.

   The chapter 8 reader also asks a question nothing in the repository answers:
   the closing sentence is a corpus-scope claim that any new record could
   falsify, **and nothing would tell the writer of that sentence it had
   happened.**

2. **The older read, still owed.** Chapter 8's
   "Perturbation screens, and what each one resolves", 3,336 words citing all 41
   of its records, and chapter 6's "Perturbation screens that reach below the
   gene", 1,774 words citing all 18. **Neither has had a reader other than its
   writer.** This book's standing instruction is that prose about the standing
   of evidence is its hardest prose and the writer is its worst reader, and both
   sections are almost entirely that. Read the chapter 8 closing subsection and
   chapter 6's knockout-arm subsection first; each carries corpus-scope
   statements in the book's own voice that no record can check.

   Five chapter 11 records, `PRO-432` to `PRO-436`, are still uncited. They are
   the protein-interaction side of the same four papers.

2. **The leads the perturbation pass filed.** One source names three earlier
   isoform-perturbation strategies with citations, dCas13d scanning of
   splice-regulatory sites, exon-deletion screens, and isoform-specific
   knockdown that lowers one transcript without raising the alternative. **None
   is anywhere in this book and nobody has searched for them.** The Replogle
   primary that three of those four papers depend on is also unrecorded.

3. **The owed rows each pass named as unattempted.** These are the lists their
   hand-backs give, not a fresh reading of the register:
   - chapter 8: 49 rows from `ch08-ch12:08-054` onward in register order.
   - chapter 2: `02-014`, `02-035` with `1218:02-26`, `02-042`, `02-044`,
     `02-045`, `02-046`, `02-059` with `loose:02-03`, `02-078`, `02-091`,
     `1218:02-08`, `loose:02-07`, and the *Sycon* half of `02-103`.
   - chapter 10: twelve rows, `ch10:10-26`, `10-27`, `10-28`, `10-35`, `10-36`,
     `10-37`, `10-49`, `10-61`, and `ch01040506:10-07`, `10-10`, `10-11`,
     `10-12`.
   - chapter 9: `09-055`, `09-099` and `09-050` are one subject in three rows,
     the April 2015 set's size relation, which nothing anchors. Then `09-087`,
     `09-047`, `09-043`, `09-102`, then the cheap promotions `09-003` to
     `09-154`. New ids from CAT-655.
   - chapter 4: `04-06`, `04-12`, `04-14`, `04-16`, `04-21`, `04-26`, and three
     requested rows.
   - chapter 5: `05-10` and `05-15` carry live sentences and are still open;
     `05-05`, `05-06` and `05-42` have no live site.
   - chapter 1: `FND-283`'s note residue needs a read of one reference list.

4. **Three rulings only the author can give.**
   - Whether a record may cite a corpus artefact. A preprint holds two versions
     of its own abstract and they differ in kind, not only in six figures: the
     metadata version calls one arm "simulations based on metabolic stimulation"
     and gives no gain figure where three body lines describe cells
     differentiated and perturbed. The body backs the records. No claim can
     record the discrepancy, because a `meta.json` field carries no line label
     and so cannot carry an audit quote.
   - Whether chapter 1's two "same group" sentences, at the independence
     judgement in the book's voice, should both stand or both change. A pass
     changed one and reverted it for consistency with the other.
   - The three glossary terms still awaiting sign-off, and the twelve entries
     that now rest on the book's own authority.

5. **Two bylines that block independence work.** `PRO-375`'s journal field is
   the placeholder because its source is on SSRN and has no journal, which the
   field should say rather than leaving a marker. The ESSENCE topline carries
   the project's unknown marker deliberately as of tonight, because Crossref's
   deposit for that DOI is a garbled initialism; a person has to read the
   abstract's own author line. Chapter 2's `1218:02-14` and the byline half of
   `1218:02-12` are blocked on two more.

6. **`research/ALLOCATION.md` is stale in two ways.** Its contested-topics table
   assigns no home for `#sec-rnaseq-arrives` or `#sec-isoform-phenotype`, both
   of which chapter 13 now gives a Home cell. Its statement that chapter 13's
   disclosure "pointed readers at this file" is historical; the chapter now says
   the opposite.

7. **Records whose own notes name an unfinished job.** `SCS-377`'s claim opens
   "Both counts from that spatial reanalysis come out of the method the paper
   introduces" where the same pass's report says only one is. `ANM-065`'s note
   records that a benchmark's comparator is not independent of its mapping test,
   which the benchmark paragraph does not answer. `TECH-210` is owed a
   reciprocal shared-anchor declaration, and `check_twin_records.py` will not
   catch it, because it fires on equal claims and not on shared anchors.

8. **Chapter 7's remaining recheck findings.** Two records that rulings 4 and 10
   call for, and B12, B13, B20, B21, B23 and C1 to C22, which are defects in
   draft comments, self-counts or records rather than in chapter prose. The two
   reviews are on disk at `research/reviews/ch07/`.

9. **Ageing, which the book does not cover, and the author asked for on
   2026-12-21.** To be taken up when the next writing pass starts, not before.

   Measured that day across all 3,714 records with a pattern for ageing,
   senescence, progeria, lifespan and post-mortem: **32 records match and
   nearly all match incidentally**, post-mortem brain as the tissue a
   measurement was taken in or senescence as an assay endpoint in two cancer
   records. No chapter has a heading on ageing. One source has ageing as its
   subject, `isaev2025aging`, three records, a preprint, and chapter 8 cites it
   for where isoform variation sits rather than for ageing. `magadi2025rps24`
   gives a microglial isoform rising from 22.7 to 29.5 per cent at three months
   to 36.0 to 39.0 at twenty-four, in a mouse RiboTag reanalysis.
   `aguzzoliheberle2024cortex` has aged cortex as its tissue, not its subject.

   **Lamin A and progerin are absent from the whole repository.** Every `lamin`
   match is the *Arabidopsis* gene `FLM` and the one `Hutchinson` is an author
   surname on a titin reference. Nothing matches sarcopenia, replicative
   senescence or senescence-associated splicing factors either. Progerin is
   where to start: a silent mutation activating a cryptic splice site, the
   isoform itself being the disease, and the same isoform reported at low level
   in normally aged cells. It is a bounded story this book's evidence standard
   can carry, and the chapter a reader would look in for it has no mention.

   This needs a corpus search and a research pass before any prose. It is not a
   rewrite of anything that exists.

10. **Two primaries behind chapter 7's tau section are not held.** Hong et al
    1998 and Stanford et al 2003 are the references the field cites for an
    altered 3R:4R ratio being causal in either direction, and neither is in
    `references.bib`. The section reaches that ground through
    `@liu2008tauexon10` and correctly writes the claim as that review's
    argument rather than as a measured result, so nothing is wrong as written.
    Holding the primaries would let the sentence rest on the experiments
    instead. Noticed 2026-12-21 from a passage the author brought in.

## Settled on 2026-12-19, no longer open

- The eleven character-for-character duplicate records are a recorded decision,
  declared in both directions, undrifted, and now held to it by
  `check_twin_records.py`, the thirteenth gate.
- `FND-256`'s consortium byline is readable after all. The document prints 161
  names at L135, and three of the thirteen names on the comparing paper's byline
  stand on that list.
- Placeholder metadata went from 46 records over 23 sources to one field, by
  `resolve_metadata.py --write --fill-only`, a mode added the same day because
  plain `--write` rewrites every byline in the book from Crossref.
- The chapter 7 draft is landed, including the block the landing dropped, and
  its source-count callout no longer reasons from `preprint_only` to "holds no
  journal version at all".
- Chapter 5's two callouts disagreed on the preprint count, 18 against
  seventeen. Both are right about different sets and now say which.
- Chapter 13 is reconciled against the ten home chapters that moved, and
  `check_accounting.py` now checks the provenance tag in each row.
