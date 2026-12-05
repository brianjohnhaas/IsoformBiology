## Pipelines report different novel isoforms {#sec-tool-disagreement}

Hand the same reads to several pipelines and they return different
catalogues. The twelve-method assessment of @sec-quant-vs-id scored
precision and sensitivity on sixteen synthetic spike-in datasets taken as
ground truth. The eleven that could be sorted by structural category
disagreed by about two orders of magnitude in isoform count
[@su2024assessment]. The same PacBio reads from one mouse neural sample gave
about 90,000, 13,000 and 16,000 transcripts under the TAPIS, IDP and ToFU
pipelines [@tardaguila2018sqanti]. The filter that same paper goes on to
build is @sec-filtering. How an isoform is called from reads is
@sec-identification.

Transcript numbers differed by up to tenfold between submissions in each of
the consortium's three challenges. Little overlap was found between what any
two pipelines identified in the reference-guided and de novo challenges.
Across all 47 submissions on one human cell line, the commonest class of
intron chain was the one a single pipeline found [@pardopalacios2024lrgasp].
A pipeline there is a submission, a pairing of library preparation with
sequencing platform rather than a tool. So a structure only one of them
reported may have come from that same tool on other data. Taken one
preparation-and-platform combination at a time, many chains were found by
all the pipelines [@pardopalacios2024lrgasp]. Overlap was higher for genes
and for splice junctions than for whole intron chains. Long-read coverage of
the reported models ran from above 98 per cent for five tools down to 45 per
cent for StringTie2 [@pardopalacios2024lrgasp]. The exercise invited the
tool developers to submit, and seven cited tools have a developer on its
author line. The scoring arrangement that offsets this is in @sec-lrgasp.

Non-overlap is not the same quantity as error. The same assessment's authors
measured pairwise overlap, then returned to the alignments in a browser. Two
guided methods appear there to return true positives that are not the same
ones [@su2024assessment]. Of the outputs that did line up closely, those
authors doubt whether the shared novel-in-catalog calls are real. Platforms
disagree in much the same shape. Over seven human lines, long and short
reads named the same major isoform for an average of 13,481 genes per line
and a different one for 7,389 [@chen2025sgnexbenchmark]. Their abundance
estimates agreed closely at genes with few annotated alternatives, and less
closely as that number rose. At 13 discordant, highly expressed genes in one
breast cancer line, digital PCR made the long-read-specific major isoform
the most abundant every time [@chen2025sgnexbenchmark]. Those 13 had been
shortlisted by the authors. That benchmark shares four names with the
consortium's author line, and its first and last authors wrote one compared
quantifier's paper.

## SQANTI filters as an inclusion rule {#sec-filtering}

Why a filter is wanted at all belongs to @sec-artifacts and
@sec-internal-priming. For a catalogue, it is an admission rule with
published costs. Applied to a 16,104-transcript mouse neural PacBio
transcriptome, a combined machine-learning and intra-priming filter removed
4,134 novel transcripts, leaving 11,970. The novel-not-in-catalog share of
the transcriptome fell from 14 to 2 per cent [@tardaguila2018sqanti].

The classifier's training labels came out of the annotation it was built to
extend. Full splice matches were the positive set, novel-not-in-catalog
transcripts with a non-canonical junction the negative one. On one line the
authors call that a best guess at which transcripts are real, and also their
ground truth [@tardaguila2018sqanti]. Two accuracies follow, and they are
not two readings of one number. The classifier reached an area under the
curve of 99.54 per cent on a held-out fifth of its own label set. On a
separate PCR-assayed set withheld from training it reached 82.41 per cent
[@tardaguila2018sqanti]. It beat the two rules compared with it, both drawn
from the earlier literature, the winner being the evaluating group's own. Of
597 novel non-canonical junctions, 543 did have supporting Illumina reads,
and 16 transcripts whose junctions were canonical throughout failed to
amplify [@tardaguila2018sqanti]. Those short reads are not independent of
the long reads they check, one cDNA preparation having built both libraries
[@tardaguila2018sqanti].

The successor tool reports the cost in whole loci, excluding genes whose
transcripts all failed, despite long reads mapping there. A rescue step then
re-incorporated 11,599 artefacts, 89 per cent of them
[@pardopalacios2024sqanti3]. Scored against a deliberately corrupted
reference, the unfiltered reconstruction had 94 per cent sensitivity and 32
per cent precision. Both filters raised precision and lowered sensitivity
[@pardopalacios2024sqanti3]. Applied rather than built, the same family of
rules cut a manatee transcriptome from 461,040 models to 54,491
[@paniagua2025evidencedriven]. Adding conserved single-copy gene predictions
to that filtered set reached 87.9 per cent completeness. On human cell-line
data, junction coverage from short reads, a minimum long-read count and a
protein match above 85 per cent query coverage brought the
novel-not-in-catalog share below 10 per cent [@paniagua2025evidencedriven].
Reading that fall as improved reliability assumes most novel calls are
artefacts. The rule set keeps only multi-exonic coding models with a reading
frame of at least 300 nucleotides and two or more supporting long reads,
excluding decay signals, non-canonical junctions and intra-priming evidence
[@paniagua2025evidencedriven]. The human cell-line long reads that study
benchmarks on were generated by the consortium itself, and five of its eight
authors are on the consortium's author line [@paniagua2025evidencedriven].
Further overlaps are noted in @sec-lrgasp and @sec-quant-vs-id.

