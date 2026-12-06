# Chapter 10 section plan

Routing is `research/drafts/ch10/routes.json`, which routes all 366 records of
`research/10-variants-qtl.yml` by id. The chapter's current text is
`chapters/10-variants-qtl.qmd`, a 2,010-word first-draft stub whose seven
section bodies measure 1,857 words.

**What is authoritative, and what this plan is.** The records and the documents
are the evidence. This plan is one agent's reading of them, and so is every
`Argues` and `Trap` line below. Where a record's own `note:` and a line here
disagree, the note wins; `research/AGENT-BRIEFS.md` records four dispatches on
2026-12-05 that asserted what the records did not support, and in each case the
agent that checked was right. The last planner's errors are listed in
`research/drafts/ch09/PLAN2-DEFECTS.md` and three of them are self-contradiction
inside one entry. So: **a `Trap` was written from a record's own limits.**
No `Argues` line below computes anything.

**CORRECTED 2026-12-05, by the writers working from this plan.** The sentence
that stood here said a Trap is the line to trust, and that every figure in an
`Argues` or a `Trap` appears in a claim, checked by script. **The script's
haystack included the note text** (see the verification section at the end of
this plan), so **a note-only fact passed that check and was certified as
claim-backed.** That is how the leaks below got in.

Four writers reported **69 statements in this plan's `Argues` and `Trap`
paragraphs that appear in no claim**, and two of them were also wrong: one puts
a record on a paper that is not its bibkey, and one counts a byline overlap at
twelve where its lead lists eleven.

**So: where this plan and a record's claim disagree, the claim wins, and a Trap
stating a fact no claim carries must not be written.** The Traps remain
load-bearing and are not to be deleted: every writer also cited one for
something it correctly forbade. What changed is who is trusted when they
conflict.

**Nothing in `research/reviews/ch10/` may be copied into prose.** Those files
quote the sources. Every line below was written from the claim records and the
records' notes.

**No sentence in this plan is prose to lift.** `scripts/check_style.py` bans em
dashes in chapter text and this plan uses them throughout, which is the quickest
way to tell the two apart. A writer takes the routing, the budget and the limits
from here, and the sentences from the records.

---

## The chapter's argument as the records support it

A genome-wide association study names a place in the genome, not a mechanism.
The standard mechanism offered is a change in how much of a gene is made, and
the records measure how often that works: a gene set nominated as causal on
non-expression grounds was matched to an expression QTL for the same trait in a
small minority of cases, and the authors who ran that audit report the result as
not clearly better than chance. The eQTLs were there; they were not the same
signal.

**Four things follow, and the fourth is the chapter's own.**

**One. Every fraction in this subject is a property of its estimand.** The audit
counts nominated genes; the atlas counts trait associations; a heritability
partition counts variance under an annotation rule; a mediation estimator counts
something different again, and its own authors say so. The chapter's standing
rule is that these never go in one series. `sec-coloc-gap`,
`sec-coloc-estimand`, `sec-how-much` and `sec-mediation-limits` carry it, and
`sec-mediation-limits` holds the record that licenses the distinction instead of
the writer asserting it.

**Two. Splicing and isoform phenotypes find variants expression misses, and the
size of the gain is set by the phenotype definition, not by biology.** The same
dataset gives one splicing-QTL catalogue per quantifier, per annotation and per
cis window, and two splicing phenotypes on one brain cohort are called distinct
from each other at a rate comparable to splicing against expression.
`sec-qtl-position`, `sec-sqtl-finds`, `sec-sqtl-phenotype`,
`sec-isoform-phenotype` and `sec-apa-qtl` carry it.

**Three. The configurations gene-level analysis cannot represent are the honest
case for isoform-level mapping, not the association counts.** A variant pushing
two isoforms of one gene in opposite directions cancels exactly on summation,
and that configuration has now been counted in a long-read cohort, in a
short-read cohort with a stated denominator, in cattle and per cell type.
Against it sit the bounds: more tests, undercalibrated credible sets, and a gain
in effective sample size far smaller than the gain in association count.
`sec-isoform-qtl`, `sec-isoform-twas` and `sec-phasing` carry it.

**Four, and the chapter's own. In regulated practice almost none of this is
reportable.** The most comprehensive approved pan-cancer panel reports splice
variants in one gene; one approved route to a splicing biomarker infers it from
DNA without measuring a transcript; the cleared expression tests are cleared for
prognosis and explicitly not for diagnosis or therapy selection; and the one
assay whose result is a single transcript form reports it as positive or
negative. Meanwhile the clinical-interpretation literature has done what the QTL
literature has not: derived evidence strength from reference variants instead of
assigning it, found the band in the middle where no evidence can be derived at
all, and published what routine RNA testing moved. `sec-vus` through
`sec-clinical` carry this, and it is the chapter's thesis met in practice rather
than in the literature.

**And one argument stated once, at the close.** Where this chapter reports a
disagreement, the two sides are often neither independent nor measuring the same
thing. The record that declares the chapter's central disagreement about
splicing and heritability names an opposition that shares four author names and
an affiliation block with it, and its note adds that the two figures are
different estimands; the
one pipeline comparison against a consortium atlas was run from inside that
consortium's byline; the two ancestry cohorts share authors; the four
colocalisation-method records are one author's assessment of their own method;
and the company that sells an assay measured it. Each is anchored to a byline
line. **The step from a repeated name string to one party is this project's
reading, not any document's**, so where the chapter makes it, it makes it in the
book's own voice and owns it.

---

## What the review established, and what each section must carry

`research/reviews/ch10/SUMMARY.md`, seven reviewers over 355 records. **Across
those records every number sits on a cited line with the right denominator,
units, cohort and arm, with two exceptions in 355.** The defects were sentences
about the evidence. The summary does not name the two exceptions and I could
find only one of them stated as such in the seven reports: `A.md` opens by
saying every number in its block is right "with one exception (VAR-002, where
the figure is right and the set it is attached to is not)", which is corrected.
`G.md` reports a second arithmetic problem, on VAR-424's missing group size,
which is the likelier candidate for the other but is not labelled an exception.
**So the right statement is "every number but two, one of which is VAR-002",
and not "every number".** All of these are corrected in the records; what follows is
where the chapter must not reintroduce them.

| finding | records | section |
|---|---|---|
| An assay called independent whose document shows one affiliation, the company that sells it, writing in the first person | VAR-415, VAR-416, VAR-033 | `sec-fusion-assays`, `sec-clinical` |
| A validation arm pre-selected by the device under test, which is the arm a raw false-positive count comes from | VAR-412, VAR-413, VAR-414 | `sec-approved-splicing` routes the device; the accuracy records sit in `sec-fusion-assays` |
| A chapter-level disagreement with the wrong sides: the blood partition and the brain splicing paper share four names and one institute | VAR-015, VAR-014, VAR-037, VAR-010 | `sec-how-much` |
| A score of one means ten supporting reads, not a binary flag | VAR-452 | `sec-approved-splicing` |
| The study offered as the clean comparison does not hold platform constant; its two arms are long-read and short-read | VAR-357, VAR-377 | `sec-isoform-qtl` |
| Two notes denied something true: an author overlap called unassumable, and a bound called the sharpest available on every colocalisation fraction | VAR-116, VAR-157 | `sec-twas-limits`, `sec-coloc-estimand` |

**The ruling that binds the prose.** `corrections/RULING-gtex-doi.md`: ten
records cite `aguet2019gtex` and keep the preprint DOI, because the text read is
the 2019 preprint and the published version is held in this corpus as an
abstract with no counts. An eleventh record, VAR-275, is on the same bibkey.
**No sentence may describe that work as published**, and the sections holding
one of the eleven are `sec-coloc-gap` (VAR-004), `sec-how-much` (VAR-006,
VAR-007), `sec-qtl-position` (VAR-024, VAR-184), `sec-sqtl-phenotype` (VAR-161,
VAR-162, VAR-275) and `sec-trans-qtl` (VAR-194, VAR-195). Several further works
were read as preprints with the journal DOI recorded, and **96 of the 366
records carry `preprint: true`**, which is more than a quarter of the chapter;
`scripts/writer_input.py` prints PREPRINT on the header line of each, and the
book's practice is to say so in the prose. Counted by script, the sections where
preprints are half or more of the records are `sec-trans-qtl` (6 of 7),
`sec-vus` (7 of 9), `sec-two-maps` (6 of 10), `sec-celltype-qtl` (5 of 10),
`sec-how-much` (14 of 24) and `sec-isoform-qtl` (12 of 24); each should say so
once rather than per sentence. Nine sections have none: `sec-unproductive`, `sec-apa-qtl`, `sec-phasing`, `sec-reclassification`, `sec-lab-concordance`, `sec-cleared-tests`, `sec-fusion-assays`, `sec-approved-splicing` and `sec-clinical`.

**Eleven records postdate the seven review blocks**, having been created by the
corrections and digit passes: VAR-037, VAR-038, VAR-039, VAR-160, VAR-220,
VAR-275, VAR-276, VAR-277, VAR-278, VAR-456 and VAR-457. **Seven of the eleven
are byline comparisons** (VAR-037, VAR-038, VAR-220, VAR-275, VAR-276, VAR-277,
VAR-278), and the other four are a published-version count, a promoted
panel-size fact, a review's gene count and a guideline recommendation. None was
read against its source by one of the seven reviewers, because none existed when
they worked; each was written by a corrections agent reading the document
itself, and each verifies byte-exact. They are the file's least-reviewed
records and the chapter's dependence findings rest on seven of them.

---

## Chapter-wide rules

**1. The quantities that must not be lined up.** The file's own leads name four
and then at least three more; lead 3, lead 31 and lead 39 are routed to every
writer for this reason. Each of these is a different estimand and no two belong
in one series: the share of nominated genes a colocalisation implicated
(VAR-001); the share of trait associations an atlas colocalised, separately for
expression and splicing (VAR-004); the share of autoimmune disease-gene pairs
with a shared causal effect (VAR-103); the share of genes colocalising at all
(VAR-159); the share of a cohort's splicing-QTL genes outside its expression-QTL
map (VAR-009, which counts **genes**); gene-level and variant-level
splicing-expression overlap (VAR-012, VAR-178, VAR-218, VAR-219); credible-set
overlap (VAR-184); colocalisations reachable only at transcript level (VAR-212);
expression-mediated heritability (VAR-003); heritability under a QTL annotation
(VAR-014, VAR-227, VAR-228, VAR-233); a joint multi-modality partition
(VAR-242); and the share of isoform-level associations with no gene-level one
(VAR-016, VAR-019, VAR-357, VAR-360). VAR-241 and VAR-244 are the records that
license the rule, so the writer does not have to assert it unsourced.

**2. Dependence is declared where a consequence follows, and not otherwise.**
`PLAN2-DEFECTS.md` item 18 is the rule: a shared byline goes in where the
chapter uses the two works as separate lines of evidence, and stays out where
nothing follows. Four clusters have a consequence and cross writer groups, so
each appears in both sections' traps:

- **The colocalisation-prior cluster.** VAR-118 (W1) declares twelve shared
  names with VAR-157 to VAR-159 (W1) and with VAR-149 to VAR-151 (W2); VAR-108
  to VAR-111 (W1) share three names with VAR-157 to VAR-159 and with VAR-145,
  VAR-146 (W2). Consequence: the statement that colocalisation counts depend on
  the prior, the GTEx analysis's choice of method, and the simulation behind that
  choice are **one body of work**, and the chapter uses them as three.
