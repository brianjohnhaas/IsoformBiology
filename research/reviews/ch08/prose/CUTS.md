# CUTS: what chapter 8 can lose

Editor's cut list for `chapters/08-singlecell-spatial.qmd`. **Nothing in the
chapter was edited.** This file is the only thing written.

## What this was measured against

The chapter changed during the review: the orchestrator's opening passage and
the `## First draft` callout were added, `sec-sc-trajectory`'s heading became
"Switching along a differentiation path" and `sec-exclusive-choice`'s became
"The systems where exclusive choice is measured". **All line numbers below are
against the version with md5 `66583bf72b2b433940b8270121efe1df`, 13,461 words
by `scripts/wordcount.py`.** Re-check any single-line anchor before cutting.

Two headings now depart from `SECTION-MAP.md`, which says heading text is
fixed. The five linked identifiers are intact, so the build is not at risk.

`chapters/13-accounting.qmd` also changed during the review (md5
`1240c956cf85da36641c7be58cfdebcd`). Its pointer into `sec-sc-structure` moved
from line 69 to line 68 and now promises more; see section E.

Read: the chapter in full, `SECTION-MAP.md`, `WRITER-BRIEF.md`, and `W1`-`W10`
(no `W6`) for the records behind each candidate. `research/08-singlecell-spatial.yml`
was not opened, and neither were the writers' own hand-backs in `out-W*.md`:
this list is independent of theirs.

Savings were counted by `wordcount.py`'s rules (citation keys do not count),
not by eye.

## Where the overage sits

| section | words | target | over |
|---|---|---|---|
| `sec-ptprc` | 403 | 400 | +3 |
| `sec-sc-structure` | 728 | 650 | +78 |
| `sec-isoform-only` | 855 | 700 | +155 |
| `sec-brain-atlas` | 687 | 600 | +87 |
| `sec-sc-methods` | 417 | 400 | +17 |
| `sec-sc-trajectory` | 550 | 450 | +100 |
| `sec-sc-apa` | 1213 | 900 | **+313** |
| `sec-apa-methods` | 938 | 750 | +188 |
| `sec-bimodality` | 1097 | 950 | +147 |
| `sec-exclusive-choice` | 735 | 600 | +135 |
| `sec-spatial` | 793 | 650 | +143 |
| `sec-spatial-resolution` | 567 | 500 | +67 |
| `sec-imaging` | 434 | 400 | +34 |
| `sec-localisation` | 743 | 650 | +93 |
| `sec-sc-chain` | 1013 | 800 | **+213** |
| `sec-sc-assignment` | 1017 | 700 | **+317** |
| `sec-sc-limits` | 1180 | 700 | **+480** |

Front matter and intro add 91 unbudgeted words. Total overage against 10,500 is
**2,961**. Nearly half of it, 1,323 words, sits in the last three sections plus
`sec-sc-apa`, and those are exactly the sections that re-report measurements
another section already owns. That is the shape of the problem, not the numbers.

---

# A. Sentences and passages that carry no argument

Ranked by cost, cheapest first. "Loses the record" means the record leaves the
chapter and is the real cost; "loses a detail" means the record survives in the
sentences around it and the cost is nil.

Cost order: **A2, A8, A12** lose only a detail. **A1, A3, A5, A6, A7, A9, A13,
A14, A15** lose a record whose paper stays in the chapter. **A4 and A11** lose a
record *and* its source leaves the chapter, so they are the two to take last.
A10 is listed after them as a warning, not a cut.

### A1. A survey with no result, reported at length — 43 words

`chapters/08-singlecell-spatial.qmd:1051` [SCS-249, `@novoselsky2026subcellular`]

> "One survey mapped subcellular localisation in intact tissue rather than in
> culture, and made every measurement per gene. It covered apical-basal
> polarisation in mouse small intestine, human colon and mouse liver, and
> nuclear-cytoplasmic localisation in those tissues plus human liver, on Visium
> HD [@novoselsky2026subcellular]."

Nothing depends on it because it states no isoform finding. The record's own
note says the word isoform does not occur in that paper. The record was taken
to mark an **absence** (no sequencing-based subcellular tissue survey reaches
isoform resolution), and the prose states the tissue list instead of the
absence. **Best fix: keep the absence in one clause, cut the tissue list (29
words).** Cutting both sentences loses the record and the only source in
`sec-localisation` that is about intact tissue.

### A2. A half-record that restates the sentence three lines above it — 17 words

`chapters/08-singlecell-spatial.qmd:398` [SCS-212, `@kang2023infernape`]

> "Radial glial progenitors in a developing mouse brain single-cell dataset
> lengthened their 3' UTRs over developmental time [@kang2023infernape]."

`@agarwal2021landscape` has already said, two sentences earlier and across two
million nuclei, that 3' UTRs lengthen globally over development. This adds one
cell type. The record was kept for its *other* half, variation between inferred
cell-cycle phases inside one annotated cell type, which the prose did not take.
**Loses the record entirely, and loses nothing the record was recorded for.**

### A3. A weaker second reading of a gene the section has finished with — 47 words

`chapters/08-singlecell-spatial.qmd:53` [SCS-165, `@michalik2024ideis`]

> "Where a subset assignment did come from this gene, other evidence came too.
> In human CD4 T cells read with a 5' kit, one cluster combined a raised CD45RA
> transcript signal with effector gene expression. Those authors read the
> combination as suggesting terminally differentiated effector memory cells
> [@michalik2024ideis]."

The paragraph's point, that the transcript-based CD45 call is the weaker of two
readings, is made and finished by SCS-164 in the three sentences before it. This
adds a fifth citation to one paper in a 403-word section. **Loses the record;
the paper stays, cited four times.**

### A4. A third example in a paragraph that already has two, failing the paragraph's own test — 45 words

`chapters/08-singlecell-spatial.qmd:351` [SCS-168, `@xu2026olfactory`]

> "Nanopore reads from 10x libraries of mouse olfactory epithelium ordered the
> olfactory sensory neuron lineage from basal cells to mature neurons, across an
> integrated analysis of 9,796 cells. Along that order the adhesion receptor
> gene Cxadr progressively replaced its shorter isoform with a longer one
> [@xu2026olfactory]."

