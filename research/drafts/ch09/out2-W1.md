## Catalogue size is a policy choice {#sec-per-gene-counts}

A catalogue's size is the output of a policy, and the policy is written down. At
coding loci GENCODE release 7 held 140,066 annotated alternative transcripts
[@harrow2012gencode]. The contemporaneous UCSC geneset held 66,612 and RefSeq
38,157, and not all GENCODE models are full length. On the same line that
project reports 89 per cent of RefSeq coding sequences matching exactly in all
three. It explains that by Ensembl's and UCSC's automatic pipelines taking
RefSeq cDNA as input. Agreement resting on a shared input is not corroboration.
Still, 33,977 GENCODE coding transcripts fell in neither of the other two sets.
That paper names no release for either set it was compared against.

A project can do the same to itself. The first CHESS release raised the
protein-coding transcript count from RefSeq's 127,718 to 266,347, about 13.1
isoforms per protein-coding gene [@pertea2018chess]. Its third release requires a
valid open reading frame at every protein-coding locus, treats anything else as
transcriptional noise, and lists about five transcripts per protein-coding gene
[@varabyou2023chess3]. In the releases that paper compares, RefSeq's shortest
human protein is the 25-amino-acid ribosomal protein RPL41. GENCODE holds 1,259
protein isoforms shorter than that, and CHESS holds 14.

A release is part of the count. CHESS 3 states two other catalogues' releases in
its body text: GENCODE 41, with 110,309 protein-coding transcripts at 19,419
loci on the primary chromosomes, and RefSeq 110, with 129,740 such transcripts
at 19,884 genes and no region given
[@varabyou2023chess3]. The two sets of counts are not on one footing.

None of this is a disagreement about biology until each rule is stated. The
fullest statement belongs to that first CHESS release, which assembled
transcripts from thousands of GTEx samples at some 700,000 genomic locations
[@pertea2018chess]. Of those locations the authors judged about 42,000, six per
cent, to be functional gene loci.

## CHESS discards most of what it assembled {#sec-what-counts-as-noise}

The judgement came from a stack of thresholds rather than an assay. Assembly
across the GTEx samples produced 30,467,424 transcripts, 62 per cent of them
single-exon [@pertea2018chess]. Models already matching RefSeq or GENCODE were
kept, as were those carrying protein-coding evidence. The rest had to appear in
at least ten samples at a mean TPM of 1 or more, or exceed a TPM of 13.87, the
level reached by outliers among transcripts already known. Further rules removed
retained introns and all but the ten most abundant novel models at a locus. One
step removes pre-messenger-RNA models, working from RefSeq and GENCODE intron
annotations. Another throws out a novel model that matches a transcript already
known [@pertea2018chess]. Three of those tests are defined against the
catalogues CHESS extends, which makes its filter partly circular.

One rule did most of the work. Among assembled transcripts overlapping nothing
annotated in either reference, only 2.7 per cent carried even one intron
[@pertea2018chess]. The intronless ones went out as noise or pseudogenes unless
highly expressed with a candidate coding sequence. What survived is published as
a gene count of 42,611 genes, against 36,082 in RefSeq. For a transcript unique
to the catalogue, those authors say the primary evidence of function is its
presence in the GTEx data, with further evidence possibly required.

The coding half of the judgement was made by domain homology. A screen on
structure, length, homology and repeat overlap left a candidate set
[@pertea2018chess]. Everything in it without a Pfam or NCBI conserved domain hit
was then discarded. That left 317 transcripts, clustered into 224 candidate new
protein-coding genes. Confirmation from outside was rare: unmatched mass spectra
from 30 human tissues and cell types yielded peptides supporting four of those
224.

The third release brought in predicted structure, ColabFold running on 194,780
proteins under 1,000 amino acids from a loosely filtered superset of the same
assemblies [@varabyou2023chess3]. Successive rules on score, length and
duplication ended with 11,225 transcripts added. That catalogue keeps everything
it judges non-functional out of its primary database, and faults others for
carrying such models, sometimes with no warning tag, because they confuse
analysis software and mislead. The sentence making that case says the authors
have described the problem themselves. What it cites is a transcriptional-noise
measurement whose three authors are this catalogue's first author and its last
two, and @sec-surplus-models reads it.

The same group says the classification can be wrong. Transcripts treated as noise
in the catalogue they simulated from might be rarely expressed functional
isoforms [@varabyou2021noise]. They argue their abundance conclusions would hold
even so.

## What a transcript must show to get in {#sec-admission-rules}

Set side by side, the published rules test evidence and completeness rather than
biology. GENCODE grades a model by how it was made. Level 1 is hand-built and
confirmed by RT-PCR-seq, or a pseudogene three separate strategies agreed on
[@harrow2012gencode]. Level 2 lacks that confirmation, and level 3 is a
prediction from Ensembl's automatic pipeline. In release 7 the three levels held
9,019, 118,657 and 33,699 transcripts, so the confirmed level was much the
smallest, and those counts are not current. The pseudogene rule made agreement
between three separately produced sets the test, at a 50 bp overlap, and the
7,183 all three agreed on were tagged level 1.

RefSeq's rule is completeness rather than abundance: a coding region must look
full length, a transcript at least nearly complete, and fragments stay out
of the database [@pruitt2012refseq]. At release 49, 92.5 per cent of human
protein-coding transcripts carried a curated status of validated or reviewed.
That share covers one part of the database only, since the model records lie
beyond those status codes' reach, so it does not contradict
@sec-gencode-refseq's model share. The GENCODE capture long-read
project made full length a pass-or-fail test, demanding independent support at
both ends [@lagarde2017cls]. On the human capture data that gave 65,736
full-length models.

