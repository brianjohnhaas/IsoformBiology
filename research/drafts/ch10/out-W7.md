## The test does as much work as the data {#sec-isoform-phenotype}

How many genes an isoform-aware scan returns depends on which test is run far
more than on the data. One comparison put several procedures on kallisto
isoform abundances from 87 Yoruban GEUVADIS samples, and the counts ran from
1,294 to 9,364 genes with a cis association [@lapierre2024isoformaware]. Those
authors judge the 9,364 and the next-highest 4,500 to reflect inflated false
discovery rather than extra signal. Summing the same abundances to a gene
total gave 1,552, and gene-level read counting gave 1,718.

Better power narrows that spread without closing it. The same procedures were
run on 494 European thyroid samples from GTEx v8, reprocessed so that
filtering and normalisation were applied to isoform rather than gene
abundances. They returned between 9,659 and 16,975 genes with a cis
association. The gene-averaging procedure gave 10,241, and the consortium's
own count for that tissue was 13,477 [@lapierre2024isoformaware]. Cohorts of
87 and 494 samples do not make those two ranges one series.

The cheapest of the procedures compared does not control error. It calls a
gene associated whenever any single isoform of it passes an isoform-level
permutation threshold. In simulation it carried an empirical false discovery
rate of about 20 per cent, even after false-discovery correction. Its authors
say anyone meaning to use it should know of the bias
[@lapierre2024isoformaware].

The remedy is to permute across a gene's isoforms instead of treating them as
separate tests. One scan, reported in a preprint, ran permutations jointly on
all isoforms of a gene and called a gene only if its grouped permutation
q-value fell below 0.05 [@wen2024crossancestry]. That step keeps an
isoform-level scan from being a gene-level scan with more chances to win.

What a gene total costs has been simulated directly. Built on the genotypes of
87 Yoruban GEUVADIS donors with four isoforms per gene, the simulation varied
how many of the SNP-isoform effects within a gene were negatively correlated.
Where 10 per cent of them were, methods that sum or average isoform abundances
into a gene total matched part of the isoform-aware class for power. They did
not match all of it. Power fell to nearly zero where 90 per cent were, at a
false discovery threshold of 10 per cent [@lapierre2024isoformaware].

A ratio phenotype brings arithmetic of its own, and the three paragraphs that
follow are read from one preprint. Isoform ratios within a gene must sum to
one, so they lie on a simplex, and the two standard fixes both have known
drawbacks. The additive log-ratio transform gives answers that depend on which
isoform is arbitrarily chosen as the reference. The centred log-ratio
transform produces vectors that sum to zero, whose estimated covariance
matrices are therefore singular. These authors say that hinders the use of the
common multivariate tests [@vanburen2020compdtu].

What they offer against that is another transform with a blind spot of its
own. The isometric log-ratio coordinates are undefined when a proportion is
exactly zero, and they swing wildly when it is merely close to zero. Those
authors say proportions at or near zero arise frequently in differential-usage
analysis. Their method replaces any isoform below five per cent of its gene's
total with five per cent before it can run [@vanburen2020compdtu].

Error control on such a phenotype can break outright, though the measurement
is not of a QTL scan. One arm of a GEUVADIS E-GEUV-1 simulation gave half of
the genes a real difference between the two conditions. In that arm, one
differential-transcript-usage test run with bootstrap replicates reached a
true false discovery rate of 0.464. That is, 0.464 of its significant calls
fell on genes with no real difference. The same authors report that the
inflation they measured for a second such test worsens for genes whose
transcripts share more of their exonic sequence [@vanburen2020compdtu].

The gene set behind any isoform-level map is chosen by the annotation. An
isoform-ratio phenotype cannot be defined for a gene with one isoform. A
cattle study, in preprint, states that it excluded single-isoform genes from
both its isoform-abundance and its isoform-ratio mapping [@zheng2026cattle].
The denominator of an isoform-level map is a subset of genes the annotation in
use picks out.

The oldest transcript-ratio map is also the plainest counterweight. It was
built in lymphoblastoid lines from the 462 individuals across five populations
who passed quality control for messenger RNA. Of those, 421 were in the 1000
Genomes Phase 1 panel and the rest were imputed from array genotypes, with
67,603 transcripts quantified by FluxCapacitor against GENCODE v12. At a 5 per
cent false discovery rate, mapping gave a transcript-ratio association for 639
genes against a total of 7,855. Gene expression gave 3,773 against 13,703, and
exon-level quantifications 7,825 against 12,981
[@lappalainen2013transcriptome]. The ratio phenotype had the fewest
associations and the smallest set of genes behind it. The three denominators
differ because the number of testable features differs by phenotype.

