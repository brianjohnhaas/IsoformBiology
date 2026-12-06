## The phenotype makes the catalogue {#sec-sqtl-phenotype}

A dataset does not have a set of splicing QTLs. It has one per set of choices
made before mapping. GTEx v8 mapped splicing QTLs on LeafCutter intron
excision ratios, testing variants within one megabase of each gene's
transcription start site [@aguet2019gtex]. Grouped permutations gave one
empirical p-value for all intron clusters of a gene at once, so the unit of
discovery is the gene and not the intron. That work was read here from a
preprint, which has not been peer reviewed. The consortium counted 12,828
protein-coding and 1,600 long intergenic non-coding genes carrying a
cis-splicing QTL somewhere among the tissues. The false discovery rate was 5
per cent, applied tissue by tissue [@aguet2019gtex]. It printed 66.5 and 21.5
per cent in brackets after those counts without naming what either is a
percentage of. The total it gave, 14,424, is four lower than the two counts
add to.

Intron excision does not directly measure alternative transcription start
sites or alternative polyadenylation. The junction reads the method counts do
not generally capture them, as its own authors state [@li2017annotation].
Other scans pick other phenotypes, and with them other tested spaces. A
multivariate transcript-ratio analysis of GTEx v7 set its cis window at the
gene body plus five kilobases on either side, rather than centring it on the
transcription start site [@garridomartin2021identification]. A third phenotype
is event-level inclusion, scored in resting and stimulated monocytes from 200
individuals of African and European descent [@rotival2019defining]. Its cis
window was one megabase centred on the event rather than on the gene.
Significance at 5 per cent false discovery rate was reached by 1,464 events.
The paper glosses that as 21 per cent of the 4,739 genes with a testable
event, and a tally of events is not a share of genes.

A uniformly reprocessed compendium of 21 studies quantified transcription at
four levels for its 16 RNA-seq studies: gene expression, exon expression,
transcript usage and transcriptional event usage [@kerimov2021compendium]. Its
5 microarray studies were analysed at gene level alone, and no intron-excision
phenotype is among the four. So that compendium's splicing QTLs are not the
same objects as the intron excision ratio QTLs of GTEx v8.

Fix the samples and the pipeline, vary only the quantifier, and the yield
moves. On 85 Yoruba lymphoblastoid samples the intron-excision method found
1.36 to 1.46 times as many splicing QTLs as Cufflinks2, and 1.83 to 2.06 times
as many as Altrans. Cufflinks2 quantifies assembled transcripts and Altrans
quantifies links between exons [@li2017annotation]. The absolute counts at 1
per cent false discovery rate were 1,294 for LeafCutter, 888 for Cufflinks2
and 624 for Altrans. At 5 per cent they were 1,982, 1,459 and 1,083 in the
same order. The authors of the intron-excision method ran the comparison. On
sharing between method pairs that paper prints two different things. One is a
range of 0.53 to 0.72 from Storey's pi1 over splicing QTLs taken at 10 per
cent false discovery rate. The other is four separate values, the smallest of
them 0.52.

The two phenotypes do not simply disagree. Of 491 lead transcript-ratio QTLs
previously reported for the same lymphoblastoid samples, 399, or 81.3 per
cent, were significantly associated with intron splicing variation when looked
up in the intron-excision analysis. The figure on permuted samples was 4.7 per
cent [@li2017annotation].

The annotation the phenotype is built on moves the count too. In one brain
analysis the genes found to carry a splicing QTL depended on which
transcriptome reference the transcript-level phenotype came from
[@qi2022genetic]. GENCODE version 37 substantially outperformed both RefSeq
and the GENCODE version 37 Basic subset. A de novo assembly built from the
RNA-seq itself yielded only about 4 per cent more such genes than GENCODE
version 37.

