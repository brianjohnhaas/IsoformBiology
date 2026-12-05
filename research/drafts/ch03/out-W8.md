### Budding yeast is a poor guide to splicing {#sec-budding-yeast}

Splicing is required in only about 4 per cent of *Saccharomyces cerevisiae*
protein-coding genes, and the genes that carry an intron are structurally
plain, typically two exons and one intron [@schreiber2015yeast]. The organism
that taught most biologists what splicing is makes a poor guide to what
splicing does. Within that small intron set, alternative splice site use is
not rare. A reanalysis found that most trustworthy junctions were already
annotated. Of the 170 that were not, 71 were alternative splice sites at known
introns and 99 were introns nobody had annotated [@schreiber2015yeast]. The
denominator is worth stating: those 170 sit inside 447 predicted introns that
survived the study's own filters, out of 5,093 candidate junctions, rather
than inside a count of the introns in the genome [@schreiber2015yeast].

Some of that simplicity was acquired rather than ancestral. The widely
conserved alternatively spliced gene SKI7/HBS1 was replaced in *Saccharomyces*
by a pair of duplicated, intronless genes during whole-genome doubling, which
converted one isoform choice into two separate loci [@hurtig2020budding]. A
relative that kept the single gene shows what was lost. In *Lachancea
kluyveri* one SKI7/HBS1 gene produces two isoforms, and expressed in budding
yeast, one repairs an *hbs1* mutant but not a *ski7* mutant while the other
does the reverse [@marshall2013subfunctionalization]. Gene duplication and
alternative splicing reach the same destination.

### A yeast that keeps introns it almost never uses {#sec-yeast-introns}

If so few yeast genes need splicing, the introns that remain need an
explanation. Two 2019 papers gave one, and both looked past the protein. When
every known intron was deleted one at a time, most of the resulting strains
grew worse than wild type once nutrients ran out
[@introns2019starvationmediators]. The effect survived blocking translation of
the gene the intron sat in, so the mechanism proposed is indirect
[@introns2019starvationmediators]. Introns help cells survive starvation by
deepening the shutdown of ribosomal protein genes downstream of the two
nutrient-sensing pathways [@introns2019starvationmediators]. That makes an
intron a lever on the splicing machinery's workload rather than a coding
element.

The companion paper gave the excised intron itself a job. The two 2019 papers came from different groups and appeared
back to back in one issue of the same journal. Thirty-four
introns that are rapidly degraded during log-phase growth instead accumulate as
linear RNA when the growth-signalling kinase is inhibited. Deleting them hurts
cells in saturated culture and makes them grow abnormally fast under chronic
rapamycin. Putting a native or an engineered stable intron back suppresses that
[@introns2019excisedlinear]. What marks out the introns that survive excision
is structural rather than a sequence motif. They keep an unusually short
distance between the branch point and the 3' splice site. That short distance
is both necessary and sufficient for persistence [@introns2019excisedlinear].

Six years later the group behind the first paper moved the explanation to the
spliceosome's own composition. U1 rises relative to the rest, binds a
particular set of introns more tightly, and splices them better
[@parenteau2025spliceswitch]. Only the introns spliced better under starvation
are the ones cells need to survive it [@parenteau2025spliceswitch]. That is a
narrower claim than "most introns", and it comes from the group with most to
lose by narrowing it. Nutrient depletion raises splicing of one set of introns
and lowers it for another. The shift is therefore not an across-the-board
improvement in splicing [@parenteau2025spliceswitch].

### Two loci where the choice has a consequence {#sec-two-loci}

How thin the ground was can be stated exactly. As of 2013, PTC7 was the only
budding yeast gene known to make two functional messages by splicing. For the
gene now called HEH1, only the longer isoform had been shown to do anything
[@marshall2013subfunctionalization]. At PTC7, retaining or removing a single
intron sends the same phosphatase to two places, because the retained intron
encodes a membrane-spanning helix. The spliced message makes a mitochondrial
protein, and the intron-retained message makes one that sits in the nuclear
envelope [@marshall2013subfunctionalization]. The functional evidence behind
that clean localisation story is weak, and the same authors say so. Removing
either PTC7 isoform produces no phenotype a laboratory can easily see
[@marshall2013subfunctionalization].

HEH1 has since been worked out in more detail, and it is the better case.
Yeast chooses between two 5' splice sites four nucleotides apart, and the
choice changes the protein's far end [@banyal2025heh1]. The two products share
a front end and diverge at the back [@banyal2025heh1]. They also sit in the
inner nuclear membrane in different orientations, which was measured in a 2008
study of the same gene under its other name [@grund2008src1]. That choice is
also made unusually late. A sixteen-nucleotide stretch spanning both candidate
sites is read out by two of the spliceosome's own RNAs, during the transition
between assembly intermediates [@banyal2025heh1]. The decision is taken inside
the spliceosome rather than by a dedicated regulatory protein. The short
isoform also has a job, visible once a second pathway is broken. In cells
lacking an ESCRT-III component, removing the short isoform as well causes
severe growth defects and a build-up of improperly assembled nuclear pores, in
a result read here as a preprint [@capella2020heh1]. Removing the splicing
factor that makes that isoform does the same [@capella2020heh1]. Only the long
isoform carries the domain that recruits the membrane-scission machinery, and
the short isoform keeps that recruitment in check [@capella2020heh1].

