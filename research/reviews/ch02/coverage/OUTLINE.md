# Independent outline: what a chapter on "isoform biology across animals" must contain

Written in Phase 1, before opening `chapters/02-animals.qmd` or `research/02-animals.yml`.
Frozen on save; nothing below has been revised after seeing the project's work.

## Source tagging convention

- **[READ]** = I opened the paper and read whole paragraph-lines, with the lines named.
- **[HIT]** = search-result snippet only. Supports a direction of inquiry, not a claim.
- **[ABS]** = abstract-only record. `sql` cannot reach these; found via `-s abstracts` / `grep --source abstracts`. Supports only what the abstract says.
- Evidence basis is tagged per item: EST-era / annotation-derived / short-read RNA-seq / long-read / experimental genetics.

## Two scope decisions, made before seeing how the chapter uses its material

**Decision 1 — RNA editing and SL trans-splicing are IN, with a stated boundary.**
The book's subject is isoform biology, not splicing. An isoform is a distinct mature transcript or
protein product from one locus. A-to-I recoding in coleoid cephalopods produces distinct protein
products from one locus at a scale no animal achieves by splicing, and SL trans-splicing in nematodes
replaces the 5' end of ~70% of mRNAs and is coupled to operon resolution — that is 5'-isoform
determination for most of a genome. Excluding them would make "across animals" mean "across animal
splicing", which silently discards the two lineages where isoform generation is most unlike the
vertebrate default. Boundary: they are in as *modes of isoform generation that differ by lineage*,
not as general reviews of editing or of trypanosome biology.

**Decision 2 — criterion for admitting a single-gene case study to an across-animals chapter.**
A case study earns its place only if it does at least one of:
(a) **marks a lineage boundary** — the mechanism exists in one clade and demonstrably not in its
sister clade (Dscam1 hypervariability in Pancrustacea but not elsewhere);
(b) **shows convergence** — two lineages solve one problem by different isoform mechanisms
(arthropod Dscam1 mutually exclusive splicing vs vertebrate clustered Pcdh promoter choice);
(c) **shows the regulator conserved and the targets not**, or vice versa (eMIC/Srrm234 microexon
program: same ancient regulator, non-overlapping exon sets in fly and mouse);
(d) **is the evidence for a cross-taxon generalisation** and cannot be replaced by the survey.
A case study that illustrates *how splicing works* belongs in the foundations chapter. A case study
that illustrates *how splicing works in humans* belongs in a human chapter. Neither is an
across-animals item, however well written.

---

# Part A — The axes of variation. Each item is an axis, with the taxa it must cover.

## A1. Prevalence: how much isoform diversity, and in which animals
**Taxa that must appear:** sponges, placozoans, ctenophores, cnidarians, nematodes, arthropods,
molluscs, tunicates, cephalochordates, cyclostomes, teleosts, tetrapods.

**Why load-bearing, not merely interesting.** Every later claim in the book about isoform diversity
"mattering" is a claim about a distribution. If the chapter does not establish the distribution
across animals, then statements like "most genes are alternatively spliced" are statements about
mammals wearing an animal's name. This is the single item the chapter cannot omit and remain
correctly titled.

**What the corpus supports:**
- Grau-Bové, Ruiz-Trillo & Irimia 2018, *Genome Biology*, `PMC6142364` **[READ, L1–L48, L79–L93]**
  (short-read RNA-seq, 65 eukaryotes incl. 23 animals; de novo RNA-seq for *Trichoplax adhaerens*,
  *Sphaeroforma arctica*, *Naegleria gruberi*). This is the spine of the item. Exon-skipping frequency
  rose mainly in **bilaterians**, with vertebrates higher still than other bilaterians (L32); among
  non-bilaterians, cnidarians and the ctenophore *Mnemiopsis leidyi* are higher, sponges and
  *Trichoplax* lower (L32); non-bilaterians as a group are **not** significantly above unicellular
  holozoans (L32).
- Fernandez-Valverde, Calcino & Degnan 2015, `PMC4432959` **[READ, L8, L10, L19, L82–L85, L103]**
  (RNA-seq + CEL-Seq, *Amphimedon queenslandica*). Sponge AS is less prevalent than in eumetazoans
  (<32% of transcripts), intron retention dominates (45% of events), exon skipping is the *least*
  common mode, introns are markedly smaller than other animals — "more akin to yeast than to other
  animals" (L103). A chapter that says animals are exon-skipping animals is wrong at the base of the
  tree, and this is the paper that makes it wrong.
