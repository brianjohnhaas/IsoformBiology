## Molecules lost between the cell and the library {#sec-sc-chain}

Every single-cell number begins with a loss. Spike-in standards on SMART-seq
libraries from the human line GM12878 put the chance that one mRNA molecule in
a cell reaches the library at about one in ten [@marinov2014stochasticity].
Reanalysed spike-in data from 15 single-cell protocols spread lower detection
limits from one to a thousand spike-in molecules per cell [@svensson2017power].
The same analysis found endogenous messenger RNA captured and amplified about
ten times more efficiently than those spike-ins. So a spike-in limit
understates real recovery, and comparing the protocols themselves belongs to
@sec-sc-chemistry.

Estimated transcript totals ran from under 50,000 to nearly 300,000 molecules
per cell in that line [@marinov2014stochasticity]. A pool of its cells lysed
together and split into as many reactions stayed within 50,000 to 100,000.
Those authors read the wider per-cell spread as biological. Both sets of
figures count molecules, not isoforms.

Most general transcription factors and B-cell regulators examined there sat
below ten estimated copies per cell [@marinov2014stochasticity]. Those are
copies in the cell, not copies recovered. From a capture efficiency of about
ten per cent, one group derived a threshold of seven to ten recovered molecules
of a gene [@buenabadnajar2020coverage]. Below it, a cell is more likely than
not to miss one isoform of an intermediately spliced exon. That threshold
assumes the ten per cent rather than measuring it. The argument that follows
from it belongs to @sec-bimodality.

Measured yields can be set against that threshold. One preprint split one cDNA
pool across several platforms [@scoones2025comparison]. The best isoform-level
yield came from a PacBio Revio MAS-seq library with abundant transcripts
depleted beforehand, a median of 2,912 isoform-assigned UMIs over 1,004
detected isoforms per cell. That leaves about three molecules per detected
isoform, by this book's arithmetic.

That pool was one 10x Genomics 3-prime v3.1 preparation from human blood
mononuclear cells. UMI deduplication left between 36.4 and 60.7 per cent of its
reads [@scoones2025comparison]. SQANTI3 isoform filtering then left between
10.9 and 19 per cent. In 10x Chromium libraries of 190 and 951 embryonic mouse
brain cells, 57 per cent of Nanopore reads carried a poly(A) tail and adapter
[@lebrigand2020high]. A cell barcode could be given to 68 per cent of those, a
UMI to 76 per cent of the barcoded ones. Under a third arrived as an identified
molecule from an identified cell, those three fractions compounded. A parallel
Illumina library of the same cDNA made even that possible.

### Grouping reads to molecules is itself estimated

In 10x 5-prime libraries on Nanopore, 5 to 10 per cent of the ten-base adapter
beside each cell barcode came back more than two edits from truth, even on the
newer chemistry [@fu2025longcell]. One molecule's reads then split into several
apparent UMIs, inflating the count for its gene or isoform. A benchmark on
simulated 10x 3-prime Nanopore R9.4.1 data put the best tool, wf-single-cell,
at an F1 of 0.80 for grouping reads to their molecule of origin
[@hamraoui2026benchmark]. On R10.4.1 chemistry the best F1 rose to 0.95. At
fivefold duplication on the R9.4.1 data, the same benchmark's normalised error
in recovered gene counts was 0.66 for wf-single-cell, which corrects UMI
sequences, and 2.02 for Bambu, which does not.

In Nanopore single-cell data from a human colorectal metastasis, 1,146 exons
the annotation calls constitutive scored only 67 per cent included on average
[@fu2025longcell]. A consensus across reads sharing a UMI raised that to 92 per
cent. The expected answer there is the annotation's own. Taking a consensus is
not the same operation as deduplication. Prefixing that step to the isoform
quantifier IsoQuant raised its per-cell correlation with a simulated truth by
13.7 per cent, on the step's own authors' assessment.

### Zeros track depth and cell type

Across 14 published human brain single-cell and single-nucleus datasets, a
preprint found an average of 90 per cent of gene-by-cell entries zero in
individual cells [@dai2025precision]. Pseudobulk of one type and donor brought
that to 40 per cent. In 10,519 mouse heart cells on 10x Chromium, sequencing
depth accounted for about 95 per cent of the variation in how many of 5,515
retained genes read as zero [@choi2020bayesian].

The dispute that follows is gene-level throughout. In five negative-control
droplet experiments, where every droplet receives the same RNA solution and no
biological variation is possible, a preprint found zero counts per gene
matching a negative binomial in four [@svensson2020droplet]. Drop-seq was the
only exception among the five. In 10x blood data from sorted human
CD19-positive B cells and CD4-positive CD25 regulatory T cells considered
separately, 257 of 5,568 genes fitted a negative binomial better than a Poisson
[@kim2020demystifying]. Within populations those authors treat as homogeneous,
no gene improved with a zero-inflation term added. A third group did find zero
inflation at its stricter threshold, in 76 of 5,515 genes of that mouse heart
set [@choi2020bayesian]. Cell type as a covariate removed it from 72 of the 76.
Two of the three groups read their zeros as ordinary sampling, and the third
tied most of the excess it found to cell type.

CD34-positive cells in that blood data had significant excess zeros for 2.7 per
cent of genes, falling to 1.3, 0.3 and 1.2 per cent across three subtypes
[@kim2020demystifying]. Most of the apparent dropout was unresolved cell-type
structure. The same logic covers isoform heterogeneity reported inside an
annotated type.

Two reproducibility checks bound what survives the chain. One 10x 5-prime
targeted library from 5,881 Jurkat cells was randomly split between PacBio and
Nanopore R10, with Iso-Seq quantification of 18 genes covering 110 isoforms as
the reference [@fu2025longcell]. The best Nanopore pipeline reached a mean
per-cell correlation across isoforms of only 0.43. That pipeline was the
paper's own tool, and the reference side is a measurement rather than a truth.
At gene level, the same brain preprint divided one donor's cells of one type
into three groups and summed each [@dai2025precision]. The median coefficient
of variation of gene expression between them was 0.68, against 0.11 to 0.39
reported for bulk RNA-seq.

A zero is more often a lost molecule than an absence. Reading one as an isoform
the cell does not make needs enough recovered molecules of that gene, and
@sec-sc-assignment takes up the counting.
