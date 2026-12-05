# Chapter 11 section plan: from transcript to protein

Built 2026-12-05 from `research/11-transcript-to-protein.yml` (334 records, 66
leads), `research/reviews/ch11/SUMMARY.md`, `CROSS-BLOCK.md`, `MATRIX.md` and
`research/reviews/notes-ch11.md`.

**This plan is one agent's reading. Where it disagrees with a record or its
note, the record wins and the writer says so in its hand-back.** The plan
specifies what to write; it does not pre-write it. No arithmetic in this file is
evidence — the records' own numbers are, and a writer that recomputes rather
than trusting a line here is doing the right thing.

*Per-section budgets and traps below come from a whole read of every record's
note — one reader per writer block, and the worked-case block read twice by
independent readers. Every section is budgeted; every number in this file that
could be derived is derived by script, and the invariant list at the end says
which.*

---

## The chapter's argument, as the records support it

The chapter asks what happens between a transcript and a protein. Four things
the records will carry, in the order the chapter makes them:

1. **Where an isoform difference lands in the protein is set by the mechanism
   that produced it, and it lands at the ends.** PRO-001 and PRO-003 give the
   two partitions, PRO-002 the pair count, and the comparison is run over an
   annotation rather than over measured proteins (PRO-001's note). **Two**
   further partitions over different material point the same way, not three:
   disorder and phosphorylation sites concentrate in the variable ends (PRO-358
   and PRO-359, which are one paper's two lines), and a separate survey counts
   carboxy-terminal variation across the human gene set (PRO-360, PRO-361).
   Whether any of them is *independent* of the first is unanchored — only
   PRO-376's note names an actual byline check — so the chapter either drops the
   word or makes it an author's-voice sentence naming what was compared.
   PRO-383 is the one that moves the result:
   run over events the annotation had missed, the same kind of partition answers
   differently, so clause 1 is a statement about annotated isoforms.

2. **A difference confined to untranslated sequence changes how much protein is
   made, and at the leader it can change which protein is made.** The leader
   result is the sharper one and is mechanistic: leader length sets which start
   codon the ribosome uses (PRO-010 to PRO-013, PRO-236 to PRO-247). The tail
   literature is where the field most often asserts consequence and most often
   disagrees, and the records let the chapter say why rather than pick a winner:
   the genome-wide answer in one cell type is small (PRO-020 to PRO-022,
   PRO-254 to PRO-259), single genes give large answers (PRO-023, PRO-266,
   PRO-270), and part of the gap is traceable to what the comparison was
   against (PRO-262 to PRO-264, PRO-402, PRO-403).

3. **Whether an alternative isoform exists as protein is, over most of this
   literature, a statement about the assay.** In the genes a deep proteome
   covers best, alternative junctions are detected about as often as
   constitutive ones (PRO-036, PRO-037). Outside those genes the detection rate
   is set by which enzyme was used (PRO-201 to PRO-204), by which direction the
   splicing event runs (PRO-200), and by how many isoforms have no
   distinguishing peptide at all (PRO-205, PRO-206, PRO-210). **This clause is
   bounded, not resolved**: PRO-038 and PRO-216 give biological causes of
   absence as well, and PRO-352's note requires the dominant-isoform result to
   be reported as a disagreement rather than folded in. Where the chapter says
   the assay is the limit, it says so of the measurement it has just described.

4. **Function and amount per isoform are open.** How widespread divergence is
   has **seven** answers depending on the standard named, not five, from
   two-thirds of tested isoforms differing in a molecular activity down to two
   of a hundred randomly chosen genes (PRO-111, PRO-113, PRO-151, PRO-154,
   PRO-153, PRO-136, PRO-155, with the 2007 reading at PRO-158). Per isoform,
   transcript and protein abundance agree weakly, and the method's own prior
   assumes they are proportional, so the correlation is not a test of whether
   one predicts the other (PRO-345 to PRO-347, PRO-350). And the measurement
   the chapter's closing question needs — one isoform's protein share across
   many tissues — exists for one gene (PRO-341 to PRO-343). **Where it does not
   exist is a claim-backed description of the studies this chapter cites, not a
   statement about this corpus**: see `sec-protein-gap`'s trap, which rules out
   both wider scope terms.

**The chapter's sceptical pole is one group.** Three sources the chapter uses
for that position print overlapping author lists, anchored on reference entries
in documents rather than on metadata (PRO-387, PRO-388). **Only one name spans
all three**: the second is on two of them, and on the 2007 paper it is
metadata-only because the reference entry stops at ten names. Nor do all three
state the same thing — only PRO-219 says most annotated isoforms are never
translated. The step from printed names to one
line of work is this project's reading and no document states it, so the
chapter either says it in its own voice and owns it or writes nothing about
their independence. It is stated **once**, in `sec-sceptical-pole`, where its
consequence is drawn.

---

## The dependence rule this chapter obeys

A chapter 9 reviewer set it and this project adopted it: **in a field this
small, author overlap is near-constant, and a constant carries no information.**
Chapter 9's first draft declared non-independence 47 times without once stating
the claim and paid about 970 words for it.

So: **state the claim once, where its consequence is drawn, and carry a
dependence only where something follows from it.** `MATRIX.md` found 53 real
overlaps among 65 candidate pairs; it also lists in full the ones it judged
inconsequential, and that list is as useful as its findings. Twelve overlaps carry a consequence in this
chapter and each has its own home below. Each gets exactly one home:

| what follows | records | its one home | what the prose may say |
|---|---|---|---|
| the sceptical pole's three sources print overlapping bylines | PRO-158, 218, 219, 352, 385, 387, 388 | `sec-sceptical-pole` | the reference entries are citable (PRO-387, PRO-388); "one group restating a position" is the book's own voice. Only one name spans all three |
| a standard the paper calls independent is its own authors' work | PRO-218, 389 | `sec-sceptical-pole` | three shared names, no positions (note-only); the agreement is not corroboration without saying whose standard it is; the consensus-coding half is untouched |
| the long-read re-run is the same authors and the same method | PRO-005, 386, 397 | `sec-what-changes` | PRO-397 for the shared pipeline, PRO-386 for the names — **its last author plus one further co-author, not two**, per PRO-386's own note |
| a five-tool benchmark runs on its own group's libraries | PRO-178 to 182, 391, 392 | `sec-footprint-assignment` | that the libraries were generated in the group's earlier study, and that one compared tool is one they had **used**. **Not** that they wrote it, **not** the paper's recommendation, **not** its accuracy verdict — no record carries those |
| a long-read validation's truth set was made by four of its own authors | PRO-170, 393 | `sec-two-routes-agree` | "four of its own authors", naming nobody; PRO-170 and PRO-357 are not two readings of that material |
| a catalogue pools a dataset the chapter cites separately | PRO-184, 185, 394, 395 | `sec-unannotated-frames` | the pooling, and that the selection scores had **already been used** in that project — not that the catalogue derived them from it. The phase boundary must hold in both directions |
| two routes said to agree are not independent at the point of agreement | PRO-214, 215 | `sec-is-it-translated` | the bylines are in PRO-215's claim; "not independent" is the book's own voice, and the available words are "no shared authors" |
| one laboratory supplies both a positive tail result and the negative that bounds reporter work | PRO-262 to 264, 274 to 279 | `sec-tail-scaffold` | that both poles come from one group, which is a group bounding its own method. Not that one undercuts the other, and not that these reporters escape the caveat |
| the two interactome results most likely to be paired are one line of work | PRO-102, 103, 109 to 111, 113, 390 | `sec-interactome` | two names, both document-established; the judgement that this is one line of work revisiting itself is the book's own |
| two papers with no shared authors share a dataset | PRO-226, 253, 254 | `sec-tail-against-leader` | that the leader study's control rests on the tail study's own data — note-only, so a promotion request before it can be written |
| every protein-level consequence at the worked gene is one laboratory's | PRO-048 to 051, 288, 302, 304, 307, 308, 316, 317 | `sec-rps24-consequence` | stated once, at the two over-expression phenotypes, because two from one group would otherwise read as corroboration. The anchor is note-only on PRO-317 — a promotion request |
| two cell-line panels at that gene are one download analysed twice | PRO-044 to 047, 286, 287, 309, 399, 400 | `sec-rps24-cancer` | the shared accession is claim-level on both sides; "not two independent samplings" is the book's own step |

**Twelve kept dependences, twelve homes, no home used twice for the same
consequence.** The review summary ranked six as consequential; reading the
records added six more, four of them inside the worked case. **Five of the
twelve cannot be written as the plan wants until something is promoted**: the
shared dataset behind the leader study's control (PRO-226), the single-laboratory
anchor at the worked gene (note-only on PRO-317), the author positions behind
PRO-218 and PRO-389, the compared tool's name (PRO-392), and PRO-386's
co-author count, which needs a claim edit rather than a promotion. All five are
in *Promotion requests* below.

Everything else in `MATRIX.md` is route-only: the writer reads it and writes no
sentence about it.

**Two illegitimate overlaps were resolved by re-pointing, and that put two facts
into play.** PRO-158/PRO-385 and PRO-218/PRO-352 were each one line quoted
twice; one record of each pair now carries a disjoint span. So PRO-385 (those
authors' own concluding inference about the whole class) and PRO-218 (the
agreement with two reference sets) are now citable, and each must be attributed
to its authors rather than reported as a finding.

---

## Structure

Thirty-six sections. Four identifiers are load-bearing outside this chapter and
**must survive as the H2 parents of the material other chapters promise**:

| id | linked from | what must stay beneath it |
|---|---|---|
| `sec-what-changes` | `12-proteoforms-drugs.qmd:15`, `:209`; `13-accounting.qmd:81` | the mechanism-to-region partition (PRO-001 to PRO-003) |
| `sec-utr-only` | `13-accounting.qmd:61`, `:83` | the 32-against-4 stability figure (PRO-021) and the three-prime tail case |
| `sec-is-it-translated` | `13-accounting.qmd:110` | that a well-covered gene's alternative junctions are seen about as often (PRO-036, PRO-037) |
| `sec-rps24` | `12-proteoforms-drugs.qmd:621`; `99-glossary.qmd:109` | the whole worked case. **But PRO-058, which chapter 12's sentence actually rests on, sits in `sec-rps24-consequence`, not the parent's own body** — so either chapter 12's link is repointed at the subsection or the antibody sentence moves up. Flagged, not decided: it changes another chapter's text |

`sec-rps24-naming`, `sec-rps24-regulation`, `sec-rps24-consequence` and
`sec-rps24-cancer` are linked only from within chapter 11 and are kept anyway.
The other **28** identifiers are new, and a scripted intersection against the
163 already defined book-wide returns no collision.

All headings pass `scripts/check_headings`: no first person, no banned
vocabulary, no em dash, one Wh- opener against a cap of two, no first word
repeated more than twice. The 50-character rule is
**not** in `check_style.py` — the brief says it is, and it is not. It is
enforced by hand here instead.

Figures: `mechanism-by-region.svg` stays in `sec-what-changes`,
`translated-denominator.svg` in `sec-is-it-translated`,
`rps24-microexons.svg` in `sec-rps24`. All three have dark variants. **No new
figure is commissioned.** Many records carry a `figure_idea`; chapter 9 found a
figure idea that asked for the pooling its own record's note forbids, so any
later figure pass reads each idea against its own record's note first.

---

## Sections

Each entry: identifier, heading, what it argues, records, budget derived from
the records, and its trap. **The budget is derived from the STATE count**, where
STATE means the chapter writes its own sentence from the record, FOLD means the
record's content is a qualifier that belongs inside another named record's
sentence, and ROUTE-ONLY means the writer reads it and writes no sentence from
it. Every section's STATE/FOLD split was set by a whole read of that section's
records **and their notes**, which is where the denominators live.

### Block 1 — where the difference lands

**`sec-what-changes` — "Isoform differences land at the protein's ends"**
Argues: the differences between two annotated protein isoforms concentrate at
the two ends, and three further partitions over different material put disorder
and phosphorylation sites there too.
Records: PRO-001, 002, 003, 005, 358, 359, 360, 361, 383, 386, 397.
STATE 9 (001, 003, 005, 358, 359, 360, 361, 383, 397); FOLD 2 (002 is the 35,082
denominator for 001 and 003 and for PRO-004 in `sec-one-codon`; 386 is the
byline clause on the 005/397 sentence).
Budget **700**: 2 one-sentence, 5 sentence-plus-denominator, 2 short paragraph,
plus the folded denominator and byline clause (~45) and ~120 connective.
Trap: **the heading's old form claimed more than the records fund.** The region
half has three corroborations; the mechanism half is one group's single
analysis, and the chapter must say so in its own voice (LEAD 58). No sentence
may describe the comparison as every isoform against every other — it is one
alternative isoform against the APPRIS principal isoform in GENCODE v42 basic,
and **both facts sit at a line none of these records cites**, so neither may be
written at all until promoted. PRO-005 is not corroboration: its own cited line
calls the comparator "our" GENCODE analysis, PRO-397 anchors the shared
pipeline, PRO-386 the shared names. PRO-358 and PRO-359 are one paper's two
lines, not two corroborations, and PRO-359's four-fold is a count ratio the
authors attribute to length — only its 3' *density* result is an enrichment.
62.5 per cent of genes (PRO-360) may not be set against 35,082 isoform pairs,
and **LEAD 58 prints a Figure-3-legend denominator that PRO-360's note removed
from the claim**: treat that clause as dead.

**`sec-one-codon` — "Ragged codons and tandem acceptors"**
Argues: splicing can change exactly one residue, by two different mechanisms,
and how often it is regulated depends heavily on the design that asked.
Records: PRO-004, 374, 375, 376, 377, 378, 379, 380, 381, 382. STATE 10.
Budget **800**: 3 one-sentence, 6 sentence-plus-denominator-or-scope, 1 short
paragraph (378), plus ~120 connective, which has to carry a four-denominator
disambiguation that cannot be cut. Best-supported section in its block.
Trap: 17, 30, 5–6 and 20-plus per cent are four denominators, not one quantity
firming up over time. And a ragged codon **substitutes** one residue at constant
length while a tandem acceptor **inserts or deletes** a codon — they are not one
mechanism, and PRO-382's plant case is an insertion, so it is not protein-level
proof of the ragged codon. 73 per cent is not the figure for regulation: the
same paper gives 28 per cent in mouse and a reconciled 12 to 37 per cent, and
"strongly regulated" means a 25 **percentage-point** absolute move.

**`sec-alt-disorder` — "Alternative segments are predicted disordered"**
Argues: the sequence an alternative isoform adds or removes is predicted to be
less structured than constitutive sequence, and where it is tissue-specific it
is nonetheless conserved.
Records: PRO-129, 369, 370, 371, 372, 373. STATE 6.
Budget **440** — and this section supports less than its record count suggests:
2 one-sentence, 3 sentence-plus-denominator, 1 sentence-plus-four-figures, plus
~60 connective and ~25 for one author's-voice sentence about the conservation
gap. Three of six records are abstract-only, one is a preprint on an unusually
disordered protein class, and **every disorder figure in all six is a
prediction**.
Trap: never write that alternative sequence *is* disordered, or give a
percentage of residues as measured. PRO-369 and PRO-370 are one abstract line;
the denominator falls from 67 genes to 62 cases between two sentences of it and
the abstract does not say why. Do not merge cassette-exon segments with
frameshifted tails (PRO-372's note forbids it by name), and **nothing in the
file measures conservation of frameshifted tails** — that gap is an
author's-voice sentence naming the search, not a citation.

**`sec-frameshift-tails` — "An alternative tail and what it costs"**
Argues: a tail read out of a shifted frame is common, is mostly unannotated, is
translated, and is destabilising only for the proline-rich subset.
Records: PRO-362, 363, 364, 365, 366, 367, 368. STATE 7.
Budget **650**: 4 sentence-plus-denominator-or-threshold, 1
sentence-plus-comparator, 2 short paragraph, plus ~110 connective; add ~30 if
PRO-366's two line-end qualifiers are promoted.
Trap: **not a dispute between two laboratories** — PRO-362's note withdraws that
reading, the two measure different things, and `notes-ch11.md` still carries the
wrong version, so a writer who reads that file will reinstate it. At scale only
the 80 proline-raising loci were significantly shorter-lived, against all
expressed genes rather than against the 36 that lowered proline, and the
half-life readout cannot tell the two protein forms apart. 2,860 loci is where a
tail is *possible* under a stated threshold, in mouse. "Two thirds" fits none of
PRO-365's three figures. PRO-362 and PRO-363 are a neighbouring mechanism — an
alternative C-terminus of any origin — and the section says so rather than
absorbing them.

### Block 2 — differences that touch no amino acid

**`sec-utr-only` — "Differences that touch no amino acid"** *(H2; linked from
chapter 13 twice — the three-prime tail case and the 32-against-4 figure both
sit beneath it, so this must stay the parent of the whole block)*
Argues: an isoform pair can differ in no amino acid at all, and the leader case
is the sharper one because it changes which protein is made.
Records: PRO-010, 011, 012, 013, 404. STATE 3 (010, 013, 404); FOLD 2 (011 onto
PRO-404, because the mechanism belongs to the earlier reporter work; 012 onto
PRO-010 as the qualifier that makes it the thesis).
Budget **230**: 3 one-sentence groups (~110) plus ~120 framing.
Trap: PRO-010 to PRO-013 were read from an abstract and introduction only, so
**no method word anywhere in this section may come from them**.

**`sec-leader-sets-protein` — "Leader length sets which start codon is used"**
Argues: at three genes, altering the leader's length alone moved output between
two start codons and so between two proteins; at a fourth the downstream start
site deletes the annotated codon instead, which is the contrast and not an
instance.
Records: PRO-236 to 247. STATE 10; FOLD 2 (241 onto 240; 243 onto 237).
Budget **570**: 1 full worked case (236), 4 one-sentence additions each carrying
the one thing it adds that the first case does not, 4
sentence-plus-denominator, 2 short paragraphs for the limits (246, 247), plus
~110 connective. **The record count overstates this section by about a third**
and here is what collapses: four of the records are one paper's worked examples
at four genes running the same experiment, and they do not support four
paragraphs.
Trap: **PRO-240 is not an instance of this section's argument.** At complement
factor D the downstream start site *deletes* the annotated start codon, so the
ribosome skips nothing and the difference is not confined to untranslated
sequence; it is the contrast case, and the section's argument sentence must not
claim it. PRO-246 is the authors' own statement that a second structural model
predicts the same data and that which operates is unsettled — sliding is
attributed, never asserted. PRO-247 is the record where **the usual experimental
system destroys the effect**, so it comes with the worked cases and not as an
afterthought. Every one of these is transfected in-vitro-transcribed mRNA or a
reporter; nothing may be written as "shown in cells" without saying in what.

**`sec-start-codon-context` — "The measured strength of a start codon's context"**
Argues: the sequence around a start codon has been measured exhaustively, and
repairing a weak context often fails to stop downstream initiation.
Records: PRO-227 to 235. STATE 8; FOLD 1 (235 onto 234).
Budget **560**: 2 one-sentence, 4 sentence-plus-denominator, 2 short paragraph,
plus ~100 connective. Milder collapse than the section above but real: 227–229
are one paper's measurement, model and validation and read as one arc.
Trap: **PRO-228 has no denominator and no percentage exists.** The 21,579 figure
a writer will reach for is in LEAD 31, which is a lead, and this is the single
most likely note-and-lead violation in the chapter. PRO-230 to 232 are
reporters, not endogenous measurements and not even isoform-restricted ones:
every cassette carries both start codons. PRO-232's imaging result is offered by
its authors as support for an idea, not a demonstration, and the two genes
differ in kind. PRO-229's 93 per cent may not be set beside the leader-length
cases: its filters excluded transcripts with an annotated alternative 5'
isoform, which is exactly that situation.

### Block 3 — the leader against the tail

**`sec-leader-efficiency` — "Leader features track translation efficiency"**
Argues: in one cell type, features of the leader are associated with how
differently two start-site isoforms of a gene are translated, and every feature
found acts to repress.
Records: PRO-014, 015, 016, 221 to 226. STATE 8; FOLD 1 (016 onto 224, whose
57-per-cent training and 45-per-cent held-out pair is the honest form).
Budget **460**: 3 one-sentence, 2 sentence-plus-denominator, 3 short paragraph,
plus ~90 connective to establish what a start-site isoform pair holds constant
before any number means anything.
Trap: **nothing here measures protein and nothing manipulates a leader** — these
are polysome-gradient efficiency measurements and genome-wide associations in
one cell type with no perturbation, so the heading's old "how much protein the
leader sets" licensed a causal sentence the records do not fund. No cell-line
name appears in any claim in this block; "NIH 3T3" is note-only and unwritable,
as are the author names behind the human study. PRO-222's null rests on a
restricted set whose size is note-only, so the prose must not read as a
well-powered null — and PRO-249 found non-AUG upstream frames enriched among the
*well*-loaded isoforms, which is a different statement from no effect.

**`sec-tail-against-leader` — "One system where the tail outweighed the leader"**
Argues: in one human system the three-prime tail carried the stronger signal,
and the published argument about why the systems disagree is one side's.
Records: PRO-248, 249, 250, 251, 252, 253, 354. STATE 6; FOLD 1 (354).
Budget **420**: 1 one-sentence, 2 sentence-plus-denominator-or-scope, 3 short
paragraph, plus ~80 connective, most of it spent making clear that six of these
seven records are one paper.
Trap: **six of seven are one paper held under two document ids**, declared on
PRO-248 only and silent on 249, 250, 251, 252. So the hundred-fold reporter
range and the isoform-restricted reporter results are **one finding, not two**,
and must sit in one paragraph; stated separately they manufacture a
broader-sounding second result out of the abstract of the paper just cited. The
one thing PRO-354 adds is the word *selected* for the subset of leaders that
transferred between cell lines. PRO-250's mean-tail difference and PRO-251's two
failures — two pairs differing by about two kilobases each and giving
indistinguishable output — belong in the same breath. PRO-253's attribution to
quantification method is one side's argument and the prose must say whose;
PRO-259's extrapolation may not be reached for as the explanation.

**`sec-tail-genomewide` — "The tail choice does little genome-wide"**
Argues: measured across one mouse cell line, which tail a gene uses shifted
stability and translation only slightly, and the authors argue that this is not
a detection failure.
Records: PRO-020, 021, 022, 254, 255, 256, 257, 258, 259, 265. STATE 8; FOLD 2
(020 onto 254/255 — it is the abstract line summarising exactly what those two
report; 022 onto 259).
Budget **510** — 465 was the reader's figure before PRO-257 moved in here from
`sec-tail-against-leader`, and PRO-257 is a sentence plus its two comparisons at
~45: 2 sentence-plus-denominator, 1 sentence-plus-caveat, 3 short
paragraph, 1 scoped sentence for PRO-265, plus ~90 connective including the
shared-dataset pointer.
Trap: the 0.74 correlation appears **once**. PRO-254, PRO-258 and PRO-022 all
carry it, and a chapter citing two of them for it counts one measurement twice.
PRO-256's 15 per cent is PRO-254's 318 plus 215 over a different denominator
than PRO-255's 4,298 pairs — three denominators from one paper, and a writer who
divides across them will "correct" a figure that is right. PRO-021's 32 and 4
per cent are **coefficients out of a fit**, not a measured per-element effect,
and the claim's word is *implied*. PRO-259's premise is that less than 35 per
cent of tail sequence is *shared*, so most of the tail is in the variable part —
reading it as "only a small shared fraction matters" inverts it. **PRO-265 is
mouse and human T cells and cannot join the mouse-fibroblast series**: it gets
its own visibly scoped sentence or it moves.

### Block 4 — what the endogenous locus says

**`sec-tail-reporter` — "Reporters and endogenous loci disagree"**
Argues: at one gene, a tail that repressed a reporter did nothing once the
coding sequence sat beside it, and deleting it at the locus found nothing.
Records: PRO-024, 262, 263, 264, 402, 403. STATE 6.
Budget **390**: 3 one-sentence, 2 sentence-plus-denominator, 1 short paragraph,
plus ~90 connective framing the reporter-against-locus split.
Trap: the tail **did** repress in isolation; the finding is that the repression
vanished with the coding region present, and how often that happens is
explicitly unknown — so no sentence may read as a general verdict on reporters.
"Undercuts" is too strong for what the records give; they give **bounds**, and
PRO-402 is the authors' own limit on their own negative and must travel with
either null. The mouse lesion is 295 nucleotides against 1,048 and is
*analogous*, never "the same deletion". PRO-403 is available only as the p53
authors' account of an unopened paper, and is not a second independent
confirmation.

**`sec-tail-endogenous` — "Edits at the locus point both ways"**
Argues: where the tail has been changed at the endogenous locus the direction is
not consistent — at one gene the long-tailed transcript carries most of the
protein, at two others it yields less.
Records: PRO-023, 266, 270, 271, 272. STATE 5.
Budget **320**: 1 sentence-plus-three-half-lives, 2
sentence-plus-denominator, 2 one-sentence, plus ~45 connective. **Honest
shortfall: this is a three-gene section and should read as one.**
Trap: PRO-266 is a poly(A)-signal hexamer mutation, not a deletion and not an
over-expression, and the mutant also uses rarely-used sites downstream, so
"forcing the long tail" overstates it. PRO-023's two larger size classes are
statistically indistinguishable, so "the longest was the most stable" is wrong;
and PRO-023's reporter arm is note-only, so PTEN may not be staged as a
reporter-against-locus mismatch. PRO-272's phenocopy arm is a **gene
knockdown**, which removes the gene and not the tail.

**`sec-tail-stress` — "Stress shifts the tail choice in some systems"**
Argues: stress moves the tail choice by two routes and sometimes changes
protein output, and in most genes and most stresses tested it changed nothing.
Records: PRO-025, 026, 027, 260, 261, 267, 268, 269, 273. STATE 7; FOLD 2 (027
onto 025/026 as the consequence clause; 269 onto 267 as its denominator).
Budget **560**: 2 one-sentence, 3 sentence-plus-numbers, 1 short paragraph, 1
sentence-plus-limit for the animal result, plus ~100 connective, which this
section needs because it carries four stresses in three systems.
Trap: **the length dependence reverses inside the same study** — during the
arsenic exposure itself the far isoforms were the more stable in every bin and
no longer tracked extension length, so "long tails are less stable" is a
growing-cells-and-recovery result only. PRO-261 is the *same paper*, not a second
study, so it is not confirmation; misstating that is a factual error and ranks
above every byline question in this block. The stresses that did nothing are not
optional: ethanol and hydrogen peroxide (PRO-268), 11 of 14 genes (PRO-269),
three of five stressors with no genotype comparison reported (PRO-272, in the
neighbouring section). PRO-273's mutation is in the virus and removes the
lengthening globally, so it is not a host-isoform experiment.

**`sec-tail-scaffold` — "A tail can set a protein's location or partners"**
Argues: a tail can act on the protein rather than the message, setting where it
goes or which partners it acquires, and at one gene it changed neither and still
mattered.
Records: PRO-274 to 279. STATE 6.
Budget **445**: 1 short paragraph, 3 sentence-plus-detail, 2 one-sentence, plus
~80 connective and ~35 for the chapter's single owned non-independence sentence.
Trap: four genes, all chosen because their messages carry bindable tails, and
the share of genes that work this way is **not measured** — both facts note-only,
and the second is what blocks the generalisation. PRO-276's two arms run
opposite directions, so "the long tail is the functional one" is wrong.
**This is where the chapter's one laboratory-overlap sentence goes**, after both
poles are on the page: the sharpest negative on reporter-based tail work and the
strongest positive come from the same group, which is a group bounding its own
method and counts in its favour. What it may not say: that the negative
undercuts the positive (no record tests it, and the readouts differ), or that
these reporters escape the caveat (the one fact that would support it is
note-only). My brief said this link was declared nowhere; **it is declared in
seven places**, and the only real gap is PRO-278.

### Block 5 — does the protein exist

**`sec-is-it-translated` — "Deep proteomics detects alternative junctions"**
*(H2; chapter 13 links here for the well-covered-gene result, so PRO-036 and
PRO-037 must stay beneath it)*
Argues: two routes have asked whether an alternative isoform exists as protein,
and in the genes a deep proteome covers best its alternative junctions are
detected about as often as its constitutive ones.
Records: PRO-030 to 038, 214, 215, 216, 217. STATE 11; FOLD 2 (032 onto 031;
037 onto 036, because PRO-036 carries the abundance condition that PRO-037's
unconditioned version of the same equality lacks).
Budget **785**: 3 one-sentence, 6 sentence-plus-denominator-or-scope, 2 short
paragraph, plus ~130 connective including one author's-voice sentence owning
that the footprint route here is a single reanalysis.
Trap: **the chapter may not say the protein-level evidence arrived from two
independent directions.** PRO-215 is the record that removes it: the
deep-proteomics paper's own consistency statement cites one ribosome-profiling
study whose reference entry names two of its own authors. Write "no shared
authors", never "independent" — and even the no-shared-authors pairing is not
methodologically separate, because the footprint thresholds were calibrated on
genes selected for protein evidence (PRO-164, in `sec-footprint-assignment`;
this section points there rather than restating it). Take both depth figures
from one line: protein groups at about 80 per cent, never 79.2 per cent and
never "unique proteins". PRO-035's 20 per cent is of **junctions** and
PRO-036's 64 per cent of **events**; each keeps its own noun. PRO-214's 75 per
cent may sit beside none of them. "In human and mouse" never stands unqualified:
the human side is glia and glioma alone. And absence from a proteome licenses no
statement about stability anywhere in this section — PRO-038's two prediction
tools sort benign against deleterious, which is not the stability axis.

**`sec-two-routes-agree` — "Agreement between the two routes"**
Argues: where both routes were run on the same material, agreement has been
measured once.
Records: PRO-168, 170, 171, 393. STATE 3; FOLD 1 (393 onto 170).
Budget **445**, and **this is the chapter's clearest shortfall**: 1
sentence-plus-two-denominators, 1 sentence-plus-denominator-and-two-caveats, 1
short paragraph with the byline clause folded in, plus ~60 for an author's-voice
absence sentence, ~20 for a pointer and ~80 connective. Roughly a third of it is
caveat. The section's own premise has exactly one measurement, and it is a
preprint at medium confidence over a few dozen genes in one unnamed cell line of
six, using abundance rather than peptide calls.
Trap: print **0.58**, never 0.4 — 0.4 is a superseded revision's figure on a
line this record does not cite, and LEAD 23 still says 0.4. Do not call it
pooled over six lines; the paper does not say which line it belongs to.
PRO-170's peptide validation is **not external**: that paper's own statement of
who did what assigns the supply and the analysis of the validating data to four
sets of initials from its own byline, so PRO-170 and PRO-357 (in
`sec-rna-against-protein`) may not be offered as two readings of that material,
and the overlap is stated **here**, once. The absence — no study cross-tabulated
isoform-level translation calls against peptide identifications in the same
samples — is an assertion, and LEAD 50 scopes it hard: "not found by keyword
search in this corpus", never "does not exist".

**`sec-sceptical-pole` — "The sceptical case and whose it is"**
Argues: the position that most annotated alternative isoforms never reach
protein is held by three sources that print the same names, and what each of
them actually says is narrower than the position.
Records: PRO-158, 218, 219, 352, 353, 385, 387, 388, 389. STATE 6; FOLD 3 (387
and 388 onto the one-group sentence; 389 onto PRO-218's sentence).
Budget **515**: 3 one-sentence, 1 sentence-plus-attributed-qualifier, 1 short
paragraph covering PRO-158 and PRO-385 as one source's two statements, plus ~90
for the owned author's-voice sentence and ~80 connective.
Trap: **my own section description overstated it.** Only PRO-219 says most
annotated isoforms are never translated; PRO-158 and PRO-385 say something
adjacent, and PRO-352 and PRO-353 do not say it at all — they join through
authorship only. The reference entries are citable; "one group restating a
position across ten years" is this project's judgement and the book owns it in
its own voice or writes nothing. **Only Tress spans all three**: Valencia on the
2007 paper is metadata-only, because the entry stops at ten names. PRO-158 and
PRO-385 are one paper, one line, two statements — never two sources, and never
an opposite pole to PRO-352, words that were deleted from the record. PRO-352
carries the dominant-isoform finding **with** its denominator and PRO-218 only
the agreement; a writer meeting one of each pair alone will state the other's
finding without its scope, which is the defect that forced the re-point.
PRO-218's independence is "presented as wholly independent" — attributed, not
adopted — and the word *orthogonal* is note-only. PRO-353's premise is PRO-352's
conclusion, so the two may not support each other.

### Block 6 — assigning the evidence

**`sec-footprint-assignment` — "Assigning a footprint to one isoform"**
Argues: placing a ribosome footprint on one isoform rather than on a gene
requires an assumption about shared sequence, and the two methods in use make
opposite ones; the calls then move with the data quality and with the
annotation.
Records: PRO-161 to 167, 169, 172 to 183, 391, 392. STATE 18; FOLD 4 (162, 163,
181 each split between the assignment-rules passage and the funnel or the
quality paragraph; 392 onto 391, one disclosure in one place).
Budget **1,550**: 3 one-sentence, 7 sentence-plus-denominator, 8 records in 7
short-paragraph units, plus ~180 connective. **PRO-166 is budgeted as a single
two-sentence number sequence at ~95 words, not one sentence per step**: written
per-record it costs ~200 and reads as four unrelated proportions.
Trap: three look-alike proportions in PRO-176 have three denominators, and two
more sit next door in PRO-166 — and **PRO-176's first figure is the one matching
the headline another section states**, so a reader who picks the second gets a
number over a subset. Three annotation releases are in play and two of them may
not be named at all, because PRO-178 and PRO-182 state none. No tool-agreement
figure may be given without the data quality it was measured at, and PRO-180's
figures are **not** between-tool agreement: each is one tool's recapture of its
own earlier calls. The five-tool benchmark's disclosure goes here, once, in the
book's voice, scoped over PRO-178 to PRO-182 because every number on that
document is measured on those libraries. What it may not say: that the group
benchmarked its own software — they authored none of the five; the tool was one
they had *used*. And the paper's own recommendation is recorded nowhere, so
reaching for it would carry the source's words into the book with no record
behind it. My brief relayed that recommendation's content; **that is a promotion
request, not a sentence.**

**`sec-unannotated-frames` — "Frames the annotation does not hold"**
Argues: catalogues of reading frames outside the annotation have grown sharply,
and the protein-level evidence for them thins at every stage of inspection.
Records: PRO-184 to 193, 394, 395, 401. STATE 12; FOLD 1 (395 onto 394 as the
second clause of one disclosure sentence).
Budget **1,100**: 1 one-sentence, 6 sentence-plus-denominator including the
~90-word disclosure, 5 records in 4 short-paragraph units, plus ~150 connective.
Trap: **the phase boundary, and getting it wrong in either direction is a
defect.** The 7,264-frame set that PRO-186 to PRO-192 assess is the earlier
phase, which does not contain PRO-184's datasets — so the footprint-support
figure is not checking PRO-184's call set; but independence from PRO-184's
*footprints* is **open, not cleared**, and the reason it is open is second-hand
and may not appear in prose in any form. The enlarged catalogue is not the
smaller one plus additions: only 7,092 of 7,264 carried over, so no subtraction
runs across the two totals. 2.5, 24.6 and 88.7 per cent are two assays and three
denominators, the last running peptide-first. An FDR measured in the
immunopeptidomics arm does not transfer to the digest arm. And the shrinking
candidate list is **two chains, not one** — the file does not settle whether two
of its 37-frame counts are the same frames described twice, so the prose must
either state 37 once or distinguish them, and a human should resolve it.
PRO-193's decoy-bias warning is not an outside critique: both its authors are on
the consortium bylines, so the section is written so that reading is
unavailable.

### Block 7 — what a digest can reach

**`sec-digest-reach` — "The enzyme decides which junctions are visible"**
Argues: whether an alternative isoform can be seen in protein at all is set by
which enzyme was used, by which direction the splicing event runs, and by
whether any peptide is unique to that isoform.
Records: PRO-194 to 210, 384, 398. STATE 18; FOLD 1 (398, the annotation-release
scope on PRO-206 to PRO-208 — **it was routed to the next section and is moved
here, because stated there it qualifies nothing**).
Budget **1,600**: 5 one-sentence, 5 sentence-plus-denominator, 8 short
paragraph, ~35 for the folded qualifier, plus ~280 connective across four hinges
and ~60 for the author's-voice sentence LEAD 24 forces. **This section is
over-supplied, not short**: four look-alike figures cost roughly 250 words of
pure denominator bookkeeping to buy one point. The named cut, if one is wanted:
state PRO-205 and PRO-206 in full and compress PRO-194's 13 per cent and
PRO-210 into one comparative sentence — **1,480 words, and the bracket still
holds**.
Trap: **the question "how many isoforms have no distinguishing peptide" has no
answer here**, and my section gloss implied it does. Four figures bracket it at
four levels and the section is planned around the bracket. PRO-205's 73 per cent
is drawn from groups that observed peptides had *already* failed to separate, so
it is selected for undetectability and must never appear as the fraction of
annotated human isoforms lacking a distinguishing peptide. PRO-194 and PRO-205
both say 22 per cent and the two are unrelated — keep them out of one paragraph.
**Yeast does not travel**: PRO-194 to PRO-196 are yeast and unannotated frames,
and PRO-196 *bounds* PRO-038 rather than refuting it, so written without its
scope the chapter asserts and denies the same thing. Four separate sets of "six
enzymes" appear and only one is named, so no coverage figure may be stated
generically and PRO-197's 99 per cent of residues must never travel near a
junction or isoform figure. PRO-384 points the **other** way: its authors read
950 loci as more multi-isoform loci than had been documented, so using it to
show protein-level co-expression is rare inverts the source.

**`sec-search-database` — "Sample-specific search databases buy little"**
Argues: replacing the search database with one built from the sample's own
transcripts shifted the count rather than transforming it.
Records: PRO-211, 212, 213. STATE 3.
Budget **300**, and **this is a real shortfall against any section-sized
target**: 1 sentence-plus-scope, 1 short paragraph, 1 sentence-plus-mechanism,
plus ~90 connective. Nothing pads it honestly. Three promotions would take it to
~420 and are requested below; without the first, the section cannot distinguish
its two databases at all.
Trap: **one database is long-read and the other is not** — PRO-212's is the same
cells' short-read junction usage, and that fact lives only in its note, so no
sentence may cover both as sample-specific long-read databases. PRO-211 and
PRO-205 are one paper split across these two sections: do not introduce it
twice as two studies. PRO-213's stated mechanism is that the peptide's
mass-to-charge falls outside the instrument's scan range, **not** that 55
residues exceeds a length window — the three windows in the chapter are other
studies' rules. PRO-212's 28 per cent is the gain of all three databases
together over the reviewed-protein database alone, not of the custom database by
itself.

### Block 8 — does the isoform do something different

**`sec-interactome` — "Isoform pairs against paralogs and strangers"** *(H2)*
Argues: whether two isoforms of one gene look like two proteins or like two
versions of one depends entirely on whether the comparison is matched for how
much sequence actually differs.
Records: PRO-101 to 110, 112, 390. STATE 12.
Budget **605**: 9 one-sentence, 2 sentence-plus-scope-or-reason, 1 short
paragraph for the authors' own floor and four named limits, ~80 for the byline
sentence and its owned consequence, plus ~105 connective.
Trap: **the chapter must not pick a side.** Unmatched, isoform pairs are the
most alike of the comparisons made; matched for sequence difference, they
diverge about as much as duplicated genes and more in which DNA they bind. The
reason the unmatched ordering comes out that way is note-only, so the prose may
say the comparison was matched and not that the first result is an artefact.
**My brief overstated the byline fact**: only two names are citable, both
established on documents, and "the earlier paper's last author" and "several
authors" are note-only — those are promotion requests. The available sentence is
the two names plus the owned judgement that this is one line of work revisiting
its own earlier reading rather than an outside group correcting it. PRO-102's
proportion has no pair count in its source and PRO-111's fraction no isoform
count, and **LEAD 19's per-assay denominators may not supply either**. The 2016
paper is abstract-only, so no pair count may be printed from any route; PRO-104's
unit is a protein-to-isoform test, not an isoform pair. The whole assay panel was
exogenous expression — and that fact is note-only, so the chapter **cannot** say
these proteins were never measured where they normally act until it is promoted.

**`sec-negative-regulators` — "Negative regulators are a threshold, not a test"**
Argues: the 59 per cent of tested isoforms that lost one function while keeping
another were classified by an operational threshold, and those authors say they
have not shown them to outcompete anything.
Records: PRO-113, 114, 115. STATE 3.
Budget **250** — down from 320 once PRO-157 moves out, and the chapter should
plan for that rather than discover it: 1 sentence-plus-denominator (114, which
comes first because it supplies both the rule and the 174), 1 short paragraph
(113), 1 one-sentence (115), ~15 for a back-pointer, plus ~60 connective.
Trap: **never "dominant negatives" for this figure** — PRO-115 is those authors
stating they have not shown it, and PRO-114 shows the label was a threshold.
Worse, PRO-115's note records that those authors *propose* most will turn out to
be dominant negatives; that is note-only, and reporting it would reinstate the
exact reading PRO-115 exists to block. PRO-114's numeric thresholds and its
129-isoform count are note-only, and the 129 is the number *considered*, not the
number classified.

**`sec-functional-evidence` — "The standard decides how much differs"**
Argues: how widespread isoform divergence is has several answers, and each is a
different standard rather than a different estimate of one quantity.
Records: PRO-111, 136, 150 to 157. STATE 10.
Budget **695**: 4 sentence-plus-denominator, 2 short paragraph, 2 one-sentence,
PRO-111 and PRO-157 at ~105 together, ~80 for the scaffolding that names each
standard beside its figure, plus ~75 connective. **This figure assumes the
depletion standard is promoted**; without it the section loses its organising
sentence, supports about 590 words, and produces exactly the self-contradictory
paragraph the review predicted.
Trap: **the ladder is seven rungs, not five**, and a paragraph that names only
five drops citable ones. The content of the strictest standard — two isoforms
independently depleted, each depletion giving a phenotype — **lives only in a
note**, which is this block's most serious hole. PRO-136 counts evidence that
the protein *exists* and PRO-151 evidence that two isoforms do *different*
things; my own section gloss mis-described the first, and running them together
is what the note forbids. PRO-111's two-thirds and PRO-113's 91 per cent are not
one series: the second has a denominator and the first has none. PRO-154 prints
a percentage that does not match the denominator beside it, and the claim
already owns the recomputation as the book's arithmetic; a second, unflagged
case sits in PRO-150, whose 903 and 272 sum to 48 more than its printed 1,127 —
**that is a verify-or-amend request on the claim**. Even the random sample is
not random: it is 100 genes that already had a splicing paper. **PRO-158 is not
in this section and does not move here**, because it carries no figure — only a
qualitative standard — so a pointer to `sec-sceptical-pole` carries it, and that
pointer must bring the one-group caveat with it.

### Block 9 — mechanism and structure

**`sec-domain-loss` — "Domain loss as the mechanism under test"**
Argues: the rule that an isoform keeps an interaction only if it keeps the
domain that mediates it predicts about a third of observed losses, and its own
authors read the same test as a success.
Records: PRO-116 to 128, 147, 148, 149, 159. STATE 16; FOLD 1 (118, the
pair-level denominator, onto PRO-117's sentence).
Budget **1,125**: 3 one-sentence, 7 sentence-plus-denominator, 6 records in 5
short-paragraph units, plus ~150 connective and author's-voice sentences.
Trap: **PRO-119 and PRO-120 are one statistical test read two ways** and must be
cited together or the chapter overstates whichever it picks. But **PRO-126 is a
different paper and is not the other reading of that test** — opposite
conditionals, logically compatible — and my brief welded the two together; any
sentence that lets PRO-126 confirm PRO-119/120 is wrong on the logic as well as
the sourcing. PRO-126's "always" carries no counts and holds only where both
mediating domains could be inferred, for 152 of 936. Three counts have no
printed denominator, **and the denominator can be reconstructed from the claims
themselves** — no derived denominator may appear however it was obtained. Four
incompatible denominator families run through this section and may never form
one series. PRO-127, PRO-149 and PRO-148 are counterexamples and a different
mechanism, not illustrations: written as illustrations they invert the finding.
PRO-124's criterion and null model sit in a figure legend only, so no sentence
rests on either and PRO-123 and PRO-124 are not one series. **This section
cannot answer what a partial domain does** — that result is LEAD 19 and is in no
record.

**`sec-predicted-structures` — "A confidence score cannot stand alone"**
Argues: annotated alternative isoforms are modelled at about the confidence of
canonical ones, which is the opposite of the expected answer, and those authors
conclude the score cannot be the only criterion for deciding which isoform
matters.
Records: PRO-130 to 135, 137 to 141. STATE 10; FOLD 1 (134 onto 133, whose own
note says the numbers are there).
Budget **730**: 3 one-sentence, 4 sentence-plus-denominator, 3 short paragraph,
plus ~120 connective of which ~40 is the author's-voice sentence for the missing
benchmark.
Trap: **"useless for deciding function" is a wording the file withdrew** — the
line warns against the score as a *single* criterion and concludes that several
kinds of evidence must be combined, which is why the heading changed. PRO-134's
45 against 39 per cent is novel long-read against canonical, **not** annotated
alternative against canonical; the annotated-alternative result exists only
qualitatively and its number is in a figure. PRO-141 is a stated limitation, not
a case: the only named cases are VEGFB and ZNF268, and LEAD 20 describes a
*different* ZNF268 isoform at a nearby confidence value, one paragraph away.
PRO-132's and PRO-137's catalogues are two different catalogues of similar size
and nothing carries between them. **"No assessment against solved structures
exists at scale" is not a claim anywhere** — the nearest text is scoped to one
work — so it is an author's-voice sentence naming the search, and LEAD 18's
harder number for it is lead-only and is the most dangerous figure in this
block.

**`sec-isoform-localisation` — "Localisation differs across a selected panel"**
Argues: about half of the isoforms imaged, over a pre-selected gene set,
differed in where the protein sat, and in that collection too few localisation
signals were annotated for any association with them to be found.
Records: PRO-142 to 146. STATE 5.
Budget **335 — honest shortfall**: 3 sentence-length records, 2
sentence-plus-hedge, plus ~60 connective. There is no second study, no second
cell system, one named gene doing two jobs, and both negatives are "no
significant association in this dataset". If a plan budgets 500 here the extra
words can only come from note-only material or from leads that are not citable.
Trap: the positive is a property of the panel, and the selection clause lives in
PRO-143's own claim so it must sit **inside** the sentence, not after it. The
exact count is in a figure and 189 minus 60 is not a denominator. PRO-145 is a
failure of the annotation — so few signals were annotated that no association
could be found — not a demonstration that signals do not determine localisation,
and the association tested is with the nuclear import signal alone. PRO-146 is
"not significantly associated in this dataset", which is not independence.
**FOXP2 does two opposite jobs one line apart**: the mechanism in PRO-144 and
the named exception in PRO-145, and writing only the first makes the annotation
look predictive.

### Block 10 — how much protein, per isoform

**`sec-how-much-protein` — "One isoform's share of a gene's protein output"** *(H2)*
Argues: measured absolutely at one gene, one isoform's share of its gene's
protein output ranges very widely between tissues, and the cell-line value does
not transfer.
Records: PRO-341 to 344. STATE 4.
Budget **355**: 1 short paragraph for the six tissues and the denominator, 2
sentence-plus-values-or-units, 1 sentence-plus-denominator-caveat, plus ~25 for
the pointer to `sec-sceptical-pole` and ~60 connective.
Trap: **my brief carried two wrong figures and a missing tissue.** The results
figures are 54.7 to 60.6 per cent in bladder and 79.8 to 96.2 in colon; 55 to 61
and 80 to 96 are the abstract's rounding, which the record deliberately refused.
It is six tissues, not five, so "at least 93 in four, 55 to 61 in one" gives a
bimodal split the record does not support. The cell-line envelope of 95.8 to
99.0 is the book's own arithmetic over four separate lines. **The denominator is
itself tissue-dependent**: total output varies about five-fold, so a tissue where
this isoform is 93 per cent can hold far less of it than one where it is 60, and
the five-fold figure is this project's arithmetic and may not be attributed.
PRO-344's 94 per cent sits on 22 malignant cancers in the results and 25 in the
abstract; the honest sentence states the discrepancy as the finding.

**`sec-rna-against-protein` — "The two levels agree weakly per isoform"**
Argues: measured per isoform rather than per gene, transcript abundance and
protein abundance agree weakly, and part of that is the measurement and part is
arithmetic.
Records: PRO-345 to 351, 355, 356, 357, 396. STATE 10; FOLD 1 (355: its atlas
size belongs in PRO-356's sentence and **its two percentages must not be stated
from here at all** — they are PRO-396's).
Budget **700**: 5 one-sentence, 4 sentence-plus-denominator of which PRO-396 is
the most expensive in the block, 1 short paragraph, ~20 for the folded
scaffolding, plus ~110 connective. High because four of the eleven records exist
only to constrain how another is read, and a constraint costs a clause wherever
it lands.
Trap: **the method's prior builds in the proportionality it is testing** — the
transcript-to-protein conversion weight was given a prior mean of one, which
those authors call a theoretical assumption of perfect proportionality — so
0.067 is not a test of whether transcript predicts protein. The headline result
of that study rests on **no isoform-specific peptide**: of 38 peptides, 36 map
to both forms and two to the other one, none to the one reported as increased.
Two numbers that look comparable have incompatible denominators: about 80 per
cent of single-residue variants seen in protein (six cell lines, in
`sec-is-it-translated`) against 2.4 and 6.7 per cent here — and the latter rest
on **one tissue**, not the 29-tissue panel, with PRO-396 the citable record for
that scope and PRO-355 reaching for it and unable to cite it. Three bibkeys
cover two works here, so the prose must not read as three independent atlases
agreeing. And 7,271 and 7,107 are different quantities from one paper.

**`sec-protein-gap` — "Where this chapter leaves the protein question"**
Argues: what is now on firmer ground, and that the measurement the closing
question needs is not among the studies this chapter cites.
Records: **none.** Written from pointers plus the author's voice, with leads 59,
57, 8, 14, 58 routed to it.
Budget **260**, and this is not derived from claims because there are none: ~90
for three pointer sentences each naming its own scope, ~55 for one
author's-voice sentence, ~40 for the cross-reference to chapter 12, plus ~50
connective. There is no fourth paragraph available that is not either a lead
asserted as fact or a repeat of a section above.
Trap: **none of the three scope terms I proposed survives.** "The whole
literature" and "this book's corpus" are both out — LEAD 50 shows corpus-wide
grep silently misses tokens present in indexed documents and semantic search
failed on every call that session, and LEAD 59, where this absence lives, names
no search at all, so an author's-voice sentence has no search to name. The
defensible form is narrower: a claim-backed description of the chapter's own
evidence — the absolute quantification covers one gene, the per-isoform
correlation one brain region, the multi-tissue comparison more than 12,000 genes
rather than isoforms. That does the closing paragraph's work without asserting
anything the file cannot support. **A lead is not citable**, so the two legal
moves are that description or silence. And do not manufacture the missing record
by assembly: combining the one-gene multi-tissue quantification with the
many-gene atlases produces exactly the many-isoform many-tissue statement the
chapter has just said it does not have.

### Block 11 — the worked cases

One small gene carries the whole argument, and a second gene carries the part
the first cannot. **46 of these 66 records come from three sources** — two
single-laboratory clusters and one preprint — which is worth one sentence in the
book's voice in the parent section.

**`sec-rps24` — "RPS24: one codon at the end of a ribosomal protein"** *(H2;
linked from chapter 12 and the glossary)*
Argues: this gene carries three very short exons at its three-prime end, it is
the one ribosomal protein gene with tissue-specific splicing, and the sources on
it do not agree on the exons' lengths.
Records: PRO-040, 041, 281, 282, 286, 289, 290, 296, 297, 298, 299 (11).
STATE 6 (040, 289, 290, 296, 297, 299); FOLD 4 (041 into PRO-040 as a
position-in-the-gene clause only; 281 and 282 into one provenance sentence; 286
as the clause bounding the three-combinable-exons framing); ROUTE-ONLY 1 (298,
whose lengths PRO-299 already gives and whose note forbids attributing the 133
residues to one protein form). 6 + 4 + 1 = 11.
Budget **415**: 3 one-sentence, 2 sentence-plus-qualifier, 1 short paragraph for
PRO-290's denominator and its separate depth caveat, ~40 for provenance, ~25 for
PRO-286's clause bounding the three-combinable-exons framing, plus ~60
connective. (The reader budgeted 390 before I moved PRO-286 in from
`sec-rps24-cancer`.)
Trap: **the published text's first RPS24 sentence over-reaches and my brief
repeated it.** PRO-041's line gives whereabouts in the gene only — it says
nothing about position relative to the coding sequence and nothing about the
protein — so "they sit at the end of the coding sequence, so including them
changes the last few amino acids" must be recited to PRO-048 or PRO-285. Three
incompatible lengths for the middle exon are in play (18 base pairs, 19 or 22
nucleotides, 18 nucleotides), and the chapter states all three with their
sources or states one and says the schemes disagree. PRO-290's depth caveat
attaches to tissue specificity in the rest of the gene family, not to the count
of fourteen. And **the existing callout is now false**: PRO-281 and PRO-282
record journal versions of both sources as held — abstract-only, so the figures
still cannot be re-checked and every number is still a preprint's, but
"preprint-only in this corpus" has to go.

**`sec-rps24-naming` — "Conflicting names for the same molecules"**
Argues: four groups have named this gene's parts four ways, the published
reconciliation contradicts itself inside one paragraph, and the scheme meant to
unify the species excludes the exon that produces the difference in humans.
Records: PRO-052, 053, 054, 055, 285, 291, 292, 293, 294, 295. STATE 9; FOLD 1
(053 into PRO-052, carrying those authors' own "essentially").
Budget **520**: 4 one-sentence, 2 sentence-plus-scope, 3 collapsing into two
short paragraphs, plus ~100 for the own-voice refusal to tabulate, naming its
reasons and its search.
Trap: **the a-and-b swap is real and my brief's version of it is right** —
three readers derived it independently from the claims and all three agree —
**but the support is thinner than I said, and the ranking I gave is unsupported.**
No record and no lead ranks the reasons for refusing one table, so the chapter
asserts no "strongest" and simply lists the anchored ones. It is derivable only from PRO-291 plus
PRO-052, with PRO-296 corroborating the direction; PRO-296 carries **no letters
at all**, so "a marks the fewer-lysine form" is note-only and the prose must
present it as the book's derivation. The exon-count column is **mouse**, so
nothing licenses "the seven-exon human transcript". And the letters-to-counts
half rests on one preprint sentence from the very Supplementary Discussion
paragraph that PRO-292 impeaches — the chapter is citing a self-contradictory
paragraph for its mapping and should say so. **One further anchored reason**, assembled from five claims
and offered without a ranking: in human the one-lysine
difference is produced by the 3-base-pair exon and in mouse by the
18-nucleotide one, and the scheme that gives an isoform the same designation in
both species is the scheme that excludes the 3-base-pair exon. Different exons,
one designation. That step is the book's own. Do **not** present exon lengths
and residue differences as worked arithmetic: 18 nucleotides is six codons and
the source reports a one-lysine difference, and nothing explains it.
Finally, the refusal's currently published reason — that settling it would take
the annotated sequences — is contradicted by a lead that is database-only, so
that sentence is **deleted rather than re-cited**.

**`sec-rps24-regulation` — "Tissue proportions and what holds them"**
Argues: which combination a tissue uses differs by tissue and by tumour type,
the brain proportions match between mouse and human, and this gene's splicing
alone can sort single cells into their tissue compartment.
Records: PRO-042, 043, 056, 057, 063, 064, 065, 316, 317. STATE 8; FOLD 1 (042
as the opening clause of PRO-043's sentence, both being the same measure).
Budget **485**: 1 sentence-plus-measure, 3 sentence-plus-denominator, 4
collapsing into two short paragraphs, plus ~80 connective.
Trap: **"two independent lines of evidence say this is held in place" needs
checking and narrowing.** The selection reading is those authors' own hedged
suggestion, and 2.8 against 1.2 per cent differ by more than twofold, which
"nearly identical" hides — so give all four brain percentages or none, and the
comparison is this project's arithmetic. Every figure here has a different
species and material and none may be blurred into "across tissues". "The solid
organs" fights its own sentence, because heart is a solid organ and leads in the
same record. **PRO-316's sixty-three is the arithmetic complement of the five
taken forward**, not a count of unchanged events, so 63, 6 and 40 travel
together or not at all. And the second gene behind the cell-sorting result is
**named in no claim in either chapter** — it is note-only here and the chapter 8
record says only "two ubiquitously expressed genes" — so the published sentence
naming it must go; it is a clean promotion request, because the stored quotes on
both records already carry the name.

**`sec-rps24-consequence` — "Consequences under hypoxia and in the brain"**
Argues: the two protein ends are not equally durable and the difference appears
only under stress, both are translated, one form reports on disease in the
brain, and where the protein sits is an inference rather than a structure.
Records: PRO-048 to 051, 058 to 062, 283, 284, 300 to 309, 318 (22).
STATE 17 (the sixteen the reader classified, plus PRO-309, moved in here from
`sec-rps24-cancer` because its own file heading places it here); FOLD 5 (051
into PRO-302 — one suggestion, one laboratory, twice; 060 into PRO-283 for the
mouse-model arm and the antibody method but never the strength; 300 into
PRO-301; 305 into PRO-304; 318 into the position paragraph). 17 + 5 = 22.
Budget **1,015**: 3 one-sentence, 5 sentence-plus-scope-or-denominator, 3 short
paragraphs, 5 records collapsing into one paragraph on the position and its
provenance, ~70 for PRO-309, plus ~100 of own voice for the cluster statement
and the modification absence. (945 was the reader's figure before PRO-309 moved
in.)
Trap: **every protein-level result in this section is a construct, not a change
of splicing** — a chase on tagged constructs whose endogenous forms have never
been compared, stable over-expression at fixed ratios with splicing never
perturbed, tagged constructs in one line, an over-expression known only from an
abstract, and antibodies re-tested on tagged forms. So the published clause
"which makes the splice choice consequential and not merely correlated" is the
exact wording struck from PRO-050's claim. Across all 66 records only three
change splicing itself and none of those reads out protein; that gap is an
author's-voice sentence with the search named. **The entry-channel sentence must
go**: no structural sentence is available, the position rests on proximity
proteomics of an initiation factor, and PRO-062 may be stated only as those
authors' hedged suggestion and never as a mechanism for the carboxy-terminal
variants. Two parts of my brief's version of that are note-only rather than
claims. PRO-318 forbids asserting that the terminus is surface-exposed **and**
forbids asserting the opposite. Use PRO-283's strength for the brain result,
never "confirmed", never a cohort size — the per-disease counts are in figure
legends only. "Largely confined to microglia" is false of the body and must be
scoped to within brain. **The Uniacke cluster's one statement goes here**, where
the stability, viability, translation and position records sit together and
independence actually decides the reading.
**And the trap none of us saw until two readers split this block:** four records
here name an end only as "the long form" or "the short form", and **no claim in
this section resolves which end that is.** One source's long *transcript* yields
the shorter *protein* (PRO-048), so the two readings invert each other, and
PRO-049's "short form lost stability" against PRO-308's "long form protected"
comes out opposite depending on which you take. The records that pin an end to
an exon or a name — PRO-055, PRO-285, PRO-296 — are all in the sections above.
So the attractive sentence, *the same end that protects cells under hypoxia is
the one that rises in diseased brain*, **is not available in either direction**:
the strands appear to name opposite ends, but that is precisely the mapping the
project has decided not to assert. `sec-rps24-naming` must establish the labels
before this section is read, and LEAD 0 is routed here as well as there.

**`sec-rps24-cancer` — "A proposed readout of KRAS inhibition"**
Argues: the junctions' prevalence across cancer cell lines is stratified by
tissue and by assay, and blocking one oncogene shifts the balance, which those
authors propose as a readout.
Records: PRO-044, 045, 046, 047, 287, 288, 399, 400 (8). STATE 5 (044, 045,
046, 287, 288); FOLD 3 (047 into PRO-045 as the clause explaining why a size
assay was needed; 399 and 400 into one own-voice provenance clause). 5 + 3 = 8.
Budget **400**: 1 one-sentence, 4 sentence-plus-denominator, ~50 of own-voice
stratification, ~35 for the provenance clause, ~70 connective including the
cluster statement. (This is the reader's own figure for the case where PRO-309
reroutes, which it has.)
Trap: **no sentence may say the 18-base-pair form does not exist.** It is absent
across ten lung lines in one arm, present in one line of 135 in the same paper's
other arm, undetected across 51 breast lines, and a major product in prostate
tissue. The published "eight could be made, three were found" names neither the
arm nor the ten lines, which is the "correct figures on the wrong comparison
arm" defect. And the stratification is a weaker base than four arms suggests:
three of the four are one laboratory, and **the 135 lung lines and the 51 breast
lines are one public download analysed twice** — only the prostate work is a
second laboratory, and that is the same laboratory as the hypoxia records.
Thresholds attach where their lines attach them: a 2-per-cent floor on two
figures only, a 5-per-cent floor on the other paper, never merged into one
"threshold". The single-base-pair separation is an advantage those authors claim
for the method in discussion, not something the paper reports doing.

**`sec-cltc-microexon` — "CLTC: a microexon that truncates the protein"** *(H2)*
Argues: at a second gene, a 38-nucleotide penultimate exon breaks the frame and
replaces the last 41 residues with a distinct ten-residue tail, and that new
terminus was demonstrated on endogenous protein rather than predicted.
Records: PRO-310 to 315. STATE 5; FOLD 1 (312 into PRO-311, as why mass
spectrometry was the only route).
Budget **430**: 2 short paragraphs, 3 sentence-plus-scope-or-denominator, plus
~70 for the own-voice comparison with the first case.
Trap: **the comparison is this project's judgement and is defensible only in one
narrow scope** — identity of the alternative terminus on endogenous protein,
where the first case has nothing and this one has targeted mass spectrometry
against synthetic standards plus a measured negative. It is one paper,
unreplicated, with no name shared with either RPS24 cluster, and it is
**rodent-only** among the four species tested, with human muscle showing only
the skipped product — so it is not the human counterpart of the first case, and
the first case remains better evidenced for tissue distribution, regulation and
disease. The exon is 38 nucleotides, not one codon. The claim's wording reads as
though the exon is skipped by decay; the source says transcripts *including* it
escape the pathway. And PRO-314 forbids generalising to a rule that only a
non-multiple of three changes a terminus — the first gene's 18-nucleotide exon
is a multiple of three and changes the terminal residues.

**Sequencing and pointers inside this block** (one writer, so these are
ordering instructions rather than cross-writer pointers): `sec-rps24-naming`
cannot write the mapping without PRO-296, which is routed to the parent, so the
parent states the 1994 scheme once and naming cites it rather than restating it
in different words. The muscle-associated junction is named only in PRO-044's
claim, in `sec-rps24-cancer`, while the positive tissue result sits in
`sec-rps24-regulation` — without a pointer the two sections read as two
different exons. Five lines of three documents are each cited from two of these
sections and must never read as two statements.

**One outward link needs repointing.** Chapter 12 says reagents of this
selectivity can be made "in @sec-rps24", but that rests on PRO-058, which sits
in `sec-rps24-consequence`. Either repoint chapter 12's link to the subsection
or move the antibody sentence into the parent. **This is the one thing in the
plan that changes another chapter's text**, so it is flagged rather than
decided here.

---

## The total, derived last

| block | sections | records | STATE | budget |
|---|---|---|---|---|
| W1 | 4 | 34 | 32 | 2,590 |
| W2 | 3 | 26 | 21 | 1,360 |
| W3 | 3 | 26 | 23 | 1,390 |
| W4 | 4 | 26 | 24 | 1,715 |
| W5 | 3 | 26 | 20 | 1,745 |
| W6 | 2 | 35 | 30 | 2,650 |
| W7 | 2 | 22 | 21 | 1,900 |
| W8 | 3 | 25 | 25 | 1,550 |
| W9 | 3 | 33 | 31 | 2,190 |
| W10 | 3 | 15 | 14 | 1,315 |
| W11 | 6 | 66 | 50 | 3,265 |
| **total** | **36** | **334** | **290** | **21,670** |

**290 STATE, 43 FOLD, 1 ROUTE-ONLY**, verified per section by script. Almost no record is read and then unused: the
byline and provenance records nearly all earn a clause, because the dependence
rule puts each kept consequence into the prose once. **But this is the figure
least robust to who reads it.** The worked-case block was read twice by
independent readers, and the second read classed three records as route-only
that the first gave sentences to. So treat the route-only count as one reader's
judgement, not a property of the file.

**21,670 words is about 65 words per record.** The block rows above are the sums
of their sections' budgets and were recomputed from the section entries rather
than carried over: an earlier draft of this table had the last row 30 words
wrong and had not carried two of my own reroutes into the budgets they changed. The brief offered 34.7 to 69.9 (measured across all ten written chapters; the orchestrator's brief quoted the two tightest as the range) for
calibration. That figure is drawn from two of the book's ten finished chapters;
measured across all ten, words per record runs from 35.4 to 71.2 — chapter 7 at
35.4 and chapter 9 at 38.5 are the bottom of the range, chapter 1 at 71.2 and
chapter 6 at 67.6 the top. So 65 sits inside the book's actual range, near the
top, and **roughly double the figure the brief named**. At 21,590 this would be
the longest chapter in the book; chapter 1 is 19,088.

**What drives it, honestly.** Not padding — three things in the records.

1. **The notes require denominators inside the sentence**, and this chapter has
   an unusual density of look-alike proportions over incompatible denominators.
   Nine sections carry a trap whose whole content is "these figures look
   comparable and are not": three denominators on one line in
   `sec-footprint-assignment`, four denominator families in `sec-domain-loss`,
   four look-alike figures in `sec-digest-reach`, three in
   `sec-unannotated-frames`, four in `sec-one-codon`. One reader measured the
   cost of that bookkeeping in its own section at roughly 250 words to buy one
   point.
2. **Thirty-six sections carry about 3,400 words of connective tissue** between
   them. That is the price of the structure, and the structure is what keeps
   incompatible figures out of one another's paragraphs.
3. **Twelve sections need a sentence in the book's own voice** that no record
   can carry — four literature- or corpus-scoped absences, five project
   judgements about independence or about what a partition describes, and three
   derivations the book must own as its own arithmetic.

**What is honestly short, reported rather than padded.** Five sections support
materially less than a section-sized target: `sec-search-database` at 300,
`sec-tail-endogenous` at 320, `sec-isoform-localisation` at 335,
`sec-negative-regulators` at 250 and `sec-protein-gap` at 260. In each the
reader named what the extra words could only come from — note-only material, or
leads that are not citable — and declined. `sec-two-routes-agree` at 445 is the
sharpest case: its own premise has exactly one measurement, and about a third of
the section is caveat.

**Where a cut is available, it is named.** `sec-digest-reach` can go from 1,600
to 1,480 by stating two of its four look-alike figures in full and compressing
the other two into one comparative sentence; the bracket still holds. That is
the only compression any reader was willing to name without losing a finding —
**120 words out of 21,670.** If the author wants a materially shorter chapter,
the lever is not prose discipline but merging sections, because the connective
tissue and the denominator bookkeeping are what the length is made of. I have
not taken that lever, because the brief says size follows the material.

**21,670 carries about ten per cent of reader variance, and is a ceiling rather
than a recommendation.** The one block read twice came back at 3,230 from one
reader and about 2,995 from two others working from the same records, with the
largest single section at 945 against 800 and 16 STATE records against 12. So
the figure is good to about one significant figure in the thousands and no
further; I report it as four digits only because every component is four digits,
and a plan that rounded would hide which section the rounding came from.
 The readers' STATE test was "can
this be written from its record without breaking a note", not "does the chapter
need it". So the figure is the cost of *stating* 290 of 334 records, and the
author has a decision the plan should not make silently. Tagging each section
CORE — it carries one of the four argument clauses, or another chapter depends
on it — against SUPPORT:

| | sections | words |
|---|---|---|
| **CORE** | `sec-what-changes`, `sec-utr-only`, `sec-leader-sets-protein`, `sec-tail-genomewide`, `sec-tail-reporter`, `sec-is-it-translated`, `sec-two-routes-agree`, `sec-sceptical-pole`, `sec-digest-reach`, `sec-interactome`, `sec-functional-evidence`, `sec-how-much-protein`, `sec-rna-against-protein`, `sec-rps24`, `sec-rps24-naming`, `sec-rps24-consequence`, `sec-protein-gap` | **10,310** |
| **SUPPORT** | the other 19 | **11,360** |

So the chapter's argument sits in **10,310 words over 169 records, 61 per
record**, and the supporting sections cost **11,360 over 165, 69 per record**.
Neither half is near the brief's 34.7 to 69.9 (measured across all ten written chapters; the orchestrator's brief quoted the two tightest as the range), and the two halves cost almost the
same per record — 61 against 69 — so the length is not concentrated in the
supporting material and cutting the support would not bring the rest down to
the calibration. The decision is how much of the chapter to write, not how
tightly to write it.

**My own view, offered as a view.** The support sections I would cut first are
the two method chains, `sec-footprint-assignment` (1,550) and `sec-digest-reach`
(1,600), which together are 15 per cent of the chapter and are about what the
assays can reach rather than about isoforms. They are also the strongest support
the chapter has for clause 3 of its argument, which is the tension; `sec-digest-reach`
is CORE above for that reason and `sec-footprint-assignment` is not. Cutting
them to a third of their budget would cost the chapter its answer to *why* the
protein-level rate is low, and would leave clause 3 asserted rather than shown.
That is the trade, and it belongs to the author.

---

## The outline: heading levels and chapter order

The hierarchy is load-bearing, not decoration. `sec-utr-only` and
`sec-is-it-translated` are H2 parents whose H3 children hold the records other
chapters cite through the parent, so **flattening this outline breaks two
inbound links**.

- **H2** `sec-what-changes` — "Isoform differences land at the protein's ends"
  - H3 `sec-one-codon` — "Ragged codons and tandem acceptors"
  - H3 `sec-alt-disorder` — "Alternative segments are predicted disordered"
  - H3 `sec-frameshift-tails` — "An alternative tail and what it costs"
- **H2** `sec-utr-only` — "Differences that touch no amino acid"
  - H3 `sec-leader-sets-protein` — "Leader length sets which start codon is used"
  - H3 `sec-start-codon-context` — "The measured strength of a start codon's context"
  - H3 `sec-leader-efficiency` — "Leader features track translation efficiency"
  - H3 `sec-tail-against-leader` — "One system where the tail outweighed the leader"
  - H3 `sec-tail-genomewide` — "The tail choice does little genome-wide"
  - H3 `sec-tail-reporter` — "Reporters and endogenous loci disagree"
  - H3 `sec-tail-endogenous` — "Edits at the locus point both ways"
  - H3 `sec-tail-stress` — "Stress shifts the tail choice in some systems"
  - H3 `sec-tail-scaffold` — "A tail can set a protein's location or partners"
- **H2** `sec-is-it-translated` — "Deep proteomics detects alternative junctions"
  - H3 `sec-two-routes-agree` — "Agreement between the two routes"
  - H3 `sec-sceptical-pole` — "The sceptical case and whose it is"
  - H3 `sec-footprint-assignment` — "Assigning a footprint to one isoform"
  - H3 `sec-unannotated-frames` — "Frames the annotation does not hold"
  - H3 `sec-digest-reach` — "The enzyme decides which junctions are visible"
  - H3 `sec-search-database` — "Sample-specific search databases buy little"
- **H2** `sec-interactome` — "Isoform pairs against paralogs and strangers"
  - H3 `sec-negative-regulators` — "Negative regulators are a threshold, not a test"
  - H3 `sec-functional-evidence` — "The standard decides how much differs"
  - H3 `sec-domain-loss` — "Domain loss as the mechanism under test"
  - H3 `sec-predicted-structures` — "A confidence score cannot stand alone"
  - H3 `sec-isoform-localisation` — "Localisation differs across a selected panel"
- **H2** `sec-how-much-protein` — "One isoform's share of a gene's protein output"
  - H3 `sec-rna-against-protein` — "The two levels agree weakly per isoform"
- **H2** `sec-protein-gap` — "Where this chapter leaves the protein question"
- **H2** `sec-rps24` — "RPS24: one codon at the end of a ribosomal protein"
  - H3 `sec-rps24-naming` — "Conflicting names for the same molecules"
  - H3 `sec-rps24-regulation` — "Tissue proportions and what holds them"
  - H3 `sec-rps24-consequence` — "Consequences under hypoxia and in the brain"
  - H3 `sec-rps24-cancer` — "A proposed readout of KRAS inhibition"
- **H2** `sec-cltc-microexon` — "CLTC: a microexon that truncates the protein"

Checked as a whole against the real `check_style.check_headings`, on headings
extracted from **this file** rather than from a scratch copy: no failures. One
Wh- opener against a cap of two; no first word used more than twice; longest
heading exactly 50 characters and none over; no first person, banned vocabulary
or em dash. One heading carries digits — a gene symbol, which `STYLE.md` allows.

Nine headings changed from my first set. Five because a reader showed the
heading asserted more than its records fund, and a heading is a claim that gets
checked like any sentence:

- `sec-what-changes`: the mechanism half is one group's single analysis, so the
  heading now states the corroborated half.
- `sec-predicted-structures`: "do not decide function" is wording the record
  withdrew; the line warns against the score as a *single* criterion.
- `sec-isoform-localisation`: "no signal predicts it" is a failure of the
  annotation, not a result about signals.
- `sec-leader-efficiency`: nothing in that section measures protein.
- `sec-functional-evidence`: "Few genes have a study" is contradicted by its own
  record — a third have none, so most have one.

Two because they picked one side of a pair whose own trap says the two must
travel together (`sec-interactome`, `sec-domain-loss`); one because the records
moved (`sec-tail-endogenous`); and one because `STYLE.md` bans the comma-tail
form by example and the gate cannot see it (`sec-rps24-regulation`).

---

## Writers

Eleven writers. Every section sits in exactly one group, and each group was
chosen so that **both sides of a kept dependence, and both halves of any paper
split across sections, land with one writer** — because a writer sees only its
own file.

| writer | sections | records |
|---|---|---|
| W1 | `sec-what-changes`, `sec-one-codon`, `sec-alt-disorder`, `sec-frameshift-tails` | 34 |
| W2 | `sec-utr-only`, `sec-leader-sets-protein`, `sec-start-codon-context` | 26 |
| W3 | `sec-leader-efficiency`, `sec-tail-against-leader`, `sec-tail-genomewide` | 26 |
| W4 | `sec-tail-reporter`, `sec-tail-endogenous`, `sec-tail-stress`, `sec-tail-scaffold` | 26 |
| W5 | `sec-is-it-translated`, `sec-two-routes-agree`, `sec-sceptical-pole` | 26 |
| W6 | `sec-footprint-assignment`, `sec-unannotated-frames` | 35 |
| W7 | `sec-digest-reach`, `sec-search-database` | 22 |
| W8 | `sec-interactome`, `sec-negative-regulators`, `sec-functional-evidence` | 25 |
| W9 | `sec-domain-loss`, `sec-predicted-structures`, `sec-isoform-localisation` | 33 |
| W10 | `sec-how-much-protein`, `sec-rna-against-protein`, `sec-protein-gap` | 15 |
| W11 | the five `sec-rps24*` sections and `sec-cltc-microexon` | 66 |

Why these groupings and not others:

- **W1** holds PRO-005 with PRO-386 and PRO-397, and PRO-002's denominator with
  PRO-004 in the next section.
- **W3** holds all six records of one paper that is in this corpus under two
  document ids, plus both sides of a shared dataset between two papers with no
  shared authors.
- **W4** holds all three papers of one laboratory, so the single owned
  non-independence sentence has both poles in front of it. This is the grouping
  that chapter 9's defect 19 argues for: two writers each cutting their half of
  one overlap left it unwritten chapter-wide.
- **W5** holds all five sceptical-pole sources and all three byline records.
- **W6** holds both halves of the benchmark disclosure and both halves of the
  catalogue disclosure, including the phase boundary.
- **W8** holds the interactome and the standards ladder, so PRO-111 and PRO-157
  sit beside the records that give them their antecedents.
- **W11** holds the whole of the worked case rather than splitting it by topic,
  because two single-laboratory clusters and one label inversion run across all
  of its subsections.

**Cross-writer pointers that must be written, each checked to land:**

| from | to | what it carries |
|---|---|---|
| `sec-is-it-translated` | `sec-footprint-assignment` | PRO-164's calibration, which is why even the no-shared-authors pairing is not methodologically separate |
| `sec-functional-evidence` | `sec-sceptical-pole` | PRO-158's standard **and** the one-group caveat, which must travel with it |
| `sec-how-much-protein` | `sec-sceptical-pole` | PRO-352's generalisation, against which this is one case measured absolutely |
| `sec-rna-against-protein` | `sec-two-routes-agree` | that PRO-357's proteome is PRO-170's validating data; the overlap is stated at PRO-170 only |
| `sec-two-routes-agree` | `sec-is-it-translated` | PRO-215, stated once there |
| `sec-domain-loss` | `sec-predicted-structures` | PRO-141, which bounds PRO-128 and PRO-138 by name |
| `sec-search-database` | `sec-digest-reach` | that PRO-211 and PRO-205 are one paper, and that a tissue-derived database was already shown |
| `sec-frameshift-tails` | `sec-alt-disorder` | the shifted-frame disorder arc, which stays where its three-record chain is |

---

## What can be lifted from the current chapter

The current text is 2,669 words including its draft callout, measured per
section:

| section | words |
|---|---|
| `sec-what-changes` | 286 |
| `sec-utr-only` (intro) | 31 |
| "The five-prime leader" | 237 |
| "The three-prime tail" | 335 |
| `sec-is-it-translated` | 375 |
| callout "Why some variants never appear in protein" | 79 |
| `sec-rps24` | 249 |
| `sec-rps24-naming` | 162 |
| `sec-rps24-regulation` | 177 |
| `sec-rps24-consequence` | 172 |
| `sec-rps24-cancer` | 155 |
| callout "Both RPS24 sources need re-checking" | 73 |
| closing | 142 |
| draft callout | 85 |

**The stub predates the 2026-12-05 corrections pass, so the default is WRITE.**
Each candidate below was checked against the current claim and note, not against
the stub's own plausibility. Where a row says CUT, the text being cut is named
and its measured length given, so the writer can measure it rather than inherit
an estimate.

**The nineteen CUT spans below were measured by script** against the stub with
whitespace normalised; their total is **523 words**, not the 475 an earlier
draft of this table estimated. The LIFT rows' figures are **approximate** —
they are spans a writer will re-cut, so an exact count of the current wording
would be false precision; where I did measure one it is marked. No total is
given for the lift side, because the rows do not partition the chapter.

| stub text | words | verdict | why |
|---|---|---|---|
| opening bridge, through "…or the transcript yields no protein at all" | 73 *(measured)* | **LIFT** | framing, no citation; the three-answer frame still matches |
| "Across 35,082 pairs… 70 per cent… 9 per cent" | 60 | **LIFT, edit** | PRO-001, PRO-002 hold. Edit so it is not readable as every isoform against every other; the unit and release are on an uncited line |
| "Differences at the other end… 72 per cent… different routes." | 45 | **LIFT** | PRO-003 holds |
| the ragged-codon paragraph through "@sec-psi gives what that metric does measure." | 110 | **LIFT, edit, move** | PRO-004 holds; moves to `sec-one-codon`, away from the tandem-acceptor percentages |
| "Running the same comparison on a proteome predicted from long reads…" | **52** | **CUT** | reads as corroboration and is not; PRO-005's line says "our" analysis |
| "An isoform pair can differ in no amino acid whatsoever… enthusiasm suggests." | **31** | **CUT** | "the common case" has no record; the judgement must be earned below, not asserted here |
| the five-prime leader paragraph | 95 | **LIFT, move** | PRO-014 to 016 hold; moves to `sec-leader-efficiency`. Must not say "protein" |
| "Sequence features inside the leaders explained over half the variance…" | **20** | **CUT** | that is the training figure; PRO-224's held-out 45 per cent is the honest one, and the live chapter has already made this mistake |
| "One result undercuts the premise of this section…" | 90 | **LIFT, edit** | PRO-010 to 012 hold; attribute the sliding mechanism rather than asserting it |
| the VHL paragraph | 55 | **LIFT** | PRO-013 holds |
| "Measured genome-wide in one mouse cell line… 32 per cent… 4 per cent" | 85 | **LIFT, edit** | PRO-021 holds and chapter 13 cites it here. Add that the influence is *implied* from the range of tails |
| the PTEN paragraph | 90 | **LIFT, edit, move** | PRO-023, 024 hold; moves to `sec-tail-endogenous`. The two larger size classes are statistically indistinguishable |
| the arsenic paragraph | 120 | **LIFT, move** | PRO-025 to 027 hold; moves to `sec-tail-stress` |
| "The summary is therefore conditional, and rests on few systems…" | **38** | **CUT** | "few systems" is now false: six more systems are in the file |
| the ORQAS paragraph | 120 | **LIFT, edit** | PRO-030 to 032 hold; "in human and mouse" narrows to glia and glioma on the human side |
| "A routine proteomics run reads only a fraction… 17,717 protein groups… 80 per cent" | 75 | **LIFT** | PRO-033, 034 hold, both figures already from one line |
| "about 80 per cent of single-residue variants… only about 20 per cent of the junctions" | 40 | **LIFT, edit** | PRO-035 holds; add that the denominator counts skipped and included forms alike |
| "Restricted to genes expressed highly enough to be read end to end…" | **24** | **CUT** | "read end to end" describes a sequencing depth the line does not report |
| "In those well-covered genes… On that reading the low overall rate measures the assay" | 75 | **LIFT, edit** | PRO-036, 037 hold and chapter 13 cites this. **Cut the word "only"** from "harder to find only because it is scarcer" |
| callout "Why some variants never appear in protein" | **78** | **CUT** | gives one mechanism where PRO-038 gives two; PRO-196 forbids reading non-detection as instability |
| "The RPS24 gene contributes a protein… three very short exons of 3, 18 and 22 base pairs" | 70 | **LIFT, edit** | PRO-040 holds; the lengths disagree between three sources and the prose must say so |
| "They sit at the end of the coding sequence, so including or excluding them changes the last few amino acids…" | **26** | **CUT** | **PRO-041's line gives whereabouts in the gene only.** Recite to PRO-048 or PRO-285. Three readers found this independently and my own brief repeated it |
| "The exon of 22 base pairs carries a stop codon… a proline, a lysine and a glutamate" | 45 | **LIFT** | PRO-048 holds |
| "Lysine is a plausible place for this to matter… do not demonstrate either" | 40 | **LIFT, edit** | PRO-051 holds, but PRO-302 shows the proposal is four years older and from the same laboratory |
| "Where the protein sits gives a second reason… beside the channel through which messenger RNA enters the ribosome." | **23** | **CUT** | not a structural claim; PRO-304 replaces it, PRO-062 only as an attributed suggestion |
| the naming subsection, less the two rows below | 125 | **LIFT, edit** | PRO-052 to 055 hold; PRO-294, PRO-292 and PRO-291 supply the anchored reasons |
| "Part of the problem is not editorial, since the reference databases number this gene's exons differently…" | **23** | **CUT** | PRO-054 is **one** database and **some** exons, and its sharper half — one transcript numbered differently between species — is missing |
| "Settling it would take the annotated transcript and protein sequences rather than the papers." | **14** | **CUT** | the only thing that would settle it is database-only and uncitable, so this reason cannot be given |
| "and the third across blood and the solid organs" | **9** | **CUT** | heart is a solid organ and leads in the same record; the phrase fights its own sentence |
| "Two independent lines of evidence say this is held in place." | **11** | **CUT** | "independent" unchecked, and 2.8 against 1.2 per cent differ by over twofold, which "nearly identical" hides |
| "the two genes behind that result are RPS24 and ATP5F1C" | **10** | **CUT** | the second gene is named in no claim in **either** chapter; a clean promotion request, since both stored quotes carry it |
| "One of the three forms is largely confined to microglia and rises with age…" | **23** | **CUT** | false of the body — that form leads in blood and several organs — so the scope is *within brain* |
| "The increase was confirmed at the protein level in human post-mortem brain from Alzheimer's, Parkinson's and Huntington's disease" | **27** | **CUT** | PRO-060 is the abstract's stronger version; PRO-283 is the qualified results line and PRO-284 says one denominator cannot be settled |
| "which makes the splice choice consequential and not merely correlated" | **10** | **CUT** | the exact clause struck from PRO-050's claim: it is over-expression with splicing never perturbed |
| "Most of the arithmetically possible combinations are never built. Eight could be made…; three were found" | **21** | **CUT** | the eight-and-three count is the ten-line fragment arm, not the 135 lines beside it |
| the KRAS paragraph and the fragment-analysis sentence | 70 | **LIFT, edit** | PRO-046 holds; PRO-047 is a capability those authors claim, not something the paper reports doing |
| "mutations in it are linked to Diamond-Blackfan anaemia" | 15 | **LIFT, edit** | PRO-061 holds as that paper's introduction on two references, not as a result |
| callout "Both RPS24 sources need re-checking" | **72** | **CUT** | says the neurodegeneration work is preprint-only; journal versions of **both** are held, abstract-only |
| closing section | 142 | **LIFT in part** | the firmer-ground paragraph survives with PRO-036's condition restored; the closing complaint is now partly measured and partly answered in chapter 12, so it points rather than asks |
| draft callout | **11** | **CUT** | no longer a first draft unreviewed by a second reader |

**Per section: what the writer writes from scratch and what it inherits.**

| section | from the stub | verdict |
|---|---|---|
| `sec-what-changes` | 215 words of the partition | **LIFT with edits** |
| `sec-one-codon` | 110 (the ragged-codon paragraph) | **LIFT with edits**, rest WRITE |
| `sec-alt-disorder`, `sec-frameshift-tails` | nothing | **WRITE** |
| `sec-utr-only`, `sec-leader-sets-protein` | 145 | **LIFT with edits** |
| `sec-start-codon-context` | nothing | **WRITE** |
| `sec-leader-efficiency` | 95 | **LIFT with edits** |
| `sec-tail-genomewide` | 85 | **LIFT with edits** |
| `sec-tail-endogenous` | 90 (PTEN) | **LIFT with edits** |
| `sec-tail-stress` | 120 (arsenic) | **LIFT** |
| `sec-tail-against-leader`, `sec-tail-reporter`, `sec-tail-scaffold` | nothing | **WRITE** |
| `sec-is-it-translated` | 310 | **LIFT with edits** |
| `sec-two-routes-agree`, `sec-sceptical-pole` | nothing | **WRITE** |
| `sec-footprint-assignment`, `sec-unannotated-frames`, `sec-digest-reach`, `sec-search-database` | nothing | **WRITE** |
| all six of block 8 and block 9 | nothing | **WRITE** |
| `sec-how-much-protein`, `sec-rna-against-protein` | nothing | **WRITE** |
| `sec-rps24` | 70 | **LIFT with edits** |
| `sec-rps24-naming` | 125 | **LIFT with edits** |
| `sec-rps24-regulation` | 145 | **LIFT with edits** |
| `sec-rps24-consequence` | 85 | **LIFT with edits** |
| `sec-rps24-cancer` | 85 | **LIFT with edits** |
| `sec-cltc-microexon` | nothing | **WRITE** |
| `sec-protein-gap` | 142 | **LIFT in part** |

**Twenty-one of the thirty-six sections are written from nothing**, counted off
the table above. Four of the chapter's eleven blocks — 6, 7, 8 and 9, the
assignment, digest, divergence and structure material — have no stub text at
all.

**What is measured and what is not.** Of the stub's 2,669 words, **523 are
named cuts, each measured**. The rest lifts, most of it with edits. I give no
breakdown of the lift side, because the rows above overlap and re-cutting them
is the writer's job. What matters for the brief's rule is the cut side, and
**every CUT row names its sentence and gives its measured length**, so no
section is budgeted against text that does not exist.


---

## Promotion requests

A note holds one of three things and only one is promotable (`SCHEMA.md`). These
are the kind-1 missing facts that a section cannot write around. **Highest value
first; the first four each block a sentence the plan asks for.**

1. **The depletion standard** behind PRO-150 and PRO-151 — two isoforms
   independently depleted, each depletion producing a phenotype. Note-only.
   Without it `sec-functional-evidence` has no organising sentence and the
   standards paragraph cannot be written as specified.
2. **The comparison unit and annotation release** behind PRO-001 to PRO-005 —
   one alternative isoform against the APPRIS principal isoform, GENCODE v42
   basic. Both sit on a line no record cites, so `sec-what-changes` currently
   cannot say what was compared, which is the most important fact in it.
3. **Exogenous expression and the assay systems** behind the transcription-factor
   survey. Note-only across eleven records. Without it the chapter cannot say
   these proteins were never measured where they normally act.
4. **PRO-212's short-read origin.** Note-only. Without it
   `sec-search-database` cannot distinguish its two databases at all.
5. **PRO-356's lack of isoform resolution** — the load-bearing premise of the
   closing section, note-only on an abstract-only preprint record, and
   promotable from the journal version the corpus holds whole.
6. **The second gene behind the cell-sorting result**, whose name the stored
   quotes on PRO-063 and PRO-064 already carry, so amending those two claim
   sentences licenses it. A published sentence in chapter 11 names it today
   with no claim behind it in either chapter.
7. **PRO-217's tissue scope.** Note-only, and it is the only tissue scope that
   record has.
8. **The five a kept dependence needs before its sentence is available.** The
   shared dataset behind the leader study's control (note-only on PRO-226, and
   the one relation in the chapter that is a shared *dataset* between papers
   with no shared authors); the single-laboratory anchor at the worked gene
   (note-only on PRO-317, and without it the hypoxia evidence cannot be
   described as to independence at all); the author positions behind PRO-218
   and PRO-389, without which the prose gets three shared names and no
   positions; the compared tool's name on PRO-392, which is the only link to
   the arm that names it; and PRO-386's co-author count, which is a claim edit
   rather than a promotion.
9. **PRO-173's denominator**, PRO-183's two scope facts, **PRO-366's two
   line-end qualifiers**, **PRO-229's three filters**, PRO-241's limit on the
   intracellular form, PRO-274's reporter construction, PRO-204's cell line,
   PRO-171's provenance of the protein abundances, PRO-170's mismatched brain
   sub-regions, PRO-216's denominator, and the author positions behind PRO-218
   and PRO-389.
10. **Two verify-or-amend requests on claims, not promotions.** PRO-386's claim
   says the group shares "its last author, and two further co-authors" while its
   own note says the documents bear **one** — the claim needs editing, not
   working around. PRO-150's claim prints 1,127 studies "comprising" 903 and
   272, which sum to 1,175. PRO-374's claim says these acceptors are "used
   alternatively" where the note says the abstract's word is *functional*, so
   the prose can use neither.
11. **One figure caption is wrong in the records.** PRO-383's `figure_idea` asks
    for "the half of the events that leave a protein", which flips the
    percentages in exactly the way its own note forbids. Chapter 9 found the
    same defect; any figure pass must read each idea against its own note.

**Seven absences that no promotion can produce**, because no line anchors a
negative about the whole literature. Each is either written in the book's own voice with
the search named, or not written: no study partitions isoform differences three
ways over a current release; no second-laboratory repeat of the chapter's
mechanism-to-region partition; no per-isoform protein quantification across many
tissues; no measurement of a modification at this gene's alternative terminus;
no paper ties its own exon labels to a database transcript; no study
cross-tabulates isoform-level translation calls against peptide identifications
in the same samples; no assessment of predicted alternative-isoform structures
against solved ones at scale. **LEAD 50 scopes every one of them**: corpus-wide
grep in this project silently misses tokens present in documents it covers, and
semantic search failed on every call in that pass. So the form is "not found by
the searches this project ran", never "does not exist" — and the narrower
within-document greps behind the exon-label absence are the one case where the
search is strong enough to name confidently.

---

## What I judged wrong in the review or in my own brief

Listed because the next planner should not inherit it.

**In my brief to the writers, corrected by the readers:**

- I gave `sec-how-much-protein` the figures 55 to 61 per cent and five tissues.
  The records deliberately keep the results-line figures, 54.7 to 60.6 in
  bladder and 79.8 to 96.2 in colon, and it is six tissues. 55 to 61 is the
  abstract's rounding, which the record refused.
- I called a cell-line range "the same assay in cell lines gives 95.8 to 99.0".
  That envelope is the book's own arithmetic over four separate lines.
- I said the laboratory link between one group's positive tail result and its
  own methodological negative was "declared nowhere". It is declared in seven
  places; the only gap is one record.
- I welded two findings together in `sec-domain-loss`, treating "complete domain
  loss always kills the interaction" as the other reading of the statistical
  test that predicts a third of losses. They are different papers and opposite
  conditionals, logically compatible, and any sentence that lets one confirm the
  other is wrong on the logic as well as the sourcing.
- I said four of the five standards in the divergence ladder were in one
  section. The reader found seven rungs, not five, and four of them in that
  section.
- I described a benchmark's own recommendation and its accuracy verdict. **No
  record carries either**; relaying them would have carried the paper's words
  into the book with nothing behind them.
- I said one compared tool was the benchmarking group's "own tool". It is a tool
  they had *used*; they authored none of the five, and both statements are true
  together.
- I said a catalogue "takes its metric from" another project. The claim says the
  scores were not devised for it and had already been used there — prior use,
  not derivation.
- I said a shared byline included "the earlier paper's last author" and
  "several authors". Only two names are citable; the rest, including the
  last-author position, is note-only.
- **Eleven records moved** after the readers checked them: PRO-023, 111, 157,
  257, 267, 268, 269, 272, 286, 309 and 398. Four were wrong by their own file
  headings; the rest split a paper or a dependence across two writers.
- Four section glosses licensed false sentences: `sec-what-changes` on the
  mechanism half, `sec-utr-only` on a gene where the start codon is deleted
  rather than skipped, `sec-functional-evidence` on a record that counts
  existence rather than distinct function, and `sec-digest-reach` on a question
  the records bracket but cannot answer.

**In the review documents:**

- **`SUMMARY.md`'s "no claim figure is wrong" is established for 316 records,
  not 334.** The seven block reviews covered PRO-001 to PRO-386; PRO-387 to
  PRO-404 were written afterwards by the matrix corrections pass and the
  promotion pass and have never been block-reviewed. The claim is almost
  certainly still true — those eighteen were built from dumped lines — but it is
  not the same statement.
- **`notes-ch11.md` carries three superseded readings** that a writer reading it
  instead of the records will reinstate: the atlas variant denominator described
  as a span of many tissues when it is one tissue, the frameshifted-tail result
  framed as a dispute between two laboratories when that reading was withdrawn,
  and one record used as a second sceptical voice when it is the same paper as
  the first. The records say so from their own side; that file is not editable
  from a claims block, so it needs retiring or amending.
- **`MATRIX.md` has one wrong line**, corrected inside PRO-389's note: it lists
  a reference entry as carrying a full eight-name author list where that entry
  stops at the sixth name.
- **Three leads carry wrong record ids.** LEAD 40's two leader records are
  PRO-244 and PRO-245, not PRO-243 and PRO-244; LEAD 40 and LEAD 38 both name
  PRO-278 where the influenza record is PRO-273; LEAD 41's figures are in
  PRO-267 and PRO-269, and the records it bears on are PRO-266 to PRO-269.
- **LEAD 23 states a correlation of 0.4 where the record states 0.58** — 0.4 is
  a superseded preprint revision's figure, on a line no record cites.
- **LEAD 62 is wrong twice**: it says one paper was read as a bioRxiv abstract
  only, when five records read its journal full text and the sixth has been
  re-anchored onto the same document. **LEAD 6 is superseded** by the record
  that became the primary for the attribution it reports at second hand.
  **LEAD 63 and LEAD 15 both say of themselves that they are closed**, and
  LEAD 63's stated reason is now wrong, because it frames two records as
  reaching opposite conclusions — the framing deleted from one of them.
  **LEAD 49 is wrong on its premise**: it attributes to a line a reference mark
  that two records record as absent. **LEAD 2 is superseded**, its content now
  being a claim in more detail. **LEAD 4 says two documents were not read; both
  were**, and nine records rest on them.
- **LEAD 1 is stale on both halves**: journal versions of both sources are held.
  **LEAD 8 is now false**: it says the chapter's only isoform-specific stability
  result is one gene's hypoxia work, and three frameshift records are also
  isoform- or frame-resolved stability results. **LEAD 58 prints a
  figure-legend denominator that its record's note removed from the claim.**
  **LEAD 4 says two documents were not read; both were.** LEAD 26 says of itself
  that none of it should be read as current, and three of its statements are now
  false.

**In the brief's own instructions:**

- **The 50-character heading limit is not in `check_style.py`.** The brief says
  the gate enforces it; it does not. I enforced it by hand and every heading
  passes, but a planner trusting the brief would have believed a check was
  running that is not.
- **"About 34.7 to 69.9 (measured across all ten written chapters; the orchestrator's brief quoted the two tightest as the range) words per record" is two chapters, not the book.** Across
  all ten finished chapters the figure runs 35.4 to 71.2. Offered as
  calibration, it reads as a target, and it is the bottom of the range.

---

## Checks run

- **`by_id` holds all 334 ids exactly once.** Enumerated by loading the YAML.
  Printed: 334 records in the file, 334 ids in `by_id`, every id exactly once,
  both set differences empty, no duplicate assignment.
- **The brief's warning about grep did not hold, and I checked rather than
  assuming it.** The brief says "a plain grep finds fewer ids than this file
  holds". Three patterns each found 334 — anchored `^- id: PRO-N`, unanchored
  `id: PRO-N`, and unique `PRO-N` tokens — and the set of unique tokens equals
  the set of records exactly, in both directions. A naive grep does over-count
  badly if it counts occurrences rather than unique values, 1,617 against 334,
  because notes cross-reference ids. I loaded the YAML anyway, which is the
  right practice whether or not the warning holds.
- **36 sections, each in exactly one writer group**, 11 groups. 35 sections
  appear in `by_id`; `sec-protein-gap` has no records by design and appears only
  in `groups`.
- **65 of 66 leads routed, 1 dropped** with a reason in `leads_dropped`, nothing
  unaccounted for. `LEAD 50` is in `_all` because every reader called it
  load-bearing: it is what scopes every absence in the chapter.
- **`python3 scripts/writer_input.py 11-transcript-to-protein
  research/drafts/ch11/routes.json <scratch>` exits 0**, writes exactly 11
  files, one per writer, and reports "334 records in
  11-transcript-to-protein.yml, 334 routed, 66 leads held, 1 dropped". Record
  counts per writer: 34, 26, 26, 26, 26, 35, 22, 25, 33, 15, 66.
- **`grep -rn "@sec-" chapters/`** run for every identifier this chapter defines
  and every identifier it points at. The four load-bearing ids are referenced
  from chapters 12, 13 and the glossary and all survive; the four `sec-rps24-*`
  subsection ids are referenced only from within chapter 11 and are kept anyway.
  All seven outward pointers resolve, to chapters 1, 2, 8, 10 and 12. None of
  the 32 new identifiers collides with the 163 already defined book-wide.
- **Headings run through the real `check_style.check_headings`** on a scratch
  file: no failures. 36 section headings plus the title, longest exactly 50
  characters, none over.

---

## Two things this plan does not do

**It does not run the overlap gate.** `check_overlap.py` compares chapter prose
against all stored audit quotes and must be run and seen to pass before the
chapter is committed. Chapter 9's defect 9 is the reason: a writer's own
shingling check passed against the review files while the document that would
have caught it had been added by a later research pass.

**It does not draw a figure, and one existing figure needs a check it has not
had.** Two readers flagged that the RPS24 figure's caption promises the protein
terminus each documented exon combination produces — which is the combined
mapping `sec-rps24-naming` refuses to assert, and which LEAD 0 and PRO-294
forbid. So the figure may publish what the prose declines. It must be redrawn
per paper or per species, in each paper's own labels, or re-captioned, before
the chapter ships. The other two figures stay as they are. Many records carry a `figure_idea` and none is
commissioned here — one of them, PRO-383's, asks for the arithmetic flip its own
record's note forbids, which is the same defect chapter 9 found in a record
created by the pass meant to enforce the bar.
