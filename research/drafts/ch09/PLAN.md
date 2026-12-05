# Chapter 9 section plan

**The chapter's argument.** A transcript catalogue is an editorial product. The
same coding loci have been published as carrying 38,157 alternative transcripts
and as carrying 140,066; one project assembled thirty million transcripts from
GTEx and shipped a reference holding a few hundred thousand; the same project's
own successive releases moved from about thirteen isoforms per protein-coding
gene to about five without new data. None of those differences is a
measurement. They are inclusion rules: what evidence a model must carry, how
complete it has to look, whether a plausible open reading frame is required,
and whether anything the project cannot vouch for is shipped anyway. The rules
are written down, and this chapter reads them.

Three consequences follow, and the chapter is built to carry them. **First, a
count is the output of a policy**, so two catalogues' numbers are not a
disagreement about biology until each one's rule is stated:
`sec-per-gene-counts`, `sec-what-counts-as-noise`, `sec-admission-rules`,
`sec-biotypes` and `sec-annotation-growth` carry this, and `sec-gencode-refseq`
is the case where two projects' rules are set beside each other on one genome.
**Second, novel is a relation between a transcript and one chosen reference**,
not a property of the transcript: `sec-what-novel-means` is the measurement,
`sec-novel-fraction` and `sec-reporting-choices` are the census that makes it
unavoidable, and `sec-encode4`, `sec-gtex-long-read`, `sec-curating-an-atlas`,
`sec-second-platform`, `sec-ancestry` and `sec-nonhuman` are the catalogues
whose novel fractions move with release, depth, threshold, classifier and
donor. **Third, the choice has a measured price downstream**, in what a variant
is called and in what a quantifier returns: `sec-variant-annotation`,
`sec-surplus-models`, `sec-isoform-count`, `sec-which-annotation`,
`sec-reads-astray` and `sec-quant-vs-id`. The clinical case for one transcript
per gene, and its cost, runs through `sec-mane`, `sec-mane-growth`,
`sec-conventions`, `sec-appris` and `sec-clinical-coverage`; what it takes to
admit anything at all runs through `sec-translation-evidence`, `sec-egasp` and
`sec-curation-audit`; the benchmarking that is supposed to arbitrate runs
through `sec-lrgasp`, `sec-benchmark-truth`, `sec-outside-benchmarks`,
`sec-tool-disagreement`, `sec-filtering` and `sec-validation`.
`sec-what-a-reference-is-for` closes with the question the counts leave behind.

**A fourth thing the chapter must say, and it is not optional.** Most of the
comparisons this chapter rests on are not independent. The paper that measures
GENCODE against RefSeq is first-authored by a GENCODE annotator. The annotation
that won a quantification benchmark ships inside the benchmarkers' own software
package. The four-rule selection benchmark was written by the authors of one of
the four rules. The consortium exercise's scoring engine shares five names with
the consortium. The cattle and chicken catalogues whose novelty differs tenfold
are one laboratory's two species. The brief that commissioned this plan counts
31 such dependences from the research pass; reading the promoted CAT-401 to
CAT-504 block, this plan routes 47 records that state one, of which 39 are
strictly a shared author line, a single laboratory or shared input data and the
other eight are a group defining, recommending or evaluating its own product.
The table at the end lists all 47, so the difference from 31 is visible rather
than argued. Either way they are now claims with their own sources, so a writer
can say it in the book's voice instead of implying it. They are routed to the
section holding the measurement each one qualifies, never pooled into an
independence section, and the table names every pairing. **A section that
states a comparison without its declared dependence is not finished.**

**What this plan is.** 38 sections in chapter order, nine writers, each writer
a contiguous block. Every one of the 406 records in `research/09-catalogs.yml`
is routed by id in `routes.json`; no substring matching on topics is used
anywhere. The six identifiers the chapter already has all survive: `sec-mane`
(linked from the glossary), `sec-gencode`, `sec-encode4`,
`sec-what-novel-means`, `sec-lrgasp` and `sec-per-gene-counts`. Three are
re-scoped: `sec-encode4` now holds ENCODE4 only, with GTEx split out beside it;
`sec-per-gene-counts` moves from the chapter's last section to its first,
because it is the thesis and not the summary; `sec-mane` keeps the glossary's
anchor and hands APPRIS to `sec-appris`. None of the 32 new identifiers
collides with an identifier in any other chapter, which was checked against
every `{#sec-...}` in `chapters/`.

**Headings.** Use the heading text and the `{#sec-...}` identifier exactly as
the table gives them, at `##`. The chapter's budget of two Wh- openers is
already spent, on `sec-admission-rules` and `sec-what-a-reference-is-for`, and
three headings already open with Novel, which is the per-word cap: a `###`
subheading may not open with What, Which, Whether, Why, How, Where, When, Does,
Who or Novel. `scripts/check_style.py` enforces both caps and will fail the
chapter.

**The opening.** The chapter opens with a short unnumbered passage of about 150
words, written by the orchestrator, on a catalogue as an editorial product. Do
not write an introduction. The framing records it draws on, CAT-046 and
CAT-047, are routed to `sec-what-a-reference-is-for`, which closes the chapter.


## The sections

| # | id | heading | records | words | writer |
|---|---|---|---|---|---|
| 1 | `sec-per-gene-counts` | Catalogue size is a policy choice | 7 | 250 | W1 |
| 2 | `sec-what-counts-as-noise` | CHESS discards most of what it assembled | 10 | 360 | W1 |
| 3 | `sec-admission-rules` | What a transcript must show to get in | 13 | 480 | W1 |
| 4 | `sec-biotypes` | A biotype is a decision about the evidence | 7 | 250 | W1 |
| 5 | `sec-translation-evidence` | Ribo-seq ORFs stayed out of the reference | 11 | 380 | W1 |
| 6 | `sec-gencode` | GENCODE grows by revision as well as addition | 8 | 300 | W2 |
| 7 | `sec-annotation-growth` | Annotation growth is a net figure | 14 | 510 | W2 |
| 8 | `sec-churn` | Deletion and reassignment between releases | 14 | 500 | W2 |
| 9 | `sec-gencode-refseq` | GENCODE against RefSeq: two policies | 13 | 400 | W3 |
| 10 | `sec-variant-annotation` | Variant calls depend on the transcript set | 16 | 520 | W3 |
| 11 | `sec-mane` | MANE names one transcript per gene | 12 | 400 | W3 |
| 12 | `sec-mane-growth` | Reading MANE's coverage figures | 10 | 290 | W3 |
| 13 | `sec-conventions` | CCDS and Ensembl Canonical beside MANE | 10 | 360 | W4 |
| 14 | `sec-appris` | APPRIS scored against proteomics | 12 | 380 | W4 |
| 15 | `sec-clinical-coverage` | ClinVar falls inside the principal transcript | 14 | 410 | W4 |
| 16 | `sec-egasp` | EGASP: the first measured shortfall | 11 | 330 | W4 |
| 17 | `sec-curation-audit` | Hand curation does not scale | 16 | 540 | W5 |
| 18 | `sec-surplus-models` | Unannotated transcription does not go missing | 8 | 270 | W5 |
| 19 | `sec-isoform-count` | Sibling isoforms as the suspected cause | 7 | 230 | W5 |
| 20 | `sec-which-annotation` | Annotation size and quantification accuracy | 9 | 290 | W5 |
| 21 | `sec-reads-astray` | Reads lost and reads spread thin | 11 | 380 | W5 |
| 22 | `sec-quant-vs-id` | Discovery and quantification pull apart | 7 | 230 | W6 |
| 23 | `sec-encode4` | The ENCODE4 long-read collection | 10 | 340 | W6 |
| 24 | `sec-gtex-long-read` | Two counts for one GTEx survey | 10 | 360 | W6 |
| 25 | `sec-novel-fraction` | Novel fractions across the catalogues | 12 | 370 | W6 |
| 26 | `sec-reporting-choices` | A novel count is a reporting choice | 13 | 420 | W7 |
| 27 | `sec-curating-an-atlas` | One cardiac atlas prices its curation rule | 9 | 340 | W7 |
| 28 | `sec-second-platform` | Second platforms and second donors | 13 | 400 | W7 |
| 29 | `sec-ancestry` | The annotation records who was sequenced | 12 | 420 | W7 |
| 30 | `sec-nonhuman` | Catalogues outside human | 11 | 360 | W8 |
| 31 | `sec-what-novel-means` | Novel means absent from one chosen reference | 8 | 290 | W8 |
| 32 | `sec-lrgasp` | LRGASP: length for structure, depth for abundance | 9 | 340 | W8 |
| 33 | `sec-benchmark-truth` | Four reference sets stood in for truth | 7 | 270 | W8 |
| 34 | `sec-outside-benchmarks` | Benchmarks outside the consortium | 10 | 360 | W8 |
| 35 | `sec-tool-disagreement` | Pipelines report different novel isoforms | 12 | 400 | W9 |
| 36 | `sec-filtering` | SQANTI filters as an inclusion rule | 15 | 500 | W9 |
| 37 | `sec-validation` | Novel isoforms taken to PCR | 8 | 290 | W9 |
| 38 | `sec-what-a-reference-is-for` | What a reference annotation is for | 7 | 230 | W9 |

