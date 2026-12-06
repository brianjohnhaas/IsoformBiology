## Differences that touch no amino acid {#sec-utr-only}

An isoform pair can differ in no amino acid at all. The two transcripts carry
the same open reading frame, and what separates them sits in the untranslated
sequence ahead of it or behind it. A leader can set which start codon the
ribosome reaches, and so which protein a gene makes. Whether a difference of
that kind also changes how much protein a gene makes is the question the
sections below take up. A record that answers one of those questions has not
answered the other. The leader comes first here, because what moves is the
identity of the product.

The length of a 5' UTR, and not only its sequence content, determines which
start codon the ribosome uses. A change confined to untranslated sequence can
therefore change the protein that is made [@ly2026utrlength]. The start site
sets the leader's length, so moving the start site changes the ratio of the two
protein forms a gene makes, with the coding sequence untouched
[@ly2026utrlength]. The effect came out of earlier reporter work. That paper's
introduction credits Kozak with showing that cutting a reporter message's leader
below 30 nucleotides encourages the ribosome to slide past the first start codon
[@ly2026utrlength]. The work it cites is from 1991 and from 2022
[@ly2026utrlength]. Its own open question is whether transcripts in living cells
make use of the effect [@ly2026utrlength].

The same mechanism turns up in inherited disease. A deletion inside the VHL
untranslated leader was found to push translation toward the shorter of that
gene's two protein forms [@ly2026utrlength]. A variant confined to an
untranslated region shifted the balance between two proteins, and a pipeline
filtering variants down to the coding sequence would have discarded it.
@sec-vus covers how RNA evidence enters clinical variant interpretation.

### Leader length sets which start codon is used {#sec-leader-sets-protein}

At three genes, altering the length of the leader alone moved initiation between
two start codons. At two of the three it moved output between two proteins that
go to different places. At AKR7A2 the native 20-nucleotide leader produced both
a mitochondrial and a cytosolic protein from one messenger RNA
[@ly2026utrlength]. Lengthening that leader to 40 nucleotides gave the
mitochondrial protein alone, and mutating the first start codon removed the
mitochondrial protein [@ly2026utrlength]. The two destinations are tied to the
two start codons [@ly2026utrlength].

ALDH9A1, whose annotated leader is four nucleotides, behaved the same way. Its
native messenger made both a mitochondrial and a cytosolic protein
[@ly2026utrlength]. Lengthening that leader to 40 nucleotides pushed output
toward the mitochondrial form, and shortening it further pushed output the other
way [@ly2026utrlength]. Strengthening the weak context of the first start codon
also favoured the mitochondrial one [@ly2026utrlength]. Both changes acted on
which of the two proteins was made. Alternative transcription can work in the
lengthening direction too, and an alternative start site extends the ALDH9A1
leader from 4 to 28 nucleotides [@ly2026utrlength]. The longer-leader messenger
initiated more at the first start codon and raised the share of the
mitochondrial protein [@ly2026utrlength].

GUK1 shows the effect with the coding sequence held entirely fixed. The
annotated transcript has a 28-nucleotide leader and an alternative start site
gives a 2-nucleotide leader, with the open reading frame identical in both
[@ly2026utrlength]. A reporter carrying each leader in turn showed more
ribosomes sliding past the first start codon with the 2-nucleotide leader
[@ly2026utrlength]. What was measured there is which start codon the ribosome
used.

Those authors state that the pattern is consistent with ribosomes sliding past
the first start codon. They also state that a structural model predicts the same
thing [@ly2026utrlength]. In that model the ribosome engages the message so that
the first forty to fifty nucleotides are a blind spot [@ly2026utrlength]. Which
of the two operates is, by their own account, unsettled [@ly2026utrlength]. The
way such experiments are usually built destroys the effect as well. The
doxycycline-inducible promoter those authors used appends about 78 nucleotides
to the leader, which abolished the effect at AKR7A2 and at ALDH9A1
[@ly2026utrlength]. Plasmid and transgene systems can therefore report the wrong
start codon, and those authors treat in vitro transcribed messenger RNA with a
defined end as the safer assay [@ly2026utrlength].

Two counts describe how far the mechanism reaches, and they are not a fraction
of each other. Start-site ribosome profiling identified at least 75 human genes
that have a short leader and make more than one translational isoform
[@ly2026utrlength]. Annotation lists 2,899 genes carrying at least one
short-leader messenger RNA. Those authors say plainly that they could not test
the rest, because not all of them are expressed in the single cell line they
profiled [@ly2026utrlength]. Across a panel of nine cell lines the ratio of
long-leader to short-leader transcript varied by 48-fold at ALDH9A1 and by
31-fold at GUK1 [@ly2026utrlength]. That is a difference in transcript and not
in protein. Mining ClinVar for alleles predicted to change leader length
returned 988 across 519 genes [@ly2026utrlength].