In release 7 roughly 62 per cent of protein-coding loci carried a polyA site,
the narrower of the two features GENCODE counts [@harrow2012gencode]. At
the 5' end about 65 per cent of the start sites annotated in that release
overlapped no CAGE tag cluster. That is a rate of missing support over annotated
start sites. Those authors put it down to the narrow tissue coverage of the CAGE
set. The two percentages count different things in opposite directions.

A readthrough transcript needs to look full length, with two independent lines
of evidence behind it. RefSeq held 120 such loci at that release, out of
358 carrying a readthrough association of any kind [@pruitt2012refseq]. Manually
created lncRNA records are preferred at three or more exons, a shorter structure
needing other evidence instead, with histone marks and polyA-seq data named for
placing a transcript's ends [@oleary2016refseq]. At the
time of that 2016 report RefSeq held more than 540,000 eukaryotic lncRNA records,
more than 6,700 of them curated and only a few hundred functionally
characterised.

PhyloCSF runs against each new human and mouse GENCODE release, feeding
candidate lists to annotators, and one targeted mouse pass yielded 64 new
protein-coding genes [@frankish2021gencode]. CHESS 3 reduces its rule for coding
loci to one test: every transcript must carry a valid open reading frame
matching the protein it is said to encode, anything else counting as
transcriptional noise [@varabyou2023chess3]. A second filter removes predicted
proteins shorter than one fifth of the longest at their own locus. That a
severely truncated protein is very unlikely to work is stated rather than
tested.

## A biotype is a decision about the evidence {#sec-biotypes}

Labelling runs in a fixed order, and the order is what decides the count. Structure is settled first, the locus is placed
in one of three broad classes, and only then are finer
transcript-level labels attached, as an attempt to say what the transcript does
[@harrow2012gencode]. The functional label is the last and least certain step.
Genes are not labelled directly: a locus counts as protein-coding if it holds
one protein-coding transcript, so one label can change the gene's class
[@mudge2024gencode].

What a label often records is what the evidence could not settle. GENCODE states
that an incomplete structure makes the biotype hard to call
[@mudge2024gencode]. The same
passage reports that a truncated three-prime untranslated region can make a whole
gene read as unexpressed under poly-A primed quantification. That sentence closes
with a numbered reference and gives no count of affected models, so the cost is
cited and not measured.

Protein-coding genes with a loss-of-function mutation in the reference had been
annotated as polymorphic pseudogenes, and from release 40 they are protein-coding
instead [@frankish2023gencode]. The trigger was the pangenome, where one gene
exists as functional and non-functional alleles across assemblies.

RefSeq files some transcripts as non-coding on grounds it offers as examples, a
likely nonsense-mediated decay problem among them. In that 2012 report 1,134 of
its non-coding transcripts sat at 797 loci it classifies as protein-coding
[@pruitt2012refseq]. Per-biotype counts for a named release come from CHESS 3,
arguing for its own valid-ORF rule: 33,750 GENCODE transcripts tagged retained
intron and 20,933 tagged nonsense mediated decay at protein-coding loci in
release 41 [@varabyou2023chess3]. Those are one catalogue's recount of another,
and @sec-annotation-growth's release tables count transcripts by the gene's
biotype instead.

## Ribo-seq ORFs stayed out of the reference {#sec-translation-evidence}

A consortium led by the annotation projects, read here as a preprint, gives two
doubts behind keeping ribosome profiling out of reference catalogues:
whether a translated open reading frame recurs in another experiment, and whether
it does anything in the cell [@mudge2022riboseqorfs]. Those authors call the
consequence circular, because leaving the frames unannotated prevents the
research that would resolve either doubt.

Annotation status fixed the catalogue's size before any evidence test ran.
Remapping every reported frame onto the Ensembl release 101 transcriptome of
August 2020 set aside 1,767 that mapped to no transcript there
[@mudge2022riboseqorfs]. A further 423 overlapping pseudogenes and 560 lying in
frame inside an annotated coding sequence were excluded. Collapsing
near-identical variants then left a working set of 7,264.

Recurrence became the criterion, because the studies pooled differed in protocol
and in the pipeline that called the frames: a frame counted as replicated if
more than one dataset reported it, which 3,085 of the 7,264 did
[@mudge2022riboseqorfs]. The pass rate differed sharply by class, 62.8 per cent
of overlapping upstream frames against 12.8 per cent of downstream ones.

Replication shows only that the profiling signal is consistent
[@mudge2022riboseqorfs]. Failure to replicate does not make the other 4,179
false, since coverage of human cell types was thin. The 16-amino-acid floor for
admission is a convenience rather than a biological boundary. Mass spectrometry
was not an admission test either, the metadata merely recording whether the
original study had reported a unique peptide, as it had for 424 replicated
frames. Only 75 of the 3,085 replicated frames, 2.4 per cent, carried a positive
PhyloCSF score, which those authors argue is hard to read in short coding
sequences.

What the reference then took is counted in tens. Calling a gene protein-coding
does not require certainty, only the judgement that coding is the most likely
reading of the evidence. On that standard GENCODE annotated 10 frames from the
phase I catalogue as protein-coding, with 15 more having become protein-coding
over the preceding two years [@mudge2022riboseqorfs]. Those admissions were one
project's own act inside a consortium effort, resting mainly on a score that the
same sentence says shows protein evolution rather than function. A later GENCODE
screen ran PhyloCSF over more than 230,000 novel unannotated frames, alongside
mass spectrometry of MHC class I-bound peptides [@frankish2023gencode]. About 70
carried strong signals of having evolved as all or part of a coding gene. Those roughly 70 led to real
annotation changes, and that paper gives no proportion.


