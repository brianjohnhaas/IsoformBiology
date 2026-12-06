### Assigning a footprint to one isoform {#sec-footprint-assignment}

A ribosome footprint is a short read. The sequence it lands on may belong to
more than one isoform of its gene. Attributing it to one of them is a step in
the analysis rather than an observation. Ribomap, the tool used to place
footprints on individual transcript isoforms, does not decide which isoform a
footprint on shared sequence came from [@wang2016ribomap]. It divides a footprint that could have
come from several isoforms between them, in proportion to the transcript
abundance estimated from RNA sequencing [@wang2016ribomap]. Those authors
present that as a gain in accuracy over mapping that ignores the ambiguity
[@wang2016ribomap]. The example they work through is a HeLa ribosome profiling
dataset [@wang2016ribomap]. In it, 14 per cent of the mapped reads sat uniquely on one place in one
isoform [@wang2016ribomap]. Another 64 per cent sat on several messages because
of alternative splicing [@wang2016ribomap]. Keeping the ambiguous reads lifted
the share of reads the tool could use from 7 per cent to 50 per cent
[@wang2016ribomap].

The rival isoform-level method makes the opposite assumption about shared
sequence [@calviello2020orfquant]. ORFquant, read here as a preprint, marks each exonic bin and each
splice junction as unique to one annotated transcript isoform or shared between
several [@calviello2020orfquant]. It takes a reading frame's scaling factor from
the coverage on its unique features where it has any [@calviello2020orfquant]. Only where a frame has no
unique feature at all does it estimate coverage by subtracting the signal
expected from the frames that overlap it [@calviello2020orfquant]. One rule
spreads the ambiguous signal across the isoforms it could belong to; the other
reaches for that signal last. A third convention appears in
the benchmark below, where every tool was fed only the uniquely mapping reads
[@tong2024riboseqtools].

Assigning a footprint to one isoform needs sequence that belongs to that isoform
alone, and the annotation does not supply it everywhere [@reixachs2020orqas].
Under Ensembl release 85 such a region exists for
34,554 of the 84,024 annotated human protein-coding isoforms, and for 29,447 of
the 48,928 mouse ones [@reixachs2020orqas]. Between 56 and 80 per cent of those
regions were validated by footprint density or by uniquely mapping reads
[@reixachs2020orqas].

A reference that holds one transcript per gene can rule the question out before
a single footprint is placed [@nguyen2026riboflowv2]. The human transcriptome
reference one 2026 preprint
pipeline reused was built on
GENCODE v34 and GRCh38.p13 [@nguyen2026riboflowv2]. It keeps transcripts flagged
APPRIS principal in a protein-coding gene whose start and stop codons are both
intact, and the longest of them where a gene had several
[@nguyen2026riboflowv2]. That step reduced 27,315 candidate transcripts to
19,736 [@nguyen2026riboflowv2].

The same preprint measured where footprints go under the two routes
[@nguyen2026riboflowv2]. The
measurement runs across 24 human ribosome-profiling libraries
[@nguyen2026riboflowv2]. A median 75.4 per
cent of footprints were found by both the genome and the transcript-set route,
and mapped uniquely to the genome [@nguyen2026riboflowv2]. A median 9.3 per cent
were found by both but multi-mapped in the genome [@nguyen2026riboflowv2].
Another 9.2 per cent were genome-only and unique, 4.5 per cent genome-only and
multi-mapping, and 1.0 per cent were found only by the transcript route
[@nguyen2026riboflowv2]. That last route admitted a read on a mapping quality of
at least 10 rather than on a uniqueness call [@nguyen2026riboflowv2]. That is a
threshold standing where a flag appears to stand. A median 52.4 per cent of the
shared multi-mappers tie, at equal alignment score, between a processed
pseudogene and a protein-coding gene [@nguyen2026riboflowv2]. A median 28.8 per
cent of the genome-only unique reads sit on exons the chosen reference
transcript does not contain [@nguyen2026riboflowv2]. Those figures describe
where a read was placed in the genome, not which isoform of a gene it came from.