- de la Fuente et al. 2025, *eLife*, `PMC12534046` **[READ, L9, L16, L20–L26]** (1494 species).
  **Must be used with its caveat stated:** ASR is computed from **NCBI annotation files**, not from
  reads (L16, L20). Its animal buckets are mammals / birds / fish / arthropods only — no molluscs,
  cnidarians, sponges. It is evidence about annotation richness per clade as much as about biology,
  and it cannot carry "across animals" by itself.
- Kim, Magen & Ast 2006, `PMC1802581` **[HIT]** (EST-based, 8 eukaryotes; vertebrates > invertebrates,
  with the sea squirt as an anomaly).
- Chen, Bush, Tovar-Corona, Castillo-Morales & Urrutia 2014, *MBE*, `PMC4032128` **[READ, L1, L5,
  L9–L12]** (39M ESTs, 47 species, coverage-corrected). AS rose over ~1,400 My and correlates with
  cell-type number independently of gene content, protein length, disorder, interactivity.
- Barbosa-Morais et al. 2012, *Science*, `83896468` **[ABS]** and Merkin et al. 2012, *Science*,
  `83896466` **[ABS]** — the two landmark vertebrate-tissue surveys. Abstract-only in this corpus, so
  they support only abstract-level statements. Found with `-s abstracts`; a `sql`/`lookup title` miss
  on these is not absence.

**The methodological fight this item must stage, not hide.** Grau-Bové's read-based survey finds
**intron retention exceeds exon skipping in all but one of 65 species**, and says in terms that this
"challenges initial views of animal transcriptomes as being dominated by ES", attributing the earlier
view to EST-based detection missing lowly-expressed retained introns (`PMC6142364` L28, L84). Chen 2014
is itself EST-based. McGuire et al. 2008 `PMC2397502` **[READ, L5, L8–L12]** reports cassette exons
dominant in multicellular animals, retained introns in fungi/plants — from EST/cDNA across 42 species.
So the field's headline fact about animals depends on the assay. A chapter that reports a prevalence
ranking without saying which assay produced it is repeating the error the corpus already corrected.

## A2. Mechanism: intron definition vs exon definition, and why gene architecture decides
**Taxa:** Drosophila and other insects with short introns; locust (long introns, same clade);
vertebrates; sponges; nematodes.

**Why load-bearing.** This is the causal explanation for A1 and the reason "across animals" is not
just a list. Short exons flanked by long introns favour exon definition and exon skipping; short
introns favour intron definition and intron retention. Animal lineages differ in architecture, so
they differ in mode — and the difference is predictable rather than idiosyncratic. Without this, A1 is
a table of numbers; with it, A1 is a mechanism.

**Corpus:**
- Grau-Bové 2018 `PMC6142364` **[READ, L46–L48, L86–L88]**: the "soft pan-eukaryotic cis-regulatory
  code" — weak splice sites, short exons, long flanking introns, intron density. Ancestral
  reconstruction: Urmetazoa ~12.4 introns/gene at ~850 bp; bilaterian and vertebrate increases
  require intron *lengthening*; Urcnidaria/Urporifera had high intron density but short introns (L80–L81).
- McGuire 2008 `PMC2397502` **[READ, L10–L12]**: the ID/ED logic and the prediction that errors under
  ID give retained introns and under ED give skipped exons.
- Pai et al. 2017, `PMC5762160` **[HIT]** (Drosophila nascent-RNA splicing kinetics vs architecture);
  Drexler, Choquet & Churchman, `bio_312004b16c04` **[HIT]** (human vs Drosophila co-transcriptional
  splicing, intron- vs exon-definition model figure).
- Liu et al. 2021, `PMC8011201` **[HIT]**: the locust has mean intron 11.1 kb vs fly 0.88 kb — the
  within-insect contrast that stops the chapter from equating "insect" with "fly".
- McCoy & Fire 2020, `PMC7222433` **[HIT]**: intron and gene size expansion associated with nervous
  system evolution — links architecture to a phenotype across animals.