What those ratio associations changed was mostly not an internal exon. In the
European arm of that cohort, the transcript differences they drove involved
exon skipping in only 15 per cent of genes. At the five-prime end 48 per cent
varied, and at the three-prime end 43 per cent
[@lappalainen2013transcriptome]. The categories are not mutually exclusive, so
they do not sum and no gene count follows from them.

## More associations, not more signal {#sec-isoform-twas}

Isoform-level association testing does report more than gene-level testing on
the same data, and the two counts are in different units. One analysis ran
both across six cancers and six subtype classifications [@chang2025isoform].
The isoform-level test returned 11,078 significant isoform associations
falling in 6,163 unique genes, while the gene-level test returned 2,336
significant gene associations. The 164 per cent increase the paper reports is
the comparison of the two gene counts [@chang2025isoform]. An association
count and a gene count are not a before and an after.

The second headline figure is a share of linkage blocks. Of 622 independent
linkage-disequilibrium blocks carrying a genome-wide significant cancer risk
SNP, the gene-level analysis tagged 288 and the isoform-level analysis 439,
with 249 tagged by both [@chang2025isoform]. That comparison is what the paper
reports as 52.4 per cent.

The third is a ratio of two estimates whose stated ranges overlap. Isoform
expression was put at mediating 19.2 per cent of cancer risk heritability,
plus or minus 10.3. Gene expression was put at 11.8 per cent plus or minus
5.7, both figures coming from mediated expression score regression over GTEx
tissues [@chang2025isoform]. The 62.7 per cent gain the paper reports is the
ratio of those two point estimates. Each quantity was tested against a null of
no mediation rather than against the other. In their own discussion the same
authors state that isoform expression alone does not account for most of
cancer risk's SNP heritability. They say so even while reporting it mediating
nearly twice as much as gene expression [@chang2025isoform].

Three loci make the gain concrete, and the same analysis names them. They are
CLPTM1L in lung, LAMC1 in colorectal and BABAM1 in breast cancer, where the
GWAS signal colocalises with an isoform-level association and not with a
gene-level one [@chang2025isoform].

Naming which isoform carries such a signal is the weaker half of the result.
In simulation, 90 per cent credible sets from isoform-level fine-mapping
contained the true effect isoform less often than their nominal level. They
got worse as more QTLs were shared between isoforms of the same gene
[@bhattacharya2023isotwas].

The design rests on two stated assumptions. One is that variants within the
cis window act directly on the expression of individual isoforms. The other is
that a gene's abundance is the sum of its isoforms' abundances. The genetic
effects are allowed to differ between isoforms, and between isoform and gene
[@bhattacharya2023isotwas].

Isoform-level testing is not uniformly the more powerful choice. In the
method's own simulations, the gene-level test was clearly more powerful when
the trait effect ran through total gene expression alone. That advantage
shrank as more of the isoform QTLs were causal, and as more of them were
shared between isoforms of the same gene. Where two isoforms of a gene had
similar effects on the trait, the two tests performed about equally
[@bhattacharya2023isotwas].

The gain on a scale other than discovery count is small. There were about four
times as many tests, with no detectable difference in test-statistic inflation
against gene-level testing. Those authors estimated the gain in effective
sample size at 10 to 20 per cent [@bhattacharya2023isotwas]. More associations
is not automatically more signal.

Two further limits come from the same authors. The isoform abundances the
method models are maximum-likelihood estimates from short reads, whose
accuracy depends on how complete the transcriptome annotation is. And the
method can lose power, gain false positives and lose fine-mapping sensitivity
when variants have effects on the trait outside the isoforms being modelled
[@bhattacharya2023isotwas].

Those authors also state where they expect the false positives to fall. They
arise inside loci that already carry a GWAS signal, where an expression QTL
and the GWAS association sit in overlapping linkage-disequilibrium blocks. The
framework adds permutation testing and fine-mapping on top of the association
test for that reason [@bhattacharya2023isotwas]. Every bound stated above
comes from the paper that introduced the design, whose own application went to
15 neuropsychiatric traits. It reported more imputable genes and more power
inside GWAS loci than gene-level testing. It prioritised isoforms of AKT3,
CUL3 and HSPD1 in schizophrenia, and of PCLO across several disorders
[@bhattacharya2023isotwas].

