## Discovery and quantification pull apart {#sec-quant-vs-id}

Chapter 5 reads quantification as apportioning rather than counting
(@sec-quantification). What the catalogue adds to that is a ceiling. A 2024
assessment of long-read isoform-detection methods scored precision and
sensitivity on reads from a simulator those benchmarkers wrote themselves, run
on the *Caenorhabditis elegans* genome, with the completeness of the reference
annotation one of five settings they varied [@su2024assessment]. All seven
methods that accept a reference annotation performed better as that
completeness rose, and one tool's precision swung more with it than any
other's. On nanopore data the sensitivity ranking crossed over at about 40 per
cent completeness. That makes it a ceiling on detecting isoforms rather than on
quantifying them. Discovery buys part of that completeness back. On spike-ins from
whose annotation entries had been struck, it recovered abundances for the
missing isoforms and cut the overall estimation error [@chen2023context]. More
sensitive discovery raised the number of false positive transcripts. Extending
a reference that way did not degrade the quantification of transcripts already
in it, but the two arms of that test differ [@chen2023context]. Those authors
say their results suggest steadiness rather than closeness to the truth, with
repeated analyses of one dataset agreeing better with each other inside the
tool's own pipeline. Quantification-only tools given those annotations returned
less error on the annotated set. Both results were read as a preprint, and the
entries were struck on purpose, so what is priced is filling a deliberate gap.

On simulated data, given an annotation the LRGASP exercise (@sec-lrgasp)
calls inaccurate, a
short-read quantifier returned a mean normalised root-mean-square error 2.74
times that of the
long-read-based tools, and 3.27 times its own error under an accurate
annotation [@pardopalacios2024lrgasp]. What was done to that annotation is
stated neither there nor in the simulation methods. So the factors are a
direction and not a penalty. Nor are the two factors one comparison: the
long-read results arrived as submitted datasets, while the short-read
comparator was the authors' own control [@pardopalacios2024lrgasp]. Mouse
short-read libraries were quantified against the full RefSeq annotation of
about 160,000 transcripts and against an 11,970-transcript curated
sample-specific set [@tardaguila2018sqanti]. The most-expressed transcript was
the same for 3,976 genes and a different one for 1,433. That smaller
reference is the filtered set @sec-filtering returns to, and the reporting
authors built it with their own tool [@tardaguila2018sqanti]. Applying that
tool's machine-learning and intra-priming filters to their mouse neural
transcript set removed 4134 novel transcripts, leaving what they describe as
their final data set: 9626 known transcripts and 2344 novel ones.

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
individual's assemblies twice, unchanged. Against GENCODE V49 its PacBio
assemblies came out 26.7 per cent novel, and against RefSeq Release 110 the
same set came out 42.86 per cent, so swapping the reference release moved that
figure by 16 percentage points [@zheng2026isopedia]. Scored against the
population of 1,007 datasets instead, the novel fraction fell to between 1.98
and 4.84 per cent across the three sequencing platforms [@zheng2026isopedia].
Those authors put that at a 9.41- to 13.48-fold reduction against GENCODE V49
and a 10.44- to 26.04-fold one against RefSeq Release 110, two ranges because
two references [@zheng2026isopedia]. Both figures come from assemblies that
StringTie built with GENCODE V49 as its guide, so the comparison is not
reference-free [@zheng2026isopedia]. That run gave 33,920, 25,061 and 31,426
transcripts from the three platforms, only 8,010 of them shared by all three
and 8,767 supported by at least two [@zheng2026isopedia]. By this book's own
division the shared set is under a third of any one platform's output, and
under a quarter of the largest. So the catalogue made from one person's RNA is
partly a property of the instrument that read it. These are preprint figures,
and the population index is those authors' own.

Of GENCODE's 280,000 transcript records 77.92 per cent were re-observed in
those datasets, and of RefSeq's 201,189 records 70.88 per cent
[@zheng2026isopedia]. The two share only 61,458 identical transcripts, 21.95
per cent of GENCODE and 30.55 per cent of RefSeq [@zheng2026isopedia]. Those
authors also report the published range, between 20 and 70 per cent of
transcripts in RNA sequencing studies labelled novel, which they attribute to
incomplete annotations [@zheng2026isopedia]. That preprint gives the spread
twice and in two forms, the second as up to 26 to 70 per cent with three
citations attached, which makes plain that both summarise what other groups
have reported rather than anything measured in that work
[@zheng2026isopedia]. A novel count with no reference named is not a result but
half of one.

