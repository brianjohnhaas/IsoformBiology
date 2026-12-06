## Evidence strength derived, not assigned {#sec-rna-calibration}

Evidence strength for a splicing assay result can be derived from reference
variants. It does not have to be assigned by agreement. The ClinGen
splicing subgroup, read here as a preprint, set no generic quantitative threshold
for how much aberrant transcript makes a variant pathogenic
[@walker2023application]. It pointed instead to two gene-specific thresholds from
the literature. A BRCA1 variant is not to be called pathogenic for hereditary
breast-ovarian cancer while 20 to 30 per cent of the functional transcript is
still expressed. In cystic fibrosis carriers with normal lung function, more than
25 per cent full-length CFTR transcript in respiratory epithelium sufficed for
function. The same subgroup asks that construct data alone be applied at lower
weight where the system has not been calibrated against clinical data. Construct
size excludes large exons and regulatory sequence, results depend on cell type
and promoter, and a percent-spliced-in threshold needs separate consideration per
tissue.

That calibration has since been done for a minigene assay
[@canson2026constructassays]. It was retrospective, against ClinVar
classifications of October 2025. One panel excludes canonical splice-site
dinucleotide variants, and holds 83 benign or likely benign and 28 pathogenic or
likely pathogenic variants. In it, 27 of the 28 pathogenic variants expressed 80
per cent or more predicted loss-of-function transcript. That is a likelihood
ratio of 80.04, confidence interval 11.39 to 562.24, which is pathogenic strong,
or 4 points. At the other end, 76 of the 83 benign variants expressed 20 per cent
or less. That ratio is 0.02, interval 0.00 to 0.30, which is benign strong, or
minus 4 points. Including the dinucleotide variants raises the set to 249 and
moves neither strength. The two ratios become 78.00, interval 11.11 to 547.44,
and 0.01, interval 0.00 to 0.05.

The middle of the scale is where derivation fails. Excluding the dinucleotide
variants, the band above 20 and below 50 per cent held 5 benign and no pathogenic
reference variants. Its likelihood ratio is 0.26, with an interval from 0.02 to
4.62. The band from 50 to below 80 per cent held one of each, giving 2.96,
interval 0.19 to 45.84 [@canson2026constructassays]. With the dinucleotide
variants in, the two bands held 5 against 2 and 1 against 7 variants, giving 0.20
and 3.50. Those authors judge the confidence in all four estimates too low. They
suggest applying no evidence for either band, rather than the supporting or
moderate strength the point estimates would give.

The reference sets behind those ratios were pruned in ways the headline figures
do not show [@canson2026constructassays]. Variants summarised as uncertain, 188
of them, or conflicting, 2, came out of the sets. So did 43 pathogenic or likely
pathogenic variants whose DNA-level consequence was nonsense, frameshift or a
deletion in a critical domain. A further 28 went out on a missense consequence,
because another mechanism could explain their pathogenicity. Two pathogenic or
likely pathogenic variants expressing 20 per cent or less predicted
loss-of-function transcript were then excluded as outliers on review. One more
came out after a check for circularity, which found that the only submitters who
had not used the minigene data disagreed with each other. The sets ended at 83
benign or likely benign and 166 pathogenic or likely pathogenic variants.

The same authors set out what any calibration of RNA evidence against database
classifications has to reckon with before it can be called clinical
[@canson2026constructassays]. They write of assays whose read-out does not say
what kind of aberration occurred. A spliceogenic variant need not be pathogenic,
and a non-spliceogenic one need not be benign. Pathogenic and likely pathogenic
ClinVar controls may themselves have been classified partly on splicing data,
which makes a retrospective calibration circular. Likely benign controls can
reach that class with no clinical data at all, on variant type or position and
prediction alone. Reading the circularity point as bearing on their own
retrospective calibration is this book's inference, and not those authors'
statement.