The design has since been rerun on a different kind of data, in a preprint.
Isoform expression was imputed per cell type from single-cell long-read lung
data, and tested against GWAS summary statistics for lung adenocarcinoma in
East Asian populations under the FUSION framework. That analysis yielded 74
significant isoforms at 23 loci, with 11 of the 23, or 47.8 per cent, falling
outside the GWAS's own genome-wide significant regions [@li2026lungisoqtl].

Its byline carries an author of the association-test fine-mapping method this
chapter cites, and an author of the molecular-QTL heritability partition it
cites. It carries no author of either the neuropsychiatric or the six-cancer
isoform-level study [@li2026lungisoqtl]. That is a statement about two
bylines, and it does not make the lung analysis unconnected to the rest of
this literature.

## Start and end choice map elsewhere {#sec-apa-qtl}

Poly(A) site choice is a mappable molecular phenotype in its own right, and it
is not splicing. Three-prime-end sequencing of nuclear RNA from lymphoblastoid
lines identified 602 polyadenylation QTLs in 479 genes, at a 10 per cent false
discovery rate. The total messenger RNA fraction of the same panel gave 443 in
353 genes [@mittleman2020alternative]. The two counts belong to two fractions
and may not be added. The lead variants were enriched near whichever poly(A)
site their genotype tracks most closely, and near the three-prime end of the
gene body.

The panel was 52 Yoruba lymphoblastoid lines. Polyadenylation sites were
called de novo by peak-calling on three-prime-end sequencing, rather than
taken from an annotation. That gave 41,810 nuclear sites in 15,043 genes with
at least 5 per cent mean usage. Each site's usage share within its gene was
normalised with LeafCutter and tested at a 10 per cent false discovery rate
[@mittleman2020alternative]. Because the sites were called that way, these
counts do not line up against the annotation-dependent counts elsewhere in
this chapter.

Event-level mapping shows how much of transcript usage is not splicing at all.
In up to 84 donors of induced-pluripotent-stem-cell derived macrophages, over
six conditions, between 1,500 and 3,500 associations were detected at a 10 per
cent false discovery rate. The six were three inflammatory stimuli, a
metabolic one, and the unstimulated arm that each of the two datasets carried.
That range is attributed to the condition and the quantification method
together, not to the condition alone. Of the associations found by the
event-level method those authors say they developed, 55 per cent affected
promoter or three-prime end usage rather than internal exons
[@alasoo2019promoter].

Part of that extra yield is bookkeeping. The event-level method returned about
30 per cent more associations than the others in the same macrophage data. It
was also allowed several associations per gene for roughly 24 per cent of
genes, while the full-length transcript analysis was restricted to one lead
association per gene [@alasoo2019promoter].

Testing full-length transcript usage can manufacture a mechanism that is not
there. Up to 60 per cent of transcripts in the Ensembl annotation are
truncated at one end, on these authors' own count. For a second figure they
cite an earlier study: between a quarter and a third of the exon-exon
junctions seen in RNA-seq are absent from transcript databases. Reads from an
unannotated transcript can therefore be reassigned to an annotated one. A
variant that in truth changes only promoter choice can then come out
associated with inclusion of an internal exon that no read supports
[@alasoo2019promoter].

Two technical artefacts can look like isoform-level regulation on their own. A
large effect on total gene expression can produce an apparent change in
transcript usage. So can positional bias in the read coverage along a
transcript. The same authors therefore recommend inspecting read coverage at a
candidate locus before following it up [@alasoo2019promoter].

The three classes are mapped by different variants in different places. In the
same macrophage data, promoter usage associations were enriched at promoters,
with a log enrichment of 2.76. Three-prime end associations were enriched at
three-prime untranslated regions, with one of 3.60. Internal-exon and
intron-excision associations were enriched at splicing-factor binding sites,
with a mean log enrichment of 2.53. Promoter and end associations showed a
mean log enrichment of 1.17 at those same sites [@alasoo2019promoter]. The
source reports these as log enrichments, and no other enrichment figure in
this chapter belongs beside them.

Promoter usage is the most condition-dependent of the three classes, and only
a minority of it has a visible chromatin counterpart. Promoter-usage
associations were 50 per cent more likely than what those authors call
canonical splicing QTLs to be condition-specific. Of 786 promoter-usage
associations, 124, or 15.8 per cent, were in strong linkage with a
chromatin-accessibility association measured in 41 of the same individuals.
That fell to 46, or 5.8 per cent, when the accessible region was required to
lie within a kilobase of a promoter of that gene [@alasoo2019promoter].

