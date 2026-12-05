# Independent outline — chapter 3, isoform biology outside animals

Written **before** reading `chapters/03-plants-fungi-other.qmd` or
`research/03-plants-fungi-other.yml`. Also written before reading
`research/ALLOCATION.md`, `research/AGENT-BRIEFS.md`, `research/drafts/`,
`_book/`, `references.bib`, chapters 1 and 2 or their yml, and before any
repo-wide grep. Corpus support was checked with `paperclip search` only; search
transcripts are in the session scratch directory
`/tmp/claude-4108/-home-unix-bhaas-projects-GITHUB-MDL-IsoformBiology/4f6be56d-8db6-4eb1-8900-d1eca34f3bc6/scratchpad/ch03cov/`
as `s01_*.txt` … `s31_*.txt`.

Tags: **[corpus]** = a corpus document was located and its matched passage read
in the search result; **[corpus?]** = plausibly held but the specific source for
the specific claim was not pinned down; **[recall]** = my own knowledge, no
corpus document located in this pass.

## Organising principle

The chapter is not a taxon tour. Animals plus one yeast is the evidence base for
almost every general statement in the isoform literature, and the non-animal
eukaryotes are the only place where the *definition* of an isoform can be tested
rather than assumed. So the chapter should be organised by **which assumption
about isoforms each lineage breaks**, and the taxa should enter as the evidence
for that break. A section earns its place if removing it leaves a general
statement in chapters 1, 2 and 9 false, or resting on a single organism.

Four assumptions are the spine:

1. An isoform is made by choosing exons (it is usually made by failing to remove
   an intron).
2. An isoform's 5′ end is the output of its own promoter (in several lineages it
   is not, and in one the promoter is not even gene-specific).
3. An isoform is a thing a locus makes (in some lineages the locus is assembled
   first, and in one it is assembled from DNA at two addresses).
4. More isoforms means more regulation (across the tree it tracks population
   size and annotation depth at least as well as it tracks biology).

---

## Part A — The cross-eukaryote frame (must come first, and must be quantitative)

### A1. Intron definition versus exon definition, and why plant/fungal/protist isoform catalogues look different
**Load-bearing:** this single structural fact explains the dominant finding of
the whole chapter. Short introns are recognised across the intron, and the
failure mode of that mechanism is intron retention; long introns are recognised
across the exon, and the failure mode is exon skipping. Without it, "plants
retain introns and animals skip exons" is a curiosity rather than a mechanism,
and a reader cannot tell whether a non-animal isoform catalogue is biology or
architecture. It also licenses the chapter to talk about intron *length*
distributions rather than taxon names.

- **[corpus]** McGuire, Pearson, Neafsey, Galagan, 42 eukaryotes, `PMC2397502`
  — explicitly states exon definition is most common in animals, intron
  definition dominates in fungi and protists, and nearly all species use both.
  This is the chapter's single most useful backbone source and it is 2008, so it
  needs a modern companion.
- **[corpus]** Grau-Bové, Ruiz-Trillo, Irimia, `PMC6142364` (Genome Biology
  2018) — exon-skipping-rich transcriptomes in animals driven by gene
  architecture; quantifies ES and IR across eukaryotes and places the rise of ES
  in bilaterians, not at the origin of multicellularity.
- **[corpus]** Fox-Walsh-style length threshold (~200–250 nt) is quoted inside
  `PMC2767349` and `PMC9225289`; the primary is **[corpus?]**.
- **[corpus]** Gnan et al. `PMC8997360` — *Paramecium*, mean intron 25 nt, states
  the ID/ED contrast directly.

### A2. The intron-rich ancestor, and loss as the dominant direction
**Load-bearing:** the chapter's whole "everything else" half is a story about
*loss*, and a reader who thinks introns accumulated with complexity will read
intron-poor protists as primitive rather than as derived. It also sets up why
*Giardia* and microsporidia are informative instead of merely odd.

- **[corpus]** Slamovits & Keeling, oxymonad *Streblomastix*, `PMC1501061` —
  high density of ancient introns in an excavate, explicitly contrasted with
  intron-poor *Giardia* and kinetoplastids, concluding the ancestor was
  intron-rich.
- **[corpus]** Vosseberg & Snel `PMC5709842`; Vosseberg et al. `PMC9887622`,
  `PMC9120149` — domestication of group II introns, LECA had both U2 and U12
  introns, and lineage-specific spliceosomal simplification.

### A3. Intron gain is not a slow trickle: introners
**Load-bearing:** the chapter needs a mechanism for how an intron-poor lineage
becomes intron-rich, otherwise intron number across the tree looks like a
one-way ratchet. Introners are also the clearest case in biology of a
transposable element manufacturing the substrate of alternative splicing, which
connects this chapter to the variants chapter.

- **[corpus]** Verhelst, Van de Peer, Rouzé, *Micromonas*, `PMC3879977` —
  massive intron invasion in a picoeukaryote, introner elements.
- **[corpus]** Huff, Zilberman, Roy `PMC5684705` — DNA transposons generate
  introns genome-wide, nucleosome-scale mechanism, in *Micromonas pusilla*.
- **[corpus]** Gozashti et al. `PMC9860276` — introners in ~5% of surveyed
  species, across diverse eukaryotes.