Whether an isoform counted as translated at all turned on thresholds. In the
ORQAS pipeline an isoform was only put to the test if at least ten ribosome
footprints had been assigned to it after replicates were pooled, and if its
average RNA abundance exceeded 0.1 transcripts per million
[@reixachs2020orqas]. The test was then the evenness of
footprint coverage and the three-nucleotide periodicity along the frame
[@reixachs2020orqas]. The threshold separating translated from untranslated was
not derived from first principles [@reixachs2020orqas]. It was drawn around 929 human genes that
carry a single annotated reading frame and that the Human Protein Atlas reports
as protein-expressed in all 37 of its tissues [@reixachs2020orqas]. The
mouse threshold used 802 one-to-one mouse orthologues [@reixachs2020orqas]. An isoform
counted as translated if it fell within 90 per cent of that reference group's
coverage and periodicity distribution [@reixachs2020orqas]. The calibration
group is genes with one reading frame each. The threshold it fixes is then
applied to genes with several.

That pipeline reports no false-positive rate as such. The nearest figure it
gives is the share of isoforms with little or no RNA expression that nonetheless
landed inside the translation thresholds [@reixachs2020orqas]. Over isoforms of
Ensembl release 85, that was 0.7 to 0.9 per cent in the human samples and 0.1 to
1.5 per cent in the mouse samples [@reixachs2020orqas]. That bounds
one kind of mistake and not the other. An isoform that is expressed and
untranslated is the harder case, and the figure does not reach it.

Carried back to the annotation, the proportion of isoforms with translation
evidence shrinks twice [@reixachs2020orqas]. The denominators are 84,024 human and 48,928 mouse
protein-coding isoforms, taken from Ensembl release 85 [@reixachs2020orqas]. Of
those, 58 to 59 per cent
in human and 63 to 65 per cent in mouse reached 0.1 transcripts per million
[@reixachs2020orqas]. About 40 per cent of the expressed human isoforms and 41
to 54 per cent of the mouse ones were called translated [@reixachs2020orqas].
The alternative isoforms carrying independent translation evidence amounted to
roughly 10 per cent of all annotated alternative isoforms in either species
[@reixachs2020orqas]. The estimates behind those proportions were computed for
human on hg19 and mouse on mm10, after pseudogenes, isoforms under 200
nucleotides and isoforms with incomplete ends had been thrown out
[@reixachs2020orqas]. The footprint-to-isoform step was a modified Ribomap, with
RNA abundances estimated by Salmon serving as the prior [@reixachs2020orqas].

Three similar-looking proportions on one line of that paper have three different
denominators [@reixachs2020orqas]. Between 52.3 and 54.9 per cent of expressed human protein-coding
genes had more than one translated isoform [@reixachs2020orqas]. Between 3,471
and 3,570 human genes had an alternative isoform translated
[@reixachs2020orqas]. That is 52.6 to 55.5 per cent of the genes whose multiple
isoforms were expressed at RNA level [@reixachs2020orqas]. And 47.3 to 49.2 per
cent of all translated human isoforms were alternative rather than main isoforms
[@reixachs2020orqas]. All three are under Ensembl release 85 [@reixachs2020orqas]. The mouse figures
on the same line are 29.1 to 35.9 per cent, 577 to 898 genes at 27.6 to 34 per
cent, and 28.3 to 34.9 per cent [@reixachs2020orqas].

Run on the same samples, the two isoform-level methods agreed better about which
genes are translated than about which isoforms are, measured as a Jaccard index
[@reixachs2020orqas]. Some reading frames were called translated by only one
of the two, and those turned out to have little or no RNA expression
[@reixachs2020orqas]. The
discrepancy is largest where the microexon result lives [@reixachs2020orqas]. The isoforms ORQAS
called translated included more cases whose isoform-specific region ran under 51
nucleotides and under 29 nucleotides than ORFquant's did [@reixachs2020orqas].
In every sample tested it also called more microexons translated than ORFquant
did [@reixachs2020orqas]. Both comparisons are reported by ORQAS's own authors
[@reixachs2020orqas].