38 sections, 406 records, 13750 words of budget.

## The writers

| writer | sections | records | words |
|---|---|---|---|
| W1 | `sec-per-gene-counts` + `sec-what-counts-as-noise` + `sec-admission-rules` + `sec-biotypes` + `sec-translation-evidence` | 48 | 1720 |
| W2 | `sec-gencode` + `sec-annotation-growth` + `sec-churn` | 36 | 1310 |
| W3 | `sec-gencode-refseq` + `sec-variant-annotation` + `sec-mane` + `sec-mane-growth` | 51 | 1610 |
| W4 | `sec-conventions` + `sec-appris` + `sec-clinical-coverage` + `sec-egasp` | 47 | 1480 |
| W5 | `sec-curation-audit` + `sec-surplus-models` + `sec-isoform-count` + `sec-which-annotation` + `sec-reads-astray` | 51 | 1710 |
| W6 | `sec-quant-vs-id` + `sec-encode4` + `sec-gtex-long-read` + `sec-novel-fraction` | 39 | 1300 |
| W7 | `sec-reporting-choices` + `sec-curating-an-atlas` + `sec-second-platform` + `sec-ancestry` | 47 | 1580 |
| W8 | `sec-nonhuman` + `sec-what-novel-means` + `sec-lrgasp` + `sec-benchmark-truth` + `sec-outside-benchmarks` | 45 | 1620 |
| W9 | `sec-tool-disagreement` + `sec-filtering` + `sec-validation` + `sec-what-a-reference-is-for` | 42 | 1420 |

Each block is contiguous in chapter order, so the joins a writer has to make are joins inside their own text.

## Section by section

### 1. `sec-per-gene-counts` — Catalogue size is a policy choice

**Argues.** The same coding loci have been published as carrying 38,157 alternative transcripts and as carrying 140,066, and one project's successive releases moved from about thirteen isoforms per protein-coding gene to about five without new data, so a catalogue's size is an editorial output and every number in this chapter arrives with its rule attached.

**Records (7), budget 250 words, writer W1.** CAT-041, CAT-042, CAT-120, CAT-210, CAT-211, CAT-377, CAT-453

**Trap.** Each count travels with its counting region and its release or it is not usable: CAT-042 and CAT-211 are on the primary chromosomes, and CHESS states its wider region only in a table legend (leads 64, 69). Do not average two projects' counts and do not pick a winner. CAT-453 is load-bearing: GENCODE, UCSC and RefSeq are not three independent products, because two of the three take RefSeq cDNA as pipeline input, so the 89 per cent three-way agreement on coding sequences is not corroboration. The funnel that produced the CHESS numbers is the next section; state the counts here and send the reader on.

### 2. `sec-what-counts-as-noise` — CHESS discards most of what it assembled

**Argues.** One catalogue assembled 30,467,424 transcripts and kept a small fraction of them, by a stack of thresholds and a domain-homology screen rather than by any assay, and it is the best documented inclusion pipeline in the chapter.

**Records (10), budget 360 words, writer W1.** CAT-371, CAT-372, CAT-373, CAT-374, CAT-375, CAT-376, CAT-380, CAT-381, CAT-390, CAT-488

**Trap.** This is a funnel of stated rules: CAT-374 says the primary evidence of function is presence in one experiment, and CAT-390 is the authors' own admission that transcripts called noise may be rarely expressed real isoforms. CAT-488 must be written and not left in a note: the justification for the rule opens by citing the same authors' own transcriptional-noise measurement, which is @sec-surplus-models. Noise here is a share of assembled models and not a share of expression; the quarter-of-transcription figure belongs to @sec-surplus-models and the two must not be run together. Lead 19 names two further filters read and not recorded, one of them a recurrence requirement across aggregated alignments.

### 3. `sec-admission-rules` — What a transcript must show to get in

**Argues.** Read side by side, the published admission rules of GENCODE, RefSeq, CHESS and the capture long-read project are tests of evidence and completeness rather than of biology, and they differ enough to make different catalogues out of the same data.

**Records (13), budget 480 words, writer W1.** CAT-161, CAT-164, CAT-165, CAT-166, CAT-167, CAT-168, CAT-169, CAT-170, CAT-171, CAT-172, CAT-173, CAT-174, CAT-455

**Trap.** GENCODE's level counts in CAT-161 belong to release 7 and are not current. CAT-169 and CAT-170 count opposite things, support present at one end and support absent at the other; the records say the two percentages are not comparable and must not be chained, and the 65 per cent is a rate of missing CAGE support, not of wrong annotation. CHESS's one-fifth length rule is stated and not tested (CAT-173). CAT-455 is the scope of CAT-164's curated shares, from the same line of the same paper: the 92.5 per cent covers the known subset and the status codes do not apply to the model records at all, which is why it does not contradict the 45 per cent MODEL share in @sec-gencode-refseq. The biotype that follows admission is the next section.

### 4. `sec-biotypes` — A biotype is a decision about the evidence

**Argues.** A transcript's biotype usually records what its evidence could not settle, the label is attached last and least confidently, and a gene's class is inherited from the labels on its transcripts.

**Records (7), budget 250 words, writer W1.** CAT-175, CAT-176, CAT-178, CAT-181, CAT-182, CAT-183, CAT-452

**Trap.** GENCODE's release statistics are tabulated by gene biotype and those figures live in @sec-annotation-growth; never put a gene-biotype count beside a transcript-biotype count without stating both rules (lead 7). CAT-181's counts of retained-intron and NMD models are CHESS's recount of a GENCODE release, not GENCODE's own, and CAT-180's note forbids dividing the one into the other. No source gives the share of any release carrying the processed_transcript biotype (lead 29), so the chapter cannot say how large that class is. CAT-452 is a cost the project cites rather than measures and states no count of affected models.

### 5. `sec-translation-evidence` — Ribo-seq ORFs stayed out of the reference

**Argues.** The one case where the field wrote its standard of proof down: a consortium made recurrence across datasets the admission test for translated open reading frames, 3,085 of 7,264 collapsed ORFs passed it, and the number GENCODE then annotated as protein-coding is counted in tens.

**Records (11), budget 380 words, writer W1.** CAT-191, CAT-192, CAT-193, CAT-194, CAT-195, CAT-196, CAT-197, CAT-198, CAT-393, CAT-454, CAT-474

**Trap.** Every class pass rate has its own denominator, six rates over six sets and not a partition of one (CAT-474), so no sentence may add them or read them as shares of one total. Failure to replicate is not falsity and the consortium says so (CAT-193). The 2.4 per cent PhyloCSF rate is argued by those authors to be hard to read in short coding sequences rather than a verdict (CAT-195), and its comparator is caption-only (lead 73). The 16-amino-acid floor is a convenience (CAT-194). CAT-196 carries two figures, ten ORFs annotated from the catalogue and fifteen more that became protein-coding over two years, and the line supports a denominator for the ten only: no sentence may give the fifteen one or add the two. Read as a preprint, and say so.

### 6. `sec-gencode` — GENCODE grows by revision as well as addition

**Argues.** GENCODE's own account of itself: hand curation first, then a supervised long-read workflow, a lncRNA surge in one release per species, a deliberately permissive coding-isoform policy, and a filtered view rather than a smaller catalogue.

**Records (8), budget 300 words, writer W2.** CAT-007, CAT-008, CAT-009, CAT-010, CAT-011, CAT-012, CAT-051, CAT-111

**Trap.** Every record here is the project describing its own work, and the prose has to say so in the book's voice rather than presenting it as a finding. CAT-009's 140,000 new models are the difference between two named releases and not a rate. TAGENE's quality claim is the project's characterisation, and no published agreement rate with manual curation exists (leads 34, 35); the measured audits are in @sec-curation-audit. CAT-111 orders two events the opposite way from the obvious reading, since the Primary subset became the default at one release and the transcript increase is reported for the next, so the chapter must not say the increase caused the switch. No quantitative projection of transcripts per gene exists in the corpus (leads 5, 55), so CAT-011's tens to hundreds is the only anchored statement of where this is going.

### 7. `sec-annotation-growth` — Annotation growth is a net figure

**Argues.** Counted the same way across releases, annotation rises, falls and loses models, and the figures that look like one growth curve are three series on three counting rules.

