## Catalogues outside human {#sec-nonhuman}

Outside human the same shape appears at lower depth. One multiplexed Nanopore
run across 32 bovine tissues returned 31,824 loci and 99,044 transcript
isoforms [@halstead2021bovine]. Of those isoforms, 21 per cent matched a
reference transcript exactly and 61 per cent were novel isoforms of known genes
[@halstead2021bovine]. A chicken catalogue covering 19 tissues reports 55,382
filtered transcripts out of 74,665 predicted [@guan2022chicken]. Three
GffCompare classes its authors call potential artefacts were dropped
[@guan2022chicken]. Of what was kept, 47 per cent matched no locus in Ensembl
GRCg6a V102 and 37 per cent were novel isoforms of annotated loci
[@guan2022chicken].

The two are compared in print, and not by two laboratories. Five of the six
names on the cattle author line appear on the chicken one's, under an
affiliation block that opens with a university animal science department
[@guan2022chicken]. Read as one laboratory's two species, the gap is nearly an
order of magnitude [@guan2022chicken]. It is 47 per cent novel loci in chicken
against about 6 per cent of cattle's predicted transcripts matching no
reference gene [@guan2022chicken]. That 6 per cent comes from the chicken paper
and counts a different thing from cattle's 61 per cent of novel isoforms at
known genes. Exact matches ran at 16 per cent in chicken against 21 in cattle
[@guan2022chicken]. Its authors offer four candidates, few samples, possible
RNA degradation, low depth, and the cattle reference being better annotated
[@guan2022chicken]. The chicken catalogue's own average was near 300,000 reads
a sample [@guan2022chicken].

The same catalogue also reports what it missed. About 20 per cent of the loci
in the Ensembl reference went undetected across its 19 tissues and 68 samples,
which those authors read as needing deeper sequencing and more breeds, cell
types, developmental stages and conditions [@guan2022chicken].

Two annotations of one genome can agree on loci and barely at all on
transcripts. Reciprocal comparison of a long-read manatee annotation against
the short-read NCBI one matched 35.11 per cent of NCBI transcripts exactly by
intron chain, and 24.11 per cent the other way [@paniagua2025evidencedriven].
Yet 85.7 and 90.2 per cent of each side's transcripts fell in loci present in
both [@paniagua2025evidencedriven]. Each also held loci the other lacked, 4,906
against 2,225 [@paniagua2025evidencedriven]. The long-read side of that
comparison is the reporting authors' own annotation, which they set in the first
person against the public NCBI release 102 for the species, a release the same
line describes as produced from short reads by that archive's own pipeline
[@paniagua2025evidencedriven]. @sec-filtering carries the rest of that
evaluation's provenance.

## Most of the tree has no catalogue {#sec-outside-human}

Of the human catalogue this chapter has asked who assembled it and under which
rules. Of every other species' catalogue it has been asking something else, how
much of an assembly turned out to be new. Those are not one question.

Two authors assessing annotation methods counted, from the NCBI genome dataset
pages as they stood on 12 December 2024, 1,101 of 9,651 metazoan reference
genomes carrying an annotation, and 169 of 1,913 for flowering plants
[@freedman2025treeannotation]. The same two put that archive's annotation
coverage at under half of the eukaryotic reference genomes it hosts, and at
under a fifth of all the eukaryotic genomes it holds, which are two
inequalities on two denominators [@freedman2025treeannotation]. Getting into
the public pipeline has entry conditions, and those authors report the
archive's: an assembly offered to it has to reach chromosome level, and RNA-seq
for that species has to exist already [@freedman2025treeannotation]. They argue
that this bounds which groups can use the public resource at all, leaving the
rest to annotate their own assemblies [@freedman2025treeannotation]. Nor, on
their account, can the two centralised pipelines absorb the work. Between them
the Ensembl and NCBI pipelines can reach only a small share of the genomes
already assembled, and at the speed NCBI is currently annotating those authors
do not expect it to stay abreast of how fast new assemblies appear
[@freedman2025treeannotation].

