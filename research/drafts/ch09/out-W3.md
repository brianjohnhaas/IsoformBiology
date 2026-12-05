## GENCODE against RefSeq: two policies {#sec-gencode-refseq}

Two references describe one genome, and a few written rules separate them. The
published comparison that sets them side by side at protein-coding loci states
both projects' rules [@frankish2015gencoderefseq]. Where several RefSeq
transcripts share a locus's first and last exon, RefSeq extends them all to
one start and end site. GENCODE stops each model where its evidence stops and
tags it start_not_found or end_not_found, so it ships truncated transcripts
RefSeq would have squared off [@frankish2015gencoderefseq]. GENCODE's own two
views of those loci divide by one rule each. Comprehensive takes every
transcript at a protein-coding gene, the NMD, retained_intron and
processed_transcript biotypes included [@frankish2015gencoderefseq]. Basic
takes only the protein-coding transcripts judged full length, which in that
study meant a complete CDS with both codons identified
[@frankish2015gencoderefseq]. Ensembl's 2025 account makes Basic a filter on
biotype and completeness, keeping one transcript per locus at every other
biotype [@dyer2024ensembl].

The RefSeq side was two sets the authors cut themselves, the wider not the
curated catalogue. RefSeq NXR holds the hand-curated NM and NR entries plus
the automatically predicted XM and XR models, RefSeq NR only the curated part
[@frankish2015gencoderefseq]. Comparing GENCODE v21 with RefSeq Annotation
Release 106 at protein-coding loci on GRCh38, the comprehensive set comes out
more than three times the larger, and Basic roughly half the number in that
RefSeq set [@frankish2015gencoderefseq]. One line of the paper reads those
ratios as whole-set sizes, another as counts of what each set holds alone
[@frankish2015gencoderefseq]. Neither ratio chains into the other either,
because what belongs to RefSeq NXR alone depends on the GENCODE set it met.
The comprehensive surplus included retained-intron and processed-transcript
models that carry no coding sequence [@frankish2015gencoderefseq]. Models of
those two kinds usually rest on truncated RNA evidence, so no coding sequence
can be assigned to them with confidence [@frankish2015gencoderefseq].

Curation is not the dividing line either. In NCBI Homo sapiens Annotation
Release 106, about 45 per cent of the transcripts at protein-coding genes were
MODEL records from the genome annotation pipeline
[@frankish2015gencoderefseq]. That share and the curated share RefSeq reports
for its known subset in @sec-admission-rules count different subsets, neither
comparable with the other nor in conflict.

The byline of that comparison runs to eleven names over four addresses, and it
declares no competing interests [@frankish2015gencoderefseq]. The name heading
it heads GENCODE's own 2023 release report too [@frankish2023gencode]. Its two
reference entries for the catalogue under test carry three names matching its
own byline by surname and initials, its first and last author among them
[@frankish2015gencoderefseq]. That first author is also one of the three on
the review @sec-what-a-reference-is-for cites for the chapter's framing
[@frankish2015gencoderefseq]. The paper calls the released set a merge of the
HAVANA group's manual annotation with Ensembl's automated pipeline
[@frankish2015gencoderefseq]. No line of it makes its own authors those
parties. The step from printed names to one party is this chapter's, and this
chapter takes it. The measurement of these two policies the chapter leans on
is one of the two projects scoring itself. The data carry a dependence of
their own. The exome-only variant set was captured with a kit designed against
RefSeq together with two other resources [@frankish2015gencoderefseq]. Both
cohorts are European-ancestry, which @sec-ancestry prices, and one of the two
projects' own pipeline placed the variants on the assembly
[@frankish2015gencoderefseq]. Which way that capture pushes the comparison is
not stated, and @sec-variant-annotation reads what the variant arms returned.

## Variant calls depend on the transcript set {#sec-variant-annotation}

Two comparisons in this chapter's sources swap the transcript set and nothing
else. The first annotated 80,981,575 variant calls against RefSeq release 57
of January 2013 and against Ensembl version 69 of October 2012
[@mccarthy2014transcriptchoice]. The calls come from 276 whole genomes
weighted towards disease [@mccarthy2014transcriptchoice]. Ensembl offered
208,677 transcripts against RefSeq's 105,258, about a factor of two by this
book's own division, and the subsets the annotator used were 115,901 and
41,501 [@mccarthy2014transcriptchoice]. The two annotations matched on 85 per
cent of calls overall, and on only 44 per cent of putative loss-of-function
variants [@mccarthy2014transcriptchoice]. Those authors call that a matching
rate, and add that neither set was restricted to exclude low-confidence
transcripts [@mccarthy2014transcriptchoice]. The figure measures agreement
between two sets, so it is no error rate for either of them.

