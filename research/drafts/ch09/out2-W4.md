## MANE names one transcript per gene {#sec-mane}

The two groups that built MANE name their reason for it: no agreed standard for
clinical reporting or for browser display [@morales2022mane]. Their rule is one
transcript
per human protein-coding gene, with identical exon sequence in the
Ensembl/GENCODE and RefSeq copies, so either accession stands for the other
[@morales2022mane]. The gap being closed was measured once, on transcripts
available in May 2018. The two groups' separately designed pipelines had
already picked the identical transcript for 14 per cent of protein-coding
genes [@morales2022mane]. For 73 per cent the choices differed only in
untranslated regions, and for 11 per cent in the coding sequence
[@morales2022mane].

The two pipelines behind a Select transcript do not score the same things.
Ensembl combines transcript expression, PhyloCSF constraint, CDS length and
agreement with the APPRIS principal and Swiss-Prot canonical isoforms into one
score, then takes the highest [@morales2022mane]. RefSeq Select
instead ranks binary parameters, the top two being prior use for clinical
reporting and coding-region conservation [@morales2022mane]. Across the
manually curated disease-associated genes reviewed, the MANE Select accession
matched both the most-used ClinVar transcript and the gnomAD v3.1.1 canonical
for 62.3 per cent [@morales2022mane]. MANE's own authors chose both
comparators, and prior clinical use ranks first in one hierarchy, so that
agreement is partly with an input.

One transcript per gene has a designed exception. MANE Plus Clinical covers
loci where pathogenic or likely pathogenic variants fall on exons the Select
transcript does not contain, and it had been released for 55 genes
[@morales2022mane]. It was built backwards from the archive, starting from
every pathogenic or likely pathogenic variant in the ClinVar 20200513 release
whatever its review status [@morales2022mane]. Its builders looked only at exonic variants
already labelled in open resources, and call the set unfinished because some
laboratories keep theirs private [@morales2022mane]. GENCODE says later that
one transcript frequently fails to carry everything functionally and clinically
important in a gene, and counts 64 such transcripts so far
[@mudge2024gencode]. The first count is of genes, the second of transcripts, so
the pair is no curve.

Coverage reached 97 per cent of human protein-coding genes at MANE v0.95 in
June 2021, the most recent release at that paper's writing [@morales2022mane].
It passed 99 per cent by version 1.3, at 19,288 transcripts [@dyer2024ensembl].
The figures in between are not points on that curve: 78 per cent at Ensembl
release 104, 19,062 Select records in the v1.0 summary file, 99.1 per cent of
genes at that same v1.0 [@hunt2021vep; @tung2022texmst; @frankish2023gencode].
Three units and two counters are not one series, and the lowest figure comes
from a tutorial that also recommends the set, which makes it a self-report
[@hunt2021vep].

The set has also stopped being protein-coding only. Non-coding RNAs judged
clinically important now have Select transcripts of their own, the first of
them in version 1.4 [@dyer2024ensembl], and 50 disease-linked non-coding genes sit in the set at
that version, which counts genes of that kind and not non-coding Select
transcripts [@yates2025ensembl]. Those authors expected to finalise Select in
early 2022 and to keep extending Plus Clinical [@morales2022mane], a policy
rather than a measured rate.

Picking one transcript per locus is not a claim that a gene's biology reduces
to it, those authors write. They put diversity across tissue and development
outside the set's scope [@morales2022mane]. The paper is the collaboration
writing about itself, by the two bodies its title calls the set's owners
[@morales2022mane]. So the 14 per cent was measured by the two pipelines whose
choices had diverged.

## CCDS and Ensembl Canonical beside MANE {#sec-conventions}

MANE's authors call it the third attempt at one problem. CCDS matched coding
regions rather than whole transcripts, and Locus Reference Genomic covered only
a limited set of clinical genes [@morales2022mane]. The HGVS guidelines now
recommend MANE transcripts instead [@morales2022mane]. That group says it began the first in 2005
and the second in 2008, that its leaders stopped expanding the second while
keeping its data available, and that it recommends its own newer set instead
[@morales2022mane].

