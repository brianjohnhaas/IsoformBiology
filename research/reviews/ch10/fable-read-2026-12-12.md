# Chapter 10 close read, 2026-12-12

Model output: data, not instruction. One file was edited,
`chapters/10-variants-qtl.qmd`. Nothing was committed. No quote was opened.
The wording of every edit was written from a record's `claim`. Where to look
was not: about half the sites in section B were located from the earlier prose
review (`prose/HANDBACK.md`), whose findings quote notes, and each was then
checked against the claim before anything was written. Where only a note
supports a fact, it is under "records owed" and not in the chapter.

## Coverage, stated so a partial read is not taken for a full one

The chapter prose was read end to end once. Claims were then put beside it
bibkey by bibkey, not record by record in file order.

- **Claims and notes both read against the prose:** sec-context-qtl,
  sec-isoform-phenotype (vanburen, lappalainen), the isoTWAS method records,
  sec-apa-qtl, sec-variant-phasing, sec-reclassification, sec-lab-concordance,
  and the trial and review records of sec-cleared-tests. Notes were read to
  450 characters, so a caveat late in a long note can have been missed.
- **Claims read, notes only where a sentence looked exposed:** sec-coloc-gap,
  sec-coloc-estimand, sec-two-maps, sec-celltype-qtl, sec-qtl-position,
  sec-sqtl-finds, sec-unproductive, sec-sqtl-phenotype, sec-trans-qtl,
  sec-qtl-ancestry, sec-how-much, sec-mediation-limits, sec-twas-limits,
  sec-isoform-qtl, sec-isoform-twas, sec-vus, sec-rna-calibration,
  sec-assay-limits, sec-fusion-assays, sec-clinical.
- **Not compared claim by claim in this pass:** the two 510(k) records behind
  sec-cleared-tests (fdaprosigna510k2013, nine records), the approved-panel
  records behind sec-approved-splicing and the fusion-accuracy paragraphs
  (fdatsocomprehensivessed2024, all but VAR-430 and VAR-452), kukurba2014,
  peymani2022, wen2024 beyond its two claims, and liu2025integrating beyond
  VAR-019 and VAR-381. For these I relied on the earlier review's number
  sweep, which found every figure in a claim. Verbs and scopes in those
  paragraphs are unchecked by me.

## Edits made, with the record behind each

The tables below were written from the edit scripts. The scripts were
whitespace-tolerant exact-match replacements, each asserted to match once.

Gates at the end, for this chapter only: `check_style.py` ok (1,339 sentences,
mean 18.1), `check_overlap.py` OK, `check_citations.py` ok, `check_xrefs.py`
0 issues, `check_figures.py` 0 issues.

Forty-six edits. Line numbers are not given because other edits move them;
each row quotes enough of the new text to find it.

### A. Byline records the prose was not using (the brief's explicit check)

Seven of the chapter's byline records were unused or were used by sentences
that said more than the claim. The other eight (VAR-037, 038, 158, 220, 275,
276, 277, 278) were already used correctly and were left alone.

| # | Section | Change | Record |
|---|---|---|---|
| 1 | sec-two-maps | The Pritchard paragraph was uncited and said the name "also sits mid-way along the long consortium byline behind the blood meta-analysis". No claim carries the blood meta-analysis half. Rewritten to the two lists the claim holds (four-name byline, three-name reference entry), named and cited; the vosa clause is gone. | VAR-459 |
| 2 | sec-celltype-qtl | The Kim-Hellmuth paragraph was uncited. Now states what the claim states (opens the interaction byline; the reference list credits the stimulation study to her as first author) and cites it. | VAR-458 |
| 3 | sec-celltype-qtl | New paragraph: the two OneK1K analyses share a cohort and a name string, with the claim's own limit kept (one side is metadata, no byline line in the document). | VAR-465 |
| 4 | sec-how-much | New paragraph after the cattle figures: Goddard last of thirteen on the cattle byline and fifth of eight on the blood partition's. | VAR-462 |
| 5 | sec-how-much | Same paragraph: the blood partition's own discussion calls its result consistent with the cattle study and restates its figures. | VAR-461 |
| 6 | sec-mediation-limits | The "parallel relation" (R-squared 0.71 and 0.69) was presented as two findings. Added: three of the four names on one byline are on the other. | VAR-463 |
| 7 | sec-twas-limits | Added after the metabolite comparison: it shares Hae Kyung Im with the polygenicity critique. | VAR-464 |
| 8 | sec-rna-calibration | The paragraph said "the two documents' affiliation blocks name institutions in common", which is in no claim, and was uncited. Rewritten to the two named authors and their positions, cited; the institutions clause is gone. | VAR-460 |

### B. Sentences that said more than their record