- **[corpus]** Roy et al. `bio_d77a2c5a6d32` — introner-like elements driving
  the highest intron-gain rates known, in dinoflagellates/*Symbiodinium*.
- **[corpus]** Mikina, Hałakuc, Milanowski `PMC11282704` — transposon-derived
  introns as a convergent genome-shaping force.
- **[corpus]** Simmons et al. `PMC4540971` — introner invasions as a
  population-genetic marker in *Micromonas*.

### A4. The minor spliceosome was lost repeatedly, and the loss is not coupled to intron loss
**Load-bearing:** the book will state somewhere that the spliceosome is
conserved. Across non-animals it is conserved in outline and repeatedly gutted
in detail, and which parts go missing predicts what kinds of isoform a lineage
can make. The decoupling result (ciliates lose introns but keep the machinery)
is the kind of counterexample the book should want.

- **[corpus]** Bartschat & Samuelsson `PMC2846911` — U12 introns lost
  independently on multiple occasions, correlated with loss of the minor snRNAs.
- **[corpus]** Olthof et al. `bio_34b0f3536c50` — intron taxonomy, minor
  spliceosome snRNA conservation survey.
- **[corpus]** Zhou et al. `PMC13685798` (MBE 2026) — heterotrich ciliates lose
  introns massively but retain the core spliceosome; loss of introns and loss of
  spliceosomal proteins are **not** necessarily coupled. Explicitly contrasted
  with the general trend.
- **[corpus]** Sales-Lee et al. `bio_14e52f266cc7` (Curr Biol 2021) —
  spliceosome complexity coupled to intron diversity; dozens of human
  orthologues kept in intron-rich fungi and lost in intron-poor yeasts; the lost
  proteins suppress cryptic splice sites.
- **[corpus]** Black et al. `PMC10158995` — 71 spliceosomal proteins across 40
  taxa, with the counts for *E. cuniculi* (24/71) and *Giardia* (17/71).

### A5. How much of the non-animal isoform catalogue is error, and what sets the error rate
**Load-bearing:** this is the chapter's theory, and without it the chapter is a
list. It is also the one place where a non-animal organism settled a question
for the whole tree: the *Paramecium* NMD knockdown experiment is what turned
"most alternative splicing is noise" from an opinion into a measurement. The
drift-barrier argument then predicts the cross-species pattern, which means the
chapter can say *why* a protist's AS rate differs from a mammal's rather than
just that it does.

- **[corpus]** Saudemont et al. `PMC5663052` — *Paramecium tetraurelia* with
  UPF1A/1B/2/3 knocked down versus human; fitness cost of mis-splicing, not gene
  regulation, as the main determinant of AS patterns. This paper is both the
  method and the result.
- **[corpus]** Bénitière, Necsulea, Duret `PMC10932544` — drift sets an upper
  limit on splicing accuracy; AS rate scales inversely with proxies for Ne. It
  is **metazoan-only**, which the chapter must say out loud rather than
  extrapolating.
- **[corpus]** Mi et al. `PMC13001929` — extends to 75 species and to ATI and
  APA as well as AS; again animals.
- **[corpus]** Li et al. `PMC12248287` — transcript-*error* rates measured
  across the tree of life (a different quantity from splicing error; the chapter
  must not conflate them).
- **[corpus]** Roy & Irimia `PMC2374719` — "Intron mis-splicing: no
  alternative?", the commentary that framed the Jaillon *Paramecium* result.
- **[corpus]** Jiang et al. `PMC12048591` / `bio_8f77076278f7` — the theory side.
- **[recall]** Jaillon et al. 2008 (*Paramecium*, 3n-intron deficit) is cited
  inside several of the above but I did not locate it; route not yet tried:
  `search -s abstracts`.

### A6. The cross-tree AS survey, and the annotation confound that eats it
**Load-bearing:** any sentence of the form "species X alternatively splices N%
of its genes" is, outside a handful of organisms, a statement about how much
RNA-seq went into the annotation. The chapter is about lineages whose
annotations are thin, so it cannot quote a cross-species AS number without this.
This is also where the chapter meets chapter 9's annotation records.

- **[corpus]** de la Fuente, Díaz-Villanueva, Arnau, Moya, `PMC12534046` (eLife
  2025, 1,494 species) and the preprint `bio_8af1a3d27e35` — alternative
  splicing across the tree of life, with an explicit methodological-bias section
  naming RNA-seq depth and tissue diversity.
- **[corpus]** Same group, `PMC12605758` — quantifying annotation-driven bias in
  AS from EGAP metadata across 670 eukaryotes; the fraction of CDSs with full
  experimental support predicts the apparent splicing level, and they propose a
  normalised metric. This is the gate the chapter should put in front of every
  cross-species AS percentage.
- **[corpus]** Kim, Magen, Ast `PMC1802581` — the original demonstration that
  EST coverage differences make cross-species AS comparison unreliable; old but
  it is the first statement of the problem.
- **[corpus]** Bachler et al. `PMC12220653` — chimeric mis-annotation remains
  pervasive in non-model eukaryotes, 605 confirmed cases across 30 genomes. A
  chimeric gene model manufactures fake isoforms.
- **[corpus]** Atienza Lopez & Conesa, `bio_521230f82050` — SQANTI-evidence,
  isoform-resolved annotation of *unannotated* genomes from long reads; the
  practical answer for lineages with no reference annotation.

### A7. Scope statement
**Load-bearing** and cheap: the chapter must say in one place whether organelle
transcripts, prokaryotes and viruses are in or out, because the group II intron
and editing material below sits exactly on that line. Declaring it costs two
sentences and prevents a reader from reading silence as a claim.

---

## Part B — Plants

### B1. Intron retention is the dominant mode, and the first question is whether those transcripts do anything
**Load-bearing:** this is the headline plant fact, and it is also the one most
often stated badly. "Plants retain introns" is compatible with the retained-
intron transcripts being degraded, detained in the nucleus, or translated, and
those are three different biologies. The chapter must separate the observation
from the fate.

- **[corpus]** Marquez, Brown, Simpson, Barta, Kalyna `PMC3371709` — 61% of
  multiexonic *Arabidopsis* genes alternatively spliced, eightfold increase in
  U12 introns, intron-retention ratio method, and the 1,289 "cryptic introns" of
  which 602 are in frame.
- **[corpus]** Martín, Márquez, Mantica, Duque, Irimia `bio_40542e4d7079`
  (Genome Biology 2021) — AS landscapes across *Arabidopsis* tissues and
  stresses **directly contrasted with animals**; the key finding is that
  *Arabidopsis* uses AS disproportionately for stress response rather than for
  tissue identity, which is the opposite emphasis from chapter 2's animals.
  This is the single best plant-versus-animal source in the corpus.
- **[corpus]** Zhang et al. `PMC4338112` — polyribosomal RNA-seq: RI/SI is 46.4%
  of AS events in total RNA and only 23.5% in polysomes. This is the fate
  measurement.
- **[corpus]** Reyes et al. `PMC13136898` (2026) — >32,000 isoform-specific
  peptides in *Arabidopsis*, 2,442 AS events, **91 translated retained
  introns**. A number the chapter can hang the "retained introns are mostly not
  protein" claim on, with the right denominator.
- **[corpus]** Zhou et al. `PMC11180117` — light controls **nuclear detainment**
  of intron-retained transcripts via COP1–spliceosome. The third fate, and it is
  regulated.
- **[corpus]** Barff et al. `PMC11953613` — AS across 11 *Arabidopsis* cell
  types, tied to cell identity; needed as the counterweight to B1's
  "stress not tissue" claim.
- **[corpus]** Chamala et al. `PMC4374538` — conserved AS events across nine
  angiosperms (70.4% in *Amborella*, 64.4% in grape); stops the chapter from
  being an *Arabidopsis* chapter.

### B2. Exitrons
**Load-bearing:** an exitron is an intron inside an annotated coding exon, with
no stop codon and a length that is a multiple of three, so retaining or
splicing it changes a protein rather than destroying it. It is the cleanest
demonstration in any organism that "exon" and "intron" are annotation
categories, not physical ones — which is a claim the book makes and should pay
for here. They were found in plants first and are conserved to human.

- **[corpus]** Marquez, Höpfler, Ayatollahi, Barta, Kalyna `PMC4484396` — the
  defining paper, plants and humans.
- **[corpus]** Staiger & Simpson `PMC4494720` — the 3n-length and
  intrinsically-disordered-region enrichment, stated compactly.
- **[corpus]** Shamnas v et al. `PMC10985678` — the GC-content and weak-splice-
  site features.
- Human-side downstream work exists (`PMC8424586` ScanExitron;
  `bio_490bd5ef6cc0` UBQLN2; `bio_6dc4c6c67936` TARDBP) and belongs to other
  chapters, but the chapter should note that the plant finding exported.

### B3. Temperature-set isoform ratios: the clearest thermometer in eukaryotic biology
**Load-bearing:** the book needs at least one case where an isoform *ratio*, not
an isoform's presence, is the functional output, and where the input is a
physical variable with a dose. *FLM* is that case, and it is in a plant. The
chapter should also carry the correction, because the original two-competing-
protein model was substantially revised.

- **[corpus]** Capovilla, Symeonidi, Wu, Schmid `PMC5853260` — CRISPR deletions
  of individual *FLM* exons; FLM-β and FLM-δ, mutually exclusive exons 2/3.
- **[corpus]** Melzer `PMC5853935` — the commentary that states plainly that the
  competing-protein-isoform model is "probably of much lesser relevance than
  originally thought". The chapter must not state the 2013 model as current.
- **[corpus]** Lutz et al. `PMC4619661` — natural variation in *FLM* intron 1.
- **[corpus]** Lee et al. `PMC7735993` — AtSF1 as the factor.
- **[corpus]** Verhage et al. `PMC5336241` — splicing-related genes are
  themselves alternatively spliced on a temperature shift; the autoregulatory
  loop that makes the thermometer work.
- **[corpus]** John, Olas, Mueller-Roeber `PMC8483784` — review; useful for the
  16/20/24 °C small-shift results but a review, so not a primary.
- **[corpus]** Neumann et al. `PMC7726792` — AS-coupled decay of SR proteins is
  temperature-dependent **and conserved between plants and animals**; this is
  the bridge claim.
- **[corpus]** Calixto, Simpson, Waugh, Brown `PMC5154542` — barley clock genes,
  cold; takes the claim out of *Arabidopsis*.

### B4. Light, the clock, and unproductive splicing as a regulatory layer
**Load-bearing:** plants are where unproductive splicing was shown to be a
*pathway*, not a leak, across a whole gene family under an environmental input.
If the book's position is that NMD-coupled isoforms are regulatory, plants are
the best evidence and the chapter has to carry it.

- **[corpus]** Filichkin & Mockler `PMC3403997` — unproductive AS and nonsense
  mRNAs are widespread among plant circadian clock genes, with a validated
  per-gene table.
- **[corpus]** Petrillo, Godoy Herz, Barta, Kalyna, Kornblihtt `PMC4615654` —
  light-regulated AS through chloroplast **retrograde** signalling, including in
  roots. The mechanism is not a photoreceptor reading light directly, which is
  the interesting part.
- **[corpus]** Dong et al. `bio_b14d11406c0b` — phyB induces intron retention in
  *PIF3* plus uORF translational inhibition.
- **[corpus]** Yan et al. `PMC8867171` (SMP2), and SFPS/RRC1 cited within —
  photoreceptor-interacting splicing factors.
- **[corpus]** Mateos et al. `bio_5464947f6c32` — PICLN, light and temperature.
- **[corpus]** Lareau & Brenner `PMC4379411` — autoregulation of splicing
  factors by AS+NMD is conserved across kingdoms yet evolutionarily flexible.
  This is the general claim; plants are one of its legs.
- **[corpus]** Belleville et al. `PMC11357089` — an autoregulatory poison exon in
  *Smndc1*/*SPF30* conserved mammals-to-*Arabidopsis*, with a growth phenotype.
  The strongest single "this isoform matters and it is ancient" result available.
