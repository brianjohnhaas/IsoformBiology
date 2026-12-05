## Plants {#sec-plants}

A normalised deep-coverage survey of Arabidopsis put alternative splicing at
61.2 per cent of intron-containing genes, in flower and seedling tissue grown
without stress, and those authors treat the figure as a floor
[@marquez2012arabidopsis]. It is worth knowing what produced it. Total RNA
from Col-0 flowers and ten-day-old seedlings was mixed in equal parts,
normalised to flatten the abundance distribution, and read as roughly 116
million paired 75-base reads [@marquez2012arabidopsis]. Change the counting
rule on that one dataset and the figure moves ten points. Splicing scored from
overlapping introns, a rule blind to retained introns, gives about 52 per cent
of the same genes in the same sample. Part of that gap is a filtering step
rather than a change of definition, since only 91 per cent of splice junctions
survived the quality filter those authors applied [@marquez2012arabidopsis].

Published plant figures climbed from about one per cent to over thirty across
six estimates between 2003 and 2006. The authors who tabulated that climb
attribute it to growing transcript coverage rather than to any revision of the
biology [@marquez2012arabidopsis]. A looser figure of 60 to 70 per cent of
intron-containing genes also circulates, with no species, tissue, condition or
depth attached, sourced to a review rather than to a measurement
[@betz2024mycorrhizal]. The contrast most often quoted sets roughly 70 per cent
of multi-exon plant genes against over 95 per cent in animals. It reaches
readers as one introductory sentence backed by three references jointly, with no
indication of which reference carries which number
[@reyes2026arabidopsisproteome]. No primary for that 70 per cent is in this
book's corpus; the one candidate, a plant intron-splicing-efficiency database,
could not be retrieved.

Mass spectrometry has begun to put plant isoforms on the protein side of the
ledger. A search of Arabidopsis proteomes against the Araport11 gene models
yielded 471,196 peptides from 22,479 proteins. Of those, 32,110 were specific to
a single isoform, and they resolved into 2,442 distinct splicing events, 879 of
them retained introns [@reyes2026arabidopsisproteome]. The scale is an
aggregation rather than one experiment, pooling over 900 mass spectrometry
datasets, 720 of them taken from public repositories
[@reyes2026arabidopsisproteome].

A moss genome's released annotation took alternative splicing in at version 1.6,
which those authors state was the first of their releases to carry it
[@zimmer2013physcomitrella]. Of the loci annotated in that release, 3,500 carry
it, 10.8 per cent [@zimmer2013physcomitrella]. Coding sequence is altered at
1,775 loci, 51 per cent of the alternatively spliced transcripts and 5.5 per
cent of all genes, yielding 2,380 distinct proteins [@zimmer2013physcomitrella].
Earlier full-length cDNA work had suggested most Arabidopsis events fall
outside coding regions, in the 5' untranslated region
[@zimmer2013physcomitrella]. In the moss, those authors conclude, coding and
untranslated regions seem to be affected to a similar degree
[@zimmer2013physcomitrella].

### Flowering time and the problem of dose {#sec-flm-dose}

Flowering in Arabidopsis is set partly by how two genes are spliced, and FLM is
the better known of them. Its transcripts were cloned and sequenced at three
growth temperatures. The share of non-canonical isoforms, which mostly carry
premature stop codons, rose from 30 per cent at 16 degrees to over 50 per cent
at 27 degrees [@capovilla2017flm]. Two isoforms dominate, FLM-beta and
FLM-delta, and what the warm one does has been argued over for more than a
decade.

The original account was antagonism between the two. Both isoforms were reported
to compete for the same partner, SHORT VEGETATIVE PHASE. The beta-containing
complex forms mainly in the cold and holds flowering back
[@flm2013antagonisticvariants]. The complex formed with FLM-delta was described
as unable to bind DNA, and as acting dominant-negatively to promote flowering as
temperature rises [@flm2013antagonisticvariants]. A second report the same year
described the system by abundance instead, attributing the repression of
flowering to the accumulation of FLM-beta as temperature falls
[@flm2013madsboxrepressors]. The same authors found that *svp* and *flm* mutants
each lose temperature responsiveness over different temperature ranges
[@flm2013madsboxrepressors]. That places the two genes at different points of
the scale rather than in one switch.

Then the dominant-negative model lost its necessity. A later report proposed
that warmth does not create an inhibitor at all but destroys the repressor. High
temperature shifts FLM splicing toward transcripts cleared by nonsense-mediated
decay, so the functional isoform simply runs out [@flm2016asnmd]. Those authors
identified individual temperature-sensitive splice sites in the gene. They
concluded that the rise in decay-targeted transcripts accounts for most of the
temperature effect, rather than any change in the ratio of two coding forms
[@flm2016asnmd]. The mechanism of unproductive splicing is described in
@sec-as-nmd.

