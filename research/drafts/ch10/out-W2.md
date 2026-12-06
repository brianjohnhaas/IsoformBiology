## The two maps differ in what they hit {#sec-two-maps}

One comparison measured where trait-associated variants and expression QTLs
each sit, and at what genes. It set 22,119 GWAS hits from 44 UK Biobank traits beside 118,996
expression QTLs from 38 GTEx v8 tissues [@mostafavi2023systematic]. Those figures
come from a preprint and not from a peer-reviewed version.

Of those expression QTLs, 43 per cent lay within 10 kilobases of the nearest
transcription start site, against 23 per cent of matched control variants. For
the GWAS hits the same two figures were 22 per cent and 17 per cent
[@mostafavi2023systematic]. Genes nearest a GWAS hit were enriched for strong
selective constraint, 26 per cent with pLI above 0.9 against 21 per cent of
matched controls. Genes nearest an expression QTL were depleted of it, 12 per
cent against 18 per cent. Transcription factors made up 15 per cent of the
genes nearest a GWAS hit, against 10 per cent of matched controls
[@mostafavi2023systematic]. For the genes nearest an expression QTL the figures
were 7 per cent against 9 per cent.

Those authors derive a model for the pattern. In it, for a given effect on expression, selection
acts more strongly against variants regulating genes that matter more for the
trait [@mostafavi2023systematic]. Expression QTL discovery is then suppressed at
precisely the genes a GWAS implicates. The model is a derivation offered as a
mechanism and not a measurement. The same authors put the detection floor of a
typical expression QTL study at a few per cent of expression variance per
variant [@mostafavi2023systematic].

A blood expression QTL meta-analysis of 31,684 individuals detected a local expression QTL for 88 per
cent of the genes tested [@vosa2021largescale]. The same blood meta-analysis found
distal expression QTLs for 3,853 of 10,317 trait-associated variants tested, 37
per cent. The previous largest blood analysis, at 5,311 samples, had found them
for 8 per cent [@vosa2021largescale]. Distal effects on expression were
therefore previously missing largely for want of samples.

A variance-component model was fitted to single-cell data from 928 OneK1K
donors [@chen2026celltypespecific]. It put the median heritability of gene expression from
distal variants at 25 per cent, against 3 per cent from local variants. Those distal effects were
mostly cell-type specific, 59.4 per cent, where local effects were mostly
shared, at 31.1 per cent specific. That 25 per cent is a share of variance,
where the 37 per cent above is a share of variants tested.

A formal model makes distal effects the main route from genotype to trait. It
partitions genetic contributions into direct effects of core genes and indirect
effects of peripheral genes acting as distal regulators
[@trans2018omnigenicinheritance]. Co-regulation of core genes can then amplify
peripheral variation until almost all genetic variance comes through it. This
book holds the abstract of a preprint of that work. The colocalisation audit
set trans effects aside on stated grounds [@connally2022missing]. Distal
expression QTLs are believed to act through the variant's effect as a local
expression QTL for some other gene, and the known exceptions do not generalise.

One name stands last on the preprint byline behind the selection account, and
last in the author list recorded for the distal model. It also sits mid-way
along the long consortium byline behind the blood meta-analysis. Reading that as
one party is this book's inference from the bylines, and a middle name among
that many supports little.

## Stimulus and stage add expression QTLs {#sec-context-qtl}

The audit that measured the gap also proposed what might close it. It offers
context-dependent gene expression as one likely model for what those authors
name missing regulation [@connally2022missing]. Their table splits the context-dependent case into cell type, developmental timing,
and cell state or environment. Each of the three is offered as something to be
tested rather than as a result [@connally2022missing].

Exposing primary monocytes from 432 healthy Europeans to interferon gamma or to
lipopolysaccharide left more than half of the local expression QTLs detectable
only in the stimulated cells [@innate2014monocytevariants]. The induced set was
significantly enriched for GWAS loci, and that work is held here as an abstract
and no more.

Monocytes from 134 individuals, all men and all described as of German descent, were stimulated
with three microbial ligands at two time points [@kimhellmuth2017genetic]. The
yield was 417 response expression QTLs, which was between 3 and 18 per cent of
the local expression QTLs in any one condition. Of those 417, between 13 and 51
per cent were specific to one stimulus and between 32 and 64 per cent to one
time point.