The section's own next paragraph says "None of them separates that from the
genes' own totals moving too, which is the control the question needs." This
result is the one that fails that test hardest: the record's note says the
authors report no test that Cxadr's total stayed flat, and that they cite
earlier work for the switch itself. **Loses the record and the source leaves the
chapter**, which is the cost.

### A5. A negative the record itself withdraws — 45 words

`chapters/08-singlecell-spatial.qmd:1026` [SCS-245, `@thomsen2013alternative`]

> "Isoform-selective single-molecule hybridisation with eight probes per isoform
> put the alpha signal through the cytoplasm, rim and protrusions, and left the
> delta signal mostly confined to the soma. The delta isoform was too scarce for
> its authors to conclude anything about its relative localisation ratio
> [@thomsen2013alternative]."

The second sentence cancels the first. The localisation is already established
by SCS-244's thirteen-fold protrusion enrichment in the sentence before, and
the bound that matters, SCS-246's protein not following the message, comes
after. **Loses one of three records from one experiment in one laboratory, so
no independent evidence goes with it.**

### A6. A two-gene rule, falsified in the same sentence that states it — 47 words

`chapters/08-singlecell-spatial.qmd:692` [SCS-273, `@waks2011celltocell`]

> "The raw per-cell spread differed between the two genes. Those authors read
> that as inversely tracking the roughly sevenfold abundance difference, while
> noting that the pattern fails when the two cell lines are compared. Isoform
> levels were about twofold higher in HeLa with no change in variability
> [@waks2011celltocell]."

The paragraph's load-bearing content is the first two sentences, molecules
counted in the cell. This adds a rule that does not hold, over two genes. The
record's own note calls two genes a thin basis and says three other records
give the same direction across many more genes. **Loses the record; the paper
stays, cited twice.**

### A7. A gene-level tool ranking in an isoform chapter — 31 words

`chapters/08-singlecell-spatial.qmd:1110` [SCS-120, `@hamraoui2026benchmark`]

> "At fivefold duplication on the R9.4.1 data, the same benchmark's normalised
> error in recovered gene counts was 0.66 for wf-single-cell, which corrects UMI
> sequences, and 2.02 for Bambu, which does not."

The subsection's point, that grouping reads to molecules is itself estimated, is
carried by the F1 figures of SCS-121 in the sentence before. This is a second
metric, on gene counts, ranking two named tools. The record's note states
plainly: "The quantity is gene-level count error, not isoform-level."
`CONTRIBUTING.md`: the book "is not a tools catalogue". **Loses SCS-120;
SCS-121 keeps the paper.**

### A8. A tool roll-call where the finding is the shortfall — 20 words

`chapters/08-singlecell-spatial.qmd:1212` [SCS-127, `@hamraoui2026benchmark`]

> "Isosceles with wf-single-cell found five with one false positive, FLAMES found
> three, and Sicelore 2.1 on its own found none [@hamraoui2026benchmark]."

"Bambu recovered 6 of the 18 switches present" in the sentence before is the
finding, and the record's own note states it that way: "a third of a known
answer at best". Three more tool names do not change it. **Loses a detail; the
record stays.**

### A9. A gene-level model-dependence result in a section with three isoform-level ones — 46 words

`chapters/08-singlecell-spatial.qmd:842` [SCS-243, `@charitakis2023disparities`]

> "At gene level this dependence on the model has been measured directly. Six
> published packages run on the same nine Visium datasets returned spatially
> variable gene counts differing by one to two orders of magnitude. On one
> ovarian tumour section they ran from 87 to 3,707 [@charitakis2023disparities]."

`sec-spatial` already shows model dependence at isoform level three times: 150
against 61 genes on the same sections, 815 against 95, and the two developers'
self-assessments. **Cost: loses the record, the source leaves the chapter, and
the record exists to bound SCS-022 and SCS-023 from outside.** Also, the next
paragraph's closing clause ("where the only tumour section is a gene-level test
case") refers to this and must be cut with it. Rank it below A1-A8 for that
reason.

### A10. NOT A CUT — the candidate that looked safest and is load-bearing

`chapters/08-singlecell-spatial.qmd:1099` [SCS-105, `@lebrigand2020high`]

> "A parallel Illumina library of the same cDNA made even that possible."

This looks like the safest cut in the chapter and is not. SCS-105's claim ends
"and only with that second library to lean on", and its note says the
under-a-third figure "describes the favourable case where a second library
exists". The qualifier is load-bearing. **Fold it into the preceding sentence
instead of cutting it; no saving.** Recorded here because it is the one
candidate on this list that would have cost the chapter something real.

### A11. A result the chapter's next sentence discounts — 47 words

`chapters/08-singlecell-spatial.qmd:400` [SCS-218, `@kiltschewskij2023extension`]

> "In a human neuroblastoma line driven with retinoic acid and brain-derived
> neurotrophic factor, poly(A) site usage changed significantly at 118 genes. Of
> those, 110, or 93 per cent, lengthened the 3' UTR [@kiltschewskij2023extension].
> That last is a pooled culture of a cancer line and not neurons in tissue."

Three sentences to report a figure and a fourth to say it does not bear on the
paragraph's subject. **Cost is real: the record's note says this is the only
direct measurement in these records of 3' UTR length against increasing
neuronal maturity, and the source leaves the chapter.** Cut only if
`sec-sc-apa` has to find 300 words, which it does.

### A12. A confidence-interval detail on a control already stated — 17 words

`chapters/08-singlecell-spatial.qmd:929` [SCS-229, `@michielsen2026spatial`]

> "The confidence intervals overlapped for every region pair except cortex
> against midbrain and thalamus against white matter [@michielsen2026spatial]."

The sentence before carries the result. **Loses a detail.** The record's more
interesting unused half, that the result went against the authors' own stated
expectation, lives only in a note and would need promoting.

### A13. One of three groups in a gene-level dispute — 45 words

`chapters/08-singlecell-spatial.qmd:1136` [SCS-111, `@kim2020demystifying`]

