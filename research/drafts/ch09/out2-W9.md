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
reference gene [@guan2022chicken]. That 6 per cent comes from the chicken
paper, and counts a different thing from cattle's 61 per cent of novel isoforms
at known genes. Exact matches ran at 16 per cent in chicken against 21 in
cattle [@guan2022chicken]. Its authors offer four candidates, few samples,
possible RNA degradation, low depth, and the cattle reference being better
annotated [@guan2022chicken]. The chicken catalogue's own average was near
300,000 reads a sample [@guan2022chicken].

The same catalogue also reports what it missed. About 20 per cent of the loci
in the Ensembl reference went undetected across its 19 tissues and 68 samples
[@guan2022chicken].

Two annotations of one genome can agree on loci and barely at all on
transcripts. Reciprocal comparison of a long-read manatee annotation against
the short-read NCBI one matched 35.11 per cent of NCBI transcripts exactly by
intron chain, and 24.11 per cent the other way [@paniagua2025evidencedriven].
Yet 85.7 and 90.2 per cent of each side's transcripts fell in loci present in
both [@paniagua2025evidencedriven]. Each also held loci the other lacked, 4,906
against 2,225 [@paniagua2025evidencedriven]. The long-read side of that
comparison is the reporting authors' own annotation, set against the public
NCBI release 102, which the same line describes as made from short reads by
that archive's own pipeline [@paniagua2025evidencedriven]. @sec-filtering
carries the rest of that comparison's provenance.

## Most of the tree has no catalogue {#sec-outside-human}

Of the human catalogue this chapter has asked who assembled it and under which
rules. Of every other species' catalogue it has asked how much of an assembly
turned out to be new, which is not the same question.

Two authors assessing annotation methods counted, from the NCBI genome dataset
pages as they stood on 12 December 2024, 1,101 of 9,651 metazoan reference
genomes carrying an annotation, and 169 of 1,913 for flowering plants
[@freedman2025treeannotation]. The same two put that archive's coverage at
under half of the eukaryotic reference genomes it hosts, and under a fifth of
all the eukaryotic genomes it holds [@freedman2025treeannotation]. Entry to the
public pipeline has conditions, reported by those authors as the archive's: a
chromosome-level assembly, and RNA-seq that already exists for the species
[@freedman2025treeannotation]. They argue it bounds which groups can use the
resource at all [@freedman2025treeannotation]. Nor, on their account, can the
two centralised pipelines absorb the work. Between them Ensembl's and NCBI's
reach only a small share of the genomes already assembled, and at the speed
NCBI is annotating those authors do not expect it to keep abreast
[@freedman2025treeannotation].

The scale is set by sequencing rather than by annotation. One review records
about 10,000 eukaryotic genomes sequenced by the end of 2022, some 0.5 per cent
of roughly two million known species [@guigo2023biodiversity]. It names the
Earth BioGenome Project and associated efforts, the Darwin Tree of Life among
them, as launched to sequence the genome of every known eukaryotic species
[@guigo2023biodiversity]. The difficulty that review names is holding accuracy
on what it expects to be a small share of the money and effort the human genome
was given [@guigo2023biodiversity].

## Lifted annotation cannot hold new splicing {#sec-prediction-tools}

One benchmark of annotation methods covers six taxonomic groups and twenty-one
species, birds and mammals, dipterans and lepidopterans, rosids and monocots
[@freedman2025treeannotation]. Of the twelve configurations it assessed, seven
returned protein-coding gene annotations only: three BRAKER variants, two
Comparative AUGUSTUS variants, MAKER and TOGA [@freedman2025treeannotation].
Four more, StringTie and Scallop each paired with two aligners, returned
transcripts without annotating coding sequence, and only Liftoff returned both
[@freedman2025treeannotation]. Those twelve are configurations and not twelve
programs. Six of them have hidden-Markov-model predictions from AUGUSTUS at
their core, with MAKER and BRAKER adding further ab initio predictions on top
[@freedman2025treeannotation].

That the coding-only annotations hold no non-coding RNA and no untranslated
regions is those authors' presumption from how the tools are built. It is not
something they measured. The tools never set out to call such features, so they
took them to be absent, and scored proteome and transcriptome as one
[@freedman2025treeannotation]. For one of the six groups there was nothing to
grade against. Annotations for their butterfly species were either unavailable
or produced by a tool under evaluation, which they say makes one unusable as a
truth set, so only a subset of the metrics was generated there
[@freedman2025treeannotation]. Elsewhere another automatic annotation served as
the standard, the archive's own, which they call a putative benchmark while
granting that not all of it is necessarily complete
[@freedman2025treeannotation].

