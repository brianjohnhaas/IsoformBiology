### The enzyme largely sets which junctions appear {#sec-digest-reach}

On its own, trypsin cannot reach every residue of a protein. A digest presents
the fragments an enzyme leaves, and trypsin leaves fragments that end in lysine
or arginine. One study digested about 21,030 reviewed canonical human protein
sequences in silico. The release those sequences came from is not stated. Inside
a detectable window of 7 to 35 amino acids, allowing up to two missed cleavages,
trypsin yielded 2.3 million peptides [@sinitcyn2023deepproteome]. Those peptides
reach 9.9 of the proteome's 11.5 million residues, or 86 per cent. The six
enzymes of that study together yield 7.4 million peptides and reach 99 per cent
[@sinitcyn2023deepproteome]. Both of those coverage figures count residues of
the reviewed canonical proteome. A residue is not a junction, and the
distinction does the work in what follows.

Junction-spanning peptides are a minority of what any digest leaves. About 30
per cent of the peptide sequences identified across six cell lines spanned a
junction between coding exons [@sinitcyn2023deepproteome]. Trypsin gave the
lowest share of the six enzymes used there, roughly 25 per cent against 28 to 32
per cent [@sinitcyn2023deepproteome]. That shortfall has a cause in the sequence
itself. Lysine and arginine are the two residues trypsin cleaves after. Both are
over-represented among the residues encoded at the ends of coding exons and
across junctions, lysine by 2.37-fold and arginine by 1.94-fold against the
composition of all human coding transcripts [@wang2017trypsinjunctions]. One of
the two sits at that position in 24.9 per cent of all distinct junctions in the
human coding genome [@wang2017trypsinjunctions]. The enzyme cuts where the
evidence would have to be.

Covering a proteome and covering its junctions are therefore different
achievements. A second in-silico digest shows how different. It cut the human
proteome with six enzymes of its own, keeping only fully cleaved peptides of 8
to 25 residues that map uniquely to the genome [@wang2017trypsinjunctions]. On
that basis trypsin covers 46.9 per cent of the proteome. It covers only 38.8 per
cent of junctions, 70,726 of them, and just 3.2 per cent of the
lysine-or-arginine junctions, 1,454 [@wang2017trypsinjunctions]. Chymotrypsin
covers almost the same share of the proteome, 46.8 per cent. It covers 49.0 per
cent of junctions, 89,371, and 49.5 per cent of the difficult ones, 22,564
[@wang2017trypsinjunctions]. Between those two, the enzyme covering slightly
more of the proteome covers far fewer of its junctions.

Nor do the enzymes reach the same junctions. That study's six proteases between
them make 161,125 junctions detectable in principle, and only 1,029 of those are
detectable with all six, so the sets barely overlap [@wang2017trypsinjunctions].
Those two counts are possibilities rather than observations. Adding a
chymotrypsin analysis to a tryptic one raised junction-spanning peptide
detection by 37 per cent, and reached over a thousand junctions fully tryptic
digestion cannot produce [@wang2017trypsinjunctions]. The same paper ran two of
the enzymes on one cell line. Trypsin verified 10,168 junctions there and
chymotrypsin 6,131 [@wang2017trypsinjunctions]. Chymotrypsin nevertheless
reached 1,581 lysine-or-arginine junctions against trypsin's 743. Of the 3,686
junctions seen only with chymotrypsin, 1,362, or 37 per cent of them, could not
have been produced by a fully cleaved tryptic peptide at all
[@wang2017trypsinjunctions]. Those counts belong to one cell line. The two
figures of 37 per cent are different quantities: one is a rise in peptide
detection, the other a share of junctions.

The study that digested six cell lines measured two further properties. The
first of them is transcript abundance. Detection rates for junctions present in
every isoform of a gene and for junctions present in only some were comparable
across transcript abundance [@sinitcyn2023deepproteome]. Both levelled off near
40 per cent of total junctions detected at the highest abundances, and that
maximum required all six of its proteases together [@sinitcyn2023deepproteome].
The second property is the direction of the event, and the reason is arithmetic.
An isoform that includes an exon presents two junctions to the digest. The
isoform that skips it presents one. At equal abundance, inclusion is therefore
twice as likely to be caught [@sinitcyn2023deepproteome]. That puts the most
favourable inclusion level for detecting the skipped form at about 33 per cent,
close to the observed peak near 30 per cent [@sinitcyn2023deepproteome]. Whether
a skipped form is caught therefore depends in part on how many junctions it
presents.

