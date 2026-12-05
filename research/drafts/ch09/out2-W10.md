## Pipelines report different novel isoforms {#sec-tool-disagreement}

Hand the same reads to several pipelines and they return different catalogues.
The 2024 assessment of isoform-detection methods in @sec-quant-vs-id scored
twelve methods on sixteen synthetic spike-in datasets taken as ground truth.
The eleven that could be sorted by structural category disagreed by about two
orders of magnitude in isoform count [@su2024assessment]. The same PacBio
reads from one mouse neural sample gave about 90,000, 13,000 and 16,000
transcripts under the TAPIS, IDP and ToFU pipelines [@tardaguila2018sqanti].
The filter that same paper goes on to build is @sec-filtering. How an isoform
is called from reads is @sec-identification.

Transcript numbers differed by up to tenfold between submissions in each of
the consortium's three challenges. Little overlap was found between what any
two pipelines identified in the reference-guided and de novo challenges.
Across all 47 submissions on one human cell line, the commonest class of
intron chain was the one a single pipeline found [@pardopalacios2024lrgasp]. A
pipeline there is a submission, a pairing of library preparation with
sequencing platform rather than a tool. So a structure only one of them
reported may have come from that same tool on other data. Taken one
preparation-and-platform combination at a time, many chains were found by all
the pipelines [@pardopalacios2024lrgasp]. Overlap was higher for genes and for
splice junctions than for whole intron chains. Long-read coverage of the
reported models ran from above 98 per cent for five tools down to 45 per cent
for StringTie2 [@pardopalacios2024lrgasp]. The exercise invited the tool
developers to submit, and seven cited tools have a developer on its author
line. The scoring arrangement that offsets this is in @sec-lrgasp.

Non-overlap is not the same quantity as error. The same assessment's authors
measured pairwise overlap, then returned to the alignments in a browser. Two
guided methods appear there to return true positives that are not the same
ones [@su2024assessment]. Of the outputs that did line up closely, those
authors doubt whether the shared novel-in-catalog calls are real. Platforms
disagree in much the same shape. Over seven human lines, long and short reads
named the same major isoform for an average of 13,481 genes per line and a
different one for 7,389 [@chen2025sgnexbenchmark]. Their abundance estimates
agreed closely at genes with few annotated alternatives, and less closely as
that number rose. At 13 discordant, highly expressed genes in one breast
cancer line, digital PCR made the long-read-specific major isoform the most
abundant every time [@chen2025sgnexbenchmark]. Those 13 had been shortlisted
by the authors. That benchmark shares four names with the consortium's author
line, and its first and last authors wrote one compared quantifier's paper.

## SQANTI filters as an inclusion rule {#sec-filtering}

Why a filter is wanted at all belongs to @sec-artifacts and
@sec-internal-priming. For a catalogue, it is an admission rule with published
costs. Applied to a 16,104-transcript mouse neural PacBio transcriptome, a
combined machine-learning and intra-priming filter removed 4,134 novel
transcripts, leaving 11,970. The novel-not-in-catalog share of the
transcriptome fell from 14 to 2 per cent [@tardaguila2018sqanti].

The classifier's training labels came out of the annotation it was built to
extend. Full splice matches were the positive set, novel-not-in-catalog
transcripts with a non-canonical junction the negative one. On one line the
authors call that a best guess at which transcripts are real, and also their
ground truth [@tardaguila2018sqanti]. Two accuracies follow, and they are not
two readings of one number. The classifier reached an area under the curve of
99.54 per cent on a held-out fifth of its own label set. On a separate
PCR-assayed set withheld from training it reached 82.41 per cent
[@tardaguila2018sqanti]. It beat the two rules compared with it, both drawn
from the earlier literature, the winner being the evaluating group's own. Of
597 novel non-canonical junctions, 543 did have supporting Illumina reads, and
16 transcripts whose junctions were canonical throughout failed to amplify
[@tardaguila2018sqanti]. Those short reads are not independent of the long
reads they check, one cDNA preparation having built both libraries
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

One tool makes the dial explicit and states what makes it readable. Its novel
discovery rate is the fraction of unannotated transcripts among all scoring at
least as high, so 0.1 means at least 90 per cent of those are annotated
[@chen2023context]. Treated as a ceiling on that rate, the figure
holds only if reference annotations are assumed complete. That paper is a
preprint, and the circularity it names is this section's. A threshold
calibrated on an annotation's completeness cannot show that annotation to be
incomplete.

## Novel isoforms taken to PCR {#sec-validation}

The assays behind this chapter's novel-isoform rates chose their targets. The
consortium calls its own selection semi-systematic. Isoforms were binned by
detection frequency across pipelines and preparations, and the selection then
favoured isoforms above 10 TPM and those carrying distinguishable sequence
[@pardopalacios2024lrgasp]. The human experiment rests on 178 target regions
from three prioritised comparison groups [@pardopalacios2024lrgasp]. Abundance
then correlated with validation rate in each of the two groups for which a
correlation is given. So the rates in @sec-lrgasp cannot be carried to all
reported novel isoforms. In the third group every isoform found frequently on
both platforms validated, though the consortium says its small sample limits
general conclusions [@pardopalacios2024lrgasp].

