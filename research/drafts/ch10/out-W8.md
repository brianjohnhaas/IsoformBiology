## Reclassifying variants with RNA evidence {#sec-vus}

Clinical variant interpretation has the same problem in a form where a single
patient's result depends on it.

The ACMG/AMP framework already asks whether a variant perturbs splicing, and
spreads that question across six evidence codes: PVS1, PS3, PP3, BS3, BP4 and
BP7. As of the ClinGen Sequence Variant Interpretation splicing subgroup's
review there was no standardised approach to interpreting such molecular
information [@walker2023application]. The subgroup says that has contributed to
the variation between different expert panels' specifications. That paper is
read here as a preprint, and this book holds its published form as an abstract.

The published form of those recommendations assigns each kind of splicing
observation to a named code. Experimental RNA evidence that a variant yields
transcripts with loss of function is carried by repurposing PVS1_Strength
[@walker2023application]. RNA showing no splicing impact for intronic and
synonymous variants is carried by BP7. PS3 and BS3 are reserved for
well-established assays measuring functional impact that an RNA splicing assay
does not capture. PS1 applies when a variant's predicted RNA effect matches
that of a known pathogenic variant. These are recommendations for an existing
framework, and not measurements.

Where PVS1 is applied to a canonical dinucleotide variant on splicing assay
data rather than on prediction alone, the subgroup recommends annotating the
code itself, as PVS1_Strength (RNA) [@walker2023application]. The reason given
is to keep predicted loss of function from being read as observed. Where a
curation system cannot carry the annotation, the reliance on assay data goes in
the criterion's explanation and in the overall evidence summary.

Benign evidence is upweighted in mirror image. A silent substitution shown in
vitro to have no splicing impact is recorded as BP7_Strong (RNA)
[@walker2023application]. The same annotation extends to intronic variants
irrespective of position and of what was predicted.

The controls belong to the recommendation rather than to the protocol. A PVS1
or BP7 code resting on an experimental RNA result should be thought of as
carrying its full weight only where the RNA was patient germline material
[@walker2023application]. The subgroup names fresh blood, cultured lymphocytes
and lymphoblastoid lines, or whichever tissue matters where a gene's expression
is tissue-restricted. It states as a requirement that any naturally occurring
alternative splicing be established first in control samples of the matching
tissue, or a normal isoform can be read as a variant effect
[@walker2023application].

Where one allele produces several aberrant transcripts, the advice is not to
pick one. The subgroup recommends assigning a PVS1 strength to each transcript,
pooling transcripts of equal strength, then weighting a conservative overall
strength by each transcript's relative contribution to total expression, the
full-length transcript included [@walker2023application].

The subgroup also names the five parts of its own scheme it expects to be
hardest to implement. The first three are judging similarity of predicted
effect between a variant and a known pathogenic comparator, assigning baseline
PVS1 weights, and deciding when partial impact or a complex aberration profile
should downweight a PVS1 or BP7 code [@walker2023application]. The other two
are removing PP3 or BP4 once RNA data has upgraded a variant to PVS1, and
recording splicing data on missense or in-frame insertion-deletion variants
without applying any code. That last case is the one where the protein
functional data needed to account for all mechanisms is absent.

The two abstracts of those recommendations do not scope BP7 alike. The preprint
abstract offers that code for RNA showing no splicing impact in intronic and
synonymous variants, and in missense variants once an effect on protein
function has been ruled out [@walker2023application]. The published abstract
names intronic and synonymous variants and stops there. Whether the
recommendation itself differs between the two versions cannot be read in this
book's corpus.

One diagnostic laboratory working on monogenic diabetes mapped the same
observations onto different codes. It combined the generic ACMG/AMP criteria
with the Australasian consortium's RNA recommendations, and recorded RNA
evidence under PS3 rather than PVS1 [@bouvet2023monogenic]. PS3 went in place
of PP3 where the aberrant transcript was out of frame, and PM4 where it was in
frame. The exception was in-frame skipping of exons the monogenic-diabetes
expert panel calls essential, where PS3 was applied. PM1 went in where the
splice shift hit a well-established functional domain, and PP2 was withdrawn
for GCK missense variants shown to act by splicing [@bouvet2023monogenic]. The
two schemes assign an RNA result to different codes.