One tool makes the dial explicit and states what makes it readable. Its
novel discovery rate is the fraction of unannotated transcripts among all
scoring at least as high, so 0.1 means at least 90 per cent of those are
annotated [@chen2023context]. Treated as a ceiling on that rate, the figure
holds only if reference annotations are assumed complete. That paper is a
preprint, and the circularity it names is this section's. A threshold
calibrated on an annotation's completeness cannot show that annotation to be
incomplete.

## Novel isoforms taken to PCR {#sec-validation}

The assays behind this chapter's novel-isoform rates chose their targets.
The consortium calls its own selection semi-systematic. Isoforms were binned
by detection frequency across pipelines and preparations, and the selection
then favoured isoforms above 10 TPM and those carrying distinguishable
sequence [@pardopalacios2024lrgasp]. The human experiment rests on 178
target regions from three prioritised comparison groups, with a median
amplicon of 488 base pairs [@pardopalacios2024lrgasp]. Abundance then
correlated with validation rate in each of the two groups for which a
correlation is given. So the rates in @sec-lrgasp cannot be carried to all
reported novel isoforms. In the third group every isoform found frequently
on both platforms validated, though the consortium says its small sample
limits general conclusions [@pardopalacios2024lrgasp].

A second experiment stratified rather than prioritised. Its 67 transcripts
were chosen to span the structural categories, so the sample's class
proportions bear no relation to the transcriptome's. Validation fell with
structural novelty across it, all 23 full splice matches amplifying against
8 of 12 novel-in-catalog, 1 of 3 fusions and 6 of 30 novel-not-in-catalog
[@tardaguila2018sqanti]. Nine more amplified under oligo(dT) priming but not
with random hexamers at a raised temperature, which those authors read as
possible artefacts [@tardaguila2018sqanti]. Those four class sizes add to
68, against the stated total of 67, by this book's own arithmetic. The two
experiments are not independent, their author lines meeting at three names
[@tardaguila2018sqanti].

The validation with no reference annotation names its selection openly:
seven immune-pathway genes picked by eye. Every isoform validated at the
five genes carrying few of them, and about half of the targets at the two
genes with many predicted models [@pardopalacios2024lrgasp]. The methods
instead give two genes picked because one isoform had been called
consistently and then six more, against the seven
[@pardopalacios2024lrgasp]. Those two pairs of genes are described in
opposite terms, for agreement and for variation. A set assembled partly
because the pipelines already agreed is a weak place to read a rate.

## What a reference annotation is for {#sec-what-a-reference-is-for}

A Perspective written jointly by annotators and benchmarkers warns that
depth alone could inflate reference sets by millions of models, which turns
the question from whether novel transcripts are real into what a reference
annotation is for [@monzo2025challenges]. Its three authors are not outside
observers. One is the last-named author of the release paper @sec-gencode
cites for that project's totals, and two are on the author line of the
long-read method assessment read in @sec-curation-audit
[@monzo2025challenges]. The question therefore arrives from inside the
projects whose rules this chapter reads. That review also shares an author
with one of the chapter's pieces of evidence, the published comparison of
the two annotations, so the framing is not independent of what it frames
[@frankish2015gencoderefseq].

No single annotation serves every use, those authors argue. A comprehensive
set helps transcript identification and gene-level read assignment, while
for isoform-level work they expect it to hurt, citing no measurement for
that cost [@monzo2025challenges]. What was measured sits in
@sec-which-annotation and @sec-reads-astray, and in @sec-surplus-models the
arm that answers this is its over-annotation test, not the larger arm
pricing transcription an annotation lacks. Where a locus carries coding
sequences in several frames, one variant can be called synonymous,
non-synonymous or loss-of-function according to what is annotated there.
Deep intronic variants, over 100 base pairs from the nearest boundary, may
be missed by routine pipelines, and they suggest that annotating rarely used
splice sites may bring out a possible role for them [@monzo2025challenges].

Their own answer is inclusion rather than a reference per use: they propose
that annotation should aim to capture every transcript structure, coding
sequence, start and polyadenylation site, haplotype-specifically across a
pangenome, and then be labelled so users can subset it
[@monzo2025challenges]. They argue against exclusion because it assumes a
knowledge of which transcripts are real that the field lacks, and because it
is not future-proof [@monzo2025challenges].

Choosing between those answers would take evidence standing outside both,
and this chapter has not read any. Most of the comparisons it rests on are
not independent of what they compare. A group scores its own product
(@sec-gencode-refseq), and a benchmark's winner is the annotation that ships
as its toolkit's default (@sec-reads-astray). A cohort is drawn from donors
most of whom also sit in the reference genome and the panels it is read
against (@sec-ancestry). A classifier takes its labels from the annotation
it was meant to extend (@sec-filtering), and a recount putting one catalogue
in agreement with the other two came from a group contributing to that
catalogue (@sec-readthrough). The one comparison whose standing
@sec-variant-annotation sets apart swaps transcript sets under variant
annotation, which arbitrates nothing about what a reference is for. So no
body arbitrates, and the choice between a reference per use and one
maximally labelled set is not settled by anything this chapter read.

A reference per use means deciding in advance what each use will need, and
every rule read in this chapter was written that way. That is why its counts
came out as policy and not as measurement. Labelling does not escape the
problem, but it leaves the rule where it can be seen and argued with. The
non-human half of the question sits in @sec-outside-human. What a reference
annotation is for, on the evidence of this chapter, is to carry its own rule
in the open.