**Records (14), budget 510 words, writer W2.** CAT-053, CAT-113, CAT-114, CAT-115, CAT-116, CAT-117, CAT-118, CAT-119, CAT-141, CAT-142, CAT-146, CAT-179, CAT-180, CAT-421

**Trap.** The chapter's worst available defect lives here. GENCODE's release tables count every transcript at a protein-coding gene whatever its own biotype, 167,599 at release 41, while the Ensembl series counts transcripts whose own biotype is protein-coding, 89,374 at v109; the two must never be plotted or set side by side without both rules stated (lead 7), and CAT-142's 87,814 sits on the second series and is not a GENCODE Basic count whatever the file name on its line suggests. No document read relates a GENCODE version to an Ensembl release (lead 67), so one 2008-to-now curve cannot be drawn. A GENCODE 35 total and a GENCODE 41 total are not stated to be computed on the same rule either (CAT-115). CAT-118 gives two values for one release, and the 2014 and 2015 endpoints are the reporting authors' recounts (CAT-113, CAT-114, CAT-141). The readthrough exclusion governing the release tables is caption-only in one of the two reports (lead 63).

### 8. `sec-churn` — Deletion and reassignment between releases

**Argues.** Models are deleted, relabelled and relabelled back, the vocabulary of biotypes itself moved, and the churn reaches genes clinicians use and isoforms carrying most of a gene's expression.

**Records (14), budget 500 words, writer W2.** CAT-014, CAT-137, CAT-138, CAT-139, CAT-145, CAT-184, CAT-185, CAT-186, CAT-187, CAT-188, CAT-189, CAT-190, CAT-422, CAT-428

**Trap.** The lncRNA class in the GENCODE audit is a pooled bucket of 23 sub-biotypes including retained intron and pseudogene classes, so a move into it is a move out of protein-coding and not a move to a long non-coding RNA (CAT-184 to CAT-186). CAT-187's biotype-vocabulary count is 70 in the body and 72 in a figure legend; state the body figure only (lead 71), and do not conflate it with CAT-014's stable-annotation figure from the same paper. CAT-428's 452 genes are not CAT-138's 497, and CAT-145's 14,007 has no stated denominator, so no percentage may be computed from it. CAT-422 is the dependence that must be written: the expression half of this work is a re-reading of the GTEx long-read data of @sec-gtex-long-read, not an independent dataset. No RefSeq or Ensembl deletion rate exists for comparison (lead 34).

### 9. `sec-gencode-refseq` — GENCODE against RefSeq: two policies

**Argues.** The two human references differ by a small number of written rules, which is what makes one three times the size of the other at coding loci, and the comparison everyone cites was made by one of the two projects.

**Records (13), budget 400 words, writer W3.** CAT-107, CAT-108, CAT-135, CAT-162, CAT-163, CAT-177, CAT-208, CAT-368, CAT-407, CAT-409, CAT-411, CAT-472, CAT-498

**Trap.** CAT-407 and CAT-498 are not optional colour: the comparison is first-authored by a GENCODE annotator, several of its names are on the release papers this chapter cites for GENCODE's own totals, and it cites that catalogue to its own authors' work. The step from a byline to an own-work reading is this project's and must be made in the book's voice. CAT-409 kills the obvious misreading that RefSeq here is the curated catalogue: the wider set includes automatically predicted XM and XR models. CAT-208's 45 per cent MODEL share and the 92.5 per cent curated share of @sec-admission-rules are neither in conflict nor comparable, because they count different subsets, and the chapter must say so if it uses both. The ratios in CAT-135 hold inside their own pairing and cannot be chained, and CAT-368 states the same two ratios from another line of the same paper, so they are one result. The variant results from this paper are in @sec-variant-annotation.

### 10. `sec-variant-annotation` — Variant calls depend on the transcript set

**Argues.** Holding the software fixed and swapping only the transcript set changes the annotation of hundreds of thousands of variants, worst for the classes a clinical report acts on, and the two published swaps agree about the shape.

**Records (16), budget 520 words, writer W3.** CAT-112, CAT-131, CAT-132, CAT-133, CAT-134, CAT-214, CAT-215, CAT-216, CAT-363, CAT-364, CAT-366, CAT-408, CAT-410, CAT-420, CAT-427, CAT-500

**Trap.** Two rates must not be run together: the 44 per cent is agreement between transcript sets and the roughly 30 per cent is conflict, one source quotes the other as though they were one series (CAT-216), and no sentence may read the 44 per cent as an error rate for either geneset (CAT-500). CAT-112 and CAT-363 give the same quantity as 115,901 and 115,091 transcripts used; the audit quote on CAT-112 carries 115,901 verbatim and CAT-363's quote does not carry the figure at all, so write 115,901 and treat the other as a transposition to be re-anchored. CAT-133's four variant classes are not subtractable and no sentence may pool them. Most of the difference is which variants get annotated at all (CAT-134). The exome set was captured with a kit designed against one of the two genesets (CAT-472, in @sec-gencode-refseq) and both cohorts are European-ancestry. Chapter 10 owns variant interpretation; this section owns the annotation's contribution.

### 11. `sec-mane` — MANE names one transcript per gene

**Argues.** Clinical reporting had no agreed default transcript, the two annotation groups had independently picked the same one for 14 per cent of genes, and MANE is the negotiated fix, with a designed exception for the loci one transcript cannot cover.

**Records (12), budget 400 words, writer W3.** CAT-015, CAT-016, CAT-017, CAT-018, CAT-019, CAT-052, CAT-130, CAT-140, CAT-147, CAT-413, CAT-416, CAT-419

**Trap.** The 14 per cent is one measurement on the transcripts available in May 2018 and not a standing rate (CAT-016). The paper is written by the collaboration that owns the set (CAT-413), and its authors pre-empt the misreading that a gene's biology reduces to one transcript (CAT-019). Plus Clinical counts appear in two units across releases, genes in one and transcripts in the others, and no source gives all three in one unit (lead 14): do not draw a trend. No measured rate at which a Select transcript is replaced between releases exists (lead 10), so the chapter reports the policy and not the behaviour. Keep the identifier: the glossary links @sec-mane.

### 12. `sec-mane-growth` — Reading MANE's coverage figures

**Argues.** MANE's coverage is reported against two different counters, a MANE version and an Ensembl release, and the set has quietly stopped being protein-coding only.

**Records (10), budget 290 words, writer W3.** CAT-102, CAT-110, CAT-127, CAT-143, CAT-149, CAT-412, CAT-414, CAT-415, CAT-417, CAT-418

**Trap.** The 97 per cent and the 78 per cent are not a fall and not one series: one is MANE v0.95 and the other Ensembl release 104, no body line in either source relates the two counters, and the tutorial carries no MANE version at all (leads 65, 68). The per-release coverage curve exists only as an extended-data figure and cannot be used (lead 66). CAT-418's 50 non-coding genes are genes of that kind inside the set and not a count of non-coding Select transcripts, CAT-417 counts something else again, the two must not be read as one quantity, and no source read gives the selection rule for them (lead 11). A third party's recount of the summary file (CAT-143) and GENCODE's own figures (CAT-149) differ in scope; attribute each.

### 13. `sec-conventions` — CCDS and Ensembl Canonical beside MANE

**Argues.** Six published conventions name a default transcript or coding region by six different rules, they differ in size by more than a factor of seven, and two defensible one-per-gene rules disagree on a seventh of genes.

**Records (10), budget 360 words, writer W4.** CAT-101, CAT-103, CAT-104, CAT-105, CAT-106, CAT-109, CAT-129, CAT-136, CAT-150, CAT-426

**Trap.** Ensembl Canonical coincides with MANE Select by construction at any human protein-coding locus (CAT-101), so their agreement is not corroboration. CAT-109 counts unique start sites while stating its figures in transcripts, its own note says the denominator is narrower than the set names suggest, and the exact per-set sizes are in an UpSet plot (lead 8). No source gives a transcript total or a per-gene average for GENCODE Basic (leads 2, 8); GENCODE Primary's two per gene is the only published average and belongs to @sec-gencode. CAT-426 and CAT-106 are the verdict on CCDS and LRG delivered in the first person by the people who built them.

### 14. `sec-appris` — APPRIS scored against proteomics

**Argues.** Scored against the isoform proteomics finds dominant, the two curated rules beat the two convenience heuristics, and scored against expression a representative transcript is usually, but not always, the expressed one.

**Records (12), budget 380 words, writer W4.** CAT-020, CAT-021, CAT-022, CAT-023, CAT-121, CAT-128, CAT-144, CAT-148, CAT-402, CAT-403, CAT-423, CAT-429