Two transcript-level tests were compared there as well, on 832 brain samples.
At a p-value threshold of 5 x 10-8 the newer test found 6,358 genes and
795,592 splicing-QTL variants. An earlier multivariate transcript-ratio method
on identical data found 3,077 genes and 390,497 variants [@qi2022genetic].
Those are differences of 2.1-fold and 2.0-fold. The ratio falls to close to 1
as the threshold loosens, so the doubling belongs to the strictest threshold
rather than to the pair of tests.

A transcript-level test and LeafCutter intron excision ratios were mapped on
the same 2,865 brain transcriptomes, and they largely did not find the same
thing [@qi2022genetic]. Only the transcript-level test found 4,192 genes, and
only the intron-excision test found 3,489. Of the 5,113 genes found by both,
2,858 had signals the colocalisation test those authors used against
expression QTLs called statistically distinct, at posterior probability above
0.8. The same test and threshold put 4,377 of the 9,389 genes carrying both a
splicing and an expression QTL on the distinct side. The union of the two
splicing phenotypes is 12,794 genes. That analysis was restricted to
individuals of European ancestry, which @sec-qtl-ancestry takes up. Two
splicing phenotypes disagree about as often as splicing and expression do, on
this book's reading of those two pairs of counts rather than on those
authors'.

The authors of one of these pipelines draw the general conclusion themselves.
They write that the choice of splicing phenotype is a major determinant of the
catalogue that results, and call the overlap between their catalogue and the
consortium's moderate [@garridomartin2021identification]. They had run their
own transcript-ratio pipeline over GTEx version 8 and set its output beside
the catalogue the consortium released from that version. They report that the
transcript-ratio approach recovers more events at the gene termini and more
intron retention, the intron-excision approach more events at internal exons.
The two also have power for different genes, by expression level, intron
length and minor allele frequency. The events behind each splicing QTL in that
transcript-ratio catalogue were then classified, and 58 per cent of them
involve events affecting first or last exons and untranslated regions, against
about 34 per cent at an internal exon or intron
[@garridomartin2021identification]. None of this is an outside verdict on the
consortium. The GTEx v8 byline carries the first author and the last-listed
author of the comparing paper [@aguet2019gtex].

Not every one of these choices turns the yield. The minor allele frequency
floor in the TOPMed whole-blood scan was lowered from 0.01 to 0.001. That more
than doubled the variants put to each gene on average in the expression scan,
from 7,866 to 17,195 [@orchard2025crosscohort]. The yield stayed almost where
it was. The two expression-gene counts are 19,465 against 19,394 and the two
splicing-gene counts 8,795 against 8,873, with the tally of separate signals
up by roughly 9 per cent. So the floor governs the tested space far more than
what comes out of it. Those figures were read from a preprint that has not
been peer reviewed. Sample size tracks the yield in the same resource.
TOPMed's six tissues and cell types run from 352 samples for monocytes to
6,454 for whole blood. Across them the genes carrying a cis-splicing QTL at 5
per cent false discovery rate ran from 3,290 to 8,795
[@orchard2025crosscohort]. Those authors report that each tissue's count
correlated strongly with its sample size.

Two of this chapter's splicing-QTL catalogues have been checked against each
other. Matched variant-gene pairs were compared between the GTEx
transcript-ratio catalogue and splicing QTLs mapped by the Blueprint project
in CD14+ monocytes, CD16+ neutrophils and naive CD4+ T cells
[@garridomartin2021identification]. The estimated replicating proportion at a
5 per cent false discovery rate was 0.80 for brain subregions and 0.96 for
whole blood. It is an average across the three cell types, computed for each
GTEx tissue rather than measured once. Its authors list what it was computed
across. Tissues stood against purified cell types, unstranded poly-A against
stranded ribosome-depleted libraries, and paired-end against single-end
sequencing for two of the three cell types. The transcript quantification
software differed as well. The two sides also share byline names. The
immune-cell study on the other side carries, on its own byline, the two names
standing first and last on the byline of the study that reports the lookup
[@chen2016genetic]. Its splicing-QTL caller was sQTLseekeR version 2.0 and its
isoform quantifier Cufflinks.