## The ENCODE4 long-read collection {#sec-encode4}

ENCODE4's long-read collection is read here as a preprint. It rests on
264 PacBio libraries from 81 human and mouse tissue or cell-line samples
[@reese2023encode4]. One inclusion rule stands behind every count it reports:
reads were assigned by TALON against GENCODE v29 for human and vM21 for mouse
[@reese2023encode4]. Reads with half or more adenine in their final 20 bases
were discarded as internal priming. A model was kept only on five remaining
reads across two libraries.

In the human data 206,806 transcripts from polyadenylated genes were detected
at or above 1 TPM [@reese2023encode4]. Of those, 76,469 used an exon junction
chain annotated in neither GENCODE v29 nor v40, about 37 per cent by this
book's own division. Novelty was uneven over the three structural axes
@sec-three-axes sets out. Splice patterns were far more often unannotated than
transcript start or end sites [@reese2023encode4]. The end sites were held to
two standards inside one collection. Samples with replicate libraries were
filtered to a target replication rate of 95 per cent, and samples without to a
median cutoff [@reese2023encode4]. The step that corrected those ends also made
transcripts, splitting one exon-junction chain into several isoforms wherever
it mapped to more than one start and end site [@reese2023encode4]. A
splice-against-ends comparison counted over transcripts produced that way is
partly circular.

Novel genes were treated more conservatively than novel isoforms. One
reproducible splice junction and one spliced isoform at 1 TPM or above left 214
candidate novel genes in human and 96 in mouse [@reese2023encode4]. Those stand
against the 20,716 human and 18,971 mouse annotated polyadenylated genes that
passed the same criteria. Those authors state them as less than 1.0 per cent in
human and 0.5 per cent in mouse. Both
counts are attached by those authors to the sequencing depth they had
[@reese2023encode4]. Of the protein-coding genes counted across the panel, 73.0
per cent had two or more different predominant transcripts
[@reese2023encode4]. That denominator is given only as protein-coding genes.
Whether it is every annotated gene, or only those where a predominant
transcript was resolved, is not said. The same quantity is 74 per cent in the
paper's own abstract. The assumption named before all of it is that genomics
and medical genetics need consider only a single representative transcript per
gene, or at most a few, with the MANE project cited as the instance
[@reese2023encode4].

## Two counts for one GTEx survey {#sec-gtex-long-read}

One long-read survey of GTEx material carries two headline counts. The
peer-reviewed version reports just over 70,000 unannotated transcripts of
already-annotated genes, from 88 Oxford Nanopore samples of GTEx tissues and
cell lines [@glinos2022transcriptome]. The preprint of the same work puts the
count at 98,372 from those same 88 samples, which those authors attribute to
their sample size and tissue diversity [@glinos2021transcriptome]. Neither
figure is usable without its version attached. The published abstract states
neither a detection threshold nor the annotation release the comparison was
made against [@glinos2022transcriptome]. It gives the sample figure with no
count of the tissues or donors behind it, and reports protein expression
validated for 10 per cent of the novel transcripts with no denominator
[@glinos2022transcriptome]. The preprint is specific where that abstract is
not. In it 127,478 transcripts were quantified across 27,461 genes, 77 per cent
of them carrying intron chains that matched nothing in GENCODE v26
[@glinos2021transcriptome]. Intron retention was enriched among that novel set
at an odds ratio of 3.8, by those authors' own calculation.

Scored against another catalogue rather than an annotation, the preprint
recovered 46 per cent of the 33,984 transcripts an earlier Nanopore study had
defined in the GM12878 cell line, 4,584 of them transcripts it also called
novel against GENCODE v26 [@glinos2021transcriptome]. That comparator holds
33,984 transcripts from one cell line, and the overlap is reported in that
direction alone, with nothing on the share of its own set GTEx holds
[@glinos2021transcriptome]. The count it was first circulated
with, in an abstract-only preprint, was 78,199 high-confidence isoforms, under
no stated release or threshold [@workman2019nanopore].

Across the nine GTEx tissues with at least five long-read samples each, 55.5
per cent of the highly expressed novel transcripts were seen in only one tissue
above 1 TPM [@glinos2021transcriptome]. Those authors offer that as something
which may explain their absence from existing annotations. Adding 76,278 of the
survey's transcripts for protein-coding genes to GENCODE v26 changed the most
severe predicted consequence for 0.67 per cent of the variants called from GTEx
whole genomes [@glinos2021transcriptome]. Of those, 18,506 were coding
variants, which is 2.7 per cent on that narrower denominator.