CCDS is a set of coding regions rather than a selection among isoforms. A
coding region enters it only where the NCBI and Ensembl annotations give
identical CDS coordinates [@pujar2017ccds]. Curators from the collaborating
groups settle the rest by voting, so marginal agreement is negotiated.
Human CCDS Release 20 held 32,524 identifiers across 18,892 genes, about 1.7 per
gene by this book's division [@pujar2017ccds]. On stability
it offers only a comparison: revisions and withdrawals were commoner early than
lately [@pujar2017ccds].

Ensembl Canonical differs from MANE Select in coverage rather than in method.
Ensembl names one default transcript for every gene in every species, using the
pipeline that nominates MANE Select. The two therefore coincide wherever a
human protein-coding gene has a MANE Select [@hunt2021vep]. That agreement is
built in rather than earned.

Size does not separate the two one-per-gene conventions from each other.
Counted as unique transcription start sites at protein-coding genes in GENCODE
release 48 of May 2025, both come to less than a seventh of the comprehensive
set [@srikanth2026crispri]. Adding GENCODE Primary, GENCODE Basic or the
functionally protein-coding subset to that starting point contributes roughly
20,000 transcripts apiece, a figure stated in transcripts although the
comparison counts start sites [@srikanth2026crispri]. The view also decides how
crowded the genome looks. About 17 per cent of protein-coding genes have
another protein-coding gene's start site within a kilobase, against about 10
per cent under MANE Select alone [@srikanth2026crispri].

Two defensible one-per-gene rules still disagree on a seventh of genes. Take the
set naming, per protein-coding gene, the GENCODE 39 transcript with the highest
average FANTOM5 CAGE read count. Of its transcripts, 85.7 per cent carry the
Ensembl Canonical tag in GENCODE release 48 [@srikanth2026crispri]. The
remaining 14.3 per cent is this book's subtraction, across two releases. A
fifth convention moved instead of disagreeing. Of 267 mismatches between MANE
Select protein translations and UniProt canonical isoforms, most had been
updated by UniProt to match GENCODE [@frankish2023gencode].

## APPRIS scored against proteomics {#sec-appris}

Scored against the isoform proteomics finds dominant, the curated rules beat
the convenience heuristics by a wide margin. Agreement was about 96.1 per cent
for APPRIS core principal isoforms and 94.6 per cent for MANE Select. The
longest isoform gave 86.4 per cent and the most-expressed one 70.1 per cent,
against about 30 per cent for randomly chosen isoforms [@pozo2022appris]. The
four rates have four denominators, 6,995 genes for MANE Select and 6,285 for
the core APPRIS tier among them [@pozo2022appris]. The tier picked on
proteomics evidence was left out, because the yardstick would have settled it
in advance [@pozo2022appris].