- **The Queensland cluster.** VAR-014 with VAR-009, VAR-010, VAR-011: four
  shared names, one shared institute, anchored at VAR-037. Consequence: the
  chapter's disagreement between "splicing explains less" and "splicing is a
  different map" has the two sides sharing a byline. W5 holds VAR-014 and
  VAR-037; W3 holds VAR-009 to VAR-011.
- **The commercial-laboratory cluster.** VAR-299, VAR-300 (W8) with VAR-308
  (W8): two shared names and one shared commercial affiliation, so two
  reclassification series are not two laboratories' experience. VAR-318 to
  VAR-321 (W9) share three names and an affiliation block with the
  recommendations of `sec-vus` (W8). VAR-291 to VAR-294 (W9) share four names
  and two institutions with those same recommendations, so the calibration is
  not independent of the scheme it calibrates.
- **The Heidelberg and ring-study cluster.** VAR-425 (W10) with VAR-427,
  VAR-439, VAR-440 (W11): five shared names, one shared first affiliation.
  VAR-417, VAR-418 (W10) with VAR-437, VAR-438 (W11) and VAR-453 (W11): nine
  shared names, declared partner activities. Consequence: the specimen-quality,
  cost, reporting-practice and ring-study records are two groups, not six.

**3. An absence is an assertion.** No sentence may say a paper does not say
something unless a record says so. The promotable absences and the ones that
belong to the author are listed under **Promotion requests** below.

**4. What another chapter has already printed, this one points at.** Nine of
this file's 102 bibkeys are cited elsewhere in the book, found by counting
`@bibkey` occurrences across `chapters/`, and the sentences carrying them were
read rather than assumed. Five records are **route-only** on the strength of
it — they bound their sections and add no words:

- VAR-016's 70.6 per cent is printed in chapter 5 `@sec-gtex-lr`, together with
  that cohort's two QTL counts.
- VAR-410, VAR-411, VAR-430 and VAR-432 are printed in chapter 9
  `@sec-frozen-device`, which gives the one-splice-gene scope, the
  not-conclusive-or-prescriptive sentence and the calling-by-subtraction rule.

Four further overlaps need a pointer rather than a route-only marking, and two
of them a writer would not find alone:

- **`decock2025pbmc` is the live one.** Chapter 7 at line 1111 already prints
  that protocol and its nine individuals inside a 46-patient cohort. VAR-301 and
  VAR-302 in `sec-reclassification` and VAR-317 in `sec-assay-limits` work the
  same nine, so neither section re-establishes the cohort; both point at chapter
  7 and state only the classification movement and the measured shift after
  decay inhibition, which chapter 7 does not give.
- **`canson2026constructassays`** appears in chapter 7 at line 991 for the audit
  of score distributions across seven construct datasets. `sec-rna-calibration`
  uses the same paper for its likelihood ratios, which is a different finding
  from the same work, so the paper is introduced once per chapter and not twice.
- **`fair2024unproductivesplicing`** appears in chapter 2 at line 877, where it
  already states that trait-associated loci acting through splicing were as
  often explained by decay-driven expression changes as by isoform usage.
  `sec-unproductive` carries the 77-against-23 split from the same work. **Those
  two statements must be checked against each other before either is published**,
  because one chapter says "as often as" and the other has a three-to-one split,
  and the writer should say which lines each rests on.
- **`drost2025routinerna`** appears in chapter 7 at line 1146 for predictor
  accuracy, and `kim2023asoframework` at lines 1229 and 1299 for oligonucleotide
  amenability. This chapter uses both for different findings — a 202-variant
  diagnostic series and a cohort's ClinVar status — so no figure is restated,
  and neither section need point.

**VAR-308 is not route-only.** Its eligibility funnel is this chapter's finding
and is budgeted in full; only its blood-expression criterion overlaps chapter 7,
which is the one clause its note says to cross-reference.

**5. The identifiers other chapters link to all survive**, which `grep -rn
"@sec-" chapters/` establishes: `sec-coloc-gap` and `sec-qtl-position` from
`99-glossary.qmd:45` and `:155`, `sec-isoform-qtl` from `13-accounting.qmd:35`,
`:105` and the glossary, `sec-how-much` from `13-accounting.qmd:60`, `sec-vus`
from `09-catalogs.qmd:829` and `11-transcript-to-protein.qmd:85`. Three
consequences the plan honours: VAR-014's figures stay in `sec-how-much`,
VAR-019's stay in `sec-isoform-qtl`, and lead 4 routes to `sec-isoform-qtl`
because chapter 13 says the leads behind that section forbid averaging those
fractions. **One assembly action is needed**: the glossary's QTL entry sends
`apaQTL` to `@sec-qtl-position` and `@sec-isoform-qtl`, and poly(A) material now
sits in the new `sec-apa-qtl`, so that entry gains `@sec-apa-qtl`. `sec-ancestry`
is chapter 9's and is not reused; this chapter's is `sec-qtl-ancestry`.

---

## The words, derived last

No target was set. Each section's budget below is the sum of its own records at
the rate chapter 9's plan used and this book's finished chapters reached: **38
words for a record stating a measured quantity with its denominator and its
caveat, 20 for a record that is one clause of method, scope, assumption,
limitation, model or byline, 0 for a route-only record.** The classification was
made by reading all 366 claim sentences, and its three counts are 262 full, 99
clause, 5 route-only. The table was generated by script, not computed here.

| | |
|---|---|
| section bodies, derived from the records | 11,936 |
| opening passage (measured in the stub, revised) | about 170 |
| figure caption (existing, kept) | about 45 |
| **chapter, derived** | **about 12,150** |