Whether a junction can be seen is a different question from whether an isoform
can be told apart from its siblings. No study read for this book answers the
second question on a single denominator. Three figures in this chapter's sources
come near it, and no two of them are measured on the same thing. The first was
measured on one human cell line against GENCODE v35. Peptide evidence alone
could not separate the isoforms in 2,600 protein groups there
[@miller2022longreadproteogenomics]. Of those groups, 1,434 were resolved to one
isoform by noting that it carried more than 90 per cent of the transcript
abundance. A further 295 held two or more isoforms each above 30 per cent and
could not be reduced at all [@miller2022longreadproteogenomics]. Of the isoforms
that were resolved, 73 per cent cannot produce a uniquely assignable peptide
between 7 and 50 residues long. That holds under any one of Arg-C, Asp-N,
chymotrypsin, Glu-C, trypsin or Lys-C [@miller2022longreadproteogenomics]. Of
the 387 that could, 86, or 22 per cent, were confirmed by a unique peptide
turning up in the multi-protease dataset those authors used for validation
[@miller2022longreadproteogenomics]. That 73 per cent describes isoforms drawn
from the groups peptide evidence had already failed to separate. It is not a
property of annotated isoforms in general.

The second figure was measured in one tissue. Heart mass spectra were searched
against a database built from that tissue's own splice junctions. In that search
6,351 genes had translated isoform sequences, and 5,731 of them, or 90.4 per
cent, could be confirmed by at least one isoform [@lau2019junctionmapping]. But
of all the translated isoform entries in the same database, only 23 per cent
were pinned down by a peptide mapping to exactly one entry
[@lau2019junctionmapping]. The gene-level figure and the entry-level figure are
not two readings of one quantity. That database was built under rules the paper
states. The reads were aligned to an Ensembl GRCh38.89 index with the matching
annotation file. The translation frame, and the transcript start and end of
every splice pair, were then taken from that same annotation
[@lau2019junctionmapping]. A translated peptide was admitted if it read through
in the annotated frame without a frameshift or a premature stop. Three stated
fallbacks allowed other readings, one of them a frame other than the annotated
one. In every case the peptide was admitted only if it could be joined back onto
a SwissProt canonical sequence across a ten-residue overlap
[@lau2019junctionmapping].

The third figure is database-wide rather than sample-based. Of 148,042 sequences
in the whole human UniProt collection at release 2012_10, only 81,444, or 55.0
per cent, carry even one tryptic peptide unique to them
[@alpi2014trypticsearchspace]. Of those 81,444, some 8,603 are Swiss-Prot
isoform entries. Isoform-specific peptides made up 6 per cent of the unique
peptides available [@alpi2014trypticsearchspace]. Among the 1,302 entries whose
unique peptides had evidence in every mass-spectrometry repository checked, just
10 were isoform entries [@alpi2014trypticsearchspace]. The three figures point
in three directions. One counts isoforms that cannot be distinguished, one
counts database entries that were, and one counts sequences carrying any unique
peptide at all, so no arithmetic runs between them.

What does reach the protein level is skewed by event type. It is not a uniform
sample of what RNA shows. Of the non-canonical peptides identified across 12
human tissues, 64.6 per cent came from exon skipping, against 64.8 per cent of
the RNA-detected events [@lau2019junctionmapping]. Mutually exclusive exons
supplied 16.3 per cent of peptides against 7.2 per cent of RNA events. Retained
introns supplied 5.6 per cent against 10.0 per cent [@lau2019junctionmapping].
In total 3,418 uniquely mapping peptides at 1 per cent false-discovery pointed
to as many as 1,555 non-canonical isoforms across 1,189 genes
[@lau2019junctionmapping].

That study also reports a proportion across the human tissues it analysed. Only
1 to 3 per cent of uniquely mapping distinct peptide sequences corresponded to a
non-canonical isoform [@lau2019junctionmapping]. Those authors read that as
consistent with most genes having one principal protein form. They explicitly do
not rule out regulated alternative forms [@lau2019junctionmapping].

The same study is candid about how fragile its novel identifications are. Of the
peptides it reported, 1,385 in 681 genes were absent from the reviewed UniProt
entries, including their isoforms. Of those, 566 were absent from the unreviewed
set as well, and 453 peptides in 366 genes were absent from RefSeq
[@lau2019junctionmapping]. Those sequences scored worse on average than
non-canonical peptides already in the databases. Those authors say that may mean
some are false positives. They also allow two other readings of the same scores:
that alternative isoforms are simply scarcer, and that the miscleaved peptides
which lysine-rich junctions tend to yield are penalised by the scoring tool
[@lau2019junctionmapping].

