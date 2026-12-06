## Association testing names the wrong gene {#sec-twas-limits}

A transcriptome-wide association test assumes that variants near a gene reach
the trait only through that gene's expression [@zhao2024confounders]. The trait
is then regressed on the cis-genetic component of that expression
[@zhao2024confounders]. The variants used to impute that expression are
correlated with nearby variants, and with the genetic component of other genes'
expression [@zhao2024confounders]. Any of those may act on the trait directly.
In extensive simulation the methods in use did not allow for these genetic
confounders, and false positives were badly inflated [@zhao2024confounders].
Linkage disequilibrium alone produces associations at genes that are not
causal, and how strongly it does so depends on the expression-QTL weights used
for the imputation [@focus2019finemapping]. A hit is a statement about the
predictor before it is one about the gene.

In a genome-wide simulation, every established way of nominating genes from
expression and GWAS data returned high false-positive rates at stringent
thresholds [@zhao2024confounders]. Colocalisation and probabilistic
fine-mapping were among them [@zhao2024confounders]. Only the method modelling
nearby genes and variants jointly held the false discovery proportion down, at
a cost in power [@zhao2024confounders]. Fine-mapping of that kind was built for
exactly that problem, and returns a credible set of genes at a locus instead of
a single association [@focus2019finemapping]. None of this makes the failure an
exotic one. Co-regulation of genes by shared regulatory elements is ordinary
[@zhao2024confounders]. Half of all common variants in GTEx are an expression
QTL in at least one tissue [@zhao2024confounders].

Polygenicity alone is enough to do it. The variance of the test statistic under
the null rises linearly with both the GWAS sample size and the trait's
polygenic heritability, with neither pleiotropy nor linkage involved
[@liang2026variancecontrol]. The false-positive rate therefore worsens as
studies grow. The inflation is not caused by imprecise expression prediction
[@liang2026variancecontrol]. Correcting for polygenicity leaves co-regulation,
linkage-disequilibrium contamination and pleiotropy larger than the polygenic
background unaddressed [@liang2026variancecontrol].

Two assessments on real data follow, both abstract-only in this book's corpus.
One tested the design against literature-curated candidate causal genes for
schizophrenia, low-density lipoprotein cholesterol and Crohn's disease
[@twas2019opportunities]. It named the likely causal gene at some loci and
several genes at others, which share expression QTLs [@twas2019opportunities].
Spurious prioritisation was likeliest where the expression data came from
unrelated tissues or cell types, though the test still prioritised better than
simple baselines [@twas2019opportunities]. Colocalisation and association
testing can also disagree markedly over one body of molecular and trait
association data, and the inconsistent results sort into two kinds
[@reconciling2022colocalization].

The gap has been measured on proteins rather than transcripts. Across 1,408
plasma metabolite GWAS integrated with UK Biobank protein QTLs, a proteome-wide
association test implicated 2,217 genes, colocalisation implicated 170, and a
method combining the two implicated 293 [@okamoto2025multiintact]. Roughly 95
per cent of the association-test genes had no colocalisation support, which
those authors attribute to linkage-disequilibrium hitchhiking
[@okamoto2025multiintact].

Every result above is gene-level or protein-level. See @sec-isoform-twas for
what this design reports at isoform level, and @sec-isoform-qtl for the
configurations that are the case for mapping there.

## Isoform-level QTLs {#sec-isoform-qtl}

Splicing QTLs are still measured on events rather than on molecules. Moving to
isoform-level phenotypes changes what is detectable again, and @sec-gtex-lr
gives the long-read result that makes the point most sharply.

Two configurations are worth naming, because they are the ones a gene-level
analysis cannot represent. Within that B-cell isoform QTL set, 1,135 variants
had significantly different effect sizes on different isoforms of the same
gene, between them hitting 661 isoforms in 254 genes [@nagura2025longread]. A
further 153 variants pushed two isoforms in opposite directions, hitting 75
isoforms in 22 genes [@nagura2025longread]. Summing isoform counts into a gene
total cancels the second configuration exactly.

That second configuration has been counted elsewhere, each time on a different
criterion. An isoform-aware test found 1,383 multi-isoform genes in GEUVADIS
data that summing isoform abundances did not [@lapierre2024isoformaware]. In
1,221 of them the variant pushed at least one isoform up and at least one down
[@lapierre2024isoformaware]. Requiring the opposing associations to reach
nominal significance gave 663 of the 1,383 [@lapierre2024isoformaware].

Four of the studies that follow are cited from preprints: the cattle, lung,
developing-brain and direct long-read work. In a cattle cohort, 606 of 4,751
genes with an isoform-abundance association had no gene-expression association
at all [@zheng2026cattle]. Those authors assign 15.2 per cent of the 606 to
opposing effects across isoforms [@zheng2026cattle]. Of the isoforms in that
category, 47.92 per cent sat below the study's 25 per cent ratio mark
[@zheng2026cattle].

Two more patterns come from one lung cohort. It counted 60 isoform-level
associations lying in the first and the last two bases of an intron
[@li2026lungisoqtl]. Of those, 64.5 per cent were associated with more than one
isoform, against 11.3 per cent of that study's linkage-pruned associations
overall [@li2026lungisoqtl]. Of 2,842 lead variant-isoform pairs across 33 lung
cell types, 1,065, or 37.5 per cent, were confined to one cell type by both
direction and size of effect [@li2026lungisoqtl]. One variant at NAPRT had
opposite allelic effects in alveolar macrophages and in multiciliated cells
[@li2026lungisoqtl].

