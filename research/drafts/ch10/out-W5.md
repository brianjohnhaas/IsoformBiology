## How much heritability runs through splicing {#sec-how-much}

The case above is easy to overstate, and the same datasets support a more
measured reading.

GWAS catalog variants in GTEx v8 were enriched for cis-eQTLs 1.46-fold and for
cis-splicing QTLs 1.86-fold, measured against all the variants tested for
QTLs. The splicing QTLs are the smaller annotation, 20 per cent of tested
variants against 43 per cent [@aguet2019gtex], so the per-variant enrichment
favours splicing. The consortium adds that this overlap test draws on neither
the full genome-wide association statistics nor any correction for linkage
contamination [@aguet2019gtex]. Matched against null variants of similar minor
allele frequency, distance to the transcription start site and local linkage
disequilibrium, the two figures came back 1.43-fold and 1.52-fold
[@aguet2019gtex]. These GTEx v8 figures come from a preprint, as do the blood
and multi-layer partitions below.

The consortium's own reading of that is cautious. Under the robust enrichment
analyses the relative GWAS enrichments of splicing and expression QTLs were
similar and not significantly different, and because far more expression QTLs
were discovered, the consortium inferred a greater aggregated contribution
from them [@aguet2019gtex]. Its joint analysis cuts the other way, each class
contributing to complex trait variation independently of the other
[@aguet2019gtex].

A partition reports its annotation rule as much as the biology. One expression
dataset, GTEx meta-analysed across tissues, was partitioned across 41 traits
by stratified LD score regression under three rules. All significant cis-QTLs
gave 1.80-fold enrichment for disease heritability, a 95 per cent credible set
2.75-fold, and fine-mapped posterior weighting 5.84-fold
[@hormozdiari2018leveraging].

The same work ranked five molecular classes from fine-mapped BLUEPRINT data in
three immune cell types. Each was significantly enriched across those traits:
expression QTLs 5.44-fold, two histone marks 4.28-fold and 4.27-fold, splicing
QTLs 3.61-fold, methylation QTLs 2.81-fold [@hormozdiari2018leveraging].
Fitted jointly rather than one at a time, every class kept a significant
unique contribution except splicing, whose LD scores correlated 0.56 to 0.57
with the expression annotations [@hormozdiari2018leveraging]. Those authors
read that as splicing QTLs being largely captured by expression QTLs in their
data. They qualify it themselves, noting earlier work in which splicing QTLs
could carry information independent of expression QTLs, and asking for larger
splicing datasets [@hormozdiari2018leveraging].

Partitioning heritability by annotation gives the same shape. In blood, the
roughly 1.0 per cent of SNPs annotated as expression QTLs explained 13.9 per
cent of heritability on average across traits. The much smaller splicing-QTL
annotation, 0.1 per cent of SNPs, explained 2.8 per cent, and protein QTLs,
0.2 per cent of SNPs, explained 4.0 per cent [@liu2025transcriptional]. That
pair, 13.9 against 2.8, is the figure a reader carries away. It is a share of
SNP heritability credited to a QTL annotation in blood by SBayesRC, averaged
across traits, in a preprint. Per annotated SNP the same model reverses the
order over 27 traits, splicing QTLs most enriched at 27.2-fold, protein QTLs
25.5-fold and expression QTLs 13.6-fold [@liu2025transcriptional].

Those authors say why the three cannot be compared as discovered. The
expression data had the largest sample size and covered only protein-coding
genes. The splicing data had the smallest sample size and a broader gene set,
and the protein data only the proteins on one assay panel
[@liu2025transcriptional]. Then they took that difference out of the
comparison. Restricted to 1,457 shared genes, with expression and protein data
down-sampled to the splicing data's sample size, the three contributed
comparably to heritability and to prediction [@liu2025transcriptional].
Splicing and protein QTLs came out slightly ahead of expression.

That partition's annotations are binary flags built only from QTLs that passed
a conditional significance test, which those authors say over-represents
large-effect QTLs [@liu2025transcriptional]. The analysis covers only cis
effects, by those authors' own account [@liu2025transcriptional]. How much the
union of the three explained depended strongly on which traits were analysed
[@liu2025transcriptional]. It came to 20.3 per cent of SNP heritability over
27 traits, and 29.9 per cent for blood-related traits
[@liu2025transcriptional]. Against a size-matched deleteriousness annotation
that union's 16.2-fold per-SNP enrichment sat beside 14.6-fold
[@liu2025transcriptional]. And those authors attribute their differences from
two earlier estimates of a nominally similar quantity to method rather than to
biology [@liu2025transcriptional].