## What routine RNA testing moved {#sec-reclassification}

What RNA evidence would do to a backlog has been modelled, by a clinical
laboratory that is the single affiliation on the paper. It modelled the
evidence as one point in the Sherloc classification framework
[@truty2021spectrum]. Its pool held 16,965 unique splicing variants of
uncertain significance. It set an upper bound of 5,200 of them, 31 per cent,
that might be classified likely pathogenic or likely benign on that evidence.
Of those reclassifications, 4,851, or 93 per cent, would land on the benign
side, against 389, or 7 per cent, on the pathogenic side [@truty2021spectrum].
That describes where variants sit relative to thresholds, rather than observed
RNA results. By this book's own arithmetic the two arms add to more than that
bound, so neither figure follows from the other.

For most of the pool the model projects no classification. For 69 per cent of
those unique splicing variants of uncertain significance, 11,765 of 16,965, a
classification would still fall short, because no other applicable evidence
category existed to combine with the RNA result [@truty2021spectrum].

The diagnostic series below counted movement rather than projecting it. Each
has its own denominator, so their shares are not one quantity measured several
times.

One diagnostic laboratory has published what its own RNA testing did to 202
suspected splice-altering variants, referred between 2015 and 2023 and
classified under the ACMG/AMP criteria, whose version the lines read do not
name [@drost2025routinerna]. An effect on splicing was demonstrated for 63 per
cent, 128 of 202. Of the 177 variants classified uncertain beforehand, 54 per
cent, 96 of 177, were reclassified on the splicing result. Of the same 177, 48
per cent, or 85, were upgraded to likely pathogenic or pathogenic
[@drost2025routinerna].

Of those 202 referrals, 176, or 87 per cent, had been flagged as potentially
spliceogenic by a laboratory specialist [@drost2025routinerna]. The flag was a
greater-than-10-per-cent change in two of the four predictions in one
commercial software package. Patient tissue was assayed for 179 of the 202. Of
those, 71, or 40 per cent, were skin-biopsy fibroblasts cultured with and
without cycloheximide to inhibit nonsense-mediated decay, 105, or 58 per cent,
PAXgene blood, and 3 amniotic fluid. Exon trapping was used in 37 cases, 14 of
them alongside patient RNA. Results came back between two weeks and four months
after the initial genomic test [@drost2025routinerna].

The decision path there was shared rather than a laboratory's. The specialist
flagged the variant, the clinical geneticist requested the analysis and
counselled the patient, and a multidisciplinary team discussed the findings
[@drost2025routinerna].

A second diagnostic series, in neurogenetic disorders, ran targeted RNA
analysis on whole blood. It reclassified 79 per cent, 30 of 38, of potentially
spliceogenic variants found in patients tested at one commercial laboratory
[@ichikawa2026targeted]. Of those, 18 went from uncertain to pathogenic or
likely pathogenic, one likely pathogenic variant was upgraded to pathogenic,
and 11 were downgraded to likely benign. Those classifications used the
ACMG/AMP standards and guidelines, whose version the lines read do not name.

That series also counted what settled nothing. Of the 38 variants, 21 per cent,
8 of them, did not change classification [@ichikawa2026targeted]. In 3 the RNA
data were inconclusive, and in 5 the other lines of evidence were absent or too
weak. One of the inconclusive three was a canonical acceptor variant at a
NAGNAG tandem site. Either motif can serve as the splice site there, and the
single-amino-acid difference that results left no evidence that could be
assigned at all.