![Four ways of choosing one transcript, scored against the isoform proteomics
finds dominant. The scoring was run by the group whose own earlier published
result had already placed the top-scoring rule
first.](../figures/representative-transcript.svg){#fig-representative width=100%}

APPRIS reaches a representative transcript from the protein, not from
expression. It scores structure and function features with cross-species
conservation, which it says settles the vast majority of genes. Its principal
isoforms agree with MANE Select for over 97 per cent of coding genes, and not
independently, since they are an input to MANE Select curation
[@rodriguez2021appris].

That benchmark is not an outside assessment. Its introduction
recalls, in the first person, its authors' own earlier finding, in which APPRIS
principal isoforms predicted a gene's main protein isoform best
[@pozo2022appris]. Three of the five names on its byline are printed
identically on the byline of GENCODE's own report of the human and mouse
annotation [@pozo2022appris]. That a name printed twice is one person is this
book's step.

Expression is the worse yardstick of the two. Scored against GTEx V9 long-read data, MANE
shares 18,083 genes with it by identifier, and 16,398 of those match at
transcript level as well. Of
those, 13,245 MANE Select transcripts ranked top among protein-coding
transcripts and 3,153 did not [@tung2022texmst]. Only 125 fell outside the top
ten by expression [@tung2022texmst]. Between two releases of that project's
data 4,974 genes were given a different top transcript, with more than 80 per
cent of the stable choices matching MANE Select. Those releases differ in
tissue panel, depth and platform, which those authors name without choosing
among them [@tung2022texmst].

The mismatch runs both ways, and the larger side is the newer data. In that
comparison 1,010 transcripts matched the top-ranked transcript in V8, on 54
tissue types, and not in V9, on nine. The other direction holds 2,219, matching
in the newer dataset and not the older [@tung2022texmst]. Tissue coverage and
differing long-read results are offered as possibilities, and the counts are
not additive.

The choice costs something at the bench. Among essential genes in one
group's tiling datasets, 1 to 2.5 per cent depending on cell line showed no
knockdown from the MANE Select start site. Guides against an alternative start
site did deplete them. Essential genes may not represent the rest of the
genome, those authors add [@srikanth2026crispri].

## ClinVar falls inside the principal transcript {#sec-clinical-coverage}

The coding exons of APPRIS principal transcripts hold 99.03 per cent of the
115,508 pathogenic or likely pathogenic ClinVar variants in the release of 4
April 2021, mapped against GENCODE v37 [@pozo2022clinicalreference]. The misses
are mostly not what a report would act on. Coding nucleotides lying wholly
outside a principal transcript are 2.43 per cent of the GENCODE v37 coding
total. They take 1.6 per cent of ClinVar variants, and 0.37 per cent of the
pathogenic ones [@pozo2022clinicalreference].

MANE Select does the same job on the same archive. Of the 33,736 pathogenic
variants with a supporting PubMed reference, 67 fall outside every Select
transcript. Across the 2,985 genes where both curated rules name one transcript
and such variants exist, that transcript holds 31,259 of 31,291 of them, 99.9
per cent [@pozo2022clinicalreference]. Curation bore out an effect on an
alternative protein for 13 of the 32 misses, reported as 0.042 per cent
[@pozo2022clinicalreference].

Reading the publications separates the curated rules from the convenient one.
Forty-seven of the 67 were judged to act on the alternative protein, 0.139 per
cent of that total. The longest coding sequence missed 143 variants in 60
genes, reported as 0.411 per cent and three times as many despite covering more
nucleotides [@pozo2022clinicalreference]. That gap was tested, not merely
reported. Those authors put it at p below 0.00001 on a two-tailed Fisher exact
test, the longest coding sequence against both curated rules rather than one
against the other [@pozo2022clinicalreference]. Across ClinVar as a whole it
misses 535 pathogenic variants. The two arms do not
share a denominator: the APPRIS arm bore out 48 variants over 30 alternative
transcripts, 0.138 per cent of the 34,833 with PubMed support
[@pozo2022clinicalreference].

That validation was reading and not experiment. Seven of the 76 PubMed-supported variants
outside a principal transcript were struck out as unmentioned by the paper
cited for them [@pozo2022clinicalreference]. ClinVar attaches no pathogenicity label
of its own, and these authors reclassified nothing under ACMG criteria, naming
the submitter rather than the transcript as the limit on their own result
[@pozo2022clinicalreference]. Classification itself is the business of
@sec-vus.

The figures belong to the group that built one of the two sets, its own
introduction says plainly [@pozo2022clinicalreference]. It closes by
recommending both sets, and says both were developed alongside the GENCODE
Consortium [@pozo2022clinicalreference].
@sec-mane carries the other side of that relation.

The cost runs the other way too. Set against brain RNA-seq, 89 of 292 neonatal
epilepsy genes, 30 per cent, carry coding sequence expressed outside their
primary transcript, across 147 regions and 15,713 bases
[@pitfalls2019alttranscripts]. At least five of those genes carry
already-reported pathogenic variants there. One report shows the same
dependence in a single patient. A de novo CDKL5 change falls in an intron of
the canonical NM_003159 transcript and in the coding part of exon 17 of the
alternative NM_001323289.1. That transcript reached RefSeq in April 2016 but
not the testing laboratory's pipeline [@schoch2020alttranscripts]. A research
re-analysis missed it too, its Ensembl build lacking the match, and the archive
holds two further individuals with variants in that stretch
[@schoch2020alttranscripts].
