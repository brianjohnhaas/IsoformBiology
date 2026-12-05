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
reference gene [@guan2022chicken]. That 6 per cent comes from the chicken paper and counts a
different thing from the 61 per cent above. Exact matches ran at 16 per cent in
chicken against 21 in cattle [@guan2022chicken]. Its authors offer four
candidates, few samples, possible RNA degradation, low depth, and the cattle
reference being better annotated [@guan2022chicken]. The chicken catalogue's own average was
near 300,000 reads a sample [@guan2022chicken]. It also reports the
complement: about 20 per cent of the loci in the Ensembl reference went
undetected across its 19 tissues [@guan2022chicken].

Two annotations of one genome can agree on loci and barely at all on
transcripts. Reciprocal comparison of a long-read manatee annotation against
the short-read NCBI one matched 35.11 per cent of NCBI transcripts exactly by
intron chain, and 24.11 per cent the other way [@paniagua2025evidencedriven]. Yet 85.7 and 90.2
per cent of each side's transcripts fell in loci present in both
[@paniagua2025evidencedriven]. Each also held loci the other lacked, 4,906
against 2,225 [@paniagua2025evidencedriven]. The long-read side of that
comparison is the reporting authors' own annotation
[@paniagua2025evidencedriven]. They set it against the public NCBI annotation
release 102, made from short reads by that archive's own pipeline
[@paniagua2025evidencedriven]. @sec-filtering carries the rest of that
comparison's provenance.

## Most of the tree has no catalogue {#sec-outside-human}

Of the human catalogue this chapter has asked who assembled it and under which
rules. Of every other species' catalogue it has asked how much of an assembly
turned out to be new, which is not the same question.

Two authors assessing annotation methods read the NCBI genome dataset pages on
12 December 2024 [@freedman2025treeannotation]. Of 9,651 metazoan reference
genomes 1,101 carried an annotation, and of 1,913 flowering-plant ones 169 did
[@freedman2025treeannotation]. The same two put that archive's annotation
coverage at under half of the eukaryotic reference genomes it hosts, and under
a fifth of all the eukaryotic genomes it holds [@freedman2025treeannotation].
Entry to the public pipeline has conditions, reported by those authors as the
archive's: a chromosome-level assembly, and RNA-seq that already exists for the
species [@freedman2025treeannotation]. They argue it bounds which groups can
use the public resource at all [@freedman2025treeannotation]. Nor, on their
account, can the two centralised pipelines absorb the work. Between them
Ensembl's and NCBI's reach only a small share of the genomes already assembled
[@freedman2025treeannotation]. At the speed NCBI annotates, those authors do
not expect it to keep abreast of new assemblies [@freedman2025treeannotation].

The scale is set by sequencing rather than by annotation. One review records
about 10,000 eukaryotic genomes sequenced by the end of 2022, some 0.5 per cent
of roughly two million known species [@guigo2023biodiversity]. It names the
Earth BioGenome Project and associated efforts as launched to sequence the
genome of every known eukaryotic species [@guigo2023biodiversity]. The
difficulty it names is holding accuracy on what it expects to be a small share
of the money and effort the human genome was given [@guigo2023biodiversity].

## Lifted annotation cannot hold new splicing {#sec-prediction-tools}

The same two authors' benchmark covers six taxonomic groups and twenty-one
species, birds and mammals, dipterans and lepidopterans, rosids and monocots
[@freedman2025treeannotation]. Of the twelve configurations it assessed, seven
returned protein-coding gene annotations only: three BRAKER variants, two
Comparative AUGUSTUS variants, MAKER and TOGA [@freedman2025treeannotation].
Four more, StringTie and Scallop each paired with two aligners, returned
transcripts without annotating coding sequence, and only Liftoff returned both
[@freedman2025treeannotation]. Those twelve are configurations and not twelve
programs. Six of them have hidden-Markov-model predictions from AUGUSTUS at
their core [@freedman2025treeannotation].

That the coding-only annotations hold no non-coding RNA and no untranslated
regions is those authors' presumption from how the tools are built, and not a
measurement. The tools never set out to call such features, so they took them
to be absent and scored proteome and transcriptome as one
[@freedman2025treeannotation]. For one of the six groups there was nothing to
grade against. High-quality annotations for their butterfly species were either
unavailable or produced by a tool under evaluation, which they say makes one
unsuitable as a truth set [@freedman2025treeannotation]. Only a subset of the
metrics was generated there [@freedman2025treeannotation]. Elsewhere, for a small
subset of its metrics, the standard was another automatic annotation, NCBI's
own. They call it a putative benchmark, and grant that not all of it is
necessarily complete [@freedman2025treeannotation].