- **[corpus]** Schöning et al. `PMC2602770` — AtGRP7/AtGRP8 interlocked AS–NMD
  feedback loop; a plant-native circuit.

### B5. The SR family is expanded in plants, and the expansion is plant-specific
**Load-bearing:** the chapter cannot claim plant splicing regulation is
different without saying what is different about the regulators. 19 SR proteins
in *Arabidopsis* and 23 in rice against ~12 in human, in plant-specific
subfamilies (RS, RS2Z, SCL), is the concrete answer, and it predicts the
autoregulatory loops in B4.

- **[corpus]** Richardson et al. `PMC3173450` — SR proteins across 27 eukaryotes,
  sub-family classification, flowering plants have more SR genes and a higher
  proportion alternatively spliced.
- **[corpus]** Kalyna, Lopato, Voronin, Barta `PMC1636356` — conserved,
  regulated AS events in plant SR proteins including atRSZ33 autoregulation and
  the rice homologue.
- **[corpus]** Olimpio et al. `PMC13552211` — states the 19/23 counts; 2026
  review, so a primary is wanted for the number.
- **[corpus]** Xu et al. `PMC3128105` — MOS14/Transportin-SR, i.e. an SR-import
  mutant with an immunity phenotype; links B5 to B7.
- **[corpus]** Agrofoglio et al. `bio_e2befa766d61` — LSM4 arginine methylation
  tuning stress AS; shows the regulators are themselves modified.
- **[corpus]** Kanno et al. `PMC5714452` (RBM25, PRP39a), `PMC5873924` (PRP18a) —
  forward-genetic screens for plant splicing factors, including an AU-AC
  (U12-type) readout. Plants are the only multicellular system where this screen
  was run at scale.

### B6. Alternative polyadenylation in plants, and the one case where a 3′ end choice does epigenetics
**Load-bearing:** two reasons. First, the plant poly(A) signal is **not**
AAUAAA-centred — it is a far-upstream element plus a near-upstream element —
so every tool and intuition imported from human 3′-end biology is wrong by
default. Second, *FLC*/COOLAIR is the only well-worked case anywhere in which
choosing between a proximal and a distal poly(A) site on an antisense transcript
sets a chromatin state and a seasonal phenotype. An isoform chapter that omits
it leaves "isoform choice is a post-transcriptional matter" unchallenged.

- **[corpus]** Hunt `PMC3355548` — RNA regulatory elements and polyadenylation in
  plants; FUE/NUE, intronic poly(A) site usage rising in cold-treated rice.
- **[corpus]** Zhang et al. `PMC4493284` — HLP1 binds the U-rich FUE and A-rich
  NUE, named as the plant equivalents of the yeast EE and PE; regulates
  flowering through APA.
- **[corpus]** Chakrabarti & Hunt `PMC4496715` — CPSF30 at the interface of APA
  and signalling in plants; the plant-specific CPSF30-L form.
- **[corpus]** Qian et al. `PMC13794405` — CPSF30-L binding, m6A-linked APA.
- **[corpus]** Duc, Sherstnev, Cole, Barton, Simpson `PMC3814327` — FPA controls
  intronic cleavage-site selection and **autoregulates** through a
  promoter-proximal intronic site in its own pre-mRNA; also chimeric RNAs from
  read-through.
- **[corpus]** Lyons et al. `PMC3793224` — FPA regulates *ERF4* APA and the
  flg22 defence response; a phenotype for a 3′-end choice.
- **[corpus]** Qi et al. `PMC6928127` and Yang, Cao, Ma `PMC8037041` — COOLAIR
  class I (proximal, inside *FLC* intron 6) versus class II (distal, in the
  *FLC* promoter), and the AS–APA coupling.
- **[corpus]** Mateo-Bonmatí et al. `PMC7616277` — a CPF-like phosphatase module
  linking termination to chromatin silencing, and a new medially polyadenylated
  COOLAIR class III.
- **[corpus]** Schon et al. `PMC8092400` — proximal *FLC* sense isoforms are
  >80% of poly(A) reads in preglobular embryos and undetectable by mature green.
  A developmental 3′-end switch with real numbers.
- **[corpus]** Lin et al. `PMC7605263` — HDA6 histone deacetylation affects
  poly(A) signal usage; chromatin to 3′ end.
- **[recall]** FCA autoregulation by APA in its own transcript, and the
  FCA–FY–FLC vernalisation route, are the classic frame. Cited inside the above
  but no primary located. Route not tried: `search -s abstracts "FCA
  autoregulation polyadenylation"`.
- **[corpus]** Zhao et al. `PMC4025486` — APA in ~68% of *Chlamydomonas* genes;
  belongs with D4 but shows the plant 3′-end story is not land-plant-specific.

### B7. Alternative splicing is required for plant immunity, and pathogens attack the spliceosome
**Load-bearing:** the chapter needs at least one place where an isoform is
*necessary* for a phenotype rather than correlated with it, and plant NLR genes
are the best-evidenced such case outside the animal nervous system. The
converse — pathogen effectors evolved to retarget host splicing — is the only
set of experiments in which a second organism tells us what host isoform ratios
are worth. Both halves belong here and the second half connects plants to fungi
and oomycetes inside one section.

- **[corpus]** Yang, Tang, Zhu `PMC4100160` — *RPS4*: six isoforms from intron 2
  and 3 retention plus a cryptic intron; deleting a single intron abolishes
  function even when the remaining intron still splices. That last clause is the
  claim worth the citation.
- **[corpus]** Brabham et al. `bio_80a691e571cb` — lists *RPS4*, tobacco *N*,
  *Medicago* RCT-1, rice RGA5, wheat TaYRG1 with primaries named; also the
  practical point that NLRs have many isoforms and most are uncharacterised.
- **[corpus]** Sánchez-Martín et al. `PMC7610370` — wheat *Pm4*: constitutive AS
  producing two **mutually exclusive exon** variants encoding chimeric proteins,
  both required. A crop trait, and an AS type plants supposedly rarely use.
