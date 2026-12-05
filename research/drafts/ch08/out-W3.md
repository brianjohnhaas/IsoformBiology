## Three-prime ends across cell types {#sec-sc-apa}

Across roughly two million nuclei spanning five stages of mouse embryonic
development, 3' UTRs lengthened globally in every cell type examined. Within
each stage, blood lineages sat at the short end and neuronal cell types at the
long end [@agarwal2021landscape]. That long end is not a property of neurons as
a block. In 10x Visium data from adult mouse brain the average 3' UTR length
index varied between neuronal clusters [@kang2023infernape]. Radial glial
progenitors in a developing mouse brain single-cell dataset lengthened their 3'
UTRs over developmental time [@kang2023infernape]. In a human neuroblastoma
line driven with retinoic acid and brain-derived neurotrophic factor, poly(A)
site usage changed significantly at 118 genes. Of those, 110, or 93 per cent,
lengthened the 3' UTR [@kiltschewskij2023extension]. That last is a pooled
culture of a cancer line and not neurons in tissue.

Analysing 474 human and mouse cell types, the dominant 3' UTR isoform switches
in 60 per cent of human genes in at least one cell type
[@fansler2024quantifying]. The same paper's results and methods scope it more
narrowly. There the figure is 60 per cent in human and 52 per cent in mouse of
the genes the pipeline classes as multi-UTR. That was measured over 234 human
and 82 mouse cell types having at least 200 cells each, on genes above 5
transcripts per million [@fansler2024quantifying]. Intronic polyadenylation
isoforms were excluded, and a switch is a different dominant isoform in any one
cell type. A single cell type in that cohort therefore qualifies a gene. Of
16,185 protein-coding genes detected across 355 human cell types in the Tabula
Sapiens atlas, 8129, about 50 per cent, were multi-UTR
[@fansler2024quantifying]. A further 4113 genes, 25 per cent, made intronic
polyadenylation isoforms that change the encoded protein. Those gene counts
come from a wider cohort than the switching figure does, so the 60 per cent is
not a share of the 8129.

Length and abundance are two outputs of one gene, and they do not track each
other. Only about a tenth of differential 3' UTR events coincide with a change
in that gene's expression [@fansler2024quantifying]. In sorted mouse cortical
interneurons, over 80 per cent of the genes with cell-type-specific poly(A)
site usage showed no high cell-type specificity of expression themselves
[@yang2021sapas].

### Each atlas counts a different thing

A 10x single-nucleus atlas covered 261 cell subtypes across 19 pig tissues. It
scored usage with an index, running from 0 for exclusive use of the most
upstream site to 1 for the most downstream. Calling a cell type short or long
against fixed thresholds on that index yielded 4974 alternative polyadenylation
events [@wen2025multitissue]. The interneuron study used a classifier over its
4269 testable genes carrying more than one poly(A) site. A gene counted as
cell-type-specific when its usage distributions separated a type from the
others with an area under the receiver operating characteristic curve above 0.8
[@yang2021sapas]. An index shift against a threshold and a classifier score are
not the same quantity, and neither is a change of dominant isoform.

That interneuron cohort also shows what a per-type count is worth when the
types are small. Its pipeline called 3777 poly(A) sites not already annotated,
and only 121 were found in all six characterised types. Those types held
between 62 and 136 cells each [@yang2021sapas]. A site absent from one type of
that size may simply not have been detected there, so 121 of 3777 is not a
measure of specificity. The choice of preparation moves the answer as well.
Whole cells and nuclei from the same embryonic mouse forebrain were both run on
10x Chromium. The comparison of glutamatergic neurons against radial glia gave
448 differential events in the cells and 305 in the nuclei. Only 161 of those
events appeared in both preparations [@kang2023infernape].

Activation shortens 3' UTRs in T cells, in mouse and in human. Mining a
published 3'-tag single-cell dataset of mouse T cells profiled in vivo turned
up 868 shifts in relative poly(A) site usage between 1,958 naive and 970
activated cells. The shifts came at a false discovery rate of 5 per cent and
skewed toward shorter 3' UTRs in the dividing population
[@shulman2019celltype]. Usage there was quantified in each cell-type cluster
after merging reads, not cell by cell. In the Fly Cell Atlas nuclei, some genes
resolved their 3' isoform choice reliably in single cells and not only in
pooled clusters. Per-cell resolution there worked best in neurons
[@lee2022diverse]. @sec-bimodality takes up what that leaves open about
individual cells.

In RNA-seq of naive primary human CD4 T cells from three donors, the number of
significant changes grew with time after stimulation. It ran from 1009 with
anti-CD3 and 1157 with anti-CD3 plus anti-CD28 at 8 hours to 2221 and 3169
respectively at 48 hours [@blake2024alternative]. Most of those events
shortened the 3' UTR. The timing separates the activation programme from the
cell cycle. At 48 hours the cells were proliferating, and messenger RNAs for
core polyadenylation factors including CSTF2, NUDT21, CPSF3 and CPSF6 had risen
sharply. At 8 hours there was little sign of proliferation, and no core factor
showed a rise confirmed by quantitative PCR or protein. Those authors read that
as making it unlikely that the early polyadenylation changes come from more
polyadenylation machinery [@blake2024alternative].

### Intronic calls are the weaker ones in 3'-tag data

Tandem 3' UTR events leave the protein unchanged, alternative last exon events
can truncate it, and the pig atlas reports the tandem class as much the
commoner [@wen2025multitissue]. A 3'-tagged single-cell analysis covered 19,973
human cells in 12 clusters spanning five lymphoid lineages. It called 15,827 3'
UTR sites and 4328 intronic sites across 10,176 protein-coding genes. It found
2364 genes with differential 3' UTR poly(A) site usage and 3021 genes with
differential intronic cleavage [@qiang2024lymphoid]. By gene count the intronic
class is the larger there, which is the opposite of the impression a 3'-UTR-
only figure leaves.

Those same authors then set their intronic calls aside. The sequences around
their intronic sites were enriched for runs of adenine rather than the
canonical polyadenylation signal, which they read as a sign of internal
priming. They say the method showed unsatisfying credibility and accuracy for
intronic sites, so their later analyses used 3' UTR events only
[@qiang2024lymphoid]. Of the intronic poly(A) sites MAAPER had called, 55.1 per
cent showed no reads at all in a 40-base window upstream of the site. The
figure for the 3' UTR sites it called was 10.3 per cent, checked against bulk
RNA-seq of cell types sorted from the same embryonic mouse cortex
[@kang2023infernape].

Intronic isoform use still varies by cell type, measured by 3' end sequencing
rather than single-cell sequencing. At least one intronic polyadenylation
isoform was made by 6 to 16 per cent of a cell type's expressed genes across
immune cell types. In complex tissues the range was 4 to 8 per cent
[@singh2018intronic]. Partitioning its own calls, the interneuron study found
most cell-type-specific events changed the 3' UTR alone and left the coding
sequence intact, with one named exception. Rufy3 was expressed mostly as the
full-length isoform in interneuron-selective and Martinotti cells. An intronic
poly(A) site was predominant in the other four interneuron types, producing a
truncated coding sequence whose protein lacks a FYVE-related domain
[@yang2021sapas]. Cells of one broad class make a protein-truncating choice
differently, and a figure restricted to tandem 3' UTR sites cannot show it.
