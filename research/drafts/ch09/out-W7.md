## A novel count is a reporting choice {#sec-reporting-choices}

A deep Nanopore survey sequenced twelve post-mortem aged human frontal cortex
samples, six from Alzheimer cases and six from controls. Sequencing depth was a
median of 35.5 million aligned reads each. Requiring a median above one count
per million
across the twelve, it counted 28,989 expressed isoforms
[@aguzzoliheberle2024cortex]. The same threshold decides what the survey calls
new. It observed 1,534 unannotated isoforms of annotated nuclear genes, and put
1,106 of them below the cut-off. The reported catalogue therefore holds 428
high-confidence new isoforms [@aguzzoliheberle2024cortex]. That distance is a
stated reporting choice, not a verdict that the rest were artefacts. Those
authors expect many of the models below their expression cut-off to be real,
and set them aside as low-confidence all the same
[@aguzzoliheberle2024cortex].

Those authors name three reasons for reporting so many fewer novel isoforms
than two earlier long-read surveys. They are the reference database each was
scored against, the discovery tool, and depth with the strictness of the
novelty rule [@aguzzoliheberle2024cortex]. On the first, they locate part of
the disagreement in the age of the release each survey was scored against: the
GTEx long-read survey of @sec-gtex-long-read called novelty against
annotations from 2016. Roughly 50,000 new isoforms have been added to the
annotation since then, those authors state [@aguzzoliheberle2024cortex].
Re-running the GTEx data through their own tool and annotation raised the
overlap between the two catalogues' discoveries by 33.8 per cent. That is a
rise in overlap and not an overlap. Those authors read it as evidence that the
discovery tool is the primary driver of the disagreement between the two
studies [@aguzzoliheberle2024cortex].
Down-sampling their own libraries to a fifth of the reads cut unfiltered
discovery from 1,534 to 490. The reported count fell from 428 to 238
[@aguzzoliheberle2024cortex].

Checked against Ensembl v107 and two other long-read catalogues at once, 297 of
the 428, 69.4 per cent, appeared in none of them. The annotation the discovery
tool produced is an extension of that same release
[@aguzzoliheberle2024cortex]. One class of novelty is absent by construction.
The tool was chosen for precision, and cannot report an isoform differing from
an annotated one only at its start or end site [@aguzzoliheberle2024cortex]. Taken
to independent data, 98.8 per cent of the 428 had at least one uniquely mapping
read in either five GTEx long-read cortex samples or 251 short-read cortex
samples. Only 69.6 per cent had at least a hundred such reads. The 267
high-confidence transcripts at previously unannotated gene bodies did worse at
both thresholds, over 94.4 and over 44.2 per cent
[@aguzzoliheberle2024cortex]. Their discoverers decline to say those gene
bodies mean anything. Those authors write that whether they are biologically
meaningful or noise is not known, and read the lower rate as a possible sign of
ageing [@aguzzoliheberle2024cortex].

## One cardiac atlas prices its curation rule {#sec-curating-an-atlas}

A cardiac long-read atlas, reported as a preprint, sequenced six human left
ventricles on PacBio HiFi for about 2.4 million full-length non-chimeric reads.
Classified against GENCODE v43 with SQANTI3, the collapsed models gave an
initial catalogue of 62,673 isoforms before curation. Curation kept 48,232 of
those, 77.0 per cent, and the atlas publishes what the rule cost by class
[@ye2026heartisoforms]. Retention was 100 per cent for full splice matches,
78.9 per cent for novel-in-catalogue models, 44.2 per cent for
novel-not-in-catalogue and 41.1 per cent for incomplete splice matches
[@ye2026heartisoforms].

Reproducibility is reported by class against the six donors, who are the whole
cohort. The share of isoforms seen in only one donor ran from 6.1 per cent of
full splice matches to 9.7 and 11.2 per cent of the two novel classes
[@ye2026heartisoforms]. Those authors flag a circularity in that measurement.
Some 1,405 novel isoforms were readmitted partly for having been detected in at
least two of the six donors. Those authors say that criterion may have raised
the reproducibility rates they report for the novel classes, by a modest amount
[@ye2026heartisoforms].