The rival method, reported in a preprint, gives its headline over denominators
of its own [@calviello2020orfquant]. In HEK293, ORFquant quantified translation for about 20,800 reading
frames in about 12,300 genes [@calviello2020orfquant]. Of those genes, 7,732 had
exactly one translated frame and more than 5,000 had several
[@calviello2020orfquant]. For about 80 per cent of genes the most translated
frame accounted for more than 80 per cent of the gene's translation
[@calviello2020orfquant]. In only 444 genes did it account for less than half
[@calviello2020orfquant]. Across six human cell lines the same frame was the
most translated one in every line for about 77 per cent of quantified genes
[@calviello2020orfquant]. For about 20 per cent of translated genes, different
frames take the majority of a gene's translation in different cell lines
[@calviello2020orfquant]. Those last two figures run over different
denominators, quantified genes and translated genes [@calviello2020orfquant]. Neither is the complement
of the other.

A separate benchmark changes the object from isoforms to reading frames. It
shows how far a call can move with the data. On high-quality ribosome-profiling
data from HeLa-S3, five widely used reading-frame callers agreed well about
annotated genes and barely at all about frames the annotation does not contain
[@tong2024riboseqtools]. All five called 8,781 annotated genes translated, put
at 74.1 per cent [@tong2024riboseqtools]. All five called only 235 unannotated
small frames, put at 2.3 per cent, while at least three called 1,549, put at
15.4 per cent [@tong2024riboseqtools]. Three of the tools called between 2.3 and
4.8 times as many small frames as the other two [@tong2024riboseqtools].

Analysed on lower-quality footprint data from the same cell line, the number of
annotated genes all five agreed on fell to 2,104, put at 19 per cent
[@tong2024riboseqtools]. One tool dropped to 3,525 genes and another to 5,894
[@tong2024riboseqtools]. Their counts of unannotated small frames called
translated fell to 203 and 13 respectively [@tong2024riboseqtools]. The quality
difference that moved those calls was a change from more than 70 per cent of
footprints in frame with known coding sequence to about 50 per cent
[@tong2024riboseqtools].

The same tool run at the two qualities also disagreed with itself
[@tong2024riboseqtools]. Three tools
recaptured 87 to 91 per cent of the annotated genes they had called translated
on the better data [@tong2024riboseqtools]. The other two recaptured only 32 to
53 per cent [@tong2024riboseqtools]. For unannotated small frames the recapture
was 17 to 25 per cent for the first three [@tong2024riboseqtools]. It was about
5 per cent for one of the others, and three frames in total for the last
[@tong2024riboseqtools]. Each of those figures is one tool measured against its
own earlier calls. None of them is agreement between tools.

Extending the annotation moved the calls as well. Merging a transcriptome
assembled from the sample's own long reads into the reference added 1,106
transcripts that GENCODE did not hold, against 141 from short reads
[@tong2024riboseqtools]. Run with RibORFv0.1 on the high-resolution HeLa-S3
data, that merge yielded 241 translated small frames found only with the
long-read assembly and 169 only with the short-read one [@tong2024riboseqtools].
The overall overlap was about 89 per cent [@tong2024riboseqtools]. Those authors
judged the gain over the reference alone marginal, and report that RiboCode gave
similar results [@tong2024riboseqtools].

Those five-tool figures come with a disclosure the paper makes itself. The
benchmark states that the Ribo-seq libraries it analyses were generated in its
authors' own previous study [@tong2024riboseqtools]. The entry for that study is
headed by Martinez, the third of the three names on its byline
[@tong2024riboseqtools]. It also states of the oldest of the five tools it
compares that its authors have themselves used it, in their own earlier studies,
to annotate the small coding frames of microproteins [@tong2024riboseqtools]. So
the comparison runs on libraries the
group itself generated, and one of the five compared tools is one the group had
used.

