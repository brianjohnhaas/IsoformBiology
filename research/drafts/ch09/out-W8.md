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
near 300,000 reads a sample [@guan2022chicken].

It also reports the complement: about 20 per cent of the loci in the Ensembl
reference went undetected across its 19 tissues [@guan2022chicken]. Scored
against other catalogues, it matched over 89 per cent of an earlier chicken
study's novel transcripts [@guan2022chicken]. Over 80 per cent of its own long
non-coding RNAs matched a short-read catalogue from 364 chicken transcriptomes
[@guan2022chicken]. Complete and partial matches are counted together in both,
so neither counts transcripts recovered [@guan2022chicken]. The two also run in
opposite directions. The paper also names a comparison it could not make, with
an earlier PacBio chicken annotation that was not available to it
[@guan2022chicken].

Two annotations of one genome can agree on loci and barely at all on
transcripts. Reciprocal comparison of a long-read manatee annotation against
the short-read NCBI one matched 35.11 per cent of NCBI transcripts exactly by
intron chain, and 24.11 per cent the other way [@paniagua2025evidencedriven]. Yet 85.7 and 90.2
per cent of each side's transcripts fell in loci present in both
[@paniagua2025evidencedriven]. Each also held loci the other lacked, 4,906
against 2,225 [@paniagua2025evidencedriven].

## Novel means absent from one chosen reference {#sec-what-novel-means}

Novel is not a property of a transcript. It is a relation between a transcript
and the one reference it was scored against. Change the reference and the
answer changes, while the transcript does not.

A 2026 preprint indexes long-read alignments from 1,007 public human
transcriptomes, 603 PacBio and 404 Nanopore, across 37 tissue contexts
[@zheng2026isopedia]. Recurrence across samples, not presence in a reference,
is its unit of evidence [@zheng2026isopedia]. Its authors name the circularity
plainly: novelty defined against an evolving annotation is circular, because a
transcript can be called novel purely for not yet having been curated into a
release [@zheng2026isopedia]. The measurement behind that argument scores one
individual's assemblies twice, unchanged. Against GENCODE V49 the novel
fractions were 26.7 per cent for PacBio, 45.54 for Nanopore and 45.54 for
Illumina [@zheng2026isopedia]. Against RefSeq Release 110 the same sets gave
42.86, 51.55 and 50.51 per cent, so one figure moved by 16 percentage points
[@zheng2026isopedia]. Scored against the population of 1,007 datasets instead,
the novel fraction fell to between 1.98 and 4.84 per cent [@zheng2026isopedia].
Those authors put that at a 9.41- to 13.48-fold reduction against GENCODE V49
and a 10.44- to 26.04-fold one against RefSeq Release 110, two ranges because
two references [@zheng2026isopedia]. All six fractions were measured on
assemblies guided by one of those references, so the comparison is not
reference-free [@zheng2026isopedia]. That run gave 33,920, 25,061 and 31,426
transcripts from the three platforms, only 8,010 of them shared by all three
[@zheng2026isopedia]. These are preprint figures, and the population index is
those authors' own.

Of GENCODE's 280,000 transcript records 77.92 per cent were re-observed in
those datasets, and of RefSeq's 201,189 records 70.88 per cent
[@zheng2026isopedia]. The two share only 61,458 identical transcripts, 21.95
per cent of GENCODE and 30.55 per cent of RefSeq [@zheng2026isopedia]. Those
authors also report the published range, between 20 and 70 per cent of
transcripts in RNA sequencing studies labelled novel, which they attribute to
incomplete annotations
[@zheng2026isopedia]. A novel count with no reference named is not a result but
half of one.

## LRGASP: length for structure, depth for abundance {#sec-lrgasp}

The community exercise is the closest thing this chapter has to an arbitration.
Participants worked from one shared body of over 427 million long reads in
human, mouse and manatee [@pardopalacios2024lrgasp]. The design was published
in advance as a Registered Report, and scoring was done by organisers who had
submitted no predictions [@pardopalacios2024lrgasp]. Libraries with longer and
more accurate reads gave more accurate transcript structures, while greater
depth gave better abundance estimates [@pardopalacios2024lrgasp]. The
recommendations name different library types for the two goals rather than one
best choice [@pardopalacios2024lrgasp]. Chapter 5 takes that trade as a
property of the technology (@sec-three-axes).

Its novelty figures are awkward for any catalogue reporting a novel count. In
one human cell line nearly 280,000 novel isoforms were reported in total
[@pardopalacios2024lrgasp]. Only 743 were called consistently across pipelines,
and 242,125 were seen by one or two [@pardopalacios2024lrgasp]. Poor reproducibility did not make
those calls false. Targeted PCR validated all the consistently detected novel
isoforms, 90 per cent of poorly reproducible novel-in-catalogue ones and 50 per
cent of novel-not-in-catalogue ones [@pardopalacios2024lrgasp]. Those are not
rates for novel isoforms at large, because validation rate tracked abundance,
and @sec-validation holds the experiment. De novo submissions on the same mouse sample reported between
roughly 20,000 and 150,000 transcripts, and on the manatee sample between
roughly 2,000 and 500,000 [@pardopalacios2024lrgasp]. The consortium read that
as de novo annotation remaining challenging [@pardopalacios2024lrgasp]. Its
advice for building an annotation is procedural: high-quality data, replicates,
orthogonal evidence, a transcript-level filter, and transcripts found by more
than one tool [@pardopalacios2024lrgasp].

