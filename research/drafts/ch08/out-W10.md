## Assigning a read to an isoform, and testing a difference {#sec-sc-assignment}

Every isoform result in this chapter starts with a read charged to one
transcript. Smart-seq3 is the favourable case here, keeping full-length coverage
while putting the UMI at the 5' end. Across 369 mouse fibroblasts it pinned 53
per cent of reconstructed molecules to a single annotated Ensembl isoform. For
molecules from genes with more than one annotated isoform the figure was 41 per
cent [@hagemannjensen2020smartseq3]. Those figures are reported in a preprint
rather than in a journal. The lower figure is the one that matters, since a
single-isoform gene poses no isoform question. Such molecules were counted and
then left unassigned, which is not the loss @sec-sc-chain describes. Chemistries
differ in what they reach, and @sec-sc-chemistry compares them.

The arithmetic of isoform quantification is accurate where the molecules
survive, and loss is what bounds it [@westoby2018simulation]. That conclusion
comes from a simulation benchmark of five quantifiers on 271 mouse embryonic
stem cells sequenced at over seven million reads per cell. Restricted to
isoforms that read as zero in fewer than a fifth of cells, four of the tools
reached rank correlations of 0.977 to 0.996 with the true abundance
[@westoby2018simulation]. Without that restriction, even the best tool got only
83 per cent of the isoforms it called expressed right [@westoby2018simulation].

A later simulation modelled dropout and quantification error explicitly. It took
genes with exactly four detected isoforms in human embryonic stem cells,
sequenced at about one and about four million reads per cell. Agreement between
the isoforms simulated as expressed and those detected stayed under 0.8 at best.
The count of isoforms per cell was underestimated throughout
[@westoby2020obstacles]. That scope is genes already showing several isoforms.

An isoform missing from the annotation is the harder case. One benchmark deleted
4,412 expressed isoforms from the GENCODE reference each tool was given, 15 per
cent of those present. On simulated 10x 3' Nanopore data, recovery of them as
novel transcripts topped out at an F1 of 73 per cent [@hamraoui2026benchmark].
In the same benchmark's real data, 75.6 per cent of isoforms called novel were
seen in ten or fewer cells, against 50.8 per cent of annotated ones
[@hamraoui2026benchmark]. Rarity is ordinary among annotated isoforms, so that
difference is not a false-positive rate.

One group's answer is to change the unit of testing. Because annotations are
incomplete, those authors state, a transcript absent from the annotation is
assigned to the wrong entry. They recommend testing groups of related splice
sites rather than single isoforms, which also cuts the number of hypotheses
[@fu2025longcell]. That is their judgement rather than a measurement. What such
a test recovers was measured in a different benchmark, against a known answer.
Asked which genes switch isoform between three simulated cell types totalling
630 cells, Bambu recovered 6 of the 18 switches present. Isosceles with
wf-single-cell found five with one false positive, FLAMES found three, and
Sicelore 2.1 on its own found none [@hamraoui2026benchmark].

The design problem underneath belongs to gene-level work as much as to this
chapter. Eighteen experiments ran the same purified cells and perturbations as
both bulk and single-cell RNA-seq in the same laboratories. All six of the
fourteen differential gene expression methods that first summed each replicate's
cells into a pseudobulk agreed better with the bulk answer than any method
testing cells individually [@squair2021confronting]. Where synthetic RNAs were
added at one concentration to every well, per-cell differential gene expression
methods called many abundant ones differentially expressed between groups of
cells, and pseudobulk methods did not [@squair2021confronting]. Both results are
gene level, and nothing in the mechanism turns on the feature being a gene. A
per-cell isoform comparison without replicate structure inherits the warning.

Cell number sets a floor on gene-level precision as well. In one preprint
analysis, variability between constructed replicates fell as more cells went
into each. About 500 cells of one type were needed, across five of the datasets,
before the median coefficient of variation for excitatory neurons approached the
0.1 that bulk expression quality control uses. No other cell type reached 0.1,
and none had 500 cells sequenced [@dai2025precision].