> "In 10x blood data from sorted human CD19-positive B cells and CD4-positive
> CD25 regulatory T cells considered separately, 257 of 5,568 genes fitted a
> negative binomial better than a Poisson [@kim2020demystifying]. Within
> populations those authors treat as homogeneous, no gene improved with a
> zero-inflation term added."

`sec-sc-chain:1132-1144` spends 152 words and five records on whether
**gene-level** counts are zero-inflated, to support one sentence the section
needs: that a zero is sampling rather than absence. Two records do that.
SCS-110's negative-control droplet result is the strongest form of the argument
(no biology in the controls at all) and SCS-113/SCS-114 supply the
disagreement. This third one adds a route to the same conclusion.

**What leans on it:** the paragraph's closing tally, "Two of the three groups
read their zeros as ordinary sampling, and the third tied most of the excess it
found to cell type", becomes "two groups" and has to be reworded. That sentence
is already delicate: SCS-114's note warns the chapter must not cite Choi and
Svensson "as simply agreeing". **Loses SCS-111; the paper stays, because
SCS-112 is the same paper.**

### A14. A second demonstration of a design warning already made — 31 words

`chapters/08-singlecell-spatial.qmd:1221` [SCS-135, `@squair2021confronting`]

> "Where synthetic RNAs were added at one concentration to every well, per-cell
> differential gene expression methods called many abundant ones differentially
> expressed between groups of cells, and pseudobulk methods did not
> [@squair2021confronting]."

The paragraph earns its place: the map gives `sec-sc-assignment` "the design and
testing problem that follows", and the closing sentence ("A per-cell isoform
comparison without replicate structure inherits the warning") is what licenses a
gene-level result in an isoform chapter. **Keep the paragraph; it rests on
SCS-134, the eighteen matched bulk-and-single-cell experiments.** This second
result from the same paper demonstrates the same point a second way. **Nothing
leans on it. Loses SCS-135; the paper stays.**

### A15. Dai's gene-level reproducibility, where the section's own subject is isoform-level — 40 words

`chapters/08-singlecell-spatial.qmd:1158` [SCS-138, second half, `@dai2025precision`]

> "At gene level, the same brain preprint divided one donor's cells of one type
> into three groups and summed each [@dai2025precision]. The median coefficient
> of variation of gene expression between them was 0.68, against 0.11 to 0.39
> reported for bulk RNA-seq."

**Keep the first half of that paragraph**, the Jurkat library split between
PacBio and Nanopore R10, which is isoform-level and is `sec-sc-chain`'s own
subject. This second half is gene-level and its subject, how many cells a
reproducible estimate needs, is `sec-sc-assignment:1228-1233`'s. **What leans on
it: nothing.** `sec-sc-limits:1311-1318` points at `@sec-sc-assignment` for the
gene-level precision result, not here. **Loses a detail of SCS-138; the record's
first half stays.**

**Part A total: 521 words** (A10 carries no saving).

---

# B. Restatement across sections

Seventeen sections, nine writers, one-line summaries of each other's scope. The
duplication is systematic and it is the largest single saving available.

Owner is assigned from `SECTION-MAP.md`'s one-line scope. The other section
keeps a clause and an `@sec-` reference.

### B1. The Velten depth-and-model block, twice in full — cut 49 words

- `sec-bimodality:627-640` — 144 cells, 107 passing at a thousand molecules, 493 genes, DIC 393.
- `sec-sc-assignment:1248-1254` — three groups of 48 cells, 144, 107, 1,000, DIC 393.

Same four figures, both paragraphs. **`sec-sc-assignment` keeps it**: its scope
is "turning reads into isoform counts, and the design and testing problem that
follows", and a model comparison is a testing result. `sec-bimodality` keeps the
depth (144/107/1,000/493, which is its own unit argument) and loses the
partition and the DIC:

> "On those 107 cells the per-cell variance was partitioned into technical
> noise, random partitioning of molecules and a per-cell preference. A model
> allowing preference to vary beat one that did not by 393 in deviance
> information criterion, and the fit recovered a simulated value to within one
> per cent [@velten2015single]."

Note the same result appears a third time at `sec-sc-limits:1344-1348` and a
fourth in the closing paragraph at 1377. Both of those are proper
cross-references or the required closing judgement. Leave them.

### B2. Marinov's 282 genes and the pool-and-split control, three times — cut 54 words

- `sec-bimodality:677-688`
- `sec-sc-assignment:1235-1239`
- `sec-sc-limits:1373-1376` (the closing judgement)

**`sec-sc-assignment` keeps it**, where it is introduced as "a direct control"
and is the section's subject. `sec-bimodality` loses:

> "The same 15 cells gave 282 genes whose dominant splice junction differed
> between individual cells, after accounting for each gene's estimated copy
> number in that cell and for the stochastic capture of molecules. Very few
> appeared between pool-and-split libraries of the same material, which those
> authors read as evidence that the variation is biological
> [@marinov2014stochasticity]."

It keeps the preceding sentences, which are its own argument (one dominant
splice site is the norm; the exception is genes above 100 copies). The closing
paragraph's one-sentence version stays.

### B3. The wijewardena classification result, twice from one paper — cut 34 words

- `sec-sc-methods:319-329` [SCS-154] — the authors' own isoform-and-gene classifier does not consistently beat a gene-level random forest.
- `sec-sc-limits:1337-1341` [SCS-155] — four established annotation tools retrained on isoform matrices classify substantially worse.

**These are two different measurements, not one restated**, and SCS-155's note
says they "should be read together and not cited as independent": one says the
tools are wrong for isoform features, the other says fixing the tool did not
close the gap. **Both stay.** What goes is the apparatus in front of the first:

> "One group built a cell-type classifier on isoform-level features
> deliberately, then tested it by five-fold cross-validation on four long-read
> single-cell datasets. Each dataset supplied matched gene-level and
> isoform-level count matrices from the same cells."

The finding is in the sentence after it and survives. D3's fourteen words go
with this, counted once in D.

Rejected alternative, recorded so it is not reinvented: consolidating both
records into `sec-sc-limits` would cut 85 words from `sec-sc-methods`, but it
moves words into the section that is 480 over target and takes them out of the
one that is 17 over. Wrong direction.

### B4. The same 120-gene set counted two ways — report only, no cut

