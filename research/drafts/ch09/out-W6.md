## Discovery and quantification pull apart {#sec-quant-vs-id}

Chapter 5 reads quantification as apportioning rather than counting
(@sec-quantification). What the catalogue adds to that is a ceiling. In one
assessment, whose own setup @sec-outside-benchmarks reads, all seven methods
that accept a reference annotation performed better as the completeness of the
supplied annotation rose [@su2024assessment]. On nanopore data the sensitivity
ranking crossed over at about 40 per cent completeness. Discovery buys part of
that completeness back. One tool's own authors tested the two jobs against each
other on spike-ins from whose annotation entries had been struck, and allowing
discovery let abundance be estimated for the missing isoforms and reduced the
overall estimation error [@chen2023context]. More sensitive discovery raised
the number of false positive transcripts. Extending a reference that way did
not degrade the quantification of transcripts already in it, but the two arms
of that test differ [@chen2023context]. Those authors say their results suggest
steadiness rather than closeness to the truth, with repeated analyses of one
dataset agreeing better with each other inside the tool's own pipeline.
Quantification-only tools given those annotations returned less error on the
annotated set. Both results were read as a preprint, and the entries were
struck on purpose, so what is priced is filling a deliberate gap.

On simulated data, the consortium exercise of @sec-lrgasp gave a short-read
quantifier an annotation it calls inaccurate [@pardopalacios2024lrgasp]. That
quantifier returned a mean normalised root-mean-square error 2.74 times that of
the long-read-based tools, and 3.27 times its own error under an accurate
annotation. What was done to that annotation is stated neither there nor in the
simulation methods. So the factors are a direction and not a penalty. Nor are
the two factors one comparison: the long-read results arrived as submitted
datasets, while the short-read comparator was the authors' own control
[@pardopalacios2024lrgasp]. The catalogue supplied also moves attribution
within a gene. Mouse short-read libraries were quantified against the full
RefSeq annotation of about 160,000 transcripts and against an 11,970-transcript
curated sample-specific set [@tardaguila2018sqanti]. The most-expressed
transcript was the same for 3,976 genes and a different one for 1,433. The tool
behind this chapter's worked discovery threshold (@sec-filtering) shares four
of its eight names with the consortium exercise's author line
[@chen2023context].

## The ENCODE4 long-read collection {#sec-encode4}

ENCODE4's long-read collection is read here as a preprint. It rests on 264
PacBio libraries from 81 human and mouse tissue or cell-line samples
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
two standards inside one collection. They were filtered to a target replication
rate of 95 per cent in samples that had replicate libraries, and to a median
cutoff in samples that did not [@reese2023encode4]. The step that corrected
those ends also made transcripts, splitting one exon-junction chain into
several isoforms wherever it mapped to more than one start and end site
[@reese2023encode4]. A splice-against-ends comparison counted over transcripts
produced that way is partly circular.

Novel genes were treated more conservatively than novel isoforms. Requiring at
least one reproducible splice junction and one spliced isoform at 1 TPM or
above left 214 candidate novel genes in human and 96 in mouse
[@reese2023encode4]. Those stand against the 20,716 human and 18,971 mouse
annotated polyadenylated genes that passed the same criteria. Those authors
state them as less than 1.0 per cent in human and 0.5 per cent in mouse. Both
counts are attached by those authors to the sequencing depth they had
[@reese2023encode4]. Of the protein-coding genes counted across the panel, 73.0
per cent had two or more different predominant transcripts over it, the
predominant one being a gene's most highly expressed transcript within a given
sample [@reese2023encode4]. That denominator is given only as protein-coding
genes. Whether it is every annotated gene, or only those where a predominant
transcript was resolved, is not said. The same quantity is 74 per cent in the
paper's own abstract. The assumption named before all of it is that genomics
and medical genetics need consider only a single representative transcript per
gene, or at most a few, with the MANE project cited as the instance
[@reese2023encode4].

## Two counts for one GTEx survey {#sec-gtex-long-read}

One long-read survey of GTEx material carries two headline counts. The
peer-reviewed version reports just over 70,000 unannotated transcripts of
already-annotated genes, from 88 Oxford Nanopore samples of GTEx tissues and
cell lines [@glinos2021transcriptome]. The preprint of the same work puts the
count at 98,372 from those same 88 samples [@glinos2021transcriptome]. Those
authors attribute its being larger than earlier studies' counts to their sample
size and tissue diversity. Neither figure is usable without its version
attached. The published abstract states neither a detection threshold nor the
annotation release the comparison was made against [@glinos2021transcriptome].
It gives the sample figure with no count of the tissues or donors behind it. It
reports protein expression validated for 10 per cent of the novel transcripts,
with no denominator or expression threshold [@glinos2021transcriptome]. The
preprint is specific where that abstract is not. In it 127,478 transcripts were
quantified across 27,461 genes, 77 per cent of them carrying intron chains that
matched nothing in GENCODE v26 [@glinos2021transcriptome]. Intron retention was
enriched among that novel set at an odds ratio of 3.8, by those authors' own
calculation.