Whether a per-cell difference is real has a direct control behind it. Single
GM12878 cells were set against libraries from a parallel pool of the same line,
lysed together and split into as many reactions. That comparison found 282 genes
whose dominant splice junction differed between cells, and very few differences
between the split libraries [@marinov2014stochasticity]. SingleSplice instead
asks whether a gene's isoform ratio varies more between cells than a model
trained on 96 ERCC spike-ins added at constant amounts allows. Across 4,186
artificial two-isoform genes it detected 86 per cent of constructed switches,
falling to 69 per cent once the swapped levels came within twofold of each other
[@welch2016robust]. In published mouse embryonic stem cells from one line the
authors found 797 genes varying beyond that model, and 124 genes differing
between the G1, S and G2/M phases [@welch2016robust].

One explicit separation of sources works on polyadenylation site choice. Two
Bayesian models were fitted to 3' UMI data from three groups of 48 mouse
embryonic stem and neural stem cells. They separate capture noise, the random
assortment of a cell's molecules between isoforms, and genuine per-cell
preference. Of 144 sequenced cells, the 107 passing a threshold of 1,000
observed molecules entered the analysis. A deviance information criterion
difference of 393 favoured the model allowing preference [@velten2015single].

Two bounds on reading such results remain. BRIE learns a prior for each exon's
inclusion from 735 features of the surrounding sequence. It can then fill in an
isoform ratio for a gene with no reads at all, at a Pearson correlation of 0.6
to 0.7 [@huang2017brie]. A ratio supplied without reads is a prediction from
sequence whose prior is shared across cells, so it cannot also be evidence that
cells differ. The second bound is the denominator of the tests run. The
long-read pipeline reporting widespread within-cell isoform mixing had a
confident between-cell dispersion estimate for only 88 groups of splice sites in
57 genes in its single-cell colorectal dataset. Its other two datasets gave 268
groups in 156 genes and 185 in 131 genes, all of them highly expressed
[@fu2025longcell].

## Limits from cell number and testing {#sec-sc-limits}

Depth is the first bound, and the sources here do not report it in one unit. The
model behind the coverage-artefact argument in @sec-bimodality gives its figures
in molecules. An average of 44 mRNA molecules of the gene in the cell gives only
a fifty per cent chance of observing an intermediate inclusion value when the
true value is one half. For the same odds at a true value of 0.1 or 0.9, 127
molecules are needed. At an assumed ten per cent capture efficiency the authors
rounded that to a working threshold of ten captured molecules
[@buenabadnajar2020coverage]. An independent stochastic model of splicing also
works in molecules, and measures something else. Its peak cell-to-cell spread of
exon inclusion depended on the cell's total transcript count and on nothing else
in the model, approaching the deterministic value above about 200 molecules per
cell [@horn2023positiondependent]. Those numbers do not form one threshold. The
44 and the 127 are molecules present in the cell, set by detection odds. The
ten, by contrast, is molecules captured. The 200 is where a model's cell-to-cell
spread reaches its deterministic value.

Reads per cell is a third unit, and the one experiments are designed in. The
authors of that spike-in noise model found the number of alternative splicing
paths detected above 10 RPKM rose roughly linearly with read depth per cell.
They read the usual depths as too shallow for the transcriptome's complexity
[@welch2016robust]. The alternatively spliced exons of PTPRC sit towards the 5'
end of the transcript. Subsampling one pool of one published 3' gene-expression
dataset of human blood mononuclear cells put the ceiling on cells callable for
either CD45 isoform below a tenth, read off a fitted saturation curve rather
than observed. Reaching half of that ceiling would need several hundred thousand
reads per cell for CD45RA, against the 15,000 the authors call typical
[@michalik2024ideis].

Whether 3'-end data reaches internal splicing is disputed, and the two results
come from different chemistries. Droplet 10x data from the first of two human
individuals yielded computable splicing scores for 1,416 genes, against 9,802
from plate-based full-length Smart-seq2 data. Those authors state that 3'-biased
droplet reads never reach some splicing events [@olivieri2021splicing]. A
combinatorial-indexing assay, itself 3'-biased, measured no such decay. Among
junctions detected in at least 95 of 190 donors in bulk, recall was 71.4 per
cent within 500 bases of the 3' terminus and 80.2 per cent for junctions 50 to
100 kilobases upstream. Against the whole confident bulk junction set, that same
assay recovers 14.4 per cent [@saferali2026framework]. Those recall figures are
reported in a preprint. Any claim about 3'-end protocols has to name the
chemistry it means, and @sec-sc-chemistry sets the platforms side by side.

