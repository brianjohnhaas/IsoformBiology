## Catalogues outside human {#sec-nonhuman}

Outside human the same shape appears from a lower starting point
[@halstead2021bovine]. One multiplexed Nanopore run across 32 bovine tissues
returned 31,824 loci and 99,044 transcript isoforms [@halstead2021bovine]. Of
those isoforms, 21 per cent matched a reference transcript exactly and 61 per
cent were novel isoforms of known genes [@halstead2021bovine]. A chicken
catalogue covering 19 tissues reports 55,382 filtered transcripts out of
74,665 predicted [@guan2022chicken]. Three GffCompare classes its authors call
potential artefacts were dropped, and every other class was trimmed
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
paper and counts a different thing from the 61 per cent above. The chicken
paper's authors offer four candidates, few samples, possible RNA degradation,
low depth, and the cattle reference being better annotated [@guan2022chicken].
Their own average was near 300,000 reads a sample [@guan2022chicken].

That catalogue also reports the complement: about 20 per cent of the loci in
the Ensembl reference went undetected across its 19 tissues
[@guan2022chicken]. Scored against other catalogues, it matched over 89 per
cent of an earlier chicken study's novel transcripts [@guan2022chicken]. Over
80 per cent of its own long non-coding RNAs matched a short-read catalogue
from 364 chicken transcriptomes [@guan2022chicken]. Complete and partial
matches are counted together in both, so neither counts transcripts recovered
[@guan2022chicken]. The two also run in opposite directions. One comparison
the paper could not make at all: an earlier PacBio chicken annotation was not
available to it [@guan2022chicken].

Two annotations of one genome can agree on loci and barely at all on
transcripts. A long-read manatee annotation was compared with the short-read
NCBI one in both directions [@paniagua2025evidencedriven]. It matched 35.11
per cent of NCBI transcripts exactly by intron chain, and 24.11 per cent the
other way [@paniagua2025evidencedriven]. Yet 85.7 per cent of the long-read
transcripts and 90.2 per cent of the NCBI ones fell in loci present in both
[@paniagua2025evidencedriven]. Each also held loci the other lacked, 4,906
unique to the long-read annotation against 2,225 to the NCBI one
[@paniagua2025evidencedriven].

## Novel means absent from one chosen reference {#sec-what-novel-means}

Novel is not a property of a transcript. It is a relation between a transcript
and the one reference it was scored against. Change the reference and the
answer changes, while the transcript does not.

A 2026 preprint indexes long-read alignments from 1,007 public human
transcriptomes, 603 PacBio and 404 Nanopore, across 37 tissue contexts
[@zheng2026isopedia]. Recurrence across samples, not presence in a reference,
is its unit of evidence [@zheng2026isopedia]. That circularity is the
preprint's own argument [@zheng2026isopedia]. Novelty defined against an
evolving annotation is circular, because a transcript can be called novel
purely for not yet having been curated into a release [@zheng2026isopedia].
The measurement behind that argument scores one individual's assemblies twice,
unchanged. Against GENCODE V49 the novel fractions were 26.7 per cent for
PacBio, 45.54 for Nanopore and 45.54 for Illumina [@zheng2026isopedia].
Against RefSeq Release 110 the same sets gave 42.86, 51.55 and 50.51 per cent,
so one figure moved by 16 percentage points [@zheng2026isopedia]. Scored
against the population of 1,007 datasets instead, the novel fraction fell to
between 1.98 and 4.84 per cent [@zheng2026isopedia]. Those authors put that at
a 9.41- to 13.48-fold reduction against GENCODE V49 and a 10.44- to 26.04-fold
one against RefSeq Release 110, two ranges because two references
[@zheng2026isopedia]. All six fractions were measured on assemblies guided by
one of those references, so the comparison is not reference-free
[@zheng2026isopedia]. These are preprint figures, and the population index is
those authors' own.

