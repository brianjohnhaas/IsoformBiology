### Domain loss as the mechanism under test {#sec-domain-loss}

One way to ask whether an isoform does something different is to ask what it has
lost. That question has been put to a whole interactome as a rule. A
computational method predicted isoform-level interactions from interactions
measured experimentally between the reference proteins
[@ghadie2017isoforminteractome]. Its single rule was that an isoform keeps an
interaction only if it keeps a domain known to mediate it
[@ghadie2017isoforminteractome]. That makes domain loss the explicit mechanism
under test. Run on the systematically mapped HI-II-14 interactome, the method
produced 2,185 retained and 303 lost interactions [@ghadie2017isoforminteractome].
Those counts cover 917 reference proteins and their 1,227 UniProt-annotated
alternative isoforms [@ghadie2017isoforminteractome].

On that rule, 130 of the 580 genes with two or more UniProt isoforms inside the
predicted HI-II-14 network, 22.4 per cent, had at least one isoform predicted to
lose an interaction [@ghadie2017isoforminteractome]. The interaction lost is one
the gene's reference protein makes. Counted by isoform pair rather than by gene,
18.8 per cent of same-gene UniProt isoform pairs in that network were expected to
have different interaction profiles [@ghadie2017isoforminteractome]. Both
denominators sit inside one predicted network. Neither is a count of human genes
or of human isoform pairs.

Whether the rule is right is a separate measurement, and it has been made. Tested
against the experimental isoform interaction data, the rule correctly predicted
only 53 of 171 observed interaction losses, a true positive rate of 0.31
[@ghadie2017isoforminteractome]. The test ran over 260 reference interactions
that carried a full or partial domain annotation
[@ghadie2017isoforminteractome]. So roughly two thirds of observed
isoform-specific interaction losses were not predicted by domain loss
[@ghadie2017isoforminteractome]. What that bears on is the rule's predictions
rather than the cause of any one loss.

Those authors read the same test as a success rather than a failure. The rule
wrongly predicted loss for only 12 of 117 interactions the isoform actually kept,
a false positive rate of 0.10 [@ghadie2017isoforminteractome]. That puts the true
positive rate at three times the false positive rate
[@ghadie2017isoforminteractome]. The reported p value is 2.6 times ten to the
minus five by Fisher's exact test [@ghadie2017isoforminteractome]. One test
supports both readings, so the chapter carries both. The rule rarely predicts a
loss that did not happen, and it misses most of the losses that did.

How much rewiring the method finds depends on which interaction dataset it runs
over. One quantity is the ratio of protein pairs binding different subsets of a
gene's isoforms to pairs binding the same subset. That ratio was 12.9 per cent on
a literature-curated interactome and 4.4 per cent on a systematically mapped one
[@ghadie2017isoforminteractome]. The gap all but closes, to 6.1 against 5.2 per
cent, once the protein hubs above vertex degree 5 are taken out
[@ghadie2017isoforminteractome]. Those authors say it does not meaningfully bias
their isoform-level predictions [@ghadie2017isoforminteractome]. This book treats
the pair of figures as its clearest case of a proportion describing the dataset
as much as the biology.

What the predicted rewiring separates is not arbitrary. Partners that bind
different subsets of a gene's isoforms are more unlike each other than partners
that bind the same subset [@ghadie2017isoforminteractome]. The three properties
compared were biological function, tissue expression and disease association
[@ghadie2017isoforminteractome]. That is the same direction the experimental
isoform interactome reported, and @sec-interactome gives that experiment
[@ghadie2017isoforminteractome].

A second route counts how often an isoform difference lands inside an annotated
element at all. It does not ask what the protein then does. Measured over
GENCODE's annotation of human transcription factor genes, 1,707 of the annotated
alternative isoforms, 74 per cent of them, differ from their gene's MANE
reference isoform by at least one amino acid inside an annotated functional
element [@lambourne2025tfisoforms]. The elements counted were Pfam domains,
experimentally mapped activation or repression domains, and nuclear import or
export signals [@lambourne2025tfisoforms]. The surrounding annotation holds 4,144
high-confidence protein-coding transcripts across 1,635 such genes, reference
isoforms included [@lambourne2025tfisoforms]. That total is not the denominator of
the 74 per cent [@lambourne2025tfisoforms]. The survey was read here as a
preprint.