For a rare population the binding constraint is cell number, not depth. At a
depth of fifty thousand reads per cell, a deep combinatorial-indexing experiment
recovered 158,786 of the junctions seen in matched bulk from an abundant airway
type of about fifteen thousand cells. The rarest type, of 68 cells, recovered
25,879 [@saferali2026framework]. Those counts belong to that tissue and that
chemistry, measured against bulk and reported in the same preprint. The
gene-level precision result in @sec-sc-assignment arrives there from another
direction.

Testing is the other limit, and the unit chosen decides the answer. Tested exon
by exon on single-cell long-read data from two mouse brain regions, only 31 of
2,132 testable genes, 1.45 per cent, survived a correction for dependent tests.
That is why those authors replaced it with a single per-gene isoform test
[@joglekar2021spatially]. Choice of method matters as much as choice of unit.
Across ten isoform usage methods on human long-read bulk data, the median
pairwise overlap of the top ten ranked transcripts ran between zero and 0.05,
reaching about 0.24 at the top five hundred. Median indices were often below 0.1
in single-cell and spatial data, while nine of the ten methods held a mean
empirical false discovery rate below 5 per cent [@zhang2026dtuframework].
Agreement is low on the single-cell and spatial data this chapter is built from,
and false positives do not explain it.

The tools carry part of the bound. Six single-cell splicing methods were
benchmarked independently on 7,167 Smart-seq2 cells. The gene-level splicing
summary behind the monocyte split of @sec-sc-structure scored lowest of them on
the composite clustering index, 0.41 against 0.78 for the best method
[@jiang2026assessment]. A clustering index is not a test of that split. Four
established cell-type annotation tools were retrained on isoform-level matrices
from long-read single-cell data. They classified substantially worse than on
gene-level matrices from the same cells, which those authors read as
gene-centric representations failing to transfer [@wijewardena2026icon]. That
comparison is reported in a preprint too.

The gap that remains is narrower than it first looks. A decomposition into
capture noise, molecule assortment and per-cell preference does exist, and
@sec-sc-assignment gives it. It runs on a 3' UMI protocol resolving
polyadenylation sites, and reports a model comparison rather than a share of
variance. The spike-in-calibrated counts in that section come from cells of one
line, which is why those authors read the variation as dynamic state rather than
genetic difference [@welch2016robust]. The laboratory that called the bimodality
of @sec-bimodality artefactual later conditioned each cell on the molecules
estimated to have been captured across an exon's splice sites. That picked out
798 exons whose inclusion tracked a cell's position in the expression structure
of a published Smart-seq2 dataset of 1,067 mouse midbrain dopamine neurons
[@buenabadnajar2022psix]. Sorting exons by cell-state association is not
apportioning variance between sources.

So the absence here is a specific one. No source behind this chapter expresses
the biological component of single-cell isoform variance as a share of the
total, and none performs the technical-against-biological split on a long-read
platform resolving whole isoforms. What exists on long reads is a different
partition, of within-cell against between-cell dispersion, on the genes counted
in @sec-sc-assignment.

One simulation at least gives the error a direction. Among genes with four
detected isoforms the recovered mean count of isoforms per gene sat below the
truth, substantially so for almost all genes even at the higher depth
[@westoby2020obstacles]. Those authors note that the studies they question
sequenced far deeper, naming one at about 27 million reads per cell. Their own
recommendation is that resolving which isoforms an individual cell expresses is
not currently advisable with full-length single-cell RNA-seq
[@westoby2020obstacles]. What this chapter can defend is narrow and specific.
Per-cell differences in dominant splice junction were not manufactured by
library preparation, in the cell line where that pool-and-split control was run
[@marinov2014stochasticity]. A per-cell preference in polyadenylation site
choice survives a model allowing for capture loss and molecule assortment, in
107 cells [@velten2015single]. What no source here supports is a number for how
much of a between-cell isoform difference is biological. Whether a cell uses one
isoform or several is still argued in @sec-bimodality against three bounds from
this chapter. One simulation recovered fewer isoforms per cell than it had put
there. Dispersion estimates are confined to highly expressed genes. Isoform
usage methods disagree about which transcripts change. None of those three has
been lifted, and until one is, the question stays open rather than answered in
either direction.