A second experiment stratified rather than prioritised. Its 67 transcripts
were chosen to span the structural categories, so the sample's class
proportions bear no relation to the transcriptome's. Validation fell with
structural novelty across it, all 23 full splice matches amplifying against 8
of 12 novel-in-catalog, 1 of 3 fusions and 6 of 30 novel-not-in-catalog
[@tardaguila2018sqanti]. Those four class sizes add to 68 against the stated
total of 67, and that addition is this book's own. Nine more amplified under
oligo(dT) priming but not with random hexamers at a raised temperature, which
those authors read as possible artefacts.

The validation with no reference annotation names its selection openly: seven
immune-pathway genes picked by eye. Every isoform validated at the five genes
carrying few predicted models, and about half of the targets at the two with
many [@pardopalacios2024lrgasp]. The methods count that set differently, as
two genes picked because one isoform had been called consistently and six
picked for immunity and for varying isoform number
[@pardopalacios2024lrgasp]. The paper carries both counts, and the two pairs
of genes are described in opposite terms, one for agreement and one for
variation. A set assembled partly because the pipelines already agreed is a
weak place to read a rate.

## What a reference annotation is for {#sec-what-a-reference-is-for}

Depth alone could inflate reference transcript sets by millions of models,
annotators and benchmarking authors warn jointly in a Perspective, which turns
the question from whether novel transcripts are real into what a reference
annotation is for [@monzo2025challenges]. Its three authors are not outside
observers. One is the last-named author of the release paper this chapter
cites for that project's own totals, and two are on the author line of the
long-read method assessment it cites elsewhere [@monzo2025challenges], which
are @sec-gencode and @sec-curation-audit. The question arrives from inside the
projects whose rules the chapter has been reading.

No single annotation serves every use, those authors argue. A comprehensive
set helps transcript identification and gene-level read assignment, while for
isoform-level work they expect it to hurt, by spreading one gene's counts over
isoforms that differ only slightly or by giving reads to isoforms the sample
does not express; they suggest a minimal reference may do better there, and
cite no measurement for that cost [@monzo2025challenges]. Where a locus
carries coding sequences in several frames, one genomic position can be
assigned several consequences at once, so the same variant can be called
synonymous, non-synonymous or loss-of-function according to what is annotated
there [@monzo2025challenges]. The other side of that ledger is a class of
finding a minimal annotation forfeits. Deep intronic variants, over 100 base
pairs from the nearest boundary, may be missed altogether by routine pipelines
or found and then set aside, and those authors suggest that annotating rarely
used exons and splice sites may bring out a possible role for them
[@monzo2025challenges]. What has been measured sits in @sec-which-annotation
and @sec-reads-astray, and in @sec-surplus-models the arm answering this
question is the designed over-annotation test rather than the larger arm,
which prices transcription an annotation lacks.

Their own answer is not a reference per use but inclusion with labels.
Annotation should aim to capture every transcript structure and coding
sequence, every transcription start and polyadenylation site,
haplotype-specifically across a pangenome, and a maximally inclusive set must
then be maximally labelled so that users can subset it for their own analysis
[@monzo2025challenges]. They argue against exclusion on two grounds, that it
assumes a knowledge of which transcripts are real the field does not have and
that it is not future-proof against new biology, new methods and new tools
[@monzo2025challenges]. Their precedent is the annotation made when the human
genome was first sequenced, which recorded decay targets, intron-retaining
transcripts and pseudogenes before their relevance was understood, and which
they argue was vindicated [@monzo2025challenges].

Choosing between those two answers would take a body of evidence standing
outside both, and this chapter has not read one. Most of the comparisons it
rests on are not independent of the things compared. A group scores its own
product (@sec-gencode-refseq), and a benchmark's winning annotation ships as
the default of the toolkit that benchmark ran in (@sec-reads-astray). A cohort
is drawn from donors who sit in the reference genome and in the variant panels
it is read against (@sec-ancestry). A classifier takes its training labels
from the annotation it was built to extend (@sec-filtering). The recount
putting one catalogue in agreement with the other two came from a group that
contributes to it (@sec-readthrough). In a field with two annotation projects
and a few dozen laboratories, that is near-constant rather than scandalous,
and the near-constancy is what costs the chapter its arbiter. Of its
head-to-head comparisons of two reference annotations, one has an address
block naming neither project (@sec-variant-annotation), and one is all there
is. The answer on offer here comes from inside the projects as well. So the
choice between a reference per use and one maximally labelled set is not
settled by anything read here, and this chapter does not settle it.

What the evidence does support is narrower. A reference per use means deciding
in advance what each use will need, and every rule read in this chapter was
written that way, which is why its counts came out as policy rather than as
measurement. Labelling does not escape that, and the proposal is a proposal
rather than a result. What it does is leave the rule where a reader can find
it, which is the most a catalogue can offer a use its builders did not
foresee. Most of the tree of life has no catalogue to argue with
(@sec-outside-human). For the species that do have one, what a reference
annotation is for is to carry its own rule in the open.