One benchmark uses simulated footprints whose transcript of origin is given
[@ueda2026ribotxalign]. In a 2026 preprint, a reference
built from the sample's own long-read RNA sequencing placed 98.70 per cent of
footprints at the right genomic position in HEK293T and 95.38 per cent in mouse
brain [@ueda2026ribotxalign]. Those figures run 17.22 and 19.61 percentage
points above a standard genome aligner [@ueda2026ribotxalign]. Short-read
references are reported as giving similar primary placement accuracy
[@ueda2026ribotxalign]. Placement in the genome is not the same question as
credit to an isoform. The isoform-level comparison is the abundance estimate,
and there the ordering reverses between species. Those transcript-level
abundances correlated with the simulated truth at a Pearson coefficient of
0.9784 on log abundances, against Ribomap's 0.9702 in human
[@ueda2026ribotxalign]. In mouse the figures are 0.9771 against Ribomap's 0.9848
[@ueda2026ribotxalign].

So a figure for isoform-resolved translation carries the rule that produced it,
the threshold that admitted the isoform, and the annotation release it was
computed over.

### Frames the annotation does not hold {#sec-unannotated-frames}

Footprint data can also be asked where the annotation holds no reading frame at
all. A survey mapped ribosome positions in six kinds of primary human cell and
in five tissues, and called 7,767 small reading frames translated on the
strength of profiles resembling those of known proteins
[@translationmap2022smorfs]. It also reports 603 small peptides confirmed at the
protein level, by integrating 456 mass-spectrometry datasets
[@translationmap2022smorfs]. The only text this corpus holds does not state how
the 603 relate to the 7,767 [@translationmap2022smorfs]. A frame called from the
shape of its occupancy is a candidate. What follows is what happened when
peptides were asked for.

The reference catalogue of frames outside the annotation grew sharply. It went
from 7,264 frames to 28,359 once length and start-codon filters were lifted and
nine studies were pooled [@chothani2026ncorfcatalog]. Of those 28,359, only
10,127 carried translation-signature scores in the same range as canonical
coding sequences [@chothani2026ncorfcatalog]. All of them were mapped onto
GENCODE v45 [@chothani2026ncorfcatalog]. The larger set is not the smaller one
plus additions [@chothani2026ncorfcatalog]. Of the 28,359, only 7,092 had already been in the first
catalogue, and the other 21,267 are new [@chothani2026ncorfcatalog]. So no
subtraction runs between the two totals.

Two of the catalogue's own statements bear on how it may be read. It says it
built the enlarged set by taking the seven datasets of its first catalogue and
adding two later ones, published in 2022 and 2023 [@chothani2026ncorfcatalog].
The entry for the 2022 addition is the high-resolution human translation map
just described [@chothani2026ncorfcatalog]. The scores it grades frames with were not devised
for it either, and the catalogue states that they had already been put to use in
the body-map translation project [@chothani2026ncorfcatalog]. So one of the
pooled datasets is a study this chapter cites on its own account, and that study
is not an outside count against the catalogue.

The boundary between the two catalogues matters in both directions. The seven
earlier datasets are the first catalogue [@chothani2026ncorfcatalog], and the
peptide work below assesses a 7,264-frame set under that same catalogue's name
[@deutsch2026ncorfpeptides]. The 2022 survey enters only with the later
additions [@chothani2026ncorfcatalog]. So the peptide figures below were not
computed on that survey's call set.

The peptide assessment of that first catalogue is itself read here as a
preprint. Searched against ordinary enzymatic digests, of which 96.3 per cent
were tryptic, the 7,264 frames yielded 484 peptides mapping to 183 of them,
about 2.5 per cent [@deutsch2026ncorfpeptides]. Only 37 reached the
two-unique-peptide standard the Human Proteome Project requires
[@deutsch2026ncorfpeptides]. That standard is met by 16,888 of 20,359 canonical
human proteins, or 83.0 per cent [@deutsch2026ncorfpeptides].

Short proteins are close to undetectable by that standard whether or not they
are annotated [@deutsch2026ncorfpeptides]. Of 36 curated small human proteins under 50 amino acids that
GENCODE already accepts, only two, 5.6 per cent, meet the Human Proteome
Project's verification requirements [@deutsch2026ncorfpeptides].