Agreement across tissues is method-dependent in the same way. Using intron
excision ratios on four GTEx tissues, one group estimated that 75 to 93 per
cent of splicing QTLs replicate across tissue pairs [@li2017annotation]. They
contrasted that with the much lower pairwise sharing of 9 to 48 per cent
reported previously for the same data. They attribute the difference to their
method's greater power on specific splicing events.

## Distal splicing QTLs are scarce {#sec-trans-qtl}

A variant associated with the splicing of a distant gene is a statement about
distance, not yet one about mechanism.

Across 49 tissues GTEx v8 found 29 genes with a trans-splicing QTL at 5 per
cent false discovery rate per tissue, against 143 genes with a
trans-expression QTL [@aguet2019gtex]. The consortium read that as showing
that trans-splicing QTL mapping is hard rather than that the effects are
absent. Every count here but the brain one was read from a preprint, and none
of those preprints has been peer reviewed.

What makes such a count a distal result at all is a filter. That scan tested
variants with minor allele frequency of at least 0.05 against
inverse-normal-transformed intron excision phenotypes, and discarded variants
within a megabase of genes whose sequence cross-maps with the candidate gene
[@aguet2019gtex]. The cross-mapping filter is what distinguishes a trans
effect from a read-misalignment artefact.

The brain data divide in trans as they do in cis. There the transcript-level
test found 53 genes with a trans-splicing QTL and the intron-excision test
found 186, both at 5 per cent false discovery rate on the same samples. Only
16 genes were found by both [@qi2022genetic]. Of the 223 trans genes in the
union, 164 were also cis-splicing QTL genes. A cross-cohort scan of six TOPMed
tissues found between none and 127 genes with a trans-splicing QTL at 5 per
cent false discovery rate [@orchard2025crosscohort]. The range for
trans-expression QTL genes there was one to 1,725. Testing there was
restricted to variants on a different chromosome from the gene.

A candidate route is visible in whole blood, where 61 distinct variants were
trans-splicing QTLs. Eleven of them acted on more than one gene, accounting
for 77 gene associations between them [@orchard2025crosscohort]. Among the
four variants with the most trans associations, one is also a cis-expression
QTL for QKI, which encodes an RNA splicing regulator. Another sits 5.9
kilobases upstream of the gene encoding the splicing regulator RBM6. In the
same tissue, 31.1 per cent of distinct trans-splicing QTL variants overlapped
at least one whole-blood cis-expression or cis-splicing QTL signal, against
32.9 per cent for trans-expression QTL variants. Those authors read that as
consistent with many trans effects being mediated in cis.

On the splicing side the denominators are too small to measure replication at
all. Two of three GTEx lung or whole-blood trans-splicing QTLs replicated in
TOPMed [@orchard2025crosscohort]. On the expression side, 78.1 per cent of
TOPMed whole-blood trans genes were trans genes in one large blood study and
26.9 per cent in another. In the other direction the estimated replicating
proportions were 0.653 and 0.632. Nor is that comparison at arm's length. The
TOPMed byline repeats two names from the byline of the GTEx release this
chapter's GTEx counts come from. They are the name standing first there, and
one of the four that byline marks with an asterisk [@orchard2025crosscohort].

## Splicing QTLs replicate worse across populations {#sec-qtl-ancestry}

A QTL map records who was sequenced. The brain splicing-QTL analysis this
chapter relies on was run on individuals of European ancestry only, those of
non-European ancestry having been excluded by design [@qi2022genetic]. Its
12,794 genes therefore describe a map in one ancestry group.

One cross-cohort study states the coverage problem in the resources this
chapter relies on. By its count 84.6 per cent of GTEx donors were of European
ancestry, as were all of the donors in another large QTL study
[@orchard2025crosscohort]. Those authors argue that this limits power to find
expression and splicing QTLs driven by variants that are absent or rare in
European samples. The statement is not a later cohort's criticism from
outside, because the byline it comes from overlaps the atlas's own, as
@sec-trans-qtl records.