Where the difference falls is not random. DNA-binding domains and effector
domains were hit slightly less often than chance would place them, a shortfall
those authors report as statistically significant [@lambourne2025tfisoforms].
Nuclear import and export signals and other Pfam domains showed no such
statistically significant effect [@lambourne2025tfisoforms].

The differences are large rather than cosmetic. Across annotated alternative
transcription factor isoforms the median alternative isoform is missing 18.8 per
cent of its reference isoform's amino acids [@lambourne2025tfisoforms].
Insertions and frameshifts are rare by comparison. Insertions affect more than a
tenth of the protein in 195 isoforms, 8.5 per cent, and frameshifts do so in 68
isoforms, 3 per cent [@lambourne2025tfisoforms].

A measured version of the same question comes from the transcription factor
survey. The two mediating domains of an interaction could be
inferred from a database of domain-domain pairings for 152 of the 936 gene-level
interactions, 16 per cent [@lambourne2025tfisoforms]. That was possible only for
interactions involving the gene's reference isoform [@lambourne2025tfisoforms].
Within that subset, losing the whole binding domain always destroyed the
interaction [@lambourne2025tfisoforms]. Changes outside that domain frequently
destroyed it too [@lambourne2025tfisoforms]. Always and frequently are that
paper's words, and the chapter attaches no frequency to either.

That result and the predictive test above are not two readings of one finding.
They are different papers, and their conditionals run in opposite directions. One
says what follows when a whole domain goes. The other asks how often an observed
loss was predicted by a domain going. Neither corroborates the other, and the
chapter keeps them apart.

Two single-gene cases show that domain annotation is not enough on its own. Of two GRHL3 isoforms that both failed to bind the partner
GRHL2, only one was actually missing the annotated dimerisation domain
[@lambourne2025tfisoforms]. An alternative CREB1 isoform differs from the
reference only by a 14-amino-acid in-frame exon [@lambourne2025tfisoforms]. That
exon lies in a predicted disordered region 165 residues from the DNA-binding
domain [@lambourne2025tfisoforms]. The isoform nonetheless bound none of the DNA
targets the reference bound in the yeast one-hybrid assay
[@lambourne2025tfisoforms]. On a protein-binding microarray its affinity for DNA
was only subtly lower, so the two assays disagree about the same isoform
[@lambourne2025tfisoforms].

An isoform difference can also remove a modification site rather than a domain.
One measured case shows it at a single gene. An alternative CREB5 isoform is
missing two conserved threonine-proline motifs that are known kinase substrates
[@lambourne2025tfisoforms]. It loses its interaction with the kinase JNK2, and
its transcriptional activity falls [@lambourne2025tfisoforms].

Both routes have been annotated at catalogue scale. One structure-resolved
database was built over the reference annotation plus two cancer long-read
transcriptomes [@steuer2026splisoforms]. It annotated 49,856 of its non-canonical
isoforms as having lost a Pfam domain relative to their gene's canonical isoform
[@steuer2026splisoforms]. In the same catalogue, 82,343 non-canonical isoforms
carried a change in how accessible a known post-translational modification site
was [@steuer2026splisoforms]. Neither count comes with a share of anything. The
catalogue holds 131,507 unique isoform protein sequences at 22,054 genes with the
canonical isoforms included, and how many non-canonical isoforms it holds is not
printed [@steuer2026splisoforms]. That work was read here as a preprint. The
catalogue it counts over is one of predicted models, which
@sec-predicted-structures takes up.