- **[corpus]** Sun et al. `bio_24c54c1b717a` — potato *RB*: RB-IR in health,
  RB_CDS on *P. infestans* infection, with the effector IPI-O1 triggering the
  switch via a splicing factor. An isoform switch with a trigger and a
  phenotype.
- **[corpus]** Huang et al. `PMC5727057` — oomycete effector PsAvr3c binds
  soybean GmSKRPs and reprograms host splicing; 327 IR events, no exon skipping
  in the set.
- **[corpus]** Tang et al. `PMC9129083` — rust effector Pst_A23 binds a wheat
  pre-mRNA splice site **directly**.
- **[corpus]** Lu et al. `bio_1b127f1e6c3c` — PsFYVE1 targets host RZ-1A.
- **[corpus]** Li, Mao, Kou `PMC13516723` — tabulates effector/host-target pairs
  across oomycete, basidiomycete, bacterial and nematode pathogens. Useful as a
  map, is a 2026 review.
- **[corpus]** Kufel, Diachenko, Golisz `PMC9276941`; Motion et al. `PMC4513213`
  — reviews; the latter carries the ">90% of expressed genes alternatively
  spliced during *P. syringae* infection" figure, which is exactly the kind of
  number A6 says the chapter must handle sceptically.

### B8. Polyploidy, duplication, and the trade-off with isoform diversity
**Load-bearing:** plants have had repeated whole-genome duplications and animals
mostly have not, so plants are the natural experiment for whether a paralogue
and an isoform are substitutes. If they are, then "plants splice less than
animals" is a statement about history rather than about splicing, and that
reframes the chapter's comparative claims. Polyploid crops also break isoform
quantification mechanically, which chapter 9 needs.

- **[corpus]** Hurtig et al. `PMC7491326` (RNA 2020) — origin, conservation and
  loss of AS in Saccharomycotina: **loss of AS repeatedly follows gene
  duplication**, with WGD identified as a driver, and the authors are careful
  that neutral processes suffice. This is a fungal paper doing the plant
  argument, and it is the strongest version available.
- **[corpus]** Talavera et al. `PMC1808492` — the inverse correlation between AS
  and gene duplication, with the isoform-loss-after-duplication explanation.
- **[corpus]** Chen et al. `PMC3333175`; Lambert et al. `PMC4417111` — the
  vertebrate side (subfunctionalisation of splice forms), needed for contrast.
- **[corpus]** Guo et al. `PMC11821519` — barley pan-transcriptome, 20
  genotypes; transcript abundance variation driven by RNA processing **and gene
  copy number**.
- **[corpus]** Guo, Coulter, Waugh, Zhang `PMC9034525` / `bio_6d5399ea6c21` — a
  genotype-specific reference captures 8.69% more multi-isoform genes than a
  common one. The cleanest demonstration that in crops the reference choice
  changes the isoform answer.
- **[recall]** Wheat subgenome isoform assignment specifically (homoeologue
  collapse in hexaploid assemblies). Not located; likely held.

### B9. Plant reference transcriptomes, and why plants solved transcript quantification before the human field did
**Load-bearing:** AtRTD1→2→3 and BaRT1→2 are the best-documented case anywhere of
building a reference transcript set *for quantification accuracy* and then
validating it against an orthogonal assay (HR RT-PCR). The chapter should carry
it because chapter 9 is about catalogues and this is a catalogue with a
validation set, which human catalogues largely lack.

- **[corpus]** Zhang et al. `PMC4744958` (AtRTD1), `PMC5435985` (AtRTD2 and
  AtRTD2-QUASI), `bio_56c087936c23` (AtRTD3 + AtIso, 226 AS events from 71 genes
  against HR RT-PCR).
- **[corpus]** Rapazote-Flores et al. `PMC6907147` (BaRTv1.0 and the QUASI
  padding trick); Coulter et al. `bio_06d30fef6c16` (BaRTv2).
- **[corpus]** Srikakulam et al. `PMC9558114` — IndicaRTD for rice.
- **[corpus]** Nurmansyah, Furtado, Henry `PMC13794852` — wild rice Iso-Seq, and
  the explicit statement that plant reference annotations for non-model and wild
  species lean on ab initio prediction and short reads.
- **[corpus]** García-Campa, Valledor, Pascual `PMC9920879` — AtRTD2/AtRTD3 as
  proteomic search databases; two long-read platforms needed.
- **[corpus]** Misra et al. `PMC10152659` — cell-type-specific AS in the
  *Arabidopsis* germline; the single-cell side.

### B10. Organelles: group II introns that cannot splice themselves, trans-splicing across the genome, and editing that creates codons
**Load-bearing** if and only if A7 declares organelles in scope — and it should,
because plant organelles are where transcript identity is created by
mechanisms the nuclear story has no vocabulary for. A plastid *rps12* mRNA is
assembled from segments transcribed at different loci. A mitochondrial mRNA's
start and stop codons may not exist in the DNA. Both facts are fatal to a
definition of an isoform that presupposes one locus and a faithful transcript.

- **[corpus]** Small, Melonek, Bohne, Nickelsen, Schmitz-Linneweber `PMC10226603`
  — plant organellar RNA maturation; group II in plant organelles versus group I
  in *Chlamydomonas*; introns diverged from canonical structure so protein
  cofactors are required *in vivo*.
- **[corpus]** Lee, Leister, Kleine `PMC7913559` — states that in plant
  chloroplasts only *rps12-1* is trans-spliced, and defines the discontinuous
  group II intron mechanism.
- **[corpus]** Wang et al. `bio_5baf40836c0d` — ribosomal proteins rerouted into
  organellar splicing (uL18-like as *rps12* intron 1 splicing factors).
- **[corpus]** del Campo `PMC2758277` — CRS1/CAF1/CAF2/CRS2/PPR4/RNC1, each
  required for distinct overlapping subsets of the 17 maize plastid group II
  introns. The "one intron, one dedicated factor" architecture.
- **[corpus]** Wang et al. `PMC7900629` — PPR proteins in organellar RNA
  metabolism.
- **[corpus]** Mukhopadhyay & Hausner `PMC8393795` — organellar introns in fungi,
  algae and plants together; also the editing–splicing link via ISE2.
- **[corpus]** He et al. `PMC8466565` — *Nymphaea* organelle transcriptomes,
  splicing intermediates and editing sites in one dataset.
- **[corpus]** Grewe et al. `PMC2731911` — *Isoetes* mitochondrial
  tRNA-hyperediting and a trans-splicing group I intron; the extreme case.
- **[corpus]** Zumkeller, Polsakiewicz, Knoop `PMC10027690` — fern
  *Haplopteris*, trans-splicing group I rRNA intron, and editing efficiencies
  from 99.1% down to 1.0% with the authors calling the low ones collateral. A
  genuinely useful caveat: editing is partial, so an edited transcript is a
  population, not a state.
- **[corpus]** Liu et al. `PMC6054151` — rice WSL5, a PPR required for plastid
  splicing under cold; a phenotype.
- **[corpus]** Mohammed, Firoz, Ramadan `PMC9688838` — chloroplast editing
  review; notes the first discovery was in *Trypanosoma*, which is the hinge to
  Part C.

---

## Part C — Fungi

### C1. The organism that taught us splicing barely splices alternatively
**Load-bearing, and it should open Part C.** Essentially the entire mechanistic
spliceosome literature comes from *S. cerevisiae*, which has ~282 introns over
~5,410 genes, has lost the minor spliceosome, has no classical SR proteins, and
has almost no alternative splicing. Every time the book says "the spliceosome
does X", the evidence is from an organism that does not do the thing the book is
about. Naming that is one of the most valuable paragraphs the chapter can write.