**Trap.** The four agreement rates are computed over four different gene subsets, named in CAT-423, and one APPRIS tier was excluded because the yardstick would have decided it in advance; a sentence lining the four up as one comparison is wrong. APPRIS principal isoforms are an input to MANE Select curation (CAT-022), so the 97 per cent is partly agreement with an input. The benchmark is by APPRIS's own authors and its introduction says where they already stood (CAT-402, CAT-403). The expression comparison's denominator is loose in the source, 13,245 of 16,398 matched transcript records against 18,083 matched genes (lead 9): say which. CAT-144 and CAT-429 run in opposite directions between two GTEx releases differing in tissues, depth and platform (CAT-148); their counts must not be added and CAT-429's explanation is offered on its line as a possibility, not a finding. This section holds `#fig-representative`.

### 15. `sec-clinical-coverage` — ClinVar falls inside the principal transcript

**Argues.** Mapped against the archive, the coding exons of a principal or Select transcript contain about 99 per cent of pathogenic variants, the misses are mostly not what a laboratory would report, and the two curated rules together do better than either alone.

**Records (14), budget 410 words, writer W4.** CAT-122, CAT-123, CAT-124, CAT-125, CAT-126, CAT-369, CAT-370, CAT-401, CAT-404, CAT-405, CAT-406, CAT-424, CAT-425, CAT-504

**Trap.** The two arms have different denominators, 48 variants at 0.138 per cent of 34,833 on one and 47 at 0.139 per cent of 33,736 on the other, and nothing licenses one figure for both (CAT-424, CAT-125). ClinVar carries no pathogenicity label of its own and these authors reclassified nothing (CAT-406). The analysis is by the group that built APPRIS, says so in its own introduction, and closes by recommending its own set (CAT-401, CAT-425). CAT-369 and CAT-370 are the cost in the other direction, one panel-wide and one single case; the often-quoted 96 per cent beside the epilepsy result is a secondhand description of another study and is not citable (lead 58). Chapter 10 owns classification: cross-reference rather than restate.

### 16. `sec-egasp` — EGASP: the first measured shortfall

**Argues.** The first community attempt to measure automatic annotation against manual curation found no method reproducing more than 45 per cent of curated transcripts exactly, and the organisers named the circularity in their own design.

**Records (11), budget 330 words, writer W4.** CAT-199, CAT-200, CAT-201, CAT-202, CAT-203, CAT-204, CAT-446, CAT-448, CAT-449, CAT-450, CAT-475

**Trap.** Every figure is measured on hand-picked and stratified regions covering 21.6 megabases, the selection was not random, and the organisers warn against carrying the results to the genome (CAT-448, CAT-449). The methods that best matched the curators are the ones built from the evidence the curators used (CAT-202). The 71.6 per cent is a within-category figure and not the gene-level ceiling (CAT-201). Both halves of the transcribed-region split in CAT-203 move with one false-positive threshold (CAT-475). CAT-450 runs against the obvious reading and must be written as it stands: the denser-evidence mechanism is the organisers' own candidate explanation, and the comparison they report found no overall accuracy difference between the hand-placed and the randomly drawn regions. Four names on the assessment recur on the reference annotation paper this chapter cites for that project's account of itself (CAT-446).

### 17. `sec-curation-audit` — Hand curation does not scale

**Argues.** What curation actually is, what it catches when it audits itself by RT-PCR, what a dedicated pipeline buys on one gene family, and the project's own statement that a single flow cell now outruns the method.

**Records (16), budget 540 words, writer W5.** CAT-205, CAT-206, CAT-207, CAT-209, CAT-212, CAT-213, CAT-291, CAT-292, CAT-293, CAT-382, CAT-383, CAT-384, CAT-441, CAT-442, CAT-451, CAT-479

**Trap.** CAT-451 is the trap: the 82 per cent is given two scopes in two consecutive lines of one paper, once over all 5,871 assessed junctions and once for junctions belonging to a single annotated transcript. State one scope, and not as a validation rate for the annotation as a whole, because the junctions assayed were selected for being low-confidence (CAT-207); the 18 per cent of loci holding unannotated exons is those authors' extrapolation from the 10 per cent of introns, not a measurement. The manually curated gold standard was drawn at random inside substantial constraints and covers 50 loci per species (CAT-291, CAT-382), a ceiling set by the method and not by the data. CAT-441 and CAT-442 are the dependence: the real-data standard was made by the project whose models were being judged, and eleven names recur on the release paper this chapter cites for that project's totals. The exercise these come from is @sec-lrgasp and the target selection is @sec-validation. No person-year or cost figure for curation exists in the corpus (lead 56): say that in the book's voice with the search named, or not at all.

### 18. `sec-surplus-models` — Unannotated transcription does not go missing

**Argues.** Simulated alongside real transcripts, transcription a catalogue does not contain pulled every tested quantifier's estimates down by about a fifth and raised false positives, and the kind that overlaps known loci did almost all of it.

**Records (8), budget 270 words, writer W5.** CAT-341, CAT-342, CAT-343, CAT-344, CAT-345, CAT-351, CAT-483, CAT-489

**Trap.** The 20 per cent is relative to noise-free simulations of the same design and not to truth, and the authors call their own estimate a lower bound because their filters removed about a third of the assembled molecules first (CAT-345). One of the three tools compared is credited to the reporting authors (CAT-489), and the over-annotation result in CAT-351 is a tool's assessment of itself with no comparator in the text (CAT-483). The classification of what counts as noise is @sec-what-counts-as-noise, and the quarter-of-transcription load measured here is a share of expression, not of assembled models.

### 19. `sec-isoform-count` — Sibling isoforms as the suspected cause

**Argues.** The intuition that quantification degrades as a gene accumulates annotated isoforms has been put to tests that each bin on a unit of their own, CAT-346, CAT-347 and CAT-391 here and CAT-353 in @sec-which-annotation, and the one test that compared predictors put transcript length and exon count ahead of the sibling count.

**Records (7), budget 230 words, writer W5.** CAT-346, CAT-347, CAT-348, CAT-388, CAT-391, CAT-481, CAT-482

**Trap.** These records bin on different units, no two of them may be pooled, and no chapter sentence may state a count of results on this question or set them out as sides of one score (CAT-346, CAT-391, lead 57). CAT-348's 137-count disagreement is one gene and one read, not a general magnitude. The controlled removal experiment's truth is one species and one release, its simulator is credited to two names on its own byline, and one of the methods it compares is distributed under that simulator's name (CAT-481, CAT-482).

### 20. `sec-which-annotation` — Annotation size and quantification accuracy

**Argues.** Head to head against RT-PCR and against known mixtures, the bigger annotation won in one plant benchmark and lost in another and in the human gene-level one, so size is not the variable the field hoped it was.

**Records (9), budget 290 words, writer W5.** CAT-349, CAT-350, CAT-352, CAT-353, CAT-354, CAT-389, CAT-493, CAT-494, CAT-503

**Trap.** The direction is not consistent and this section must not resolve it: CAT-349's larger annotation was the more accurate while CAT-355, in @sec-reads-astray, favours the smaller. Both edited arms of the plant benchmark are the reporting authors' own edits to their own transcript set (CAT-493), and the splicing benchmark introduces one of the methods it compares as its own contribution (CAT-494). The two arms of CAT-352 were not scored on identical event sets. CAT-353 and CAT-503 are the null result on size, with their sample and denominator. Several effect sizes here exist only in figures (lead 60), so direction is quotable and magnitude often is not.

### 21. `sec-reads-astray` — Reads lost and reads spread thin

**Argues.** A larger annotation costs unique assignability, leaves more fragments unassigned, loads one biotype with ambiguity, and makes a filtered view individually easier to assign reads to, which is the mechanism behind the benchmark results.

**Records (11), budget 380 words, writer W5.** CAT-217, CAT-218, CAT-219, CAT-355, CAT-356, CAT-358, CAT-360, CAT-361, CAT-392, CAT-471, CAT-487

**Trap.** The mappability pair of 0.58 against 0.44 has no read length on any body line of its source, and mappability is a function of read length (lead 62): quote it with that absence stated or not at all. CAT-471 and CAT-487 are the dependence that must be written: the annotation that won this benchmark is the one bundled with the authors' own package, and the aligner, the counter and that annotation all trace to two of the paper's three names. CAT-217's 2,038 genes are a subset of its 28.1 per cent and not a second group beside it. CAT-356's doubling of RefSeq transcript counts is the authors' suspected cause and not a measured one, and the two releases' relative size is unanchored on those lines, so no sentence may rest on it (CAT-218).

### 22. `sec-quant-vs-id` — Discovery and quantification pull apart

**Argues.** Quantification accuracy rises with how complete the supplied annotation is, and allowing discovery buys back the missing isoforms at the price of false ones, which is the trade every pipeline is actually making.

**Records (7), budget 230 words, writer W6.** CAT-303, CAT-320, CAT-331, CAT-332, CAT-357, CAT-491, CAT-496