## A3. Mode composition: which kind of isoform event, by lineage
**Taxa:** sponge (IR-dominant), fungi/protist outgroups, bilaterians (ES-rich), plants (as the
contrast case belonging to ch03).

**Why load-bearing.** "Alternative splicing" is not one thing. If the chapter's examples are all
cassette exons and mutually exclusive exons, it has silently adopted the bilaterian mode as the
animal mode. Intron retention is the majority mode by read-based measurement in nearly every species
measured (A1), and is the dominant mode in the earliest-branching animal lineage sampled.

**Corpus:** Grau-Bové `PMC6142364` **[READ, L28, L37–L40]**; Fernandez-Valverde `PMC4432959`
**[READ, L84]**; McGuire `PMC2397502` **[READ, L10]**.

## A4. The frame-preservation signature: the one thing that is animal-specific
**Taxa:** all 23 animals in Grau-Bové's set, including non-bilaterians; plants and unicellular
holozoans as negative controls.

**Why load-bearing.** This is the chapter's strongest available claim that isoform production in
animals is *for* proteome diversification rather than a by-product. Alternatively spliced exons in
animals are enriched for lengths divisible by three; the enrichment is absent in plants and other
eukaryotes; it is present in sponges and *Trichoplax* when restricted to highly alternative exons;
it is present even in the secondarily intron-reduced *C. elegans* and *D. melanogaster*. So
frame-preserving recruitment **predates** the bilaterian frequency increase. This is a two-step model
of animal isoform evolution, and it is the intellectual centre an across-animals chapter should be
built around.

**Corpus:** Grau-Bové `PMC6142364` **[READ, L35–L40, L89–L90, L93]**: *M. leidyi* 37.8% of
ES-negative exons 3n vs 76.9% of ES-positive; *A. queenslandica* 43.2% → 73.1% in highly alternative
exons (p=2.55e-3). Patthy 2019 `PMC6335736` **[HIT]** offers the exon-shuffling / symmetric-module
alternative reading of the same signature — a real disagreement about *why* 3n is enriched, which the
chapter should present as open.

## A5. Trans-splicing as a lineage-restricted isoform mechanism
**Taxa:** nematodes (Rhabditina vs Tylenchina vs Spirurina), platyhelminths, cnidarians (Hydra),
tunicates; vertebrates as the near-absence case.

**Why load-bearing.** In *C. elegans* roughly 70% of mRNAs get their 5' end from an independently
transcribed SL RNA, and SL2 resolves polycistronic operons. That is a different answer to "what
determines a transcript's 5' end" than anything in vertebrates, and it is invisible if the chapter
treats isoform determination as splice-site choice within one pre-mRNA. It also matters for the
book's later technology chapters: a 22-nt leader on most transcripts is a fact about what long reads
of a nematode look like.

**Corpus:**
- Guiliano & Blaxter 2006, `PMC1657053` **[HIT]**: operons and SL usage mapped onto nematode phylogeny;
  SL1 possibly a phylum synapomorphy, SL2-like SLs restricted to Rhabditina, independent SL1-like
  radiation in Tylenchina. This is the item's best source because it is *within-phylum variation*.
- Wenzel et al. 2020, `PMC7668243` **[HIT]**: SL2 resolution of polycistrons is more widely conserved
  in Nematoda than thought (*Trichinella spiralis*).
- Yang et al. 2017, `PMC5580712` **[HIT]**: trans-splicing enhances translational efficiency; lists
  nematodes, trypanosomes, dinoflagellates, flatworms, hydra.
- Lasda & Blumenthal is cited throughout; Sinha et al. 2014 `PMC4138322` **[HIT]** (*Pristionchus*),
  Philippe et al. 2017 `PMC5737717` **[HIT]** (genetic screen), de Moraes Mourão 2013 `PMC3970683`
  **[HIT]** (*Schistosoma mansoni*), Shao et al. 2025 `PMC12410068` **[HIT]** (SLRanger, long reads).
- Hou et al. 2022, `PMC9258826` **[HIT]**: trans-splicing expands sDscam diversity in a mite — the
  point where A5 and A7 meet.

## A6. RNA editing as the other route to protein isoforms, and where it dominates
**Taxa:** coleoid cephalopods, *Drosophila*, hemipteran insects, mammals.