The ceiling on such evidence is expected to move. Those authors anticipate that
revisions introduced in version 4.0 of the ACMG/AMP guidelines will cap the
maximum weight applicable to a variant producing transcripts predicted to undergo
nonsense-mediated decay at 6 points [@canson2026constructassays]. They add that
clinical calibration is not required to apply a PVS1 (RNA) code when a
patient-material assay shows complete impact or no impact. Its value lies instead
in setting the threshold for partial impact.

That calibration is not an outside check on the scheme it calibrates. Names from
the subgroup's byline recur on the calibration's byline, and the two documents'
affiliation blocks name institutions in common. Treating repeated name strings as
the same people is this book's reading of two bylines, which neither document
states.

A different kind of assay has been calibrated too, though not on the same scale
and not into the same codes. A multiplexed splicing reporter recovered 47 ClinVar
control variants from an induced-pluripotent-stem-cell-derived cardiomyocyte
assay [@oneill2024parseseq]. The scoring followed the ClinGen Sequence Variant
Interpretation scheme for turning control results into an odds of pathogenicity.
Of the 47, 24 of 25 pathogenic or likely pathogenic variants spliced abnormally
and 21 of 22 benign or likely benign variants spliced normally. That gives an odds
of pathogenicity of 21.1 for an abnormal result and 0.042 for a normal one. Both
clear that scheme's thresholds of 18.7 and 0.053 for strong PS3 and strong BS3.
The HEK293 version, on 31 pathogenic or likely pathogenic and 27 benign or likely
benign controls, gave 26.13 and 0.032. That work was done in SCN5A alone. It
files its RNA evidence under PS3 and BS3, rather than under the codes the
splicing subgroup recommends.

Where no calibration is available the rules take a different form. One laboratory
wrote down its own downweighting [@bouvet2023monogenic]. PS3 fell from strong to
moderate whenever a residual full-length transcript remained or the splicing
pattern was unclear. Where one allele gave several transcripts the weakest
applicable criterion was taken, unless the strongest-criterion transcript was
clearly the main product. BS3 went to the one intronic variant with no splicing
defect. It was withheld from missense variants, whose protein-level effect a
splicing assay cannot exclude.

Another laboratory applies no quantitative threshold at all. Thresholds for
abnormal splicing have been suggested within the ACMG criteria, but that series
set no criterion of its own for how much abnormal splicing was required
[@drost2025routinerna]. It judged each case on all available evidence, and
upgraded several variants to likely pathogenic on a small aberrant fraction. One
BLTP1 variant was upgraded because complete loss of function is not compatible
with life. A MIB1 variant showing about 50 per cent abnormal splicing of the
allele that carries it went up because the missense change itself was likely to
perturb the protein. Seven NF1 variants went up on the strength of a recognisable
phenotype.

Prediction, measurement and the classification on record can disagree three ways
at once for a canonical splice-site variant. MGP c.94+2T>C retains approximately
80 per cent residual wild-type
transcript in a full-length gene-splicing assay [@lin2026splicing]. SpliceAI
gives it a donor-loss score of 0.97. ClinVar lists it as likely pathogenic at
one-star review status, on a single clinical submission whose affected status is
unknown.

The grey zone around a canonical site has been measured for one substitution
class. Approximately 15 to 18 per cent of GT>GC (+2T>C) donor substitutions leave
some residual wild-type transcript behind, at levels that vary
[@lin2026splicing]. Among disease-associated variants the figure is 15.6 per
cent, 7 of 45. Among variants assayed in a full-length gene-splicing assay it is
18.4 per cent, 19 of 103. The magnitudes differ sharply between those two sets,
the seven disease-associated variants reaching only trace amounts up to 15 per
cent of normal.

## Decay removes the transcript to be read {#sec-assay-limits}