### The spliceosome is in short supply at meiosis {#sec-meiosis}

What regulated splicing budding yeast retains is concentrated in meiosis. The
activator Mer1 is required to splice four meiosis-specific pre-mRNAs, MER2,
MER3, AMA1 and SPO22, whose introns are otherwise poor spliceosome substrates
[@venkataramanan2017meiotic]. Why those genes are the ones that benefit is a
question about supply. Their branch points and 5' splice sites are less well
conserved than the yeast average, so they get spliced only when the machinery is
not busy elsewhere [@venkataramanan2017meiotic].

That competition for the machinery is measurable. The spliceosome is in short
supply, so the cell's global splicing efficiency rises when the ribosomal
protein genes that consume most of it are switched off, and falls again when
they return [@premrna2013splicingcompetition]. That claim rests on a genetic
test rather than a correlation. Turning down the single transcription factor
driving the ribosomal protein genes rescued two separate spliceosome mutants.
It restored genome-wide splicing efficiency in one of them
[@premrna2013splicingcompetition]. Chromatin state feeds into the same circuit
from another direction. Deleting the remodelling ATPase Snf2 improved splicing
for most budding yeast introns, with the biggest gains at introns having
non-consensus signals [@venkataramanan2017meiotic]. Losing Snf2 shuts down the
ribosomal protein genes and frees the spliceosome
[@venkataramanan2017meiotic]. The same protein carries an opposite sign
earlier in the programme, since before it is turned down during sporulation it
is required for expression of MER1 itself [@venkataramanan2017meiotic].

Fission yeast runs comparable logic with the sign reversed, and the mechanism
there has been relocated rather than confirmed. The RNA-binding protein Mmi1
binds primary transcripts of thirty or more meiotic genes in vegetative cells.
It inhibits splicing of the introns lying near its binding sites while sparing
distant ones, and routes the transcript to hyperadenylation-dependent decay
[@chen2011mmi1]. At least 29 target genes are therefore transcribed
constitutively and expressed only in meiosis [@chen2011mmi1]. A second group
then found Mmi1 holding meiotic messages in nuclear foci, keeping them away
from the translation machinery. Its self-association through a partner protein
was required for the foci. The same was true for the degradation, the nuclear
retention and the block on protein output [@shichino2018mmi1foci]. On that
account the splicing inhibition is not the primary mechanism, so the earlier
reading should be attributed rather than adopted. One named locus does show
the splicing step being withheld. The meiotic cyclin gene *crs1* is
transcribed continuously in growing cells, while its transcripts are destroyed
instead of spliced and polyadenylated. In a mutant lacking Mmi1 those same
vegetative transcripts do get spliced and polyadenylated
[@mcpheeters2009crs1]. Two authors carry over from the paper that proposed the
splicing account, so this is partly the same laboratory rather than
independent support for it.


### A fungal clock set by which start codon is used {#sec-frq}

The best functional isoform pair in the fungi belongs to a clock. In
*Neurospora crassa* the gene *frequency* is transcribed from two promoters
into at least six major mRNAs. The temperature sensitivity of one splicing
choice decides which initiation codon is used [@frq2005temperaturesplicing].
So the relative amounts of the two FREQUENCY proteins are set by splicing
rather than by transcription [@frq2005temperaturesplicing]. Strains engineered
to make only the long protein or only the short one both keep a running clock,
at different speeds: the long-only strain runs short and the short-only strain
runs long [@frq2007longshortisoforms].

That experiment also argues against the function the pair was assumed to
serve. Having both proteins is not what keeps the period stable across
temperatures, because each single-isoform strain is already
temperature-compensated [@frq2007longshortisoforms]. The ratio instead trims
period length to the ambient temperature [@frq2007longshortisoforms]. Calling
the pair a temperature-compensation device, as the obvious reading would, is
contradicted by that primary.

The two proteins are not interchangeable biochemically either. The long form
carries an extra 99 residues at its front end, and is the less stable of the
two, turning over faster [@chen2023frqisoforms]. The short form binds more of
the White Collar activator complex that FREQUENCY exists to repress
[@chen2023frqisoforms]. That front-end segment is not decorative either.
Internal deletions inside its last thirty residues leave the fungus arrhythmic
in a race-tube assay [@chen2023frqisoforms]. Deletions elsewhere in the same
segment only shift the period [@chen2023frqisoforms]. A requirement that
specific falls on sequence that only one of the two isoforms contains. A
preprint adds that the segment is intrinsically disordered, and that altering
one motif inside it disrupts timekeeping only at particular temperatures. The
two isoforms also pull down different sets of interacting proteins
[@pelham2026proteoform].
