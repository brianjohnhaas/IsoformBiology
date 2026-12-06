## An expression QTL rarely names the gene {#sec-coloc-gap}

Colocalisation asks whether one shared causal variant lies behind two
association signals. One fraction built on that answer counts trait associations
at which some expression QTL colocalises with a GWAS signal. Another counts
genes nominated as causal on other grounds, and fractions of the first kind do
not measure whether the causative gene can be identified [@connally2022missing].

A sharper version of the problem comes from asking the question backwards. One
set of genes was nominated as causal for a complex trait on grounds that have
nothing to do with expression, such as coding variants in the gene or in its
Mendelian counterpart. Those genes were then scored for how often a GTEx eQTL
for them colocalises with the GWAS signal.

Out of 220 such genes, colocalisation implicated 18, which is 8.2 per cent.
Among the 147 that sit near a GWAS peak for the matching trait it is 12.2 per
cent. Those authors note that this is not clearly better than chance
[@connally2022missing].

The explanation is not a shortage of eQTLs. Of those 147 genes, lying no more
than 1 Mb from a GWAS locus for the same trait, 134 carried an eQTL among the
tissues judged relevant to it. The threshold there was a false discovery rate
under 0.05 [@connally2022missing]. The eQTLs are there, and they are not the
same signal.

Three published methods were run on the same 147 genes and the same GTEx
expression data. Coloc implicated 7 of them, JLIM 10 and eCAVIAR 8, and the
three did not implicate the same ones [@connally2022missing]. The 18 are their
union, not any one method's count.

Three checks inside that study test the obvious explanations. Borrowing strength
across all non-brain GTEx tissues raised the colocalisation count from 389 to
489, and the extra 100 added four further candidate causal genes. Those authors
read that as tissue choice not being the limit. Association testing across all
tissues put the candidate gene under the GWAS peak at 66 of 220 loci, and at 4
of 220 in trait-relevant tissues alone. Those two figures come from different
tests, and this book leaves the tension between them open. Of 37 genes with a
high-confidence
fine-mapped variant near a transcription start site, 25 had it inside a candidate
regulatory element in a relevant tissue. Five of those 25 loci showed a
detectable expression effect [@connally2022missing].

<!-- fig-coloc caption is PLAN.md's orch row, not W1's: it must name each
panel's denominator or the panels must be separated (VAR-102), and its
non-stacking sentence stays (VAR-004). Carried verbatim, unedited. -->