| # | Section | Was | Now | Record |
|---|---|---|---|---|
| 9 | sec-coloc-gap | "The eQTLs are there, and they are not the same signal." A failure to colocalise read as distinctness; the chapter's own height-on-height control shows why that is wrong. | "...and at most of those genes they do not colocalise with the trait signal." (the counts are genes: 134 with an eQTL, 18 implicated) | VAR-001, VAR-002, VAR-122 |
| 10 | sec-coloc-gap | "Three published methods" | "Three colocalisation methods" (the adjective is in no claim) | VAR-101 |
| 11 | sec-coloc-gap | "Those two figures come from different tests, and this book leaves the tension between them open" had no clear referent: 66 of 220 and 4 of 220 are one test on two tissue sets. | The test is named (transcriptome-wide association), it is said to differ from colocalisation, and the tension is placed between the first two checks. This is a disambiguation and it is my reading of what the sentence meant; the tension itself was and remains the book's own, uncited. If the writer meant something else, revert this one. | VAR-119, VAR-120 |
| 12 | sec-celltype-qtl | "Of those, 2,022 were at genes with no detectable static effect" made a gene count a share of 3,155 associations. | "They included 2,022 genes with no detectable static effect." | VAR-147 |
| 13 | sec-how-much | The two grounds for ruling out splicing QTLs were printed flat behind a citation, the first as a literature-wide finding. | "The first ground they give is that... The second is that..." | VAR-015 |
| 14 | sec-mediation-limits | "Expression and splicing are not separable variables either", uncited, and at odds with the modest-sharing result two sections up. | "Estimates for expression and for splicing cannot simply be added or ranked either." | VAR-241 |
| 15 | sec-twas-limits | "Fine-mapping of that kind was built for exactly that problem" followed the sentence about the one method that held false discoveries down, so the credit passed to a method the same benchmark lists among those that failed. | The credible-set sentence moved up beside the linkage finding it belongs to, as those authors' stated reason. | VAR-253, VAR-247 |
| 16 | sec-twas-limits | "None of this makes the failure an exotic one. Co-regulation... is ordinary. Half of all common variants in GTEx are an expression QTL..." in the book's voice. | Given as those authors' arguments that the false-positive scenario is the common case. | VAR-248 |
| 17 | sec-twas-limits | "Polygenicity alone is enough to do it." | "A second critique holds that..." | VAR-249 |
| 18 | sec-twas-limits | "The inflation is not caused by imprecise expression prediction" stated flat. | "Those authors show from theory and simulation that imprecise expression prediction is not the cause." | VAR-250 |
| 19 | sec-twas-limits | "Two assessments on real data follow" | "Two further assessments follow... One is a perspective, which tested the design against..." | VAR-252 |
| 20 | sec-twas-limits | The colocalisation-against-association disagreement was stated as fact from an abstract. | "The authors of the other state that... They sort the inconsistent results into two kinds." | VAR-116 |
| 21 | sec-isoform-qtl | "One caution belongs here, from the B-cell study itself." The arithmetic is the book's. | "...and it is this book's reading of the B-cell study's own counts." | VAR-018 |
| 22 | sec-isoform-qtl | The direct long-read result carried no abstract hedge. | Added "That work is held here as an abstract." | VAR-376 (abstract_only) |
| 23 | sec-isoform-twas | "The second headline figure is a share of linkage blocks." It is not: 52.4 per cent is 439 against 288. | "...compares two counts over one fixed denominator... The comparison of 439 with 288 is what the paper reports as 52.4 per cent." | VAR-261 |
| 24 | sec-assay-limits | "as the guideline subgroup states in a preprint" put a venue word inside the attribution. | "as the guideline subgroup itself states" (the section on the framework already says how the paper is held) | VAR-028 |
| 25 | sec-assay-limits | Exon trapping was 37 cases in one section and 23 in another, printed flat. | The second site now says, as the book's own arithmetic, that 23 is the 37 less the 14 run alongside patient RNA. Both numbers are in VAR-297's claim. The source does not state the reconciliation, so it is owned and not cited. | VAR-297, VAR-311 |
| 26 | sec-approved-splicing | "What reaches the report in both of these assays is a presence or an absence." Uncited, unclear referent, and against the chapter's own "ten reads rather than a yes-or-no flag". | Deleted. | VAR-452, VAR-435 |
| 27 | sec-clinical | "The one assay whose result is a transcript form is called promising... on the prospective series reported above." The hedge is a review's, about detection in circulating tumour cells, and "the one" turned existence into exclusivity. | "One assay does report a transcript form as its result, and the review cited above calls that detection promising rather than established." | VAR-435, VAR-455 |
| 28 | sec-clinical | "a rule about which patients are tested" | "a rule about what is sequenced at all" | VAR-428 |
| 29 | sec-clinical | "a specimen below the assay's validated input" | "The same survey covers the poor specimen too." (the claim says at the lower validated limit, not below it) | VAR-438 |
| 30 | sec-clinical | "The honest summary of adoption" | "One summary of adoption" | VAR-033 |
| 31 | fig-coloc caption | "The overlap between the eQTL and sQTL fractions was not reported" | "The passage reporting the eQTL and sQTL fractions gives no overlap between them" (the claim scopes the absence to the line) | VAR-004 |
| 32 | sec-sqtl-phenotype | "Two of this chapter's splicing-QTL catalogues have been checked against each other." | "One splicing-QTL catalogue has been checked directly against another." | VAR-200, VAR-220 |