Diversity also differs between tissues inside one resource. In that study's
whole-blood splicing-QTL scan, 50.8 per cent of samples had at least 90 per
cent of the genome attributable to European ancestry. Another 46.7 per cent
were admixed, mostly across European, African and American ancestries
[@orchard2025crosscohort]. The lung and nasal epithelial scans were far less
diverse, at 87.0 and 91.1 per cent respectively above the same European
threshold. Those figures were read from a preprint, as were the
African-population figures below, and neither preprint has been peer reviewed.

A uniformly reprocessed QTL compendium names its own handling of ancestry as a
limitation [@kerimov2021compendium]. Six of its studies had participants who
included admixed and non-European individuals. For those six it analysed all
samples jointly with six genotype principal components as covariates, rather
than running stratified analyses or accounting for local ancestry.

One lymphoblastoid dataset was built to break the European bias of molecular
QTL studies, covering 731 individuals from 26 populations in five continental
groups [@taylor2024sources]. It found that 92 per cent of the variation in
gene expression and 95 per cent of the variation in splicing lay within
populations rather than between them. Those figures partition variation in the
two phenotypes, which is a different quantity from a QTL's effect size. In
that cohort 7,727 autosomal genes carried a splicing QTL at 5 per cent false
discovery rate, from 11,912 genes that passed the splicing filters.

How the ancestry dependence of that map was reported differs sharply between
its two phenotypes. Of 15,664 fine-mapped lead expression QTLs, 8,837 or 56.4
per cent were common in every continental group, and 1,310 or 8.3 per cent
were unobserved in the European group [@taylor2024sources]. For splicing the
summary gives a single figure: 1,657 splicing QTLs put in a category the paper
labels private to underrepresented populations, set next to those 1,310
expression QTLs. The category is defined nowhere in the body and the breakdown
by frequency is left to a figure. So the 1,657 is that paper's own summary
figure and not a breakdown by continental group.

Where expression-QTL effect sizes can be compared they mostly agree. Mapping
and fine-mapping were also run stratified within each continental group.
Between 97.5 and 99.8 per cent of credible sets had expression-QTL effect
sizes that did not differ significantly between the two continental groups
compared [@taylor2024sources].

Replication across populations has been measured for splicing as well as
expression. A splicing-QTL map was built in lymphoblastoid lines from 599
individuals across six African populations, on intron excision ratios and
variants above 5 per cent minor allele frequency
[@degorter2023transcriptomics]. It yielded between 473 and 842 splicing QTLs
within each population at 5 per cent false discovery rate, and 6,949 in the
meta-analysis across all of them. In pairwise population comparisons the
estimated proportion of QTLs replicating in a second population ran from 0.63
to 0.94 for expression QTLs and from 0.41 to 0.70 for splicing QTLs. The
splicing figures are the lower pair. Those two ranges cover five of the
cohort's six populations. The sixth was set aside because its smaller sample
and its fewer discoveries would turn its replication figure into a reading of
power instead of ancestry.

The same cohort found almost no significant differences in effect size between
populations. Among variant-feature pairs found in more than one population,
only 0.072 to 1.295 per cent of the expression QTL pairs differed
significantly in effect between groups. For the splicing QTL pairs the range
was 0.006 to 0.178 per cent [@degorter2023transcriptomics]. Those authors read
this as high sharing of common-variant effects, or as a lack of power to see
smaller differences.

The two cohorts behind this passage are not independent. The byline of the
African-population study carries two names from the byline of the globally
diverse lymphoblastoid cohort, among them the name standing last there
[@degorter2023transcriptomics]. The name standing last on the
African-population study is on the GTEx Consortium atlas byline. So the
expression-QTL effect-size agreement has two reports with authors in common
behind it, and not two independent cohorts.