A disagreement is usually read off figures like these, and its sides are not
where they look. The authors of the colocalisation audit list splicing QTLs
among the explanations their own results rule out, on two grounds
[@connally2022missing]. Splicing QTLs have repeatedly been found to account
for a smaller share of phenotypic variance than expression QTLs
[@connally2022missing]. They also cannot reach the many trait associations
lying in intergenic regions [@connally2022missing]. The blood partition's
shares point the same way as that first ground. They are not the same
quantity, though: a share of phenotypic variance against a share of SNP
heritability credited to an annotation. The brain splicing-QTL work of
@sec-sqtl-finds looks like the other side of the argument. Four of the eight
names on the blood partition's byline are printed again on that paper's byline
[@liu2025transcriptional]. One institute stands in both affiliation blocks
[@liu2025transcriptional]. This book reads a repeated name string as the same
person, so the two apparent sides are not two camps.

Fitting the layers together moves splicing back up. A joint fine-mapping
partition over three layers and several tissues had expression, summed across
tissues, explaining roughly 5 to 25 per cent of trait heritability across 14
traits [@qian2025multiomics]. Splicing and RNA stability came out comparable
with it [@qian2025multiomics]. For LDL cholesterol expression explained 24.8
per cent, splicing 17.77 per cent and RNA stability 3.55 per cent
[@qian2025multiomics]. Fitting three layers from one tissue jointly reduced
each layer's share only modestly for four traits, which those authors read as
modest sharing [@qian2025multiomics]. That reads against the immune cell
result, and the two differ in method, in dataset and in trait set.

Discovery power has been varied directly in one non-human partition. In about
120,000 cattle across 37 traits, expression and splicing variants discovered
from 16 tissues jointly explained 69.2 per cent of heritability
[@xiang2023cattle]. The average of the single-tissue analyses on the same
traits was 25 per cent [@xiang2023cattle]. Those authors attribute the
difference to a more than sixteen-fold increase in the sample size used to
call the variants. With variants called across all 16 tissues and the layers
modelled separately, splicing variants explained more heritability in cis than
expression variants, 58 per cent against 29 per cent [@xiang2023cattle].
Modelled jointly, the combined cis class explained 45.3 per cent and the trans
class 23.9 per cent, against 12.7 per cent and 12 per cent from single-tissue
discovery [@xiang2023cattle].

Across ninety bovine complex traits in a second cattle preprint, the
isoform-ratio, event-splicing and isoform-abundance annotations had the
strongest per-variant effects of the molecular phenotypes tested while
contributing less overall [@zheng2026cattle]. The largest shares of
heritability went to the metabolite-interaction, gene-expression, splicing and
cell-type-interaction annotations, at 12.8, 12.3, 11.5 and 11.0 per cent
[@zheng2026cattle].

The protein layer is counted in another unit again. Across 68,992
tissue-metabolite pairs, protein QTLs alone implicated 5,682
gene-tissue-metabolite triplets against 4,128 from expression and 8,610 from
both [@okamoto2025multiintact]. Those are triplets for metabolite traits, not
shares of heritability.

The 11 per cent the chapter opens with is another quantity again. It is
heritability mediated by assayed gene expression levels, averaged over 42
traits and taken from GTEx cis-eQTL data in 48 tissues [@yao2020quantifying].

## A mediated fraction is not a share of loci {#sec-mediation-limits}

Each of those fractions is a property of the estimator behind it, and the
estimators say so themselves.

The authors of mediated expression score regression set out three causal
situations that all produce overlap between a GWAS signal and an expression
QTL: mediation, pleiotropy and linkage [@yao2020quantifying]. Only mediation
says anything about a variant's mechanism, and colocalisation tests can
sometimes exclude linkage but not pleiotropy, where transcriptome-wide
association studies exclude neither [@yao2020quantifying]. Their own estimator
applies no significance threshold to the genes or SNPs it includes, where
colocalisation, association testing and partitioning by QTL status all do
[@yao2020quantifying]. The share of GWAS loci colocalising with a QTL is read
in practice as a measure of contribution. The authors of the joint partition
state flatly that it estimates no contribution to heritability at all
[@qian2025multiomics].

