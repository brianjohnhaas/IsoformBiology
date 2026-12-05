## Novel fractions across the catalogues {#sec-novel-fraction}

Novel fractions get quoted across catalogues as readings of one quantity, and
these four will not allow it. A 30-tissue human Nanopore catalogue built with
ESPRESSO reports 340,149 transcript isoforms [@gao2023espresso]. Of those,
198,509, about 58 per cent, were unannotated, and the alignments were to
GRCh37. Which annotation release the discovery run was given is nowhere
stated. The line reporting those 198,509 attaches no abundance cut-off, and
depth ran from 13.2 to 30.6 million reads a tissue [@gao2023espresso]. Every
tissue yielded more unannotated isoforms than annotated [@gao2023espresso].
The count tracks depth only as a tendency, with exceptions in both directions.

In a Nanopore catalogue from twelve clear cell renal carcinoma specimens,
SQANTI3 called 19,722 of 54,185 assembled transcripts, 36.5 per cent, full
splice matches to the reference used [@lee2024ccrcclongread]. Some of those
matches differed at one end or at both, which those authors say a broader rule
could count as novel. GffCompare then scored the same assembly against the
Ensembl release 105 that had guided it [@lee2024ccrcclongread]. It put 28.32
per cent in its exact-intron-chain-match class, so the known fraction moves by
eight percentage points with the classifier alone [@lee2024ccrcclongread]. One
study publishes the spread between its own samples: a breast cancer resource
scored 30 samples by SQANTI against GENCODE v30, and its novel share runs from
17 to 55 per cent between them, averaging 37 per cent [@veiga2022breast].

The most recent of the four is a 2026 brain platform, read here as a preprint.
An Oxford Nanopore cDNA workflow was run on ten post-mortem samples of frontal
cortex [@kouam2026salrr]. It reports 31,607 high-confidence isoforms drawn
from 10,075 genes, 8,532 of them novel splice variants that GENCODE v49 does
not hold. Its abstract names a stringent step of isoform validation and states
no rule for it. The body keeps an isoform only where its median exceeded one
count per million across the ten samples, a rule taken over by name from the
cortex catalogue of @sec-reporting-choices [@kouam2026salrr]. All ten donors
were of European ancestry, from a single brain and body donation programme, a
cohort shape @sec-ancestry returns to [@kouam2026salrr].

The four fractions were scored against GENCODE v30, Ensembl release 105,
GENCODE v49 and a release one paper does not name [@veiga2022breast;
@lee2024ccrcclongread; @kouam2026salrr; @gao2023espresso]. Reference, depth,
threshold and classifier are what move them, and @sec-what-novel-means has
measured the first by rescoring transcripts that do not themselves change.

## A novel count is a reporting choice {#sec-reporting-choices}

A deep Nanopore survey sequenced twelve post-mortem aged human frontal cortex
samples, six from Alzheimer cases and six from controls. Each reached a median
of 35.5 million aligned reads. Requiring a median above one count per million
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
novelty rule [@aguzzoliheberle2024cortex]. The GTEx long-read survey of
@sec-gtex-long-read called novelty against annotations from 2016. The cortex
authors state that roughly 50,000 new isoforms have been added since then
[@aguzzoliheberle2024cortex].
Re-running the GTEx data through their own tool and annotation raised the
overlap between the two catalogues' discoveries by 33.8 per cent. That is a
rise in overlap and not an overlap. Those authors read it as evidence that the
discovery tool drives most of the disagreement [@aguzzoliheberle2024cortex].
Down-sampling their own libraries to a fifth of the reads cut unfiltered
discovery from 1,534 to 490. The reported count fell from 428 to 238
[@aguzzoliheberle2024cortex].

Novelty here was scored against Ensembl v107, which the annotation the
discovery tool produced extends [@aguzzoliheberle2024cortex]. One class of it
is absent by construction. The
tool was chosen for precision, and cannot report an isoform differing from an
annotated one only at its start or end site [@aguzzoliheberle2024cortex]. Taken
to independent data, 98.8 per cent of the 428 had at least one uniquely mapping
read in either five GTEx long-read cortex samples or 251 short-read cortex
samples. Only 69.6 per cent had at least a hundred such reads. The 267
high-confidence transcripts at previously unannotated gene bodies did worse at
both thresholds, over 94.4 and over 44.2 per cent
[@aguzzoliheberle2024cortex]. Their discoverers decline to say those gene
bodies mean anything. The line reporting the rates says that whether they are
meaningful or noise is not known, and reads the lower rate as a possible sign
of ageing [@aguzzoliheberle2024cortex].

## Second platforms and second donors {#sec-second-platform}

Every reproduction figure here is a second look and not a repeat of the work.
The second look is another donor, another protocol on the same RNA, or another
platform over the same samples. None of them is a second laboratory building
the catalogue again. Where a study reports by structural class, the rate falls
as the structure gets further from the annotation.

The TRAILS immune atlas catalogued 159,369 isoforms across 29 human immune
cell subsets of peripheral blood [@inamo2024trails]. Of those isoforms, 78 per
cent carry a novel combination of splice sites, or a splice site absent from
GENCODE version 38 altogether [@inamo2024trails]. That share is over the whole
isoform set, not over the smaller subset a second donor's reads validated
[@inamo2024trails]. The atlas comes from one healthy donor, and those authors
publish their own ceiling. A single sample from a second individual reproduced
85.0 per cent of the isoforms expressed in PBMC. It reproduced 30.6 per cent
of the catalogued isoforms across all cell types [@inamo2024trails]. The
denominators differ, one matching cell type against the whole atlas. That gap
is why the resource ships as both an exploratory and a validated set.