The scale behind that is set by sequencing rather than by annotation. Of
roughly two million known species, about 10,000 eukaryotic genomes, some 0.5
per cent of those known, had been sequenced by the end of 2022
[@guigo2023biodiversity]. One review records that count, and that the Earth
BioGenome Project and associated efforts, the Darwin Tree of Life among them,
were launched to sequence the genome of every known eukaryotic species
[@guigo2023biodiversity]. The same review names the difficulty in annotating
them: holding accuracy while working on what it expects to be a small share of
the money and effort the human genome was given [@guigo2023biodiversity].

## Lifted annotation cannot hold new splicing {#sec-prediction-tools}

One benchmark of annotation methods reaches six taxonomic groups and twenty-one
species: birds and mammals, dipterans and lepidopterans, rosids and monocots
[@freedman2025treeannotation]. Each group has a designated high-quality
reference species and two to three further species at varying divergence from
it [@freedman2025treeannotation]. Of the twelve annotation configurations those
two authors assessed, seven returned protein-coding gene annotations only:
three BRAKER variants, two Comparative AUGUSTUS variants, MAKER and TOGA
[@freedman2025treeannotation]. Four more, the StringTie and Scallop pairings
with two aligners, returned transcripts without annotating coding sequence, and
only Liftoff returned both [@freedman2025treeannotation]. Those twelve are
configurations rather than twelve programs, since the variants and the aligner
pairings run the same software more than once. Underneath, the variety is
narrower still: six of the twelve have hidden-Markov-model predictions from
AUGUSTUS at their core, with MAKER and BRAKER adding predictions from further
ab initio tools on top [@freedman2025treeannotation].

That the coding-only annotations carry no non-coding RNA and no untranslated
regions is those authors' expectation from how such tools are built, and not
something they measured. Since the tools never set out to call those features,
they took them to be absent, and so scored proteome and transcriptome as one
and the same thing [@freedman2025treeannotation]. For one of the six groups
there was nothing to grade against at all. For their butterfly species those
authors report that high-quality annotations were either unavailable or had
themselves been produced by a tool under evaluation, which they say makes such
an annotation unsuitable as a truth set, so only a subset of the performance
metrics was generated there [@freedman2025treeannotation]. Where an external
standard was needed elsewhere, another automatic annotation served as one: for
a small subset of metrics they treated the archive's annotations as a putative
benchmark, acknowledged that not all of them are necessarily complete, and
justified the choice by their species being long-studied organisms
[@freedman2025treeannotation].

One of the twelve cannot find splicing that is not already annotated somewhere
else. TOGA lifts annotation across a whole-genome alignment, and those authors
state that it will recover only transcripts reflecting the splicing patterns
already observed in the source genome [@freedman2025treeannotation]. They
therefore call it less useful to anyone whose question is how splicing itself
evolves, or how coding sequence new to a lineage arises
[@freedman2025treeannotation]. It is also the method that recovered conserved
single-copy orthologues best, scoring highest on their proteome completeness
measure in every vertebrate tested but the dog, where BRAKER3 did better
[@freedman2025treeannotation]. That ranking is one measure in the vertebrates
of one study, so it is no verdict on the method at large.

## LRGASP: length for structure, depth for abundance {#sec-lrgasp}

LRGASP is the closest thing this chapter has to an arbitration, and it was a
community exercise rather than one laboratory's comparison. Participants worked
from one shared body of over 427 million long reads spanning cDNA and
direct-RNA protocols in human, mouse and manatee [@pardopalacios2024lrgasp].
The design was published in advance as a Registered Report, and scoring was
done by organisers who had submitted no predictions
[@pardopalacios2024lrgasp]. Libraries with longer and more accurate reads gave
more accurate transcript structures, while greater depth gave better abundance
estimates [@pardopalacios2024lrgasp]. The recommendations name different
library types for the two goals rather than one best choice
[@pardopalacios2024lrgasp]. Chapter 5 takes that trade as a property of the
technology (@sec-platforms).

