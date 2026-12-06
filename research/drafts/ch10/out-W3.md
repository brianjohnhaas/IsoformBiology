## Splicing QTLs are a different map {#sec-qtl-position}

Splicing QTLs are not a relabelling of expression QTLs.

They sit in different parts of the gene. The splicing set was preferentially
enriched at splice acceptor and donor sites and at RNA-binding-protein
footprints. The expression set was enriched at transcription start sites and lay
closer to them [@qi2022genetic].

A second study puts numbers on that. Among fine-mapped lead splicing QTLs in
731 lymphoblastoid lines, the log2 fold enrichment at splice donor sites was
6.07, with a 95 per cent confidence interval of 4.09 to 8.04. Acceptor sites
gave 5.52 and the splice regions beside them 4.15, while intergenic sequence was
depleted at -2.51 [@taylor2024sources]. Enrichment is a ratio against a
background, and not a census. Canonical splice sites and splice regions were a
minority of those lead variants, with more falling in untranslated regions and
exons [@taylor2024sources].

Two mechanism classes trade frequency against effect. In the GTEx
transcript-ratio catalogue only 1.5 per cent of splicing QTLs fell in a splice
site, against 8.3 per cent overlapping an RNA-binding-protein footprint from
eCLIP. The splice-site ones had significantly larger effect sizes
[@garridomartin2021identification].

An event-level map of splicing QTLs gives position and sequence class as odds
ratios. With the HLA region
excluded, 66 per cent of its splicing QTLs sat within ten kilobases of their
event and 38 per cent inside the event boundaries. Branchpoints were enriched at
an odds ratio of 17.9 and promoter regions at 8.6 [@rotival2019defining]. The
largest enrichments are not all in splicing regulatory sequence.

Allele-specific protein binding sits alongside those positional classes.
Splicing QTLs in the transcript-ratio catalogue were enriched among variants
with allele-specific RNA-binding-protein binding, against tested variants that
were not splicing QTLs, at an odds ratio of 2.30. The enrichment held
individually for 22 of the proteins at a 5 per cent false discovery rate
[@garridomartin2021identification]. The binding calls that enrichment rests on
came from elsewhere. A replicate-aware, crosslinking-bias-corrected
test on the ENCODE eCLIP data returned 3,706 allele-specific binding events in
HepG2 cells and 3,783 in K562 [@yang2019allele].

How separate the two maps look depends on how the question is asked. The
transcript-ratio catalogue came from a multivariate analysis of the GTEx V7
release, 10,361 samples from 620 donors. It found 52 per cent of its splicing QTLs were also
expression QTLs for
the same gene and tissue. The top splicing variant and the top expression
variant coincided in only 3 per cent of cases
[@garridomartin2021identification]. Those authors attribute the large gene-level
overlap partly to their own phenotype definition: their splicing QTLs can
involve transcriptional termini as well as canonical splicing events
[@garridomartin2021identification].

The event-level map gives a third and smaller figure. There, 155 of its splicing
QTLs, 11 per cent, overlapped an expression QTL for the same gene and condition
at a linkage threshold of r-squared above 0.8. About 35 per cent, 513 of them,
showed at least a marginal association with the expression level of the gene
they regulate [@rotival2019defining].

The same authors classified each splicing-expression link by direction, on both
of those sets, and the answer reverses. Among the 155, the commonest class was reactive, at about
57 per cent, the apparent splicing change being mediated by the change in
expression. About 14 per cent of those tested, 21 of them, were classed as
causal splicing QTLs, in which the splicing change drives the expression change.
Among the 513, whose lead variant does not coincide with an expression QTL, the
same model comparison puts 34 per cent on the causal side and about 5 per cent
on the reactive one [@rotival2019defining].

Fine-mapping says how far a splicing signal can be narrowed. In the 731-line
study, SuSiE resolved at least one credible set for 6,604 of the genes with a
splicing QTL, 85 per cent of them. Resolution inside those sets was modest, with
3,569 of 16,451 splicing-QTL credible sets holding a single variant, 22 per
cent, and a median of 7 variants per set [@taylor2024sources]. A preprint on
TOPMed whole blood, 6,454 samples, reports a mean of 1.9 credible sets per gene,
and a single variant in 37.4 per cent of its whole-blood splicing-QTL credible
sets [@orchard2025crosscohort].

The GTEx v8 release, read here as a 2019 preprint, compared the 90 per cent
credible sets of its expression and splicing QTLs at genes with both. Little was
shared: the cross-tissue median of the mean overlap was 0.12. A median of 46.2
per cent of expression-QTL credible sets across tissues contained no variant
that was also a likely causal splicing variant [@aguet2019gtex]. That denominator is
expression-QTL credible sets at genes carrying both kinds, which no overlap
figure above shares.

Allelic expression does not bridge the two classes. In that same release,
allelic expression tracks expression-QTL effect size strongly, while individuals
heterozygous for a splicing QTL showed drastically less allelic imbalance. The
median Spearman correlation was -0.05, and the consortium concluded that
gene-level allelic expression data does not strongly reflect cis genetic
variation in splicing [@aguet2019gtex].