The shortfall is not spread evenly over the genome. Variants in non-coding RNA
and untranslated regions fell furthest below the overall rate, while exonic
and intronic variants beat it [@mccarthy2014transcriptchoice]. The line
reporting that ordering attaches no percentage to any of the four classes. The
larger set also returned more to act on, more than 2,000 extra frameshift
insertions or deletions and more than 1,000 extra gained or lost stop codons
[@mccarthy2014transcriptchoice]. Software is the other free parameter in the
same design. Two programs on one Ensembl set matched exactly on 86.5 per cent
of the variants either called exonic [@mccarthy2014transcriptchoice]. For
loss-of-function calls that figure is 65 per cent in the results
[@mccarthy2014transcriptchoice]. The discussion gives it as 64 per cent
[@mccarthy2014transcriptchoice]. Those authors call the
program effect the smaller of the two, but still wide enough to require care
[@mccarthy2014transcriptchoice]. That work came from one university, seven
names over three Oxford addresses with no other institution on the block
[@mccarthy2014transcriptchoice].

The second comparison exchanged GENCODE for RefSeq, under Ensembl VEP version
76. Of the 1000 Genomes variants mapping to both sets, 3.1 per cent got
different consequence calls under GENCODE Comprehensive than under RefSeq NXR
[@frankish2015gencoderefseq]. Under Basic the figure was 1.1 per cent
[@frankish2015gencoderefseq]. Each percentage sits on the denominator of its
own pairing, so they may not be pooled. A variant is discordant when both sets
annotate it and disagree, unique when only one annotates it at all
[@frankish2015gencoderefseq]. Most of the difference sits in the second class.
Of 1.36 million variants mapping to Comprehensive or RefSeq NXR, 68 per cent
mapped to both [@frankish2015gencoderefseq]. For the 1.1 million mapping to
Basic or RefSeq NXR the share was 82 per cent [@frankish2015gencoderefseq].
None of those figures carries a geneset release. The variant methods name only
Ensembl release 76 and the flags that pick the genesets. The pair the paper
does print, GENCODE v21 against RefSeq Annotation Release 106, belongs to its
transcript comparison, and its introduction numbers RefSeq as Release 67
instead [@frankish2015gencoderefseq].

In the same comparison, roughly 30 per cent of loss-of-function calls came out
in conflict between the two sets [@frankish2015gencoderefseq]. Coding-sequence
variants agreed in more than 90 per cent of cases under every condition tested
[@frankish2015gencoderefseq]. Non-coding and untranslated-region variants were
discordant in up to 56 per cent [@frankish2015gencoderefseq]. The 30 per cent
is a rate of conflict and the 44 per cent a rate of agreement. That paper's
own line sets the two in one series, and they are not. Those authors put the
difference down to the change of program, from Annovar to VEP, or to both
genesets having moved [@frankish2015gencoderefseq]. They offer the result as a
choice rather than a defect. The comprehensive set captured more
loss-of-function, coding and splice-region variants than the fullest RefSeq
set; the basic set gave less discordant annotation and fewer unique variants
of those classes [@frankish2015gencoderefseq]. Their conclusions recommend, in
the first person, the full GENCODE set for finding variants that might matter
functionally and the reduced one for simpler interpretation
[@frankish2015gencoderefseq]. @sec-gencode-refseq has who was recommending,
and what the exome arm, whose figures are not quoted here, was captured
against. Variant interpretation belongs to the chapter that follows, and the
annotation's contribution to the call belongs here.

## MANE names one transcript per gene {#sec-mane}

The groups that built MANE give as their reason the absence of any agreed
convention for reporting variants clinically and for displaying them in a
browser [@morales2022mane]. That absence, they say, makes consistent
interpretation and reporting harder [@morales2022mane]. Their rule is one transcript per human protein-coding
gene, with exon sequence identical in the Ensembl/GENCODE and RefSeq copies so
either accession stands for the other [@morales2022mane]. The gap being closed
was measured once, on transcripts available in May 2018. The two groups'
separately designed pipelines had already picked the identical transcript for
14 per cent of protein-coding genes [@morales2022mane]. For 73 per cent the
choices differed only in untranslated regions, and for 11 per cent in the
coding sequence [@morales2022mane]. By the June 2021 release, labelled MANE
v0.95, a Select transcript existed for 97 per cent of human protein-coding
genes, 18,584 of them [@morales2022mane]. @sec-conventions sets the rule
beside the other conventions that name a default transcript.