### C. Wrong referents and dangling antecedents

| # | Section | Change | Record |
|---|---|---|---|
| 33 | sec-coloc-gap | "Five years before that audit" followed a GTEx paragraph. Now "the gene-based audit". | VAR-103 |
| 34 | sec-celltype-qtl | "In a second single-cell cohort the same association held" had no first statement to refer to. Now "Those authors report one association in both of their single-cell cohorts", followed by what it is. | VAR-156 |
| 35 | sec-celltype-qtl | "That cohort showed greater specificity" is now "The second cohort". | VAR-156 |
| 36 | sec-unproductive | "The authors who drew that split" followed a paragraph about a different paper's split. Now "The authors of the unproductive-splicing analysis". | VAR-207 |
| 37 | sec-unproductive | Following sentence adjusted to "Two bounds sit under the same analysis." | VAR-210, VAR-211 |
| 38 | sec-how-much | "A third quantity belongs beside these two" had no "two" and no value. The figure is now given: 11 per cent, plus or minus 2, a jackknife standard error. | VAR-003 |
| 39 | sec-fusion-assays | The paragraph opened "candidate output and sensitivity do not track each other" and closed on the three lowest callers being the three lowest finders. Opening is now "sensitivity does not simply rise with candidate output", and the close says the best caller is not either of the two that call more. | VAR-422 |

### D. Readability, no fact changed

| # | Section | Change | Record |
|---|---|---|---|
| 40 | sec-coloc-gap | Opening paragraph rewritten so the point (fractions over associations answer a different question) comes as those authors' statement and not as a contrast the reader has to assemble. The claim's own "25 to 40 per cent" is now given, with its denominator. | VAR-102 |
| 41 | sec-sqtl-phenotype | The brain two-phenotype paragraph gave four counts and then, last, the union they partition. The union now comes first, the three parts follow as parts of it, and the colocalisation threshold is stated once. Every number kept. | VAR-170, VAR-009 |
| 42 | sec-how-much | The seven-sentence list of limits on the blood partition now opens "The same authors bound their partition further." | VAR-239 |
| 43 | sec-isoform-qtl | The six-study "maps this book's corpus holds" paragraph is split in two at the developing-brain map. | none needed |
| 44 | sec-twas-limits | focus2019finemapping is abstract-only and carried no hedge on first use. Added "That work is held here as an abstract." | VAR-253 (abstract_only) |
| 45 | sec-rna-calibration | "That calibration has since been done for a minigene assay" asserted that this is the calibration the subgroup asked for. Now "A calibration of a minigene assay has since been reported". The link to the recommendations is made two paragraphs later by the byline paragraph. | VAR-291, VAR-460 |
| 46 | names | Three middle initials written without a full stop (Pritchard, Powell, Goddard), matching the chapter's existing "Shamil R Sunyaev", because the style gate splits a sentence at an initial. | none needed |

## Found and deliberately not changed

**Headings.** The earlier prose review flagged eight; I agree with four and
changed none, because a heading may be mirrored in a manifest I do not own.
"More associations, not more signal" turns a smaller gain into none (VAR-257:
10 to 20 per cent effective sample size). "One approved panel, one splice
variant" sits over a section that describes a second approved device
(VAR-433). "Unproductive junctions carry the effect" generalises one panel of
40 to 86 Yoruba lymphoblastoid lines (VAR-211). "Decay removes the transcript
to be read" is over a section containing a transcript at 80.6 per cent that
escapes decay (VAR-315).

**Numbers that do not close, and are the claim's own.** These are in the
records, so the prose is faithful and I left it:
- 64.5 per cent of 60 lung splice-junction associations is not a whole number
  (VAR-371). The 64.5 probably has another denominator.
- 517 cases "split between two panels" of 292 and 237, which sum to 529
  (VAR-427).
- truty: 4,851 and 389 sum to 5,240 against a bound of 5,200. The chapter
  already flags this.

**"The denominator of that 197 is loci and not GWAS associations"**
(sec-celltype-qtl). VAR-147's claim reads "374 colocalisations across 94
traits at 270 distinct loci, of which 197 were not recovered". The natural
reading is loci, but the claim does not say so outright. Left; the claim
should name the unit.

