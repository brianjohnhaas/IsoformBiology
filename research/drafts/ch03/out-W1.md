Two kinds of statement get made about isoforms outside the animals. One is a
percentage, saying that some fraction of some organism's genes is alternatively
spliced. The other names a gene, changes which isoform the organism can make,
and reports what happened to the organism. They are not equally secure, and this
chapter leans on the second kind. Where it gives a percentage it says which
assay produced the number.

The animals are the previous chapter's subject, and everything that is not an
animal is this one's. Of this chapter's 150 sources, 41 carry at least one
record read from an abstract rather than from full text.
<!-- own-count: 150 41 -->

<!-- ORGANELLE SCOPE: the two sentences the boundary ruling calls the minimum
belong here. The decision is the author's and was not given to this writer, so
the sentences are not written. See the hand-back. -->

The reason to distrust the percentages was stated by the people who first tried
the comparison. Detected splicing scales with how deeply a transcriptome has
been sampled. Library construction and sequence quality differ between projects.
Those authors therefore concluded that it was impractical to state the exact
level of alternative splicing even in the organisms they had tested themselves
[@kim2006eukaryotes]. Their cleanest demonstration is a pair of rodents. Mouse
and rat separated around 23 million years ago. The mouse transcriptome was much
the better sampled of the two, and it yielded significantly more alternative
splicing, a gap that tracks sequencing effort rather than biology
[@kim2006eukaryotes].

Their fix for it is crude and deliberate. Keep only genes with at least ten
sequenced transcripts, draw ten of those at random, and count the splicing
events in that sample, then repeat a hundred times and average the result
[@kim2006eukaryotes]. After that treatment the two rodents come out alike. A
fungal survey later measured how much work the correction does. Across its
species the raw count of detected events tracked the number of available
transcript sequences at a correlation of 0.82. Expressed instead as a per-gene
rate from fixed-size random samples, the same dependence fell to 0.16 and lost
significance [@grutzmann2013fungal]. Those authors capped their own sampling at
ten transcripts per locus, because the chance of finding an alternative event
keeps rising with depth while the gain per added transcript shrinks
[@grutzmann2013fungal].

The unit of counting moves the answer too. Scoring a gene as spliced or not is a
different measurement from counting events per gene, and the gap between them
widens across lineages. By one uniform index *Plasmodium falciparum* has 3 per
cent of its well-sampled genes spliced, at an average of 0.09 events per gene.
Human has 88 per cent and 5.35 events [@chen2014complexity]. That is a
thirtyfold difference on the first measure and roughly sixtyfold on the second.

What survives all of this is the comparison made inside one study by one
method. The broadest such comparison covers 1,494 species. It reports splicing
as minimal in prokaryotes and single-celled eukaryotes, highest in mammals and
birds, and no more than moderate in plants, despite wide variation in plant
genome composition [@delafuente2025treeoflife]. Three features of it matter
for the rest of this chapter. Its metric is an annotation statistic rather
than a transcript measurement. It is the summed length of every annotated
coding sequence, divided by the footprint of those sequences on the genome,
and it rises when the same DNA is reused across several annotated isoforms
[@delafuente2025treeoflife]. More than half the headline species count is
prokaryotic and was sampled rather than surveyed, 400 archaeal and 400
bacterial genomes picked at random [@delafuente2025treeoflife]. Whole-genome
annotations were available for 694 eukaryotic species
[@delafuente2025treeoflife]. Yet the seven eukaryotic groups named in the same
paragraph sum to 877: 133 mammals, 77 birds, 169 fish, 187 arthropods, 128
plants, 130 fungi and 53 unicellular eukaryotes [@delafuente2025treeoflife].
They cannot all sit inside the 694 the total is built from
[@delafuente2025treeoflife].

The third feature is a limit that falls precisely on the organisms of this
chapter. Fungal and single-celled eukaryotic genomes in that reference set are
not annotated through the RNA-seq-driven pipeline, and carry few or no
alternative isoforms on record. Those authors say plainly that the absence of
annotation is not evidence that the organisms do not splice
[@delafuente2025treeoflife]. Their own audit found one significant bias, and
it points upward: better-evidenced annotation yields higher splicing
estimates, so a normalised figure is reported beside the raw one
[@delafuente2025treeoflife]. One relationship in the same work is not a
confounder at all. Splicing is highest neither in the most gene-dense genomes
nor in the most spacious, but in those where about half the sequence is
intergenic. Plant genomes have pushed well past that point without gaining
isoforms for it [@delafuente2025treeoflife].

## Intron length tracks the event-class contrast {#sec-class-balance}