Across eleven autoimmune traits, the response expression QTLs were
significantly enriched for GWAS signal in seven [@kimhellmuth2017genetic]. The
constant expression QTLs from the same experiment were enriched in three of
those seven, and narcolepsy ran the other way. The two sets put through that
test are not the 417 response and 677 constant QTLs reported elsewhere in the
paper. Judging both too small for it, those authors eased the discovery
cut-offs until they had 1,128 and 1,165.

Colocalisation against 33 GWAS traits in the same study yielded four loci with
strong evidence that a response expression QTL and the trait share a causal
variant [@kimhellmuth2017genetic]. Strong evidence there was a rule on two
posteriors rather than one posterior over a threshold. One
paper therefore reports both that enrichment and four resolved loci, and an
account of it needs both.

Chromatin has been measured alongside expression in the same cells. Macrophages
were exposed to interferon gamma, to Salmonella, and to both
[@shared2018enhancerpriming]. About 60 per cent of the stimulus-specific
expression QTLs that had a detectable chromatin effect already altered
chromatin accessibility in the unstimulated cells. Those authors read that as
enhancer priming, and as a reason that detecting the downstream expression
effect will require profiling many stimulated states and time points. That
record too is held here as an abstract.

Stage is a different axis from stimulus, because a condition applied to cells
is not a point reached by them. Expression QTLs were mapped at 16 time points
across the differentiation of 19 induced pluripotent stem cell lines into
cardiomyocytes [@dynamic2019differentiationeqtl]. That found hundreds of
expression QTLs whose effect changed over time. Those authors state that the
nonlinear ones, acting only at intermediate stages, cannot be found from mature
tissue at all. That work too is held here as an abstract.

A larger differentiation study priced the gain against a mature-tissue
catalogue. This book holds a preprint of it and a published abstract, and their
counts differ. The preprint maps expression QTLs across three stages of midbrain
dopaminergic differentiation, and under rotenone stress, in 215 cell lines
[@jerber2021populationscale]. It reports 1,052 expression QTLs colocalising with
at least one of 25 neurological traits, 485 of them found only in that dataset.
Those authors describe the 485 as roughly 10 per cent more colocalisation events
than the 5,028 obtained from expression QTLs across all 48 GTEx tissues. Of the
485, 298, or 61 per cent, were associated with expression QTLs detected at the
latest differentiation stage or after oxidative stress
[@jerber2021populationscale]. The published version of that differentiation
study reports 1,284 expression QTLs colocalising with a known neurological trait
risk locus, and 46 per cent of them absent from the GTEx catalogue
[@jerber2021populationscale]. That record is an abstract, and both counts stand
here as two versions of one work.

Of 338 genes with treatment-dependent allelic imbalance in cardiomyocytes, 170 and 178
were expression QTL genes in the matching GTEx heart tissues
[@findley2021functional]. That is no enrichment at all over background. In
lymphoblastoid lines such genes were significantly depleted among Geuvadis
expression QTL genes, at an odds ratio of 0.55. In the same system, 80.5 per
cent of the variants showing treatment-dependent allelic imbalance did so in
only one of the twelve treatments tested [@findley2021functional].

Across 970 transcriptomes of resting and stimulated monocytes from 200 individuals of
African and European descent, 1,464 loci were associated with isoform usage
[@rotival2019defining]. Of those 1,464, 9 per cent were specific to a
stimulated state, and the set as a whole was enriched for disease-associated
loci. The same study reports 235 splicing QTLs that appear only after immune
stimulation, 34 of which overlapped a catalogued GWAS association
[@rotival2019defining]. The 9 per cent and the 235 are kept apart here, nothing read
for this book mapping them together.

In primary chondrocytes from 101 donors, each culture was split between a
resting control and a fibronectin fragment treatment that mimics an
osteoarthritis trigger [@byun2025response]. The mapping gave 7,188 splicing QTLs affecting 3,056 genes, and more than a
thousand behaved differently between the two conditions. That paper's summary
puts the difference as 738 resting-specific and 343 treatment-specific splicing
QTLs. Its results text instead filters to 677 condition-specific genes, 400 of whose
lead variants acted more strongly in the resting cultures and 277 more strongly
in the treated ones. Condition specificity is reported there at more
than one level, and the figures are not interchangeable.