**Trap.** The 2.74 and 3.27 multipliers have no stated perturbation behind them, since neither the body nor the simulation methods say what was done to make the annotation inaccurate (leads 47, 79), so they are a direction and not a measured penalty. CAT-357's experiment struck entries from a spike-in annotation on purpose, so it prices filling a deliberate gap and not holding models the sample lacks, and its two arms measure different things, steadiness in one and error in the other. CAT-332 carries a count and no share, so its 470 genes may not be called a majority. CAT-491 separates submitted work from the organisers' own control and CAT-496 is the authorship overlap behind the discovery tool. Chapter 5 owns apportioning: cross-reference @sec-quantification, which is chapter 5's section of that identifier.

### 23. `sec-encode4` — The ENCODE4 long-read collection

**Argues.** The consortium collection that put a number on unannotated splice chains across a tissue panel, and named the single-representative-transcript assumption it was testing before it tested it.

**Records (10), budget 340 words, writer W6.** CAT-001, CAT-002, CAT-003, CAT-005, CAT-006, CAT-224, CAT-225, CAT-226, CAT-465, CAT-466

**Trap.** Read as a preprint, and no journal version was found by a named search (leads 0, 36); say so rather than letting the numbers read as settled. The panel figure in CAT-005 is 73.0 per cent in the body and 74 in the same paper's abstract, and its denominator is given only as protein-coding genes; the record follows the body and so must the prose. That figure is not comparable with the 35 per cent of @sec-how-functional, which counts a different thing on a different panel. Every count rests on one inclusion rule and on two different end-site standards inside one collection (CAT-224, CAT-225), and the end-correction step created transcripts by splitting one exon-junction chain across several start and end sites (CAT-465). The novel-gene counts are tied to the depth they were measured at (CAT-466).

### 24. `sec-gtex-long-read` — Two counts for one GTEx survey

**Argues.** One long-read survey of GTEx material reports about 70,000 unannotated transcripts in its published abstract and 98,372 in its preprint, which is the chapter's cleanest case of a count moving with the version cited.

**Records (10), budget 360 words, writer W6.** CAT-038, CAT-039, CAT-221, CAT-222, CAT-223, CAT-227, CAT-228, CAT-229, CAT-278, CAT-478

**Trap.** Name the version on every figure taken from this survey: the preprint's 98,372 must not appear under the journal DOI, which CAT-038's note states in terms, and the draft's callout saying both long-read collections here are preprints is wrong for this one (lead 37). The published abstract states neither a detection threshold nor the annotation release the comparison was made against (CAT-221, CAT-223). CAT-227 and CAT-478 are a one-way recovery figure against a single-cell-line catalogue and nothing in either source gives the reciprocal. CAT-229's 0.67 per cent and 2.7 per cent have different denominators.

### 25. `sec-novel-fraction` — Novel fractions across the catalogues

**Argues.** Across a 30-tissue survey, a renal carcinoma assembly, a breast cancer resource and a brain platform the novel share runs from a sixth to nearly three fifths, and what moves it is depth, threshold, classifier and the release each was scored against.

**Records (12), budget 370 words, writer W6.** CAT-230, CAT-231, CAT-241, CAT-242, CAT-261, CAT-262, CAT-279, CAT-444, CAT-463, CAT-469, CAT-477, CAT-480

**Trap.** No fraction may be stated without its release, its depth and its threshold, and some sources supply none: the 30-tissue catalogue never states which annotation its discovery run used and attaches no abundance cut-off to its novel count (lead 43, CAT-469). CAT-242 is the sharpest result here, an eight-point move from the classifier alone, and the gap between its two totals is arithmetic the paper does not do (lead 74): compare the shares, do not give the difference a figure. CAT-444 is the dependence for the brain platform, five of seven names recurring from the population-scale catalogue of @sec-what-novel-means, and CAT-480 records that its ten donors are all of one ancestry.

### 26. `sec-reporting-choices` — A novel count is a reporting choice

**Argues.** One cortex survey observed 1,534 unannotated isoforms and reported 428, says it expects many of the rest to be real, and names the reference release, the discovery tool and the depth as the reasons it reports so many fewer than its predecessors.

**Records (13), budget 420 words, writer W7.** CAT-244, CAT-245, CAT-246, CAT-247, CAT-248, CAT-249, CAT-250, CAT-251, CAT-252, CAT-456, CAT-457, CAT-458, CAT-464

**Trap.** CAT-456 is the section's spine and must not be softened into a judgement that the discarded models were artefacts. The catalogue cannot contain end-only novelty at all, because the tool was chosen for precision and cannot report it (CAT-252), so its totals are not comparable with collections that can. CAT-248's 33.8 per cent is a rise in overlap and not an overlap. The three reasons in CAT-457 are those authors' own reckoning. The discoverers decline to say the new gene bodies mean anything (CAT-458), and the independent support rates for those are lower than for new isoforms of known genes (CAT-250, CAT-251).

### 27. `sec-curating-an-atlas` — One cardiac atlas prices its curation rule

**Argues.** A six-donor heart atlas publishes what its curation rule cost by structural class, tests the survivors in an independent 366-sample cohort, and reports that its catalogue shrinks by a third if the counting unit is the intron chain.

**Records (9), budget 340 words, writer W7.** CAT-232, CAT-233, CAT-234, CAT-235, CAT-236, CAT-237, CAT-238, CAT-239, CAT-240

**Trap.** CAT-235 is the circularity those authors flag themselves: 1,405 novel isoforms were readmitted partly for being seen in two donors, which is the same criterion as the reproducibility rates the paper reports. The size of the merged reference behind the 366-sample quantification is caption-only (lead 72) and cannot be stated. CAT-240 is a change of unit and not a loss of isoforms. The weak cross-cohort fold-change correlation in CAT-239 is across all testable transcripts and the strong one is among those called differentially expressed in both cohorts, which is a selected set.

### 28. `sec-second-platform` — Second platforms and second donors

**Argues.** Taken to a second donor, a second protocol, a second platform or a short-read cohort, a novel set comes back at rates from a third to nine tenths, and the rate falls with structural novelty every time it is measured.

**Records (13), budget 400 words, writer W7.** CAT-035, CAT-036, CAT-243, CAT-253, CAT-254, CAT-255, CAT-263, CAT-264, CAT-459, CAT-460, CAT-462, CAT-470, CAT-476

**Trap.** None of these is a second laboratory reproducing a catalogue; the search for one found nothing (lead 40), and a second protocol on the same RNA must not be described as independent replication. The two platforms in the renal three-way test differ on exactly the property the test turns on, the full-length share of aligned reads (CAT-462). The short-read detection rates in CAT-263 have their baseline on the same line and at the same cut-off (CAT-476). Junction-level support (CAT-255, CAT-470) is a much weaker event than a whole transcript model reappearing, and the records say so.

### 29. `sec-ancestry` — The annotation records who was sequenced

**Argues.** In a cohort of 43 lymphoblastoid lines from eight populations, population-specific transcripts found only in non-European samples were enriched for novel structures, and mapping to personalised genomes recovered junctions the reference had hidden behind alleles.

**Records (12), budget 420 words, writer W7.** CAT-043, CAT-044, CAT-265, CAT-266, CAT-267, CAT-268, CAT-269, CAT-270, CAT-271, CAT-272, CAT-445, CAT-467

**Trap.** CAT-467 is the dependence: 30 of the 43 donors come from 1000 Genomes and six are in the human pangenome, so the cohort is not independent of the panels its novelty is scored against, and CAT-445 records that five of its ten names are on the release paper for the annotation whose curation history its robustness check controls for. Those robustness checks are in supplementary figures (lead 73), so the claim is that they were run and not what they returned. CAT-271's third figure does not share a unit with the two before it and is not a rise in them. CAT-267's spike-in floor, 5.5 per cent novel splicing from sequencing error alone, belongs in any sentence that reads a small novel fraction as biology.

### 30. `sec-nonhuman` — Catalogues outside human

**Argues.** Cattle, chicken and manatee catalogues show the same shape at lower depth, and the nearly tenfold difference in novelty between two of them is one laboratory's two species with four candidate explanations and no measurement.

**Records (11), budget 360 words, writer W8.** CAT-049, CAT-256, CAT-257, CAT-258, CAT-259, CAT-260, CAT-335, CAT-336, CAT-447, CAT-461, CAT-473

**Trap.** CAT-447 must be written: five of the six names on the cattle catalogue are on the chicken one, so this is not two independent results, and the authors' own four reasons for the gap, including the possibility that the cattle reference is simply the better one, are offered as candidates (CAT-258, CAT-461). Matches counted completely or in part are not recovered transcripts (CAT-260, CAT-473), and one of the two comparisons could not be made at all. CAT-335 and CAT-336 are a reciprocal comparison in which loci agree and transcripts do not. Plants are chapter 3's (lead 33).