One study has put numbers on detection itself. It worked in yeast, over frames
the annotation does not hold. Of 18,947 proteins predicted from unannotated
yeast frames, 2,496, or 13 per cent, yield no tryptic peptide of detectable size
[@wacholder2023noncanonicaldetection]. The comparison figure is 11 canonical
yeast proteins, or 0.2 per cent. The average unannotated protein offers 6.7 such
peptides and the average canonical one 62 [@wacholder2023noncanonicaldetection].
Simulation at the observed 6 per cent per-peptide detection rate predicts that
only 22 per cent of the unannotated proteins would be seen even so
[@wacholder2023noncanonicaldetection]. A narrower calculation took only the
frames with a real chance of being seen. Restricted to the 448 unannotated yeast
frames long enough and translated hard enough to stand a chance, the expected
yield at a strict score threshold was 5.41 detected peptides
[@wacholder2023noncanonicaldetection]. One was observed, inside a simulated 95
per cent interval of one to ten. The statistics therefore predicted how little
peptide evidence would turn up.

Those authors then draw an explicit negative conclusion, and they draw it for
unannotated yeast frames. Short length, low translation rate, amino-acid
composition and transmembrane content together account for the detection gap.
Canonical yeast proteins of the same size and translation rate are equally
rarely seen [@wacholder2023noncanonicaldetection]. On that basis, those authors
say, not finding a protein in mass-spectrometry data supports no inference that
it is unstable, preferentially degraded or non-functional, beyond what its low
expression already implies [@wacholder2023noncanonicaldetection]. The scope of
that conclusion is yeast and unannotated frames. The argument cuts the other way
as well. Nothing above is evidence that an undetected isoform is present.

One aggregated plant proteome has been read for how often two protein isoforms
of a locus are seen at once. Those searches ran against Araport11, which that
paper calls a reannotation of the *Arabidopsis thaliana* genome
[@reyes2026arabidopsisproteome]. The peptide set was filtered from 471,196 peptides down
to the 32,110 that map to one isoform or to a subset of a locus's isoforms
[@reyes2026arabidopsisproteome]. On that set, more than one protein variant was
supported at 950 loci, out of the 22,479 loci where any peptide was found at
all. The 950 break down as 923 loci with two isoforms, 26 with three and one
with four [@reyes2026arabidopsisproteome]. Those authors read that count as
higher than had previously been documented. Its denominator is loci with a
peptide, not isoforms, junctions or database entries. So it does not stand
beside the figures above.

### Sample-specific databases shift the count {#sec-search-database}

Both studies below changed the list of sequences the spectra were compared
against. The first built that list from the sample's own long-read
transcriptome, and very little new sequence came of it. Jurkat spectra were
searched against the sample-derived database, and the candidate spectra were
inspected by hand [@miller2022longreadproteogenomics]. That yielded 14 novel
peptides, each reporting a distinct event such as an upstream start codon, a
retained intron or a new exon. Of those 14, 6 mapped to a single isoform, and so
identified a full-length protein isoform outright
[@miller2022longreadproteogenomics]. That is the same study whose unique-peptide
figures sit in @sec-digest-reach, where a database built from one tissue's own
junctions also appears.

A second study built its list from the splice-junction usage of the cells it
then searched. That junction-trained list was added to the reference databases
rather than put in their place. Searching the junction-trained, reviewed-protein
and RefSeq databases together improved identification of splicing-derived
proteoforms by 28 per cent over the reviewed-protein database alone
[@agosto2019customdatabases]. The same search gave peptide evidence for 554
alternate proteoforms across 274 genes in one T-cell line. Of those 554, 92, or
about 16 per cent, were identified with confidence only by the junction-trained
database, and about 10 per cent only by RefSeq [@agosto2019customdatabases]. The
junction-trained database reached 140 proteoforms RefSeq did not. The 28 per
cent is the gain of all three databases together over the reviewed-protein
database alone, and not of the junction-trained database by itself.

No database rescues a peptide the instrument will not weigh. Skipping exon 6 of
LEF1 is a splicing event those authors had studied for years, and they could not
measure its protein consequence at all. Tryptic digestion of the skipped form
yields a 55-amino-acid peptide whose mass-to-charge ratio falls outside the
instrument's scan range [@agosto2019customdatabases].
