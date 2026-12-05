## GENCODE grows by revision as well as addition {#sec-gencode}

What this section reports is largely GENCODE's account of GENCODE. The human
and mouse annotation began with curators working locus by locus along each
chromosome, and became project-based only once that first pass was finished
[@mudge2024gencode]. Long reads arrived by targeted capture sequencing and a
supervised workflow, TAGENE, built so that machine-generated models could reach
close to manual-curation quality at scale, which is the aim the project set
[@mudge2024gencode]. No agreement rate against manual curation was found in the
literature read here, and the measured audits of curation are in
@sec-curation-audit.

Capture brought in lncRNA models in quantity, over 140,000 new human and
132,000 new mouse ones, which the project calls roughly three-fold and six-fold
increases [@mudge2024gencode]. The vast bulk first appear in v47 for human and
M36 for mouse [@mudge2024gencode]. Its own summary of two years of releases
puts growth in lncRNA, with protein-coding counts moving only incrementally and
over 37,000 existing human and mouse models modified [@mudge2024gencode].

The coding side is permissive by design. The project generally tags an
alternative transcript as coding when translation of it is mechanistically
plausible [@mudge2024gencode]. It is therefore confident about which genes are
protein-coding, and much less so about which isoforms are [@mudge2024gencode].
GENCODE Primary takes every MANE Select and MANE Plus Clinical transcript plus
a minimal computationally selected remainder [@mudge2024gencode]. For now it
considers only full-length protein-coding transcripts, it averaged two
transcripts per protein-coding gene in its first human release, and it is to
become the browsers' default [@mudge2024gencode]. Ensembl's own report has it
there already, the default across its tools from release 114 rather than the
comprehensive set [@yates2025ensembl]. Release 115 then carried about 121,000
new protein-coding transcripts from TAGENE, a 2.4-fold increase that those
authors say necessitated the Primary methodology [@yates2025ensembl]. The
default moved first, and the increase is reported for the release after it.
GENCODE expects transcript counts in the tens to hundreds per gene to become
normal, and states plainly that the function of many of them will be unknown
[@mudge2024gencode].

## Annotation growth is a net figure {#sec-annotation-growth}

Two different quantities in this literature are both called protein-coding
transcript counts. GENCODE's release statistics are tabulated by gene biotype
rather than transcript biotype [@frankish2021gencode]. Human release 35 held
154,580 transcripts at protein-coding genes [@frankish2021gencode]. That counts
every transcript at such a locus whatever its own label, so nonsense-mediated
decay and retained-intron models sit inside it [@frankish2021gencode]. The
equivalent table for release 41 gave 167,599 transcripts over 19,370
protein-coding genes [@frankish2023gencode]. By release 47 the count was
170,270, while transcripts at lncRNA genes went from 54,291 to 191,106
[@mudge2024gencode]. The other rule admits a transcript only when its own
biotype is protein-coding. On ten sampled Ensembl releases that series runs
from 79,431 at v76 to 89,374 at v109 [@page2025annotations]. Set beside
167,599, the 89,374 reads as a disagreement about annotation size, and is a
difference of definition.

No document read for this chapter relates a GENCODE version number to an
Ensembl release number, so the two series cannot be joined into one curve.
Transcripts per gene against release cannot be drawn from the literature at
all. One study that retrieved the annotation reported 87,814 protein-coding
transcripts over 19,988 human protein-coding genes at GENCODE V40
[@tung2022texmst].

Those tables' rules sit in their captions. One report's Table 1 excludes
readthrough loci spanning more than one protein-coding gene
[@mudge2024gencode]. It prints no transcript count for the pseudogene, small
RNA and IG/TR biotypes [@mudge2024gencode]. The release 41 table states the
same readthrough exclusion [@frankish2023gencode].

Counted one way, a total can rise while the models under it come and go. Across
ten sampled Ensembl releases, RNA isoform annotations rose from 194,305 in v76
to 252,798 in v109 [@page2025annotations]. Meanwhile 2,091 annotations present
in both the 2019 and 2021 releases were no longer present in 2023
[@page2025annotations]. The protein-coding-biotype subset grew more slowly and
lost models too [@page2025annotations]. At the gene level the series is not
even monotonic: annotations rose by 1,792 in 2015 and fell by 2,505 in 2016
[@page2025annotations]. Of the gene bodies present in both the 2019 and 2021
releases, 149 were absent from 2023, which those authors read as a drop or an
identifier change [@page2025annotations]. The 2014 and 2015 annotations were
recounted with their alternative contigs excluded, so the early endpoint is
these authors' figure [@page2025annotations]. All three series come from one
report by five authors at a single university [@page2025annotations].

