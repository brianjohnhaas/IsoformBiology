## Isoform use mapped in tissue sections {#sec-spatial}

A barcoded tissue section tests a single-cell isoform result against intact
tissue. Long-read sequencing of one spatially barcoded postnatal mouse brain
section reproduced the direction of the single-cell regional splicing
difference for 85 per cent of 40 region-specific exons
[@joglekar2021spatially]. Direction is what that check compares, and the size
of each difference is left open. Where a count rests on barcoded spots, what
one spot contains bounds it, and @sec-spatial-resolution gives the figures.

How many genes a section varies in depends on the test applied to it. A model
built for sparse isoform counts reanalysed two published long-read spatial
brain sections. It called 150 genes at an adjusted p of 0.05 in both
replicates, against 61 previously reported on those sections
[@su2025splisosm]. In short-read Visium data from adult mouse brain the same
framework called 815 genes at an adjusted p of 0.01. Those genes varied
spatially in which 3-prime end they used. Of them, 95 also came out of the
long-read analysis. Its authors put the larger short-read tally down to that
sample's greater depth, checked by thinning the reads [@su2025splisosm]. Both
of those counts were read from a preprint. A third count comes from a spatial
autocorrelation test for isoform ratios, run on two combined Stereo-seq
sections. It called 282 spatially variable isoforms in 161 genes, with
segmented single cells as the unit [@michielsen2026spatial]. Genes of a
splicing test, genes of a 3-prime end test and isoforms of a third test do not
divide into one another.

Where two analyses of the same tissue disagree, sequencing effort explains
much of it. Spatial isoform calls on adult mouse brain Stereo-seq data agreed
only partly across four datasets from one group, and those four share sections
with one another. Of the isoforms called spatially variable, 58.6 per cent
were called in two or more of the four [@michielsen2026spatial]. Among the
cases that several datasets tested and only one called, 87.3 per cent were
significant wherever coverage was deeper. Some of these calls do carry across
platforms. Of 2,907 isoforms tested in both a Stereo-seq pair and a Visium HD
section those authors treat as a biological replicate, 149 were called
spatially variable in both [@michielsen2026spatial]. One software stack of
those authors' own called both sets.

Both tests behind these counts were assessed by the people who built them. One
group simulated six scenarios of a thousand genes each under spatial
confounding. T-tests, multivariate correlation and generalised linear models
all returned inflated p-values on them. The authors' own spatially conditioned
test held its calibration, and their mixed-model version controlled the
inflation only in part [@su2025splisosm]. That assessment comes from the same
preprint. The autocorrelation test raised no false positives on its
developers' own null simulations, but its recall depended on the pattern. A
border between two areas was recovered at every cell count tested, a small
patch among randomly valued cells only at some [@michielsen2026spatial]. At
gene level this dependence on the model has been measured directly. Six
published packages run on the same nine Visium datasets returned spatially
variable gene counts differing by one to two orders of magnitude. On one
ovarian tumour section they ran from 87 to 3,707 [@charitakis2023disparities].

Outside mouse brain, long reads over a Visium section of mouse heart after
myocardial infarction found 65 distinct intron-retaining transcripts among
differential markers of the infarct and border zones. The remote zones gave
1,612 of them. Two novel antisense isoforms of a cardiac actin gene were
assigned mainly to cardiomyocytes [@boileau2022fulllength]. That attribution
is a model's output, as @sec-spatial-resolution sets out. Isoform-level
clustering of Visium spots on a maize embryonic shoot split a cluster that
gene-level clustering of the same spots had treated as one. The embryonic vein
cluster divided in two, along isoforms of a cell-wall gene and an auxin
transporter gene [@kong2026profiling]. No spatial isoform measurement of a
human tumour section appears among this chapter's sources, where the only
tumour section is a gene-level test case.

