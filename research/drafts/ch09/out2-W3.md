## A third catalogue changes the disagreement {#sec-three-catalogues}

Counted across three references rather than two, the human coding-gene total
resolves differently. One group merged Ensembl/GENCODE, RefSeq and UniProtKB
over gene sets contemporary with GENCODE v45
[@maquedano2025codingcatalogues]. That merge holds 21,871 coding genes, 19,268
of them called coding by all three, with 2,603, almost 12 per cent, carrying a
different status in at least one [@maquedano2025codingcatalogues]. Read from
one of the three instead, the count runs between 19,950 and 20,485
[@maquedano2025codingcatalogues]. Three sets of inclusion rules give three
answers, and no single number for how many coding genes the human genome has.

Part of the dispute is not about evidence. UniProtKB is built on proteins
rather than genes, which that group reports as the most obvious source of
discrepancy in its merge [@maquedano2025codingcatalogues]. One gene can carry
several of its entries, and one entry can stand for several genes of identical
protein sequence [@maquedano2025codingcatalogues]. A sixth of the 2,603 is a
single technicality. UniProtKB holds whole immunoglobulin sequences as
representatives, which neither of the other two can annotate, while RefSeq
labels the individual fragments other rather than coding
[@maquedano2025codingcatalogues].

The two merges also differ in their inputs. The earlier took in every UniProtKB
human proteome entry; this one dropped the unreviewed sequences
[@maquedano2025codingcatalogues]. Those were nearly all proteins of readthrough
genes and of immunoglobulin and T-cell receptor gene fragments
[@maquedano2025codingcatalogues]. Against that group's previous merge of 22,210
genes, the total is down to 21,871, and the number all three agree on has
fallen by 178 [@maquedano2025codingcatalogues].

## Readthrough genes carry a quarter of the gap {#sec-readthrough}

The disagreement is concentrated rather than spread. That group looked up why
each of the 2,603 genes went uncalled wherever it did, and its most common
explanations are readthrough genes, 669 of them, and genes carrying a
pseudogene annotation or tag, 484 [@maquedano2025codingcatalogues]. It gives
the two leading proportions itself.
Readthrough genes, every transcript of them a readthrough transcript, are 25.7
per cent of the genes the three sets do not agree on
[@maquedano2025codingcatalogues]. Another 18.6 per cent carry a pseudogene
annotation somewhere among the other two. Three quarters of the genes unique to
Ensembl/GENCODE are readthrough [@maquedano2025codingcatalogues].

The largest category may not survive long. That group reports an intention on
the Ensembl/GENCODE curators' part to move readthrough genes out of the coding
class, after which a good many three-way disputes will stop existing, it says
[@maquedano2025codingcatalogues]. That is a plan and not a release, with no
date and no count attached.

The disagreement is also closing, in a comparison built to show it. That group
redid its 2018-against-2025 comparison with immunoglobulin and T-cell receptor
gene fragments and readthrough genes held out of both ends
[@maquedano2025codingcatalogues]. On that restricted comparison agreement
covers 249 genes more, and 717 fewer genes fall outside the three-way
intersection, 32.3 per cent fewer disagreements
[@maquedano2025codingcatalogues]. The two categories held out are among the
largest it lists. Ensembl/GENCODE is left holding just 112 coding genes that
RefSeq and UniProtKB do not both also call coding, which that group offers as a
demonstration that the MANE and GIFTS collaborations have worked
[@maquedano2025codingcatalogues]. The full merge of @sec-three-catalogues runs
the other way, with both categories in it.

One headline figure travels with neither condition nor scale: 99.5 per cent of
the coding genes Ensembl/GENCODE annotates agree with the other two databases,
with no denominator printed and no statement of which of the two merges it was
computed on [@maquedano2025codingcatalogues]. And the recount is
not independent of the catalogue that figure belongs to. Its byline gives a
single address, the Bioinformatics Unit of the Spanish National Cancer Research
Centre in Madrid [@maquedano2025codingcatalogues]. The annotation project's own
status paper places that centre inside GENCODE, evaluating mass-spectrometry
evidence for annotated and proposed proteins. It also lists that unit among its
affiliations and carries two of the recount's three byline names
[@mudge2024gencode]. Reading the repeated names as the same people is this
book's step. The recount also takes each gene's representative from APPRIS
principal transcripts, which the same line says feed how MANE Select
transcripts get chosen [@maquedano2025codingcatalogues]. It therefore scores
partly through a resource that feeds what it measures.

## Variant calls depend on the transcript set {#sec-variant-annotation}

Two published comparisons swapped the transcript set and nothing else. The
first annotated 80,981,575 variant calls against RefSeq release 57 of January
2013 and against Ensembl version 69 of October 2012
[@mccarthy2014transcriptchoice]. The calls come from 276 whole genomes weighted
towards disease [@mccarthy2014transcriptchoice]. Ensembl offered 208,677
transcripts against RefSeq's 105,258, a factor of about two by this book's own
division of the two release totals, and the annotator used 115,901 of the one
and 41,501 of the other [@mccarthy2014transcriptchoice]. The two annotations
matched on 85 per cent of calls overall, and on only 44 per cent of putative
loss-of-function variants [@mccarthy2014transcriptchoice]. Those authors call
that figure a matching rate and an overall agreement rate, got from one program
run with two different transcript sets [@mccarthy2014transcriptchoice].