Three constraints bound what the assay can see. The transcripts are read in part
rather than whole. RT-PCR and both targeted and whole-transcriptome RNA-seq
report which splicing events occurred, and not the complete exon structure of the
resulting mRNA, as the guideline subgroup states in a preprint
[@walker2023application]. The same statement adds that comprehensive long-read
data is still lacking for many disease-susceptibility genes. The tissue has to
contain the transcript. One transcriptome-directed diagnostic study solved cases
with RNA sequencing from both whole blood and skin fibroblasts
[@transcriptome2021directed]. Among those cases blood failed to show the
causative defect in half, and fibroblasts failed in none. Those authors report
fibroblasts expressing clinically relevant genes more highly and more
consistently than blood. The abstract never gives the size of that group of
cases, so the half has no retrievable denominator. The variant class that most
needs observing is also the
one decay removes. Nonsense, frameshift and often canonical splice-site variants
introduce premature termination codons and trigger nonsense-mediated decay, which
is likely to leave the affected transcript at a very low expression level
[@peymani2022rna].

How much inhibiting decay changes the number a threshold would be applied to has
been measured [@quartesan2026amplrs]. The series is a preprint and holds five
patients. One of them carried the deep-intronic POLR3A c.1909+22G>A variant. In
fibroblasts, targeted long-read sequencing put partial retention of intron 14 at
about 1.1 per cent of coverage at that locus, against 0.4 per cent in controls.
Cycloheximide raised it to 7.0 per cent, a 6.4-fold enrichment. Skipping of exon
14 from the same variant went from 4.4 to 8.1 per cent of patient reads, against
about 0.4 per cent in controls.

Inhibition does not always change the picture. For the PYROXD1 c.85-5A>G variant
in the same series the aberrant transcript already accounted for 80.6 per cent of
reads. That proportion was unchanged after inhibition, with PYROXD1 expression
similar in treated and untreated cells. Those authors read it as the aberrant
transcript partly escaping decay, because the premature stop codon lies close to
the start codon.

A second series shows the same effect as a shift rather than as a difference in
detection. Its protocol and its cohort are already given at
@sec-rnaseq-diagnosis. Aberrant splicing was visible in both untreated and
cycloheximide-treated cultured blood mononuclear cells [@decock2025pbmc]. In two
individuals the measured aberrant fraction was higher after treatment, rising
from 27 to 49 per cent in one and from 31 to 44 per cent in the other.

The generalisation those authors draw is awkward for any scheme that reads
evidence strength off an aberrant fraction. Across their five patients, the
aberrant transcripts that mattered for the disease sometimes made up only a small
share of the reads. They were enriched only partly by inhibiting decay. Those
authors argue that low-abundance aberrant transcripts can still be clinically
meaningful, and should not be dismissed [@quartesan2026amplrs].

That same targeted amplicon-based long-read sequencing of fibroblasts or blood
validated all five candidate non-coding variants in those patients
[@quartesan2026amplrs]. They sit one each in GDAP1, OPA1, POLR3A, PYROXD1 and
SPG11. The assay resolved exon skipping, intron retention, cryptic splice-site
activation and pseudoexon inclusion, with several abnormal isoforms arising from
one variant in two of the genes. All five were candidate variants going in, so
five out of five is a validation count and not a sensitivity. That reading is this
book's, and not a statement in the preprint.

When no tissue will do, a construct takes over. In a 202-variant diagnostic
series, exon trapping was used in 23 cases, for three kinds of reason
[@drost2025routinerna]. No tissue with sufficient detectable expression could be
obtained, the GTEx median transcripts-per-million being too low or too variable
for genes such as ALK, RYR1, MYH6, MYH8 and SLC6A1. In other cases an
RNA-sequencing finding needed independent support. Or the effect was uncertain in
tissue RNA, often for want of a heterozygous single-nucleotide polymorphism to
phase it.

The construct can also produce nothing to interpret. In one group's earlier work
only 33 of 119 wild-type full-length gene-splicing constructs, 28 per cent, gave
one clean band of the size expected after transfection [@lin2026splicing]. In the
case reported here the wild-type BAP1 construct yielded no clear RT-PCR bands.

Phasing is a precondition and not a refinement. In one consortium series,
amplicons that also spanned another segregated heterozygous variant were vital
for the clinical interpretation of 22 of 79 variants
[@standardized2022rnadiagnostics]. They were needed both to assign the splicing
event to an allele and to tell complete from partial mis-splicing. Only that
study's abstract is held in this book's corpus.