Of GENCODE's 280,000 transcript records 77.92 per cent were re-observed in
those datasets, and of RefSeq's 201,189 records 70.88 per cent
[@zheng2026isopedia]. The two share only 61,458 identical transcripts, 21.95
per cent of GENCODE and 30.55 per cent of RefSeq [@zheng2026isopedia]. Those
authors also report the published range, between 20 and 70 per cent of
transcripts in RNA sequencing studies labelled novel, which they attribute to
incomplete annotations [@zheng2026isopedia]. A novel count with no reference
named is not a result but half of one.

## LRGASP: length for structure, depth for abundance {#sec-lrgasp}

The community exercise is the closest thing this chapter has to an
arbitration. Participants worked from one shared body of over 427 million long
reads in human, mouse and manatee [@pardopalacios2024lrgasp]. The design was
published in advance as a Registered Report, and scoring was done by
organisers who had submitted no predictions [@pardopalacios2024lrgasp].
Libraries with longer and more accurate reads gave more accurate transcript
structures, while greater depth gave better abundance estimates
[@pardopalacios2024lrgasp]. The recommendations name different library types
for the two goals rather than one best choice [@pardopalacios2024lrgasp]. That
trade is a property of the platforms as much as of the catalogues, and chapter
5 treats it there (@sec-platforms).

Its novelty figures are awkward for any catalogue reporting a novel count. In
one human cell line nearly 280,000 novel isoforms were reported in total
[@pardopalacios2024lrgasp]. Novel there means novel against the reference sets
the next section lays out [@pardopalacios2024lrgasp]. Only 743 were called
consistently across pipelines, and 242,125 were seen by one or two
[@pardopalacios2024lrgasp]. Poor reproducibility did not make those calls
false. Targeted PCR validated all the consistently detected novel isoforms, 90
per cent of poorly reproducible novel-in-catalogue ones and 50 per cent of
novel-not-in-catalogue ones [@pardopalacios2024lrgasp]. Those are not rates
for novel isoforms at large, and @sec-validation holds that experiment and how
its targets were chosen. De novo submissions on the same mouse sample reported
between roughly 20,000 and 150,000 transcripts, and on the manatee sample
between roughly 2,000 and 500,000 [@pardopalacios2024lrgasp].

Two things bound how much of this arbitrates anything. The consortium states
that it did not evaluate long-read mapping methods at all, because every tool
used minimap2 [@pardopalacios2024lrgasp]. Each participant submitted one set
of predictions per dataset, configured as they saw fit
[@pardopalacios2024lrgasp]. Submitters also chose which modalities to enter
and many entered a subset, which the consortium says left the data unbalanced
for evaluating methods [@pardopalacios2024lrgasp]. Several prominent tools did
not participate or arrived later, and the stated continuation is the
OpenEBench platform [@pardopalacios2024lrgasp]. The second bound is on the
scoring: structural categories for the reference-based challenge came from
software whose own paper calls itself that benchmark's evaluation engine
[@pardopalacios2024sqanti3]. Five of its authors appear on the consortium's
author line, and two of those five on the later study reusing the consortium's
data [@pardopalacios2024sqanti3].

## Four reference sets stood in for truth {#sec-benchmark-truth}

Where there is no truth a benchmark builds one, and this one built four. Two
of the four were the Lexogen SIRV-Set 4 spike-in panel and the comprehensive
GENCODE annotation at v.39 for human and v.M28 for mouse
[@pardopalacios2024lrgasp]. Two were made for the exercise, transcripts at
undisclosed genes manually annotated by GENCODE from the consortium's own long
reads, and simulated Nanopore and PacBio reads [@pardopalacios2024lrgasp].
Each carries a limit the consortium states itself. The panel is of limited
complexity, and its annotation was known to the submitters whose tools were
scored on it [@pardopalacios2024lrgasp]. The consortium says that benchmark
may be biased and cannot evaluate new transcript predictions, which is its
reason for adding simulated data with undisclosed novel transcripts
[@pardopalacios2024lrgasp]. The simulators reproduce only some biases of the
sequencing technologies, and none of the biases of library preparation
[@pardopalacios2024lrgasp]. In the scenario scored against GENCODE, which the
consortium calls the real dataset scenario, it says the ground truth is not
entirely known [@pardopalacios2024lrgasp]. That is reported as partially
mitigated by the hand-annotated subset that @sec-curation-audit holds, and by
PCR of a small set [@pardopalacios2024lrgasp]. Exhaustive validation of the
real data is stated to be impossible [@pardopalacios2024lrgasp].

