## Deep proteomics detects alternative junctions {#sec-is-it-translated}

@sec-how-functional sets out the three-way disagreement about how much
alternative splicing matters. Protein-level evidence bears on that disagreement
directly. Two routes have asked whether an alternative isoform exists as
protein, and the two do not observe the same thing. Ribosome footprints record
occupancy by the translation machinery. Mass spectrometry records a peptide, a
piece of a protein that survived a digest and reached an instrument. A sentence
that calls both observations "translated" has thrown away the difference.

Ribosome footprints assigned to individual isoforms rather than to genes gave
evidence of translation for 40 to 50 per cent of expressed isoforms. The same
analysis put more than one translated isoform on 53 per cent of expressed human
genes and 33 per cent of mouse genes [@reixachs2020orqas]. The material was
previously published ribosome profiling with matched RNA-seq. It covered glia
and glioma in both species and, in mouse only, hippocampus and embryonic stem
cells [@reixachs2020orqas]. On the human side the measurement therefore rests on
glia and glioma alone [@reixachs2020orqas]. Those isoform-level footprint figures
all come from one study, working on data that had been published before it.

Agreement between the RNA level and the ribosome level was partial. The abstract
of that work puts about 40 per cent of the splicing changes seen in RNA as
matched by a change in translation [@reixachs2020orqas]. The analysis behind it
is reported as counts. Between human glia and glioma, 856 events changed
significantly in RNA splicing and 363 of those also in ribosome space, and in
mouse the overlap was 179 of 471 [@reixachs2020orqas]. Among the cassette exons
that correspond between human and mouse the direction of change was preserved,
and microexons were over-represented in one comparison, glia against glioma
[@reixachs2020orqas].

Mass spectrometry reached the question differently, and had to be pushed hard.
A routine proteomics run reads only a small part of each
protein, and so cannot tell two isoforms apart [@sinitcyn2023deepproteome]. The
depth came from splitting six cell lines with six different enzymes and reading
the pieces three ways. That gave a million unique peptides spanning 17,717
protein groups, at a median coverage of approximately 80 per cent of each
protein's length [@sinitcyn2023deepproteome].