One group argues that the near-independence of the two classes at a gene is
partly an artefact of comparing lead variants. On that argument, a gene's top
splicing QTL is often one that switches between productive isoforms, and so does
not change expression. The splicing QTLs that do change expression, on the same
account, need not be the gene's lead expression QTL, since many genes have
several independent ones [@fair2024unproductivesplicing].

## Genes found only through splicing QTLs {#sec-sqtl-finds}

In Yoruba lymphoblastoid cell lines, a 2016 survey of cis-acting genetic effects
from chromatin through to protein reported 2,893 splicing QTLs. Most of them
changed gene-level expression little or not at all. Those authors judged their
aggregate contribution to complex traits roughly equal to that of variants
acting on expression levels [@li2016splicing]. This book's corpus holds that
paper as an abstract alone, so how those splicing QTLs were called cannot be
checked here.

In brain RNA-seq from 2,865 samples,
contributed by 2,443 unrelated individuals of European ancestry, two
splicing-QTL mapping strategies together identified 12,794 genes carrying a
cis-splicing QTL. An expression-QTL analysis of the same data found an
expression QTL for 9,389 of those genes. For 4,377 of the 9,389 the two signals
were statistically incompatible, at a COLOC posterior probability above 0.8 for
two distinct causal variants. With the splicing-only genes, that puts roughly 61
per cent of the 12,794 genes outside the expression-QTL map [@qi2022genetic].

The consequence for gene discovery is direct. Integrating those brain splicing
QTLs with GWAS for twelve brain-related traits implicated 244 genes through
splicing. The corresponding expression QTL data could not have found about 61
per cent of them [@qi2022genetic]. The first of those two proportions has 12,794
genes as its denominator, and the second has 244.

Distinct causal variants do not make the two classes uninformative about one
another. GTEx v8, again read as a preprint, reports the two as typically resting
on distinct causal variants where one gene carries both. In the same paper a
colocalised cis-eQTL raises the odds that an independent cis-sQTL also
colocalises at that locus, odds ratio 4.27, with 4.54 the other way round
[@aguet2019gtex]. Those authors read that as one gene's several regulatory
effects frequently feeding into the same trait association.

An S-PrediXcan association test of rheumatoid arthritis named 18 putative
disease genes, once the extended MHC region was excluded. Its intron-excision
phenotypes were predicted by models fitted to GEUVADIS data. The same test on
predicted gene expression levels did not name 13 of the 18. Those authors report
that neither set came out enriched for any functional category overall
[@li2017annotation].

Across 95 reprocessed RNA-seq datasets and 14 complex traits, 713 of 4,270
colocalisations in independent linkage blocks, 16.7 per cent, were found only by
one of three transcript-level quantifications. No gene-level expression QTL in
any of those datasets found them, and the authors call that share probably an
underestimate [@kerimov2021compendium].

## Unproductive junctions carry the effect {#sec-unproductive}

Splicing QTLs can be split by what they do to the transcript rather than by
where they sit. Variants that change the abundance of an unproductive, decay-targeted
junction and variants that merely switch between productive isoforms were found
in similar numbers. The unproductive ones accounted for 77 per cent of the
splicing-QTL colocalisations with post-transcriptional expression QTLs, against
23 per cent for the productive switches [@fair2024unproductivesplicing].

That denominator comes from a partition of expression QTLs by which other
molecular QTL they colocalise with. It put 62 per cent on chromatin. The
remaining 38 per cent are what those authors call post-transcriptional, and
nearly half of them colocalised with a splicing QTL. Alternative polyadenylation
QTLs accounted for about 5 per cent of the non-chromatin colocalisations
[@fair2024unproductivesplicing].

Direction of effect separates the two classes again. Variants that switch
between productive isoforms were largely inert with respect to expression level.
Variants that increase an unproductive junction showed a strong association with
lower expression of the host gene. That association was strongest in
steady-state RNA, weaker in briefly labelled RNA and largely absent in nascent
RNA [@fair2024unproductivesplicing]. Unproductive is not the same as
inconsequential here. The association the unproductive class carries is with the
host gene's expression level.

For the reactive splicing QTLs of @sec-qtl-position the mechanism proposed was
transcription rate. Using intronic reads as a proxy for nascent messenger RNA, a
significant effect on transcription rate was found for 89 per cent of reactive
splicing QTLs. The figure was 25 per cent for splicing QTLs that did not
correlate with expression, an odds ratio of 24.2 [@rotival2019defining]. Those
authors conclude that the genetic determinants of isoform usage and of gene
expression are largely independent, and that where they are not, modulation of
transcription rate is the predominant model.

The authors who drew that split state the confounds in both directions.
Alternative transcription initiation and polyadenylation can alter a splicing
quantification, and the reverse holds too. Preferential decay of one messenger
RNA isoform can make a splicing QTL and an expression QTL appear to colocalise
with splicing mediating nothing [@fair2024unproductivesplicing].

Two bounds sit under that unproductive-splicing analysis. In that study a
splicing QTL and an expression QTL were not searched for in the same window:
100,000 base pairs for expression and chromatin QTLs, 10,000 for splicing. A
variant acting at distance could be found as an expression QTL and not tested as
a splicing one [@fair2024unproductivesplicing]. The panel is small as well,
lymphoblastoid cell lines from 40 to 86 Yoruba individuals, depending on the
assay, measured across nascent, briefly labelled and
steady-state RNA and histone marks [@fair2024unproductivesplicing].