Six donors was too small to establish population-level expression, those
authors state. So the atlas's 18,637 non-full-splice-match isoforms went to an
independent cohort of 366 left-ventricular short-read samples
[@ye2026heartisoforms]. Of the 9,014 isoforms carrying at least one junction
absent from GENCODE v43, 81.7 per cent had every novel junction supported in
that cohort. The bar was at least three short reads in at least three samples.
Quantified in the same cohort against GENCODE v43 plus the atlas, 43.8 per cent
of the 18,637 reached 1 TPM in at least a tenth of samples. The comparator is
72 per cent for the atlas's annotated full splice matches
[@ye2026heartisoforms]. Fold changes for dilated cardiomyopathy against
non-failing heart agreed weakly between two independent cohorts, across all
51,741 transcripts testable in both, at Pearson 0.30 and Spearman 0.43. Among
the 626 called
differentially expressed in both the correlation was 0.85, a set selected twice
for significance [@ye2026heartisoforms]. The same 48,232 isoforms also become
32,703 entries, 32 per cent fewer, if the counting unit is the intron chain,
because the rest of the diversity is alternative 5' and 3' ends
[@ye2026heartisoforms]. That is a change of unit and not a loss of isoforms.

## Second platforms and second donors {#sec-second-platform}

The reproduction figures below come from a second donor, a second protocol on
the same specimens, a second platform on the same samples, and orthogonal
assays in other samples. Where a study reports by structural class, the rate
falls as the structure gets further from the annotation.

The TRAILS immune atlas catalogued 159,369 isoforms across 29 human immune cell
subsets from peripheral blood [@inamo2024trails]. All of it comes from one
healthy donor, and those authors publish their own ceiling. A single
independent PBMC sample from a second individual reproduced 85.0 per cent of
the isoforms expressed in PBMC. It reproduced 30.6 per cent of the catalogued
isoforms across all cell types [@inamo2024trails]. The denominators differ, the
isoforms expressed in PBMC against the whole atlas. That gap is why the
resource ships as both an exploratory and a validated set.

In the renal carcinoma catalogue of @sec-novel-fraction, PCR-cDNA Nanopore
reads mapped 26,834 novel isoforms. Direct-RNA sequencing of the same specimens
mapped 14,544 of them, and direct RNA from a renal carcinoma cell line 13,336.
That leaves 10,645, under 40 per cent, detected in all three datasets
[@lee2024ccrcclongread]. The two protocols differ on the property the test
turns on. Full-length transcripts were a median 25.95 per cent of aligned
PCR-cDNA reads and 7.6 per cent of aligned direct-RNA reads
[@lee2024ccrcclongread].

A cortex Iso-Seq catalogue ran seven donors, three fetal and four adult. It
called 11,913 of its 32,745 full-length transcripts of annotated genes novel
against GENCODE v31, or 36.4 per cent [@leung2021cortex]. Of those, 53.78 per
cent came back when a subset of the same samples was sequenced on Nanopore at
40.7 million reads. Junctions and whole models do not reproduce at one rate.
Matched short reads corroborated 99.4 per cent of the catalogue's unique human
splice junctions, far above that transcript figure [@leung2021cortex]. Novel
models also show end support, 80 per cent within 50 base pairs of a FANTOM5
CAGE peak, against 78.5 per cent catalogue-wide. The corroborating datasets are
small, three human short-read samples and two human Nanopore ones
[@leung2021cortex]. In the study's mouse arm, over half the isoforms robustly
detected on the long-read platform did not come back out of a short-read
assembly scaffolded on them [@leung2021cortex].