**Why load-bearing.** Cephalopods make tens of thousands of recoding events in neural transcripts,
orders of magnitude more than other animals. If the book's thesis is that animals diversify their
proteomes from a fixed genome, then the animal that does it most does it by editing, not splicing.
Omitting this makes the book's central claim quietly false for molluscs.

**Keep contested.** Shoshan, Liscovitch-Brauer, Rosenthal & Eisenberg 2021, *MBE*, `PMC8382921`
**[READ, L1, L6, L10]** argue a large fraction of shared strongly-recoded sites were selected for
proteome diversification. Jiang & Zhang 2019, *Nat Commun*, `PMC6881472` **[READ, L1, L5]** argue the
preponderance of nonsynonymous editing is **nonadaptive** — elevated editing activity permits
otherwise harmful G-to-A substitutions, and the pattern follows. The chapter must present both; a
chapter that reports only the adaptive reading has taken a side in a live dispute without saying so.

**Also:** Albertin et al. 2022 `PMC9068888` **[HIT]**; Vallecillo-Viejo et al. 2023 `PMC10278661`
**[HIT]** (squid ADAR orthologs); Moen et al. 2026 `bio_2e8421b48259` **[HIT]** (proteomic/functional
follow-up); Duan et al. 2024 `PMC10937787` **[HIT]** (*Coridius chinensis*, independent origins of
extensive editing in early-diverging insects — the comparison that stops "cephalopods are unique"
from being a lone anecdote).

## A7. Convergent solutions to one problem: neuronal self-identity
**Taxa:** Drosophila and Pancrustacea; Chelicerata; vertebrates; cnidarians as the outgroup where
Dscam is absent.

**Why load-bearing — and why this is the one single-locus case study that is unambiguously an
across-animals item.** Arthropods and vertebrates both need neurons to distinguish self from
non-self, and they reach combinatorial cell-surface diversity by *different* mechanisms: Dscam1
mutually exclusive splicing of tandem exon arrays (12 × 48 × 33 × 2 = 38,016) versus clustered
protocadherin stochastic *promoter* choice plus splicing. Chelicerates do it a third way, with
tandemly arrayed 5' cassettes and trans-splicing. That is criterion (a) and (b) of Decision 2 at once.

**Corpus:**
- Armitage, Freiburg, Kurtz & Bravo 2012, `PMC3364881` **[READ, L1, L7–L13]**: Dscam origin likely
  after the Cnidaria/Bilateria split; Dscam-hv originated in the common ancestor of **Pancrustacea**;
  independent duplications in insects and in an arachnid. This is the phylogenetic boundary claim.
- Yue et al. 2016, `PMC4835542` **[HIT]**: Chelicerata Dscam family with tandem 5' cassettes.
- Dong et al. 2021, `PMC8042237` **[HIT]**: RNA secondary structure mediating mutually exclusive
  splicing in Coleoptera — mechanism conserved across an insect order.
- Wu & Jia 2020, `PMC7811963` **[HIT]**; Yagi 2012, `PMC3324988` **[HIT]**; Goodman et al. 2016,
  `PMC5106212` **[HIT]**; Wiseglass et al. 2024, `PMC11260096` **[HIT]** — the Pcdh side.
- Yap & Makeyev 2016, `PMC4984447` **[HIT]**: states flatly that vertebrate Dscam genes lack extensive
  AS structure — the explicit contrast.
- Williams et al. 2022, `PMC8787164` **[HIT]**: the stochastic-diversification mechanisms reviewed
  together.
- Dong et al. 2023, `PMC10325099` **[HIT]**: CRISPR screen showing much of the 38,016 is redundant —
  the honest counterweight to "38,016 isoforms" as a wonder-fact.

## A8. Ancient regulators, re-wired targets
**Taxa:** Drosophila, mouse/human, zebrafish, amphioxus, honeybee; chicken and worm for CELF/RBFOX.

**Why load-bearing.** This is the deepest general result about isoform evolution in animals: the
*machinery* is old and shared, while *which exons it regulates* turns over fast. It explains why
splicing diverges faster between species than expression does, and it is the reason conservation of
an isoform is evidence of function.

