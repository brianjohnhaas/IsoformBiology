## Imaging resolves only some isoform differences {#sec-imaging}

The bound on imaging is probe count, not the spot size that
@sec-spatial-resolution covers. Identifying an RNA by multiplexed fluorescence
in situ hybridisation normally needs tens of probes on one transcript. That
rules out short transcripts, and transcripts differing from one another only
over a short stretch of sequence, splice isoforms among them [@cohen2025whole].
One MERFISH study added in situ amplification ahead of the hybridisation and
used six encoding probes per target. Three back-to-back runs on each sample
measured about 33,000 distinct RNA sequences. Roughly 23,000 of those were
genes, and roughly 10,000 isoform-defining transcripts of about 4,000 of the
genes. Three coronal mouse brain slices held about 130,000 cells segmented from
the imaged volume [@cohen2025whole]. What the panel found there belongs to
@sec-spatial.

Neither of the two controls recorded here was run on a pair of isoforms. Decoded
molecules were filtered to an estimated misidentification rate below 5 per cent.
That rate came from blank barcodes numbering about a tenth of the
transcript-coding barcodes, spread evenly over all 90 bits [@cohen2025whole].
Probe specificity was then checked on one gene rather than on an isoform pair.
Two differently coloured probe sets hybridised to the Sst transcript colocalised
nearly perfectly, and scrambled non-targeting probes gave essentially no signal
in any cell [@cohen2025whole].

How much private sequence two isoforms have decides whether a probe set can tell
them apart. The sharpest statement of that comes from a group building a
competing assay. They read the published isoform-resolved MERFISH panel as
needing four to six probes per isoform, and at least 120 nucleotides of sequence
unique to one transcript. In their account that holds such panels mostly to
differences at transcript ends. Three event classes are left hard to interrogate
on that reading: cryptic exons, mutually exclusive exons, and whether a cassette
exon is in or out [@mcandrew2026imaging]. The assessment is not a disinterested
one, since the same authors are building the alternative.

That alternative resolved internal splicing with padlock probes spanning an
exon-exon junction, one probe per junction. The panel paired 96 of them across
45 genes, on a commercial platform at roughly 100-nanometre resolution. The run
yielded 1,348,351 cells across six postnatal mouse brain stages, each cell
returning 1,124 transcripts on average [@mcandrew2026imaging]. One probe per
junction has a price, paid in failures. Of the 96 junction probes, 27 had a
median quality value below 20, which the authors say prevented them from using
the full panel [@mcandrew2026imaging]. Both sources here are preprints, so every
count in this section is provisional.

## Isoforms sorted inside the cell {#sec-localisation}

Isoform identity can predict where a transcript ends up inside a single cell.
Soma and dendrite were sequenced separately from the same single mouse neurons.
That found 2,225 dendritically localised RNAs, 298 of which were cases where one
3' UTR isoform of a gene localised and another did not
[@middleton2019comprehensive]. Of the 298, called at an uncorrected p below 0.1,
only four also appeared on the same study's list of genes localised at gene
level, so the two sets are almost disjoint [@middleton2019comprehensive]. The
298 came from 3,638 genes expressing more than one 3' UTR in those cultured
mouse hippocampal neurons. Dendrites preferred the distal isoform in 64 per cent
of the 298, against 44 per cent across the full 3,638, an odds ratio of 2.4
[@middleton2019comprehensive]. All of these counts come from one study.

One way such counts come apart is that a targeting signal can sit in sequence
only one isoform carries. A reporter assay tiled endogenous 3' UTRs in two
differentiated mouse neuronal cell lines. It placed Camk2a's dendrite-targeting
potential in a 200-nucleotide stretch at the very end of its 3' UTR, carried
only by the long isoform and holding CPEB binding sites. The authors present
that as agreeing with earlier work [@mikl2022massively].

Cdc42, a small GTPase that shapes neuronal morphology, makes two last-exon
isoforms. They separated between the neurite and the cell body as mRNA and not
only as protein, the E7 form commoner in neurites and E6 in soma. Those neurons
came from differentiated mouse embryonic stem cells. Across the same data 593
genes had a pair of 3' UTRs whose neurite-to-soma usage differed by more than
twofold [@ciollimattioli2018alternative].

In one preprint the signal was moved rather than mapped, and the outcome moved
with it. In cultured adult rat dorsal root ganglion neurons, knockdown of both
Cdc42 isoforms cost axon length. Only a knockdown-resistant prenyl-Cdc42
carrying its own axonally localising 3' UTR restored it, not the same coding
sequence behind a non-localising reporter 3' UTR and not the palmitoyl isoform
[@lee2021selective]. In a living animal, hybridisation signal for prenyl-Cdc42
in sciatic nerve axons rose seven days after a crush injury. The palmitoyl
isoform stayed at the scrambled-control level, and ganglion levels of both
isoforms did not change [@lee2021selective]. How selective the localisation is
remains unsettled. These authors report a higher proportion of prenyl-Cdc42 than
palmitoyl-Cdc42 in axon-only preparations, while noting that published RNA-seq
of cortical neuron neurites found near-equivalent proportions of the two
[@lee2021selective].

Outside neurons the evidence here runs to protrusions, ribosome fractions,
nuclear residence and one polarised epithelium. In mouse primary astrocytes the
alpha isoform of Gfap mRNA accumulated in the protrusion fraction of a Boyden
chamber. That was 13 times the level of a uniformly distributed control
transcript [@thomsen2013alternative]. Isoform-selective single-molecule
hybridisation with eight probes per isoform put the alpha signal through the
cytoplasm, rim and protrusions, and left the delta signal mostly confined to the
soma. The delta isoform was too scarce for its authors to conclude anything
about its relative localisation ratio [@thomsen2013alternative]. The protein did
not follow the message here. The same fractions showed the two Gfap isoform
proteins distributed alike, which those authors ascribe to only a minor fraction
of the alpha transcript being localised [@thomsen2013alternative].

The sorting signal is not always a 3' UTR. In a polarised epithelium the apical
localisation signal of one transcript sits in an alternatively spliced coding
exon. Removing it coincides with a developmental switch from apically localised
to unlocalised transcripts of the same gene [@hornebadovinac2008dynein]. Nuclear
against cytoplasmic residence has been measured as an isoform property, then
moved. Antisense oligonucleotides blocking excision of two introns of the TUG1
transcript cut its cytoplasmic molecule count about 2.4-fold in U-2 OS cells and
raised its nuclear count about 1.8-fold, counted molecule by molecule by
two-colour single-molecule hybridisation. A similar shift followed in HeLa
[@dumbovic2021nuclear].

Compartment preference by isoform has also been measured where it is not
localisation proper. Human embryonic stem cells and neural progenitors from them
were fractionated into cytosol, monosome and light and heavy polyribosome
fractions, each sequenced with long reads. Isoforms of one gene sedimented
differently from each other in 27 per cent of multi-isoform genes in the stem
cells and 19 per cent in the progenitors [@ritter2024longread]. One survey
mapped subcellular localisation in intact tissue rather than in culture, and
made every measurement per gene. It covered apical-basal polarisation in mouse
small intestine, human colon and mouse liver, and nuclear-cytoplasmic
localisation in those tissues plus human liver, on Visium HD
[@novoselsky2026subcellular]. Imaging reached isoform resolution at roughly 100
nanometres, as @sec-imaging records.