Short reads were run on 29 of the same 30 breast samples of
@sec-novel-fraction. Above 0.5 FPKM they detected 89 per cent of that
catalogue's already-annotated isoforms, 62 per cent of its novel-in-catalogue
isoforms and 41 per cent of its novel-not-in-catalogue isoforms
[@veiga2022breast]. The first of the three is the baseline for the other two,
measured in the same experiment at the same cut-off. About 80 per cent of that
catalogue's novel isoforms were
validated by at least one of three orthogonal assays measured in independent
samples, open chromatin, capped 5' ends and 3' ends [@veiga2022breast]. Any one
of the three counts, so that figure cannot be set beside the 62 and the 41.

## The annotation records who was sequenced {#sec-ancestry}

A diverse-ancestry long-read cohort shows how much of a catalogue's content
depends on who was sequenced. It rests on 43 lymphoblastoid cell lines from
eight populations, four to six per population. Sequencing was on Nanopore after
CapTrap enrichment for complete molecules, with 8 to 24 million high-quality
reads retained per sample [@clavellrevelles2025ancestry]. Of the 43 donors, 30
come from the 1000 Genomes Project and 6 appear in the human pangenome
[@clavellrevelles2025ancestry]. A cohort assembled that way is not independent
of the reference resources whose bias it measures.

Four discovery tools were merged on intron-chain identity, three of them guided
by GENCODE v47 and one annotation-agnostic. Filters whose stringency varies
with gene biotype and structural class then discarded 59 per cent of the
resulting 380,519 unique models, leaving 155,875
[@clavellrevelles2025ancestry]. Scored against GENCODE v47, 73.5 per cent of
the survivors were already annotated, which is how the catalogue's 41,297 novel
models are arrived at. It also holds 31,097 transcripts absent from the GTEx,
ENCODE4 and CHESS3 catalogues [@clavellrevelles2025ancestry]. Spike-in
transcripts put a floor under apparent novelty in the same experiment. Of the
synthetic-control reads, 78.3 per cent matched a spike-in intron chain exactly.
Another 5.5 per cent showed novel splicing patterns, which those authors
attribute to sequencing error rather than to biology
[@clavellrevelles2025ancestry]. That floor is per read rather than per model.

A transcript counted as population-specific when it had been discovered in at
least two samples of exactly one population, which gave 2,419 transcripts, 1.55
per cent of the catalogue [@clavellrevelles2025ancestry]. The gap they expose is
not ancestry-neutral: those found only in European samples were enriched for
already-annotated structures, and those found only in non-European samples for
novel ones [@clavellrevelles2025ancestry]. That is a direction of enrichment,
with no effect size attached. Those authors report that the enrichment survived
equalising
read depth, survived scoring against RefSeq instead of GENCODE, and survived a
change of filtering strategy [@clavellrevelles2025ancestry]. That second check
controls for one annotation project's curation history. Five of the ten names
on the cohort's author line appear on the author line of the release paper this
chapter cites in @sec-gencode for that project's own figures. Two of the ten
are on the author line of the long-read collection of @sec-encode4, against
which the cohort is compared [@clavellrevelles2025ancestry]. The rescoring and
that comparison are therefore not outside tests of those two resources.

Part of the gap is in the genome and not the annotation. For the 30 samples
with phased genotypes, reads were mapped to two personalised versions of GRCh38
carrying each haplotype's own variants, rather than to GRCh38 itself. That
yielded a median of 361 extra
transcripts, 0.83 per cent, and 496 extra splice junctions, 0.55 per cent,
counted per haplotype and per sample [@clavellrevelles2025ancestry]. A second
figure from the same comparison is counted differently, 607 extra at 3.6 per
cent. It counts per sample across both personalised assemblies, and covers only
transcripts with novel splicing. It does not share a unit with the two before
it, and is not a rise in them [@clavellrevelles2025ancestry]. The gain was
largest in African-ancestry samples. For a median of 44.4 per cent of the novel
junctions found only with a personalised genome, those authors could attribute
non-discovery on GRCh38 to alternative alleles. Those alleles sat in a splice
site, or within 10 bases of one [@clavellrevelles2025ancestry].