That is 32.6 words a record, below the 34.7 to 69.9 (measured across all ten written chapters; the orchestrator's brief quoted the two tightest as the range) the finished chapters run at,
because 99 of the 366 records are one clause each. **The stub's 1,999 words of
prose divide, measured paragraph by paragraph, into 426 words lifted unchanged,
1,234 patched, 198 cut and 141 rewritten**, and the lift table below names every
passage in each class. The lift is part of the budget, not an addition to it.

**Where the records support less than the count suggests, and it should be
said.** 116 of the 366 records are clinical — variant interpretation, cleared
tests, fusion assays, approved panels — and 77 are about gene-level expression
QTLs and the statistics of reading them. **Only 65 records are isoform-level QTL
findings**, which is a sixth of the file in a book about isoform biology, and
seven of those 65 are bounds on the other 58. The chapter is therefore long
because the premise and the clinic are well evidenced, not because the
isoform-level case is.

**If the author wants it shorter, the lever is routing.** The three blocks that
would come out most cleanly are `sec-two-maps` plus `sec-celltype-qtl` (688
words, whose subject is gene-level expression-QTL architecture and whose better
home may be nowhere in this book), `sec-cleared-tests` (764 words, all of it
gene-level prognostic signatures, which earn their place only as the contrast
for `sec-approved-splicing`), and `sec-lab-concordance` (228 words, measured
over all variant types rather than RNA evidence, as VAR-318's note says). The
block I would defend hardest is `sec-approved-splicing` plus `sec-clinical` (668
words): it is the chapter's fourth argument and the only regulated-practice
evidence in it.

---

## The sections

28 sections, 11 writers, each writer a contiguous block.

| # | section | writer | recs | full | clause | route | budget |
|---|---|---|---|---|---|---|---|
| 1 | `sec-coloc-gap` | W1 | 14 | 12 | 2 | 0 | 496 |
| 2 | `sec-coloc-estimand` | W1 | 14 | 10 | 4 | 0 | 460 |
| 3 | `sec-two-maps` | W2 | 10 | 7 | 3 | 0 | 326 |
| 4 | `sec-context-qtl` | W2 | 16 | 15 | 1 | 0 | 590 |
| 5 | `sec-celltype-qtl` | W2 | 10 | 9 | 1 | 0 | 362 |
| 6 | `sec-qtl-position` | W3 | 15 | 12 | 3 | 0 | 516 |
| 7 | `sec-sqtl-finds` | W3 | 6 | 6 | 0 | 0 | 228 |
| 8 | `sec-unproductive` | W3 | 7 | 3 | 4 | 0 | 194 |
| 9 | `sec-sqtl-phenotype` | W4 | 22 | 13 | 9 | 0 | 674 |
| 10 | `sec-trans-qtl` | W4 | 7 | 6 | 1 | 0 | 248 |
| 11 | `sec-qtl-ancestry` | W4 | 13 | 10 | 3 | 0 | 440 |
| 12 | `sec-how-much` | W5 | 24 | 16 | 8 | 0 | 768 |
| 13 | `sec-mediation-limits` | W5 | 15 | 3 | 12 | 0 | 354 |
| 14 | `sec-twas-limits` | W6 | 12 | 2 | 10 | 0 | 276 |
| 15 | `sec-isoform-qtl` | W6 | 24 | 18 | 5 | 1 | 784 |
| 16 | `sec-isoform-phenotype` | W7 | 11 | 7 | 4 | 0 | 346 |
| 17 | `sec-isoform-twas` | W7 | 15 | 9 | 6 | 0 | 462 |
| 18 | `sec-apa-qtl` | W7 | 11 | 8 | 3 | 0 | 364 |
| 19 | `sec-phasing` | W7 | 4 | 3 | 1 | 0 | 134 |
| 20 | `sec-vus` | W8 | 9 | 6 | 3 | 0 | 288 |
| 21 | `sec-reclassification` | W8 | 14 | 13 | 1 | 0 | 514 |
| 22 | `sec-rna-calibration` | W9 | 12 | 9 | 3 | 0 | 402 |
| 23 | `sec-assay-limits` | W9 | 13 | 9 | 4 | 0 | 422 |
| 24 | `sec-lab-concordance` | W9 | 6 | 6 | 0 | 0 | 228 |
| 25 | `sec-cleared-tests` | W10 | 22 | 18 | 4 | 0 | 764 |
| 26 | `sec-fusion-assays` | W10 | 17 | 16 | 1 | 0 | 628 |
| 27 | `sec-approved-splicing` | W11 | 15 | 8 | 3 | 4 | 364 |
| 28 | `sec-clinical` | W11 | 8 | 8 | 0 | 0 | 304 |
| | **28 sections** | **11** | **366** | **262** | **99** | **5** | **11,936** |

---

### Opening passage — unnumbered — REVISE — budget 170

**Argues.** A genome-wide association study names a place and not a mechanism;
the mechanism usually offered is a change in a gene's expression level; and the
share of heritability that mediated expression score regression attributes to
assayed expression is small. Routed records: none of its own. The 11 per cent
figure is VAR-003, routed to `sec-how-much`, and the opening states it as the
chapter's premise with a pointer rather than as a result.

**Measured 98**, and the budget grows because three facts have to be named that
the stub leaves out.

**Trap.** VAR-003's claim names the average over 42 traits and says the
plus-or-minus term is a jackknife standard error these authors compute; the
stub's sentence gives neither. VAR-223 says the quantity is mediation by
expression **as assayed**, which its authors state can be far smaller than
mediation in the causal tissue, so the figure is a lower bound and the opening
must not read as a ceiling. Both bounds live in W5's sections, so the opening
states the figure plainly and sends the reader there.

---

### 1. `sec-coloc-gap` — An expression QTL rarely names the gene — REVISE

**Argues.** Asked backwards — take genes nominated as causal on grounds that
have nothing to do with expression, then look for a colocalising eQTL — the
expression explanation is found for a small minority, three methods on the same
data implicate different handfuls of genes, and the audit's own checks rule out
the explanations a reader would reach for first.

**Records (14).** VAR-001, VAR-002, VAR-004, VAR-038, VAR-101, VAR-102,
VAR-103, VAR-104, VAR-105, VAR-119, VAR-120, VAR-121, VAR-122, VAR-159.
Clause-class: VAR-038, VAR-122.

**Budget 496.** Section body measured 184: 128 of it patches and 56 is cut.

**Trap.** VAR-102 is the record that forbids setting the audit's proportion
beside the atlas's percentages: one counts nominated genes, the other counts
trait associations. VAR-004's note records that calling the atlas best-powered
was this project's judgement and is on no line, and that **neither the union of
the two colocalised sets nor the share of loci with no expression explanation
follows from the two proportions** — which is what the stub's heading and its
closing sentence both assert. VAR-159 is a fourth denominator, genes, and is
interchangeable with none of them. VAR-038 anchors three shared names between
the audit and the joint-likelihood paper of VAR-103; the step from that to "not
independent" is kind 3, so the chapter says it in its own voice or not at all.
VAR-004 is one of the eleven preprint-anchored GTEx records. VAR-105's
cell-type restriction points at W2's sections and is the earliest such signal in
the chapter, so it ends the section rather than opening a digression.

---

### 2. `sec-coloc-estimand` — A colocalisation fraction has a denominator — NEW

**Argues.** A colocalisation fraction is a property of the test that produced
it: of the prior, of the power of both input studies, of whether the locus is
allowed more than one causal variant, and of the resolution at which the
molecular phenotype was quantified — and the published applications mostly took
the software defaults.

**Records (14).** VAR-106, VAR-107, VAR-108, VAR-109, VAR-110, VAR-111,
VAR-112, VAR-113, VAR-114, VAR-115, VAR-117, VAR-118, VAR-157, VAR-158.
Clause-class: VAR-111, VAR-113, VAR-114, VAR-115.

**Budget 460.** New section, derived from its records.

**Trap.** VAR-157's note says in terms that an earlier version called the record
the sharpest available bound on every colocalisation fraction the chapter
prints, and that the cited line refuses exactly that reading: those authors
attribute the failure partly to small differences in linkage between the
European populations in a meta-analysis, and conclude on the same line that
colocalisation probabilities are highly conservative and that a low one should
not be read as evidence against a causal link. **Both halves go in together, and
the note is explicit about the licence: the book may treat this control as a
floor under its other colocalisation fractions only in its own voice and as its
own inference, never behind this citation.** VAR-112 to VAR-115 are one
author's assessment of their own method, which VAR-115's tier states, so they
are one source and not four. VAR-108 to VAR-111 are the preprint behind the
method VAR-158 defers to, and VAR-110's power ratio and VAR-158's evaluation are
one body of work. VAR-118 declares the twelve-name overlap of the
colocalisation-prior cluster above. VAR-106 and VAR-107 measure resolution and
point at `sec-sqtl-phenotype`; VAR-107's two analyses share the Geuvadis data
with the study they are compared against, so they are not independent.

---

### 3. `sec-two-maps` — The two maps differ in what they hit — NEW

**Argues.** Trait-associated variants and expression QTLs are measurably
different objects: they sit in different places relative to transcription start
sites, fall at genes under different selective constraint, and pick out
different gene classes. A model is on offer for why selection should produce
that, and it is a model. And a large share of expression heritability is distal,
which the standard cis scan does not test.

**Records (10).** VAR-124, VAR-125, VAR-126, VAR-128, VAR-129, VAR-130,
VAR-131, VAR-132, VAR-133, VAR-134. Clause-class: VAR-124, VAR-126, VAR-128.

**Budget 326.** New section.

**Trap.** VAR-126's note says to report the selection model as a proposed
mechanism; VAR-134 is an abstract-only preprint record whose model estimates no
quantity from data, and nothing beyond its abstract may be asserted. VAR-131's
note says the inference that expression-QTL discovery is therefore not what
limits the gap is **the chapter's to draw and is in no line**. VAR-124 exists so
the chapter can report that the audit excluded distal effects by assumption
rather than by testing them. VAR-128's detection floor is the authors'
order-of-magnitude statement supported in a supplementary note, not in the lines
read. One author stands last on the bylines of VAR-125 to VAR-130 and of
VAR-134 and in the middle of the consortium byline behind VAR-131 and VAR-132;
on a byline of that length one middle name says little, which is why the overlap
is recorded against the consortium record and not against each paper.

---

### 4. `sec-context-qtl` — Stimulus and stage add expression QTLs — NEW

**Argues.** Context dependency is the explanation the audit itself proposes for
the gap, and the records measure what context-specific mapping has actually
added: large shares of a cohort's QTLs
appear only after stimulation or at an intermediate developmental stage,
environment-dependent effects are largely absent from the standard catalogues —
and the same studies resolve very few individual loci.

**Records (16).** VAR-123, VAR-127, VAR-135, VAR-136, VAR-137, VAR-138,
VAR-139, VAR-140, VAR-141, VAR-142, VAR-143, VAR-144, VAR-145, VAR-146,
VAR-160, VAR-169. Clause-class: VAR-123.

**Budget 590.** New section.

**Trap.** VAR-123 is the record that makes context dependency a **proposal**:
its three forms are rows of a table headed as proposed explanations. VAR-138 is
the counterweight to VAR-137 from the same paper — a strong genome-wide
enrichment and four resolved loci — and VAR-138's note says that tension is what
the chapter should report. VAR-143 and VAR-160 are the preprint and the
published abstract of one analysis and give different counts for the same
quantity; **no reconciliation exists in either document**, so the writer prints
one, or both labelled as two versions of one work, and prints neither as a
correction of the other. The preprint's comparison against the all-tissue
catalogue exists in the preprint only. VAR-140's 9 per cent and the paper's
separate count of stimulation-only splicing QTLs are differently defined sets
and must not be equated. VAR-169 reports condition specificity at more than one
level and its summary and results figures are not interchangeable. VAR-135 and
VAR-142 are abstract-only, and neither gives a fraction of GWAS loci explained.
VAR-145 and VAR-146 share three names with VAR-108 to VAR-111 in W1.

---

### 5. `sec-celltype-qtl` — Mixing cell types cancels the signal — NEW

**Argues.** Cell-type resolution is where the context argument has been measured
rather than proposed: an interaction test on bulk tissue and a variance
partition in single cells both find effects invisible to standard mapping in the
same samples, summing cells to imitate a bulk sample cancels much of the
cell-type-specific signal rather than diluting it, and the genes with the most
cell-type-specific QTLs mediate a larger share of trait heritability than a
matched set of genes defined from a bulk proxy.

**Records (10).** VAR-147, VAR-148, VAR-149, VAR-150, VAR-151, VAR-152,
VAR-153, VAR-154, VAR-155, VAR-156. Clause-class: VAR-155.

**Budget 362.** New section.

**Trap.** VAR-149 to VAR-151 are the preprint of a GTEx companion analysis whose
published version is in this corpus as an abstract with no counts, so the
records stay on preprint lines and the prose must not call that work published.
VAR-152 is abstract-only and its constraint and effect-size comparisons **must
not be quantified** from it. VAR-147's 197 added loci have loci as their
denominator, not GWAS associations. VAR-148 shares a paper and an author with
VAR-133 and VAR-153 to VAR-156 without sharing their cohort — its donors are a
different, smaller adipose set — so it is not a replication of them. VAR-156's
two specificity figures are drawn by the source without saying what either is
the specificity of, and its 34 per cent is not the 31.1 per cent the same
analysis gives elsewhere; neither line says whether they measure the same thing.
VAR-149 to VAR-151 carry the twelve-name overlap with W1's VAR-157 to VAR-159.

---

### 6. `sec-qtl-position` — Splicing QTLs are a different map — REVISE

**Argues.** Splicing QTLs are not relabelled expression QTLs: they are enriched
at splice sites and at RNA-binding-protein footprints where expression QTLs
cluster at transcription start sites, most lead splicing variants nonetheless
fall outside the canonical sites, the credible sets of the two classes at genes
carrying both barely overlap, and gene-level allelic expression is a good proxy
for one class and a poor one for the other.

**Records (15).** VAR-011, VAR-012, VAR-024, VAR-178, VAR-179, VAR-180,
VAR-181, VAR-182, VAR-183, VAR-184, VAR-185, VAR-205, VAR-217, VAR-218,
VAR-219. Clause-class: VAR-011, VAR-178, VAR-205.

**Budget 516.** Section body measured 221: 48 lifts, 121 patches, 52 is cut.

**Trap.** VAR-012's overlap figures **may not be used without VAR-178**, which
carries those authors' own account of why the overlap runs high — their
phenotype takes in transcript ends as well as splice junctions — or the chapter
presents a phenotype artefact as biology. VAR-178's note adds that the two names
standing first and last on that paper's byline both recur on the consortium
byline it is implicitly contrasted with, anchored at VAR-275 in W4, so no
sentence may present it as an outside group's verdict. The stub's sentence that
finding one class says little about the other at the same gene is contradicted by
VAR-008 in `sec-sqtl-finds`, which reports a colocalised eQTL raising the odds
that an independent sQTL also colocalises; the two sections must not state
opposite things, and VAR-008's odds ratios are the ones on a line. VAR-184 is a
fifth denominator, expression-QTL credible sets at genes with both kinds, and is
not comparable with any overlap percentage. VAR-217's enrichments are of lead
variants against a tested background with overlapping categories and **cannot be
added into a mechanism budget**; VAR-219 reports its causal-direction
decomposition on two differently defined sets with the answer reversing between
them, so any sentence must name which set it uses and must not convert its
percentages into counts. VAR-181's enrichment is computed on VAR-182's event
list, so the two are not independent. VAR-205 is the authors' two proposed
reconciliations, offered as compatible explanations rather than measured, and
that group shares an author with the intron-excision method the chapter's brain
and atlas counts rest on. VAR-011's claim is unscoped because its line names
neither tissue nor cohort. VAR-024 and VAR-184 are preprint-anchored GTEx
records.

---

### 7. `sec-sqtl-finds` — Genes found only through splicing QTLs — REVISE

**Argues.** The positive case: in one cohort most splicing QTLs changed
gene-level expression little or not at all, in a large brain cohort a majority of
splicing-QTL **genes** sit outside the expression-QTL map, integrating those
splicing QTLs with trait studies implicated genes the matched expression data
could not have reached, and an association test run on an intron-excision
phenotype named disease genes the gene-expression version did not.

**Records (6).** VAR-005, VAR-008, VAR-009, VAR-010, VAR-013, VAR-212.

**Budget 228.** Section body measured 194, every paragraph of it patched, and
the stub covers only four of the section's six records: **VAR-008 and VAR-212 are
unwritten.** At the project rate those two add 76, which takes the section to 270
against a derived budget of 228, so the four existing paragraphs, which spend 194
words on four records and so run above the rate the rest of the chapter is
budgeted at, come down by about 40 between them while the two new records go
in.

**Trap.** **VAR-009 counts genes, not splicing QTLs**, and the stub's sentence
says splicing QTLs; the same record carries the 9,389 denominator the figure
needs. The 61 per cent is a third quantity computed by that paper from two gene
counts, as VAR-170 in W4 sets out. VAR-005 is abstract-only: the method by which
its splicing QTLs were called cannot be read anywhere in this corpus, its
document prints no byline so its author list was resolved from the DOI, and the
clause calling it an early and influential statement of the chapter's argument
was struck as this project's assessment — **if the chapter wants it, the chapter
owns it**. VAR-010's "keystone" assessment was struck for the same reason, and
VAR-010 anchors the Queensland cluster: four names and one institute shared with
VAR-014 in W5. VAR-212's 16.7 per cent is not comparable with the atlas's
splicing colocalisation share — different denominator, phenotype and method.
VAR-013 is an association test on predicted phenotypes and no locus in it was
tested for a shared causal variant.

---

### 8. `sec-unproductive` — Unproductive junctions carry the effect — NEW

**Argues.** Splitting splicing QTLs by what they do to the transcript rather
than by where they sit reorganises the subject: variants that raise a
decay-targeted junction account for most of the overlap with post-transcriptional
expression effects while variants that switch between productive isoforms are
largely inert for expression level, and the gradient across RNA fractions is the
control that identifies the mechanism as decay.

**Records (7).** VAR-203, VAR-206, VAR-207, VAR-208, VAR-209, VAR-210,
VAR-211. Clause-class: VAR-207, VAR-209, VAR-210, VAR-211.

**Budget 194.** New section.

**Trap.** VAR-208's partition is **yet another quantity that must not be lined
up** with the chapter's heritability or colocalisation fractions. VAR-210 is the
record that bounds the whole section: in that study the cis window for splicing
was a tenth of the window for expression, so a variant acting at distance could
be found as an expression QTL and never tested as a splicing one. VAR-211 gives
the panel, 40 to 86 individuals depending on the assay. VAR-207 states the confounds in
both directions, including that preferential decay of one isoform can make a
splicing QTL and an expression QTL appear to colocalise with splicing mediating
nothing. Lead 33 records that this group and the intron-excision method are not
independent.

---

### 9. `sec-sqtl-phenotype` — The phenotype makes the catalogue — NEW

**Argues.** There is no such thing as the splicing QTLs of a dataset: the
catalogue is set by the phenotype definition, the quantifier, the annotation, the
cis window, the allele-frequency floor and the level at which multiple testing is
controlled, and the authors of one such comparison say so
themselves: two splicing phenotypes on one brain cohort are called statistically
distinct at a rate comparable to splicing against expression.

**Records (22).** VAR-161 to VAR-168, VAR-170 to VAR-177, VAR-200, VAR-201,
VAR-202, VAR-216, VAR-220, VAR-275. Clause-class: VAR-161, VAR-163, VAR-164,
VAR-165, VAR-175, VAR-176, VAR-201, VAR-220, VAR-275.

**Budget 674.** New section.

**Trap.** VAR-170's own note calls it the most important record in this set for
the chapter's argument; its note records that the 61 per cent the chapter
prints elsewhere is a third quantity computed from two gene counts. VAR-162's
two bracketed percentages have **no stated denominator for splicing** and its
two counts do not sum to the total the same line gives; the claim carries both
facts and the prose may not supply a denominator. VAR-167's lowered
allele-frequency floor more than doubled the tested space and changed the yield
almost not at all, so the record is about the tested space, not about discovery.
VAR-173's sharing figures are printed twice in incompatible forms and the range
0.52 to 0.72 **is not in the paper**. VAR-175 is the pipeline comparison run
from inside the consortium byline, anchored at VAR-275: no sentence may present
it as an outside verdict. VAR-200's replicating proportion is an average the
paper computes across three cell types rather than a measurement, the source
does not settle which catalogue was the discovery set, and **no sentence may
turn on the direction**; VAR-201 lists what that figure does not control for and
VAR-220 anchors two shared authors between the two sides of it. VAR-202's lower
comparison figure is another group's result cited by these authors, not
recomputed. VAR-161, VAR-162 and VAR-275 are preprint-anchored GTEx records.
VAR-174's figures are table data rows, not a caption.

---

### 10. `sec-trans-qtl` — Distal splicing effects are scarce — NEW

**Argues.** Splicing QTLs acting at a distance are found in very small numbers
beside distal expression QTLs in the same scans, the consortium reads that as a
statement about difficulty rather than about biology, the candidate mechanism is
a variant at a gene encoding a splicing regulator, and about a third of them overlap a
cis signal in the same tissue, which those authors read as consistent with many
trans effects being mediated in cis.

**Records (7).** VAR-194, VAR-195, VAR-196, VAR-197, VAR-198, VAR-199,
VAR-204. Clause-class: VAR-195.

**Budget 248.** New section.

**Trap.** VAR-204 is the trap: **a two-of-three ratio is not a replication rate
and may not be printed as a percentage**, and the replication is not at arm's
length, because the name standing first on the consortium byline and one of the
four names it marks with an asterisk both recur on the replicating study's
byline, anchored at VAR-276 in the same writer's next section. VAR-195 is the
record that distinguishes a distal effect from a read-misalignment artefact, so
the cross-mapping filter belongs in any sentence stating a distal count.
VAR-196's two splicing phenotypes diverge in trans as they do in cis, which ties
back to VAR-170. VAR-194 and VAR-195 are preprint-anchored GTEx records;
VAR-197 to VAR-199 and VAR-204 are read from a medRxiv preprint whose published
abstract carries no splicing counts.

---

### 11. `sec-qtl-ancestry` — Splicing replicates worse across ancestries — NEW

**Argues.** A QTL catalogue records who was sequenced: the brain map the chapter
relies on excluded non-European individuals by design, the resources it rests on
are overwhelmingly European by their own practitioners' account, and in the one
cohort that measured replication for both phenotypes the splicing figures are the
lower pair — while effect sizes, where they can be compared, differ between
populations very rarely.

**Records (13).** VAR-186 to VAR-193, VAR-213, VAR-214, VAR-215, VAR-276,
VAR-277. Clause-class: VAR-193, VAR-276, VAR-277.

**Budget 440.** New section.

**Trap.** VAR-186 is the scope record for two figures the chapter prints
elsewhere, the 61 per cent and the 244 trait genes, and both inherit it.
VAR-187's 95 per cent is a variance partition of the splicing phenotype and
**must not be read as a statement about QTL effect sizes**. VAR-189: the
chapter may report the 1,657 as the paper's own summary figure and **may not
present it as a breakdown by continental group**, which that paper gives for
expression only. VAR-192's figure for the atlas's donor composition differs from
the atlas's own and **no source read explains the difference, so the two are not
one number**; the same record's byline includes the atlas's first author,
anchored at VAR-276, so both the replication and the bias statement rest on an
overlapping byline. VAR-213 to VAR-215 are not independent of VAR-187 to
VAR-190: two shared names anchored at VAR-277, so VAR-214 and VAR-190 are not
two supports for one conclusion. VAR-214's two ranges omit one of the six
populations and the claim carries the omission and its reason. All of VAR-191
and VAR-213 to VAR-215 are preprint-anchored.

---

### 12. `sec-how-much` — How much heritability runs through splicing — REVISE

**Argues.** What looks like a dispute about how much splicing explains is mostly
several quantities being run together: the same annotation data give a three-fold
spread in enrichment according to how the annotation is built, splicing loses its
unique contribution when conditioned on expression in one partition and sits
level with expression in a joint multi-modality one, a per-SNP enrichment
reverses the absolute ordering, and the reason the three classes cannot be
ranked as published is stated by the authors who published them, sample size and
gene coverage, which a matched reanalysis in the same paper removes. **VAR-015's
note is the authority for that framing**, and it says the file supports two
quantities being run together rather than two camps disagreeing.

**Records (24).** VAR-003, VAR-006, VAR-007, VAR-014, VAR-015, VAR-037,
VAR-227 to VAR-230, VAR-233 to VAR-239, VAR-242, VAR-243, VAR-266, VAR-267,
VAR-268, VAR-269, VAR-362. Clause-class: VAR-007, VAR-015, VAR-037, VAR-230,
VAR-235, VAR-236, VAR-239, VAR-243.

**Budget 768.** Section body measured 250: 74 lifts, 86 patches, 90 is cut.

**Trap.** **The disagreement has the wrong sides in the stub.** VAR-015's note
records it: the blood partition's figures fall on the same side as the audit
that dismissed splicing, and that partition shares four names and the Institute
for Molecular Bioscience with the brain work the stub casts as its opponent,
anchored at VAR-037. VAR-005 is the one record pointing the other way and it
states aggregate contribution to complex traits, a different estimand from share
of variance explained, **which is why the same note says what the file supports
is two quantities run together and not two camps.** The step from repeated name
strings to one party is kind 3 and belongs to the book's voice. VAR-006's headline enrichment pair must not
be mistaken for the robust estimate, because the consortium's own
frequency-matched and linkage-matched reanalysis is in the same claim. VAR-228
and VAR-229 are the marginal and the joint model and **must not be read as one
result**; VAR-230 is recorded separately so the negative cannot be reported
without the qualification its own authors attached. VAR-242 is a fifth quantity
the chapter must name as such and it points the opposite way from VAR-229;
VAR-243's note records that the two differ in method, splicing dataset and trait
set and that their author groups share no authors. VAR-268's single-layer models
overlap and **must not be summed**, and that group shares an author with the
blood partition, which cites the cattle work. VAR-362 is the same shape of
result in another species with isoform-level phenotypes, so it replicates the
structure of the argument and not the numbers. VAR-266's traits are plasma
metabolites, a narrower phenotype class than the chapter's other numbers.
VAR-003's estimand bound lives in `sec-mediation-limits`; VAR-006 and VAR-007
are preprint-anchored GTEx records and nine of this section's records are
preprints.

---

### 13. `sec-mediation-limits` — A mediated fraction is not a share of loci — NEW

**Argues.** The estimators behind the chapter's heritability numbers state their
own conditions: three causal situations produce the same overlap and only
mediation speaks to mechanism, the mediation estimator needs two independence
assumptions and a panel size larger than a single tissue usually provides, its
estimate scales with the expression panel's sample size, an independent
reassessment finds it biased downwards by prediction error, and a preprint finds
it attributing heritability to tissues set to contribute none.

**Records (15).** VAR-039, VAR-221 to VAR-226, VAR-231, VAR-232, VAR-240,
VAR-241, VAR-244, VAR-271, VAR-272, VAR-273. Clause-class: all but VAR-224,
VAR-232 and VAR-272.

**Budget 354.** New section.

**Trap.** VAR-271 and VAR-240 point opposite ways and bear on different
quantities — the all-tissue total against a single tissue's share — so **the
chapter must not use one as though it settled the other**; VAR-271 is
peer-reviewed and shares no author with the method, VAR-240 is a preprint whose
own server attribution the corpus and the record disagree about. VAR-223 is the
bound on the chapter's opening figure: the quantity is a lower bound on
mediation by expression, not a ceiling. VAR-241 and VAR-244 are the records that
license the chapter's rule against lining the quantities up, and VAR-244 is what
lets the colocalisation fractions stay in a different column from the
heritability fractions without an unsourced assertion. VAR-224 and VAR-232 share
three authors, and VAR-234 and VAR-267 in W5's other section share one, so the
four records are two clusters rather than four voices. VAR-039 was promoted
because VAR-272's note had attributed a panel-size figure to a record that
nowhere states it.

---

### 14. `sec-twas-limits` — Association testing names the wrong gene — NEW

**Argues.** The design that turns a QTL into a gene nomination assumes variants
reach the trait only through the gene being imputed, and the records say what
breaks it: linkage and co-regulation produce associations at non-causal genes,
every established nomination method tested against a genome-wide simulation
returned high false positives at stringent thresholds, polygenicity alone
inflates the null in proportion to the GWAS sample size, and on one dataset an
association test and a colocalisation test implicate numbers of genes an order
of magnitude apart.

**Records (12).** VAR-116, VAR-245 to VAR-253, VAR-265, VAR-270. Clause-class:
all but VAR-252 and VAR-265.

**Budget 276.** New section.

**Trap.** VAR-116's note corrects a prohibition that was wrong: an earlier
version said an author overlap could not be assumed, which was true of the
document's metadata and false of the record's own resolved author field. What
stands is that the record is **abstract-only**: the counts behind each kind of
disagreement are not in the abstract, the abstract gives a cause for neither,
and nothing may be laid at the door of the colocalisation test's resolution.
VAR-252 and VAR-253 are also abstract-only, and VAR-253's credible-set
calibration results **must not be asserted**. VAR-247's benchmark includes
probabilistic fine-mapping, which is VAR-253's own remedy, among the methods
that failed, **and the chapter should not smooth that over**. VAR-248's
half-of-common-variants figure is these authors' use of a consortium's number,
not their measurement. VAR-245 is the same group's preprint as VAR-246 and
VAR-247, six shared authors on nine names, so they are one voice; VAR-265's
authors share one name with VAR-249 to VAR-251. **And VAR-116 is not a second
opinion on the colocalisation method critique in `sec-coloc-estimand`**: four
name strings match between its resolved author field and that preprint's byline,
the first author among them, which its note records and marks as resting on
metadata rather than on a document line. The section ends pointing at
`sec-isoform-qtl`, because VAR-246's note observes that the chapter reports a
large gain from an isoform-level association test and none of this.

---

### 15. `sec-isoform-qtl` — Isoform-level QTLs — REVISE

**Argues.** Isoform-level phenotypes find configurations a gene total cannot
represent — a variant with different effects on different isoforms of one gene,
and a variant pushing two of them in opposite directions, which cancels exactly
on summation — and that configuration has now been counted in a long-read
cohort, in a short-read cohort with a stated denominator, in cattle with a
mechanistic partition, and per cell type with a named locus whose allelic effect
reverses between two cell types.

**Records (24).** VAR-016, VAR-017, VAR-018, VAR-019, VAR-022, VAR-353,
VAR-355 to VAR-361, VAR-364, VAR-366 to VAR-372, VAR-376, VAR-377, VAR-381.
Clause-class: VAR-355, VAR-359, VAR-368, VAR-377, VAR-381. Route-only: VAR-016.

**Budget 784.** Section body measured 411. 276 of it stays here, 120 lifting and
156 patching; 39 goes to `sec-apa-qtl` and 96 to `sec-isoform-twas`.

**Trap.** **VAR-357 is the correction that matters most in this block.** The
study a chapter would offer as the clean comparison does not hold platform
constant: its isoform associations are long-read and its gene-level ones come
from a barcode-matched short-read companion dataset the same group built, first
authored by a surname that is also the second on this paper's byline. VAR-377
withdraws the same framing for the cattle cohort, where the two phenotype sets
were mapped from different read types on the same animals. VAR-016's gene-level comparator
was built by summing the same reads and running the same procedure, which is
what makes its share interpretable, and VAR-353 and VAR-369 are likewise
measured on one platform. **What the file has not been shown to hold is a study
that fixes platform while varying phenotype**, and VAR-377's note scopes that
negative to the two id blocks its own pass read, so the chapter states it with
that scope or in its own voice. VAR-016 is route-only here, because chapter 5
`@sec-gtex-lr` prints its figure, so this section points there. VAR-018's correction is kind 3: the count-against-rate
reading is this project's arithmetic over those authors' own three rates, and
both the cited line and the discussion press the opposite emphasis, so the
chapter owns the correction in its own voice. VAR-372's gene-level total
**cannot be stated**, the cited line giving a percentage and a count and no
denominator. VAR-371's two figures do not reconcile, 64.5 per cent of 60 not
being a whole number, so no count may be derived from them. VAR-368's
enrichment baseline differs from the chapter's other enrichment figures and the
two **must not be set side by side**. VAR-367 must not be presented as a
matched-power test of isoform against gene mapping, its "equally powered" phrase
referring to the three stimulation conditions, and **no ratio between its two
counts may be computed** because they are tallied in different units.
VAR-370's distal result is the authors' own replication and extension of their
earlier work, so it is not independent of it, and VAR-378 in `sec-phasing`
states the haplotype problem the same locus raises. VAR-360's four mechanism
shares do not account for the whole of its denominator. VAR-364's isoform-level
mapping sample size is not in the lines read and **must not be asserted**, and
that cohort is not the largest isoform-level map in the chapter. VAR-381 is the
record that says what the chapter's whole-blood resource measured — a ratio, not
an abundance — and VAR-355's phenotype is an abundance, so the two are not
comparable. VAR-369 is the independent check the opposite-direction argument
needs and is independent in the right way: a different cohort, short reads, and
no byline name in common with the long-read study.

---

### 16. `sec-isoform-phenotype` — The test does as much work as the data — NEW

**Argues.** An isoform-level scan's yield depends more on which test is used
than on the data: procedures compared on one sample set returned counts
differing several-fold, with the authors judging the highest to reflect inflated
error; the cheapest procedure carries a large empirical false discovery rate; a
ratio phenotype is compositional, so it needs a different test and a floor
imposed on near-zero proportions; and the first transcript-ratio map reached
fewer genes than either gene-level or exon-level mapping on the same cohort.

**Records (11).** VAR-341 to VAR-347, VAR-363, VAR-365, VAR-383, VAR-384.
Clause-class: VAR-345, VAR-346, VAR-363, VAR-365.

**Budget 346.** New section.

**Trap.** VAR-347 is **not a QTL false discovery rate**: it is a
differential-usage comparison between conditions, its threshold is in a figure
caption and so is absent from the claim, and the benchmark was reported by the
authors of one of the methods compared. VAR-341's summing methods matched **some
of** the isoform-aware class, not the class entire. VAR-343's generalisation —
that part of what an isoform-level scan yields is phenotype space rather than
signal — is not on its lines and is not the authors', so the chapter makes it in
its own voice or not at all; VAR-342's authors hedge both of their high counts.
VAR-346's source says near-zero proportions arise "frequently" with no frequency
attached, and the record may not be turned into a majority statement. VAR-363
is the record that says an isoform-ratio phenotype cannot exist for a
single-isoform gene, so the denominator of any isoform-level map is a gene set
chosen by the annotation; VAR-365 is the permutation step that keeps such a scan
from being a gene-level scan with more chances to win. VAR-383's individual
count and genotype provenance are both in its claim and were wrong before.

---

### 17. `sec-isoform-twas` — More associations, not more signal — NEW

**Argues.** Isoform-level association testing reports more findings than
gene-level testing on the same data, in counts whose units differ, and the
records give the price: the gain is conditional on the trait effect being isoform-specific, the
gene-level test is clearly more powerful when it is not, the credible sets that
name which isoform matters are undercalibrated, the gain in effective sample
size is a fraction of the gain in association count, and the authors of the
cancer application say isoform expression does not account for most of the
heritability they measure.

**Records (15).** VAR-020, VAR-021, VAR-254 to VAR-264, VAR-274, VAR-278.
Clause-class: VAR-254, VAR-255, VAR-258, VAR-259, VAR-263, VAR-278.

**Budget 462.** The stub's cancer paragraph, measured at 96 words, arrives here
and is rewritten rather than lifted.

**Trap.** **The stub's three headline figures are all misstated** and VAR-260 to
VAR-262 are the corrections: the larger of the two association counts is a gene
count beside an association count the stub omits; the extra-loci percentage is a
comparison of two counts over a fixed denominator of linkage blocks; and the
mediated-heritability gain is a ratio of two estimates whose printed
plus-or-minus ranges overlap and which the paper tests against a null of no
mediation rather than against each other. VAR-262's note adds that reading those
ranges as a spread across outcomes rather than as model standard errors is this
project's inference from one word. VAR-020 and VAR-021 stay on preprint lines
because their stored quotes carry thousands separators the published lines drop,
and the published version is cited by VAR-260 to VAR-263: **the two sets are one
work in two versions, not two sources.** VAR-264 records that the method's
introduction, the cancer analysis and a third application are one group's three
applications and **must not be presented as independent demonstrations of each
other**; VAR-278's note adds that a fourth, a breast-cancer long-read analysis,
exists and that its byline was not checked, so no sentence may call these three
the only applications; VAR-254 shares two authors with the analysis it assesses. VAR-274 is no
longer described as an unconnected group's work: two of its names recur on the
fine-mapping method of `sec-twas-limits` and on the heritability partition of
`sec-how-much`, anchored at VAR-278. **VAR-278 licenses only the narrow
statement that this application shares no author with the method's group, and
forbids the wider one that it is unconnected.** VAR-256 bears on the three named
loci: an isoform-level association at a locus is better supported than the claim
that a particular isoform is the one that matters there. VAR-259 says the
method's own authors expect false positives inside GWAS loci, which is precisely
where VAR-261 measures the gain.

---

### 18. `sec-apa-qtl` — Start and end choice map elsewhere — NEW

**Argues.** Poly(A) site choice and promoter choice are mappable phenotypes in
their own right, and they are not splicing: in one macrophage cohort the
majority of event-level associations affected promoter or three-prime end usage
rather than internal exons, the three classes are enriched in different genomic
features, and a multi-tissue atlas and a cell-type-resolved brain map both
report poly(A) associations their authors describe as largely distinct from
expression associations.

**Records (11).** VAR-023, VAR-348 to VAR-352, VAR-354, VAR-373, VAR-374,
VAR-375, VAR-382. Clause-class: VAR-351, VAR-373, VAR-382.

**Budget 364.** The stub's poly(A) paragraph, measured at 39 words, arrives here
and is patched.

**Trap.** VAR-023 carries both of its fraction counts inside the claim **so that
they cannot be added**, and VAR-382 is the record that gives the panel size and
the de novo site calling and records that part of the nuclear set is specific to
that fraction; the two share a line and the writer decides which sentence
carries the count. VAR-382 also records that no annotation release applies to
this phenotype, because the sites were called de novo for a reason those authors
state, so it cannot be lined up against the annotation-dependent counts
elsewhere. VAR-350 is the bound on VAR-349: the event-level method was allowed
several associations per gene for roughly a quarter of genes while the
full-length analysis was held to one, so part of the extra yield is bookkeeping.
VAR-351 names two artefacts that mimic isoform-level regulation. VAR-348's
junction figure carries an inline citation to an earlier study and is not these
authors' measurement. VAR-352's enrichments are log enrichments whose base is
given only in a caption, so the claim says only "log enrichment", and its
splicing-factor track is eCLIP binding, which makes the contrast with the
chapter's branchpoint and promoter enrichments a contrast of annotation tracks.
VAR-373 to VAR-375 are abstract-only.

---

### 19. `sec-phasing` — Haplotypes carry what mapping cannot — NEW

**Argues.** Where variants cannot be separated the effect belongs to a
haplotype and not to a variant, and measuring isoform structure on the two
haplotypes of one person reaches effects population mapping cannot, because it
does not depend on allele frequency.

**Records (4).** VAR-378, VAR-379, VAR-380, VAR-385. Clause-class: VAR-379.

**Budget 134.** New section.

**Trap.** VAR-378's assignment of three steps to three linked variants is
explicitly offered as a model consistent with the authors' results and earlier
work, and **must not be reported as a demonstrated mechanism**. VAR-380 is in
maize and shares no surname with VAR-379, and one affiliation in its block
belongs to the company that makes the sequencing platform the record leans on —
a statement about the block, since nothing ties a byline name to an affiliation
line. VAR-385's two signals are measured per individual at testable sites, not
per cohort, so the comparison with allelic expression is within that design.

---

### 20. `sec-vus` — Reclassifying variants with RNA evidence — REVISE

**Argues.** Clinical interpretation already asks whether a variant perturbs
splicing and spreads the question across six evidence codes, and until the
splicing subgroup's recommendations there was no standardised way to turn an RNA
result into any of them; the recommendations assign each kind of observation to a
named code, annotate a code that rests on an assay so it cannot be read as
prediction, set conditions on the controls and the tissue, and name the parts of
their own scheme they expect to be hardest to implement.

**Records (9).** VAR-027, VAR-281 to VAR-285, VAR-289, VAR-290, VAR-304.
Clause-class: VAR-283, VAR-284, VAR-304.

**Budget 288.** The stub's `sec-vus` body measured 357. 74 of it patches and
stays here; 118 goes to `sec-reclassification` and 165 to `sec-assay-limits`.

**Trap.** VAR-281 is the **published** form of the recommendations and VAR-027
and VAR-282 to VAR-290 were read as the **preprint**, with the journal DOI
recorded. VAR-282 is what that costs: the two abstracts scope one code
differently, and the record was corrected to say that what can be set side by
side is two abstracts and no more, with peer review **not** named as the agent of
the change. VAR-283's annotation advice is given for canonical dinucleotide
variants and for a stated reason, not unrestricted. VAR-285's tissue restriction
is hedged twice on its line, so the restriction is real and the obligation is
not. VAR-304 is a laboratory mapping the same observations onto different codes
and lead 54 records that four series in the file do this: **the chapter reports
the divergence rather than smoothing it**. The subgroup's byline shares three
names and an affiliation block with VAR-318 to VAR-321 in W9 and four names and
two institutions with VAR-291 to VAR-294 in W9.

---

### 21. `sec-reclassification` — What routine RNA testing moved — NEW

**Argues.** What RNA evidence does to real classifications has been measured
rather than projected: several diagnostic series report the share of
uncertain variants that moved on a splicing result, with denominators, and the
movement runs in both directions; one laboratory's projection over its own pool
of uncertain splicing variants is a statement about where variants sit relative
to thresholds and not about observed results; and an eligibility audit shows how
small the fraction of reported variants an RNA assay can ever reach is.

**Records (14).** VAR-025, VAR-026, VAR-296 to VAR-303, VAR-306 to VAR-309.
Clause-class: VAR-298.

**Budget 514.** The stub's two `sec-vus` paragraphs on the projection, measured
at 118 words together, arrive here and are patched.

**Trap.** VAR-025 is a projection by the laboratory whose own pool is being
projected over — every author at one affiliation, which the claim now cites —
and its benign and pathogenic counts add to more than the bound the paper gives
a sentence earlier, so **neither figure may be worked out from the other**.
VAR-296's two figures **must not be lined up**, and the comparison between the
two series' reclassification shares is this project's judgement: the chapter
makes it in the book's voice or leaves it, and **it cannot live inside a
sentence carrying a citation**. VAR-299, VAR-300 and VAR-308 are two series from
one commercial laboratory: two shared names and one shared affiliation line, so
they **must not be counted as two laboratories' experience**. VAR-307 is
abstract-only and the per-variant denominator for its reclassification share is
not in the abstract. VAR-303's five unclear results are not an ambiguity rate
for that assay, the denominator being wrong. VAR-309 reports database status
under that study's own two-tier amenability taxonomy and is not a
reclassification. VAR-308's blood-expression criterion overlaps chapter 7 and
its note says to cross-reference `@sec-rnaseq-diagnosis` rather than restate it.

---

### 22. `sec-rna-calibration` — Evidence strength derived, not assigned — NEW

**Argues.** The clinical-interpretation literature has done what the QTL
literature has not: derived evidence strength from reference variants instead of
assigning it. Likelihood ratios computed against classified controls reach strong
weight at both ends of an aberrant-transcript scale and leave a band in the
middle where the authors recommend applying no evidence at all; a multiplexed
reporter has been calibrated into odds of pathogenicity in one gene; and the
scale's weakness is stated by its own authors, including the circularity of
calibrating against controls that may themselves have been classified on
splicing data.

**Records (12).** VAR-286, VAR-287, VAR-291 to VAR-295, VAR-305, VAR-312,
VAR-324, VAR-325, VAR-327. Clause-class: VAR-286, VAR-293, VAR-305.

**Budget 402.** New section.

**Trap.** VAR-291 to VAR-294 are **not independent of the recommendations they
calibrate**: four of six byline names and both affiliations recur, anchored in
VAR-291's note. VAR-293's stronger reading — that the calibration is circular —
is this project's reading and the chapter owns it in its own voice or leaves it;
VAR-327 is the explicit circularity check and the pruning of the reference set
that the headline likelihood ratios do not show, applied only outside the
canonical dinucleotides. VAR-292's four middle-band estimates are the ones those
authors judge too uncertain to use. VAR-312 is the direct counterweight: a
diagnostic laboratory publishing in the same period declining to use any
threshold, and its one scoped figure belongs to the variant-carrying allele.
VAR-295 was corrected and is **not** calibrated the same way as VAR-291.
VAR-324 and VAR-325 show prediction, measurement and the standing classification
disagreeing for canonical splice-site variants; lead 92 records that three of
this group's figures restate that group's own earlier study, whose primary was
not read.

---

### 23. `sec-assay-limits` — Decay removes the transcript to be read — NEW

**Argues.** Four things bound what a clinical RNA assay can see, and each is
measured: the transcript is read in part rather than whole; the tissue has to
contain it, and blood fails where fibroblasts do not; the variant class that
most needs observing triggers the decay that removes it, with inhibition
sometimes enriching the aberrant transcript several-fold and sometimes changing
nothing; and the construct that replaces an unassayable tissue often yields
nothing to interpret.

**Records (13).** VAR-028, VAR-029, VAR-030, VAR-031, VAR-288, VAR-310,
VAR-311, VAR-313, VAR-314 to VAR-317, VAR-326. Clause-class: VAR-028, VAR-030,
VAR-288, VAR-316.

**Budget 422.** The stub's three-constraints paragraph and its allele-specific
paragraph, measured at 116 and 49 words, arrive here; the tissue sentence inside
the first is rewritten and its citation changes.

**Trap.** **VAR-029's source was replaced wholesale.** The stub rests the
fibroblast-against-blood sentence on a review; the record now rests it on the
primary, which gives the comparison as a share of the cases that study solved
where both tissues had been sequenced, and **the abstract never gives that
group's size**. VAR-326's framing was corrected: read length has **not** been
shown to supply the complete transcript structure the recommendations call
missing, and VAR-028 and VAR-326 do not meet — if the chapter sets them side by
side it does so in its own voice. VAR-316 is the generalisation that is awkward
for any scheme reading strength off an aberrant fraction, and it is the authors'
generalisation from five cases. VAR-315 is the case where inhibition changed
nothing and the authors' explanation for it. VAR-310 is abstract-only and shares
its single line with VAR-307 in W8. VAR-313's construct-failure figure is this
group's earlier work restated, as lead 92 records. VAR-031's byline shares two
names with the atlas records of W1 and W3, and the judgement that this makes
them dependent is kind 3.

---

### 24. `sec-lab-concordance` — Laboratories disagree, then mostly agree — NEW

**Argues.** Disagreement between laboratories classifying the same variants has
been measured with denominators: most shared interpretations were concordant,
most of the discordance was removable by reassessment against current criteria
and by sharing internal data, a residue survived with medically significant
differences in it, and where differences persisted the laboratories had the same
data and attributed the difference largely to how functional and population
evidence were applied.

**Records (6).** VAR-318 to VAR-323.

**Budget 228.** New section.

**Trap.** VAR-318's note is explicit: this is **not** a measurement of
disagreement about RNA evidence and the chapter must not present it as one — it
is across all variant types. Lead 56 records that no such RNA-specific
measurement with a denominator was found, so that absence belongs to the author
with the search named, or is not written. VAR-321's two percentages are shares
of one subset, the resolved variants whose reason for disagreement was
documented, and the two halves of that record sit on different denominators.
VAR-323 was corrected: the downgrade rested on five grounds and **only the last
was the assay**, so the case is not an assay-design story. This study shares
three names and an affiliation block with the recommendations in W8's `sec-vus`.

---

### 25. `sec-cleared-tests` — A cleared expression test is for prognosis — NEW

**Argues.** What a cleared RNA test is cleared to do is narrower than its
reputation: the regulated indications are prognostic, one clearance states in
terms that the device is not for diagnosis, not for predicting response and not
for selecting therapy, the clearances rested on archived tissue rather than a
prospective trial and reached the market by equivalence to a predicate, and the
two randomised trials in this literature tested a treatment decision rather than
a test — one of them on an assay that never went through device review at all.

**Records (22).** VAR-032, VAR-401 to VAR-409, VAR-442 to VAR-451, VAR-456,
VAR-457. Clause-class: VAR-402, VAR-408, VAR-447, VAR-448.

**Budget 764.** The stub's PAM50 paragraph, measured at 44 words, arrives here
and is patched; the clause calling the assay a recurrence-risk and
intrinsic-subtype test is cut from inside it.

**Trap.** **The stub's "CE marked" and "intrinsic-subtype" both come from the
maker's own development paper and neither is in a regulatory document.** Lead 72
records that the EU sources were searched and no document was found; lead 73
records that the words "intrinsic subtype" appear nowhere in the clearance, and
VAR-402 is the record that says what the device is not for. VAR-032's byline and
first affiliation are cited because this is a developer verifying its own
product. **VAR-449 bounds the whole section**: the most used of these assays is a
laboratory-developed test that never required approval, so there is no
both-cleared-signatures framing to be had, and VAR-408's note says the chapter
**must not pair the 21-gene trial with a clearance**. VAR-442 and VAR-443 are
abstract-only and whether anyone on that trial's byline works for the company
cannot be settled from this corpus, **so neither independence nor its absence
may be asserted**. VAR-444's trial was built on the band where the test was
least informative, so the test's own uncertainty defined the trial population.
VAR-447 is a scoped absence the chapter can use — no prospective comparison of
the five assays against one another — and is **not** a claim that they have
never been compared, retrospective comparisons existing and one being cited
inside a clearance. VAR-456 is a review and **no sentence may treat it as a
regulatory source**: its risk bands are a different test's and its clearance
numbers are not the predicate list. VAR-403's risk bands are two or three
according to nodal status, not a fixed three. VAR-407's predicate chain and
VAR-449's note disagree with any sentence making one of these tests the
predicate for the other.

---

### 26. `sec-fusion-assays` — Fusion detection changes the diagnosis — REVISE

**Argues.** Fusion detection is where RNA changes a diagnosis rather than
annotating it, and the records give both the gain and the cost: a multicentre
cohort changed the pathological subtype for one share of its patients and
confirmed or refined the diagnosis for a further share, each share with its own
denominator, the RNA panel's agreement with DNA panels over shared targets is
high, detection is
bounded by how much fusion transcript is there, panel design rather than assay
sensitivity accounts for missed fusions, laboratories running different panels
agree only partly, and the false-positive burden before filtering dwarfs the true
calls.

**Records (17).** VAR-034, VAR-035, VAR-036, VAR-412 to VAR-425. Clause-class:
VAR-420.

**Budget 628.** The stub's two `sec-clinical` fusion paragraphs, measured at 107
words together, arrive here; the DNA-only clause inside the second is
rewritten.

**Trap.** **VAR-415 is the record the review found calling an assay
independent.** Its document carries every byline name under one affiliation line,
the company that offers the assay, and writes about the assay in the first
person; the claim now says so. **No sentence may present that confirmation as
orthogonal or independent**, and the count of names in the byline is this
project's count, not a figure the document prints. Two further bounds from the
same note: the assay is an unapproved laboratory-developed test, and its figures
are **not interchangeable with VAR-412's**, being a single-gene comparator
against a three-method composite and calls confirmed against gene-by-sample
outcomes. **VAR-412 to VAR-414 are the
pre-selected arm.** The approved panel's accuracy was measured against a
three-method composite, and one of its two sample groups entered the study
because the assay under test or its predecessor had already called those samples
positive; the unselected arm made no false-positive calls and the enriched arm
made four, on material the assay itself nominated. The two arms' counts are
**not interchangeable and must not be averaged**, and any raw false-positive
figure names its arm. VAR-035's rates are computed over the genes the two panels
share, which lead 74 records, and the counts behind them are in a supplementary
table. VAR-423's denominators are small — a handful of DNA-only calls, fewer
tested — and **the chapter must not cite that pair as two results**. VAR-424's
second subgroup has no count and no group size anywhere, and its two subgroups
**cannot be shown to be the parts behind** VAR-034's whole-cohort figure.
VAR-036's share is given without ever saying how many specimens were in the
group. VAR-417 and VAR-418 are abstract-only and are a partner activity to
VAR-437, VAR-438 and VAR-453 in W11, nine shared names; VAR-425 shares five
names and a first affiliation with VAR-427, VAR-439 and VAR-440 in W11.
VAR-421's precision figures are per caller-consensus level and per filtering
state, so no single precision figure exists for that pipeline.

---

### 27. `sec-approved-splicing` — One approved panel, one splice variant — NEW

**Argues.** Isoform-level reporting has barely entered approved practice: the
most comprehensive approved pan-cancer panel detects splice variants in one
gene, on a validation of sixteen samples; one approved route to a splicing
biomarker infers the splicing consequence from DNA without measuring a
transcript; the panel's own gates decide whether any RNA result is returned at
all; and one clinical assay whose result is a single transcript form reports it as
positive or negative.

**Records (15).** VAR-410, VAR-411, VAR-426, VAR-429 to VAR-436, VAR-452 to
VAR-455. Clause-class: VAR-429, VAR-434, VAR-452. Route-only: VAR-410, VAR-411,
VAR-430, VAR-432.

**Budget 364.** New section, and four of its fifteen records add no words
because chapter 9 `@sec-frozen-device` already prints them: the one-splice-gene
content, the not-conclusive-or-prescriptive statement and the
calling-by-subtraction rule. **This section points at that section rather than
restating it.**

**Trap.** **VAR-452 is the review's score-of-one finding.** The splice gate is a
score of 1 built up a tenth at a time, one step per supporting read, to a
ceiling of 1 — so it is a demand for ten reads and **not a binary flag**, and
the chapter's own notes file had built a characterisation of binary,
single-junction reporting on the opposite reading. The same note adds that the
two RNA gates count reads differently, the fusion rule deduplicating and the
splice footnote saying nothing about it, so **no sentence may rank one gate
against the other**, and that what is all-or-nothing here is the approved
reporting scope of VAR-430 and VAR-431, not the threshold. VAR-452's gates are
analyte-level, where the sample passes and the single event goes unreported,
which is a different thing from VAR-429's sample-level gate that fails the whole
RNA report. VAR-431's agreement figures come from three positive and
thirteen negative samples with confidence intervals starting in the forties and
seventies. VAR-436's ineligible fraction is high for a blood-based assay and the
abstract does not say why, so **it must not be read as an assay failure rate**.
VAR-426's attrition and the dropout rates in `sec-clinical` are different
things, as VAR-427's note sets out: the comparable figure is the sequencing
failure share alone. VAR-434's device counts its content two ways and the gene
figure in its indication is not the set in which it detects rearrangements.
VAR-455 is a review read as an abstract-only record, cited only to identify what
the assay measures, and its word is "promising", not established. VAR-453 shares
at least nine names with VAR-417 and VAR-418 in W10.

---

### 28. `sec-clinical` — Transcriptomes in the clinic — REVISE

**Argues.** The honest statement of adoption comes from a company validating its
own assay, which calls RNA sequencing the standard way to measure fusions while
saying in the same sentence that clinical adoption remains limited; and the
operational records say why it is not the binding constraint — the transcriptome
is the cheap half of a combined workflow, turnaround fits the care pathway,
specimens drop out at low rates — while RNA integrity is a rule that decides
whether a patient is tested at all and reporting is not standardised.

**Records (8).** VAR-033, VAR-427, VAR-428, VAR-437 to VAR-441.

**Budget 304.** The stub's adoption paragraph, measured at 44 words, lifts here;
its closing passage, measured at 45, is rewritten.

**Trap.** VAR-033 is a company's own validation of its own assay, every author
at that company, cited here only for its statement about the field; the chapter
may use the statement and **may not present the source as a disinterested
observer**. VAR-440 is the share of a combined genome-plus-transcriptome
workflow, so it is **not the cost of running a transcriptome alone** and it
assumes the genome's flow cell is already paid for. VAR-437 and VAR-438 cannot
be set beside the ring study of W10 as independent evidence, nine names being
common; VAR-427, VAR-439 and VAR-440 are one group's work with VAR-425 in W10.
VAR-428's integrity thresholds are a national pilot's decision rule, and the
trial that followed set a different cut-off from the one the pilot measured.
**The chapter's closing sentence in the stub is now wrong**: it says what the
methods lack is a standardised path from an RNA observation to a classification
code, and `sec-vus` and `sec-rna-calibration` show that path written down and
calibrated. What the records support instead is a close about the asymmetry
between the two halves of the chapter — a clinical literature that calibrated its
evidence and a QTL literature whose fractions are still properties of their
estimators — and that sentence is the author's, in the book's voice.

---

## Which sections a writer must write, and what can be lifted

Every section is written from the records. This table says which of the stub's
1,857 words of section bodies a writer may carry across, where the stub's own
text is a defect, and what must be cut. **A passage marked LIFT is reviewed
prose and must not be redrafted; a passage marked PATCH keeps its sentences and
makes only the named edit.**

| stub passage | words | writer | verdict |
|---|---|---|---|
| Opening, paragraph 1, "A GWAS finds places… works less often than its popularity suggests" | 47 | orch | LIFT. The book's own voice, no citation. |
| Opening, paragraph 2, the mediated-expression figure | 51 | orch | PATCH. Add the average over traits and name the error term (VAR-003); send the estimand bound to `sec-mediation-limits`. |
| `sec-coloc-gap` heading, "Most GWAS loci lack an expression explanation" | — | W1 | CUT. VAR-004 says that does not follow from the two proportions. |
| `sec-coloc-gap`, the nominated-gene audit, two paragraphs | 88 | W1 | PATCH. Add the second denominator (VAR-001). |
| `sec-coloc-gap`, "The explanation is not a shortage of eQTLs" | 40 | W1 | PATCH. The share is of the genes within 1 Mb of a GWAS locus, not of all candidate genes (VAR-002). |
| `sec-coloc-gap`, "The best-powered resource gives the same picture… largest multi-tissue dataset available" | 56 | W1 | CUT. Three defects in one paragraph: a struck judgement, an inference VAR-004 forbids, and a preprint read as published. |
| `fig-coloc` caption | 44 | orch | PATCH. Its non-stacking sentence is exactly VAR-004's limit and stays. But "Two views of the same gap" puts the audit's gene proportion and the atlas's association proportions in one frame, which is what VAR-102 forbids; the caption must name each panel's denominator or the panels must be separated. |
| `sec-qtl-position`, "Splicing QTLs are not a relabelling…" and the position paragraph | 48 | W3 | LIFT. |
| `sec-qtl-position`, "Where a gene has both… says little about the other at the same gene" | 52 | W3 | CUT. VAR-008 reports the odds of one class colocalising given the other. |
| `sec-qtl-position`, the overlap paragraph | 63 | W3 | PATCH. Add VAR-178's phenotype explanation in the same sentence. |
| `sec-qtl-position`, the allelic-expression paragraph | 58 | W3 | PATCH. Give the median correlation (VAR-024), and say the source is a preprint: this paragraph names the atlas and does not. |
| `sec-sqtl-finds`, the lymphoblastoid paragraph | 49 | W3 | PATCH. Drop "made early" or own it in the book's voice (VAR-005). |
| `sec-sqtl-finds`, the brain paragraph | 66 | W3 | PATCH. "Genes", not "splicing QTLs", plus the 9,389 denominator (VAR-009). |
| `sec-sqtl-finds`, the gene-discovery and arthritis paragraphs | 79 | W3 | PATCH. Add the MHC exclusion (VAR-013). |
| `sec-how-much`, "The case above is easy to overstate" | 16 | W5 | LIFT. |
| `sec-how-much`, the enrichment paragraph | 40 | W5 | PATCH. Add the consortium's matched reanalysis; the per-variant inference weakens with it (VAR-006). Preprint-anchored and unmarked in the stub. |
| `sec-how-much`, the consortium's cautious reading | 46 | W5 | PATCH. Add the joint analysis (VAR-007). Preprint-anchored and unmarked in the stub, and it opens "The consortium's own reading", which `ALLOCATION.md` says must not read as the published paper. |
| `sec-how-much`, the blood partition paragraph | 58 | W5 | PATCH, not LIFT. Pinned here by `13-accounting.qmd:60`, which marks the source a preprint; this paragraph does not, and `check_style` will not catch it. |
| `sec-how-much`, "The literature does not agree… it is unresolved" | 65 | W5 | CUT. Wrong sides (VAR-015, VAR-037). |
| `sec-how-much`, "Per variant, splicing QTLs are at least as informative…" | 25 | W5 | CUT. VAR-233 and VAR-234 state the reversal and the matched reanalysis properly. |
| `sec-isoform-qtl`, the opening and the pointer to `@sec-gtex-lr` | 32 | W6 | LIFT. The pointer is right and VAR-016 is route-only. |
| `sec-isoform-qtl`, the two configurations | 56 | W6 | PATCH. Add the isoform and gene counts (VAR-017). |
| `sec-isoform-qtl`, the mechanisms paragraph | 36 | W6 | PATCH. Add that promoters are the weaker signal (VAR-022). |
| `sec-isoform-qtl`, the whole-blood paragraph | 64 | W6 | PATCH. Say what a sentinel is and that the phenotype is a ratio (VAR-019, VAR-381). |
| `sec-isoform-qtl`, the poly(A) paragraph | 39 | W7 | MOVE to `sec-apa-qtl`, then PATCH with the panel size and the de novo calling. |
| `sec-isoform-qtl`, the cancer-association paragraph | 96 | W7 | MOVE to `sec-isoform-twas` and REWRITE. All three figures misstated (VAR-260 to VAR-262). |
| `sec-isoform-qtl`, the per-variant caution | 68 | W6 | LIFT, and own the correction's direction in the book's voice (VAR-018). |
| `sec-isoform-qtl`, "More associations is not automatically more signal" | 20 | W6 | LIFT. VAR-257 is its anchored support. |
| `sec-vus`, the opening and the six-codes paragraph | 74 | W8 | PATCH. The records read the preprint; VAR-282 bounds what may be said about the two versions. |
| `sec-vus`, the two projection paragraphs | 118 | W8 | MOVE to `sec-reclassification`, then PATCH with the single affiliation and the upper bound (VAR-025). |
| `sec-vus`, the three-constraints paragraph | 116 | W9 | MOVE to `sec-assay-limits`. The tissue sentence inside it is REWRITTEN and its citation changes (VAR-029). |
| `sec-vus`, the allele-specific-expression paragraph | 49 | W9 | MOVE to `sec-assay-limits` and LIFT. |
| `sec-clinical`, the PAM50 paragraph | 44 | W10 | MOVE to `sec-cleared-tests` and PATCH. Cut "CE marked" and "intrinsic-subtype" (leads 72, 73); add the cleared indication (VAR-401, VAR-402). |
| `sec-clinical`, the two fusion paragraphs | 107 | W10 | MOVE to `sec-fusion-assays` and PATCH. The DNA-only clause is rewritten with its denominators (VAR-423). |
| `sec-clinical`, the adoption paragraph | 44 | W11 | LIFT, and do not call the source disinterested (VAR-033). |
| `sec-clinical`, the closing passage | 45 | W11 | REWRITE. Its premise is overtaken by `sec-vus` and `sec-rna-calibration`. |

**Every word of the stub is in that table**, which is how it was checked: the 35
rows measure 1,999 words and the stub's prose paragraphs measure 1,999. The
verdicts sum, by script over the same paragraph indices, to **368 LIFT, 1,292
PATCH, 198 CUT and 141 REWRITE** (the blood-partition paragraph moved from LIFT
to PATCH when the preprint gap was found, which is the only difference from the
first count). MOVE is an annotation on a row, not a fourth
verdict: 613 of those words change section, and each carries its own verdict
with it.

**For a writer, what that means.** No section is written from nothing except the
twenty-one new ones. Of the seven sections that exist, six keep most of their
sentences under PATCH discipline — reviewed prose, carried across unchanged
except for the named edit — and only four passages in the whole stub are cut
outright. The four are listed above with their measured lengths, so a writer can
measure them rather than inherit this plan's estimate.

---

## Promotion requests

Document-scoped, so a research pass can anchor them:

1. **That the published abstract of the GTEx v8 release carries no counts**,
   which is the fact the ruling rests on and which five sections' traps state.
   It is in leads 27 and 64 and in several notes, not in a claim.
2. **The number of genes the sarcoma cohort's two panels share**, which lead 74
   records as sitting only in a figure caption. Without it VAR-035's rates have
   no stated scope in the prose.
3. **The threshold and the arm behind the 0.464 true false discovery rate**
   (VAR-347), which lead 90 puts in a figure caption.

Not promotable, and needing an author sentence that names the search:

4. **That no measurement of inter-laboratory disagreement specifically about RNA
   or splicing evidence, with a denominator, was found** (lead 56). Without it
   `sec-lab-concordance` prints an all-variant-types figure in a chapter about
   splicing evidence and a reader will take it for the RNA-specific one.
5. **That no study measures what fraction of the colocalisation gap
   context-specific or cell-type-resolved mapping closes on one denominator**
   (lead 19). This is the question `sec-context-qtl` and `sec-celltype-qtl`
   exist to answer and cannot.
6. **That no clinical assay reporting an isoform ratio or a percent-spliced-in
   as its result was found** (lead 78). It is the sharpest form of the chapter's
   fourth argument and it is an absence over the whole corpus.

**One prerequisite before any bibliography build, which belongs to the
orchestrator and not to a writer.** Sixteen records in this file still carry the
literal `RESOLVE_FROM_DOI` in `source.journal`, and VAR-029 carries it in
`source.authors` as well: VAR-029, VAR-118, VAR-134, VAR-149, VAR-150, VAR-151,
VAR-166, VAR-167, VAR-185, VAR-191, VAR-192, VAR-197, VAR-198, VAR-199, VAR-204
and VAR-276. They are the abstract-only published records, which carry no
`journal` key for a corrections pass to read, so the field was left for
`scripts/resolve_metadata.py` as SCHEMA requires. `corrections/B-REPORT.md`
records that `build_bib.py` has no placeholder handling, so **if the resolver is
not run first the placeholder reaches `references.bib`**. The affected sections
are spread across six writers, so no writer can be asked to notice it.

And one for the orchestrator, from the ruling itself: **the undeclared
cross-block overlap it names** — the atlas byline carrying the first author of
the records at VAR-227 to VAR-232 and two further names — is declared nowhere,
because seven reviewers each worked one id range. It bears on `sec-how-much` and
`sec-mediation-limits`, and the ruling asks for one pass whose only job is the
cross-block author matrix.

---

## What this plan decided against

- **Splitting the clinical block by source series rather than by argument.** The
  five clinical-interpretation sections share eight series between them, so any
  thematic split leaves dependence crossing writer groups. The crossings are
  named in the traps on both sides instead, because the alternative is sections
  organised by paper, which is not an argument.
- **Giving `sec-apa-qtl` the glossary's existing pointers.** The glossary sends
  `apaQTL` to two sections, and the honest fix is one line of assembly in
  `99-glossary.qmd` rather than keeping poly(A) material in a section whose
  argument is about position.
- **Moving the eleven GTEx records onto the published DOI.** The ruling forbids
  it until someone reads the published version and re-anchors, and the published
  version in this corpus is an abstract with no counts.
- **Treating `sec-cleared-tests` as out of scope.** Its 22 records are
  gene-level prognostic signatures and none of them is isoform biology. They
  stay because they are the measured contrast that makes the fourth argument:
  what regulated RNA testing is allowed to claim, against what it reports about
  splicing.

## Where I judged the brief wrong

- **The brief says 366 records were "all read against their sources across seven
  review blocks".** The review covered 355. Eleven records postdate it and are
  listed above; six of them carry dependence findings the chapter leans on and
  none has been read by a reviewer.
- **The brief says "across all 366 records every number sits on a cited line
  with the right denominator".** `SUMMARY.md` says that of 355 records **with
  two exceptions**. The exceptions are not identified in the summary, so the
  claim is "every number but two", and the sections whose notes record a
  corrected arithmetic reading — VAR-360's four shares that do not sum, VAR-371's
  two figures that do not reconcile, VAR-162's two counts that do not add to
  their own total — are where a writer should expect to meet them.
- **The brief says `check_style.py` caps headings at no length cap (the orchestrator's brief invented one; the gate has none).** It does
  not; `check_headings` tests first person, banned vocabulary, em dashes, Wh-
  openers and repeated first words only. The 28 headings above satisfy the 50
  character rule anyway, and the longest is 43.
- **The brief lists the heading rules without the em-dash ban**, which the gate
  does enforce. No heading above uses one.

---

## Checks run

- `python3 scripts/verify_claims.py research/10-variants-qtl.yml` → **366 claims
  checked, 0 with problems.** Every quote verifies byte-exact, as the brief says.
- Routing built by script from explicit id lists, never by matching topics:
  **366 records in the file, 366 in `by_id`, no duplicate routing, both set
  differences empty.** The file has 347 distinct topics for 366 records and 340
  of those topics are used once, so chapter 7's substring approach had nothing to
  match on here even if it were sound.
- **28 sections, each in exactly one of 11 writer groups**, asserted by script;
  93 leads all routed, dropped or shared, with four dropped and a reason
  recorded for each.
- `python3 scripts/writer_input.py 10-variants-qtl research/drafts/ch10/routes.json <scratch>`
  → exit 0, **eleven files, one per writer**, record counts 28, 36, 28, 42, 39,
  36, 41, 23, 31, 39, 23.
- `grep -rn "@sec-" chapters/` → five identifiers in this chapter are linked
  from elsewhere and all five survive; `sec-ancestry` is chapter 9's and is not
  reused.
- The 28 headings run through `check_headings` from `scripts/check_style.py` →
  no failures, two Wh- openers against a cap of two, longest heading 43
  characters.
- **Every figure in an `Argues` or `Trap` line was checked by script** against
  the claim, topic and note text of the records routed to that same section: 21
  figures checked, 0 not found. **This check is unsound and its result means
  less than it appears.** Including the note text in the haystack means a
  note-only figure passes, and a note is not citable. The check establishes only
  that a figure is somewhere in the record set, not that a writer may print it.
  A sound version searches `claim` and `topic` alone. Record ids, lead numbers and section identifiers
  were excluded from the check.
- **Every `Records` line was checked by script against `routes.json`**, ranges
  expanded: all 28 agree exactly, with no record named in a section it is not
  routed to and none omitted.
- The lift table's verdicts were summed by script over the stub's paragraph
  indices, and the 35 rows cover all 1,999 words of the stub's prose. No number
  in the lift table or in a `Budget` line is an estimate; each is a measured
  word count, which is `PLAN2-DEFECTS.md` items 3, 11 and 16.
- **Every lead's routing was checked by script against the records the lead
  names**: for all 93, the writer who gets the lead holds at least one record
  that lead mentions. That check moved nine leads between sections, sent one to
  `_all` and found three stale, which are now in `leads_dropped` with their
  reasons. They were originally routed from 150-character previews, which is
  the mistake the check caught.
- **Preprint counts per section were printed by script**, not counted by hand,
  after a hand count in an earlier draft of this plan named the wrong sections.
- `Argues` and `Trap` lines were grepped for number words and superlatives as
  well as numerals, because the numeral check cannot see them. That found one
  real error of mine, a minority stated as "most", and six evaluations of my own
  presented as the records' ("firmest", "most popular", "largest", "smallest
  cohort", "the one comparison", "several times"), all removed or attributed.
- The nine records this plan leans on hardest had their **full notes read**,
  not the regex-filtered extract the first draft's traps came from: VAR-015,
  VAR-037, VAR-116, VAR-157, VAR-278, VAR-357, VAR-377, VAR-415 and VAR-452.
  Four traps changed as a result, and `sec-how-much`'s `Argues` changed with
  them.
- The nine bibkeys this file shares with other chapters were resolved by
  **reading the other chapters' sentences**, not by counting citations: one is a
  live restatement risk, three need a pointer, five are already route-only or
  unaffected.