Complement factor D is the contrast rather than another instance. Its two start
codons send the protein to different places, the annotated one to the Golgi and
the downstream one to the cytosol and nucleus [@ly2026utrlength]. The annotated
transcript makes only the Golgi form, and a separate downstream transcription
start site deletes the annotated start codon altogether and forces the truncated
form [@ly2026utrlength]. Deleting a start codon removes coding sequence, so that
difference is not confined to the leader. Immunoprecipitation with quantitative
mass spectrometry also recovered only two secretory-pathway partners for the
annotated form, and a broad network for the truncated one [@ly2026utrlength].
Mapping transcription start sites by cap analysis in HeLa cells found 81,079
sites, with 86 per cent of genes, 7,714 of 8,314, using more than one
[@ly2026utrlength]. Of those sites, 8,468 lay downstream of the gene's annotated
start codon, which those authors predict would force production of a shortened
protein [@ly2026utrlength].

### The measured strength of a start codon's context {#sec-start-codon-context}

The strength of a start codon's surrounding sequence has been measured
exhaustively. A reporter library covered all 65,536 variants of the eight
positions around the start codon, the six bases immediately before the AUG and
the two immediately after it. It was sorted by fluorescence and sequenced
[@noderer2014facsseq]. Interactions between neighbouring positions mattered
beyond anything a single consensus motif could express [@noderer2014facsseq].

A scanning model built on those measured context strengths paired each annotated
start codon with the nearest in-frame AUG downstream of it. It predicted 1,341
human genes in which a downstream start codon would be used at least half as
often as the annotated one [@noderer2014facsseq]. Of those, 1,023 fell between a
half and parity and 318 sat at parity or above [@noderer2014facsseq]. Each
figure counts the genes that met a threshold of predicted usage. The predictions
were then checked against initiation mapped by ribosome footprints in mouse
embryonic stem cells, over 980 transcripts that passed the filters
[@noderer2014facsseq]. Of the transcripts predicted to initiate downstream at
least as often as at the annotated start, 93 per cent showed footprint evidence
of it [@noderer2014facsseq]. The older rule of thumb, which rests on two
positions of the context, gave 63 per cent [@noderer2014facsseq].

Reporters were built from ten human genes whose annotated start codon sits in a
weak context that is itself conserved. All of them initiated more productively
at the next AUG downstream than at the annotated start, and at CMPK1 initiation
at the annotated start was below detection [@benitezcantos2020downstream].
Putting the annotated codon into a strong context then failed to stop initiation
at the downstream codon in eight of those ten genes
[@benitezcantos2020downstream]. ISL2 and LIMK1 were the two where it worked
[@benitezcantos2020downstream]. At CMPK1 initiation stayed predominantly
downstream even in a perfect context [@benitezcantos2020downstream]. Those
authors read that as evidence that something besides the immediate context can
override it [@benitezcantos2020downstream].

Switching the annotated start of the LIMK1 and ISL2 cassettes into a strong
context changed where the reporter protein ended up, though not equally at the
two genes [@benitezcantos2020downstream]. LIMK1 product from the optimised
construct gathered at cell contacts and the cell edge and sat with F-actin. The
wild-type LIMK1 product was spread evenly through the cytosol
[@benitezcantos2020downstream]. At ISL2 the only change was that less of the
signal sat in the nucleus relative to the cytosol
[@benitezcantos2020downstream]. Those authors offer that as support for an idea
rather than as a demonstration of it [@benitezcantos2020downstream]. The idea is
that proteoforms begun at different start codons can be directed to different
compartments [@benitezcantos2020downstream].

The arrangement of these codons is not uniform across the genome. Among human
messenger RNAs in the weakest measured tenth of start-codon contexts, the next
in-frame AUG lies closer to the annotated start than it does in the strongest
tenth, and it sits in a stronger context [@benitezcantos2020downstream]. No such
pattern holds for out-of-frame downstream AUGs [@benitezcantos2020downstream].

An element in the leader can also act on one protein form and leave the others
alone. A short reading frame encoding three amino acids begins 186 nucleotides
upstream of the main start codon of VEGF-A, and is conserved between species
[@bastide2008vegfuorf]. It decides which VEGF-A protein is made
[@bastide2008vegfuorf]. Destroying its start codon raised AUG-initiated
translation of the VEGF 121 form and left the 165 and 189 forms untouched
[@bastide2008vegfuorf]. A minigene that had to be spliced first gave the same
answer as the cDNA constructs [@bastide2008vegfuorf]. That upstream frame lies
inside one of the internal ribosome entry sites of the leader, and is itself
translated mostly without a cap [@bastide2008vegfuorf].