Its novelty figures are awkward for any catalogue reporting a novel count. In
one human cell line nearly 280,000 novel isoforms were reported in total, of
which 743 were called consistently across pipelines and 242,125 were seen by
only one or two [@pardopalacios2024lrgasp]. Poor reproducibility did not make
those calls false. Targeted PCR validated all the consistently detected novel
isoforms, 90 per cent of poorly reproducible novel-in-catalogue ones and 50 per
cent of novel-not-in-catalogue ones [@pardopalacios2024lrgasp]. Those are not
rates for novel isoforms at large, because validation rate tracked abundance,
which @sec-validation reports with the experiment behind it. Without a
reference annotation, tool choice swamped biology: de novo submissions on the
same mouse sample reported between roughly 20,000 and 150,000 transcripts, and
on the manatee sample between roughly 2,000 and 500,000
[@pardopalacios2024lrgasp]. The consortium's own verdict was that de novo
annotation remains challenging and needs further tool development
[@pardopalacios2024lrgasp]. Its advice for building an annotation is procedural
rather than tool-specific: high-quality data, biological replicates, extensive
orthogonal evidence, a transcript-level filter, and transcripts identified by
more than one tool [@pardopalacios2024lrgasp].

Two things bound how much of this arbitrates anything. The consortium opens its
limitations paragraph by saying that it did not evaluate long-read mapping
methods at all, because every tool used minimap2, and that mapping errors were
identified by the GENCODE manual curation [@pardopalacios2024lrgasp].
Participants submitted one set of predictions per dataset and configured their
methods as they saw fit [@pardopalacios2024lrgasp]. Submitters chose which data
modalities to enter and many entered a subset, which the consortium says left
the data unbalanced for evaluating methods [@pardopalacios2024lrgasp]. Several
prominent long-read tools did not participate or were introduced later, and the
consortium notes that its conclusions may need revision as sequencing
technologies improve [@pardopalacios2024lrgasp]. Its stated remedy is to have
made the datasets and evaluation strategies available on the OpenEBench
platform for ongoing benchmarking [@pardopalacios2024lrgasp]. The second bound
is on the scoring. Structural categories for the reference-based challenge came
from software whose own paper calls itself that benchmark's evaluation engine
[@pardopalacios2024sqanti3]. Five of that software's authors appear on the
consortium's author line, and two of those five on the later study that reuses
the consortium's data [@pardopalacios2024sqanti3].

Where there was no truth the exercise built one, and it built four. Two were
the Lexogen SIRV-Set 4 spike-in panel and the comprehensive GENCODE annotation
at v.39 for human and v.M28 for mouse [@pardopalacios2024lrgasp]. Two were made
for the exercise, transcripts at undisclosed genes manually annotated by
GENCODE from the consortium's own long reads, and simulated Nanopore and PacBio
reads [@pardopalacios2024lrgasp]. Each carries a limit the consortium states
itself. The panel is of limited complexity, and its annotation was known to the
submitters whose tools were scored on it [@pardopalacios2024lrgasp]. The
consortium says that benchmark may be biased and cannot evaluate new transcript
predictions, which is its reason for adding simulated data holding undisclosed
novel transcripts [@pardopalacios2024lrgasp]. The simulators reproduce only
some biases of the sequencing technologies, naming error profiles, and none of
the biases of the library preparation protocols [@pardopalacios2024lrgasp]. In
the scenario scored against the GENCODE annotation, which it calls the real
dataset scenario, it states that the ground truth is not entirely known
[@pardopalacios2024lrgasp]. That is reported as partially mitigated by the
hand-annotated subset which @sec-curation-audit holds and by follow-up PCR of a
small set of transcripts, exhaustive validation of the real data being stated
to be impossible [@pardopalacios2024lrgasp]. The panel's long unspliced members
measure something else again, because they carry no splice sites, so low
precision on them is read as false variability at transcript start and end
sites [@pardopalacios2024lrgasp]. Disagreement is visible in the count of the
panel itself: quantification tools reported between 28 and 136 spike-in
transcripts above zero TPM in the same SIRV-Set 4 data
[@pardopalacios2024lrgasp].

## Four answers to the absence of truth {#sec-outside-benchmarks}