Scored against another catalogue rather than an annotation, the preprint
recovered 46 per cent of the 33,984 transcripts an earlier Nanopore study had
defined in the GM12878 cell line [@glinos2021transcriptome]. Of those, 4,584
were transcripts it also called novel against GENCODE v26. That comparator
holds 33,984 transcripts from one cell line, and the overlap is reported in
that direction alone, with nothing on the share of the GTEx set that the
comparator holds [@glinos2021transcriptome]. That GM12878 dataset was itself
first circulated as a preprint, whose abstract counts 78,199 high-confidence
isoforms and names neither an annotation release nor an expression threshold
[@workman2019nanopore].

Two more of the preprint's figures bear on inclusion. Across the nine GTEx
tissues with at least five long-read samples each, 55.5 per cent of the highly
expressed novel transcripts were seen in only one tissue above 1 TPM
[@glinos2021transcriptome]. Those authors offer that as something which may
explain their absence from existing annotations. Adding 76,278 of the survey's
transcripts for protein-coding genes to GENCODE v26 changed the most severe
predicted consequence for 0.67 per cent of the variants called from GTEx whole
genomes [@glinos2021transcriptome]. Of those, 18,506 were coding variants,
which is 2.7 per cent on that narrower denominator.

## Novel fractions across the catalogues {#sec-novel-fraction}

Novel fractions get quoted across catalogues as readings of one quantity, and
these four will not allow it. A 30-tissue human Nanopore catalogue built with
ESPRESSO reports 340,149 transcript isoforms [@gao2023espresso]. Of those,
198,509, about 58 per cent, were unannotated, and the alignments were to
GRCh37. Which annotation release the discovery run was given is nowhere stated.
The line reporting those 198,509 attaches no abundance cut-off, and depth ran
from 13.2 to 30.6 million reads a tissue [@gao2023espresso]. Every tissue
yielded more unannotated isoforms than annotated [@gao2023espresso]. The count
tracks depth only as a tendency, with exceptions in both directions.

In a Nanopore catalogue from twelve clear cell renal carcinoma specimens,
SQANTI3 called 19,722 of 54,185 assembled transcripts, 36.5 per cent, full
splice matches to the reference used [@lee2024ccrcclongread]. Some of those
matches differed at one end or at both, which those authors say a broader rule
could count as novel. GffCompare then scored the same assembly against the
Ensembl release 105 that had guided it [@lee2024ccrcclongread]. It put 15,099
models, 28.32 per cent, in its exact-intron-chain-match class, so the known
fraction moves by eight percentage points with the classifier alone
[@lee2024ccrcclongread].

A breast cancer resource covering 30 samples, 26 tumour and four normal, scored
all of them by SQANTI against GENCODE v30 [@veiga2022breast]. Its novel share
ran from 17 to 55 per cent between individual samples, averaging 37 per cent.
Merged, those samples gave 142,514 full-length isoforms, two-thirds of them
novel [@veiga2022breast].

The most recent of the four is a 2026 brain platform, read here as a preprint.
An Oxford Nanopore cDNA workflow was run on ten post-mortem samples of frontal
cortex [@kouam2026salrr]. It reports 31,607 high-confidence isoforms drawn from
10,075 genes, 8,532 of them novel splice variants that GENCODE v49 does not
hold. Its abstract names a stringent step of isoform validation and states no
rule for it. The body keeps an isoform only where its median exceeded one count
per million across the ten samples, a rule taken over by name from the cortex
catalogue of @sec-reporting-choices [@kouam2026salrr]. All ten donors were of
European ancestry, from a single brain and body donation programme, a cohort
shape @sec-ancestry returns to [@kouam2026salrr]. Nor is the catalogue
independent of the population-scale catalogue of @sec-what-novel-means: five of
the seven names on that author line recur on its own line of thirty-four
[@kouam2026salrr].

The four catalogues rest on GENCODE v30, Ensembl release 105, GENCODE v49 and a
release one paper does not name. Only one of those differences is measured
here, the eight points between two classifiers on one assembly.
@sec-what-novel-means takes the same question to the reference, rescoring
transcripts that do not themselves change.