**Corpus:**
- Torres-Méndez et al. 2022, *Sci Adv*, `PMC8797185` **[READ, L1, L3, L17, L72–L73]**: the eMIC
  domain in Srrm234 restricts the microexon program to neurons in non-vertebrate bilaterians; in
  Drosophila this depends on Elav/Fne; **no overlap of eMIC-regulated exons between flies and mice**;
  conservation declines sharply outside vertebrates, even in amphioxus. "Ancient post-transcriptional
  programs can evolve independently in different phyla to affect distinct cellular modules while
  maintaining cell-type specificity." That sentence is the thesis of this item.
- Jelen, Ule, Živin & Darnell 2007, *PLoS Genet*, `PMC2014790` **[HIT]**: Nova proteins barely change;
  Nova-regulated splicing evolves through *cis* elements (mouse/chicken/zebrafish).
- Gazzara et al. 2017, `PMC5538552` **[HIT]**: CELF/RBFOX antagonism is ancient, same motifs in
  chicken, fly, worm.
- Sasse et al. 2025, `PMC12990809` / `bio_7110c4136fc9` **[HIT]**: RBP motif resource across
  eukaryotes, with ancestral origin assignment — 17 motif groups trace to LECA.
- Hunter & Xing 2026, *EMBO J*, `PMC12992808` **[HIT]**: review stating that because core RBPs and
  spliceosome are deeply conserved, AS evolution arises mostly from changes in *cis* landscapes.
- Mantica & Irimia 2025, `PMC12412249` **[HIT]** and Mantica et al. 2026, `bio_48317d698498` **[HIT]**:
  vertebrates vs insects, tissue-specific AS vs tissue-specific expression as alternative routes for
  repurposing ancestral genes. The 2026 preprint is bilaterian-wide with a species tree — the closest
  thing in the corpus to a modern multi-phylum tissue atlas.
- Ustaoglu et al. 2021, `bio_782e5dab73d0` **[HIT]**: an ELAV microexon at the same position in bee
  and human — a concrete deeply-conserved event.

## A9. Isoform determination beyond splicing: 3'-end and 5'-end choice, conserved across phyla
**Taxa:** Drosophila CNS and mammalian brain; the fly/mouse comparison is the whole point.

**Why load-bearing.** Neural 3'UTR lengthening by alternative polyadenylation is a conserved program
in both flies and mammals, driven in both by ELAV/Hu-family proteins. It is an isoform axis the book
must cover, and it happens to be *better* conserved across phyla than the splicing programs in A8 —
which is a genuinely interesting asymmetry rather than a tidy story.

**Corpus:** Wei & Lai 2022, `PMC8904962` **[HIT]** (states global neural TUTR-APA extension in mouse,
human and Drosophila CNS); Lee et al. 2021, `PMC8055025` / `bio_ada435d3760a` **[HIT]**; Carrasco,
Mateos & Hilgers 2022, `PMC9631114` **[HIT]**; Gallicchio et al. 2023, `PMC10730144` **[HIT]**;
Zhang et al. 2023, `PMC10484994` **[HIT]** (AS–APA coordination by targeted long reads in fly).
On 5' ends: Xu, Park & Zhang 2019, `PMC6438578` **[HIT]** — alternative transcription initiation is
largely nonadaptive, the TSS counterpart of the splicing-noise argument; Main et al. 2013,
`PMC3708499` **[HIT]** (TSS evolution across four Drosophila species).

## A10. Sex, caste and other developmental switches: the same gene, different wiring by lineage
**Taxa:** Drosophila; beetles; termites and cockroaches; Hemiptera; Bombyx; Daphnia (crustacean);
ants and bees; centipede; *C. elegans* as the non-dsx case.

**Why load-bearing — and this is where a fly case study becomes an animal case study.** The *dsx*
cascade is the best-documented instance in all of biology of one isoform switch being rewired across
a clade. The downstream node (*dsx*) is conserved across insects and into crustaceans; the upstream
regulators are not. *Sex-lethal*'s role is derived in Drosophilidae. Termites abandoned sex-specific
splicing of *dsx* for male-specific *transcription*. In Hemiptera and *Daphnia*, *dsx* is needed for
male but not female development. Ants reuse the same locus for caste, not just sex. Presented that
way, "fly sex determination" stops being a fly case study and becomes the chapter's clearest
demonstration that isoform regulation is a fast-evolving layer over a slow-evolving target.