A cardiac long-read atlas, read here as a preprint, sequenced six human left
ventricles on PacBio HiFi [@ye2026heartisoforms]. Its collapsed models,
classified against GENCODE v43 with SQANTI3, gave 62,673 isoforms before any
curation [@ye2026heartisoforms]. Curation kept 48,232 of them, 77.0 per cent,
and the atlas publishes what that rule cost by class [@ye2026heartisoforms].
Retention was 100 per cent for full splice matches, 78.9 per cent for
novel-in-catalogue models, 44.2 per cent for novel-not-in-catalogue and 41.1
per cent for incomplete splice matches [@ye2026heartisoforms]. Those authors
then flag a circularity in their own donor-to-donor reproducibility figures.
Some 1,405 novel isoforms were readmitted partly for having been detected in
at least two of the six donors. That criterion may have raised the rates
reported for the novel classes, by a modest amount [@ye2026heartisoforms]. The
same 48,232 isoforms become 32,703 entries, 32 per cent fewer, if the counting
unit is the intron chain and not the isoform, because the rest of that
diversity is alternative 5' and 3' ends [@ye2026heartisoforms].

In the renal carcinoma specimens of @sec-novel-fraction, 10,645 of 26,834
novel isoforms, under 40 per cent, were also found by direct-RNA sequencing of
the same specimens and of a cell line [@lee2024ccrcclongread]. The two
protocols differ on exactly the property the test turns on. Full-length
transcripts were a median 25.95 per cent of aligned PCR-cDNA reads and 7.6 per
cent of aligned direct-RNA reads [@lee2024ccrcclongread]. That fraction is
therefore a floor and not a reading of what is real. A cortex Iso-Seq
catalogue called 11,913 of its 32,745 full-length transcripts of annotated
genes novel against GENCODE v31 [@leung2021cortex]. Of those, 53.78 per cent
came back when a subset of the same samples was sequenced on Nanopore
[@leung2021cortex]. Matched short reads corroborated 99.4 per cent of that
catalogue's unique human splice junctions, far above that transcript figure
[@leung2021cortex]. The corroborating datasets are small, three human
short-read samples and two human Nanopore ones [@leung2021cortex].

Short reads were run on 29 of the same 30 breast samples of
@sec-novel-fraction. Above 0.5 FPKM they detected 89 per cent of that
catalogue's already-annotated isoforms, 62 per cent of its novel-in-catalogue
isoforms and 41 per cent of its novel-not-in-catalogue isoforms
[@veiga2022breast]. The first is the baseline for the other two, measured in
one experiment at one cut-off.

## The annotation records who was sequenced {#sec-ancestry}

A diverse-ancestry long-read cohort shows how much of a catalogue's content
depends on who was sequenced. It rests on 43 lymphoblastoid cell lines from
eight populations, four to six per population. Sequencing was on Nanopore
after CapTrap enrichment for complete molecules, with 8 to 24 million
high-quality reads retained per sample [@clavellrevelles2025ancestry]. Of the
43 donors, 30 come from the 1000 Genomes Project and 6 appear in the human
pangenome [@clavellrevelles2025ancestry]. A cohort assembled that way is not
independent of the reference resources whose bias it sets out to measure.

Four discovery tools were merged on intron-chain identity, three of them
guided by GENCODE v47 and one annotation-agnostic. Filters whose stringency
varies with gene biotype and structural class then discarded 59 per cent of
the resulting 380,519 unique models, leaving 155,875
[@clavellrevelles2025ancestry]. Scored against GENCODE v47, 73.5 per cent of
the survivors were already annotated, which is how the catalogue's 41,297
novel models are arrived at. It also holds 31,097 transcripts absent from the
GTEx, ENCODE4 and CHESS3 catalogues [@clavellrevelles2025ancestry]. Spike-in
transcripts put a floor under apparent novelty in the same experiment: 78.3
per cent of the synthetic-control reads matched a spike-in intron chain
exactly. Another 5.5 per cent showed novel splicing patterns, which those
authors attribute to sequencing error rather than to biology
[@clavellrevelles2025ancestry]. That floor is per read rather than per model.

A transcript counted as population-specific when it had been discovered in at
least two samples of exactly one population, which gave 2,419 transcripts,
1.55 per cent of the catalogue [@clavellrevelles2025ancestry]. Those authors
qualify that label on the line that defines it. A transcript counted as
specific to one population may be present in the others at levels low enough
to keep transcript discovery from finding it there
[@clavellrevelles2025ancestry]. The gap they expose is not ancestry-neutral:
those found only in European samples were enriched for already-annotated
structures, and those found only in non-European samples for novel ones
[@clavellrevelles2025ancestry]. That is a direction of enrichment, with no
effect size attached. Those authors report running three checks on it. They
equalised read depth across samples, scored against RefSeq instead of GENCODE,
and changed the filtering strategy [@clavellrevelles2025ancestry].

Part of the gap is in the genome and not the annotation. For the 30 samples
with phased genotypes, reads were mapped to two personalised versions of
GRCh38 carrying each haplotype's own variants, rather than to GRCh38 itself.
That yielded a median of 361 extra transcripts, 0.83 per cent, and 496 extra
splice junctions, 0.55 per cent, counted per haplotype and per sample
[@clavellrevelles2025ancestry]. A second figure from the same comparison, 607
extra at 3.6 per cent, is counted per sample across both personalised
assemblies and covers only transcripts with novel splicing. It does not share
a unit with the two before it, and is not a rise in them
[@clavellrevelles2025ancestry]. The gain was largest in African-ancestry
samples. For a median of 44.4 per cent of the novel junctions found only with
a personalised genome, those authors could attribute non-discovery on GRCh38
to alternative alleles sitting in a splice site or within 10 bases of one
[@clavellrevelles2025ancestry].