The authors of the positional comparison, in the same preprint, reviewed this
literature and judged its contribution to explaining trait-associated variants
modest [@mostafavi2023systematic]. They cite a neuronal differentiation study that
added about 10 per cent more colocalisations with neurological trait loci
beyond GTEx. They cite as well a GTEx cell-type analysis colocalising with about
8 per cent of GWAS hits. Both figures are
cited from other studies rather than measured by those authors, and the second
has GWAS hits as its denominator. Every gain above is counted against a
denominator of its own, so they are not one series.

## Mixing cell types cancels the signal {#sec-celltype-qtl}

Which cells were measured is a different question from what was done to them.
Interactions between estimated cell-type abundance and genotype were mapped
across 43 cell-type and tissue combinations in GTEx v8
[@kimhellmuth2020celltype]. That gave 3,347 protein-coding and lincRNA genes
with a cell-type interaction expression QTL, and 987 with an interaction
splicing QTL. Of the interaction expression QTLs, 85 per cent were at genes
that also had a standard expression QTL, and 21 per cent of those were not in
linkage disequilibrium with any of the gene's independent standard signals.
These counts come from a preprint and not from a peer-reviewed version.

Tested against 87 complex traits, 13,702 interaction expression QTL genes and
2,938 interaction splicing QTL genes gave 1,370 interaction expression QTLs and
89 interaction splicing QTLs colocalising with at least one trait
[@kimhellmuth2020celltype]. For 467 of those 1,370, 34 per cent, only the
interaction QTL colocalised and the standard bulk tissue expression QTL did
not. The interaction expression QTLs were active in an average of four
tissues for epithelial cells and five for neurons. The standard expression QTLs
in the same tissue sets averaged 11 and 12 tissues [@kimhellmuth2020celltype].
Those authors conclude that cell-type composition has to be accounted for
before a study can describe which tissues a regulatory effect is shared
between.

Single-nucleus expression QTL mapping in eight brain cell types from 192
individuals identified 7,607 genes with a local expression QTL
[@celltypespecific2022eightbrain]. Of those, 3,537, or 46 per cent, showed
cell-type-specific effects. Those authors report the cell-type-level expression
QTLs acting on more constrained genes and with larger effect sizes than the
tissue-level ones. Only their abstract is held here, so neither comparison is
quantified.

In the single-cell data from 928 OneK1K donors, all cells per donor were summed
to imitate a bulk tissue sample [@chen2026celltypespecific]. That left local
expression QTLs looking only 5 per cent cell-type specific. The
figure measured within individual cell types was 30 per cent. Mixing therefore
cancels much of the cell-type-specific signal rather than merely diluting it.
In the same cohort, the 200 genes with the most cell-type-specific expression
QTLs mediated 9.0 per cent of the heritability of blood-related traits
[@chen2026celltypespecific]. That is a fivefold enrichment over other genes. The
200 top genes defined from the bulk proxy mediated 3.1 per cent.

In a second single-cell cohort the same association held
[@chen2026celltypespecific]. Genes whose expression QTLs were more cell-type
specific sat under tighter selective constraint, carried more linked enhancers,
and occupied denser positions in co-expression networks. That cohort showed
greater specificity than the first, 63 per cent against 34 per cent. The source
says of neither figure what it is the specificity of. Its 34 per cent is
also not the 31.1 per cent the same analysis gives for the first cohort's local
expression QTLs, and neither line says whether the two measure the same
quantity. Those authors read the result as support for the hypothesis
that known expression QTLs are mostly large shared effects while complex traits
run on weak cell-type-specific ones. Their
conclusion is that the missing regulation consists mostly of effects too small
to reach significance individually without very large samples.

Testing for genotype-by-context interaction in
1.2 million single cells from 982 OneK1K donors identified 3,155
context-dependent expression QTL associations [@liu2026scalable]. Of those,
2,022 were at genes with no detectable static effect. The test gave 374
colocalisations across 94 traits at 270 distinct loci, 197 of which the
matching static expression QTLs did not recover. The denominator of that 197 is
loci and not GWAS associations, and the counts come from a preprint. The same
interaction test was applied to adipose-derived mesenchymal stem cells from 118
donors under metabolic stimulation [@liu2026scalable]. That raised the number of
genes with a detected expression QTL by 36 to 92 per cent, depending on the cell
population.

The response experiment in stimulated monocytes and the cell-type interaction
analysis in GTEx have the same person standing first on both bylines. This book
reads them as one group's work and not as two.