- **[corpus]** Sales-Lee et al. `bio_14e52f266cc7` — gives the 282 introns /
  5,410 genes / 0.05 introns per gene figure against *C. neoformans* H99's 6,941
  genes and >40,000 introns, and shows which spliceosomal proteins the
  intron-poor yeasts lost.
- **[corpus]** Senn & Hoskins `PMC11585973` — mechanism and regulation of yeast
  splicing; the review that states regulation *does* exist and matters.
- **[corpus]** Borao, Ayté, Hümmer `PMC8624252` — E-complex comparison across
  *S. cerevisiae*, *S. pombe* and mammals, and the argument that degenerate
  splice sites plus a more complex spliceosome is what made regulated splicing
  possible.
- **[corpus]** Goebels et al. `PMC3744415` — states the range across
  hemiascomycetes: 2.4% intron-containing genes in *C. glabrata* to 14.5% in
  *Yarrowia lipolytica*. The chapter needs this spread, not one yeast.

### C2. Budding yeast does have cell-type-specific regulated splicing: the Mer1 regulon
**Load-bearing:** it is the counterexample to C1 that keeps C1 honest. Four
meiotic pre-mRNAs are held unspliced in vegetative cells and spliced when Mer1
appears, and expressing Mer1 vegetatively recapitulates it with numbers
(*MER2* 20% → 87%). This is developmental-stage-specific splicing in an
organism with almost no alternative splicing, which separates "regulated
splicing" from "alternative splicing" — a distinction the book needs and that
nothing in the animal literature forces.

- **[corpus]** Qiu, Schwer, Shuman `PMC3082912` (Nam8 determinants; the 20%→87%
  numbers) and `PMC3141232` (TMG caps, *SAE3*/*PCH2*).
- **[corpus]** Gautam & Beggs `PMC6380292` — names the four-gene regulon
  (*MER2*, *MER3*/*HFM1*, *SPO22*, *AMA1*) and the AUACCCUU enhancer.
- **[corpus]** Sandhu, Sinha, Montpetit `PMC7969001` — Npl3 as an essential part
  of the meiotic splicing network, with a meiotic-arrest phenotype.
- **[corpus]** Venkataramanan et al. `PMC5570110` — Swi/Snf chromatin remodelling
  redirecting spliceosomes to meiotic transcripts; couples chromatin to splice
  choice in the simplest system available.
- **[corpus]** Talkish et al. `PMC6726248` — protointrons: a "hungry
  spliceosome" reveals unannotated, inefficiently spliced introns (median ~1%
  efficiency against ~93% for standard introns). This is the fungal version of
  "most novel isoforms are noise", measured.
- **[corpus]** Tsang et al. `bio_8b8034d0e0b8` — a starvation-remodelled pre-mRNA
  structure controlling U1 recruitment; regulated splicing by RNA structure in
  yeast.

### C3. HAC1: an isoform made without the spliceosome
**Load-bearing, and it is the chapter's best single argument about what an
isoform is.** Ire1 cuts *HAC1* mRNA at two stem-loops that match no splice-site
consensus and tRNA ligase joins the exons, in the cytoplasm, and the product is
a different protein with a different C-terminus. Spliceosomal mutants do not
affect it. If "isoform" means "product of alternative pre-mRNA splicing by the
spliceosome", *HAC1* is not an isoform, which tells the reader the definition is
about the outcome, not the machine. It also generalises: the same logic covers
*XBP1* in animals and the fungal homologues.