**Corpus:** Miyazaki et al. 2021, `PMC8346542` / `bio_4cd56fc26d7f` **[HIT]** (termite transition from
splicing to transcription); Mitchell, Moczek & Nadolski 2024, `bio_63ab51657247` **[HIT]** (dung
beetle: Tra is the direct splicing regulator of female *dsx*; Sxl's role likely derived in
Drosophilidae); Just et al. 2021, `bio_021516ca72f8` **[HIT]** (*Oncopeltus*; *Daphnia magna* and
*Blattella* need *dsx* for male not female); Duan et al. 2013, `PMC3820697` **[HIT]** (*Bombyx*,
cis- and trans-splicing); Han et al. 2022, `PMC9307624` **[HIT]** (male-specific *dsx* isoform by
intron retention, mechanism conserved across 300 My); Petrella et al. 2019, `PMC6593557` **[HIT]**
(sand flies); Li et al. 2025, `PMC12562212` **[HIT]** (centipede Dmrt family); Mullon, Pomiankowski &
Reuter 2012, `PMC3292462` **[HIT]** (*Sxl* molecular evolution). Caste: Jia et al. 2018, `PMC6300070`
**[HIT]** (*dsx* evolution correlates with ant social complexity; caste-specific exon skipping in
three ant species); Shields et al. 2021, `PMC8626913` **[HIT]**; Gao et al. 2020, `PMC7736795`
**[HIT]** (pharaoh ant, caste-specific isoforms by Iso-Seq); Dhaygude et al. 2017, `PMC5701548` **[HIT]**.

## A11. Environment as an input: temperature-controlled isoform choice in ectotherms
**Taxa:** Drosophila populations along an altitudinal cline; mammals as endotherm contrast.

**Why load-bearing.** Most animals are ectotherms. A chapter about animals that treats isoform
regulation as a purely developmental program misses the input that varies most in an ectotherm's life.
The *period* `dmpi8` thermosensitive intron is a case where a splicing-efficiency polymorphism tracks
latitude and altitude in natural populations — isoform biology as population genetics, which no other
item in this outline supplies.

**Corpus:** Cao & Edery 2017, `PMC5259850` **[HIT]** (African *D. melanogaster*, altitudinal cline, a
SNP affecting thermosensitive intron splicing); Edery 2023, `PMC10745283` **[HIT]**; Zhang, Cao &
Edery 2018, `PMC5789894` **[HIT]** (B52/SRp55 regulates it); Foley et al., `bio_7ed281016c14` **[HIT]**
(PSI controls *tim* splicing); Haltenhof, Preußner & Heyd 2024, `PMC11346455` **[HIT]** (review;
notes temperature-controlled SR-protein AS-NMD shared between plants and mammals); Neumann et al.
2020, *EMBO Rep*, `PMC7726792` / `bio_94aedd1b7288` **[HIT]** (temperature-controlled AS-NMD,
conservation across endotherms, SR-protein ultraconserved poison exons).

## A12. The minor spliceosome: an ancient machine animals keep losing
**Taxa:** most insects; Diptera (depleted); *C. elegans* (lost); *Trichinella* (retained); vertebrates
(conserved); jellyfish.

**Why load-bearing.** A chapter that presents the splicing machinery as a fixed animal inheritance is
wrong: a whole spliceosome has been lost independently in animal lineages, and depleted in others.
It also disciplines the use of *C. elegans* as "the invertebrate": the worm is not a simpler version
of a fly, it is a lineage that threw a machine away.

**Corpus:** Turunen, Niemelä, Verma & Frilander 2012, `PMC3584512` **[HIT]** (repeated loss; some but
not all nematodes; Diptera typically only 15–20 U12 introns, several-fold fewer than other insects);
Dávila López, Alm Rosenblad & Samuelsson 2008, `PMC2396436` **[HIT]** (149 genomes; multiple
independent losses; U12 RNAs in *T. spiralis* but not other nematodes examined); Janice et al. 2012,
`PMC3291851` **[HIT]** (20 insect genomes); Lin et al. 2010, `PMC2831892` **[HIT]** (18 metazoan
genomes); Sheth et al. 2006, `PMC1557818` **[HIT]**; Wyder et al. 2007, `PMC2258195` **[HIT]**
(U11-associated 35 kDa protein missing in all Drosophila species, minor spliceosome absent from
*C. elegans*).

## A13. How many of these isoforms are real? The noise question, asked across animals
**Taxa:** *Paramecium* (as the clean test system), human, mouse.

