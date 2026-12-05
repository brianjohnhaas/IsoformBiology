## CD45 splice forms mark T cell subsets {#sec-ptprc}

@sec-cd45 treated CD45 as a receptor whose splice choice tunes signalling. In
single-cell data the same gene does a second job, as a label on T cell subsets.
The careful version of that is narrower than the usual telling. PTPRC isoform
usage adds subset information that PTPRC gene counts do not carry, not that the
subsets are otherwise indistinguishable.

In a 10x 5' dataset of CD8 T cells, an isoform caller and matched CITE-seq
surface staining of the same cells agreed. Naive cells and some memory or
effector cells carried the CD45RA form. Central memory, some effector memory
and MAIT cells carried CD45RO [@michalik2024ideis]. Those authors then used
that pattern to label five of their clusters as effector-memory cells that
re-express CD45RA. The annotation and the splicing signal are therefore not
independent of each other.

Three chemistries find PTPRC splice forms differing between immune cell
populations, and not all from one group. The same caller on mouse leukocytes
found Cd45 splice forms subset-restricted there too, Cd45RB marking naive and
central memory T cells plus NK cells, and Cd45RC essentially unused
[@michalik2024ideis]. An independent group worked in Smart-seq2 data from the
hepatocellular-carcinoma-infiltrating lymphocytes of a single donor. The PTPRC
intron 3-5 usage ratio came out low in natural killer cells and higher in CD4
and CD8 T cells, rising across T cell subtypes ordered from naive to activated.
The gene itself was expressed in every leukocyte type examined
[@jiang2026assessment]. A Smart-seq3 dataset of 3,890 cells, reported as a
preprint, resolved PTPRC into a full-length form and a form missing three
consecutive exons. Those two were the main forms present across human immune
cell types, and their ratio differed significantly between those types
[@hagemannjensen2020smartseq3].

None of this measures what the isoform state adds to a standard marker panel.
The nearest result benchmarked the transcript-based CD45 call against a
CITE-seq antibody readout of CD45RA and CD45RO on the same CD8 T cells. The two
agreed on which clusters carried which isoform, but the antibody readout
performed better cell by cell, the two being correlated rather than equivalent
[@michalik2024ideis]. That weighs one reading of the isoform against another.
Where a subset assignment did come from this gene, other evidence came too. In
human CD4 T cells read with a 5' kit, one cluster combined a raised CD45RA
transcript signal with effector gene expression. Those authors read the
combination as suggesting terminally differentiated effector memory cells
[@michalik2024ideis].

## Whether splicing finds new cell populations {#sec-sc-structure}

The load-bearing claim of this chapter is that isoform data resolves cell
populations expression data misses. Four analyses report it, one published
result did not find it, and the count is not what settles it.

Splice-isoform quantification split human blood classical monocytes into two
subpopulations that gene-expression clustering of the same cells did not
resolve [@olivieri2021splicing]. Splicing also carries enough information to
place a cell in its compartment. Unsupervised k-means clustering, with k fixed
at three, was run on the splicing scores of just two ubiquitously expressed
genes. It placed individual human cells in their annotated tissue compartment
at 78, 84 and 95 per cent for stromal, epithelial and immune cells in one
donor. In a second donor holding a third as many cells the figures were 70, 100
and 49 per cent [@olivieri2021splicing]. Two restrictions on the test travel
with those accuracies. The cluster number was set rather than learned, and
endothelial cells were left out of the test, at 3.7 and 4.5 per cent of the
cells in the two donors.

Against that sits an annotation-free analysis of two large mouse single-cell
atlases. It found splicing strongly tied to cell identity and yet, in those
authors' hands, never revealed a cell subpopulation that expression clustering
had missed [@benegas2022robust].

Three further analyses fall on the positive side. Full-length single-cell reads
from 5,063 T cells of six hepatocellular carcinoma patients, already assigned
to 11 subsets, split the naive CD4 cluster by expression of one ARHGAP15
isoform. The isoform-positive cells had 174 genes more highly expressed in
them, a set significantly overlapping published markers of an activated state.
Clustering the same cells on gene expression gave a different partition which,
in those authors' words, may not identify that state [@liu2021desj]. Clustering
422 Smart-seq2 triple-negative breast cancer cells from one patient on
splicing-event probabilities gave three clusters largely inconsistent with the
expression-derived clusters of those cells. One of the three, 115 cells, scored
as more differentiated than the others. It carried fewer single-nucleotide
variants and expressed tumour-promoting pathway genes at lower levels, which
those authors read as an early tumour stage [@xiang2024scasl]. The same method
on 486 embryonic liver cells isolated a cluster annotated as cholangiocytes,
sitting between the two lineages. Those cells were enriched for both
cholangiocyte and hepatocyte functional gene sets at once [@xiang2024scasl].

Only one of the four repeats in a second dataset. In a six-patient
hepatocellular carcinoma training cohort profiled with a full-length droplet
protocol, splicing-based clustering sorted T cells into two states. The two cut
across the twelve transcriptionally defined T cell subclusters rather than
coinciding with them, and reappeared in an independent seven-patient dataset
with the transcriptional subsets nested inside them [@peng2026tcellsplicing].
How many cells went into that clustering cannot be settled from the source. A
figure caption puts 50,792 cells of all types in the splicing-based clustering,
while the methods cap its input at 2,000 cells per sample. No cited line gives
a count for the T cells behind the two states.

How the positive cases were characterised matters more than how many there are.
In three of the four, the splicing-defined population also differed in gene
expression: 174 genes in the T cell split, tumour-promoting pathway genes
expressed at lower levels in the breast cluster, and 371 genes against 134
between the two T cell states. What all four establish is that expression
clustering as those authors ran it did not draw the boundary, not that the
populations are otherwise indistinguishable by expression.

