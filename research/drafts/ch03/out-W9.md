### Intron richness buys no extra proteome {#sec-cryptococcus}

Across the kingdom the splicing rate is higher than yeast suggests. A
comparative study of 23 fungi with sampling-depth correction estimated that
6.4 per cent of annotated fungal genes are alternatively spliced on average,
with *Cryptococcus neoformans* reaching 18 per cent [@grutzmann2013fungal].
Basidiomycota averaged 8.6 per cent against 6.0 per cent for Ascomycota, a
difference those authors call not significant [@grutzmann2013fungal]. Within
that dataset the rate rises with structural complexity. It runs from 0.26 per
cent in the mostly single-celled Saccharomycotina and Taphrinomycotina,
through 2.3 per cent in Mucoromycotina and 7.2 per cent in the filamentous
Pezizomycotina, to 8.6 per cent in the fruiting-body-forming Basidiomycota
[@grutzmann2013fungal].

![Within one comparative study using one method, per-gene alternative splicing
rate tracks how multicellular the group is. Rates from different studies cannot
be placed on an axis like this one.](../figures/fungal-as-ladder.svg){#fig-fungal-ladder width=100%}

A mushroom-forming fungus from the group at the top of that ladder does use
splicing broadly, though the figure comes from a different study and a
different method, so it does not belong on the same axis. In *Schizophyllum
commune*, 2,285 of 12,988 expressed genes produced more than one transcript.
That yields 15,522 transcripts in all, about a fifth more transcripts than
genes [@gehrmann2016schizophyllum]. Most of the alternative transcripts would
change the protein. Some 69 per cent of the spliced genes gain or lose a
functional domain, or acquire a different predicted location
[@gehrmann2016schizophyllum]. Those consequences are computational predictions
rather than measurements, and that figure should be read as one.

The intron content of fungi spans about fortyfold, which makes "fungal" a poor
unit. The range runs from 2.4 per cent of genes carrying introns in *Candida
glabrata* to more than 99 per cent in *Cryptococcus neoformans*, with 14.5 per
cent in *Yarrowia lipolytica* in between
[@gonzalezhilarion2016cryptococcusir]. That span is a compilation drawn from
three other sources rather than one laboratory's measurement. Fission yeast is
the intermediate case the ladder needs. About 43 per cent of its genes carry
introns, often more than one, which is why it can be used to study splicing at
all [@montanes2022fissionyeast]. The compilation puts the same quantity at 47
per cent, and the chapter quotes the primary. It now has a direct figure as
well. Reading native RNA molecules end to end found 332 alternative isoforms
that change the coding sequence of 262 genes. Of those, 97 were present at
more than a fifth of the gene's output [@montanes2022fissionyeast]. The older
number for the same species is weaker than its circulation suggests. The
fungal survey's introduction places fission yeast in a nought-to-five per cent
band with budding yeast and two other species, and attributes the whole band
to one earlier comparative study [@grutzmann2013fungal].

*Cryptococcus* is intron-rich by any measure, carrying 40,946 introns, with
99.5 per cent of its expressed genes containing at least one
[@janbon2014cryptococcus]. The obvious inference from that is wrong.
Re-annotating the organism and comparing conditions confirmed that nearly
every expressed gene is alternatively spliced, and that environmental cues
regulate it. Those same authors conclude that alternative splicing is an
inefficient way to vary this organism's proteome
[@gonzalezhilarion2016cryptococcusir]. The senior author is on both papers, so
this is a laboratory revising its own emphasis rather than an outside
challenge. What the retained introns do instead is set expression level, by a
route that does not run through nonsense-mediated decay
[@gonzalezhilarion2016cryptococcusir]. Those authors read that as the
unspliced message being held in the nucleus rather than destroyed in the
cytoplasm [@gonzalezhilarion2016cryptococcusir]. The positional
evidence fits the same reading. More than 99 per cent of coding introns sit at
identical positions in the two varieties compared. Untranslated-region introns
are far less conserved, least of all at the 3' end
[@gonzalezhilarion2016cryptococcusir]. One gene has been followed through the
mechanism. It is transcribed equally at 30 and 37 degrees but spliced poorly
at the lower temperature, so its protein output is set by how much of its
intron is removed [@gonzalezhilarion2016cryptococcusir].

In budding yeast the YRA1 gene regulates itself through its intron rather
than through two proteins, using multiple elements inside it to hold the
unspliced message in a state that is both poorly translated and selectively
degraded [@dong2010yra1].

### Infection and symbiosis use a scalpel {#sec-fungal-pathogens}

Pathogens remodel their isoform repertoire as they invade. Transcriptome data
from the rice blast fungus *Magnaporthe oryzae* spanned vegetative growth and
five stages of rice infection. It yielded 4,270 novel mRNA isoforms from 2,413
genes, 18.1 per cent of the gene set [@jeon2022riceblast]. Two loci in that
fungus have been taken further. Its PTEN homologue is spliced two ways, and
the two products were separated and tested. The full gene restores every
defect of the deletion mutant [@wang2021mopten]. The intron-retained form only
partially restores spore and penetration-structure formation, and the spliced
form only partially restores growth inside the plant [@wang2021mopten]. Its
single phosphotransfer gene yields at least three transcripts whose levels
respond to different stresses, and the corresponding proteins enter the
nucleus under different stresses. Strains built to make only one of them are
each less virulent than wild type, in work reported as a preprint
[@buhring2024moypd1]. The same group had earlier made the transcript-level
case for that locus and detected one previously unknown protein isoform by
mass spectrometry, which is what justifies treating the later result as
isoform-specific [@buhring2021moypd1isoform].

Two human pathogens run the same arrangement at a stress-response gene, and
both show its limits. *Cryptococcus* handles unfolded proteins through a
transcription factor gene, HXL1, that is cut by the kinase Ire1 rather than
by the spliceosome (see @sec-not-the-spliceosome). Supplying the
already-spliced version of that gene repairs the growth defects of a cell
that has lost Ire1 [@cheon2011hxl1]. That puts the splicing event at the
functional step rather than the kinase. The repair is not total, and the same
paper says so: the spliced allele did not completely suppress the mutant's
sensitivity to high temperature, which the abstract's claim of complete
suppression does not convey [@cheon2011hxl1]. But the same allele test marks
the limit. Capsule synthesis is lost when Ire1 is deleted and not when its
target transcription factor is. Neither allele of the target restores
capsule, so one branch of the pathway runs without the splicing event
[@cheon2011hxl1]. Losing the kinase costs the fungus everything that matters.
Mice infected with the mutant were still healthy 42 days on, and mice given
wild type or the complemented strain fell ill between 18 and 23 days
[@cheon2011hxl1].

*Candida albicans* repeats the shape of that answer in a different species.
Its HAC1 message carries a 19-base-pair intron that Ire1 removes under
endoplasmic-reticulum stress, and no spliced message appears in cells whose
Ire1 is compromised. The Hac1-dependent target genes track the spliced message
rather than the total [@sircaik2021candidaire1]. The splicing event is
nevertheless not what drives the shape change that matters for infection. The
switch to filaments involves only limited HAC1 splicing compared with
proteotoxic stress. Deleting HAC1 impairs filamentation only partly, while
deleting the kinase above it abolishes filamentation almost entirely
[@stackcouture2026ire1morphogenesis]. In the same organism the amount of
intron retention rises when the yeast switches to its filamentous form, and
crippling the spliceosome pushes retention higher and blocks the switch
altogether [@lash2024candidaspliceosome]. That last perturbation is a
core-subunit deletion, so it implicates splicing in general rather than any
isoform.

Comparing pathogens tells against the idea of a conserved splicing programme,
in work sharing a senior author with the comparative survey this section
opened with. Across seven human fungal pathogens under host-like and stress
conditions, not one of the genes with a condition-dependent isoform shift had
a counterpart doing the same thing in every other species examined
[@sieber2018pathogens]. Isoform shifts and expression changes also pick out
largely different genes, overlapping for only about a seventh of them
[@sieber2018pathogens]. That is the argument for splicing as a separate
control layer rather than a by-product of transcription.

Some fungi operate the host's splicing machinery instead of their own.
Arbuscular mycorrhizal fungi reach into their host to establish symbiosis. The
Glomeromycotina-specific SP7-like effector family collects in nuclear
condensates, and binds the plant splicing factor SR45 together with the core
spliceosome proteins U1-70K and U2AF35 [@betz2024mycorrhizal]. The grip on
that factor is narrow and has been mapped. The carboxy-terminal
arginine-serine domain of SR45 is both required and on its own sufficient for
the effector to bind it, while the RNA-binding motif and the other
arginine-serine domain are dispensable [@betz2024mycorrhizal]. The effect on
the host is narrower still, and this is the number worth keeping. Expressing
one of these effectors in potato left root gene expression broadly changed
while shifting the splicing of only 96 genes out of the 7,161 the crop is
predicted to splice alternatively [@betz2024mycorrhizal]. Selectivity, rather
than reach, is what that experiment demonstrates.