**Why load-bearing.** This is the item that decides what the rest of the chapter is allowed to claim.
If most observed splice variants are errors, then cross-species differences in "AS prevalence" are
partly differences in error rate and in sequencing depth, and A1 must be written accordingly. The
chapter should not resolve this; it should state the terms.

**Corpus:** Saudemont et al. 2017, *Genome Biology*, `PMC5663052` **[READ, L1, L10–L12]**: a test based
on the fitness cost of mis-splicing rising with intron number and expression level; in
*P. tetraurelia*, for median-expression genes, **92–98% of observed splice variants are errors**, and
the same patterns hold in human transcriptomes. Against it: Abascal et al. 2015, `PMC4465641` **[HIT]**
(homologous-exon substitutions are ancient, conserved, highly expressed at protein level);
Rodriguez et al. 2020, `PMC7561204` **[HIT]** (ancient tissue-specific splice events detectable in
proteomics, concentrated in nervous and muscle tissue); Pozo et al. 2021, `PMC8140736` **[HIT]** and
`PMC8728124` **[HIT]** (TRIFID/APPRIS: functionally important isoforms show cross-species conservation
and purifying selection — i.e. the test for function *is* a cross-animal test, which is why this item
belongs in this chapter and not only in a human one); Wan & Larson 2018, `PMC6036703` **[HIT]**.
Xu, Park & Zhang 2019 `PMC6438578` **[HIT]** extends the same argument to alternative TSS.

## A14. Isoform diversity versus gene duplication: two routes, and whether they trade off
**Taxa:** vertebrates (two rounds of WGD), teleosts (a third), amphioxus, invertebrates.

**Why load-bearing.** The book's premise is that one gene can do several jobs. The alternative premise
is that you duplicate the gene. Whether these substitute for each other is a direct test of why
isoform diversity exists at all, and the answer appears to differ by lineage.

**Corpus:** Talavera et al. 2007, `PMC1808492` **[HIT]** (AS and gene duplication anticorrelated at the
genomic level, but the sequence changes they produce are *not* interchangeable); Chen et al. 2011,
`PMC3333175` **[HIT]** (positively correlated in ancient families — a direct conflict, keep contested);
Lambert et al. 2015, `PMC4417111` **[HIT]** (exon-structure divergence in vertebrate duplicates →
reduced AS, subfunctionalisation); Abascal, Tress & Valencia 2015, `PMC4494069` **[HIT]**
(alternatively spliced homologous exons after duplication, incl. MARVELD3 across lamprey, fishes,
coelacanth, Xenopus, reptiles); Privalsky 2020, `bio_9ad8c8116c10` **[HIT]** (amphioxus lacks the NCoR
AS events — they arose after vertebrate duplication); Ali et al., `PMC13106644` **[HIT]** (rainbow
trout ohnologues).

## A15. The sampling problem itself: why "across animals" is currently unanswerable for most phyla
**Taxa:** the ones that are missing — Annelida, Mollusca, Nemertea, Onychophora, Platyhelminthes,
Echinodermata, and most of Lophotrochozoa.

**Why load-bearing.** This is the item that makes the chapter honest rather than encyclopaedic. The
corpus's animal-wide surveys rest on ~20–25 species chosen for genome availability, and whole phyla
have no isoform-level data. A chapter that presents a tree with confident numbers at every node is
overclaiming; a chapter that marks which branches are measured and which are inferred is doing the
book's job.

**Corpus:** Grau-Bové `PMC6142364` **[READ, L22]** states the problem in its own introduction:
"the sampling of early-branching species — poriferans, cnidarians, placozoans, and ctenophores — is
scarce." Eleftheriadi, Vázquez-Valls & Fernández 2025, `bio_06005ced71a3` **[HIT]**: 17 species across
7 metazoan phyla (Arthropoda, Annelida, Onychophora, Mollusca, Nemertea, …) by Iso-Seq, and the
methodological finding that isoform recovery depends strongly on assembly strategy when there is no
reference genome — i.e. the numbers for non-model animals are assembly artefacts as much as biology.
Martínez-Redondo et al. 2025, `bio_04a7301e6d30` **[HIT]** (the parent dataset). Torres-Aguila et al.
2026, *BMC Biology*, `PMC12865960` **[HIT]**: long reads across urochordates, cyclostomes and
gnathostomes, with an explicit note that cyclostome data quality was poorer — a candid statement of
the same problem. Shields et al. 2021, `PMC8626913` **[HIT]** and Gao et al. 2020, `PMC7736795`
**[HIT]** show what a single non-model animal's annotation gains from long reads.