Imaging reaches the question another way, and @sec-imaging gives what a probe
panel can resolve. Roughly 1,400 genes showed spatially dependent isoform use
in imaged mouse brain sections. About 800 of them had a module tied to a
hippocampal subfield, and about 100 to the choroid plexus [@cohen2025whole].
The switching load is not spread evenly over the brain. The same data caught
one transcription-factor gene producing a coding and a non-coding isoform. The
two occupied different places in the tissue and different cell types, a split
no gene-level map could show [@cohen2025whole]. Both results come from a
preprint, and no test above produced that gene count. Junction-probe imaging
on the Xenium platform, in a further preprint, followed a clathrin light chain
gene across six postnatal mouse brain stages. It switched from an exon-5-only to an
exon-5-and-6 isoform, most sharply between days 5 and 7
[@mcandrew2026imaging].

## Spot size bounds every spatial isoform claim {#sec-spatial-resolution}

The unit of a barcoded spatial measurement is the spot. Spatial isoform
transcriptomics on a 10x Visium slide of one mouse olfactory bulb section
resolved a median of 1,917 UMIs and 974 distinct isoforms per 55-micrometre
spot [@lebrigand2023spatial]. A 55-micrometre spot is larger than the average
mouse brain cell, as the developers of a single-cell-resolution method state.
A Visium isoform measurement is therefore a pseudo-bulk reading over several
cells, which may belong to several cell types [@michielsen2026spatial].

Newer platforms barcode more finely without settling the question. Stereo-seq
barcodes at a 500-nanometre pitch and Visium HD at 2 micrometres. The same
authors warn that nuclei-only staining, with about 10 micrometres of tissue
depth per barcode, can still put two cells into one measurement
[@michielsen2026spatial]. The finer grid also has to be read. Adjacent Visium
HD squares carry barcodes so alike that placing an error-prone nanopore read
in the right square is difficult [@michielsen2026spatial]. Those authors kept
the 2-micrometre grid for their own section. They binned two public sections
at 8 micrometres for want of an image fine enough to segment cells. A
platform's nominal pitch and the pitch at which its isoform calls are made are
two different numbers.

The bound bites hardest in small structures. A maize embryonic shoot
experiment covered only 615 barcoded spots across four slices in a single
capture area. Its authors state that the 55-micrometre spot diameter and
45-micrometre inter-spot gaps left structures of fewer than ten cells
unresolved [@kong2026profiling].

Attaching a cell type to a spatial isoform is a modelling step. Cell types
were assigned to segmented Stereo-seq cells by robust cell type decomposition
against a single-cell reference, keeping only the cells it called singlets.
Those authors say that costs statistical power for the smaller types such as
astrocytes and oligodendrocytes [@michielsen2026spatial]. The same
decomposition was applied to three long-read Visium HD sections. It left 27.1,
55.5 and 29.3 per cent of segmented cells or 8-micrometre bins with no
cell-type call at all [@michielsen2026spatial]. Those authors attribute that
to the low read depth of long-read input. In the heart experiment the route
was longer. Stereoscope was trained on a heart single-cell reference, and a
proportion per Visium spot per reference cell type was inferred. Those spot
labels were then transferred to the long-read measurements
[@boileau2022fulllength]. Every cell-type attribution in this chapter's
spatial results passes through a model fitted to gene-level measurements. No
deconvolution method among these sources has been tested on isoform
measurements instead.

Composition changing across a section is the obvious alternative to an isoform
programme. Isoform values were permuted only within a cell type, rather than
across all cells. The data were two combined Stereo-seq sections of adult
mouse brain, measured on segmented single cells. That left 229 of 274
spatially variable isoforms significant at a 5 per cent false discovery rate
[@michielsen2026spatial]. Those authors read it as evidence that most spatial
isoform signal is not a by-product of cell-type composition. Restricting the
same regional comparisons to excitatory neurons returned about the same
percentage of significant isoforms per comparison as the analysis over all
cells. The confidence intervals overlapped for every region pair except cortex
against midbrain and thalamus against white matter [@michielsen2026spatial].
Both tests were run by one group on its own data. A spatial isoform result
measured on spots carries two unknowns the section cannot resolve: how many
cells the unit held, and which of them the isoform came from.
