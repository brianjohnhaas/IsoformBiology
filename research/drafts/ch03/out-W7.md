### Supplying one isoform and watching a whole plant {#sec-one-isoform}

Three plant cases use a tighter design than the intron deletions above. Each
supplies one isoform and then scores a whole plant. Two of the three supply it
from the gene's own promoter, which is what the resistance-gene experiments
above mostly do not do, and the exception is noted below.

The first is a brake on immune signalling. Losing the RNA-binding protein IRR
raised the share of the intron-retaining *CPK28* transcript sixfold relative
to total *CPK28* [@dressano2020irr]. Infection raised that same share in
wild-type plants, so the shift is part of the normal response. The two
transcripts were then put back separately from the same promoter, in work
reported as a preprint. The normally spliced form restored ordinary bacterial
growth in the mutant, and the intron-retaining form left the plants as
over-resistant as the mutant itself [@dressano2020irr]. The retained intron
removes the part of the kinase that senses calcium, which is why the short
protein functions poorly as a negative regulator rather than not at all
[@dressano2020irr].

The second divides the jobs of a splicing factor between its own two isoforms.
In an Arabidopsis mutant lacking both SR45 isoforms, the first restored normal
flower petals but not root growth, and the second restored root growth but not
petal shape [@sr452009distinctisoforms]. Both isoforms in that experiment were
supplied as overexpressed fluorescent-protein fusions rather than at native
level, which is the exception to the design described above
[@sr452009distinctisoforms]. What distinguishes them is a phosphorylation site
inside the alternatively spliced segment. Mutating serine-219 on its own left
the complementation pattern unchanged [@sr452009distinctisoforms]. Mutating it
together with the adjacent threonine-218 made the first isoform behave like
the second, complementing root growth and not petal shape
[@sr452009distinctisoforms]. Defence separates the two isoforms as well.
Plants lacking SR45 mount an exaggerated immune response. Lines expressing
only the first isoform brought the exaggerated response back to wild type
against three *Pseudomonas* strains and an oomycete, while lines expressing
only the second did not [@bui2025sr45immunity]. One of that regulator's
targets is a receptor gene whose own isoform ratio reverses. Retention of the
first intron of *CBRLK1* removes its kinase domain, and the kinase-less form
dominates in the SR45 null. Overexpressing it in wild-type plants produced
resistance partway to the null, while the full-length form did nothing
[@bui2025sr45immunity]. A second target runs the other way, and shows how much
of this remains inference. *SRF1*'s full-length form is the one that rises in
the null, and overexpressing it again gave immunity partway to the null. The
truncated form could not be tested at all, because it was too scarce to clone
[@bui2025sr45immunity].

The third is a hormone repressor that escapes destruction. JAZ10.4 lacks the
Jas domain through which the jasmonate receptor marks these repressors for
degradation, is accordingly resistant to hormone-induced destruction, and
makes plants strongly insensitive to jasmonate when overexpressed
[@jaz102009tifymotif]. It also works at its own gene's expression level.
Expressed from the native *JAZ10* promoter it rescued the
hormone-hypersensitive phenotype of a *jaz10* mutant, and jasmonate treatment
made the variant protein accumulate quickly [@jaz102013negativefeedback]. The
variant keeps a route to its targets after losing the canonical one. A cryptic
MYC2-binding site at its N-terminal end, and a ZIM motif acting as a
transferable repressor domain, recruit the corepressor NINJA
[@jaz102013negativefeedback]. Strongly expressing a *JAZ10* genomic clone that
still contains the intron was enough to repress jasmonate responses, so the
plant's own splicing machinery makes enough of the repressive form from an
unmodified gene [@jaz2010dominantrepressors].

One result in the same body of work keeps the family honest. Across the
Arabidopsis JAZ family, variants retaining a conserved intron that splits the
receptor-binding motif bind the receptor less well, and when the cDNAs were
overexpressed only some of them repressed signalling
[@jaz2010dominantrepressors]. Not every truncated splice variant does
something, on the evidence of the people best placed to claim otherwise.


Those viable plants sit against an earlier report. This paper cites that work as finding overexpression of the same full-length product lethal to seedlings, and states the discrepancy without resolving it. The earlier result enters only as this paper describes it [@bui2025sr45immunity].

### An ABA phosphatase that works both ways {#sec-hab1}

Abscisic acid signalling has the clearest opposing-isoform pair in plants.
HAB1.1 and HAB1.2 are products of alternative splicing of one phosphatase
gene. They were reported to play opposing roles in ABA-controlled seed
germination and in the growth arrest that follows it, with the second made
mainly when ABA is present [@hab12015antagonisticvariants]. The mechanism is a
separation of binding from catalysis. HAB1.2 still interacts with the kinase
OST1 that the normal phosphatase switches off, and cannot inhibit that
kinase's activity, which turns a negative regulator of ABA signalling into a
positive one [@hab12015antagonisticvariants].