### 31. `sec-what-novel-means` — Novel means absent from one chosen reference

**Argues.** Rescoring one individual's assemblies against 1,007 long-read transcriptomes instead of a reference release cuts the apparent novel fraction by an order of magnitude, which is the chapter's second thesis stated as a measurement.

**Records (8), budget 290 words, writer W8.** CAT-031, CAT-032, CAT-033, CAT-273, CAT-274, CAT-275, CAT-276, CAT-468

**Trap.** The transcripts do not change between the two scorings; only the question does, and the two reduction ranges differ because the two references differ (CAT-032, CAT-273). All six fractions were measured on assemblies that had one of those references as the assembly guide (CAT-468), so the comparison is not reference-free. Read as a preprint. The published range of novel fractions appears in two forms, 20 to 70 per cent and 26 to 70 per cent (lead 70): quote one with its line and do not average. No study rescored one catalogue against a series of releases of one annotation, which would be the cleanest version of this and does not exist (lead 42).

### 32. `sec-lrgasp` — LRGASP: length for structure, depth for abundance

**Argues.** A pre-registered community exercise with scoring by non-submitters found that read length and accuracy drive correct structures while depth drives abundance, that pipeline-specific novelty dominates, and that the irreproducible calls are frequently real.

**Records (9), budget 340 words, writer W8.** CAT-024, CAT-025, CAT-027, CAT-028, CAT-029, CAT-030, CAT-281, CAT-282, CAT-337

**Trap.** The 100, 90 and 50 per cent validation rates have no group sizes anywhere in the body text (lead 46), and they must not be read as applying to all novel isoforms reported, because validation rate tracked abundance (CAT-324, in @sec-validation, which holds the whole 178-target experiment). The study design was published in advance, but the registered report is held abstract-only under the same title and cannot be cited as a second work (lead 48), so the pre-registration is stated from the results paper itself. CAT-281 and CAT-282 are the limits in the consortium's own words, including that no mapping method was benchmarked at all. CAT-337 is the dependence: the software supplying the structural categories by which submissions were scored shares five names with the consortium. No second round and no outside re-analysis exists (lead 49).

### 33. `sec-benchmark-truth` — Four reference sets stood in for truth

**Argues.** Where there is no truth a benchmark builds one, and this exercise built four: a spike-in panel, an annotation, a hand-curated subset and simulated reads, each with a limit the consortium states itself.

**Records (7), budget 270 words, writer W8.** CAT-283, CAT-284, CAT-285, CAT-286, CAT-287, CAT-288, CAT-289

**Trap.** The spike-in annotation was known to the submitters whose tools were scored on it, and the consortium says the panel may be biased and cannot evaluate new transcript predictions (CAT-284). The long unspliced spike-ins measure end-site variability rather than structure, so their precision is not comparable with the spliced ones (CAT-287). Simulators reproduce some sequencing biases and no library-preparation biases (CAT-285). The panel's own composition is not held as a citable source (lead 50), so the argument that a spike-in panel is not a transcriptome rests on CAT-288's 28-to-136 spread. The hand-curated subset itself is in @sec-curation-audit.

### 34. `sec-outside-benchmarks` — Benchmarks outside the consortium

**Argues.** Four independent benchmarks answered the absence of truth differently, by hiding isoforms from an annotation, by writing a simulator, by internal consistency across mixtures and by proxy metrics, and three of the four have a declared stake in what they ranked.

**Records (10), budget 360 words, writer W8.** CAT-294, CAT-295, CAT-296, CAT-297, CAT-298, CAT-299, CAT-300, CAT-333, CAT-334, CAT-499

**Trap.** CAT-298 is the pattern at its clearest: a benchmark naming two of the tools it compares among the best, written by those tools' authors, with a competing-interests statement declaring none; it was read as a preprint and should be re-checked against the journal version (lead 52). CAT-499's affiliation block includes the manufacturer of one of the platforms compared. CAT-297 and CAT-334 are both statements that no endogenous truth was available and what each put in its place differs, so do not merge them. One of these papers was only partly read (lead 51).

### 35. `sec-tool-disagreement` — Pipelines report different novel isoforms

**Argues.** On identical data, tools differ by up to two orders of magnitude in how many isoforms they report, the most frequent intron chain is the one a single pipeline found, and the disagreement sits at whole intron chains rather than at genes or junctions.

**Records (12), budget 400 words, writer W9.** CAT-301, CAT-302, CAT-304, CAT-305, CAT-306, CAT-307, CAT-308, CAT-329, CAT-330, CAT-490, CAT-497, CAT-502

**Trap.** A pipeline in the consortium's counting is a submission, a pairing of library preparation with platform, not a tool: a structure reported by one of 47 pipelines may have been reported by that same tool on other data (CAT-502), and the same analysis finds many chains detected by all pipelines once each combination is taken alone (CAT-306). The consortium invited the tool developers and seven cited tools have an author on its byline (CAT-490), and CAT-497's platform benchmark shares its first and last authors with one of the quantifiers it tests. CAT-330's orthogonal assay sided with the long reads on 13 shortlisted genes, which is a selected set. Chapter 5 owns how isoforms are identified: cross-reference @sec-identification.

### 36. `sec-filtering` — SQANTI filters as an inclusion rule

**Argues.** A transcript-level filter is an inclusion policy with published costs: it removes a quarter of a transcriptome, shifts its structural composition, excludes whole genes, and is trained on labels taken from the annotation it was built to extend.

**Records (15), budget 500 words, writer W9.** CAT-309, CAT-310, CAT-311, CAT-312, CAT-313, CAT-314, CAT-315, CAT-316, CAT-317, CAT-318, CAT-319, CAT-484, CAT-485, CAT-486, CAT-495

**Trap.** CAT-310 is the circularity and it is the section's point: full splice matches were the positive set and non-canonical novel transcripts the negative, and the authors call that both a best guess and their ground truth on one line. The 99.54 per cent and 82.41 per cent are a held-out label set and a PCR set, not two readings of one accuracy (CAT-311). No source says how many PCR-confirmed transcripts a standard filter discards (lead 53), so the section can price what a filter removes and what it buys, not what it loses. CAT-315's protein-match rule may not be attributed to a named database, because the paper does not say the two rules are the same one. CAT-484, CAT-485, CAT-486 and CAT-495 are the dependences: the comparison sets the authors' own trained model against rules from the literature, its long and short reads come from one preparation, its author line meets the consortium's at three names, and the study reusing the consortium's data shares five of eight. Chapter 5 owns artefact biology and internal priming: cross-reference @sec-artifacts and @sec-internal-priming.

### 37. `sec-validation` — Novel isoforms taken to PCR

**Argues.** The validation experiments behind this chapter's novel-isoform rates chose their targets deliberately rather than at random, and the rates fall with structural novelty and rise with abundance.

**Records (8), budget 290 words, writer W9.** CAT-321, CAT-322, CAT-324, CAT-325, CAT-326, CAT-327, CAT-328, CAT-501

**Trap.** No validation rate here is a population rate: targets were binned by detection frequency and prioritised for abundance above 10 TPM and for distinguishable sequence (CAT-321), the second set was stratified to span structural categories so its class proportions bear no relation to the transcriptome's (CAT-327), and the manatee gene set was picked partly because a single isoform had been called consistently (CAT-501). The fifteen-of-thirty figure in CAT-328 is this book's own arithmetic and the record says so; do not attribute it. CAT-326's two gene sets are described in opposite terms, one picked for consistent single-isoform calls and one for varying predictions, and must not be merged.

### 38. `sec-what-a-reference-is-for` — What a reference annotation is for

**Argues.** The question the counts leave behind: the uses conflict, so the field's own answer is either a reference per use or one maximally inclusive set that is maximally labelled, and this chapter has to say which of those its evidence supports.

**Records (7), budget 230 words, writer W9.** CAT-046, CAT-047, CAT-277, CAT-386, CAT-387, CAT-443, CAT-492

**Trap.** CAT-047's claim that a comprehensive set degrades isoform-level quantification is a hedged sentence in a Perspective with no measurement behind it (lead 57); the measurements are in @sec-which-annotation, @sec-reads-astray and @sec-surplus-models and they do not line up as one score, so no sentence here may tally them. CAT-443 is the dependence: one of the review's three names is the last author of the release paper this chapter cites for GENCODE's own totals, and two of the three are on the long-read assessment. The closing judgement is the book's own and must be written as the book's, not smuggled in behind a citation.

## The declared dependences, and what each one qualifies

Every record below states a shared author line, a single laboratory, shared input data, or a group defining, recommending or evaluating its own product. Each is routed to the section holding the measurement it qualifies. Where a record's antecedent sits in another section the pairing is named, so the writer cross-references instead of restating.