Expression and splicing are not separable variables either. Colocalisation and
mediated expression score regression each analyse one QTL dataset at a time
[@qian2025multiomics]. So a newly assayed class whose QTLs are also expression
QTLs has its contribution overstated unless expression is controlled for
[@qian2025multiomics]. How the signal divides between the two therefore
follows the model fitted, as @sec-how-much shows twice over.

What was measured bounds what a mediated fraction means. The quantity reported
is heritability mediated by expression as assayed. Those authors say it can be
far smaller than mediation in the causal cell types if the assayed tissue does
not represent them [@yao2020quantifying]. Where the panel is not the causal
tissue, the estimator converges not on mediation in that tissue but on that
mediation times the average squared genetic correlation of expression between
assayed and causal tissues [@yao2020quantifying]. Those authors say their
simulations bore that prediction out. An unassayed tissue therefore shrinks
the estimate rather than dropping out of it.

Two independence assumptions come with the method. It is unbiased only if a
gene's effect magnitude on the trait is uncorrelated with its eQTL effect
magnitudes [@yao2020quantifying]. The second is that non-mediated SNP effects
are uncorrelated with eQTL effects [@yao2020quantifying]. A violation biases
the estimate in the direction of the correlation. Those authors report it
unbiased or nearly unbiased across every simulated genetic architecture above
an expression panel of 500 samples, and only with the best expression-score
method they tried [@yao2020quantifying]. Against that they put a single
tissue's usual panel below the same 500, and give pooling tissues as the way
round it [@yao2020quantifying].

The estimates behave accordingly: single-tissue estimates ran below estimates
meta-analysed across tissues, and tracked the tissue's sample size at an
R-squared of 0.71 [@yao2020quantifying]. Those authors read that as downward
bias from low sample size rather than as biology. A parallel relation appears
in the stratified partition. The unique information a tissue's fine-mapped
expression-QTL annotation carried about 41 traits rose with that tissue's eQTL
sample size, at an R-squared of 0.69 [@hormozdiari2018leveraging]. Those
authors attribute the relation to statistical power rather than to relevance
[@hormozdiari2018leveraging]. That asymmetry reaches the comparisons of
@sec-how-much, where the blood partition's expression panel was the largest of
its three and its splicing panel the smallest.

An independent reassessment simulated the method against a known truth and
found imputation error biases it downwards [@lin2023mescrobustness]. With
expression scores estimated from an external panel it understated mediated
heritability and overstated both the non-mediated and the total, while
supplied true effect sizes left it unbiased [@lin2023mescrobustness]. That
held in simulations where every one of its independence assumptions was
satisfied. In the same simulation the bias shrank as the panel grew without
going away, the heritability estimate still visibly biased once the expression
panel reached 2,500 samples [@lin2023mescrobustness]. The bias in the
non-mediated component held steady across every panel size tried
[@lin2023mescrobustness]. The same reassessment found the rescue by gene
stratification tested only a weak violation [@lin2023mescrobustness]. It adds
that mediated heritability is a continuous annotation, a case where the
underlying partition method is not guaranteed to be unbiased
[@lin2023mescrobustness].

The joint partition's preprint pushes the other way on tissues. Two widely
used estimators were tested against a simulation in which particular tissues
had been set to contribute no heritability at all [@qian2025multiomics].
Mediated expression score regression and a fine-mapping-based
transcriptome-wide method both still returned large contributions for those
tissues when run one tissue at a time [@qian2025multiomics]. One of those
findings is about the estimate as a whole and the other about a single tissue,
so neither settles the other.

The partition methods carry an assumption of their own. Every functional
heritability-partition method the stratified partition's authors were aware of
makes one assumption, theirs included [@hormozdiari2018leveraging]. Causal
trait effect sizes are taken to be independent and identically distributed
once allele frequency, linkage disequilibrium and annotation value are
accounted for [@hormozdiari2018leveraging]. They state that this is violated
when causal variants are sparse, as QTL annotations make them, and warn that
their estimates should not be treated as rigorous lower bounds
[@hormozdiari2018leveraging].