One of the twelve cannot find splicing that is annotated nowhere else. TOGA
lifts annotation across a whole-genome alignment, and those authors state that
it recovers only transcripts reflecting the splicing already observed in the
source genome [@freedman2025treeannotation]. They call it less useful, then, to
anyone asking how splicing itself evolves, or how coding sequence new to a
lineage arises [@freedman2025treeannotation]. It is also the method that
recovered conserved single-copy orthologues best in that study's vertebrates
[@freedman2025treeannotation]. It scored highest on their proteome completeness
measure in every one tested but the dog, where BRAKER3 did better
[@freedman2025treeannotation]. That ranking is one measure in one study's
vertebrates.

## LRGASP: length for structure, depth for abundance {#sec-lrgasp}

LRGASP is the closest thing this chapter has to an arbitration, and it was a
community exercise. Participants worked from one shared body of over 427
million long reads in human, mouse and manatee, across cDNA and direct-RNA
protocols [@pardopalacios2024lrgasp]. The design was published in advance as a
Registered Report, and scoring was done by organisers who had submitted no
predictions [@pardopalacios2024lrgasp]. Libraries with longer and more accurate
reads gave more accurate transcript structures, while greater depth gave better
abundance estimates [@pardopalacios2024lrgasp]. The recommendations name
different library types for the two goals rather than one best choice
[@pardopalacios2024lrgasp]. Chapter 5 takes that trade as a property of the
technology (@sec-platforms).

Its novelty figures are awkward for any catalogue reporting a novel count. In
one human cell line nearly 280,000 novel isoforms were reported in total
[@pardopalacios2024lrgasp]. Only 743 were called consistently across pipelines,
and 242,125 were seen by one or two [@pardopalacios2024lrgasp]. Poor
reproducibility did not make those calls false. Targeted PCR validated all the
consistently detected novel isoforms, 90 per cent of poorly reproducible
novel-in-catalogue ones and 50 per cent of novel-not-in-catalogue ones
[@pardopalacios2024lrgasp]. Those are not rates for novel isoforms at large,
because validation rate tracked abundance, and @sec-validation holds the
experiment. Without a reference annotation the spread widened. De novo
submissions on the same mouse sample reported between roughly 20,000 and
150,000 transcripts, and on the manatee sample between roughly 2,000 and
500,000 [@pardopalacios2024lrgasp]. The consortium's own verdict was that de
novo annotation remains challenging and needs further tool development
[@pardopalacios2024lrgasp]. Its advice for building an annotation is
procedural: high-quality data, replicates, orthogonal evidence, a
transcript-level filter, and transcripts found by more than one tool
[@pardopalacios2024lrgasp].

Two things bound how much of this arbitrates anything. The consortium opens its
limitations paragraph by stating that it did not evaluate long-read mapping
methods at all, because every tool used minimap2 [@pardopalacios2024lrgasp].
Each participant submitted one set of predictions per dataset, configured as
they saw fit [@pardopalacios2024lrgasp]. Submitters also chose which modalities
to enter and many entered a subset, which the consortium says left the data
unbalanced for evaluating methods [@pardopalacios2024lrgasp]. Several prominent
tools did not participate or arrived later, and the stated continuation is the
OpenEBench platform [@pardopalacios2024lrgasp]. The second bound is on the
scoring. Structural categories for the reference-based challenge came from
software whose own paper calls itself that benchmark's evaluation engine
[@pardopalacios2024sqanti3]. Five of its authors appear on the consortium's
author line, and two of those five on the later study reusing the consortium's
data [@pardopalacios2024sqanti3].