| dependence | section | qualifies | antecedents elsewhere |
|---|---|---|---|
| CAT-337 | `sec-lrgasp` | CAT-024 | none |
| CAT-401 | `sec-clinical-coverage` | CAT-122, CAT-123, CAT-124, CAT-125 | CAT-022 (`sec-appris`) |
| CAT-402 | `sec-appris` | CAT-023, CAT-403 | CAT-401 (`sec-clinical-coverage`), CAT-404 (`sec-clinical-coverage`) |
| CAT-403 | `sec-appris` | section as a whole | CAT-404 (`sec-clinical-coverage`), CAT-412 (`sec-mane-growth`) |
| CAT-404 | `sec-clinical-coverage` | CAT-122, CAT-126 | CAT-403 (`sec-appris`), CAT-412 (`sec-mane-growth`) |
| CAT-407 | `sec-gencode-refseq` | CAT-108, CAT-135, CAT-177, CAT-368, CAT-411, CAT-498 | CAT-133 (`sec-variant-annotation`), CAT-134 (`sec-variant-annotation`), CAT-216 (`sec-variant-annotation`), CAT-366 (`sec-variant-annotation`), CAT-408 (`sec-variant-annotation`), CAT-412 (`sec-mane-growth`) |
| CAT-408 | `sec-variant-annotation` | CAT-133 | CAT-407 (`sec-gencode-refseq`) |
| CAT-409 | `sec-gencode-refseq` | CAT-108 | CAT-133 (`sec-variant-annotation`) |
| CAT-411 | `sec-gencode-refseq` | CAT-407 | none |
| CAT-412 | `sec-mane-growth` | CAT-149 | CAT-403 (`sec-appris`), CAT-404 (`sec-clinical-coverage`), CAT-407 (`sec-gencode-refseq`), CAT-413 (`sec-mane`) |
| CAT-413 | `sec-mane` | CAT-015, CAT-016, CAT-017, CAT-019, CAT-130, CAT-147 | CAT-106 (`sec-conventions`) |
| CAT-414 | `sec-mane-growth` | CAT-102 | CAT-101 (`sec-conventions`), CAT-413 (`sec-mane`) |
| CAT-415 | `sec-mane-growth` | CAT-102, CAT-414 | none |
| CAT-420 | `sec-variant-annotation` | CAT-131 | none |
| CAT-421 | `sec-annotation-growth` | CAT-113, CAT-114, CAT-141 | CAT-137 (`sec-churn`), CAT-138 (`sec-churn`), CAT-139 (`sec-churn`) |
| CAT-422 | `sec-churn` | CAT-138, CAT-139 | CAT-038 (`sec-gtex-long-read`), CAT-039 (`sec-gtex-long-read`) |
| CAT-425 | `sec-clinical-coverage` | CAT-122 | CAT-022 (`sec-appris`), CAT-023 (`sec-appris`), CAT-140 (`sec-mane`), CAT-149 (`sec-mane-growth`) |
| CAT-426 | `sec-conventions` | CAT-106 | none |
| CAT-441 | `sec-curation-audit` | CAT-205, CAT-442 | CAT-321 (`sec-validation`), CAT-443 (`sec-what-a-reference-is-for`) |
| CAT-442 | `sec-curation-audit` | CAT-205, CAT-441 | CAT-007 (`sec-gencode`), CAT-443 (`sec-what-a-reference-is-for`) |
| CAT-443 | `sec-what-a-reference-is-for` | CAT-277 | CAT-007 (`sec-gencode`), CAT-205 (`sec-curation-audit`) |
| CAT-444 | `sec-novel-fraction` | section as a whole | CAT-273 (`sec-what-novel-means`) |
| CAT-445 | `sec-ancestry` | CAT-265, CAT-270, CAT-272 | CAT-007 (`sec-gencode`), CAT-224 (`sec-encode4`) |
| CAT-446 | `sec-egasp` | CAT-199, CAT-202 | CAT-161 (`sec-admission-rules`), CAT-207 (`sec-curation-audit`) |
| CAT-447 | `sec-nonhuman` | CAT-049, CAT-256, CAT-258 | none |
| CAT-453 | `sec-per-gene-counts` | CAT-210 | none |
| CAT-467 | `sec-ancestry` | CAT-265 | none |
| CAT-471 | `sec-reads-astray` | CAT-218, CAT-355, CAT-360, CAT-361 | none |
| CAT-472 | `sec-gencode-refseq` | section as a whole | CAT-133 (`sec-variant-annotation`), CAT-134 (`sec-variant-annotation`), CAT-216 (`sec-variant-annotation`), CAT-265 (`sec-ancestry`), CAT-272 (`sec-ancestry`), CAT-410 (`sec-variant-annotation`), CAT-445 (`sec-ancestry`) |
| CAT-477 | `sec-novel-fraction` | CAT-279 | CAT-244 (`sec-reporting-choices`) |
| CAT-481 | `sec-isoform-count` | CAT-348, CAT-388, CAT-482 | none |
| CAT-483 | `sec-surplus-models` | CAT-351 | CAT-388 (`sec-isoform-count`) |
| CAT-484 | `sec-filtering` | CAT-310, CAT-311, CAT-312 | CAT-308 (`sec-tool-disagreement`) |
| CAT-485 | `sec-filtering` | CAT-309, CAT-312 | CAT-308 (`sec-tool-disagreement`), CAT-327 (`sec-validation`) |
| CAT-486 | `sec-filtering` | CAT-312 | CAT-308 (`sec-tool-disagreement`), CAT-327 (`sec-validation`), CAT-328 (`sec-validation`), CAT-332 (`sec-quant-vs-id`), CAT-337 (`sec-lrgasp`) |
| CAT-487 | `sec-reads-astray` | CAT-218, CAT-355, CAT-356, CAT-360, CAT-361, CAT-392 | none |
| CAT-488 | `sec-what-counts-as-noise` | CAT-381 | CAT-341 (`sec-surplus-models`) |
| CAT-489 | `sec-surplus-models` | CAT-341, CAT-342, CAT-343, CAT-344, CAT-345 | CAT-390 (`sec-what-counts-as-noise`) |
| CAT-490 | `sec-tool-disagreement` | CAT-304, CAT-305, CAT-306, CAT-307, CAT-502 | CAT-024 (`sec-lrgasp`), CAT-288 (`sec-benchmark-truth`), CAT-321 (`sec-validation`), CAT-324 (`sec-validation`), CAT-337 (`sec-lrgasp`) |
| CAT-491 | `sec-quant-vs-id` | CAT-331 | CAT-281 (`sec-lrgasp`), CAT-282 (`sec-lrgasp`) |
| CAT-493 | `sec-which-annotation` | CAT-349, CAT-350, CAT-389 | none |
| CAT-494 | `sec-which-annotation` | CAT-352, CAT-354 | none |
| CAT-495 | `sec-filtering` | CAT-313, CAT-315, CAT-316 | CAT-030 (`sec-lrgasp`), CAT-335 (`sec-nonhuman`), CAT-337 (`sec-lrgasp`) |
| CAT-496 | `sec-quant-vs-id` | CAT-320, CAT-357 | CAT-319 (`sec-filtering`), CAT-490 (`sec-tool-disagreement`) |
| CAT-497 | `sec-tool-disagreement` | CAT-329, CAT-330 | none |
| CAT-498 | `sec-gencode-refseq` | section as a whole | CAT-133 (`sec-variant-annotation`), CAT-337 (`sec-lrgasp`), CAT-386 (`sec-what-a-reference-is-for`), CAT-387 (`sec-what-a-reference-is-for`), CAT-486 (`sec-filtering`), CAT-495 (`sec-filtering`) |
| CAT-499 | `sec-outside-benchmarks` | CAT-333, CAT-334 | none |

## Records whose antecedent is in another writer's file

The CAT-401 to CAT-504 records read anaphorically: "that 82 per cent", "those curation shares", "the catalogue that recovery figure is measured against". `writer_input.py` groups a file by topic and shows no section boundaries, so a writer cannot see which record an anaphor points at. Where the antecedent is in another writer's file it is named here; write a cross-reference, not a restatement.