A concordance benchmark cannot settle it either. Six single-cell splicing
methods were run on five Smart-seq2 datasets totalling 7,167 cells annotated
into 46 cell types. The best two assigned cells to their annotated type at 0.89
and 0.88 accuracy on splicing-derived features alone, and 0.82 and 0.81
adjusted Rand index. Each figure is a mean over the five datasets, at whichever
parameter combination maximised a composite score computed against those same
annotations [@jiang2026assessment]. Those are agreements with an annotation,
not the outcome of a contest between two kinds of feature. They do not say that
splicing features beat expression features. The same group calls their own
clustering score a cautious measure, because it rewards agreement with
cell-type labels themselves derived from gene expression. It can score a method
lower where splicing-based groupings depart from those labels, and so may
understate what splicing contributes where that annotation captures a
population badly [@jiang2026assessment].

## Isoform change without gene change {#sec-isoform-only}

Five single-cell numbers answer how much isoform difference gene-level counting
cannot see, and they do not all count the same thing. Each needs its axis, its
unit and its thresholds attached.

The widest in scope is a cross-tissue single-cell long-read atlas, reported as
a preprint. Of 81,939 gene-by-cell-class pairs clearing a differential isoform
usage threshold of 0.1 absolute fraction change at adjusted p below 0.01,
28,469 showed no differential expression of the gene. That is 34.7 per cent,
with differential expression called at a log2 fold-change above 0.5 and
adjusted p below 0.05 [@mantri2026splice]. Another 12,138 showed no detectable
expression change at all. Both halves are threshold calls, and the two sets
differ, so the fraction says as much about the cut-offs as about the biology.
The unit is a gene in a cell class, not a cell.

A mouse brain atlas of 204,725 cells from hippocampus, visual cortex, striatum,
thalamus and cerebellum counts genes rather than gene-and-cell-class pairs. Its
fraction is larger and is not the same quantity. About 71.9 per cent of genes
carried isoforms whose variation along at least one of three axes,
developmental age, brain region and cell subtype, did not track the gene's own
expression [@joglekar2024singlecell]. At least 36.6 per cent also varied in
isoform usage between cell types on top of variation along one of those axes.
That second figure is a lower bound, and the study's human material, a separate
set of six adult hippocampi, enters neither number.

The third number counts isoforms rather than genes, in a preprint single-cell
long-read atlas of human CD8 T cells. It reports that only about half of the
isoforms differentially expressed within a cluster arose from genes
differentially expressed at gene level as well [@tzaban2025rna]. Those authors
read the remainder as isoform-specific regulation. That is the share visible at
gene level, so the isoform-only part is the half left over.

Two further figures resist the same column. In the 5,063-cell T cell dataset,
the overlap between differentially spliced and differentially expressed gene
sets ran from 11 to 37 per cent across clusters [@liu2021desj]. The source
states the two sets in one order in its text and the other in its figure
caption, so the ratio's direction is unsettled. No isoform-only fraction should
be taken from its complement. In a preprint on 10x 5' single-nucleus data from
five healthy human donors, 120 genes switched which transcription start region
dominated between two kidney tubule cell types. The usage difference required
was more than 20 percentage points [@fu2025tsrdetector]. Of those 120, 79 were
expressed at similar levels in the two cell types. That one is about which
start site a gene uses, not which exons it splices.

A sixth measurement asks something else again. A preprint grouped 80,557 mouse
Smart-seq2 cells into 76 tissue-and-cell-type pairs, each with at least fifty
cells in the young and the old group. Adding latent splicing-programme
activities to gene-expression features significantly improved prediction of the
animal's age in 46 of the 76 pairs, at a false discovery rate below 0.05
[@isaev2025aging]. That counts how often isoform features carry age information
gene-level features lack, not genes changing isoform without changing total.
Those authors also report that expression alone was often the better age
predictor.

Where the variation sits has been partitioned twice, and not in the same
quantity. One scored 640 cell-type-by-sample profiles of the cross-tissue atlas
with a degrees-of-freedom-corrected partial omega-squared. How widely a gene
spread its expression across isoforms tracked cell type more strongly than
tissue of residence, at means of 0.062 against 0.047 [@mantri2026splice]. Which
isoforms a gene used contributed comparably from cell type and from tissue.
Collapsing the annotation from 144 fine types into 34 broad ones moved the
balance towards tissue, so it depends on how finely cell type is annotated. The
other partition, in that same ageing preprint, took twenty latent splicing
programmes across 142,315 mouse cells and nuclei spanning 159
tissue-and-cell-type pairs, entered as one combined label. That label accounted
for most of the variance in 13 of the 20 programmes, and the remaining seven
were driven mainly by its interaction with age. The dataset of origin accounted
for under one per cent in nearly all of them [@isaev2025aging]. Combining
tissue with cell type is why this cannot be read as cell type beating tissue,
and what it contributes instead is the batch term.

Two further results qualify this rather than adding another fraction. One of
them sits inside a single annotated cell type. For a developmental gene with a
neuron-specific isoform, part of a granule neuroblast population used the
excitatory-neuron isoform while the rest used the non-neuronal one. Those
authors suggest that may mean the neuroblasts are not one population
[@joglekar2021spatially]. In two-donor Nanopore single-cell blood data, also a
preprint, allele-specific effects on a gene's total expression varied far more
between cell types than allele-specific effects on which isoform the gene used.
Among genes passing those authors' cell-type-dependence threshold, 36 varied
strongly in expression imbalance against 2 in isoform-usage imbalance
[@xu2026longallele]. That contrast is about allelic imbalance in isoform usage,
a cis-genetic effect, and not about isoform usage itself, so it leaves the
partitions above standing.