The panel's own long unspliced members carry no splice sites, so low precision
on them is read as false variability at transcript start and end sites
[@pardopalacios2024lrgasp]. Averaged over protocol-platform combinations,
33.01 per cent of ERCC controls were detected above zero TPM, against 82.17
per cent of the regular spike-in variants [@pardopalacios2024lrgasp]. The
consortium puts that down to low ERCC expression [@pardopalacios2024lrgasp].
Quantification tools disagreed about how much of the panel was there at all,
reporting between 28 and 136 spike-in transcripts above zero TPM in the same
data [@pardopalacios2024lrgasp].

## Benchmarks outside the consortium {#sec-outside-benchmarks}

Benchmarks run outside the consortium met the absence of truth in four
different ways, and the groups that answered were not disinterested. The first
two ways are in one paper, and both run through synthetic standards. The
spliced synthetic standards called sequins bear no homology to natural
reference genomes, and align instead to loci on an artificial in silico
chromosome [@splicedsynthetic2016sequins]. One nanopore benchmark, read here
as a preprint, hid truth in that annotation rather than finding it
[@dong2022benchmarking]. Forty isoforms were removed at random, and tools were
asked to recover them from downsampled data [@dong2022benchmarking]. On the
real human transcripts the authors state there is no truth, because the
differentially expressed transcripts between the two cell lines are not
annotated [@dong2022benchmarking]. Sensitivity and precision came instead from
the internal consistency of a series of in silico mixtures
[@dong2022benchmarking]. False discovery and true positive rates were computed
only on the spike-ins [@dong2022benchmarking]. By its own reference list, that
paper's author line includes authors of two of the five differential
transcript expression tools it compares [@dong2022benchmarking]. It names
those two among the best of the five, and declares no competing interests
[@dong2022benchmarking].

A third answer was a simulator of the group's own, so the truth set came from
the people doing the scoring [@su2024assessment]. They varied read depth,
isoforms per gene, read completeness, error rate and the reference
annotation's completeness, simulating on the Caenorhabditis elegans genome
under six error models [@su2024assessment]. The experimental half of that
benchmark rests on twenty-five long-read datasets in four species
[@su2024assessment]. For those the authors state the ground truth is not known
[@su2024assessment]. The methods' outputs are therefore laid alongside one
another, each species judged against whichever annotation is most used for it
[@su2024assessment].

The fourth answer is to rank on proxies. Against known spike-in concentrations
the long-read quantification tools tested agreed moderately with the truth, at
a Pearson correlation of about 0.70 [@wissel2026kinnexbenchmark]. The matched
Illumina data reached about 0.88 [@wissel2026kinnexbenchmark]. Beyond the
spike-ins those authors state that no ground truth of endogenous transcripts
is available, and that the panel does not reflect the human transcriptome's
complexity [@wissel2026kinnexbenchmark]. Five quantification tools were
therefore ranked on two proxies, the fraction of raw reads turned into counts
and the reproducibility of differential-expression calls between two methods
[@wissel2026kinnexbenchmark]. That comparison's affiliation block lists
Pacific Biosciences of Menlo Park, maker of one of the platforms compared,
beside academic institutions [@wissel2026kinnexbenchmark]. Its last author is
on the consortium benchmark's author line [@wissel2026kinnexbenchmark].

These designs do not arbitrate this chapter's disagreements so much as show
why they persist. Where there is truth it is artificial, 78 gene loci encoding
164 isoforms on a chromosome that does not exist
[@splicedsynthetic2016sequins; @mehrotra2020sequins]. Where there is
complexity, each of these papers says in its own words that the truth is not
known [@dong2022benchmarking; @su2024assessment; @wissel2026kinnexbenchmark].