A further measurement asks the question of splice sites rather than of isoforms.
Across the annotated human splice variants in one protein sequence database,
7,146 of 33,223 splice sites, about 22 per cent, fall inside an annotated
globular domain [@hegyi2010domainintegrity]. Randomising the sites along the
protein puts 11,576 of the same 33,223, about 35 per cent, inside one
[@hegyi2010domainintegrity]. Among the variants whose transcripts have been
independently confirmed the figure falls to about 9 per cent
[@hegyi2010domainintegrity]. That last figure is reported as 1,019 of 10,743
domains [@hegyi2010domainintegrity]. It counts domains where the first two count
splice sites, so the three are not one series.

What the work cited here measures is whether an isoform difference lands in an
annotated element. The second thing it measures is whether a lost domain predicts
a lost interaction. What a partially removed domain still does is a different
question, and none of the work cited here answers it.

### A confidence score cannot stand alone {#sec-predicted-structures}

Comparing two isoforms as structures mostly means comparing two predictions. One
survey, read here as a preprint, reports that structures of alternative isoforms
determined by experiment were almost non-existent [@lambourne2025tfisoforms]. That is why its own
structural comparison rested on predicted models instead
[@lambourne2025tfisoforms].

The authors of one isoform-structure catalogue describe the resources they built
on as a poor fit for the isoform question. They say the AlphaFold database is
organised around a single canonical sequence for each protein
[@steuer2026splisoforms]. Its isoform coverage they call partial and recent
[@steuer2026splisoforms]. They fault the other large predicted-structure
resource, the ESM Atlas, on separate grounds
[@steuer2026splisoforms]. What that resource models is metagenomic diversity
rather than the diversity of human transcripts [@steuer2026splisoforms]. Those
authors build a catalogue of their own, so the assessment is attributed here
rather than adopted.

Two such catalogues are cited here, and they are separate efforts. One predicted
structures for every viable isoform rather than one per gene
[@steuer2026splisoforms]. It produced 124,687 models covering a catalogue of
131,507 unique isoform protein sequences at 22,054 human genes
[@steuer2026splisoforms]. The other predicted structures for every
protein-coding isoform of 1,000 residues or fewer in a large assembled human
transcript catalogue [@sommer2022structureguided]. That came to 127,398 distinct
protein isoforms, drawn from 233,973 transcripts across 20,666 gene loci
[@sommer2022structureguided]. Most of its isoforms were assembled from the GTEx
RNA sequencing collection, a small number of reference proteins aside
[@sommer2022structureguided]. Those authors call that collection a deep,
high-quality body of work spanning many human tissues
[@sommer2022structureguided]. The two totals are close in size and belong to
different catalogues, so neither checks the other. The first of the two was read
here as a preprint.

The first catalogue reports what confidence its models carried across isoform
classes.
Canonical and annotated alternative isoforms were modelled at similar
self-reported confidence in a single modelling run over both
[@steuer2026splisoforms]. It was the novel long-read isoforms rather than the
annotated alternative ones that carried the largest low-confidence tail
[@steuer2026splisoforms]. Put in numbers, 45 per cent of the novel long-read
isoforms fell below a mean confidence score of 70, against 39 per cent of
canonical proteins [@steuer2026splisoforms]. That paper gives the two
proportions and no difference between them, so this book names no gap either
[@steuer2026splisoforms]. Those two proportions compare novel long-read isoforms
with canonical proteins. They are not the comparison between annotated
alternative isoforms and canonical ones. The score is the modelling run's own,
which is why it is reported here as a confidence measure and not as an accuracy.

The second catalogue asked how often an alternative isoform scores better than
the annotated one. Over that catalogue, 22,644 transcripts, 9.7 per cent of those
examined, encoded an isoform whose predicted structure scored higher confidence
than the gene's reference isoform [@sommer2022structureguided]. After filtering
on expression, 940 isoforms at 632 loci, 3.4 per cent of reference loci, looked
more stably folded than the annotated primary product
[@sommer2022structureguided]. The first figure is a share of the transcripts
examined and the second a share of reference loci, so the two percentages have
different denominators.