One of the twelve cannot find splicing that is annotated nowhere else. TOGA
lifts annotation across a whole-genome alignment, and those authors state that
it recovers only transcripts reflecting the splicing already observed in the
source genome [@freedman2025treeannotation]. They call it less useful, then, to
anyone asking how splicing itself evolves, or how coding sequence new to a
lineage arises [@freedman2025treeannotation]. It is also the method that
recovered conserved single-copy orthologues best, highest on their proteome
completeness measure in every vertebrate tested but the dog, where BRAKER3 did
better [@freedman2025treeannotation]. That ranking is one measure in one
study's vertebrates, and no verdict on the method at large.

## LRGASP: length for structure, depth for abundance {#sec-lrgasp}

LRGASP is the closest thing this chapter has to an arbitration, and it was a
community exercise. Participants worked from one shared body of over 427
million long reads in human, mouse and manatee, across cDNA and direct-RNA
protocols [@pardopalacios2024lrgasp]. The design was published in advance as a
Registered Report, and the scoring was done by organisers who had submitted no
predictions [@pardopalacios2024lrgasp]. Libraries with longer and more accurate
reads gave more accurate transcript structures, while greater depth gave better
abundance estimates [@pardopalacios2024lrgasp]. The recommendations name
different library types for the two goals rather than one best choice
[@pardopalacios2024lrgasp]. Chapter 5 takes that trade as a property of the
technology (@sec-platforms).

Its novelty figures are awkward for any catalogue reporting a novel count. In
one human cell line nearly 280,000 novel isoforms were reported in total, 743
of them consistently across pipelines and 242,125 by only one or two
[@pardopalacios2024lrgasp]. Poor reproducibility did not make those calls
false. Targeted PCR validated all the consistently detected novel isoforms, 90
per cent of poorly reproducible novel-in-catalogue ones and 50 per cent of
novel-not-in-catalogue ones [@pardopalacios2024lrgasp]. Those are not rates for
novel isoforms at large, since validation rate tracked abundance, which
@sec-validation reports. Without a reference annotation the spread was wider
still. De novo submissions on one mouse sample reported between roughly 20,000
and 150,000 transcripts, and on the manatee sample between roughly 2,000 and
500,000 [@pardopalacios2024lrgasp]. The consortium's own verdict was that de
novo annotation remains challenging and needs further tool development
[@pardopalacios2024lrgasp]. Its advice for building an annotation is
procedural: high-quality data, replicates, orthogonal evidence, a
transcript-level filter, and transcripts found by more than one tool
[@pardopalacios2024lrgasp].

Two things bound how much of this arbitrates anything. The consortium opens its
limitations paragraph by saying that it did not evaluate long-read mapping
methods at all, because every tool used minimap2 [@pardopalacios2024lrgasp].
Mapping errors were identified by the GENCODE manual curation instead
[@pardopalacios2024lrgasp]. Each participant submitted one set of predictions
per dataset, configured as they saw fit [@pardopalacios2024lrgasp]. Many
entered only a subset of the data modalities, which the consortium says left
the data unbalanced for evaluating methods [@pardopalacios2024lrgasp].
Prominent long-read tools did not participate or arrived later, and the
consortium notes that its conclusions may need revision as sequencing improves
[@pardopalacios2024lrgasp]. Its stated remedy is the OpenEBench platform
[@pardopalacios2024lrgasp]. The second bound is on the scoring. Structural
categories for the reference-based challenge came from software whose own paper
calls itself that benchmark's evaluation engine [@pardopalacios2024sqanti3].
Five of its authors appear on the consortium's author line, and two of those
five on the later study reusing the consortium's data
[@pardopalacios2024sqanti3].