![Two views of the same gap. The overlap between the eQTL and sQTL fractions
was not reported, so those bars are drawn side by side rather than stacked. On
the right, the collapse happens at the last step rather than the
earlier ones.](../figures/coloc-gap.svg){#fig-coloc width=100%}

Those authors argue the problem is not only the eQTLs that have not been found
but also the ones that have. Candidate causal genes near GWAS peaks carry eQTLs
in relevant tissues which do not colocalise with the trait signal, LDLR their
example and APOE their counter-example [@connally2022missing].

Every fraction here belongs to its own denominator. Counted over genes, the GTEx
v8 companion analysis found 15 per cent of 23,963 genes colocalising with a GWAS
hit above a regional probability of 0.5 [@barbeira2021exploiting]. Counted over
associations, a GTEx v8 preprint colocalised 43 per cent of 5,385 GWAS
associations with a cis-eQTL, and 23 per cent with a cis-splicing QTL. Those
associations spread across 1,167 loci from 87 complex traits. The passage
reporting them gives no overlap between the two sets, so neither their union nor
the share of those 1,167 loci with no expression explanation follows
[@aguet2019gtex].

Five years before that audit, a different test pointed the same way. Joint
likelihood mapping of seven autoimmune diseases found a shared causal effect in
55 of 260 loci [@chun2017limited]. The expression QTLs came from lymphoblastoid
lines, CD4-positive T cells and CD14-positive monocytes. Those authors then tested their own power.
Even among expression QTLs at nominal p below ten to the minus five, fewer than
25 per cent showed evidence of a shared effect with the disease. That is a
measurement in
three cell populations with its own power, not a finding that no relationship
exists.

The two results are also not quite two. The byline of the joint-likelihood paper
prints three names that stand on the later audit's byline as well, Sung Chun,
Shamil R Sunyaev and Chris Cotsapas [@chun2017limited]. Cotsapas stands last on
the earlier paper and Sunyaev last on the audit. Treating them as independent
lines of evidence is a step this book declines.

Where a shared effect was found, it was mostly confined to one cell population.
Of the 77 disease-expression QTL pairs with a detectable shared effect, 59 were
restricted to one of the three immune populations tested [@chun2017limited]. Those authors read that
as the disease-relevant expression QTLs being cell-type specific. See
@sec-context-qtl and @sec-celltype-qtl.

## A colocalisation fraction has a denominator {#sec-coloc-estimand}

The quantity estimated is the share of a named set, loci or genes or trait
associations, where a test credited one shared causal variant with both signals.
Four things enter that verdict before any biology: the prior, the power of each
input study, the number of causal variants allowed, and the phenotype's
resolution.

Of 25 applied papers citing coloc whose full text could be examined, 22 used the
default prior values, and only four allowed more than one causal variant
[@wallace2020eliciting]. The prior for two distinct variants grows with the
square of a region's variant count, the shared-variant prior only linearly, so
window width alone can favour either answer [@wallace2020eliciting]. Simulations by the method's author call that default
shared-variant prior of ten to the minus five possibly too liberal. Five times
ten to the minus six is suggested instead [@wallace2020eliciting]. The GTEx v8
cell-type interaction QTL analysis, a preprint, states in its own methods that
colocalisation results are highly sensitive to the choice of prior. It replaced
coloc's defaults with priors estimated by enloc [@kimhellmuth2020celltype].

In one preprint's simulation the losses came mostly before the prior mattered.
There, 59.0
per cent of truly colocalised signals were missed because at least one of the two
associations went undetected. A further 22.0 per cent were missed for want of
single-variant resolution. For the better-powered of 200,459 trait-tissue pairs
from GTEx v8, those authors estimate what they recovered at on average 10.7 per
cent of the colocalisations their enrichment analysis expects. They isolate the
prior enrichment level as the one choice capable of severely inflating false
positives; the others they tested cost power [@hukku2021probabilistic].

The number of causal variants a locus is allowed changes the answer too. In
simulations from that same preprint, where a locus carried more than one causal
expression QTL, coloc recovered roughly half as many true colocalisations as
fastENLOC, which models the multiple signals explicitly
[@hukku2021probabilistic]. Where a shared variant
sits among unshared ones, coloc
neither accepted nor rejected colocalisation for peak pairs arising from distinct
variants, which fine-mapping each trait first reduces [@wallace2021accurate]. A
published false-negative rate belongs to a setting rather than to a method. SMR
with HEIDI missed a shared variant at 15 per cent of simulated shared loci. The
threshold for picking the top expression QTL in that run had been moved off its
own default, out to 0.01 [@chun2017limited].

The choice between methods was not made at arm's length, as this book reads it.
The companion analysis behind those GTEx v8 figures chose enloc over coloc. Its
stated ground was that coloc's single-variant assumption drastically reduces
performance in data as large and as allelically heterogeneous as GTEx. For the
fuller comparison it sends the reader to one cited work, a preprint with six
authors, three of whose surnames stand on the analysis's own byline
[@barbeira2021exploiting].

Quantification resolution moves the fraction as well. One joint likelihood test
was re-run on 373 Geuvadis lymphoblastoid transcriptomes at five resolutions. The
share of 38 systemic lupus erythematosus loci with a shared causal expression
QTL rose from 2 loci at gene level to 7 at exon level [@odhams2017profiling].
Junction and intron level gave 4 loci. Combining all five, 9 of the 38 loci, 24 per cent,
were driven by the same causal variant as an expression QTL in lymphoblastoid
lines alone [@odhams2017profiling]. Those authors note that this is close to the
figure the earlier joint likelihood study reached across three cell types. See @sec-sqtl-phenotype on phenotype definition.

One check has its answer known in advance. Colocalising height with height, using
two large European-ancestry GWAS of it, failed on most loci. Of the 1,069
independent credible sets from the first study, 66.2 per cent scored a
colocalisation probability below 0.01 against the second. Lack of power cannot
account for that, those authors note, the second study being the larger. They
then refuse the general reading: the shortcoming belongs, they say, not to
colocalisation as a method but to the large meta-analysed GWAS results available
to them [@barbeira2021exploiting].
