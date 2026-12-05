## CCDS and Ensembl Canonical beside MANE {#sec-conventions}

MANE's authors call it the third attempt at one problem. CCDS matched coding
regions rather than whole transcripts, and Locus Reference Genomic covered
only a limited set of clinical genes [@morales2022mane]. That group says it
began both of them, and that the second project's leaders chose to keep its
data available while ceasing to expand it. It now recommends its own newer set
instead [@morales2022mane].

CCDS is a consensus rule rather than a choice among isoforms. A coding region
enters it only where the NCBI and Ensembl annotations give identical CDS
coordinates [@pujar2017ccds]. Curators from the groups review the rest and try
to settle it by voting, so agreement at the margin is negotiated. Human CCDS
Release 20 held 32,524 identifiers across 18,892 genes, about 1.7 coding
regions per gene by this book's division. On stability it offers only a
comparison, revisions and withdrawals having been commoner between the early
releases than the recent ones [@pujar2017ccds].

Ensembl Canonical differs from MANE Select in coverage rather than in method.
Ensembl names one default transcript for every gene in every species it
annotates, using the pipeline that nominates MANE Select. The two therefore
coincide wherever a human protein-coding gene has a MANE Select
[@hunt2021vep]. That agreement is built in rather than earned.

The conventions are widely separated in size. Counted as unique transcription
start sites at protein-coding genes in GENCODE release 48, MANE Select and
Ensembl Canonical come to less than a seventh of the comprehensive set.
GENCODE Primary, GENCODE Basic and the functionally protein-coding subset each
add roughly 20,000 transcripts [@srikanth2026crispri]. The figure is in
transcripts though the comparison is of start sites, a narrower denominator
than the set names suggest. The view also decides how crowded the genome
looks. Against the comprehensive set, about 17 per cent of protein-coding
genes have another protein-coding gene's start site within a kilobase, and
about 10 per cent do under MANE Select annotations alone
[@srikanth2026crispri].

Two defensible one-per-gene rules still disagree on a seventh of genes. Take
the set naming, per protein-coding gene, the GENCODE 39 transcript with the
highest average FANTOM5 CAGE read count across characterised cell types. Of
its transcripts, 85.7 per cent carry the Ensembl Canonical tag in GENCODE
release 48 [@srikanth2026crispri]. The remaining 14.3 per cent is this book's
subtraction, across two releases. A fifth convention disagreed and then moved.
Of 267 mismatches between MANE Select protein translations and UniProt
canonical isoforms, most had been updated by UniProt to match GENCODE
[@frankish2023gencode].

## APPRIS scored against proteomics {#sec-appris}

APPRIS reaches a representative transcript from the protein, not from
expression. It scores structure and function features with cross-species
conservation, which it says settles the vast majority of genes. Its principal
isoforms agree with MANE Select for over 97 per cent of coding genes, not
independently, being an input to MANE Select curation [@rodriguez2021appris].

Scored against the isoform proteomics finds dominant, the curated rules beat
the convenience heuristics. Agreement was about 96.1 per cent for APPRIS core
principal isoforms and 94.6 per cent for MANE Select. The longest isoform gave
86.4 per cent and the most-expressed one 70.1 per cent, against about 30 per
cent for randomly chosen isoforms [@pozo2022appris]. The four rates come from
different gene subsets, among them 6,995 genes for the MANE Select rate and
6,285 for the core APPRIS tier. The tier picked on proteomics evidence was
left out, because those authors hold a proteomics yardstick cannot judge it
[@pozo2022appris].