Three unrelated lesions then converge on the same splice choice, which is the
strongest argument that the choice is load-bearing. Arabidopsis mutants lacking
the spliceosomal Sm core protein SmEb are hypersensitive to ABA and make less
HAB1.1 and more HAB1.2; overexpressing HAB1.1 rescued them and overexpressing
HAB1.2 did not [@hong2021smeb]. Mutants lacking three SR-protein kinases of the
SRPKII family are hypersensitive during seedling establishment, those kinases
normally favour HAB1.1, and overexpressing HAB1.1 restored ordinary sensitivity
[@hab12026srpkii]. A forward-genetic screen for over-sensitivity to ABA landed
on the RNA-binding protein RBM25, whose mutants mis-splice *HAB1* badly, and
supplying a *HAB1* copy built from wild-type messages partly undid the phenotype
[@rbm252015pwirrm]. The kinases act through a named intermediate, since they
phosphorylate the SR-like protein SR45 and that phosphorylation is what shifts
*HAB1* splicing [@hab12026srpkii].

### Splice alleles a breeding programme would take {#sec-crops}

Three crop loci show the effect sizes involved, and they are not large.
Bread wheat's G-protein gamma subunit gene TaGS3 makes five splice variants,
and two pull in opposite directions: overexpressing TaGS3.1 cut grain weight
by 5.89 per cent and length by 5.04 per cent, while overexpressing TaGS3.5
raised them by 5.70 and 4.30 per cent [@ren2021tags3]. A second wheat locus
makes the same point without a transgene, at two ploidies, and with an
allele that was induced in a mutagenised population rather than found in a
wild accession. A G-to-A change at the splice acceptor of TaGW2-A1 exon 5
mis-splices the transcript. Backcrossed tetraploid and hexaploid lines
carrying it gained 6.6 per cent in grain weight, 2.8 per cent in width and
2.1 per cent in length across thirteen experiments [@simmonds2016tagw2]. One
broken splice site can make two products, which is worth remembering before
treating such an allele as a knockout. Nine of twelve sequenced cDNA clones
used an acceptor four bases downstream, giving a frameshift and a
134-residue truncated protein. Three used one nine bases downstream, giving
a nearly normal protein missing three conserved residues
[@simmonds2016tagw2].

The oldest of these traits is rice grain quality, and it rests on a single
letter at a splice site. The two common Waxy alleles differ by a GT against a
TT at the donor site of intron 1, and that difference changes how efficiently
the intron is spliced. The two alleles separate rice into the
intermediate-to-high and the low-to-intermediate amylose classes
[@liu2022waxyintron]. Cutting the intron out moved the trait. CRISPR deletion
of the first intron raised grain amylose from 13 per cent to about 24 per cent
in two lines carrying the poorly spliced allele. It did nothing measurable in
lines carrying the efficiently spliced one [@liu2022waxyintron]. That second
half is the control which makes the splicing interpretation stick. A rice
splicing regulator has since been traced to the same target. A mutation in a
C2H2 zinc-finger gene lowered grain amylose by specifically reducing the
splicing efficiency of intron 1 in the Waxy-b allele [@sakaguchi2025lowac2].
Crossing that mutant to the efficiently spliced Waxy-a allele left the
allele's splicing normal, while the Waxy-b first intron was still affected
[@sakaguchi2025lowac2]. The regulator acts on one allele of one gene rather
than on splicing in general.

Two further cases sit at the level of flowering rather than grain. In the
temperate grass *Brachypodium distachyon* the florigen gene FT2 makes a
second, shorter isoform, and overexpressing just that isoform delayed bolting
by six to twelve days [@qin2017ft2splicing]. The reciprocal test went the
other way. Knocking down only the short isoform, with an artificial microRNA
aimed at its isoform-specific sequence, advanced heading by about eight days
[@qin2017ft2splicing]. The matching reagent against the full-length isoform
delayed heading severely [@qin2017ft2splicing]. The short isoform also has the
properties a competitive repressor needs. Across yeast two-hybrid,
split-fluorophore and co-immunoprecipitation assays it bound neither the bZIP
partner nor any 14-3-3 protein that the full-length protein binds
[@qin2017ft2splicing]. It still heterodimerised with the full-length protein
and with the second florigen [@qin2017ft2splicing]. Tomato's master ripening
transcription factor supplies a third, more weakly. Its two spliced forms are
not equivalent as activators, and only the first induced a reporter gene in a
yeast assay [@slugina2021rinisoforms]. Whether a plant can make that form
depends on whether its RIN locus carries the relevant 3' splice site, which
several wild green-fruited species lack [@slugina2021rinisoforms].

An oilseed *Brassica rapa* line carries an allele that skips vernalisation
altogether, although its splicing consequence is inferred rather than shown. A
56 bp deletion at the fourth exon-intron boundary of BrFLC2 introduces a
premature stop and truncates the protein by 68 residues [@kim2022brflc2]. No
altered splice product was observed directly, so this is a transcript-level
allele rather than a demonstrated splicing change. Blocking
translation-dependent decay with cycloheximide restored the transcript, which
places the loss of the repressor in nonsense-mediated decay rather than in
reduced transcription [@kim2022brflc2]. Both of those results were read from
the preprint rather than from the published version.