Two things bound how much of this arbitrates anything. The consortium states
that it did not evaluate long-read mapping methods at all, because every tool
used minimap2 [@pardopalacios2024lrgasp]. Each participant submitted one set of
predictions per dataset, configured as they saw fit [@pardopalacios2024lrgasp].
Submitters also chose which modalities to enter and many entered a subset,
which the consortium says left the data unbalanced for evaluating methods
[@pardopalacios2024lrgasp]. Several prominent tools did not participate or
arrived later, and the stated continuation is the OpenEBench platform
[@pardopalacios2024lrgasp]. The second bound is on the scoring. Structural
categories for the reference-based challenge came from software whose own paper
calls itself that benchmark's evaluation engine [@pardopalacios2024sqanti3].
Five of its authors appear on the consortium's author line, and two of those
five on the later study reusing the consortium's data
[@pardopalacios2024sqanti3].

## Four reference sets stood in for truth {#sec-benchmark-truth}

Where there is no truth a benchmark builds one, and this one built four. Two
of the four were the Lexogen SIRV-Set 4 spike-in panel and the comprehensive
GENCODE annotation at v.39 for human and v.M28 for mouse
[@pardopalacios2024lrgasp]. Two were made for the exercise, transcripts at
undisclosed genes manually annotated by GENCODE from the consortium's own long
reads, and simulated Nanopore and PacBio reads [@pardopalacios2024lrgasp]. Each
carries a limit the consortium states itself. The panel is of limited
complexity, and its annotation was known to the submitters whose tools were
scored on it [@pardopalacios2024lrgasp]. It says that benchmark may be biased and
cannot evaluate new transcript predictions, which is its reason for adding
simulated data with undisclosed novel transcripts [@pardopalacios2024lrgasp]. The simulators reproduce only some biases of the
sequencing technologies, and none of the biases of library preparation
[@pardopalacios2024lrgasp]. In the scenario scored against GENCODE, which
it calls the real dataset scenario, it says the ground truth is not entirely
known [@pardopalacios2024lrgasp]. That is reported as partially mitigated by
the hand-annotated subset that @sec-curation-audit holds, and by PCR of a small
set [@pardopalacios2024lrgasp]. Exhaustive validation of the real data is
stated to be impossible [@pardopalacios2024lrgasp].

Its long unspliced members carry no
splice sites, so low precision on them is read as false variability at
transcript start and end sites [@pardopalacios2024lrgasp]. On PacBio cDNA data
most tools reached 100 per cent sensitivity on those transcripts, while CapTrap
libraries typically gave lower sensitivity [@pardopalacios2024lrgasp]. Averaged
over protocol-platform combinations, 33.01 per cent of ERCC controls were
detected above zero TPM, against 82.17 per cent of the regular spike-in
variants, which the consortium puts down to low ERCC expression
[@pardopalacios2024lrgasp]. Quantification tools disagreed about how much of
the panel was there at all, reporting between 28 and 136 spike-in transcripts
above zero TPM in the same data [@pardopalacios2024lrgasp].

## Benchmarks outside the consortium {#sec-outside-benchmarks}

Benchmarks run outside the consortium met the absence of truth in four ways,
and three of them had a stake in what they ranked. The spliced synthetic
standards called sequins bear no homology to natural reference genomes, and
align instead to loci on an artificial in silico chromosome
[@splicedsynthetic2016sequins]. A preprint gives the whole panel as 78
artificial gene loci encoding 164 alternative isoforms [@mehrotra2020sequins].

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
[@dong2022benchmarking]. It names those two among the best of the five, and
declares no competing interests [@dong2022benchmarking].

A second group answered the same absence by writing its own simulator. It
varied read depth, isoforms per gene, read completeness, error rate and the
reference annotation's completeness [@su2024assessment]. Those simulations ran
on the Caenorhabditis elegans genome under six error models
[@su2024assessment]. Its experimental half rests on twenty-five long-read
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
calls between two methods [@wissel2026kinnexbenchmark]. That comparison's affiliation block lists
Pacific Biosciences of Menlo Park beside academic institutions, and its last
author is on the consortium benchmark's author line
[@wissel2026kinnexbenchmark].

These designs do not arbitrate this chapter's disagreements so much as show why
they persist. Where there is truth it is artificial and of limited complexity
[@splicedsynthetic2016sequins; @pardopalacios2024lrgasp]. Where there is
complexity, three of these benchmarks say in their own words that the truth is
not known [@dong2022benchmarking; @su2024assessment; @wissel2026kinnexbenchmark].