The flavour differs as much as the amount, and one survey measured two of those
flavours by one method across the eukaryotes. It scored how often an intron was
left in against how often an exon was left out, in 42 organisms, from
expressed-sequence and cDNA alignments [@mcguire2008crosskingdom]. The sample
was 14 fungi and 9 protists, 13 multicellular animals and 6 plants
[@mcguire2008crosskingdom]. In that survey's own terms, splice variation is any
difference in intron processing. Alternative splicing those authors reserve for
variation they take to be regulated, and they state that what is observed
combines programmed events with splicing errors [@mcguire2008crosskingdom].
Every figure from that survey is a figure about splice variation.

At one end of that sample the contrast is exceptionless. Retained introns
outnumbered cassette exons in every one of the 23 fungi and protists examined
[@mcguire2008crosskingdom]. Cassette exons occurred much more frequently in the
13 multicellular animals, and sometimes in greater numbers there than retained
introns [@mcguire2008crosskingdom]. The plants sat between, with more cassette
exons than the fungi and more retained introns than the animals
[@mcguire2008crosskingdom]. That bounds the categorical version, which a fungal
survey's introduction states citing earlier work: cassette exons predominate in
animals, intron retention is the more frequent class in other taxa
[@grutzmann2013fungal]. The five event names are defined in @sec-event-classes.

A structural quantity goes with that contrast. The share of an organism's
constitutive introns above 200 base pairs tracked its cassette-exon fraction
across the organisms surveyed, with an R-squared of 0.73 in a single fit
[@mcguire2008crosskingdom]. Those authors report the same relationship inside
each of the four kingdoms separately, and offer that as a phylogenetic control
[@mcguire2008crosskingdom]. The explanation attached to that correlation is
explicitly a proposal. Those authors take their results to be most simply
accounted for by organisms differing in what proportion of their splice
junctions is recognised across the exon rather than across the intron
[@mcguire2008crosskingdom]. They conclude that every eukaryote probably uses
both modes to some extent, with intron definition predominating in fungi and
unicellular protists and exon definition in multicellular animals
[@mcguire2008crosskingdom]. The molecular mechanisms underlying the two modes
are, they add, still unclear [@mcguire2008crosskingdom]. What is known of the
mechanism sits in @sec-kinetic.

For plants the same authors propose more than a middle position. Plant introns
run to a wide range of lengths, with plenty on either side of 200 base pairs in
individual species [@mcguire2008crosskingdom]. Retained introns and cassette
exons both occur there in quantity [@mcguire2008crosskingdom]. On that reading
both recognition modes play significant parts in plant splice-site choice
[@mcguire2008crosskingdom]. In one Arabidopsis survey intron retention was the
commonest single class, at roughly two fifths of everything the transcript
assembly detected [@marquez2012arabidopsis]. Two qualifications sit against
reading that as a share of plant RNA. Most retained introns there were
supported by far fewer reads than the junction that removes them
[@marquez2012arabidopsis]. About 73 per cent of them sat at a retention ratio
below 1 [@marquez2012arabidopsis]. Counting events therefore overstates how
much retained-intron RNA a plant cell holds [@marquez2012arabidopsis]. Which mode comes out on top also
depends on the tissues sampled and on how the plants were grown, a condition
attached by the people who state the plant pattern [@li2021maize].

## Annotation reaches animals and flowering plants {#sec-no-annotation}

Most of the lineages in this chapter have no isoform count, and the reason is
where annotation has reached. How thin that coverage is sits in
@sec-outside-human, together with what a public pipeline requires of an
assembly. @sec-prediction-tools sets out what the available tools return, which
for most of them is coding genes and nothing else
[@freedman2025treeannotation].

The benchmark that graded them reaches six taxonomic groups and twenty-one
species
[@freedman2025treeannotation]. They are birds and mammals, dipterans and
lepidopterans, rosids and monocots [@freedman2025treeannotation]. Those six
groups are animals and flowering plants. In the monocots the liftover methods
performed inconsistently [@freedman2025treeannotation]. There the method
combining RNA and protein evidence typically scored highest on proteome
completeness, with the RNA assemblers close behind
[@freedman2025treeannotation]. In two of the four monocot species the other
liftover tool outperformed, on that measure, the one that led in every
vertebrate but the dog [@freedman2025treeannotation].

One review names the transcript classes that still need a human curator: short,
intronless, antisense or chimeric ones, pseudogenes, and any transcript poorly
conserved between species [@guigo2023biodiversity]. It argues the point rather
than measuring it. Those are, one for one, the classes this chapter is about.
That review's proposal for annotating the rest of the tree is explicitly a
sampling design, a hierarchy of four tiers somebody could devise
[@guigo2023biodiversity]. At the top sit long-read whole-body single-cell
atlases, one species from each of about 300 eukaryotic classes
[@guigo2023biodiversity]. At the base sit short reads alone, one species per
some 200,000 genera [@guigo2023biodiversity]. A coding-only annotation cannot
represent a choice of first or last exon. Spliced-leader addition and
poly(A)-site choice are exactly such choices.