One series states that it classified by the subgroup's recommendations, and
shows its codes. @sec-rnaseq-diagnosis gives that protocol and its cohort. In
nine individuals with a candidate splice variant, blood-mononuclear-cell RNA
sequencing let PVS1 be applied for three of them, moving those variants to
class 5 [@decock2025pbmc]. For a fourth, in-frame aberrant splicing allowed a
moderate-strength code that moved the variant from class 3 to class 4. For the
DDX3X variant in a fifth, splicing was affected and the variant stayed class 3.
The cryptic acceptor site 8 base pairs upstream produced an in-frame deletion
of two serine residues outside a critical region of the protein
[@decock2025pbmc].

Movement in those nine ran in both directions. With no clear aberrant splicing,
the variants in three of the nine individuals went from uncertain to likely
benign, class 2 [@decock2025pbmc]. Seven of the nine were reclassified in all,
leaving two unchanged, one already class 5 and one held at class 3.

Construct-based assays have moved variants as well. Minigene assays on 36
prioritised GCK, HNF1A and HNF4A variants from one monogenic-diabetes
diagnostic database reclassified 23 of 31 variants of uncertain significance,
74 per cent, as likely pathogenic [@bouvet2023monogenic]. That gave a molecular
diagnosis to 34 families comprising 60 patients. Five variants that did produce
splicing anomalies stayed uncertain, because the minigene result was unclear,
showing residual full-length transcript, or multiple transcripts, or both
[@bouvet2023monogenic]. Those classifications used the generic ACMG/AMP
criteria with the Australasian consortium's RNA recommendations, the scheme
named above.

A calibrated reporter assay has also moved variants. ParSE-seq's own
calibration made strong PS3 and strong BS3 available to it. Its results in
cardiomyocytes reclassified 9 SCN5A variants of uncertain significance to
likely pathogenic and 2 to likely benign, out of 42 with an interpretable
result [@oneill2024parseseq]. Of 34 variants ClinVar held under conflicting
interpretations, 28 moved to likely benign and one to likely pathogenic. Benign
functional evidence was applied only to synonymous and intronic variants,
because a normal splicing result says nothing about a missense variant's
protein [@oneill2024parseseq]. That is one gene, and the assay is
construct-based.

A consortium series recorded both the informative rate and the reclassification
rate. Across 74 families with diverse monogenic conditions triaged to PCR-based
RNA testing on blood, fibroblasts, urothelia or biopsy, the assay returned
interpretable data in 96 per cent of cases [@standardized2022rnadiagnostics].
Reclassification followed for 75 per cent of variants, and a genetic diagnosis
was provided for 64 per cent of recruited cases, under that consortium's own
standardised protocols. This book's corpus holds that work as an abstract, and
holds no variant count behind the 75 per cent.

An eligibility audit at one laboratory bounds what RNA evidence could reach
there. Of 1,987 unique variants reported from clinical exome sequencing at one
laboratory, 7.6 per cent, or 152, met all four criteria for RNA analysis at
once [@vannoy2026rnaguided]. The four are a putative splicing effect,
sufficient expression in blood, a loss-of-function disease mechanism and a
characterised gene. Of those 152, 54 were variants of uncertain significance,
which is 5.2 per cent of the 1,035 uncertain variants reported. Of the nine
cases actually recruited for RNA testing, 5 of 7 uncertain variants were
upgraded and 2 remained uncertain [@vannoy2026rnaguided]. Which tissue
expresses a gene deeply enough to assay is the subject of
@sec-rnaseq-diagnosis.

A classification may never have been reached at all. In a 235-patient
ataxia-telangiectasia cohort, 36 mutational events were rated probably or
possibly amenable to an oligonucleotide under that study's own taxonomy
[@kim2023asoframework]. Of those events, 22 per cent, 8 of 36, had previously
been classified pathogenic or likely pathogenic in ClinVar as that study read
it. A further 50 per cent, 18 of 36, stood as likely benign, uncertain or
conflicting. Another 28 per cent, 10 of 36, were absent from ClinVar altogether
[@kim2023asoframework]. About 17 per cent were absent among the events that
study did not rate amenable. Those are database statuses rather than
reclassifications, and the denominator is events.
