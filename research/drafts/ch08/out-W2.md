## Brain cell types at isoform resolution {#sec-brain-atlas}

Two brain regions can differ in isoform use without any single cell type
differing. The difference may sit in one compartment, in both, or in neither,
with only the proportions of cells apart. That accounting has been done for
postnatal mouse hippocampus against prefrontal cortex. Of the isoform
differences visible when all the single cells were pooled, 75 per cent could
be charged to either the neuronal or the non-neuronal compartment alone. A
further 24.4 per cent went to both, and a single gene to neither
[@joglekar2021spatially]. Those are shares of the pooled differences, not of
genes in general.

How far a cell-type isoform programme reaches into another species depends on
the direction it is tested in. A later study from the same group scored the
mouse exons it called extremely variable for conservation in human. Between
24.09 and 48.31 per cent of them, depending on the exon group, had sequence
and boundaries conserved and enough expression in its human hippocampal data
to be scored. Within that set, the mouse cell-type-specific groups E3 and E5
tended to be cell-type specific in human too. Tested the other way, the
transfer failed. About 42.6 per cent of exons specific to a human hippocampal
cell type behaved similarly in mouse. About 57.4 per cent of them were
included constitutively in mouse tissue instead, as were about 82.7 per cent
of exons that are invariable alternatives in human [@joglekar2024singlecell].

Two further transfers run the same way and lose most of their material. A
preprint learned splicing programmes from 142,315 mouse Smart-seq2 cells and
nuclei, then carried them across using only the 13,510 junctions orthologous
between the species. Of the 5,710 junctions marking the two age-associated
mouse programmes, 2,811, or 49 per cent, were also age-correlated in 3,227
human endothelial cells. Of those, 2,336, or 83 per cent, moved in the same
direction. The rule for calling a junction age-correlated was an absolute
Spearman correlation above 0.05 together with an adjusted p-value below 0.05
[@isaev2025aging]. In human spermatogenesis, 10 of the 170 genes whose
splicing tracked pseudotime (see @sec-sc-trajectory) were also developmentally
regulated in single-cell data from mouse and mouse lemur. The same study found
one MYL6 exon-skipping event keeping its compartment pattern in all three
species, stromal and endothelial compartments including the exon more often
than epithelial cells [@olivieri2021splicing]. That is a direction, with no
degree of conservation measured.

Against those sits a measurement of a different quantity. A preprint compared
four RNA-seq datasets of five sorted naive immune cell types, two human and
two mouse. In its cross-species test, 62 to 67 per cent of the orthologous
splicing events testable in a given cell type used a significantly different
ratio in the two species. Another 21 to 25 per cent kept the same ratio. Those
figures have to be read against a within-species comparison. The same events
compared between two human datasets were unchanged in 54 to 61 per cent of
cases and differed in 29 to 37 per cent [@nergaon2026splicingratio]. The
cross-species test was one human dataset against one mouse dataset, picked
because one laboratory produced both.

Filtering changes the shape of that divergence. Before any reproducibility
filter, 1,278 events were called differentially spliced between the species,
1,027 of them in more than one of the five cell types. Requiring in addition
that an event behave consistently within each species cut the total to 270, of
which 177 then differed in only one cell type [@nergaon2026splicingratio]. The
same authors found less divergence outside the immune system. Of 778
orthologous events testable in human and mouse dermal fibroblasts by bulk
RNA-seq, 269 differed in ratio between the species and 407 did not
[@nergaon2026splicingratio].

These two bodies of evidence are not opposites, because they do not measure
the same quantity. The exon, junction and pseudotime results ask whether a
difference between cell types, ages or stages survives a move between species.
The immune results ask whether the absolute usage ratio within one cell type
matches. Nothing read for this chapter puts both questions to the same events.
The immune comparison also rests on sorted populations, where the
spermatogenesis results resolve single cells.

## Immune subsets at isoform resolution {#sec-sc-methods}

An isoform can mark a cell state the way a marker gene does, and a few named
cases show what that looks like. Long-read profiling of 29 immune cell
subsets, sorted from the blood of a single 42-year-old donor, found one
receptor gene using different isoforms in two T cell states. One IL23R form
was restricted to Th17 cells and a separate form to activated regulatory T
cells [@inamo2024trails]. Both calls rest on that one donor. In a single-donor
Smart-seq2 leukocyte dataset, intron 1 of the T cell receptor adaptor gene FYB
was used at a ratio of 10 per cent in myeloid cells. The same intron was used
at 83 per cent in natural killer cells and 71 per cent in CD8 T cells. The
authors report that separation as poorly correlated with the gene's own
expression level [@jiang2026assessment]. Each percentage is of that gene's
intron usage within that cell type, and @sec-isoform-only takes up the general
case.