Where there was no truth the exercise built one, and it built four. Two were
the Lexogen SIRV-Set 4 spike-in panel and the comprehensive GENCODE annotation,
at v.39 for human and v.M28 for mouse [@pardopalacios2024lrgasp]. Two were made
for the exercise, transcripts at undisclosed genes manually annotated by
GENCODE from the consortium's own long reads, and simulated Nanopore and PacBio
reads [@pardopalacios2024lrgasp]. Each carries a limit the consortium states
itself. The panel is of limited complexity, and its annotation was known to the
submitters whose tools were scored on it [@pardopalacios2024lrgasp]. It may be
biased and cannot evaluate new transcript predictions, which is why simulations
with undisclosed novel transcripts were added [@pardopalacios2024lrgasp]. The
simulators reproduce only some biases of the sequencing technologies, and none
of those of library preparation [@pardopalacios2024lrgasp]. In the scenario
scored against GENCODE, which it calls the real dataset scenario, the ground
truth is not entirely known [@pardopalacios2024lrgasp]. That is reported as
partially mitigated by a hand-annotated subset, which @sec-curation-audit
holds, and by PCR of a small set [@pardopalacios2024lrgasp]. Quantification
tools disagreed about how much of the panel was there at all, reporting between
28 and 136 spike-in transcripts above zero TPM in the same data
[@pardopalacios2024lrgasp].

## Four answers to the absence of truth {#sec-outside-benchmarks}

Benchmarks met the absence of truth in four ways. Of the three described here,
two had a stake in what they ranked, and one in the truth it was ranked
against, which @sec-quant-vs-id reports. The spliced synthetic
standards called sequins bear no homology to natural reference genomes, and
align instead to loci on an artificial in silico chromosome
[@splicedsynthetic2016sequins]. A preprint puts the panel at 164 alternative
isoforms spread over 78 synthetic loci [@mehrotra2020sequins].

One nanopore benchmark, read here as a preprint, hid truth rather than finding
it. Forty isoforms were removed at random from that synthetic annotation, and
tools were asked to recover them from downsampled data [@dong2022benchmarking].
Recovery of the removed isoforms ran from about 0.28 to 0.80 across tools
[@dong2022benchmarking]. On the real human transcripts the authors state there
is no truth, the differentially expressed transcripts between the two cell
lines being unannotated [@dong2022benchmarking]. Sensitivity and precision came
instead from the internal consistency of a series of in silico mixtures
[@dong2022benchmarking]. False discovery and true positive rates were computed
only on the spike-ins [@dong2022benchmarking]. Its author line includes authors of two of the five differential transcript
expression tools it compares, by its own reference list
[@dong2022benchmarking]. FLAMES, one of the six
isoform-detection tools it compares, is cited there to a paper first-authored
by one of its own co-authors [@dong2022benchmarking]. Its own
competing-interests statement declares no competing interests
[@dong2022benchmarking]. Two of the twelve names on its byline are printed
identically on the consortium exercise's, a third pairing being a surname match
only and not counted [@dong2022benchmarking]. Taking a repeated name string for
one person is this book's step. The arm reported here is not independent of the
tools in it, and the benchmark is no check from outside that exercise.

A second group answered the same absence by writing its own simulator, which
@sec-quant-vs-id introduces with the dependence that travels with it. Its experimental half rests on twenty-five long-read
datasets in four species [@su2024assessment]. For those the authors state the ground
truth is not known [@su2024assessment]. The methods' outputs are therefore laid
alongside one another, each species judged against whichever annotation is most
used for it [@su2024assessment].

The fourth answer is to rank on proxies. Against known spike-in concentrations
the long-read quantification tools tested agreed moderately with the truth, at
a Pearson correlation of about 0.70 [@wissel2026kinnexbenchmark]. The matched
Illumina data reached about 0.88 [@wissel2026kinnexbenchmark]. All of them were moderately biased
against transcripts shorter than 1.25 kilobases, which those authors attribute to their
own library preparation [@wissel2026kinnexbenchmark]. Beyond the spike-ins they
state that no endogenous ground truth is available, and that the panel does not
reflect the human transcriptome's complexity [@wissel2026kinnexbenchmark]. Five
quantification tools were therefore ranked on two proxies, the fraction of raw
reads turned into counts and the reproducibility of differential-expression
calls between two methods [@wissel2026kinnexbenchmark]. That comparison's affiliation block includes the
manufacturer of one of the platforms compared, listing Pacific Biosciences of
Menlo Park beside academic institutions, and its last author is on the
consortium benchmark's author line [@wissel2026kinnexbenchmark]. The higher of
those two correlations went to the other platform.

These designs do not arbitrate this chapter's disagreements so much as show why
they persist. Where there is truth it is artificial and of limited complexity
[@splicedsynthetic2016sequins; @pardopalacios2024lrgasp]. Where there is
complexity, three of these benchmarks say in their own words that the truth is
not known [@dong2022benchmarking; @su2024assessment; @wissel2026kinnexbenchmark].