The shortfall is not spread evenly over the genome. Variants in non-coding RNA
and untranslated regions fell furthest below the overall rate, exonic and
intronic variants beat it, and no percentage is attached to any class
[@mccarthy2014transcriptchoice]. The larger set also returned more: more than
2,000 extra frameshift insertions or deletions, and more than 1,000 extra
gained or lost stop codons [@mccarthy2014transcriptchoice]. Software is the
other free parameter, and swapping it instead is the control. Two programs on
one Ensembl set matched exactly on 86.5 per cent of the 637,841 variants either
called exonic, and on 65 per cent of loss-of-function calls
[@mccarthy2014transcriptchoice]. Those authors call the program effect the
smaller of the two [@mccarthy2014transcriptchoice]. That comparison was written
from a single university, over three addresses all of them departments or
centres of it [@mccarthy2014transcriptchoice]. Of this chapter's head-to-head
comparisons of two reference annotations, it is the one whose address block
names neither project, which @sec-what-a-reference-is-for takes up.

The second swap exchanged GENCODE for RefSeq, under Ensembl VEP version 76. Of
the 1000 Genomes variants that both sets annotate at a transcript, 3.1 per cent
got different consequence calls under GENCODE Comprehensive than under RefSeq
NXR, and 1.1 per cent under Basic [@frankish2015gencoderefseq]. Both figures
count the discordant class alone. A variant is discordant when both sets
annotate it and disagree, unique when only one annotates it at all
[@frankish2015gencoderefseq]. Most of the difference sits in the second class.
Of 1.36 million variants mapping to Comprehensive or RefSeq NXR, 68 per cent
mapped to both, against 82 per cent of the 1.1 million mapping to Basic or
RefSeq NXR [@frankish2015gencoderefseq]. None of those figures carries a
geneset release. The variant methods name only Ensembl release 76 and the flags
that pick the genesets. The pair the paper does print, GENCODE v21 against
RefSeq Annotation Release 106, belongs to its transcript comparison, and its
introduction numbers RefSeq as Release 67 instead [@frankish2015gencoderefseq].

That comparison put roughly 30 per cent of loss-of-function calls in conflict
between the two sets [@frankish2015gencoderefseq]. Coding-sequence variants
agreed in more than 90 per cent of cases under every condition tested, while
non-coding and untranslated-region variants were discordant in up to 56 per
cent [@frankish2015gencoderefseq]. Two reconciliation projects, which
@sec-conventions dates, have been pushing the two sets' coding sequences
together for years. That is part of why the coding-sequence class behaves best,
and it can explain no part of the conflict. The 30 per cent is a rate of
conflict and the 44 per cent a rate of agreement, which that paper's own line
nonetheless sets in one series. Those authors put the difference down to the
change of program, from Annovar to VEP, or to both genesets having moved
[@frankish2015gencoderefseq]. They offer the result as a choice rather than a
defect. The comprehensive set captured more loss-of-function, coding and
splice-region variants than the fullest RefSeq set, the basic set less
discordant annotation and fewer unique variants of those classes
[@frankish2015gencoderefseq]. Their conclusions recommend, in the first person,
the full set for finding variants that might matter functionally and the
reduced set for simpler interpretation [@frankish2015gencoderefseq].
@sec-gencode-refseq has who was recommending, and what the exome arm was
captured against.

## Clinical reporting runs on RefSeq {#sec-lab-practice}

What laboratories use has been measured, by one of the two annotation projects
itself. Its survey was fielded in 2018 and drew 788 responses from 32
countries, 40 per cent of them from the United States and 19 per cent from the
United Kingdom [@morales2021primarytranscripts]. Some questions were optional,
and not every respondent answered every one [@morales2021primarytranscripts].
One question about where a respondent works splits the results, and 285 of
them, 36 per cent, chose clinical diagnostics or clinical research
[@morales2021primarytranscripts]. Its authors say they used the survey's
recommendations to guide their collaborative work with the other project on the
joint one-transcript-per-gene set [@morales2021primarytranscripts], so the
measurement and the standard it fed are not independent.

Asked which reference sequences they use to report variants, clinical
respondents answered 73 per cent for RefSeq against 24 per cent for Ensembl and
GENCODE [@morales2021primarytranscripts]. Another 27 per cent reported Locus
Reference Genomic sequences as well, against 4 per cent of the non-clinical
respondents [@morales2021primarytranscripts]. On the genome build the same
paper gives two answers for the same respondents: its results text puts the
clinical group at 71 per cent for GRCh37, the legend of the figure meant to
show that result at 45 [@morales2021primarytranscripts].

What the two groups want from a single transcript differs. Clinical respondents
went for the one spanning the greatest number of clinically relevant variants,
at 64 per cent [@morales2021primarytranscripts]. The non-clinical group
preferred the more abundant transcript, at 75 and 68 per cent across two
framings of a trade-off question [@morales2021primarytranscripts]. Neither
group wanted to be held to one transcript, 77 per cent of all respondents
preferring not to interpret against a single transcript unless it were the only
one known [@morales2021primarytranscripts].

The assumption the survey was built on points away from one of its results. Its
authors wrote down that laboratories reporting through accredited pipelines
need results consistent from one patient to the next, since an update would
oblige them to re-accredit a pipeline and re-map accumulated in-house data
[@morales2021primarytranscripts]. Asked for the single most important property
of a transcript's sequence, 48 per cent of all respondents chose that it match
the reference assembly [@morales2021primarytranscripts]. Fewer than 10 per
cent, pooled across the two questions that asked it, put any priority on the
sequence never changing [@morales2021primarytranscripts]. That figure is across
all respondents and about a sequence, while the assumption is about accredited
laboratories, so the contrast is not squarely drawn. In discussion the same
authors give 6 per cent, from a different question, for the option never to
update, and read that as a community which will tolerate change
[@morales2021primarytranscripts].