Where there was no truth the exercise built one, and it built four. Two were
the Lexogen SIRV-Set 4 spike-in panel and the comprehensive GENCODE annotation,
at v.39 for human and v.M28 for mouse [@pardopalacios2024lrgasp]. Two were made
for the exercise, transcripts at undisclosed genes hand-annotated by GENCODE
from the consortium's own long reads, and simulated Nanopore and PacBio reads
[@pardopalacios2024lrgasp]. Each carries a limit the consortium states itself.
The panel is of limited complexity, and its annotation was known to the
submitters whose tools were scored on it [@pardopalacios2024lrgasp]. It may be
biased and cannot evaluate new transcript predictions, which is its stated
reason for adding simulations with undisclosed novel ones
[@pardopalacios2024lrgasp]. The simulators reproduce only some biases of the
sequencing technologies, and none of those of library preparation
[@pardopalacios2024lrgasp]. In the scenario scored against GENCODE, which it
calls the real dataset scenario, the ground truth is not entirely known
[@pardopalacios2024lrgasp]. Partial mitigation came from a hand-annotated
subset, which @sec-curation-audit holds, and from PCR of a small set
[@pardopalacios2024lrgasp]. Quantification tools, meanwhile, reported between
28 and 136 spike-in transcripts above zero TPM in the same data
[@pardopalacios2024lrgasp].

## Four answers to the absence of truth {#sec-outside-benchmarks}

Four benchmarks met the absence of truth in four ways, and three of them had a
stake in the comparison. Two had a stake in what they ranked, and one in the
truth it was ranked against, which @sec-quant-vs-id reports. The spliced
synthetic standards called sequins bear no homology to natural reference
genomes, and align instead to loci on an artificial in silico chromosome
[@splicedsynthetic2016sequins]. A preprint puts the panel at 164 alternative
isoforms spread over 78 synthetic loci [@mehrotra2020sequins].

One nanopore benchmark, read here as a preprint, hid truth rather than finding
it. Forty isoforms were removed at random from that synthetic annotation, and
tools were asked to recover them from downsampled data [@dong2022benchmarking].
Recovery of the removed isoforms ran from about 0.28 to 0.80 across tools
[@dong2022benchmarking]. On the real human transcripts the authors state there
is no truth, the differentially expressed transcripts between the two cell
lines being unannotated [@dong2022benchmarking]. Sensitivity and precision came
instead from the internal consistency of a series of in silico mixtures, with
false discovery and true positive rates computed only on the spike-ins
[@dong2022benchmarking].

The arm reported here is not independent of the tools in it. FLAMES, one of the
six isoform-detection tools that benchmark compares, is cited in its own
reference list to a paper first-authored by one of its co-authors
[@dong2022benchmarking]. Its competing-interests statement declares no
competing interests [@dong2022benchmarking]. Two of the twelve names on its
byline are printed identically on the consortium exercise's
[@dong2022benchmarking]. Reading a repeated name string as one person is this
book's step, and what it buys is a bound rather than a doubt: a benchmark
offered beside that exercise is no check made from outside it.

A second group answered the same absence by writing its own simulator, which
@sec-quant-vs-id introduces with the dependence that travels with it. Its
experimental half rests on twenty-five long-read datasets in four species, some
taken from earlier publications and some produced in the authors' own
laboratory [@su2024assessment]. For these the authors state the ground truth is
not known [@su2024assessment]. The methods' outputs are therefore laid
alongside one another, each species judged against whichever annotation is most
used for it [@su2024assessment].

The fourth answer is to rank on proxies. Against known spike-in concentrations
the long-read quantification tools tested agreed moderately with the truth, at
a Pearson correlation of about 0.70, while the matched Illumina data reached
about 0.88 [@wissel2026kinnexbenchmark]. All of them were moderately biased
against transcripts shorter than 1.25 kilobases, which those authors attribute
to a bead-ratio choice in their own library preparation
[@wissel2026kinnexbenchmark]. Beyond the spike-ins they state that no ground
truth of endogenous transcripts is available, and that the panel does not
accurately reflect how complex the human transcriptome is
[@wissel2026kinnexbenchmark]. Five quantification tools were therefore ranked
on two proxies, the share of raw reads turned into counts and the
reproducibility of differential-expression calls between two methods
[@wissel2026kinnexbenchmark]. That comparison's affiliation block lists Pacific
Biosciences of Menlo Park beside several academic institutions, and its last
author is on the consortium benchmark's author line
[@wissel2026kinnexbenchmark]. The higher of those two correlations went to the
other platform.

These designs do not arbitrate this chapter's disagreements so much as show why
they persist. Where there is truth it is artificial and of limited complexity
[@splicedsynthetic2016sequins; @pardopalacios2024lrgasp]. Where there is
complexity, three of these benchmarks say in their own words that the truth is
not known [@dong2022benchmarking; @su2024assessment; @wissel2026kinnexbenchmark].