- **[corpus]** Mori `PMC4754504` — the first-person history, stating that the
  *HAC1* splice sites match neither GT-AG nor AT-AC, that *prp2*/*prp8*
  conditional mutants do not affect it, and that Rlg1 (tRNA ligase) does the
  ligation.
- **[corpus]** Niwa, Patil, DeRisi, Walter `PMC549064` — genome-scale screens
  finding *HAC1* to be the **sole** substrate of the Ire1 nuclease in yeast.
  The negative result is what makes the case clean.
- **[corpus]** Mori et al. `PMC2965688` — Rlg1's second, translational role;
  cytoplasmic unconventional splicing is not sufficient to relieve attenuation.
- **[corpus]** Ikhrami & Kimata `PMC13703316` — *HAC1* mRNA structures across
  Ascomycota and the C-terminal consequence; the comparative view.
- **[corpus]** Iracane et al. `PMC6222058` — an exceptionally long *HAC1* intron
  in *Candida parapsilosis*; shows the element is not fixed.
- **[corpus]** Montenegro-Montero, Goity, Larrondo `PMC4488935` — *Neurospora*
  *hac-1*, with the 3′ UTR element conserved; a growth phenotype on cellulose.
- **[corpus]** Cheon et al. `PMC3154848` — *Cryptococcus* Hxl1, a divergent UPR
  bZIP required for pathogenicity.

### C4. The intron-rich fungi, where intron retention is regulatory and NMD-independent
**Load-bearing:** without this, "fungi are intron-poor" becomes the chapter's
claim, and it is false for the Basidiomycota. *C. neoformans* has >40,000
introns and an IR-dependent gene-regulation mechanism that works **without**
NMD, which is a different mechanism from the plant one in B1 and should be
contrasted with it rather than merged.

- **[corpus]** Gonzalez-Hilarion et al. `PMC5006051` (Sci Rep 2016) — re-annotated
  *C. neoformans*; intron-retention-dependent regulation **independent of NMD**.
- **[corpus]** Janbon `PMC5851062` — introns in *Cryptococcus*, including intron
  gain/loss cases and the claim that introns are needed for expression.
- **[corpus]** Goebels et al. `PMC3744415` — intron number and position
  cumulatively set mRNA level, partly through Pab2p.
- **[corpus]** Mekouar et al. `PMC2911113` (Genome Biology) — *Yarrowia
  lipolytica*: four times the introns of *S. cerevisiae*, IR dominant,
  structural constraints facilitating NMD of intron-retaining transcripts. The
  NMD-dependent contrast to *Cryptococcus*.
- **[corpus]** Sieber et al. `PMC6176087` — seven human fungal pathogens, AS
  during host invasion, species-specific.
- **[corpus]** Neves-da-Rocha et al. `PMC12861292` — a table of IR cases by
  fungal taxon and trigger (temperature, development, pathogenicity), including
  *Coccidioides* HSP30, *Coprinopsis* basidiospore germination, *Cryptococcus*
  capsule genes. 2026, and partly a review, so primaries should be pulled from
  it.
- **[corpus]** Ibrahim et al. `bio_1c58495c71a7` — *Sclerotinia sclerotiorum* AS
  across host families; and inside it the *Pseudoperonospora cubensis* figure:
  ~83% retained introns and **no exon skipping detected at all**.
- **[corpus]** Yadav & Heitman `bio_c23be3196c27` — calcineurin interacting with
  the *Cryptococcus* spliceosome in thermal adaptation; temperature to splicing
  to virulence in one organism.
- **[corpus]** Green et al. `bio_20d45f396bff` — the *Cryptococcus* Prp8
  **intein**: a protein-splicing element inside the central spliceosomal protein,
  metal-responsive. A genuinely strange and cheap-to-tell fact that bears on
  whether splicing itself is regulated.

### C5. Microsporidia and the nucleomorphs: the floor
**Load-bearing:** the chapter's loss story needs its endpoint. *E. cuniculi* has
<50 introns, a ~37-protein spliceosome against ~100 in yeast and ~200 in human,
and splices its remaining introns *inefficiently* — which is the result that
matters, because it shows a reduced spliceosome is a worse spliceosome, not
merely a smaller one.

- **[corpus]** Grisdale, Bowers, Didier, Fast `PMC3629993` — *E. cuniculi*
  transcriptome: inefficient splicing, most introns poorly spliced, yet AS
  observed.
- **[corpus]** Whelan et al. `PMC6349667` — the unusual long introns retained
  against the background of reduction.
- **[corpus]** Belkorchia et al. `PMC5499648` — the ~37-protein spliceosome
  figure and the minimal ncRNA set.
- **[corpus]** Wong, Grisdale, Fast `PMC6009652` — nucleomorph splicing, and
  within it the cryptophyte nucleomorph that lost introns, spliceosomal RNAs and
  proteins entirely. The actual zero.
- **[corpus]** Black et al. `PMC10158995` — predicts inefficient, inaccurate and
  post-transcriptional splicing in *Cyanidioschyzon merolae* from spliceosome
  composition alone; a falsifiable prediction the chapter can quote.
- **[corpus]** Wadi & Reinke `PMC7017984` — microsporidian genome size range for
  context.

### C6. Fungal intron turnover
**Load-bearing** at modest length: it supplies the dynamics behind C1 and C4 and
keeps "fungi are intron-poor" from reading as a stable state.

- **[corpus]** Croll & McDonald `PMC3514964` — intron gain and loss in *Fusarium*
  and *Cryptococcus*, intronisation of coding DNA.
- **[corpus]** Wu, Macielog, Hao `PMC5647799` — *Zymoseptoria*; introns behaving
  like mobile elements.
- **[corpus]** Yenerall & Zhou `PMC3443670` — the honest statement that the
  proposed mechanisms fail to account for most gained introns.

---

## Part D — Everything else, organised by which assumption it breaks

This is the part most likely to be thin and it is the part the author says the
book is centred on. Each section below is here because it breaks something, not
because the organism is interesting.

### D1. Kinetoplastids: processing is the only layer, and every mRNA's 5′ end comes from a different gene
**The single most load-bearing section in the chapter.** *T. brucei* transcribes
protein-coding genes as long polycistronic units with no gene-specific
promoters, and mature mRNAs are cut out of them by spliced-leader trans-splicing
(a capped 39-nt exon donated to *every* mRNA) coupled to upstream cleavage and
polyadenylation. There are two known cis-spliced introns in the genome. So:
transcript identity is set entirely by processing-site choice; the 5′ end is not
the promoter's output; UTRs rather than promoters carry the regulation; and
"alternative splicing" means alternative *trans*-splice and poly(A) site. No
other lineage dismantles the animal picture this completely, and the chapter
cannot be about non-animal isoform biology without it.

It also contains a live controversy the chapter should hold open rather than
resolve.

- **[corpus]** Kolev et al. `PMC2936537` — single-nucleotide-resolution *T.
  brucei* transcriptome; extensive end heterogeneity; transcription initiation
  is not where you would expect.
- **[corpus]** Siegel et al. `PMC2926603` — SL-addition and poly(A) sites
  genome-wide in two life stages, with UTR length distributions and multiple
  poly(A) sites per gene (α- and β-tubulin worked examples).
- **[corpus]** Fiebig, Gluenz, Carrington, Kelly `PMC4222701` — SLaP mapper;
  states trans-splicing is predominantly at AG and that **no** canonical poly(A)
  motif exists, AAUAAA included. The negative facts are the useful ones.
- **[corpus]** Kolev, Shi, Tschudi `bio_bf815ebe4432` (2026) — a trans-splicing
  model for poly(A) addition during VSG mRNA maturation; CPSF complex conserved,
  CPSF73 endonuclease present, no defined polyadenylation signal.
- **[corpus]** Waithaka et al. `PMC9639853` — SR-domain and PTB protein functions
  in splice-site selection conserved back to LECA, tested in *T. brucei*; also
  the statement that SL trans-splicing occurs in at least three eukaryotic
  supergroups and may be ancestral rather than convergent.
- **[corpus]** Trenaman, Tinti, Wall, Horn `PMC11405848` — thousands of UTRs
  reprogramming expression; UTRs are ~34% of the mRNA complement. This is what
  replaces promoters.
- **[corpus]** Rettig, Wang, Schneider, Ochsenreiter `PMC3273800` — dual
  mitochondrial/cytosolic targeting of isoleucyl-tRNA synthetase **through
  alternative trans-splicing**. The positive case for proteome diversification.
- **[corpus]** Soulette, Oliverio, Roy `PMC6821157` — "On the function of
  trans-splicing: no evidence for widespread proteome diversification in
  trypanosomes." The refutation of the general claim while leaving the single
  case standing. **The chapter must carry both of these or it will overstate.**
- **[corpus]** Teixeira et al. `PMC3313497` — the Nilsson et al. 2010 figures
  (~2,500 AS events, ~600 genes with more than one trans-spliced variant, many
  life-cycle regulated) and the three consequences of moving an SL site: 5′UTR
  regulatory content, initiator AUG, or a different ORF.
- **[corpus]** Dobramysl & Wheeler `bio_3a9b888176c7` (2026) — UTR annotation
  across all available trypanosomatid genomes. The annotation side.
- **[corpus]** Schlisselberg et al. `PMC4637868` — *Leishmania* LdAAP24: two
  adjacent gene copies using different SL and poly(A) sites, 18 N-terminal amino
  acids setting substrate specificity, and a mis-assembly in one reference. Four
  of the chapter's themes in one locus.
- **[corpus]** Rastrojo et al. `PMC3637525` — *L. major* transcript boundaries and
  a worked mis-annotation figure.
- **[corpus]** Antwi et al. `PMC4845500` — trans-splicing and polyadenylation
  rates competing with nuclear degradation, modelled. Kinetics, not cartoons.
- **[recall]** Kinetoplastid **mitochondrial U-insertion/deletion editing**
  (gRNA-directed pan-editing of e.g. *COX3*, where the ORF does not exist in the
  DNA) is the other half of why this lineage matters, and arguably the most
  extreme case anywhere of transcript identity created post-transcriptionally.
  Not located in this pass; `PMC9688838` points at Benne 1986 as the origin.
  Routes not tried: `search -s abstracts "RNA editing kinetoplastid guide RNA
  uridine insertion"`, grep for "pan-editing".

### D2. Spliced-leader trans-splicing evolved (or was retained) more than once
**Load-bearing:** D1's lesson is only general if SL trans-splicing is not a
trypanosome quirk. It is in dinoflagellates and euglenids too, and in nematodes
(chapter 2), which makes "the 5′ end of an mRNA is not necessarily the output of
its own promoter" a statement about eukaryotes rather than about one parasite.

- **[corpus]** Lin `PMC11453091` — a decade of dinoflagellate genomics: tandem
  gene arrays, multi-gene transcripts trans-spliced with the 22-nt DinoSL, and
  polyprotein expression cleaved post-translationally.
- **[corpus]** Haro, Lee, Slamovits `PMC12014239` — 6,544 retrogenes across 37
  dinoflagellate species identified by the relic DinoSL; the SL system is part
  of a retroduplication cycle. Gene birth riding on an mRNA-processing step.
- **[corpus]** Judd et al. `PMC12584245` — *Amphidinium carterae* nanopore
  genome; tandem arrays <1% of annotations but 6% of the transcript pool.
- **[corpus]** Mendez et al. `PMC5032977` — dinoflagellate splice sites within a
  genomic tandem array, with an unusual consensus.
- **[corpus]** Chen et al. `PMC6380556` — SL confirmed 55 bp upstream of the
  first ATG in *Symbiodinium*, 6,235 of 6,501 full-length transcripts carrying
  it. A concrete "every mRNA" number.
- **[corpus]** Gao, Zhong, Sun `PMC10679874`; Gao et al. `PMC11170887` — *Euglena
  gracilis*: conventional introns, **nonconventional introns whose splicing
  mechanism is unknown**, intermediate introns, and SL trans-splicing replacing
  an "outron", all in one nucleus.
- **[corpus]** Milanowski et al. `PMC3935182` — conventional versus
  nonconventional intron distribution across 20 euglenid tubulin genes;
  conventional positions conserved, nonconventional species-specific.
- **[corpus]** Gumińska et al. `PMC6221363` — order of removal: nonconventional
  introns come out later.
- **[corpus]** Nomura et al. `PMC12501133` (PNAS 2025) — a genetically dissected
  codominant noncanonical splicing code in *Euglena*, with knock-ins. This
  upgrades "mechanism unknown" to "sequence code identified", and it is recent
  enough that a chapter written from older sources will have it wrong.
- **[corpus]** Gawryluk & Gray `PMC2663770` — a split, rearranged nuclear gene in
  Euglenozoa.
- **[corpus]** Boldt, Yellowlees, Leggat `PMC3480386` — polyproteins as the route
  for *Symbiodinium* and *Euglena* light-harvesting proteins. One transcript,
  many proteins, by proteolysis — a fourth way to get product diversity from one
  locus, and worth one sentence against the splicing-centric frame.

### D3. Ciliates: the smallest introns, surveillance as the reason they are tolerable, and isoforms made from DNA
**Load-bearing on three separate counts**, and it is the part of "everything
else" most likely to be missing.

(a) *Paramecium* introns are >95% between 20 and 34 nt — a hard floor that any
model of splice-site recognition has to clear, and the reason the ID/ED
framework in A1 has an edge case.

(b) The 3n-intron deficit: introns whose length is a multiple of three are
*under*-represented, because a retained 3n intron without a stop codon is
invisible to surveillance and makes a toxic product. That is selection acting on
the *failure mode* of splicing, it was found in a ciliate, and it generalised
across eukaryotes. It is the single best piece of evidence anywhere that the
cell's tolerance of mis-splicing is itself an evolved parameter.

(c) Alternative processing at the **DNA** level: *Oxytricha* and relatives build
somatic chromosomes from scrambled germline segments, and the same segment can
be processed into more than one somatic product. The authors themselves call it
analogous to alternative splicing. If the book defines an isoform as an
alternative product of one locus, ciliates show the alternatives can be made
before transcription — which no amount of animal data would suggest.

- **[corpus]** Long et al. `PMC11334263` — *Paramecium* genetics and genomics;
  the >95% at 20–34 nt figure, the 3n deficit, and the explicit statement that
  selection against intron translation was *first* discovered in *Paramecium*
  and turned out to be general.
- **[corpus]** Gnan et al. `PMC8997360` — GC content, not nucleosome
  positioning, drives splicing efficiency; >90,000 introns with weak signals.
- **[corpus]** Bondarenko & Gelfand `PMC5014332` — 3n introns under-represented
  across five ciliate genera; a conserved "spellchecking" mechanism.
- **[corpus]** Zhou et al. `PMC13685798` — *Blepharisma undulans*: per-phase PTC
  frequencies for 15-bp introns (78.2%, 90.8%, 33.4%) and simulated retention
  outcomes. The quantitative version.
- **[corpus]** Saudemont et al. `PMC5663052` — the NMD-knockdown experiment
  (also A5).
- **[corpus]** Leonard et al. `PMC12569599` / `bio_bf3ea6156e41` — *P. bursaria*:
  46,491 introns, 2.6 per gene, and the argument that the **non-standard genetic
  code** (UAG/UAA = Gln, UGA the only stop) limits the damage from intron
  retention. A reason IR is tolerable that has nothing to do with splicing, and
  a warning for ORF-calling in any isoform pipeline run on a ciliate.
- **[corpus]** Swart et al. `PMC3558436` — *Oxytricha trifallax* macronuclear
  genome; "alternative processing"/"alternative fragmentation" named as
  analogous to alternative splicing, and noted as present but rarer in
  *Paramecium*.
- **[corpus]** Chen, Jung, Beh, Eddy, Landweber `PMC4684698` — combinatorial DNA
  rearrangement, alternative MDS use, new genes.
- **[corpus]** Maurer-Alcalá, Knight, Katz `PMC5760741` — *Chilodonella
  uncinata*: alternative processing of one germline locus into two distinct
  somatic sequences; ~31% of genes scrambled.
- **[corpus]** Maurer-Alcalá & Nowacki `PMC6767857` — four divergent β-tubulin
  genes from alternative processing of three scrambled loci. The concrete
  "isoforms from DNA" example.
- **[corpus]** Feng et al. `PMC9797194`; Lyu et al. `PMC10901763` — how far
  scrambling extends across ciliate lineages.
- **[corpus]** Arnaiz et al. `PMC3464196`; Catania et al. `PMC3698930` — IESs,
  and the finding that IESs in coding regions share the spliceosomal introns'
  selection for in-frame stops or non-3n length. The same surveillance logic
  operating on DNA.
- **[recall]** Tetrahymena's self-splicing group I rRNA intron is the origin of
  the ribozyme story and probably belongs to chapter 1, but a cross-reference
  from here costs one clause.

### D4. Apicomplexans: stage-specific intron retention, read with long reads, in an 80% AT genome
**Load-bearing:** apicomplexans are the clearest test of whether a lineage with
no recognised splicing regulation nonetheless uses isoform ratios
developmentally, and the long-read answer is yes for IR and mostly
"nonproductive" for its fate. The AT-richness matters methodologically: intron
and UTR prediction is unusually unreliable, so this is a worked example of A6.

- **[corpus]** Lee et al. `PMC8561664` — direct nanopore mRNA sequencing in
  apicomplexans; widespread AS dominated by IR, and intron-retained transcripts
  "prevalent and generally nonproductive".
- **[corpus]** Yeoh, Lee, McFadden, Ralph `PMC6381282` — AS in apicomplexan
  parasites, and the careful treatment of why prevalence estimates disagree (14
  of 88 ORFs in one screen, with only 2–8 clones per intron, so rarer isoforms
  were missed).
- **[corpus]** Shaw et al. `PMC9635732` — long-read *P. falciparum*; 12,495 novel
  isoforms. A number that A6 says must be reported with its annotation context.
- **[corpus]** Chappell et al. `PMC7278070` — amplification-free RNA-seq;
  **exitrons** in *Plasmodium*; AS in 6.9% of genes against previous estimates
  of 1.5% and 4.5%. The disagreement is the point.
- **[corpus]** Yang et al. `PMC7942025` — full-length *P. falciparum*: 393 AS
  events, 1,555 APA events, 1,721 fusion transcripts.
- **[corpus]** Sorber, Dimon, DeRisi `PMC3089446` — splicing of antisense
  transcripts as well as sense.
- **[corpus]** Otto et al. `PMC2859250` — seven developmental stages; the AS-type
  breakdown (84 events, 3′/5′ alternative splicing most common at 56).
- **[corpus]** Bunnik et al. `PMC4053746` — polysome profiling with
  isoform-specific validation: an unspliced variant detected **exclusively** in
  the polysomal fraction. That is a translated retained intron in a parasite.
- **[corpus]** Gabriel et al. `PMC4685265` — stage-specific IR in FPPS/GGPPS.
- **[corpus]** Hull & Dlamini `PMC4015677` — AS and antigenic variability across
  trypanosomes, *Plasmodium* and *Schistosoma*; a review, and the chapter should
  be careful with it, but it frames the immune-evasion question.

### D5. Stramenopiles: oomycetes and diatoms
**Load-bearing:** diatoms are responsible for a large share of marine primary
production and have essentially no isoform-level annotation, which makes them
the honest face of the chapter's coverage problem rather than an omission.
Oomycetes are load-bearing for a different reason: they are not fungi, they
converged on plant pathogenesis, and their AS is almost pure intron retention
with exon skipping sometimes undetectable — which tests A1's architecture
prediction in a lineage nobody chose for that purpose.

- **[corpus]** Rastogi et al. `PMC5859163` — large-scale *Phaeodactylum
  tricornutum* transcriptome reanalysis; 1,489 new genes, extensive AS, with IR
  and ES separated.
- **[corpus]** Do et al. `PMC12702839` — pre-mRNA splicing in microalgae and
  cyanobacteria, with a per-species table of AS roles. 2025 review; primaries
  inside.
- **[corpus]** Savory et al. `PMC3320632` — *Pseudoperonospora cubensis*: AS of a
  multi-drug transporter **generates** an RXLR effector that elicits cell death.
  An isoform that is a virulence factor.
- **[corpus]** Ibrahim et al. `bio_1c58495c71a7` — the ~83%-IR-and-no-ES figure
  for *P. cubensis*, and stage-specific intron retention in RXLR/QXLR effectors.
- **[corpus]** Huang et al. `PMC5727057`, Lu et al. `bio_1b127f1e6c3c`, Luo et al.
  `PMC8656059`, Gao & Dong `PMC10442024` — oomycete effectors as splicing
  manipulators (also B7).
- **[recall]** *Ectocarpus* / brown algal transcript biology; not searched.

### D6. Green and red algae
**Load-bearing:** the volvocine algae give the only cell-type-specific isoform
comparison in a multicellular organism outside plants and animals, and the
*Chlamydomonas*–*Volvox* orthologue comparison asks directly whether an isoform
is conserved over 200 My. *Cyanidioschyzon* at the other end is the intron
near-zero in a free-living eukaryote and comes with a published prediction about
its splicing quality.

- **[corpus]** Balasubramanian, Gao, Umen `PMC10617192` — cell-type-specific
  alternative transcripts in *Volvox carteri*, with 15 strong candidates and
  three verified, plus a 10,447-orthologue comparison with *Chlamydomonas*.
- **[corpus]** Pandey, Stormo, Dutcher `PMC7534427` — AS across the
  *Chlamydomonas* cell cycle, periodic splicing.
- **[corpus]** Zhao et al. `PMC4025486` — APA in ~68% of *Chlamydomonas* genes
  across three sequencing platforms.
- **[corpus]** Jain et al. `PMC1874618` — the EST-era *Chlamydomonas*
  transcriptome; useful only for the history of how poor the evidence was.
- **[corpus]** Black et al. `PMC10158995` — the *Cyanidioschyzon merolae*
  prediction.
- **[corpus]** Simmons et al. `PMC4540971`, Verhelst et al. `PMC3879977` —
  prasinophyte introners (also A3).

### D7. Diplomonads and parabasalids: trans-splicing between two loci
**Load-bearing:** *Giardia* has a handful of cis-spliced introns, and several of
them are *trans*-spliced — the two halves of the gene are at different genomic
addresses, transcribed separately, and joined. One locus, many isoforms does not
describe this; two loci, one product does. It is the hardest single
counterexample to the book's working definition, and it costs a short section.

- **[corpus]** Hudson et al. `PMC3510501` — nine spliceosomal introns known in
  *G. lamblia*, four of them trans-spliced, with exons dispersed to distant
  regions of the genome; divergent snRNAs.
- **[corpus]** Iyer et al. `PMC8494341` — *Hsp90* expressed from two ORFs **777 kb
  apart** on chromosome 5, with spatial proximity of the pre-mRNAs implicated.
  The number is what makes this memorable.
- **[corpus]** Roy `PMC5224939` — a trans-spliced intron in a *Giardia* helicase
  gene, and none found in the other diplomonads surveyed.
- **[corpus]** Hudson et al. `PMC6679479` — *Spironucleus* and *Trichomonas*
  intron structures: extended, constrained splicing signals and reduced
  machinery, pointing to a simplified mechanism.
- **[corpus]** Seabolt, Roellig, Konstantinidis `PMC10711314` — re-annotation of
  *G. duodenalis* introns; mRNA secondary structure implicated.
- **[corpus]** Xu et al. `PMC6545626` — the sense–antisense overlap explanation
  for why these few introns were kept.
- **[corpus]** Xu et al. `PMC3916229` — four putative introns in *S. salmonicida*
  against six in *G. intestinalis*; one possibly "on its way to be lost".
- **[corpus]** Black et al. `PMC10158995` — *Giardia* at 17 of 71 spliceosomal
  proteins.

### D8. Unicellular holozoans: the boundary with chapter 2
**Load-bearing, but it belongs to *this* chapter's argument, not chapter 2's.**
The claim "alternative splicing complexity rose with animal multicellularity" is
testable only in *Capsaspora*, *Creolimax*, choanoflagellates and the like, and
the answer available is that regulated transcription and much of the gene
toolkit predate animals while exon-skipping-rich transcriptomes arrived later,
in bilaterians. The chapter should state the division of labour with chapter 2
explicitly so neither chapter assumes the other covered it.

- **[corpus]** Grau-Bové, Ruiz-Trillo, Irimia `PMC6142364` — the pan-eukaryotic
  ES "soft code" and the bilaterian rise; the decisive source (also A1).
- **[corpus]** Sebé-Pedrós et al. `PMC3870316` (regulated aggregative stages),
  `PMC4877666` (the dynamic *Capsaspora* regulatory genome).
- **[corpus]** de Mendoza et al. `PMC4739763` — *Creolimax fragrantissima*;
  complex transcriptional regulation evolved independently.
- **[corpus]** Suga et al. `PMC3753549` — the *Capsaspora* genome and the
  taxonomic-sampling lesson.
- **[corpus]** Parra-Acero et al. `PMC6001378` — transfection, i.e. the lineage is
  now functionally tractable, which matters for what the chapter can promise.

### D9. Amoebozoa and the gaps the chapter should name
**Load-bearing as an admission, not as content.** The chapter will be thin on
Amoebozoa (*Dictyostelium*, *Entamoeba*, *Acanthamoeba*), on Rhizaria, on
heterolobosea, and on most of the SAR supergroup outside the four lineages
above. Saying so, with the reason (no isoform-level annotation and no long-read
transcriptome), is better than silence, and it is the natural place to land
chapter 9's annotation records.

- **[recall]** *Dictyostelium* and *Entamoeba* transcript biology. Not searched
  in this pass.
- **[corpus]** de la Fuente et al. `PMC12534046`, `PMC12605758` — the taxonomic
  coverage of the only tree-wide AS survey available is itself the evidence for
  where the blank spaces are.

---

## Part E — What the chapter should refuse to do

Three negative commitments, each of which prevents a specific error:

1. **No cross-species AS percentage without its annotation provenance.** A6 has
   the sources. The ">90% of expressed genes alternatively spliced during
   *P. syringae* infection" figure and the "12,495 novel isoforms in
   *P. falciparum*" figure are both real and both unusable bare.
2. **No "X% of genes are alternatively spliced in lineage Y" as a measure of
   regulatory sophistication.** A5's drift-barrier results make the opposite
   prediction, and they are animal-only, which the chapter must say.
3. **No single-organism generalisation about a lineage.** "Fungi are intron-poor"
   is *S. cerevisiae*. "Plants retain introns" is *Arabidopsis* until B1's
   angiosperm and barley sources are in. "Protists trans-splice" is
   kinetoplastids plus two unrelated lineages, and that is a different claim.

## Expected length

If the author's standard is content-driven, Part A is the longest single block
because it is the only part that is about isoforms rather than about organisms,
and Part D should be comparable to Part B. A chapter that runs Part B at twice
Part D's length has made plants the subject and the rest of eukaryotic life the
appendix, which inverts what the tree-of-life framing is for.