The experiment that ought to settle it instead split in two. CRISPR deletion
of FLM exon 2 at the endogenous locus leaves the plant making FLM-delta and no
FLM-beta. Those plants flowered earlier than wild type, but never earlier than
a complete FLM null, which is not the ordering a dominant-negative isoform
would produce [@capovilla2017flm]. The same paper drove the FLM-delta reading
frame from a constitutive promoter in a null background. Those plants did
flower significantly earlier than controls at 16 degrees, which the authors
read as confirming the dominant-negative model once the isoform is present at
high dose [@capovilla2017flm]. Both results come from the same laboratory and
the same paper. The honest summary is that FLM-delta can act as an inhibitor
at a dose the endogenous gene is not shown to reach.

Two further lines of evidence sit on either side. One argues against a ratio
at all. Across three independent experiments comparing flowering time against
isoform levels, FLM-beta abundance tracked flowering far better than FLM-delta
did, most sharply at 15 degrees. Those authors concluded that the level of
FLM-beta alone sets flowering time [@lutz2015flmnatural]. The other gives
FLM-delta work other than DNA binding. It accelerated degradation of the SVP
protein at high temperature, apparently through ubiquitination, faster than
FLM-beta did [@flm2022svpstability]. The two isoforms also meet their shared
partner in different compartments. FLM-beta carries SVP into the nucleus in
the cold, while SVP met FLM-delta mainly in the cytoplasm when warm
[@flm2022svpstability].

### Natural alleles that move the same ratio {#sec-flm-alleles}

Wild accessions supply the perturbations a laboratory would struggle to design.
Early flowering in the Killean-0 accession traces to a 5.7 kb retroelement in
the first intron of FLM. Engineering that insertion out of the Kil-0 allele
restored late flowering, and engineering the same element into the Columbia
allele reproduced both the drop in FLM expression and the change in its splicing
[@lutz2015flmnatural]. The insertion does not change how often transcription
starts. Pre-mRNA upstream of it was unchanged while pre-mRNA downstream fell,
and the locus instead made polyadenylated intron-1 transcripts carrying a
premature stop, which cycloheximide stabilised [@lutz2015flmnatural]. So the
full-length message is lost to premature termination, aberrant splicing and
decay rather than to a quieter promoter.

A panel of unrelated insertions of similar size placed in the same intron
reproduced the effect, and those landing further along it cut FLM-delta
particularly hard. All four lines scored for flowering flowered earlier than
their wild type, whatever their FLM-delta level [@lutz2015flmnatural]. That is
the ratio model's hardest result to accommodate.

One base is enough in another accession. In Can-0, from the Canary Islands, a
single substitution in FLM intron 2 creates a new splice acceptor that
outcompetes the native one, adding 17 nucleotides and a premature stop to almost
every transcript. Putting that one substitution into an otherwise Columbia FLM
construct destroyed its ability to rescue the *flm-3* mutant
[@hanemian2020flmpleiotropy].

### MAF2 acquired the same trick separately {#sec-maf2}

MAF2 acquired temperature-dependent splicing independently of FLM. At low
temperature its abundant variant encodes a protein that partners SVP to
repress flowering. Warming shifts the balance toward an intron-retaining variant
carrying a premature stop, whose product can neither bind SVP nor repress
[@airoldi2015maf2]. Yeast two-hybrid tests separated the isoforms by partner
binding. Three of four bound full-length SVP, while the warm-abundant variant,
missing part of its K domain, showed no detectable interaction
[@airoldi2015maf2]. Knocking out MAF2 and FLM together gave a far more severe
early-flowering phenotype at 16 degrees than either alone [@airoldi2015maf2]. Two
genes of one clade that separately acquired thermosensory splicing therefore act
by separate and additive routes.

One detail of that case corrects an assumption worth naming. The warm variant
carries a premature stop codon, which invites the conclusion that warmth works
by decay. That variant's level did not rise in *upf1*, *upf3* or *smg7* mutants, so it is
not a decay substrate at all [@airoldi2015maf2]. Warming works here by
subtracting the active isoform rather than by destroying anything. A rare third variant behaved
like the model's FLM-delta when overexpressed, promoting flowering rather than
delaying it, and the same paper found it barely expressed at any temperature
[@airoldi2015maf2]. The dose objection to the FLM case thus reappears in a
second gene.

Overexpressing the cold-abundant MAF2 variant in Columbia delayed flowering,
and the delay disappeared in an svp background, so on that evidence the
isoform represses flowering only while it has SVP to work with
[@airoldi2015maf2]. An earlier study reached the opposite conclusion from the
same kind of experiment. Overexpressing the genomic clone delayed flowering,
but no individual splice variant did, and the cold-abundant variant instead
made plants flower pronouncedly early in two backgrounds
[@rosloski2012maf2variants]. Those authors repeated the test in an accession
null for FLC and MAF2 expression. The genomic clone still delayed flowering
while the cold-abundant variant alone did not under long days, although under
short days it gave the same spread of flowering times as the clone
[@rosloski2012maf2variants].
Photoperiod does not reconcile the two studies, since both scored long days
[@airoldi2015maf2; @rosloski2012maf2variants]. What differs is genetic
background and transgene integrity [@airoldi2015maf2;
@rosloski2012maf2variants]. Neither difference resolves which of the two
results to take. The disagreement stands unresolved in the
literature.