Four further benchmarks met the absence of truth in four ways, and three of
them had a stake in the comparison. Two had a stake in what they ranked, and
one in the truth it was ranked against, which @sec-quant-vs-id reports. The
spliced synthetic standards called sequins bear no homology to natural
reference genomes, and align instead to gene loci that sit on an artificial in
silico chromosome [@splicedsynthetic2016sequins]. A preprint puts the panel at
164 alternative isoforms spread over 78 synthetic loci [@mehrotra2020sequins].

One nanopore benchmark, read here as a preprint, hid truth rather than finding
it. Forty isoforms were removed at random from that synthetic annotation, and
tools were asked to recover them from downsampled data [@dong2022benchmarking].
Recovery of the removed isoforms ran from about 0.28 to 0.80 across tools
[@dong2022benchmarking]. On the real human transcripts the authors state there
is no truth, the differentially expressed transcripts between the two cell
lines being unannotated [@dong2022benchmarking]. Sensitivity and precision came
instead from the internal consistency of a series of in silico mixtures
[@dong2022benchmarking]. False discovery and true positive rates were computed
only on the spike-ins [@dong2022benchmarking].

Four byline facts sit around that comparison. Its author line includes authors
of two of the five differential transcript expression tools it compares, by its
own reference list, and it names those two among the best of the five
[@dong2022benchmarking]. FLAMES, one of the six isoform-detection tools it
compares, is cited there to a paper first-authored by one of its own co-authors
[@dong2022benchmarking]. The paper's competing-interests statement declares no
competing interests [@dong2022benchmarking]. And two of the twelve names on its
byline are printed identically on the consortium exercise's byline, a third
pairing being a surname match only and not counted as an overlap
[@dong2022benchmarking]. Reading a repeated name string as one person is this
book's step, and what it buys is a bound rather than a doubt: the detection arm
quoted above is not independent of the tools in it, and a benchmark offered
beside the consortium exercise is not a check made from outside it.

A second group answered the same absence by writing its own simulator, which
@sec-quant-vs-id introduces with the dependence that travels with it. Its
experimental half rests on twenty-five long-read datasets, some taken from
earlier publications and some produced in the authors' own laboratory
[@su2024assessment]. They span human, mouse, Drosophila and Caenorhabditis
elegans on nanopore and PacBio platforms [@su2024assessment]. For these the
authors state the ground truth is not known, so the methods' outputs are laid
alongside one another, each species judged against whichever annotation is most
used for it [@su2024assessment]. Mono-exonic transcripts were left out of the
classification, because they carry no splice junctions [@su2024assessment].

The fourth answer is to rank on proxies. Against known spike-in concentrations
the long-read quantification tools tested agreed moderately with the truth, at
a Pearson correlation of about 0.70, while the matched Illumina short-read data
reached about 0.88 [@wissel2026kinnexbenchmark]. All the long-read methods
showed a moderate bias against transcripts shorter than 1.25 kilobases, which
those authors attribute to a bead-ratio choice in their own library preparation
rather than to the tools [@wissel2026kinnexbenchmark]. Beyond the spike-ins
they state that no ground truth of endogenous transcripts is available, and
that the panel is not an accurate reflection of how complex the human
transcriptome really is [@wissel2026kinnexbenchmark]. Five quantification tools
were therefore ranked on two proxy metrics, the fraction of raw reads turned
into counts and the reproducibility of differential-expression calls between
two methods [@wissel2026kinnexbenchmark]. That comparison's affiliation block
lists Pacific Biosciences of Menlo Park beside several academic institutions,
and its last author is also on the consortium benchmark's author line
[@wissel2026kinnexbenchmark]. The higher of the two correlations went to the
other platform.

These designs do not arbitrate this chapter's disagreements so much as show why
they persist. Where there is truth it is artificial and of limited complexity
[@splicedsynthetic2016sequins; @pardopalacios2024lrgasp]. Where there is
complexity, three of these benchmarks say in their own words that the truth is
not known [@dong2022benchmarking; @su2024assessment; @wissel2026kinnexbenchmark].