- `sec-isoform-only:167-177` — "120 genes switched which transcription start region dominated... Of those 120, **79** were expressed at similar levels in the two cell types."
- `sec-sc-methods:310-317` — "another preprint found **78** genes, from a set of 120, changing which transcript made up more than half the gene's output."

This looked like the chapter's one arithmetic collision and it is not. The
records settle it: SCS-161 counts how many of the 120 showed no gene-level
expression difference (79, and its note says 22 and 19 genes changing in the two
directions account for the rest of the 120), while SCS-162 counts how many
switched majority transcript (78). **Two different quantities of one 120-gene
set. The chapter is right and nothing should be changed.**

SCS-162's own note says its value is that "it converts a usage difference into a
statement about which molecule each cell type mostly makes, which is the form
the chapter's argument needs", so the `sec-sc-methods` sentence is load-bearing
and stays. Only the five-word cohort clause, "between two kidney cell types", is
stated twice, which is not worth an edit.

Recorded here because a reader comparing the two sections will see 79 and 78 and
reach for the harmonising edit. The harmonising edit would be wrong.

### B5. Cross-chapter: `sec-sc-limits` restates chapter 5's Olivieri pair — cut 36 words

`SECTION-MAP.md` told sections 15 and 16 to cross-reference `@sec-sc-chemistry`
rather than restate platform comparison. Section 17 got no such instruction. Two
of the three measurements in `sec-sc-limits:1298-1309` are already in
`chapters/05-long-reads.qmd:686-701`, and the third only looks duplicated:

| measurement | ch05 | ch08 | verdict |
|---|---|---|---|
| 1,416 against 9,802 computable splicing scores | L688-691, with figures | L1299-1302, with figures | **duplicate: cut from ch08** |
| 3'-biased droplet reads never reach some events | L690-692 | L1302-1303 | **duplicate: cut from ch08** |
| Saferali junction recall not falling toward the 5' end | L697-701, **qualitative, no figures** | L1303-1308, with 71.4, 80.2 and 14.4 per cent | **not a duplicate: ch08 holds the only figures. Keep.** |

So the cut is narrower than it first looks:

> "Droplet 10x data from the first of two human individuals yielded computable
> splicing scores for 1,416 genes, against 9,802 from plate-based full-length
> Smart-seq2 data. Those authors state that 3'-biased droplet reads never reach
> some splicing events [@olivieri2021splicing]."

Replace with a clause and the cross-reference the paragraph already ends on:
"Any claim about 3'-end protocols has to name the chemistry it means, and
`@sec-sc-chemistry` sets the platforms side by side." The Saferali figures and
their preprint qualifier stay, and the paragraph keeps its opening sentence,
which frames the dispute.

### B6. Cross-chapter, the other way: the PTPRC read-depth ceiling — no saving here

`sec-sc-limits:1290-1296` (72 words) and `chapters/05-long-reads.qmd:692-695`
both carry `@michalik2024ideis`'s ceiling of under a tenth of cells callable for
either CD45 isoform. **Chapter 8's version is the richer one** (the fitted
saturation curve, the 15,000 reads the authors call typical) and PTPRC is this
chapter's opening gene. One of the two should go and it should be chapter 5's.
Listed so the editor does not cut the wrong copy.

### B7. The Buenabad-Najar molecule thresholds, twice — cut 52 words

- `sec-sc-chain:1076-1083` — "a threshold of seven to ten recovered molecules", plus the note that the threshold assumes the ten per cent.
- `sec-sc-limits:1270-1284` — 44 molecules, 127 molecules, the ten captured, and the explicit statement that the three are different units.

**`sec-sc-limits` is the owner**: "Depth is the first bound, and the sources here
do not report it in one unit" is its opening sentence and the comparison is its
argument. `sec-sc-chain` keeps one clause and a cross-reference; it already has
the handoff at 1083.

### B8. The Jiang benchmark cohort, twice — cut 11 words

- `sec-sc-structure:119-132` — six methods, five datasets, 7,167 cells, 46 cell types, with the full argument about what a concordance benchmark can and cannot settle.
- `sec-sc-limits:1333-1337` — "Six single-cell splicing methods were benchmarked independently on 7,167 Smart-seq2 cells."

**`sec-sc-structure` is the owner.** `sec-sc-limits` needs only the 0.41 against
0.78 figure and a cross-reference, which it already has in the next sentence.

### B9. Westoby's underestimate, twice — cut 38 words

- `sec-sc-assignment:1189-1194` — genes with exactly four detected isoforms, agreement under 0.8, "The count of isoforms per cell was underestimated throughout."
- `sec-sc-limits:1365-1368` — "the recovered mean count of isoforms per gene sat below the truth, substantially so for almost all genes even at the higher depth."