A different assay found far more of the same frames. Peptides presented on the
cell surface reached 1,785 of the 7,264 frames, 24.6 per cent
[@deutsch2026ncorfpeptides]. They came from 3,116 peptides in an aggregated HLA
immunopeptidomics build [@deutsch2026ncorfpeptides]. Those authors' own headline
is that at least 25 per cent of the catalogued frames give rise to a translation
product [@deutsch2026ncorfpeptides]. They attribute it primarily to
immunopeptidomics rather than to protease-digested samples
[@deutsch2026ncorfpeptides]. The 2.5 per cent and the 24.6 per cent therefore
share a denominator and differ in assay.

Which kinds of frame reach the protein level is not uniform
[@deutsch2026ncorfpeptides]. Against that 24.6
per cent average over the 7,264-frame catalogue, frames overlapping an upstream
region and frames inside coding sequence were detected more often than expected
[@deutsch2026ncorfpeptides]. Frames lying downstream in 3' untranslated regions,
and frames in long non-coding RNAs, were detected less often
[@deutsch2026ncorfpeptides]. Frames of 16 to 30 amino acids were 29.3 per cent
less likely to be detected than longer ones, 19.9 per cent against 28.1 per cent
[@deutsch2026ncorfpeptides].

In the HLA immunopeptidomics arm the false-discovery control on those
identifications was better than 0.1 per cent [@deutsch2026ncorfpeptides]. It was
estimated by giving each of the 7,264 frames its own matched decoy sequence
[@deutsch2026ncorfpeptides]. That arm also carries an agreement figure between
footprints and peptides, and it runs peptide-first. For the 691 frames
the HLA build matched with two or more unique peptides, the ribosome-profiling
data were inspected by hand [@deutsch2026ncorfpeptides]. Of those, 613, or 88.7
per cent, had enough footprint signal to support translation at that locus
[@deutsch2026ncorfpeptides]. That rate ran from 96.1 per cent in the group those
authors label high-confidence to 76.1 per cent in the low-confidence group
[@deutsch2026ncorfpeptides]. The two groups were split by how many studies had
reported each frame [@deutsch2026ncorfpeptides]. The denominator there is frames
that already had two peptides. So the figure is not the share of catalogued
frames with protein evidence.

Hand inspection thinned the conventional-proteomics evidence sharply
[@deutsch2026ncorfpeptides]. Of 42
frames with two supporting peptides and 141 with one, 30 and 36 respectively
survived inspection of the spectra together with the footprint data
[@deutsch2026ncorfpeptides]. Those authors concluded that only about 0.9 per
cent of the 7,264 catalogued frames yield high-quality peptide evidence
[@deutsch2026ncorfpeptides].

A second chain of attrition runs through the annotation tiers. Of the 7,264
frames, 37, or 0.5 per cent, had enough conventional peptide and footprint
support for the top annotation tier [@deutsch2026ncorfpeptides]. Inspecting the
spectra cut that to 20 candidates [@deutsch2026ncorfpeptides]. Inspecting the
gene models and the footprint signal cut it to 15, which those authors would put
forward for annotation as protein-coding genes [@deutsch2026ncorfpeptides]. The
count of 37 at the two-unique-peptide standard and the 37 at the top tier are
stated against different criteria.

The statistical control behind a false-discovery rate for unannotated frames can
itself be biased [@wacholder2023noncanonicaldetection]. In yeast,
reversed-sequence decoys tend to end in methionine
[@wacholder2023noncanonicaldetection]. Predicted peptides from short unannotated
frames tend to begin with the initiator methionine
[@wacholder2023noncanonicaldetection]. So targets outnumbered decoys at every
match rank for unannotated frames, while behaving normally for canonical ones
[@wacholder2023noncanonicaldetection]. Those authors warn that a biased control
gives a misleading rate and may let spurious identifications through
[@wacholder2023noncanonicaldetection]. With decoys reversed only after the
leading methionine, no list of unannotated proteins could be assembled at a 10
per cent false-discovery threshold at all
[@wacholder2023noncanonicaldetection]. After weighing evolutionary and
translation evidence, that study reported strong support for four unannotated
yeast proteins [@wacholder2023noncanonicaldetection]. Both halves of that are in
yeast, and in unannotated frames rather than in annotated human isoforms.

So a frame called from footprint occupancy is a candidate. The candidate list
shortens at every stage of inspection. How far it shortens depends on which
assay asked, and on which direction the question ran.