![Four ways of choosing one transcript, scored against what proteomics finds
dominant. The two convenience heuristics are the ones people reach for when no
curated set is to hand.](../figures/representative-transcript.svg){#fig-representative width=100%}

That benchmark's introduction recalls, in the first person, its authors'
earlier finding that APPRIS principal isoforms predicted a gene's main protein
isoform best [@pozo2022appris]. The Spanish National Cancer Research Centre
heads its addresses, and those of the clinical mapping below as well
[@pozo2022appris; @pozo2022clinicalreference]. Setting the two bylines
together is this book's step.

Scored against expression instead, a representative transcript is usually the
expressed one, but not always. Of 18,083 genes matched between MANE and GTEx
V9 long-read data, 16,398 matched at transcript level too. Of those, 13,245
MANE Select transcripts ranked top among protein-coding transcripts and 3,153
did not. Ranked by expression against the same data, the MANE version 1.0
summary set left only 125 transcripts outside the top ten [@tung2022texmst].
Between GTEx V8 and V9, 4,974 genes were given a different top transcript,
with over 80 per cent of the stable choices matching MANE Select. Those
releases differ in tissue panel and in sequencing depth, and those authors
call a contribution from the switch to long reads no more than possible
[@tung2022texmst].

The mismatch between the two runs in both directions. In that comparison 1,010
transcripts matched the top-ranked transcript in V8, on 54 tissue types, and
not in V9, on nine. The other direction is the larger, 2,219 matching in the
newer dataset and not the older [@tung2022texmst]. Tissue coverage and
differing long-read results are offered as possibilities, not findings.

The choice also costs something at the bench. Among essential genes in one
group's tiling datasets, 1 to 2.5 per cent depending on cell line showed no
knockdown from the MANE Select start site. An alternative start site did
deplete them [@srikanth2026crispri]. Those authors note that essential genes
may not stand for the rest.

## ClinVar falls inside the principal transcript {#sec-clinical-coverage}

The coding exons of APPRIS principal transcripts hold 99.03 per cent of the
115,508 pathogenic or likely pathogenic ClinVar variants in the release of 4
April 2021, mapped against GENCODE v37. Coding nucleotides wholly outside a
principal transcript are 2.43 per cent of the GENCODE v37 coding total. They
take 1.6 per cent of ClinVar variants, and 0.37 per cent of the pathogenic
ones [@pozo2022clinicalreference].

MANE Select does the same job on the same archive, all but 67 of the 33,736
pathogenic variants with a supporting PubMed reference falling inside one.
Forty-seven of the 67 were judged, on reading those publications, to act on
the alternative protein, 0.139 per cent of that total. The longest coding
sequence missed 143 variants, reported as 0.411 per cent and three times as
many despite covering more nucleotides. The two arms do not share a
denominator: the APPRIS arm bore out 48 variants, 0.138 per cent of the 34,833
pathogenic variants with PubMed support. The two rules together do better than
either alone. Across the 2,985 genes where both name one transcript it holds
99.9 per cent of such variants, and curation bore out an effect on an
alternative protein for 13 of the 32 misses [@pozo2022clinicalreference].

That validation was reading and not experiment. Of 76 variants with PubMed
support outside a principal transcript, seven were struck out as unmentioned
by the paper cited for them. ClinVar attaches no pathogenicity label of its
own, and these authors reclassified nothing under ACMG criteria
[@pozo2022clinicalreference]. Classification itself is the business of
@sec-vus.

The figures belong to the group that built one of the two sets, as its
introduction says plainly, crediting MANE Select to Ensembl and RefSeq
instead. Its byline prints four names under a bioinformatics institute at the
Spanish National Cancer Research Centre and a Madrid proteomics laboratory. It
closes by recommending both sets for clinical variant interpretation, and says
both were developed alongside the GENCODE Consortium
[@pozo2022clinicalreference]. @sec-mane and @sec-mane-growth carry the other
side of that relation.

The cost runs the other way too. Set against brain RNA-seq, 89 of 292 neonatal
epilepsy genes, 30 per cent, carry coding sequence expressed outside their
primary transcript, at least five with already-reported pathogenic variants
there [@pitfalls2019alttranscripts]. One reported case shows the same
dependence. A de novo CDKL5 change lies in an intron of the canonical
NM_003159 transcript, but in the coding part of exon 17 of the alternative
NM_001323289.1. That transcript reached RefSeq in April 2016, but had not
reached the testing laboratory's pipeline when it ran the panel and the exome.
A research re-analysis missed the variant too, because its Ensembl build
lacked the match. The archive holds two further individuals with pathogenic
variants in that stretch, and the laboratory gave two other reasons, the
second of which those authors set aside [@schoch2020alttranscripts].

## EGASP: the first measured shortfall {#sec-egasp}

The first published attempt to measure automatic annotation against curation
stated its target. The manual GENCODE annotation of all 44 ENCODE pilot
regions comprised 2,471 transcripts at 434 protein-coding loci. No method
predicted more than 45 per cent of the manually annotated coding transcripts
exactly, meaning the right start, the right stop and every coding splice site
[@guigo2006egasp].

Finding a gene was easier than getting its structure right. In the
coding-sequence evaluation of submissions built on expressed-sequence
evidence, Ensembl reached 71.6 per cent gene-level sensitivity against 69.6
per cent for the best combined aligner-predictor. That figure sits within one
category and is not the ceiling: of the only two submissions clearing 70 per
cent overall, JIGSAW was the more sensitive [@guigo2006egasp].

The organisers named the circularity in their own design. The methods that
best reproduced the curated annotation were built on mRNA and protein
alignments, which they call partly circular, the manual annotation having used
the same evidence. Methods comparing genomes instead reached comparable
accuracy at nucleotide and exon level, while being markedly worse at whole
genes [@guigo2006egasp]. Four names on the assessment's author line appear
again on the reference annotation paper @sec-admission-rules cites for that
project's own account [@guigo2006egasp]. What hand curation catches when it
audits itself is @sec-curation-audit.

The exercise also asked what the curators had missed. Of the exons the
programs predicted, 44.7 per cent overlapped a transcriptionally active
region, 71 per cent of those already annotated against 13 per cent of those
not. Both shares rest on one cut-off, a threshold set from a 5 per cent
false-positive estimate with bacterial spike-ins [@guigo2006egasp]. Thinner
again was the experimental test of what prediction adds. Of 8,634 predicted
intergenic exons, the top 200 by exon-level specificity yielded 221 pairs for
RT-PCR across 24 tissues, and seven amplified, 3.2 per cent, each in one
tissue [@guigo2006egasp].

None of it was measured on a random sample of the genome. About half the
sequence in the 44 pilot regions came from 14 regions picked by hand for
well-studied genes, the other 30 drawn by stratified sampling. The 31 regions
used for evaluation cover 21.6 megabases, the selection is not random, and the
organisers say results there carry to the whole genome only with caution
[@guigo2006egasp]. Comparing the 12 hand-placed regions with the 19 random
ones, they report no overall difference in accuracy, only the multiple-genome
predictors doing consistently better on the random picks. The denser cDNA
evidence they expect where genes have been studied at length is a possible
explanation they offer, not one they measured [@guigo2006egasp].