| record | its section | antecedent | antecedent's section |
|---|---|---|---|
| CAT-403 | `sec-appris` | CAT-412 | `sec-mane-growth` |
| CAT-404 | `sec-clinical-coverage` | CAT-412 | `sec-mane-growth` |
| CAT-412 | `sec-mane-growth` | CAT-403 | `sec-appris` |
| CAT-412 | `sec-mane-growth` | CAT-404 | `sec-clinical-coverage` |
| CAT-413 | `sec-mane` | CAT-106 | `sec-conventions` |
| CAT-414 | `sec-mane-growth` | CAT-101 | `sec-conventions` |
| CAT-417 | `sec-mane-growth` | CAT-111 | `sec-gencode` |
| CAT-418 | `sec-mane-growth` | CAT-111 | `sec-gencode` |
| CAT-422 | `sec-churn` | CAT-038 | `sec-gtex-long-read` |
| CAT-422 | `sec-churn` | CAT-039 | `sec-gtex-long-read` |
| CAT-425 | `sec-clinical-coverage` | CAT-140 | `sec-mane` |
| CAT-425 | `sec-clinical-coverage` | CAT-149 | `sec-mane-growth` |
| CAT-441 | `sec-curation-audit` | CAT-321 | `sec-validation` |
| CAT-441 | `sec-curation-audit` | CAT-443 | `sec-what-a-reference-is-for` |
| CAT-442 | `sec-curation-audit` | CAT-007 | `sec-gencode` |
| CAT-442 | `sec-curation-audit` | CAT-443 | `sec-what-a-reference-is-for` |
| CAT-443 | `sec-what-a-reference-is-for` | CAT-007 | `sec-gencode` |
| CAT-443 | `sec-what-a-reference-is-for` | CAT-205 | `sec-curation-audit` |
| CAT-444 | `sec-novel-fraction` | CAT-273 | `sec-what-novel-means` |
| CAT-445 | `sec-ancestry` | CAT-007 | `sec-gencode` |
| CAT-445 | `sec-ancestry` | CAT-224 | `sec-encode4` |
| CAT-446 | `sec-egasp` | CAT-161 | `sec-admission-rules` |
| CAT-446 | `sec-egasp` | CAT-207 | `sec-curation-audit` |
| CAT-455 | `sec-admission-rules` | CAT-208 | `sec-gencode-refseq` |
| CAT-472 | `sec-gencode-refseq` | CAT-265 | `sec-ancestry` |
| CAT-472 | `sec-gencode-refseq` | CAT-272 | `sec-ancestry` |
| CAT-472 | `sec-gencode-refseq` | CAT-445 | `sec-ancestry` |
| CAT-477 | `sec-novel-fraction` | CAT-244 | `sec-reporting-choices` |
| CAT-480 | `sec-novel-fraction` | CAT-244 | `sec-reporting-choices` |
| CAT-480 | `sec-novel-fraction` | CAT-265 | `sec-ancestry` |
| CAT-480 | `sec-novel-fraction` | CAT-272 | `sec-ancestry` |
| CAT-486 | `sec-filtering` | CAT-332 | `sec-quant-vs-id` |
| CAT-486 | `sec-filtering` | CAT-337 | `sec-lrgasp` |
| CAT-488 | `sec-what-counts-as-noise` | CAT-341 | `sec-surplus-models` |
| CAT-489 | `sec-surplus-models` | CAT-390 | `sec-what-counts-as-noise` |
| CAT-490 | `sec-tool-disagreement` | CAT-024 | `sec-lrgasp` |
| CAT-490 | `sec-tool-disagreement` | CAT-288 | `sec-benchmark-truth` |
| CAT-490 | `sec-tool-disagreement` | CAT-337 | `sec-lrgasp` |
| CAT-491 | `sec-quant-vs-id` | CAT-281 | `sec-lrgasp` |
| CAT-491 | `sec-quant-vs-id` | CAT-282 | `sec-lrgasp` |
| CAT-492 | `sec-what-a-reference-is-for` | CAT-498 | `sec-gencode-refseq` |
| CAT-495 | `sec-filtering` | CAT-030 | `sec-lrgasp` |
| CAT-495 | `sec-filtering` | CAT-335 | `sec-nonhuman` |
| CAT-495 | `sec-filtering` | CAT-337 | `sec-lrgasp` |
| CAT-496 | `sec-quant-vs-id` | CAT-319 | `sec-filtering` |
| CAT-496 | `sec-quant-vs-id` | CAT-490 | `sec-tool-disagreement` |
| CAT-498 | `sec-gencode-refseq` | CAT-337 | `sec-lrgasp` |
| CAT-498 | `sec-gencode-refseq` | CAT-386 | `sec-what-a-reference-is-for` |
| CAT-498 | `sec-gencode-refseq` | CAT-387 | `sec-what-a-reference-is-for` |
| CAT-498 | `sec-gencode-refseq` | CAT-486 | `sec-filtering` |
| CAT-498 | `sec-gencode-refseq` | CAT-495 | `sec-filtering` |

51 such pairs. Seven ids cited inside claims or notes do not exist in the file at all (CAT-290, CAT-323, CAT-359, CAT-362, CAT-367, CAT-378, CAT-379); a writer who meets one of those in a note should ignore it and say so in the hand-back.

## Budget, honestly

The nine writer blocks total 13,750 words, and the chapter should land
between 13,000 and 14,500 once the orchestrator's opening passage is added.

**No budget in this plan was set by hand.** Each is the section's weighted
record count, rounded to ten: 38 words for a record that carries a number, a
denominator and a caveat, and 20 for a provenance, byline or scope record
from the CAT-401 to CAT-504 block, which is one clause in prose. There are 313
of the first kind and 93 of the second, so the chapter's honest size is about
13,750 words, which is 34 words per record, the density the two finished
chapters of this book reached. Several records also restate a neighbour from
the same paper (CAT-115 against CAT-179, CAT-146 against CAT-180, CAT-132
against CAT-215 and CAT-364, CAT-218 against CAT-356); the second of each pair
is a clause, which is already inside the tolerance of this estimate rather than
subtracted from it.

**So 13,000 to 14,500 is supportable, and it is supportable without padding.**
Two of the nine blocks do not reach the brief's band: W2 at 1,310 and W6 at
1,300 words come in below the 1,400-word floor, and they are left there rather
than padded to it. The sections in those two blocks are release counts, survey
descriptions and version notes, records that carry one number each and resist
elaboration. Two other blocks sit just over the ceiling by rounding, W1 at
1,720 words and W5 at 1,710. The brief's
nine writers and 1,400-word floor together imply at least 12,600 words, which
the records support; the floor cannot be met in all nine blocks at once,
because the partition has to stay contiguous and the sections are lumpy. If
every block must reach 1,400, the fix is to move a section between writers and
not to write more words about the same records; the alternative is eight
writers at about 1,720 each.

Three sections are thinner than their record count alone would suggest and are
budgeted that way on purpose. `sec-benchmark-truth` holds seven records of
which four are the consortium stating a limit in one sentence.
`sec-isoform-count` cannot report a score at all, because CAT-346 and CAT-391
forbid any sentence that counts results on their question.
`sec-what-a-reference-is-for` holds framing rather than measurement; its
closing judgement is the book's own voice, and the orchestrator may spend
another hundred words there that no record supplies.

**What the chapter cannot have, and no budget will fix.** There is no
anchorable transcript-count series for any project, because every multi-release
series in the literature read is a figure or a supplement (lead 6), and no
document relates a GENCODE version to an Ensembl release (lead 67), so the
chapter's most natural figure, transcripts per gene against release, cannot be
drawn from the literature at all. There is no measured replacement rate for a
MANE Select transcript between releases (lead 10), no agreement rate between
GENCODE's long-read pipeline and manual curation (lead 34), no person-year or
unit-cost figure for curation anywhere in the corpus (lead 56), no study
rescoring one dataset against a series of releases of one annotation (lead 42),
and no second laboratory reproducing any catalogue (lead 40). Each is a
negative that belongs in the prose as a scoped absence, in the book's voice,
with the search named, rather than as silence.

## Overlap with the chapters either side

Chapter 5 owns the technology and its artefacts, and four of this chapter's
sections sit against it: `sec-filtering` defers to `@sec-artifacts` and
`@sec-internal-priming` for why a filter exists at all, `sec-tool-disagreement`
to `@sec-identification` for how an isoform is called, `sec-quant-vs-id` to
`@sec-quantification` for apportioning, and `sec-encode4` must not restate
`@sec-three-axes`. Chapter 5 already cites the long-read assessment for
accuracy against depth, which is CAT-025, so `sec-lrgasp` states it once as the
catalogue consequence and cross-references rather than re-deriving it. Chapter
10 owns variant interpretation and classification: `sec-variant-annotation` and
`sec-clinical-coverage` own only the annotation's contribution to it, which is
the reason lead 15 gives for those records living here.

## Figures

`#fig-representative` (`figures/representative-transcript.svg`, built by
`scripts/fig_representative_transcript.py`) moves from `sec-mane` to
`sec-appris`, which is where the four selection rules and their four gene
subsets now live. The label does not change and nothing outside this chapter
references it. Two further figure ideas in the records are worth the
orchestrator's attention and are not commissioned here: the CHESS inclusion
funnel as a six-step figure, which sits in `sec-what-counts-as-noise` and which
lead 19 calls the most completely documented pipeline in the chapter, and a
panel setting each catalogue's sample count against its transcript count, from
CAT-001's figure idea, which would serve `sec-novel-fraction`.
