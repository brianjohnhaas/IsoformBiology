@sec-ends established where isoform differences sit in a transcript. Most sit at
the start of the coding sequence, at the end, or outside the reading frame,
rather than in the middle.

The next question is what such a difference does to the protein. Three answers
all turn up often: the protein changes at one end, its sequence stays the same
while the amount made changes, or the transcript yields no protein at all.

## The two protein ends change by different routes {#sec-what-changes}

The cause of a difference is not the same at the two ends of a protein, and
establishing that took one systematic comparison. It covered 35,082 pairs of
protein isoforms taken from the human reference annotation
[@murali2025biosurfer]. Differences at the start of the protein were attributed
mostly to the gene starting transcription somewhere else, which accounted for 70
per cent of them [@murali2025biosurfer]. Splicing within the 5' UTR accounted
for 9 per cent [@murali2025biosurfer]. Differences at the other end had a
different dominant cause. There, 72 per cent arose from a shift in reading frame
caused by splicing or by a retained intron [@murali2025biosurfer].

Those pairs are drawn from an annotation, so the proportions describe what has
been annotated. That reading is this book's own, and so is the point that
follows. The comparison is one analysis by one group. No second study was found,
in this book's searches of its own corpus, that sorts amino-terminal,
carboxy-terminal and internal differences by the mechanism behind each.

