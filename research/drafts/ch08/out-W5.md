## Does one cell use one isoform or several {#sec-bimodality}

A bulk inclusion level of one half is compatible with two very different
populations of cells. Every cell may sit at one half, or half the cells may sit
at nothing and half at everything. Bulk assays return the same number either
way.

![Three illustrative populations of cells, each with the same population mean.
A bulk assay returns one number for all three, which is why the question had to
be asked in single cells.](../figures/within-cell-isoform.svg){#fig-within-cell width=100%}

One line of evidence is single-cell polyadenylation-site mapping in
genetically and developmentally uniform stem cell populations. It found
cell-to-cell differences in 3-prime end preference larger than technical noise
and random molecule partitioning together could produce [@velten2015single].
Single-molecule imaging of two human genes looked like the opposite. Per-cell
isoform ratios in non-transformed Rpe1 cells were almost as tight as random
partitioning allows. The spread of CAPRIN1 isoform fraction sat about nine per
cent above the binomial minimum, and MKNK2 about twenty per cent above it
[@waks2011celltocell]. Those two results look
opposed, and the poly(A) authors do not read them that way. They call the imaging
excess modest, and similar in size to their own. On their
reading it was a single-cell transcriptomic study that reported much more
widespread bimodality [@velten2015single]. So the contested claim is not
whether a per-cell preference exists. It is whether a cell looks
all-or-nothing.

The poly(A) study states its own depth.
Its UMI-based 3-prime end protocol went to 144 mouse embryonic and neural stem
cells. Only 107 passed a filter requiring a thousand observed molecules per
cell. The 493 qualifying genes carried at least two isoforms each, at an
average of between 8 and 1,000 molecules per cell per isoform
[@velten2015single]. On those 107 cells the per-cell variance was partitioned
into technical noise, random partitioning of molecules and a per-cell
preference. A model allowing preference to vary beat one that did not by 393 in
deviance information criterion, and the fit recovered a simulated value to
within one per cent [@velten2015single]. Imaging of Kpnb1 and Hdlbp, at gene
totals of 30 to 100 molecules per cell, gave ratio distributions significantly
broader than random partitioning alone predicts. The gene-by-gene preference
estimates, though, differed only slightly between genes [@velten2015single].
All of that is one study rather than four.

The argument against a biological reading of all-or-nothing splicing is that
coverage manufactures it. A reanalysis of published human and mouse
single-cell data, with a probabilistic model, argued that the apparently
all-or-nothing splicing of single cells is produced almost entirely by
technical limitation [@buenabadnajar2020coverage]. Simulated cassette exons separate the
two readings. A non-binary process gave all-or-nothing per-cell values only
where coverage was low, while a genuinely binary one was recovered at every
capture efficiency tried [@buenabadnajar2020coverage]. Tested inside the same
reanalysis, that prediction held only partly. Exons recovered at an average of
at least ten mRNA molecules per cell generally showed far fewer all-or-nothing
values. A subset of the well-covered exons stayed all-or-nothing in most cells,
which those authors attribute to poor read recovery from the particular
junctions [@buenabadnajar2020coverage]. Bursting did not survive as an
alternative there either. Genes with frequent or large bursts showed fewer
all-or-nothing values, but neither burst frequency nor burst size added
anything once read coverage was in the regression
[@buenabadnajar2020coverage]. Those authors do not conclude that
per-cell splicing is uniform. They read the surviving bimodality as a
difference between cell types or subtypes [@buenabadnajar2020coverage].
@sec-exclusive-choice holds two genes whose per-cell pattern tracks a
cell-state covariate instead.

One depth control already existed when that argument appeared. The report that first
found bimodal splicing in single cells restricted itself to 89 alternatively
spliced exons. Their population inclusion lay between 0.2 and 0.8, and their
host genes exceeded 250 transcripts per million in a single cell. In 18
LPS-stimulated mouse dendritic cells sequenced to an average of 27 million read
pairs each, the per-cell skew towards one splice variant was unchanged. It also
stayed unchanged in three barcoded libraries that estimated unique transcripts
before PCR [@shalek2013bimodality]. Eighteen cells is a thin denominator for
that control. RNA FISH in the same study showed cells expressing Irf7 leaning
towards including or excluding its cassette exon. Two probes against the
mutually exclusive final exons of Acpp gave comparable results
[@shalek2013bimodality].

Absolute molecule numbers change what can be asked. Spike-in calibration in 15
single human GM12878 lymphoblastoid cells, at roughly ten per cent capture,
found one dominant splice site to be the norm within a cell for annotated
junctions. The exception was genes above about 100 copies per cell, where
splice-site usage was diverse [@marinov2014stochasticity]. The same 15 cells
gave 282 genes whose dominant splice junction differed between individual
cells, after accounting for each gene's estimated copy number in that cell and
for the stochastic capture of molecules. Very few appeared between pool-and-split libraries of the same
material, which those authors read as evidence that the variation is biological
[@marinov2014stochasticity]. That crossover is an observation about splice-site
diversity in one cell line, not a detection limit. The depth figures above
arrive in units that no single threshold can span.

Single-molecule imaging counts molecules in the cell directly. CAPRIN1 sat at
about 240 transcripts per cell in HeLa and 130 in Rpe1, the two MKNK2 isoforms
at roughly six to twenty copies each [@waks2011celltocell]. The raw per-cell
spread differed between the two genes. Those authors read that as inversely
tracking the roughly sevenfold abundance difference, while noting that the
pattern fails when the two cell lines are compared. Isoform levels were about
twofold higher in HeLa with no change in variability [@waks2011celltocell].

Long reads come down on the mixed side. UMI-deduplicated nanopore reads from
four 10x Chromium samples found the share of cells using only one isoform
tracking gene abundance, and close to a binomial null built from each cell's
own UMI count. Downsampling one dataset to a fifth of its reads left that
picture intact, and the work is a preprint [@tian2020comprehensive]. Long-read
modelling of within-cell against between-cell heterogeneity likewise concluded
that individual cells routinely carry more than one isoform of a well-expressed
gene [@fu2025longcell]. Cell type matters as well, and one gene shows it.
Single-cell RT-PCR on newborn mouse hippocampal cells found every neuron
carrying both last-exon isoforms of Cdc42, at a median inclusion of 42.8 per
cent. Cells scored as astrocytes sat at a median of 4.5 per cent
[@yap2016polarizing].
Persistence would make a per-cell choice more than a sampling coincidence.
Imaging of one gene showed an active transcription site dominated by one
3-prime isoform. That is offered there as a first hint that a
polyadenylation site, once chosen, stays active for several rounds of
transcription [@velten2015single]. Two other measurements bear on
it, both of splicing rather than of poly(A) choice, and both are in
@sec-exclusive-choice.

## Where exclusive isoform choice is measured {#sec-exclusive-choice}

A vertebrate mutually exclusive exon cluster was measured in single cells as
long ago as 2005. Sequence polymorphisms between two mouse strains told the two
alleles apart in single Purkinje cells. Multiple reverse-transcription PCR reactions showed each
variable exon of the protocadherin alpha cluster expressed from one allele
only, in combinations differing between cells
[@pcdha2005monoalleliccombinatorial]. That
is monoallelic combinatorial expression, not one exon per cell: a cell uses
several variable exons, each from one allele. Split single-cell reverse
transcription at postnatal day 21 found almost every Purkinje cell expressing
all the C-type variable exons from both alleles. The Pcdh-alpha exons in those
same cells were monoallelic and combinatorial, and the Pcdh-gammaA and gammaB
exons likewise mixed. Monoallelic regulation sits beside biallelic regulation
in clusters whose variable exons splice onto the same constant exons
[@pcdh2006allelicgeneregulation].

Across published mouse single-cell datasets of at least a hundred cells per
type, that exclusivity is real but partial. A somatosensory neuron expressed on
average 3.2 of the 14 genes in the protocadherin alpha array, against 3.0 of
the 12 protocadherin genes scattered elsewhere. The array still fell in the
lowest decile of an exclusivity statistic in somatosensory and corticostriatal
neurons, where the scattered genes scored at least twice as high. Expression
was read as transcripts per million, and the work is a preprint
[@iakovlev2021exclusive].

Whether a splice choice lasts has been measured, in flies and in human cells.
Endogenous splicing reporters covering every variant of Dscam1 exon 4 showed
the variant used is not a function of cell type. Cells at the same anatomical
position in different flies used different variants, and the pattern in one
neuron changed over time. Those authors read the splicing as probabilistic
[@dscam2013probabilisticsplicing]. Real-time imaging of single nascent RNAs at
endogenous human genes found the time to remove one intron varying widely from
transcript to transcript within a cell. Those authors call that inconsistent
with deterministic splice site selection
[@nascentrna2021stochasticsplicesite]. A choice made afresh per transcript is
not a standing commitment of the cell. Both measurements are of splicing rather
than of poly(A) site choice.

Where a per-cell pattern survives, it has twice tracked a cell-state covariate.
One is a published full-length single-cell dataset of mouse embryonic stem
cells whose cell-cycle stage had been determined before sequencing. With
technical noise modelled from ERCC spike-in transcripts, 124 genes showed
isoform usage differing significantly across G1, S and G2/M. In Rbm25 the per-cell distribution of two
exon-skipping variants was bimodal, with modes at 0 and 1, and the variant with
two internal exons was used much more in G2/M [@welch2016robust]. In Nanopore
single-cell data from mouse embryonic brain, confident within-against-between
cell heterogeneity estimates survived for only 268 meta splicing sites in 156
genes. All four Serbp1 isoforms were co-expressed in single cells along one
trajectory. Two Pkm splice sites instead showed very high between-cell
heterogeneity, and Pkm exon 9 retention rose as those cells matured
[@fu2025longcell].

The spatial version of the measurement is made per spot. In Visium data from a
mouse olfactory bulb slice, each cell in a layer was reported to use one or the
other of a gene's two isoforms exclusively. The choice bore no relation to the
layer [@fu2025longcell]. The unit is a spot and not a cell, and
@sec-spatial-resolution gives what a spot contains.

What sets how tightly a cell holds an isoform ratio has been measured directly.
Microfluidic single-cell RT-qPCR covered the 88 isoforms of two groups of 22
cassette exons, chosen to differ in flanking intronic conservation. It ran 27
single cells of each of three human lines. Precision of inclusion among cells
was set by that flanking conservation, by the exon's inclusion level and by the
summed expression of the included and skipped isoforms. Cell type contributed
nothing significant to the same model at p equal to 0.91
[@faigenbloom2015precision]. That is precision among cells and not the
inclusion level, which the Cdc42 comparison above shows differing between cell
types. A single-cell study of pluripotent stem cells differentiating into
neurons put bimodality at up to 20 per cent of alternatively spliced exons,
after assigning each exon a modality by a Bayesian method. Its abstract states
neither cell number nor depth. The exons it scored as bimodal were flanked by
more conserved intronic sequence carrying distinct regulatory motifs, and made
up much of the splicing that distinguishes cell types
[@expedition2017singlecellmodalities]. That last property is also the
cell-type reading of the same exons, which @sec-bimodality records.
