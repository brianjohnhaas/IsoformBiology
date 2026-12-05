### Spliced leaders put the ends outside the gene {#sec-sl-trans-splicing}

Trypanosomes rearranged the problem altogether, and did so long before anyone
could sequence a transcriptome. Their messenger RNAs were shown to share an
identical 35-nucleotide leader at the 5' end, present on many and probably all
of them [@parsons1984splicedleader]. Genes are transcribed polycistronically,
and individual mature mRNAs are carved out of that transcript by
spliced-leader trans-splicing, obligatorily coupled to cleavage and
polyadenylation in the intergenic regions [@kolev2026transsplicing]. That
account of the architecture is a preprint, and the experiment behind it is
older. The splicing reaction there sets transcript boundaries instead of
choosing internal exon content.

That coupling was established by mutagenesis rather than inference. Blocks of
the intergenic region between the beta- and alpha-tubulin genes were replaced
one at a time. One pyrimidine-rich tract at the alpha-tubulin splice acceptor
determines both accurate trans-splicing downstream of itself and 3'-end
formation upstream [@pyrimidine1994transsplicing]. Destroying that tract
produced cryptic splice site use, and misplaced poly(A) sites even where the
wild-type poly(A) site was left intact [@pyrimidine1994transsplicing].

Choosing between acceptor sites is the trypanosome equivalent of choosing an
exon, and one gene shows the choice doing work. *Trypanosoma brucei* runs a
single isoleucyl-tRNA synthetase gene as two proteins by choosing where to add
the spliced leader. RNA interference aimed only at the 5' untranslated region
unique to the longer variant removed the mitochondrial protein and left the
cytosolic one untouched, after which uncharged isoleucine tRNA piled up inside
the mitochondrion while the cytosolic pool stayed charged
[@rettig2011dualtargeting]. The loss of mitochondrial charging produced no
growth defect, so this is an isoform-specific molecular phenotype rather than
an isoform-specific fitness cost [@rettig2011dualtargeting]. The ratio between
the two is set partly by decay rather than by site choice alone. The cytosolic
short variant is three to four times the more abundant, and after
transcription was blocked the long variant fell to half its level in about 22
minutes against about 66 minutes for the short one [@rettig2011dualtargeting].

Whether that mechanism broadens the proteome in general is a separate
question, and the genome-wide test says no. The internal start codons that
alternative acceptor sites would expose are no better conserved between *T.
brucei* and *T. cruzi* than other internal ATG codons
[@soulette2019transsplicing]. The genuine first codons of open reading frames
clearly are so conserved, and ribosome profiling did not show the alternative
ones occupied [@soulette2019transsplicing]. A stage-specific version of the
question gets a similar answer. *Leishmania major* does shift which
spliced-leader site it prefers as it becomes infective, with 523 of 8,797
genes changing their primary acceptor between the procyclic and metacyclic
stages [@dillon2015leishmania]. The genes that switched were no more likely to
change expression level than those that did not, so the switching does not
look like the mechanism of differentiation [@dillon2015leishmania].

The mechanism is not confined to trypanosomes, as @sec-sl-distribution sets
out.

### The leader turns up beyond the trypanosomes {#sec-sl-distribution}

Spliced-leader addition turns up outside the trypanosomes, one lineage at a
time. A survey sequenced hundreds of full-length cDNAs from fifteen species,
representing all the major dinoflagellate orders
[@splicedleader2007dinoflagellates]. Those cDNAs carried an identical
22-nucleotide leader on nuclear-encoded messages, in every one of the
fifteen [@splicedleader2007dinoflagellates]. That assay reports presence per
species, not a fraction of transcripts. In one coral endosymbiont the
dinoflagellate-specific leader sat on essentially every clone of a
cap-selective library of full-length cDNAs
[@dinosl2013symbiodiniumkawagutii]. The denominator there is the clones of
that library, not the transcripts of the species.

Euglenids came earlier, and they came with a complication. A short leader on
cytoplasmic messenger RNAs proved absent from the nuclear gene it sat on
[@shortleader1991euglena]. Those authors proposed trans-splicing, and
concluded that *Euglena* runs it widely alongside a cis-splicing mechanism
[@shortleader1991euglena]. A cryptomonad later broke a coupling treated
until then as part of the mechanism, since its transcripts showed no
apparent polycistronic transcription [@roy2017cryptomonads].

Mapping leader-containing reads to that cryptomonad's genome put
trans-splicing at about 20.9 per cent of its genes [@roy2017cryptomonads].
The author calls that likely to be an underestimate, and names three grounds
[@roy2017cryptomonads]. They are the little RNA sequencing available,
possible misannotation of gene 5' ends, and genes trans-spliced only under
some conditions [@roy2017cryptomonads]. The proteome question of
@sec-sl-trans-splicing gets the same answer there. Alternative acceptor
sites inside predicted coding sequence were rare, 181 genes of the 3,601
with a well-supported site [@roy2017cryptomonads]. Proteome diversification,
he concludes, does not appear to apply in cryptomonads
[@roy2017cryptomonads].

The author of the cryptomonad report raised the problem with such a list
himself. That search and the others like it were not taxonomically
systematic, so the known instances may reflect where people have looked as
much as any difference in biology [@roy2017cryptomonads]. Two published
readings of that distribution disagree. Comparing published spliced-leader
RNAs from several eukaryotic groups, a 2017 analysis judged their shared
secondary structures too similar to have arisen repeatedly
[@earlyorigin2017splicedleader]. It favoured an origin no later than the
common ancestor of all living eukaryotes, followed by loss in most lineages
[@earlyorigin2017splicedleader]. A review of recurrent genomic evolution
reaches the opposite conclusion. Those authors call the distribution across
protists and animals highly punctate [@maeso2012recurrentevolution]. They
say the phylogenetic evidence they cite suggests frequent origin from
ancestors lacking the mechanism, and that no case of loss in any lineage is
known [@maeso2012recurrentevolution]. Their model is a ratchet: the 5'
untranslated regions decay once the mechanism is in place, which makes
reversal very unlikely [@maeso2012recurrentevolution]. They add that
secondary loss is hard to prove with current data and detection methods
[@maeso2012recurrentevolution]. What can be stated here is the disagreement,
not either side of it.

### Introns with no conventional boundaries {#sec-euglena-code}

A 2025 genome-scale study of *Euglena* goes further than coexistence. Its
authors report that the organism uses introns without conventional
boundaries codominantly with introns that have them
[@nomura2025euglenaintrons]. They call that codominance unique among
eukaryotes [@nomura2025euglenaintrons]. They then deduced structural rules
for that class, and built the code from scratch [@nomura2025euglenaintrons].
Five cassettes of fully artificial 50-base-pair sequence, designed only to
satisfy those requirements, were knocked in at an endogenous locus
[@nomura2025euglenaintrons]. Every resulting line accumulated the host
transcript and formed storage granules to the same extent as the wild type
[@nomura2025euglenaintrons]. The readout was transcript accumulation and
granule formation rather than splicing efficiency, at the one locus tested
[@nomura2025euglenaintrons]. Those authors take it as showing the synthetic
sequences are as spliceable as natural nonconventional introns
[@nomura2025euglenaintrons].

The same paper bounds those rules twice. They came from one subset, the
introns those authors call nonslidable, which left out the 69.1 per cent of
annotated nonconventional introns that are slidable
[@nomura2025euglenaintrons]. The pattern that resulted is found in 61.2 per
cent of all annotated nonconventional introns of that genome
[@nomura2025euglenaintrons].