---

# Part B — Items I would include but rank below Part A

- **B1. Isoform diversity and nervous-system complexity.** McCoy & Fire `PMC7222433` **[HIT]**;
  Zolotarov et al. 2022 `PMC9699675` **[HIT]** (octopus miRNA expansion, parallel to vertebrates).
  Load-bearing only if the chapter can avoid the just-so form of the argument.
- **B2. Parasites and host interaction as a selective context for isoform diversity.**
  Abubucker et al. 2014 `PMC3997825` **[HIT]** (parasitic nematodes, 20–30% AS rates); Piao et al.
  2014 `PMC4203478` **[HIT]**, Wang et al. 2015 `PMC4583307` **[HIT]** (*Schistosoma japonicum*);
  Hull & Dlamini 2014 `PMC4015677` **[HIT]** (antigenic variability); Yan et al. 2023 `PMC10513286`
  **[HIT]** (parasitoid wasp serpin, adaptive AS); Shi et al. 2026 `PMC13651363` **[HIT]** (parasitoid
  saliva diversified by AS). This is a clade-spanning functional theme the vertebrate literature
  does not supply.
- **B3. Alu-mediated exon skipping as a primate-specific layer.** Lee et al. 2026 `PMC13019944`
  **[HIT]**; Sela, Kim & Ast 2010 `arx_1006.3171` **[HIT]** (TE exonization compared across chicken,
  zebrafish, *Ciona*, invertebrates — the comparative framing that makes it an animals item rather
  than a human one).
- **B4. Single-cell and developmental-stage resolution outside mammals.** Lin et al. 2024
  `bio_9efeaa686c7c` **[HIT]** (zebrafish MZT, isoform diversity distinguishes cell populations where
  gene expression does not).
- **B5. Livestock and other vertebrate atlases** as the realistic near-term source of cross-species
  isoform data: Liu et al. 2020 `PMC6993437` **[HIT]** (ASlive); Beiki et al. 2019 `PMC6505119`
  **[HIT]**; Halstead et al. 2021 `PMC8173071` **[HIT]**; Santos-Rodriguez et al. 2026 `PMC13247083`
  **[HIT]** (five mammals + chicken, long-read direct RNA).

---

# Part C — What I did not search, and what I am unsure of

1. **Echinoderms.** No targeted search. Sea urchin isoform biology may be well covered and I would
   not know.
2. **Rotifers, tardigrades, priapulids, brachiopods, bryozoans.** Not searched.
3. **Choanoflagellates and other unicellular holozoans** beyond what Grau-Bové reports. Relevant to
   where animal isoform biology begins, but I treated it as ch01/ch03 territory.
4. **Exitrons and other non-canonical event classes** across animals — one hit only
   (`bio_995ca1e14bfb`), not pursued.
5. **Sex-chromosome dosage compensation and isoform usage** — not searched.
6. **Whether Barbosa-Morais 2012 and Merkin 2012 exist as full text under a different id.** I checked
   `lookup title`, `lookup author` and `-s abstracts`; I found them only as abstract-only records
   (`83896468`, `83896466`). I did not exhaustively grep for their figures or data in other corpora,
   so I cannot assert the corpus has no full text.
7. **The ctenophore grep was inconclusive.** A corpus-wide `grep -i "ctenophore"` returned only arXiv
   reference-list hits within its time budget. That is a truncated scan, not evidence of absence; I
   relied on Grau-Bové's *Mnemiopsis leidyi* data instead and did not re-run with `--exhaustive`.
8. **I did not read whole** the following, which items above lean on: Guiliano & Blaxter 2006,
   Turunen 2012, Jelen 2007, Wei & Lai 2022, Jia 2018, Cao & Edery 2017, Talavera 2007, Eleftheriadi
   2025. Each is tagged **[HIT]** above and any claim built on them needs the whole read first.
9. **No `/clipboard/` search.** The project may hold uploaded PDFs that change the picture for several
   items; I deliberately did not look in Phase 1.