The mechanisms are not only splice-signal disruption. Variants found only by
isoform-level mapping in B cells were enriched at intronic branchpoints, and
also at promoters and super-enhancers [@nagura2025longread]. Promoters are the
weaker signal of the two there, at an odds ratio of 3.1 against 5.2 in the set
found only at gene level [@nagura2025longread]. An isoform QTL can be a
transcription-initiation choice. In dendritic cells the isoform-usage leads
were enriched three- to fourfold at splice sites, against gene-expression
variants matched for allele frequency and distance to the start site
[@ye2018isoformusage].

Short reads can reach some of this if the phenotype is defined well. Mapping
isoform-to-gene expression ratios rather than isoform abundances, in 2,622
Framingham whole-blood samples, yielded over 1.1 million common cis
associations across 4,971 genes [@liu2025integrating]. A fifth of those had no
significant link to overall gene expression [@liu2025integrating]. That
phenotype is one isoform's share of its gene's total, tested for 25,642
transcripts of 10,150 multi-transcript genes [@liu2025integrating]. The
threshold there is a fixed five times ten to the minus eight, not a false
discovery rate [@liu2025integrating]. The 1.1 million counts variants, not the
more than 3.5 million variant-isoform pairs they make [@liu2025integrating].
The same analysis found 1,870 sentinel trans associations, a sentinel being the
most significant trans association per chromosome for each isoform, drawn from
over 130,000 in all [@liu2025integrating]. Isoform-ratio QTLs act at a distance
as well as locally.

The maps this book's corpus holds divide by phenotype: some measure isoform
abundance, others a ratio. The lung map is single-cell, from the lungs of 129
never-smoking Korean women [@li2026lungisoqtl]. It returned 2,016 isoforms in
1,562 genes with an association in at least one of 33 cell types, 27.5 per cent
more isoforms than a linear model gave on the same data [@li2026lungisoqtl].
One study has mapped isoform abundance and isoform ratio side by side on the
same samples, 33,451 isoforms each way, in blood from 400 to 432 dairy cattle
[@zheng2026cattle]. Developing human brain has been mapped in a meta-cohort of
654 donor samples [@wen2024crossancestry]. There 11,845 genes carried an
isoform-level association, and a three-way overlap left 2,312 genes detectable
only at isoform level [@wen2024crossancestry]. In monocyte-derived dendritic
cells from 243 donors, isoform usage was defined as a share of the gene's total
[@ye2018isoformusage]. There 63 per cent of the lead isoform-usage variants at
rest were not significant gene-expression variants, against 40 per cent in
influenza and 41 per cent in interferon-beta [@ye2018isoformusage]. Direct
native long-read sequencing of 60 lymphoblastoid lines returned 105
transcript-level associations, 76 of them not detected as expression
associations in a larger published short-read dataset of 317 samples
[@directlongread2024trqtl].

In three of those studies the comparator differs in more than the phenotype:
the lung map, the cattle cohort and the direct long-read lines. In the lung
study the isoform associations were read from PacBio long reads, and the
gene-level ones from a barcode-matched short-read dataset the same group built
from the same cDNA [@li2026lungisoqtl]. Only 31.7 per cent of genes with an
isoform-level association also had a gene-level one there [@li2026lungisoqtl].
Of 466 isoform-level associations in the overlapping set, 250, or 53.6 per
cent, shared a causal variant with the gene-level signal at a posterior above
0.7, and 46.4 per cent did not [@li2026lungisoqtl]. Of that map's 1,562 genes,
41.1 per cent were already splicing-QTL genes in GTEx v8 lung, which had 515
samples [@li2026lungisoqtl]. Of the 921 that were not, 54.7 per cent appeared
in only one cell type [@li2026lungisoqtl]. In the cattle cohort the expression
and splicing associations came from the short-read data, and the isoform
phenotypes from the long-read data on the same animals [@zheng2026cattle]. A
variant reported as missed by short-read mapping was therefore also tested on a
different phenotype.

How little the two layers share depends on the measure. Only 27 per cent of
that cohort's isoform-abundance associations shared a causal variant with the
gene-expression association for the same gene [@zheng2026cattle]. For its
isoform-ratio associations against the conventional splicing associations the
figure was 18.8 per cent [@zheng2026cattle]. The posterior threshold there is
0.8 against 0.7 in the lung study, so the two sets of figures are not
interchangeable. In macrophage data only 11 to 25 per cent of the lead variants
found on gene read counts were in linkage disequilibrium above an r-squared of
0.8 with a transcript-level lead, whichever transcript-level method was used
[@alasoo2019promoter].

Two comparisons stay inside one dataset instead. The B-cell
cohort's gene-level comparator was built by summing the same reads per gene and
running the same mapping procedure [@nagura2025longread]. In the 84
dendritic-cell donors assayed in all three conditions, the gene-expression
counts were 1,715, 1,755 and 2,108 against isoform-usage counts of 717, 644 and
692 [@ye2018isoformusage]. Elsewhere in that paper the first set is tallied
gene by gene and the second isoform by isoform, so no ratio between them may be
computed [@ye2018isoformusage].

One caution belongs here, from the B-cell study itself. Of 372 variants
coinciding with a published GWAS association, 242 were found only by the
isoform-level analysis. The per-variant GWAS hit rate was 2.0 per cent for the
12,094 isoform-only variants, against 2.4 per cent for the 5,025 shared ones
and 0.8 per cent for the 1,325 gene-only ones [@nagura2025longread]. The 242
reflects a much larger isoform-only pool rather than a higher enrichment per
variant.

More associations is not automatically more signal. The case for isoform-level
mapping rests on the configurations gene-level analysis cannot represent. See
@sec-isoform-twas for what happens when the associations are counted instead.