The two pipelines behind a Select transcript do not score the same things.
Ensembl scores transcript expression, PhyloCSF constraint on the coding
region, CDS length and agreement with the APPRIS principal and Swiss-Prot
canonical isoforms, then takes the highest [@morales2022mane]. RefSeq Select
instead ranks binary parameters, the top two being prior use for clinical
reporting and coding-region conservation [@morales2022mane]. Across the
manually curated disease-associated genes reviewed, the MANE Select accession
matched both the most-used ClinVar transcript and the gnomAD v3.1.1 canonical
for 62.3 per cent [@morales2022mane]. The other 37.7 per cent differed in one
or both of those resources [@morales2022mane]. MANE's own authors chose both
comparators, and prior clinical use ranks first in one of the two selection
hierarchies [@morales2022mane].

One transcript per gene has a designed exception. MANE Plus Clinical covers
loci where pathogenic or likely pathogenic variants fall on exons the Select
transcript does not contain [@morales2022mane]. It had been released for 55
genes at the time of that report [@morales2022mane]. It was built backwards from the archive
rather than from biology. The starting point was every variant labelled
pathogenic or likely pathogenic in the ClinVar 20200513 release, taken
regardless of review status [@morales2022mane]. Transcripts with conserved
coding exons absent from Select that overlapped them were then reviewed by
hand [@morales2022mane]. Its builders looked only at exonic variants already
labelled in open resources, note that some laboratories keep theirs private,
and call the set unfinished [@morales2022mane]. GENCODE, reporting later, says
one transcript frequently fails to carry everything functionally and
clinically important in a gene, and counts 64 Plus Clinical transcripts
annotated so far [@mudge2024gencode]. The first count is of genes and the
second of transcripts, so the pair is no growth curve.

MANE's authors pre-empt the obvious misreading of their own resource. Picking
one transcript per locus is not a claim that a gene's biology reduces to it,
they write, and tissue- and development-specific isoform diversity is outside
the set's scope [@morales2022mane]. The paper is the collaboration writing
about itself, dozens of names under two addresses. Those are the European
Bioinformatics Institute and the National Center for Biotechnology
Information, which its title calls the set's joint owners [@morales2022mane].
So the 14 per cent was measured by the two pipelines whose choices had
diverged. Every MANE transcript ships with its paired identifier from each set
in a summary file named for the version [@morales2022mane].

## Reading MANE's coverage figures {#sec-mane-growth}

MANE's coverage is reported against two different counters. The 97 per cent of
protein-coding genes belongs to MANE v0.95 in June 2021 [@morales2022mane]. An
Ensembl Variant Effect Predictor tutorial reported MANE Select coverage of 78
per cent of human protein-coding genes for Ensembl release 104 of May 2021
[@hunt2021vep]. Those two releases are a month apart on the calendar, and no
record this chapter holds puts the two figures on one counter. So the pair is
neither a rise nor a fall in coverage. The lower figure is a self-report as
well. That tutorial states the set is chosen by the European Bioinformatics
Institute with the National Center for Biotechnology Information, and passes
on the recommendation to use it wherever one transcript must be reported
[@hunt2021vep]. Its own fifteen names sit under one of those two institutions,
two of them printed on the MANE paper's byline too
[@hunt2021vep; @morales2022mane].

A third party reading the MANE version 1.0 summary file counted 19,062 Select
records covering human protein-coding genes, and 58 Plus Clinical transcripts
[@tung2022texmst]. GENCODE's own 2023 report puts coverage at MANE v1.0 at
99.1 per cent of all human protein-coding genes and 99.8 per cent of clinical
genes, with the same 58 Plus Clinical models [@frankish2023gencode]. By MANE
version 1.3, in Ensembl release 112, Select held 19,288 transcripts over more
than 99 per cent of protein-coding genes, with 64 Plus Clinical transcripts
[@dyer2024ensembl]. Those Select totals are counted in three units, genes,
file records and transcripts, so the differences between them are not growth.
That 2023 report is GENCODE's own account of itself. Names on its byline
appear on the MANE paper and on the comparison of @sec-gencode-refseq
[@frankish2023gencode].

MANE's authors expected to finalise Select in early 2022 and to keep extending
Plus Clinical as new pathogenic variants are discovered [@morales2022mane].
How often a Select transcript is replaced is a different question, and none of
the sources read for this chapter measures it. The protein-coding-only scope
has gone as well. One line of Ensembl's 2025 report defines MANE as a
representative transcript for each protein-coding gene [@dyer2024ensembl]. The
same line records that certain non-coding RNAs judged clinically important now
have Select transcripts of their own, the first shipping in MANE version 1.4
with Ensembl release 113 [@dyer2024ensembl]. Ensembl's 2026 report counts 50
non-coding genes tied to disease at that version, RNU4ATAC among them
[@yates2025ensembl]. That counts genes of that kind inside the set, not the
non-coding Select transcripts shipped, which no line read gives.