![What produces a difference depends on where in the protein the difference
sits. The proportions are of pairs of protein isoforms taken from the human
reference annotation.](../figures/mechanism-by-region.svg){#fig-mechanism-region width=100%}

The same comparison has been run once more, on a proteome predicted from
long-read sequencing of one human cell line. It showed trends similar to the
ones these same authors had found in the annotation. The one divergence was that
a larger share of transcripts were predicted to be destroyed by
nonsense-mediated decay [@murali2025biosurfer]. That re-run is not an outside
check, and the reason for saying so sits in the two papers themselves. Those
authors state that they put the long-read data through a
proteogenomics pipeline of their own, built in earlier work, and they cite two
papers for it [@murali2025biosurfer]. The reference entry for the second of
those, in their own list, is a long-read proteogenomics study published in
Genome Biology in 2022 [@murali2025biosurfer]. The group that produced the
long-read proteome shares its last author with the paper that defines and runs
the comparison [@miller2022longreadproteogenomics]. This book therefore reads
the re-run as the same analysis extended, and not as corroboration from
elsewhere.

What the sequence at those ends is made of has been partitioned too, by an
analysis of mammalian transcriptomes. Alternative protein sequences carried a
significantly greater fraction of predicted intrinsically disordered region than
constitutive sequences did [@shabalina2014proteinends]. Of the disordered
regions lying within alternative sequence, over 80 per cent fell in the variable
five-prime and three-prime regions rather than in the core coding sequence
[@shabalina2014proteinends].

A second line of the same paper puts the regulatory content in the same place.
Phosphorylation sites determined by experiment were about four-fold more
numerous in the variable five-prime and three-prime regions of alternative
protein sequence, 7,419 sites, than in its core coding sequence, 1,851 sites
[@shabalina2014proteinends]. Those authors say that ratio is consistent with the
variable regions being four-fold longer, so the count is not by itself an
enrichment [@shabalina2014proteinends]. The density of those sites was
significantly higher in the three-prime variable region than in either the
five-prime one or the alternative core [@shabalina2014proteinends]. The two
findings are one paper's two lines rather than two corroborations.

A separate survey counted carboxy-terminal variation across the annotation
directly. A difference was counted within the last 20 residues of an isoform,
over the Ensembl GRCh38 human protein set of December 2022 [@chu2026cterminal].
On that basis up to 62.5 per cent of human genes have isoforms bearing more than
one type of carboxy-terminus, and 22.4 per cent produce five or more distinct
ones [@chu2026cterminal]. That share of genes cannot be set against the 35,082
isoform pairs above, which count a different thing.

The same survey measured how large such a difference tends to be. Restricted to
isoforms whose sequences are identical except at the carboxy-terminus, more than
3,000 human genes encode a pair differing by fewer than 20 amino acids
[@chu2026cterminal]. More than 1,000 encode a pair differing by fewer than five
residues [@chu2026cterminal]. No total number of genes bearing such a difference
is reported, so neither count can be turned into a proportion
[@chu2026cterminal].

Run over events the annotation had missed, a partition of the same kind answers
differently. The events were Arabidopsis intron-retention events whose intron
was held in 15 per cent or more of transcripts, in wild-type or in acinus pinin
seedlings
[@reyes2026arabidopsisproteome]. Of the 1,901 unannotated coding-region
intron-retention events meeting that cut-off, 1,742, or 91.6 per cent, were
predicted to produce a truncated protein [@reyes2026arabidopsisproteome]. The
figure for annotated intron-retention events in the Araport11 annotation was 509
of 1,265, or 40.2 per cent [@reyes2026arabidopsisproteome]. Both are predictions
from sequence and not protein measurements. The partition at the head of this
section is therefore a statement about annotated isoforms.

### Ragged codons and tandem acceptors {#sec-one-codon}

Between the two ends, splicing can change exactly one residue. It does so by two
mechanisms that are easy to mistake for one.

A codon can be split across a splice junction, so that joining different exons
changes a single amino acid without adding or removing any. The comparison above
found this behind 17 per cent of internal sequence changes, and those authors
named the pattern ragged codons [@murali2025biosurfer]. What an event-level metric does
measure is set out in @sec-psi.

The second mechanism inserts or deletes a codon instead, and it was quantified
long before the partition above. Splice acceptors carrying the NAGNAG motif have
two tandem acceptors sitting three bases apart, and they occur in 30 per cent of
human genes [@nagnag2004proteomeplasticity]. Those authors report the
distribution to be non-random, evolutionarily conserved and tissue-specific
[@nagnag2004proteomeplasticity]. A ragged codon substitutes a residue and leaves
the protein's length alone, while a tandem acceptor adds or removes one. The two
are neighbouring mechanisms and not one quantity.

A current catalogue counts the motif against a named genome build. It puts the
mechanism at 13,236 tandem NAGNAG three-prime splice sites in the GRCh38 human
reference genome [@navid2026nagnagvariants]. That is roughly 5 to 6 per cent of
all human three-prime splice sites, each able to yield transcript isoforms
differing by a single codon [@navid2026nagnagvariants]. That work is a preprint,
and its denominator is splice sites, where the 30 per cent above is a share of
genes.

How often splicing changes one residue has also been measured from data rather
than from annotation. Deep RNA-seq across 16 human tissues put tandem NAGNAG
acceptors at slightly more than 20 per cent of the alternative splicing events
in coding regions that preserve the reading frame [@bradley2012rnatriplets].
On that reckoning, single-codon differences are the second most common
protein-producing splicing event after exon skipping [@bradley2012rnatriplets]. The denominator
there is frame-preserving events in coding regions, not isoform pairs. So that
20 per cent and the 17 per cent above are different quantities.

Whether such a difference is regulated is where the figures diverge most, and
the design is what moves them. Within the protein-coding regions of human genes,
more than 2,000 NAGNAG events were found whose two isoforms were both expressed
at 5 per cent or more in at least one of 16 tissues [@bradley2012rnatriplets].
Of those, 73 per cent showed evidence of tissue-specific regulation
[@bradley2012rnatriplets]. About 42 per cent were strongly regulated, meaning
that the isoform ratio moved by at least 25 percentage points between tissues
[@bradley2012rnatriplets].

The same paper's mouse arm gives smaller figures. In eight mouse tissues only 28
per cent of alternatively spliced NAGNAGs showed tissue-specific regulation, and
8 per cent were strongly regulated [@bradley2012rnatriplets]. Those authors put
the gap down to three properties of the human side of the comparison
[@bradley2012rnatriplets]. More tissues were sampled, the donors differed more
from one another genetically, and read coverage varied more
[@bradley2012rnatriplets]. They also estimated false discovery rates, from
technical replicates in human and biological replicates in mouse
[@bradley2012rnatriplets]. Extrapolating to 16 tissues, they put the strongly
regulated fraction at between 12 and 37 per cent in mammals
[@bradley2012rnatriplets]. So the regulated share is 73 per cent in human and 28
per cent in mouse. The strongly regulated share is 42 per cent, 8 per cent, or
12 to 37 per cent, depending on which arm and which estimate is named.

Conservation tracks the regulated minority rather than the class as a whole.
Among NAGNAGs alternatively spliced in human, the strongly regulated ones were
about ten times more likely than the unregulated ones to be alternatively
spliced in their mouse orthologs [@bradley2012rnatriplets]. The relation held in
the other direction too [@bradley2012rnatriplets]. Those authors argue that this
would not be expected if the splicing were selectively neutral
[@bradley2012rnatriplets].

None of it is settled, and the disagreement is in print. Before that
measurement, several groups had argued that tandem acceptor splicing is purely
stochastic, not evolutionarily conserved and not physiologically relevant
[@bradley2012rnatriplets]. Studies of selected genes using PCR and capillary
electrophoresis had reached differing conclusions about whether it is
tissue-specific at all [@bradley2012rnatriplets]. That account of the
disagreement is the measuring laboratory's own summary of work it goes on to
contradict.

A result in a different animal argues the other way. Deep sequencing of
trans-spliced messenger RNAs in the tunicate Ciona intestinalis found
substantial use of closely spaced alternative trans-splice acceptors
[@ciona2010transsplicedmrnas]. Those authors read that as showing that the
prevalence of three-nucleotide tandem acceptor events is driven by spliceosomal
mechanism, rather than by nonsense-mediated decay or by selection at the protein
level [@ciona2010transsplicedmrnas]. That is trans-splicing in a tunicate, read
here from an abstract, and no protein was measured.

A one-residue difference can be seen directly in protein, at least where the
proteome is searched deeply enough. Unique peptides from an aggregated
Arabidopsis proteome supported the translation of distinct spliced isoforms
[@reyes2026arabidopsisproteome]. Among the events so captured was an alternative
three-prime splice site in EIF2 BETA that inserts one extra glutamine
[@reyes2026arabidopsisproteome]. That event adds a codon rather than rebuilding
one, so it does not demonstrate the ragged codon at the protein level.

### Alternative segments are predicted disordered {#sec-alt-disorder}

What an alternative segment adds or removes is, on the evidence available, less
structured than constitutive sequence. Almost all of that evidence is
prediction, and the exception is the oldest study.

One set of 46 differentially spliced human genes was assembled from proteins
with experimentally characterised structured and disordered segments
[@altsplicing2006disorder]. Of the 75 alternatively spliced fragments in them,
81 per cent fell in regions that were fully or partially disordered, 57 per cent
and 24 per cent respectively [@altsplicing2006disorder]. A predicted analysis of
558 SwissProt proteins carrying 1,266 alternatively spliced fragments agreed
[@altsplicing2006disorder]. Those figures were read here from that paper's
abstract, and the denominator in each is fragments rather than genes.

Comparing exon classes rather than whole isoforms gives firmer denominators and
the same direction. Of the 1,426 segments encoded by tissue-specific cassette
exons, 31 per cent had more than half their residues in predicted disordered
regions [@buljan2012tissuespecific]. The comparable figures were 22 per cent of
the 13,755 segments encoded by other cassette exons, and 16 per cent of the
137,046 encoded by constitutive exons [@buljan2012tissuespecific]. Within the
same genes the tissue-specific exons still led the others, 31 per cent against
21 per cent [@buljan2012tissuespecific].

The sequence in those segments is not free to drift. At the protein level both
the disordered regions and the predicted binding motifs within tissue-specific
exons showed higher conservation than their counterparts in other cassette exons
[@buljan2012tissuespecific]. Within a tissue-specific segment, the residues
forming a binding motif were more conserved than the rest of the segment
[@buljan2012tissuespecific].

A shifted reading frame points the same way, in a set chosen for the purpose.
One set of 67 human genes was picked for carrying a dual-coding region of at
least 75 nucleotides [@dualcoding2010disorder]. For plus-one shifts, predicted
disorder averaged 47.2 per cent in the ancestral frame against 58.2 per cent in
the derived frame [@dualcoding2010disorder]. For minus-one shifts the figures
were 16.7 per cent against 56.3 per cent, where the average for human proteins
is about 30 per cent [@dualcoding2010disorder]. In that set the shifted frame
encoded a mostly disordered segment, meaning more than half its residues
predicted disordered, in 39 of 62 cases [@dualcoding2010disorder]. Those authors
take that as evidence that such products can exist and function without a folded
structure [@dualcoding2010disorder]. The 67 genes and the 62 cases are the two
denominators that abstract gives, and they are not interchangeable.

One further comparison, read as a preprint, puts the difference in residues.
Alternative isoforms are predicted to be more disordered than the reference
isoforms of the same genes [@lambourne2025tfisoforms]. The median was 57 per
cent of residues in intrinsically disordered regions, against 50 per cent for
reference isoforms [@lambourne2025tfisoforms].

The conservation result above is for segments encoded by tissue-specific cassette
exons, which are internal segments. Nothing among the studies this chapter cites
measures conservation for a tail read out of a shifted frame. This book's
searches of its own corpus found no such measurement either.
@sec-frameshift-tails gives what those tails are known to do instead.

### An alternative tail and what it costs {#sec-frameshift-tails}

A tail can also be read out of a shifted frame, which turns sequence annotated
as untranslated into protein. How many loci can do that has been counted in
mouse against a stated threshold. The criterion was that skipping the
penultimate exon shift the frame and add at least 20 new amino acids, at least
10 of them read out of sequence annotated as three-prime untranslated region
[@preussner2020utrcoding]. That identified 3,233 transcripts from 2,860 gene
loci, which those authors give as more than 10 per cent of all protein-coding
genes [@preussner2020utrcoding]. The count is of loci where such a tail is
possible under that criterion, so a shorter threshold would give a different
number.

The events are not hypothetical, and most of them were not in the annotation. Of
the 3,233 penultimate exons identified, 2,152, or 66.6 per cent, were not fully
included in at least one of 22 mouse tissues in public RNA-seq
[@preussner2020utrcoding]. Not fully included here means a percent-spliced-in
below 90 [@preussner2020utrcoding]. Of those 2,152 events, 1,844, or 85.7 per
cent, had not been annotated before [@preussner2020utrcoding]. The second figure
is a share of the events found skipped, and not of the 3,233 exons or the 2,860
loci.

The tails do reach protein, and the evidence is peptides from tissue. Mass
spectrometry of mouse brain lysate found 705 separate peptides, drawn from 482
separate transcripts, out of the 7,887 tryptic peptides such tails could in
principle yield [@preussner2020utrcoding]. Of those peptides 461 belong to one
isoform alone, which fixes the identity of 380 frameshifted forms
[@preussner2020utrcoding]. Those authors expect the true number to be well above
this, since peptides of similar mass from more plentiful proteins hide them
[@preussner2020utrcoding].

What the new tail costs the protein depends on what it is made of. The tails
read out of three-prime untranslated sequence were enriched in proline
[@preussner2020utrcoding]. They were also predicted to carry more unstructured
sequence than the canonical tails they replace, markedly more for the subset
whose proline content rose most [@preussner2020utrcoding]. In all cases tested,
those authors report, the extension caused proteasome-dependent destabilisation
and strongly reduced basal expression while messenger RNA expression was not
decreased [@preussner2020utrcoding]. A proline-free version of the alternative
U2AF26 tail was significantly stabilised [@preussner2020utrcoding].

At scale the shortened life held only for the proline-rich subset. Of 564 mouse
gene loci whose penultimate exon was detectably skipped in 3T3 cells, protein
half-life was available for 192 [@preussner2020utrcoding]. Those 192 were not
generally less stable than all 3,573 proteins measured in that dataset
[@preussner2020utrcoding]. Among the subgroups, only the 80 whose alternative
frame raised proline content were significantly less stable than all the
expressed genes [@preussner2020utrcoding]. The 36 whose alternative frame
lowered it were not [@preussner2020utrcoding]. That comparison is against the
expressed genes at large rather than between the 80 and the 36. The half-life
readout also holds no way of telling one of the two protein forms from the
other, so what it reports is the durability of the gene's whole protein output
[@preussner2020utrcoding].

A tail read out of a shifted frame is a change in sequence before it is anything
else. The splicing that produces such a tail happens at thousands of exons, and
peptides fix the identity of 380 of the resulting forms [@preussner2020utrcoding].
Where the new frame raises proline content, the gene's protein output is
shorter-lived. What none of this establishes is a function for the new terminus,
or the loss of one.

A neighbouring question has been asked about alternative carboxy-termini of any
origin, and the answer runs in both directions. Of 11 genes tested beyond the
known SMN2 case, 7 had isoforms with distinct protein half-lives
[@chu2026cterminal]. Among ten genes with programmed stop-codon readthrough, the
readthrough form differed in stability from the canonical form in six
[@chu2026cterminal]. It was in some of those cases more stable and in others
less [@chu2026cterminal].

Whether such a terminus looks destabilising turns on the comparator. An earlier
survey had judged readthrough tails suppressive by comparing a reporter carrying
the tail with the bare reporter [@chu2026cterminal]. These authors instead
compared the readthrough tail with the gene's own wild-type tail
[@chu2026cterminal]. The wild-type tail reduced reporter levels too, more
strongly than the readthrough tail for some genes and less strongly for others
[@chu2026cterminal]. Both of those comparisons are of reporter constructs.

These two bodies of work are not two answers to one question. One measures
extensions read out of three-prime untranslated sequence after a penultimate
exon is skipped. The other measures isoforms differing only in their last
residues, programmed readthrough among them. @sec-alt-disorder holds what is
known about how structured either kind of segment is.