Three further poly(A) maps reach well beyond one cell line, and all three are
held in this book's corpus as abstracts alone. That bounds what each of them
may be said to establish. The first is a multi-tissue atlas built from 46
tissues of 467 GTEx donors. It reported roughly 0.4 million common variants
associated with the three-prime untranslated-region polyadenylation of a
target gene. Its authors state that these variants are largely distinct from
other quantitative trait loci, including those for expression
[@apaqtlatlas2021heritability]. The figure counts variants rather than genes
or events.

The same phenotype has now been mapped per cell type in brain. A single-cell
survey of about two million cells from 379 post-mortem human brains identified
three-prime untranslated-region polyadenylation associations for 4,288 genes.
Of 168 brain-trait association loci that depended on one of them, 17.5 per
cent were shared with an expression association [@braincellapa2026singlecell].
That is a share of trait loci, and its complement is not an estimate of
independence.

One gastric cohort maps three phenotypes on a single tissue. It shows that a
shared gene is not a shared variant. In gastric biopsies from 262 Chinese
individuals, 4,636 genes had an expression association, 1,422 a splicing one
and 511 a polyadenylation one. Of the splicing genes 55.3 per cent had no
expression association, as did 49.5 per cent of the polyadenylation genes. For
the genes that did appear in more than one list, over half the variants were
unique to a single phenotype. Those variants sat a median of 25.01 kilobases
apart, in weak linkage with a median r-squared of 0.42
[@gastricqtl2026integrative].

The brain figure is a share of brain-trait loci, and the gastric figures are
shares of genes. Neither measures what the other measures, and neither
measures what the atlas reports.

## Haplotypes carry what mapping cannot {#sec-phasing}

Where variants cannot be separated the effect belongs to a haplotype rather
than to a variant. At ERAP2 two haplotypes differing at forty variants in
perfect linkage segregate in every major human population, at 53 and 47 per
cent [@ye2018isoformusage]. Those authors propose that at least three of the
linked variants on one of them act at different steps. One shifts
transcription initiation to exon 9, and one creates the splice site that
extends exon 10. The third creates a competing splice site that extends exon
15 in about 40 per cent of transcripts. The assignment is offered as a model
consistent with their results and with earlier work, and not as a demonstrated
mechanism.

Measuring isoform structure on the two haplotypes of one person reaches
effects population mapping cannot, because it does not depend on allele
frequency. In the cohort behind the oldest transcript-ratio map,
allele-specific transcript structure was almost as common as allele-specific
expression. It was significant at p below 0.005 in a median of 5.6 per cent of
2,135 testable sites per individual. For expression the figure was 6.5 per
cent of 8,420 sites [@lappalainen2013transcriptome]. The two rates have
different denominators, so the near-equality is between rates and not between
counts. Those authors argue from the overlap that allelic expression is often
driven by transcript-structure variation.

Phasing changes what such a measurement can see. Full-length transcripts were
sequenced from lymphoblastoid lines of a mother, father and child. Single
molecules were assigned to the chromosome they came from, using the
heterozygous sites they contained. The differential allelic-isoform calls that
followed were largely independent of the distance between the exon in question
and the heterozygous site, unlike measurements made on fragmented reads
[@personaltranscriptome2014allelespecific]. That is three individuals rather
than a cohort, and the record is read from an abstract.

Isoform-level phasing at scale has been done outside human. Full-length
single-molecule cDNA sequencing of two maize inbred lines and their reciprocal
crosses phased 6,907 genes in the hybrids, using a phasing method those
authors state they developed. Comparing allelic ratios in the hybrids against
the parents sorted each gene's divergence into five classes. They are cis
only, trans only, cis and trans promoting the same allele, cis and trans
counteracting each other, and conserved [@wang2020maizephasing]. The class in
which both effects favour the same allele was the commonest across embryo,
endosperm and root. The counteracting class came next, and the conserved class
was the least common. That is a cross between two genotypes rather than a
mapping population.

Four records stand behind this section: one named human locus, a trio, a maize
cross, and a within-individual comparison in one human cohort. Each
establishes something about what the design can see, and not one of them is a
population-scale isoform-level map. The ordering of the maize classes can be
given, and their relative frequencies cannot.