The pattern is not confined to lymphocytes. A preprint read 3,890 human cells
of a mixed reference sample with Smart-seq3. Both CD14-positive and
FCGR3A-positive monocytes used a short isoform of TIMP1, while the other
annotated cell types were dominated by the full-length isoform
[@hagemannjensen2020smartseq3]. That is a difference in usage, not a measured
ability to tell the cell types apart. In kidney nuclei, another preprint found
78 genes, from a set of 120, changing which transcript made up more than half
the gene's output between two kidney cell types. A change in the translated
peptide was predicted, not measured, for 72 per cent of those. EVA1A comes
closer to a clean separation. A transcription start region derived from an L2b
transposable element initiated about 99 per cent of that gene's transcription
in proximal tubule cells, and about 19 per cent in distal convoluted tubule
principal cells [@fu2025tsrdetector].

Whether such differences classify cells better than gene counts do is a
separate question, and the test that has been run does not favour the
isoforms. One group built a cell-type classifier on isoform-level features
deliberately, then tested it by five-fold cross-validation on four long-read
single-cell datasets. Each dataset supplied matched gene-level and
isoform-level count matrices from the same cells. The combined
isoform-and-gene classifier did not consistently beat a random forest trained
on gene-level features alone [@wijewardena2026icon]. That preprint comes from
the authors of the method it disfavours, which is the form such a result is
least likely to take by accident. The positive case and its published
counter-result belong to @sec-sc-structure.

## Isoform switching along a differentiation path {#sec-sc-trajectory}

Ordering cells by differentiation state turns isoform use into something that
can be watched changing. A preprint reports combinatorial-barcoding libraries
read on a PacBio Sequel II, which gave long reads for 464 C2C12 cells and
nuclei. The cells and nuclei were split between the myoblast state and 72
hours of differentiation. A pairwise isoform-switching test ran at adjusted p
below 0.05, with a usage change of at least ten percentage points. It found 21
switching genes between myoblast nuclei and the Pax7-high 72-hour population,
and 13 between myoblast nuclei and the Myog-high one, Tpm2 among them
[@rebboah2021lrsplitseq]. Two timepoints are a before and an after rather than
a path.

The strongest case in that preprint is Tnnt2, which switched transcription
start site with differentiation state. Myoblast nuclei mainly used starts
belonging to shorter isoforms, the 72-hour nuclei the annotated start of the
longer one. Single-nucleus ATAC data from matched timepoints found the
corresponding promoters differentially accessible in the same direction
[@rebboah2021lrsplitseq].

Nanopore reads from 10x libraries of mouse olfactory epithelium ordered the
olfactory sensory neuron lineage from basal cells to mature neurons, across an
integrated analysis of 9,796 cells. Along that order the adhesion receptor
gene Cxadr progressively replaced its shorter isoform with a longer one
[@xu2026olfactory]. In 486 Smart-seq2 mouse embryonic liver cells,
splicing-based clusters ordered into a hepatocyte lineage of six clusters and
a cholangiocyte lineage of three. Embryonic collection day and a pseudotime
score matched that order independently, and shuffling it destroyed the
progressive shift in splicing [@xiang2024scasl]. No other result here carries
a control of that kind. The one with a full statistic is from human
spermatogenesis. Of 4,490 cells ordered along a pseudotime, 1,757 genes had a
splicing score computable in more than a hundred of them, and 170 of those
were significantly correlated with position along the order. The thresholds
were an absolute Spearman above 0.1 with a Bonferroni-corrected p below 0.05
[@olivieri2021splicing].

What these results show is isoform usage moving in step with development. None
of them separates that from the genes' own totals moving too, which is the
control the question needs. The clearest case of a switch measured beside a
flat gene total is a bulk measurement rather than a single-cell one.

Allele-resolved reads look like the same question asked inside one cell.
Molecules in 369 Smart-seq3 fibroblasts from CAST-by-C57 F1 hybrid mice were
assigned to both a parent allele and a transcript structure. Among genes with
two or more detected isoforms and expression from both alleles, 2,172 used
transcript isoforms at significantly different rates on the two copies
[@hagemannjensen2020smartseq3]. Nanopore reads from the blood mononuclear
cells of two healthy human donors gave the same shape of result for DYRK4. One
haplotype predominantly made one transcript and the other predominantly
another, in both donors and every cell type examined, the two differing mainly
by one exon whose splice acceptor carried a heterozygous variant
[@xu2026longallele]. The authors leave the transcripts' 5-prime ends
unsettled, too thinly covered to call.

Both of those are preprints, and neither answers the per-cell question. Each
measures a difference between the two copies of a gene, scored across cells
rather than within one. In the human case the differing exon carries a
heterozygous variant in its splice acceptor. Whether a single cell commits to
one isoform is @sec-bimodality's question.