GENCODE's early releases lost protein-coding loci rather than gaining them. The
project reported its protein-coding locus count decreasing significantly
between releases 3c and 7 [@harrow2012gencode]. It attributed that almost
entirely to removing poorly supported automatic models, 1,004 of them between
3c and 3d alone [@harrow2012gencode]. One paper carries a transcript count
across the early releases, and gives two values for its first release
[@jalali2016gencode]. Its introduction has 83,725 transcripts, on the authority
of earlier reports, and its results 87,852 from its own integration of the
release files [@jalali2016gencode]. Over the first 24 releases that count grew
to 199,005, of which 79,865 were protein-coding [@jalali2016gencode].

## Deletion and reassignment between releases {#sec-churn}

In GENCODE, deletion is routine rather than exceptional. One audit of the
release files found an average of 2,160 transcript annotations removed at each
update [@jalali2016gencode]. The largest cull, V20 in 2014, dropped 11,410 of
them [@jalali2016gencode]. Of 251,614 transcript models appearing in any of 24
releases from 2008 to 2015, 54,840 kept their annotation in every version
[@jalali2016gencode]. That paper neither defines that consistency further nor
decomposes the remainder, and its own first release held 87,852 models
[@jalali2016gencode].

Labels move both ways and sometimes reverse. Of 10,718 transcripts that crossed
between the protein-coding and lncRNA labels, 6,560 moved out of protein-coding
and 5,463 moved the other way [@jalali2016gencode]. Among them, 688
protein-coding annotations returned to protein-coding after a spell as lncRNA
[@jalali2016gencode]. That audit's lncRNA class bundles 23 sub-biotypes, so a
move into it is a move out of protein-coding, not a move to a long non-coding
RNA [@jalali2016gencode]. The vocabulary moved too: 70 transcript biotypes were
used across the releases audited, only 17 in every release
[@jalali2016gencode]. By V24, 56,095 gene identifiers from earlier releases
were no longer present [@jalali2016gencode]. Only 285 of them were among the
39,777 loci then listed by the HUGO Gene Nomenclature Committee
[@jalali2016gencode].

By its 2021 report GENCODE's demotion pipeline had flagged more than 2,475
human genes annotated as protein-coding as possible non-coding
[@frankish2021gencode]. Of about 1,000 reviewed, 119 had been removed or
reclassified [@frankish2021gencode]. Over the seven human releases 35 to 41 a
stable headline count concealed traffic both ways [@frankish2023gencode].
Ninety new protein-coding genes were annotated and 30 existing ones deleted,
while 89 were promoted into the biotype and 63 demoted out of it
[@frankish2023gencode]. Counted on those sampled Ensembl releases, 89
protein-coding gene bodies carried in both 2019 and 2021 were absent from the
2023 one [@page2025annotations]. RefSeq's pipeline-generated model records,
with accessions beginning X, can be deleted at any time after manual review,
while its separately maintained known subset is not governed that way
[@pruitt2012refseq]. No comparable per-release deletion rate for RefSeq or
Ensembl was found in the literature read here.

The churn reaches the genes clinicians use. The report that sampled those
Ensembl releases took 497 medically relevant genes that gained an isoform
annotation between Ensembl v96 and v109, expressed above a stated threshold
[@page2025annotations]. For 171 of them, 34.4 per cent, the new isoforms
together carried more than 25 per cent of the gene's expression in all nine
GTEx tissues examined [@page2025annotations]. Narrowing to isoforms that add
protein rather than only structure does not shrink that: 184 of a different
denominator of 452 genes, 40.7 per cent, met the same criterion
[@page2025annotations]. At DYM, the isoform annotated between 2019 and 2023
took 100 per cent of the gene's expression in putamen [@page2025annotations].
It was not the primary isoform in four other tissues where it was detected
[@page2025annotations]. The expression half of that work is a reanalysis of the
nanopore GTEx material of @sec-gtex-long-read, 88 samples narrowed to 58 in
nine tissues [@page2025annotations]. Where genes matched between the MANE set
and GTEx's GENCODE V26 annotation, 14,007 carried unchanged transcript numbers
and identifiers [@tung2022texmst].