That paper also states what its own confidence threshold means. At 35
per cent of the human protein-coding gene loci that analysis covered, the isoform
observed most often scored under 70 on the predictor's confidence measure
[@sommer2022structureguided]. That paper takes 70 as the point below which a
predicted structure cannot generally be relied on
[@sommer2022structureguided]. It also says a lower score may mean the prediction
failed or the protein is disordered [@sommer2022structureguided]. Both readings
stay open, and the score on its own does not separate them.

Two named cases show what the score cannot settle. At VEGFB, two isoforms that
are both well characterised and both functional score 81.7 and 69.5
[@sommer2022structureguided]. A threshold on the score would have discarded one
of them [@sommer2022structureguided]. So a folding confidence score is not
sufficient on its own to pick the real isoform
[@sommer2022structureguided]. The conclusion those authors draw is that several
kinds of information have to be combined, not that the score is unusable
[@sommer2022structureguided].

Those authors also name the direction the error runs. An isoform that is not
functional can score better than one that is
[@sommer2022structureguided]. Leaving out a short disordered stretch that the
functional protein needs is enough to do it [@sommer2022structureguided]. That is
a stated limitation rather than a case.

The second case comes from the other catalogue. One frameshifted isoform of
ZNF268 destroys the gene's effector domain and never reaches its DNA-binding
array [@steuer2026splisoforms]. Its novel C-terminus is nonetheless predicted as
a confidently folded helix, at a mean score of about 80
[@steuer2026splisoforms]. Confidence in a predicted structure is not evidence of
preserved function [@steuer2026splisoforms].

How closely such models match solved structures of alternative isoforms has not
been assessed at scale in anything the keyword searches this project ran turned
up. Those searches are known to miss tokens that documents in this corpus do
carry. The nearest statement available is one survey's own report that
experimentally determined isoform structures were almost non-existent
[@lambourne2025tfisoforms].

### Localisation differs across a selected panel {#sec-isoform-localisation}

Where a protein ends up is a third axis on which two isoforms can differ. One
study in this book's corpus has imaged it isoform by isoform. Subcellular
localisation and condensate formation were assayed isoform by isoform for 189
isoforms of 60 transcription factor genes [@lambourne2025tfisoforms]. Each tagged
protein was imaged in two human cell lines [@lambourne2025tfisoforms]. The
observation is therefore of a tagged protein, and the work was read here as a
preprint.

The 60 genes were chosen because their isoforms had already shown a functional
difference, and in each cell line about half of the alternative isoforms differed
from their gene's reference isoform in where the protein sat or whether it formed
condensates [@lambourne2025tfisoforms]. That proportion is a property of the
panel, and the panel was assembled from genes already known to differ.

Of the two properties, where the protein goes changed more often than whether the
protein formed condensates [@lambourne2025tfisoforms]. FOXP2 shows one way that
this can happen. Its isoforms all form condensates, but the ones lacking the nuclear
localisation signal form them in the cytoplasm instead of the nucleus
[@lambourne2025tfisoforms].

Across the collection, where a protein ended up could not be predicted from the annotated
nuclear localisation signals [@lambourne2025tfisoforms]. So few signals were
annotated in the cloned isoforms that no clear association with localisation
could be found [@lambourne2025tfisoforms]. FOXP2 is an exception those authors
name on that point, its isoforms' localisation being explained by the annotated
signal [@lambourne2025tfisoforms]. The negative is a failure of the annotation
rather than a result about signals. What was tested was the association with the
annotated nuclear localisation signals.

Localisation also failed to line up with which partners an isoform binds. Where
an isoform's protein goes was not significantly associated with
which partners it binds [@lambourne2025tfisoforms]. Isoform pairs differing in
localisation or condensate behaviour were no more likely than others to differ in
protein or DNA binding [@lambourne2025tfisoforms]. They did tend to differ in
transcriptional activity [@lambourne2025tfisoforms]. An absence of significant
association in one dataset of this size is not a demonstration that the two
properties are independent.