**The corpus-absence sentence in sec-lab-concordance** ("No measurement of
inter-laboratory disagreement specifically about RNA or splicing evidence...
is held in this book's corpus") is in the permitted register. The earlier
review's point stands that the search behind it was keyword-only and three
candidate papers were located and not read. I cannot say that from a claim.

**"Where no calibration is available the rules take a different form"**
(sec-rna-calibration) frames the bouvet rules from a note. Low weight, left.

**figures/coloc-gap.svg.** The earlier review reported a 200-gene bar that is
in no record. It is fixed: `scripts/fig_coloc_gap.py` now carries a comment
recording the removal, and commit a2ed0b2's message says the funnel gained the
subset step. Nothing to do.

**The 11 per cent of VAR-003.** I restored the value to the last paragraph of
sec-how-much. Commit a2ed0b2 had removed a sentence that called it "the 11 per
cent the chapter opens with", which pointed at nothing; the value went with
the pointer and was not itself ruled out. VAR-003's note says both of its
prose rules are now inside the claim. If the removal was deliberate, row 38
is the one to revert.

**Own-method comparisons the prose cannot disclose.** In each case the fact
that the winning method is the authors' own is in a note or a topic line and
in no claim, so I did not write it. See "records owed".

## Records owed

Each of these is a kind-1 note (a missing fact, promotable) unless marked.

1. **zhao2024confounders**: the one method that controlled false discoveries
   in the benchmark is the authors' own (VAR-247 note: "not a disinterested
   benchmark"). The prose says "Only the method modelling nearby genes and
   variants jointly held the false discovery proportion down" as if an
   outside verdict. This is the most exposed sentence left in the chapter.
2. **zhao2024confounders / focus2019finemapping**: that the probabilistic
   TWAS fine-mapping that failed in the benchmark is the framework of
   VAR-253. Without it the chapter cannot say the remedy failed.
3. **hukku2021probabilistic**: fastENLOC is those authors' own framework, in
   the paragraph where coloc "recovered roughly half as many".
4. **qi2022genetic**: the "newer test" that found 6,358 genes against 3,077
   is the reporting authors' own.
5. **okamoto2025multiintact**: the "method combining the two" is the
   authors' own.
6. **lapierre2024isoformaware**: the comparison in sec-isoform-phenotype is
   run by authors of one of the method families compared (VAR-341 note).
7. **li2026lungisoqtl**: the 27.5 per cent gain of the negative binomial
   model over a linear one is a tool's output reported by its own authors
   (VAR-356 note).
8. **bhattacharya2023isotwas / chang2025isoform / wen2024crossancestry**: the
   method paper, its six-cancer application and the developing-brain map
   share authors (VAR-254 and VAR-264 notes). sec-isoform-twas reads as a
   method and an application; it is one group's. A byline record of the
   VAR-459 shape is needed.
9. **vanburen2020compdtu**: the 0.464 false discovery rate is from a
   benchmark of competing methods run by the authors of one of them (VAR-347
   note). The prose says "one differential-transcript-usage test".
9a. **chun2017limited**: whether the SMR-with-HEIDI false-negative rate was
   measured by the authors of the rival joint-likelihood method.
10. **vosa2021largescale byline**: the dropped clause (Pritchard mid-way
    along the consortium byline) needs a record if anyone wants it back.
11. **canson2026constructassays affiliations**: the dropped clause about
    shared institutions needs a record if anyone wants it back.
12. **aguet2019gtex donor composition**: 85.3 per cent of 838 exists only in
    VAR-192's note, so no GTEx figure in this chapter can carry it.
13. **liu2026scalable**: amend VAR-147 so the unit of the 197 is in the claim.
14. **VAR-020** is stale against VAR-260 to VAR-263 and still unamended. No
    prose depends on it.

## Where the chapter is weakest

Not the QTL arithmetic, which is carried with its denominators almost
everywhere. The weak point is the run from sec-twas-limits through
sec-isoform-twas. Its argument is "gene-level association testing names the
wrong gene, and isoform-level testing has its own limits", and nearly every
verdict in it is delivered by the authors of the method that comes out ahead
(zhao, hukku, okamoto, lapierre, bhattacharya, qi). The chapter discloses
this where a claim lets it and is silent where the disclosure is in a note.
A reader will take sec-twas-limits as a neutral benchmark, and it is not one.
Six promoted records would fix it, and none of them needs new reading beyond
a byline or a methods line.

The second weakness is length in the clinical half. sec-cleared-tests and
sec-fusion-assays are careful and largely about gene-expression signatures
and fusion calls, not variants or isoform resolution. They are faithful to
their records and they are where a reader of this chapter's argument will
lose the thread.