**`sec-sc-assignment` is the owner.** `sec-sc-limits` should keep the authors'
recommendation, which is new there, and reach it by cross-reference. Note the
closing paragraph then refers to it a third time at 1380 ("One simulation
recovered fewer isoforms per cell than it had put there"), which is the required
closing judgement and stays.

### B10. Welch's 124 cell-cycle genes, twice — cut 11 words

- `sec-exclusive-choice:757-762` — the full result, 124 genes across G1, S and G2/M, with Rbm25's bimodal distribution.
- `sec-sc-assignment:1245-1246` — "and 124 genes differing between the G1, S and G2/M phases".

**`sec-exclusive-choice` is the owner**: the map gives it per-cell patterns that
track a cell-state covariate. Cut the trailing clause from
`sec-sc-assignment`, which keeps the 797 genes.

### B11. LongCell's 268 groups in 156 genes, twice — cut 15 words

- `sec-exclusive-choice:763-766` — "confident within-against-between cell heterogeneity estimates survived for only 268 meta splicing sites in 156 genes".
- `sec-sc-assignment:1264-1266` — "Its other two datasets gave 268 groups in 156 genes and 185 in 131 genes".

**`sec-sc-assignment` is the owner**: the map gives it the testing problem, and
there the figure is explicitly "the denominator of the tests run".
`sec-exclusive-choice` keeps the Serbp1 and Pkm results and reaches the
denominator by cross-reference.

### B12. Three restated cohort set-ups — cut about 40 words between them

- `@hagemannjensen2020smartseq3`'s 3,890-cell Smart-seq3 reference sample is set up at `sec-ptprc:41` and again at `sec-sc-methods:305`. Owner: `sec-ptprc`.
- `@isaev2025aging`'s 142,315 mouse cells and nuclei are set up at `sec-isoform-only:199` and again at `sec-brain-atlas:245`. Owner: `sec-isoform-only`.
- `@xiang2024scasl`'s 486 embryonic liver cells are set up at `sec-sc-structure:95` and again at `sec-sc-trajectory:355`. Owner: whichever keeps the lineage ordering, which is `sec-sc-trajectory`.

In each case two sections legitimately report different results from one
dataset. Only the cohort description needs to appear once.

### B13. Within one section, not across: `@kang2023infernape`'s 581 genes

`sec-apa-methods` uses the same 581 twice, at 553 (5705 against 581 differential
events) and at 584 (104 of 581 confirmed against bulk). Both uses are real and
different. Flagged only so a reader is not confused into thinking it is two
studies.

**Part B total, chapter-8 side: 340 words.** B1 49, B2 54, B3 34, B4 0, B5 36,
B6 0, B7 52, B8 11, B9 38, B10 11, B11 15, B12 about 40. B6 and B5's Saferali
row are excluded because chapter 5 should lose those copies, not chapter 8.
B3 overlaps D3 by 14 words, counted once in D.

**This total is 169 words lower than a first pass gives**, because three of the
apparent restatements are not restatements: B3 and B4 are two measurements each,
and B5's Saferali figures exist only here. Each of those three would have cost
the chapter a record or a set of figures. Noted because the same three will look
like easy wins to the next reader.

---

# C. Numbers that could go without losing the point

These are figures whose denominator, cohort or platform costs words to make a
sentence more precise about something the paragraph has already established.
Figures that **are** the argument are listed at the end of this part and must
stay.

| # | line | text to cut | words | why it goes |
|---|---|---|---|---|
| C1 | 75 | "at 3.7 and 4.5 per cent of the cells in the two donors" | 13 | The restriction is that endothelial cells were excluded. Their share does not change it. |
| C2 | 122 | "and 0.82 and 0.81 adjusted Rand index" | 7 | A second metric on the same two methods; the accuracies carry the paragraph. |
| C3 | 106 | "A figure caption puts 50,792 cells of all types in the splicing-based clustering, while the methods cap its input at 2,000 cells per sample." | **14 net** | Twenty-four words to establish that the source disagrees with itself. "The source's figure caption and its methods give different counts" does it. **Judgement call: this is a sentence about the evidence, which `CONTRIBUTING.md` protects.** Cut last. |
| C4 | 264 | "Another 21 to 25 per cent kept the same ratio." | 10 | Near-complement of the 62 to 67 per cent in the sentence before. |
| C5 | 267 | "and differed in 29 to 37 per cent" | 8 | Near-complement of the 54 to 61 per cent beside it. |
| C6 | 273 | "1,027 of them in more than one of the five cell types." | 12 | The paragraph's point is 1,278 falling to 270 under a reproducibility filter. |
| C7 | 274 | "of which 177 then differed in only one cell type" | 10 | Same. |
| C8 | 276 | "Of 778 orthologous events testable in human and mouse dermal fibroblasts by bulk RNA-seq, 269 differed in ratio between the species and 407 did not" | 25 | "The same authors found less divergence outside the immune system" is the claim; three numbers do not strengthen it. |
| C9 | 417 | "A further 4113 genes, 25 per cent, made intronic polyadenylation isoforms that change the encoded protein." | 16 | Unused by the paragraph, whose argument is that the 60 per cent is not a share of the 8129. The intronic subsection has its own figures. |
| C10 | 432 | "running from 0 for exclusive use of the most upstream site to 1 for the most downstream" | 17 | The index definition. "An index shift against a threshold" four sentences later is legible without it. |
| C11 | 466 | "It ran from 1009 with anti-CD3 and 1157 with anti-CD3 plus anti-CD28 at 8 hours to 2221 and 3169 respectively at 48 hours" | **12 net** | Four figures in two antibody conditions for "grew with time after stimulation". Keep one condition at both timepoints, so half the span survives. |
| C12 | 481 | "A 3'-tagged single-cell analysis covered 19,973 human cells in 12 clusters spanning five lymphoid lineages. It called 15,827 3' UTR sites and 4328 intronic sites across 10,176 protein-coding genes." | 29 | Six figures of apparatus before the argument, which is 2364 against 3021 genes. |
| C13 | 529 | "About 35 per cent of Microwell-seq reads span the cleavage site [@bi2026benchmarking]." | 11 | A second platform's figure, unused; "fewer than 15 per cent" makes the point that reading the cleavage site off the read is rare. |
| C14 | 570 | "A second is a sequence-based classifier, applied in the same benchmark to the sites one method found alone and no annotation confirmed. Over 62 per cent of those from SCAPE and from scAPA carried no poly(A) signal, and only about 20 per cent scored positive. Over 52 per cent of polyApipe's carried a signal [@bi2026benchmarking]." | 54 | **The biggest C item.** The section already has three stand-ins for truth: the canonical signal, reference concordance, and the flow-sorted experiment. The fourth adds no new kind of yardstick. |
| C15 | 579 | "The two readings of SCAPE do not contradict each other. The classifier figure covers only sites no other method called and no annotation held, and the concordance figure covers every site it called." | 33 | Thirty-three words resolving a contradiction the section created by printing C14. It goes with C14 and must not go without it. |
| C16 | 589 | "For sites all ten methods found, pairwise correlations ran above 0.9 for most of the methods, on those 10x Chromium datasets holding enough high-confidence sites." | 25 | "Agreement is easiest to find where it was already likely" is the whole content, and it is already the sentence before. |
| C17 | 783 | "at p equal to 0.91" | 5 | A p-value on a null result already stated as "contributed nothing significant". |
| C18 | 779 | "It ran 27 single cells of each of three human lines." | 11 | The design that matters is the two exon groups chosen to differ in flanking conservation; the per-line cell count is not used. |
| C19 | 946 | "Three coronal mouse brain slices held about 130,000 cells segmented from the imaged volume [@cohen2025whole]." | 14 | `sec-imaging`'s bound is probe count. The cell yield does nothing for it. |
| C20 | 953 | "spread evenly over all 90 bits" | 6 | Barcode-scheme detail inside a control the paragraph itself says was not run on isoforms. |
| C21 | 972 | "each cell returning 1,124 transcripts on average" | 7 | And "1,348,351 cells" can be "over a million": the exact count is not load-bearing. |
| C22 | 991 | "an odds ratio of 2.4" | 5 | Redundant with the 64 against 44 per cent stated in the same sentence. |
| C23 | 1094 | "SQANTI3 isoform filtering then left between 10.9 and 19 per cent." | 11 | Two filtering steps with two ranges each. One step makes the point that most reads do not survive. |
| C24 | 1147 | "falling to 1.3, 0.3 and 1.2 per cent across three subtypes" | 11 | Three decimals to say the excess fell when the population was split. |
| C25 | 1264 | "Its other two datasets gave 268 groups in 156 genes and 185 in 131 genes, all of them highly expressed [@fu2025longcell]." | **15 net** | The 88 groups in 57 genes already gives the denominator, and 268/156 duplicates `sec-exclusive-choice` (see B11). Keep "all of them highly expressed", which is the qualifier, so five words survive. |
| C26 | 1327 | "reaching about 0.24 at the top five hundred" | 8 | The top-ten overlap of zero to 0.05 is the figure that bites. |

Minor, not counted: the three decimals at 912 ("27.1, 55.5 and 29.3 per cent"),
the "190 and 951" cell counts at 1094, and the 57.4 per cent at 239, which is
the near-complement of the 42.6 beside it. Together another 20 words or so.

**Part C total: 389 words.** The quoted spans add to 415; C3, C11 and C25 each
need a replacement clause or keep a qualifier, so 26 words come back.

### Numbers that are the argument and must not be touched

- `sec-sc-structure:70-73`, the two-donor compartment accuracies (78/84/95 and 70/100/49). Chapter 11 sends readers here for them.
- `sec-isoform-only`'s 34.7 per cent, 71.9 per cent and "about half": chapter 13's accounting rows.
- `sec-sc-apa:423`, "Only about a tenth": chapter 13's fourth row.
- `sec-brain-atlas:226-228`, 75 per cent and 24.4 per cent: chapter 5 promises this.
- `sec-sc-limits:1270-1281`, the 44, the 127, the ten and the 200. These are four units that do not form one threshold, and saying so is the section.
- `sec-apa-methods:548-563`, the 92,598 / 28,367 / 15,252 spread and the 5705-against-581 pair with 544 of 581 nested inside. The spread is the finding.
- `sec-spatial-resolution:879-880`, the median 1,917 UMIs and 974 isoforms per 55-micrometre spot: the section's anchor.
- `sec-sc-limits:1312-1315`, 158,786 against 25,879 junctions for an abundant against a 68-cell type: the cell-number bound itself. **Note this sits just past the B5 cut; do not take it with it.**
- `sec-exclusive-choice:737-740`, 3.2 of 14 against 3.0 of 12: the "real but partial" finding.
- `sec-bimodality:617-618`, nine per cent and twenty per cent above the binomial minimum: the contested measurement.

---

# D. Paragraph endings that tell the reader what to conclude

Three kinds of closing sentence appear in this chapter and only one of them is a
defect.

**Keep:** a scope qualifier travelling with a number ("The unit is a gene in a
cell class, not a cell"; "Those are shares of the pooled differences, not of
genes in general"; "The unit is a spot and not a cell"). **Keep:** an `@sec-`
handoff. **Keep:** synthesis that sets sources against each other, such as
`sec-sc-structure:111-117`, which is the best paragraph in the chapter.

**Cut:** a verdict, or an uncited tally of the evidence base. Those follow.

| # | line | text | words | end the paragraph on this instead |
|---|---|---|---|---|
| D1 | 52 | "That weighs one reading of the isoform against another." | 9 | "...the two being correlated rather than equivalent [@michalik2024ideis]." |
| D2 | 32 | "Three chemistries find PTPRC splice forms differing between immune cell populations, and not all from one group." | 17 | The paragraph-opening version of the same defect. No record counts chemistries, and this is the exact form the chapter-7 review caught ("Two chemistries have now moved exon 10"). Open on the finding: the mouse result, then the independent Smart-seq2 group. |
| D3 | 327 | "which is the form such a result is least likely to take by accident." | 14 | Keep the fact as a clause ("in a preprint from the method's own authors") and drop the verdict. Goes with B3 if B3 is taken. |
| D4 | 359 | "No other result here carries a control of that kind." | 10 | "...and shuffling it destroyed the progressive shift in splicing [@xiang2024scasl]." |
| D5 | 640 | "All of that is one study rather than four." | 9 | The independence point is required, but as a clause where the paragraph opens ("The poly(A) study states its own depth"), not as a closing tally. |
| D6 | 687 | "The depth figures above arrive in units that no single threshold can span." | 13 | "...not a detection limit." `sec-sc-limits:1281` already says "Those numbers do not form one threshold", and that section owns the unit problem. |
| D7 | 830 | "One software stack of those authors' own called both sets." | 10 | Already said at 822-823 ("across four datasets from one group, and those four share sections with one another"). End on 149 of 2,907. |
| D8 | 838 | "That assessment comes from the same preprint." | 7 | "Both of those counts were read from a preprint" appears at 814. End on the mixed model controlling inflation only in part. |
| D9 | 931 | "A spatial isoform result measured on spots carries two unknowns the section cannot resolve: how many cells the unit held, and which of them the isoform came from." | 28 | "Both tests were run by one group on its own data." The cut sentence restates the section heading, its opening sentence at 877, and its own 903-908. |
| D10 | 947 | "What the panel found there belongs to @sec-spatial." | 7 | `sec-spatial:861` already points here. A two-way handoff needs one direction. |
| D11 | 1149 | "The same logic covers isoform heterogeneity reported inside an annotated type." | 11 | **This sentence is SCS-112's `note:`, nearly word for word**, and a note is not citable. It is the extension by analogy that justifies a gene-level paragraph in an isoform chapter, so it should be *promoted to a claim*, not asserted. Until then, end on "Most of the apparent dropout was unresolved cell-type structure." |
| D12 | 1163 | "A zero is more often a lost molecule than an absence. Reading one as an isoform the cell does not make needs enough recovered molecules of that gene," | 28 | A whole closing paragraph restating the section's own opening sentence ("Every single-cell number begins with a loss") and the threshold already given at 1076-1083. Keep only the handoff clause. |
| D13 | 1341 | "That comparison is reported in a preprint too." | 8 | Attach "in a preprint" to the sentence it qualifies. The trailing "too" is the register. |
| D14 | 1355 | "Sorting exons by cell-state association is not apportioning variance between sources." | 11 | "...of a published Smart-seq2 dataset of 1,067 mouse midbrain dopamine neurons [@buenabadnajar2022psix]." The paragraph has already said twice that no decomposition exists. |
| D15 | 992 | "All of these counts come from one study." | 8 | Lowest priority of the fifteen: the independence point is right, but it belongs as a clause where the study is introduced at 983. |

Also noted and **not** cut: `sec-brain-atlas:281-287`, the whole 78-word
reconciliation paragraph ("These two bodies of evidence are not opposites,
because they do not measure the same quantity"). This is synthesis and it is
good. But it exists to untangle a confusion the section created by printing 215
words of Nergaon material at full length. Take C4-C8 first; if the paragraph
still needs 78 words of untangling afterwards, the Nergaon material is the
problem, not this paragraph.

**Part D total: 190 words.**

---

# E. What must not be cut

### The five linked section identifiers

The build breaks without them. All five are present and must keep their exact
`{#...}` form:

| identifier | line | linked from |
|---|---|---|
| `sec-sc-structure` | 59 | `13-accounting.qmd:68`, `11-transcript-to-protein.qmd:251` |
| `sec-isoform-only` | 134 | `13-accounting.qmd:30,31,32`, `05-long-reads.qmd:703,744` |
| `sec-brain-atlas` | 220 | `05-long-reads.qmd:680,705,745` |
| `sec-sc-methods` | 289 | `05-long-reads.qmd:706` |
| `sec-sc-apa` | 391 | `13-accounting.qmd:33`, `11-transcript-to-protein.qmd:124` |

### The specific results those chapters promise are here

- **`11-transcript-to-protein.qmd:251`** says "`@sec-sc-structure` gives the accuracies". The two-donor k-means accuracies at **65-76** stay in full: 78, 84 and 95 per cent in one donor, 70, 100 and 49 per cent in the second. C1 trims only the endothelial share.
- **`13-accounting.qmd:68`** now says "`@sec-sc-structure` gives them all, together with the reason counting them does not settle the question", and adds that "the analyses on the other side now outnumber" the negative. **Chapter 13 was edited during this review and this promise got larger.** What must stay is therefore more than both sides:
  - the framing at **61-63**, "Four analyses report it, one published result did not find it, and the count is not what settles it";
  - all four positives: the monocyte split at **65-67**, the ARHGAP15 T cell split at **83-88**, the breast and embryonic-liver clusters at **88-98**, and the two T cell states at **100-109**;
  - the Benegas annotation-free negative at **78-81**;
  - the reason the count does not settle it, at **111-117**: "How the positive cases were characterised matters more than how many there are."

  Nothing in parts A, B, C or D touches any of that. The only cuts proposed in this section are C1, C2 and C3, all apparatus.
- **`05-long-reads.qmd:705`** says "`@sec-brain-atlas` charges regional differences to one compartment". The accounting at **222-230** stays: 75 per cent to one compartment, 24.4 per cent to both, one gene to neither.
- **`05-long-reads.qmd:706`** says "`@sec-sc-methods` separates two T cell states by one receptor's isoform". The IL23R result at **291-296** stays, with its single-donor qualifier. **B3 cuts a different paragraph of that section and leaves this one.**
- **`05-long-reads.qmd:703`** and **`:744`** send readers to `sec-isoform-only` for the share gene-level counting cannot explain, and to `sec-brain-atlas`. Both sections keep their leading figures.
- **`11-transcript-to-protein.qmd:124`** says "`@sec-sc-apa` gives the cell-type dimension of the same choice". `sec-sc-apa` keeps its cell-type results; C9-C13 trim apparatus only.

### Chapter 13's accounting rows: there are four, not three

`check_accounting.py` reads the claim records rather than this chapter's prose,
so the gate will not fail if a figure goes. But chapter 13 names each row's
"Home" as "the section where the result is stated in full", so all four figures
must stay in this chapter's prose:

| ch13 row | figure in ch08 | line |
|---|---|---|
| "about seven in ten" `@joglekar2024singlecell` | "About 71.9 per cent of genes" | 152 |
| "about a third" `@mantri2026splice` | "28,469... That is 34.7 per cent" | 143 |
| "about half" `@tzaban2025rna` | "only about half of the isoforms differentially expressed within a cluster" | 160-165 |
| "about a tenth" `@fansler2024quantifying` | "Only about a tenth of differential 3' UTR events coincide with a change" | 423 |

The fourth is homed at `@sec-sc-apa`, not `@sec-isoform-only`, which is why it
is easy to miss when cutting that section. Chapter 13's own text warns that the
Fansler and Tzaban rows read in the opposite direction from the rest, so
the sentences that state which way round they go must survive with them:
"Those gene counts come from a wider cohort than the switching figure does" (419)
and "That is the share visible at gene level, so the isoform-only part is the
half left over" (164).

### The figure block and its lead-in

**602-609** stays whole. The figure block itself:

```
![Three illustrative populations of cells, each with the same population mean.
A bulk assay returns one number for all three, which is why the question had to
be asked in single cells.](../figures/within-cell-isoform.svg){#fig-within-cell width=100%}
```

and the three sentences at **602-605** that set it up ("A bulk inclusion level of
one half is compatible with two very different populations of cells..."). The
caption is the only place the chapter explains why the question had to be asked
in single cells at all, and the lead-in is what the caption refers back to.
`check_figures.py` needs the identifier; the paragraph needs the lead-in.

---

# Totals

| part | saving |
|---|---|
| A, passages carrying no argument | 521 |
| C, numbers | 389 |
| D, moral endings | 190 |
| **A + C + D, deduplicated** | **1,100** |
| B, restatement (chapter-8 side only) | 340 |
| **all four** | **1,440** |

A10 carries no saving, and that is the point of listing it: it was the safest
looking cut in the chapter and it holds a qualifier the record requires. D3's
fourteen words sit inside B3's span and are counted once, in D. B4, B6 and B5's
Saferali row carry no saving because they are not restatements.

The chapter is **2,961 words over** the 10,500 budget. **This list reaches 1,440
of that, just under half.** The remaining 1,521 cannot come from restatement,
decoration or register. It has to come from records: about thirty-seven of them,
at the book's measured 41 words per record.

### Where those thirty-seven should come from

`CONTRIBUTING.md` says a chapter is finished when its cases are covered and that
the selection criterion is how well a case is evidenced. Applied to this
chapter, that points at three sections and names candidates.

**`sec-apa-methods`, 19 records for 750 words, running at 938.** The section's
case is made by three records: the two kinds of caller, the agreement score of
0.08 to 0.21, and the 92,598 / 28,367 / 15,252 spread. Candidates beyond those:
SCS-191 and SCS-192 (`@chamberlin2024avidity`, polyApipe's own mispriming
flags), SCS-187 (`@moon2024polyasite`, why the atlas pooled by tissue), SCS-201
(`@jiang2025spatialapa`, a third concordance reference), SCS-199 and SCS-200
(`@burri2021shortening`, two datasets making one point about scale), and the
third of the three `@bi2026benchmarking` agreement records.

**`sec-sc-apa`, 24 records for 900 words, running at 1,213.** A1 and A11 above
take SCS-212 and SCS-218. Further candidates: SCS-204 and SCS-205 (the pig atlas
appears twice, at 431 and 479, and its only function both times is to be a third
incompatible unit), SCS-217 (`@singh2018intronic`, measured by bulk 3'-end
sequencing rather than single-cell, so the section inherits a bound rather than
reporting a result), and one of SCS-210 / SCS-211, which are two records from
`@blake2024alternative` on one activation time course.

**`sec-sc-chain`, 22 records for 800 words, running at 1,013.** A13 takes
SCS-111. Beyond it: SCS-104 and SCS-137 are both `@svensson2017power`, and
SCS-110's note states that SCS-104, SCS-137 and SCS-110 "are one line of work
rather than three measurements" because two of the five control datasets come
from that 2017 paper. The chapter presents them at 1060-1068 and 1136 as
separate strands. That is an independence problem as well as a length problem,
and it is worth a records pass before it is worth a cut.

What should **not** be raided for the thirty-seven: `sec-exclusive-choice` (735
words) and `sec-bimodality` (1,097). Those hold the only measurements in the
chapter where per-cell exclusivity is measured rather than inferred, and the
chapter's central question lives in them.

### Three things for the records pass rather than the editor

1. **`sec-sc-chain:1149`** (D11) is SCS-112's `note:` asserted as a conclusion.
   A note is not citable. Promote it or drop it.
2. **SCS-229's** unused half, that the excitatory-neuron result went against the
   authors' own stated expectation, lives only in a note and is stronger than
   the confidence-interval detail A12 cuts.
3. **SCS-104 / SCS-137 / SCS-110** are presented as independent and the records
   say they are not (see above).

# Judgement

**This chapter is long for both reasons, and the two are separable.**

It has a lot to say. Its three best sections, `sec-sc-structure`,
`sec-bimodality` and `sec-isoform-only`, are long because they hold several
sources against each other inside a paragraph and say what differs: four
positive clustering results against one published negative, with the observation
that three of the four also differed in expression; a poly(A) measurement and a
single-molecule imaging measurement that look opposed until the first study's
authors say they are not; six numbers for isoform-only variation that count six
different things, each with its unit attached. That is what `CONTRIBUTING.md`
asks for and it costs words legitimately. The closing paragraph of
`sec-sc-limits` is a genuine chapter ending: it names what no source supports
and leaves the question open rather than resolving it.

But the back half was assembled from a list, and the evidence is structural
rather than impressionistic. Four of the five most over-target sections are
`sec-sc-limits`, `sec-sc-assignment`, `sec-sc-chain` and `sec-sc-apa`, and
`sec-sc-limits` is 69 per cent over on its own. Those are the sections that
re-report measurements another section already owns: the Velten depth block
twice, Marinov's pool-and-split three times, Westoby twice, Welch's 124 twice,
LongCell's 268 twice, the Jiang benchmark twice, Wijewardena twice, and the
whole of chapter 5's `sec-sc-chemistry` once more. A writer who could see only a
one-line summary of a neighbour's scope wrote the measurement out in full rather
than risk the reader not having it, nine times over. That is a process defect,
not a writing defect, and it accounts for 340 words once the three apparent
duplicates that are not duplicates are set aside.

The second symptom is the one the earlier reviewers named. The chapter's
characteristic move is a measurement followed by a sentence saying what it does
not show, and most of those sentences are the best thing in the book: "the unit
is a gene in a cell class, not a cell" is worth more than the figure it
qualifies. But the same move runs twice in `sec-apa-methods` and
`sec-spatial-resolution` without a measurement under it, and then the paragraph
ends on a verdict about the evidence base rather than on evidence: "that
assessment comes from the same preprint", "one software stack of those authors'
own called both sets", "all of that is one study rather than four". Fifteen of
those, 190 words. And one of them, at 1149, is a research-pass note asserted as
a conclusion, which is the defect this project's own memory says keeps
recurring.

The test that settles it: `sec-sc-apa` and `sec-apa-methods` together run to
2,151 words, a fifth of the chapter, on where a transcript ends and which tool
said so. `sec-exclusive-choice`, which holds the protocadherin and Dscam1
measurements, the only places in the chapter where per-cell exclusivity is
actually measured rather than inferred, runs to 735. The chapter's cases are not
in proportion to its words, and the 1,521 words this list cannot find should
come out of the first pair rather than the second.