![The same measurement supports two different headlines depending on which genes
are counted. Detection of alternative junctions in protein rises with how well
the gene is covered.](../figures/translated-denominator.svg){#fig-translated width=100%}

The headline result depends on which genes are counted. Set against quantitative
RNA-seq data, about 80 per cent of single-amino-acid variants were seen in
protein. Only about 20 per cent of the exon-exon junctions created by
frame-preserving alternative splicing were, on a denominator that counts the
skipped forms as well as the included ones [@sinitcyn2023deepproteome]. The
paper picks out the proteins its proteomics covered best as those whose genes
reach a transcript-level log2 RPKM of 7 or more. Restricted to those, detection
of frame-preserving splicing events rose to about 64 per cent
[@sinitcyn2023deepproteome]. Within that subset, peptides spanning exon-exon
junctions were detected at comparable rates whether the junction was a
constitutive one or the product of alternative splicing
[@sinitcyn2023deepproteome]. The 20 per cent is a proportion of junctions and
the 64 per cent a proportion of events. Neither figure is a proportion of
isoforms.

That study also accounts for the isoforms it could not see, and names more than
one mechanism. Low transcript abundance, decay triggered by frameshifting events
and low inclusion levels are all offered, and retained introns were the class
most rarely seen, 9 of 105 [@sinitcyn2023deepproteome]. For the single-residue
changes that went undetected the same paper offers two explanations rather than
one. Enrichment analysis of that undetected set returned membrane protein
families, whose peptides those same authors had already concluded are poorly
suited to mass spectrometry [@sinitcyn2023deepproteome]. Two prediction tools
also classified its mutations as deleterious significantly more often, which
those authors read as instability in at least a subset
[@sinitcyn2023deepproteome]. The second explanation is a prediction, and the
step from it to instability is those authors' own.

A separate line of evidence for absence comes from the ribosome side. Isoforms
with RNA expression that failed the translation test were enriched in the
monosome fraction. The isoforms called translated were enriched in polysomes at
every length range tested [@reixachs2020orqas]. Those authors read the monosome
signal as also fitting a minority of their own translated set being
nonsense-mediated-decay substrates, which tend to sit on single ribosomes rather
than polysomes [@reixachs2020orqas].

A 2016 survey asked the question the other way round, looking at which splicing
events the ribosome engages rather than quantifying isoforms. At least 75 per
cent of the exon-skipping events seen in human transcripts of medium to high RNA
abundance also showed up in ribosome-profiling data
[@ribosomeengaged2016splicing]. Small sets of functionally related variants were
engaged at levels out of proportion to their abundance
[@ribosomeengaged2016splicing]. That figure was read here from an abstract
alone. Its denominator is exon-skipping events in transcripts of medium to high
RNA abundance, which is not the denominator of any figure above, so it cannot be
set beside them.

The deep-proteomics study reports its own results as largely consistent with
earlier ribosome-profiling work, and the single study it cites for that is a
2016 ribosome-profiling survey. The reference entry for that survey names
Weatheritt and Blencowe, both of whom are also authors of the deep-proteomics
study itself [@sinitcyn2023deepproteome]. So the two routes are not independent
at the point where they are said to agree. Two methods converging is evidence in
proportion to how separate they are, and two of the names here sit on both
sides. @sec-footprint-assignment sets out how a footprint comes to be assigned to one
isoform, which bears on how separate the two routes are.

### Agreement between the two routes {#sec-two-routes-agree}

How far footprint-based translation estimates agree with protein at the isoform
level has been measured once among the sources read for this chapter. That
measurement draws on the same six human cell lines on both sides. It reports one
coefficient at a time [@calviello2020orfquant].

What it compared was each reading frame's share of its gene's translation
against that frame's share of the same gene's protein abundance
[@calviello2020orfquant]. Across the few dozen genes in which mass
spectrometry matched more than one protein isoform, the correlation was 0.58
[@calviello2020orfquant]. That is the figure in the later of the two revisions of
this preprint, read here at medium confidence. The paper does not say which of
the six lines the coefficient belongs to, reporting only that the others showed
the same pattern [@calviello2020orfquant]. So it is one line's figure and not a
pooled one. Dropping the step that apportions signal between a gene's reading
frames lowered the correlation there and in the other lines examined
[@calviello2020orfquant]. The protein side of the comparison is a share of
abundance rather than a tally of peptide calls.

Two nearer misses are worth stating with their limits. The pipeline behind the
footprint calls above also had its predictions checked against
mass-spectrometry peptides [@reixachs2020orqas]. A region sitting in a distinct
reading frame in one isoform lets a peptide be assigned to it unambiguously, and
such regions exist in 44,299 human and 34,329 mouse annotated isoforms under
Ensembl release 85 [@reixachs2020orqas]. Of those tested, 48 to 73 per cent were
validated by footprint P-site density or by peptides [@reixachs2020orqas]. The
peptides were 328,200 drawn from seven public mouse brain, hippocampus and
embryonic-cell datasets [@reixachs2020orqas]. One percentage therefore covers
two kinds of evidence, and the peptides are mouse.

The second near miss starts from long reads rather than from footprints. Across
GTEx tissues the proteome was used to test long-read transcript models directly
[@glinos2021transcriptome]. Of 29,759 transcripts expressed above 5 transcripts
per million in a sample of the matching tissue, 61 per cent of them novel, 2,397
were validated by peptide matches in mass-spectrometry data from 32 GTEx samples
[@glinos2021transcriptome]. Of those validated transcripts, 1,367 were novel
ones, and annotated and novel transcripts were validated at comparable
proportions [@glinos2021transcriptome]. Validated transcripts were enriched for
exon skipping, which the novel ones drove, while both annotated and novel
intron-retention events validated at lower rates [@glinos2021transcriptome]. For
201 genes more than one transcript was validated, 445 transcripts in all, of
which 294 were novel [@glinos2021transcriptome]. That work is read here as a
preprint.

Nor was that validation run from outside. The paper cites one earlier study for
the proteome it tested against. Its own statement of who did what assigns both
the supply and the analysis of those validation data to four sets of initials
from its own byline [@glinos2021transcriptome]. Reading that as a check made
from inside the study is this book's step rather than the paper's.
@sec-rna-against-protein takes up how transcript and protein abundance compare
per isoform.

Among the sources read for this chapter, none cross-tabulated isoform-level
translation calls against peptide identifications in the same samples. That is
the comparison a claim of two converging routes would want. The searches behind
this paragraph were by keyword and are not exhaustive, so it describes what was
looked for and not what exists. Why the agreement the deep proteome reports with
earlier footprint work is not an independent convergence is set out in
@sec-is-it-translated.

### The sceptical case and whose it is {#sec-sceptical-pole}

The sceptical reading has been put most strongly in a review. A 2017 review
argues that reliable large-scale proteomics identifies only a small fraction of
annotated alternative isoforms, and that the ones it does identify tend to be
the conserved ones that leave functional domains intact
[@proteomecomplexity2017review]. Since most alternative exons appear not to be
under selection, those authors infer that the bulk of the predicted alternative
transcript catalogue may never be translated at all
[@proteomecomplexity2017review]. That is a review's synthesis of the proteomics
evidence rather than a primary result.

The earliest of these sources is a 2007 assessment. It covered the alternatively
spliced gene products annotated across the pilot regions of one genome project,
and concluded that many of them would have markedly different structure and
function from the gene's constitutive product [@encode2007proteincomplement]. It
also concluded that for
the great majority almost no evidence existed that they act as proteins at all
[@encode2007proteincomplement]. Those authors then went beyond the evidence to a
prediction about the whole class. Their prediction was that alternative splicing
is improbable as a route to any large extension of the conventional enzymatic
and structural repertoire of proteins [@encode2007proteincomplement]. That
prediction belongs to those authors and not to this chapter. Both statements
come from one paper, and from one abstract of it.

A protein-level survey eight years later reported something adjacent. It
interrogated peptides from eight large-scale human proteomics experiments and
databases [@dominantisoform2015proteomics]. It found that among the
protein-coding genes detected in them the vast majority had a single dominant
protein isoform, and that it was the same isoform irrespective of tissue or cell
type [@dominantisoform2015proteomics]. Those authors call that result only partly
in agreement with the large-scale RNA sequencing work then most recent
[@dominantisoform2015proteomics]. The denominator is the protein-coding genes
detected in those eight experiments, and not all human genes.

The same survey reported that the forms it found dominant matched, almost
without exception, the representative transcripts picked out by two reference
sets those authors presented as wholly independent
[@dominantisoform2015proteomics]. One set is the consensus coding sequences
agreed between manual curation teams. The other is the principal isoforms
APPRIS predicts from protein sequence, structure and conservation
[@dominantisoform2015proteomics]. The word independent in that sentence is those
authors' own. A reference entry for the 2013 paper describing APPRIS lists eight
authors, three of whom, Ezkurdia, Valencia and Tress, also stand in that
survey's own author list [@murali2025biosurfer]. Agreement with a standard is
not corroboration until the prose says whose standard it was.

A method published in 2018 rests on a matching assumption. Using
transcript-level RNA-seq from the same sample to set prior
likelihoods, it identified a principal isoform for more than 80 per cent of gene
products in what those authors call homogeneous HEK293 cell culture
[@isoformlevel2018rnaseqpriors]. For what they call complex human brain tissue
the figure was more than 70 per cent of the proteins detected
[@isoformlevel2018rnaseqpriors]. Both figures are stated as open lower bounds,
and the two denominators differ. The approach starts from the assumption that a
gene usually makes one isoform in preference to the rest within any one cell
type or tissue [@isoformlevel2018rnaseqpriors]. That assumption is what the
survey above concluded, so the two cannot be offered as support for each other.

Three of these sources are joined by more than a shared position. One document's
reference list prints the author lists of two of them, the 2015 survey under six
names and the 2017 review under three [@wang2017trypsinjunctions]. Valencia and
Tress, each with the same initials in both entries, stand in both of those lists
[@wang2017trypsinjunctions]. A reference entry for the 2007 assessment lists ten
names, Tress at the head, and stops there, with no Valencia among them
[@hegyi2010domainintegrity]. So one surname spans all three entries and a second
spans two of them. Treating those printed names as one group of people is this
book's reading. On that reading the sceptical pole is one line of work rather
than three. The consequence is narrow: it should be weighed once rather than
three times, and that is not in itself a reason to think the position wrong.

What each source says is also narrower than the position they are cited for. Of
these sources only the 2017 review states that the bulk of the annotated
catalogue may never be translated [@proteomecomplexity2017review]. The 2007
assessment speaks to how much evidence existed for those products, not to how
much translation happens [@encode2007proteincomplement]. The dominant-isoform
survey and the method that shares its assumption address which form predominates
where detection succeeds, which is a third question
[@dominantisoform2015proteomics; @isoformlevel2018rnaseqpriors]. Every one of
these sources was read here as an abstract, so none of the counts behind them
has been checked against a full text.