For variants that reduce but do not abolish normal splicing, the recommended
measurement is allele-aware [@walker2023application]. Detect allele-specific
expression directly where the variant sits in an exon or activates a cryptic
intronic site. Another route is a common exonic variant in cis with it. A third
is a percent splicing index, computed as reads supporting the aberrant event over
all reads covering it. The threshold for each RNA source and assay protocol is to
be
calibrated against known pathogenic and benign variants, rather than imported.

Allele-specific expression bears on what a coding variant does. Earlier work
cited by one allelic-expression study put allelic imbalance at 30 per cent or
more of genes in a given cell type. Measured with targeted deep sequencing in ten
tissues of one individual, allelic ratios varied across tissues more than gene
expression levels did [@kukurba2014allelic]. Those authors read that as a sign
that knowing a gene's expression level may not be enough to tell how far a
damaging allele is exposed.

## Laboratories disagree, then mostly agree {#sec-lab-concordance}

Disagreement between laboratories classifying the same variants has been measured
with denominators. Of 6,169 variants in 308 genes that at least two of four
United States clinical laboratories had interpreted in ClinVar as of January
2016, 88.3 per cent were concordant [@harrison2017clinical]. That splits into 62.3 per cent, 3,845 variants, in exact agreement, and 26.0 per cent,
1,600 variants, differing only between pathogenic and likely pathogenic or
between benign and likely benign. The remaining 724 variants, in 148 genes,
carried interpretation differences. The measurement runs across all variant
types, rather than RNA evidence specifically.

Part of that disagreement then proved removable. The laboratories reassessed 242
of the 724 discordant variants, and 211 of those, 87.2 per cent, were resolved
[@harrison2017clinical]. They were resolved by reassessment against current
criteria and by sharing internal data, and concordance across the 6,169 shared
variants rose from 88.3 to 91.7 per cent. The 211 are counted against the 242 reassessed, and not
against the 724.

A residue of disagreement survived the exercise. After reassessment and data
sharing the four laboratories could not reach consensus on 12.8 per cent of the
242 reassessed variants, 31 of them [@harrison2017clinical]. Of those 31, 24 were
medically significant differences. For 7 of the still-discordant variants,
reassessment only reduced a two-step difference, pathogenic against benign, to a
one-step one.

The closest thing here to a measurement of disagreement about functional evidence
is in the same study. Both of its percentages are shares of one subset. For the
100 resolved variants whose reason for initial disagreement was documented,
reassessment under the laboratories' current criteria accounted for 36 per cent,
and the sharing of internal data for 33 per cent [@harrison2017clinical]. That
paper aligns those criteria with the 2015 ACMG/AMP guidelines. Where differences
persisted the laboratories had the same data in hand, shared internal data
included. Those authors put the majority of those differences down to how
functional data, at 48 per cent, and population data, at 45 per cent, were
applied. Those last two shares are over the 31 unresolved variants.

One variant shows the disagreement case by case, and is still on the record as
unsettled. BAP1 c.783+2T>C is filed in ClinVar under conflicting classifications
of pathogenicity at one-star review status [@lin2026splicing]. It carries five
submissions of uncertain significance and one of likely benign, after an initial
likely pathogenic classification was withdrawn.

A design detail of an assay is among the reasons the two groups parted, and it is
not the whole of it. The downgrade rested on five grounds, of which only the last
was the assay, an RT-PCR on two heterozygous probands that showed nothing
abnormal [@lin2026splicing]. A second group then found that the forward primer in
that RT-PCR lay inside exon 9, which made skipping of exon 9 undetectable. With
the primer moved into exon 8, that group saw a pattern consistent with exon 9
being skipped in heterozygotes. It proposed reinstating a likely pathogenic
classification, while allowing that the aberration may be partial. The reporting
authors add that any wild-type transcript left from the variant allele could be
hidden behind transcript from the unaffected one.

No measurement of inter-laboratory disagreement specifically about RNA or
splicing evidence, with a denominator, is held in this book's corpus. What the
corpus holds is the all-variant-type concordance above, and this one traced case.
