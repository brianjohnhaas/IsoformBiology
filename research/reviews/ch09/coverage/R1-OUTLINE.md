# R1 — Independent outline: transcript annotation catalogues

Written in Phase 1, before reading `chapters/09-catalogs.qmd`, `research/09-catalogs.yml`,
`research/drafts/ch09/*`, or any other `research/reviews/ch09/*` file. Not revised afterwards.

Source tags: **located `<ID>`** = I ran a corpus query and the paper came back with matched
text I read. **expected, not found** = I think it exists and did not retrieve it. Nothing is
claimed about a paper beyond the matched text I actually saw.

---

## The thesis I would give this subject

A reference annotation is not a measurement of a transcriptome. It is a **standing decision
procedure**: a set of rules about what evidence admits a transcript model into a list, run by a
small number of institutions over evidence that is itself incomplete and unevenly distributed.
Four things follow, and they are what the chapter has to carry.

1. **The rule, not the biology, fixes the contents.** Two groups applying different admission
   rules to overlapping evidence produce catalogues that differ by nearly a factor of four in
   alternative transcripts at coding loci, while agreeing on ~89% of CDSs (located
   `PMC3431492`). One group applying a threshold to one evidence set turns 5,081,171 candidate
   novel transcripts into a published catalogue two orders of magnitude smaller (located
   `PMC6260756`). Size is downstream of policy.

2. **Every downstream quantity inherits the rule, usually invisibly.** "Novel" is a relation to
   one chosen reference under one chosen matching criterion. "Damaging" is a relation to one
   chosen transcript. An expression estimate is a relation to one chosen transcript set. A
   tool's measured accuracy is a relation to the annotation used as its truth set. None of these
   is a property of the molecule.

3. **The gaps are structured and shared, so neither agreement nor absence means what it looks
   like.** The catalogues omit specific, predictable things — precise transcript ends, lowly
   expressed and tissue-restricted isoforms, non-European haplotypes, non-coding and
   repeat-derived transcription, almost everything outside human and mouse. They omit them
   *together*, because they draw on the same submitted sequence and have been deliberately
   harmonised for twenty years (CCDS → LRG → MANE). Concordance between RefSeq and Ensembl is
   therefore not independent replication, and absence from a catalogue is not evidence that a
   transcript does not exist.

4. **The clinical and research demands on a catalogue are opposed, and the field has not
   reconciled them — it has layered them.** Clinics need one transcript per gene, stable,
   versioned, and the same everywhere. Research needs completeness and revision. The actual
   resolution is a stack of sub-catalogues inside the same files — Basic vs Comprehensive vs
   Primary, MANE Select vs MANE Plus Clinical, APPRIS principal, Ensembl canonical, CCDS
   membership, TSL tiers, pext-weighted exons — and a tool default silently picks one. The
   policy choice is thus made at the point of use by someone who does not know they are making
   it.

Where this differs from the obvious framing: I would *not* make catalogue size the centre.
Size is the easiest symptom to show and the least consequential. The load-bearing claim is
about **inheritance** — that the admission rule propagates into novelty calls, diagnoses,
expression estimates and benchmark results, and that it propagates through tool defaults rather
than through decisions anyone records. A chapter organised around size risks arguing a point
nobody disputes while skipping the mechanism by which the point matters.

---

## Section 1 — What is actually in the file

The GTF as an object: gene and transcript records, biotype, exon coordinates, CDS, UTRs, tags.
Biotypes are a classification scheme imposed on evidence, not read off it. The sub-catalogues
inside one release: Basic (full-length CDS only), Comprehensive, Primary; Ensembl canonical;
MANE Select; CCDS membership; APPRIS principal; TSL.

**Why load-bearing:** every later argument depends on the reader knowing that "GENCODE v47"
names a file containing several differently-sized catalogues and a set of flags that tools use
to pick between them. Without this the chapter cannot explain how a policy choice hides in a
default. The WEE1 worked example — ten transcript models, six protein-coding, four in Basic,
one MANE Select that is automatically Ensembl canonical — does the whole job in one figure
(located `PMC11701607`, Fig. 2 legend).

**Sources:** GENCODE 2025 (located `PMC11701607`); GENCODE 2023 (located `PMC9825462`);
Ensembl 2025 (located `PMC11701638`); CCDS current status (located `PMC3965069`), CCDS 2017
(located `PMC5753299`); APPRIS principal definition via TRIFID (located `PMC8140736`).

## Section 2 — Who decides, and by what rule

The institutions and their procedures. HAVANA manual curation plus the Ensembl automatic
genebuild, merged (located `PMC3026266` states the merge explicitly). NCBI's Eukaryotic Genome
Annotation Pipeline: Gnomon, BestRefSeq (`NM_`/`NR_`, curated) versus predicted (`XM_`/`XP_`) —
the prefix *is* the evidence tier (located `PMC4602073`, `PMC3965018`). RefSeq's written
inclusion policy for genomes, which is explicitly about project quality, phylogenetic distance,
model-organism status and disease impact — i.e. a resource-allocation policy (located
`PMC3245008`). HGNC as the separate authority that names things, with its own rules and its own
reluctance to rename (located `PMC9664783`, `PMC12807706`). AnnoTrack as evidence that conflict
resolution between these groups was a tracked engineering process (located `PMC3091687`).

**Why load-bearing:** "catalogues disagree" is uninteresting until the reader can see that the
disagreement is procedural and auditable. This section also establishes that the number of
deciders is very small — two groups have controlled the dominant lists for fifteen-plus years
(located `PMC6100717`) — which is what makes the lack of independence in Section 7 structural
rather than accidental.

## Section 3 — The admission rule in its hardest case: pervasive transcription

Most of the genome is transcribed; almost none of it is a gene by anyone's definition. So every
catalogue needs a rule for the boundary, and the rule is a judgement. Two groups made the
judgement publicly and reached opposite verdicts on the same phenomenon: CHESS treated the bulk
of assembled GTEx transcription as noise and filtered on expression level and sample recurrence
(located `PMC6260756`); GENCODE's own comparison argued that the novel exons and introns each
catalogue adds share transcriptional characteristics with already-agreed features, so noise is
unlikely to be the main explanation (located `PMC4502323`, Conclusions). Both are defensible.
Neither is a measurement.

**Why load-bearing:** this is the place where the policy claim is proved rather than asserted,
using two primary sources that disagree in print about the same data. It is also the honest
version of the ENCODE "80% functional" fight, which the chapter should touch but not relitigate
(located `PMC13171437` for the framing; `bio_3c557f396dc1` for the "biochemical activity is the
default state" position).

## Section 4 — Ribo-seq ORFs: a policy decision made in the open

The field needed to decide whether thousands of translated non-canonical ORFs are genes,
features of genes, or neither — and instead of deciding, it wrote a two-phase annotation
framework and gave them a category of their own (located `bio_12f0efcd6fff`). Then the
peptide-evidence work put a number on how many clear a proteomic bar (located
`bio_dd6f4fc16e2a`: at least 25% translated), and the expanded catalogue roughly quadrupled the
set while introducing a translation-signature score to tier it (located `PMC13010147`).

**Why load-bearing:** it is the only episode in the subject where a community wrote down its
admission rule before applying it, with explicit phases, tiers and a named uncertainty. Every
other section argues that the rules are implicit; this one shows what explicit looks like, which
is what makes the criticism elsewhere constructive rather than merely sceptical. It also
pre-empts the reader's objection that "policy" means "arbitrary".

## Section 5 — The ends of transcripts are the weakest part of every catalogue

5' and 3' ends are inferred from whatever cDNA happened to be cloned, and incomplete models are
common; GENCODE flags them (`start_not_found`/`end_not_found`) rather than fixing them (located
`PMC3431492`; `PMC3847767` states the problem plainly and notes that extending a model at the 3'
end can reclassify a putative CDS as an NMD candidate). MANE had to standardise ends from FANTOM
CAGE and poly(A)-seq to get end-to-end matching at all (located `PMC9007741`, "Defining UTRs").
Wrong 5' UTRs produced a literature of false-positive IRESes (located `PMC9456764`). Capture
long-read sequencing was built specifically to complete lncRNA models (located `PMC5709232`).

**Why load-bearing:** ends are where the catalogue's weakness converts directly into wrong
biology and wrong clinical calls — NMD prediction needs the 3' UTR, the 50-nt rule needs the
last exon boundary, promoter-variant interpretation needs the TSS, and 3' UTR errors are a known
cause of isoform-quantification bias (located `PMC6464065`, the *Khk* case). A chapter that
treats annotation error as "a few missing isoforms" misses that the commonest error is in a
coordinate every downstream rule depends on.

## Section 6 — "Novel" is a relation, not a property

The mechanics: intron-chain identity as the matching unit; SQANTI's structural categories (FSM,
ISM, NIC, NNC, fusion, genic, intronic, antisense) are defined *against a reference* and the
names say so — "novel in catalog" versus "novel not in catalog" (located `PMC12047247` for the
clean definition; `PMC13219539` for a worked tissue example with counts). Change the reference
and the same molecule changes class: a population-scale index reduces apparent novelty
substantially (located `bio_810927e98c5d`, Isopedia), and a second tool makes
reference-dependence of novelty its headline (located `bio_5d9795e0d4a9`, IsoMatch). And a large
share of what a pipeline calls novel is artefact — intrapriming, RT template switching,
degradation — filtered by rules that are themselves conventions (located `PMC12373721` for a
case where 42.8% of isoforms were removed as likely artefacts, with the breakdown).

**Why load-bearing:** without this the reader cannot tell a discovery from a bookkeeping change.
It is also the bridge to Section 8: if novelty is reference-relative, then benchmarking
discovery against a reference is circular by construction.

## Section 7 — How the catalogues disagree, and why the disagreement is not independent

Numbers at every level: CDS agreement high, transcript-level agreement low, lncRNA agreement
poor, biotype assignment worst (located `PMC3431492`; `PMC6100717` for "hundreds of
disagreements" in protein-coding lists and "thousands of inconsistencies" in lncRNAs). The
lncRNA case is the extreme: FANTOM CAT, LNCipedia, NONCODE, RefLnc, GENCODE and RefSeq overlap
weakly and partly by construction, since LNCipedia's own filter requires two sources agreeing
exon-by-exon (located `PMC6323963`; `PMC6735957` for the six-way comparison; `PMC3091318` for
the original modest-conservation-and-incompleteness result).

Then the part that is usually left out: **the catalogues are coupled.** CCDS (2005) agreed
coding regions between the two groups; LRG (2008) froze reference sequences for clinical
reporting; MANE (2022) goes further by matching end-to-end — and the Nature paper says exactly
this lineage in its Discussion (located `PMC9007741`). MANE now covers >99% of protein-coding
genes (located `PMC11701638`). So where they agree, they have often been made to agree.

**Why load-bearing:** this is the claim that changes how a reader reads every two-catalogue
comparison in the literature, including the ones this chapter will cite. It is also the
strongest version of the independence problem, stronger than the tool-benchmark version, because
it is a deliberate, documented, successful harmonisation rather than an oversight.

## Section 8 — The benchmark problem: an annotation used as its own truth set

LRGASP evaluated ~50 pipelines and found no clear frontrunner, with the best choice depending on
the objective (located `PMC11543605`; `PMC11897757` restates it). The reason is partly that
there is no ground truth: real-data evaluation scores concordance with GENCODE, which rewards
tools tuned to GENCODE's conventions (located `PMC13435227` says so explicitly — "Given the
absence of ground-truth isoforms, we evaluated concordance with GENCODE annotations"). The
escapes are all partial: synthetic spike-ins (SIRVs, Sequins) are clean but unrealistic, and
TUSCO's authors show spike-ins give systematically higher true-positive rates than endogenous
single-isoform controls on the same pipelines (located `PMC13315946`, `bio_2785d84a7625`);
incomplete-annotation experiments (hold out 20–26 of 69 SIRVs, or 20% of a GTF) are the standard
trick (located `PMC10344776`, `PMC4729156`); and SQANTI-evidence proposes evidence tiers for
genomes with no reference at all (located `bio_521230f82050`).

**Why load-bearing:** the chapter's credibility on "catalogues are policy" depends on it being
equally honest that *measuring* which catalogue is better is not currently possible by any
method that is independent of the catalogues. This is the section where the subject's epistemics
are settled, and the right conclusion is a limit, not a ranking.

## Section 9 — Choice of transcript set decides whether a variant is damaging

The spine of the clinical half, and the most quantitative material in the subject.

- RefSeq vs Ensembl, same tool: 44% agreement for putative loss-of-function variants; 25% for
  splicing annotations (located `PMC4601524`, which cites its own companion analysis). Same
  transcript set, different tools: 66% for LoF, 87% for all exonic, 57% for splicing (same
  source). The transcript set matters more than the software.
- The mechanism is often banal: the tool simply does not carry the transcript. Across
  ANNOVAR/SnpEff/VEP on ClinVar pathogenic variants, transcript-accession concordance was 22.68%
  (RefSeq) and 8.53% (Ensembl), and the three tools hold wildly different numbers of transcripts
  (located `PMC12181866`, `bio_3b3c364b6ce2`).
- ~10% of variants could not even be compared across tools because transcript accessions or
  *versions* disagreed (located `PMC5267466`). Versioning is not a footnote.
- Direction of the effect is systematic, not noise: RefSeq gene models yield significantly more
  genic, intergenic and whole-genome protein annotations than Ensembl across all three tools
  (located `PMC13188793`).
- Which transcript is the right one is itself a research question with answers: MANE Select and
  APPRIS principal outperform other choices for identifying pathogenic variants (located
  `PMC9579139`), and a tissue-specific transcript reference changes only ~4% of annotations but
  touches 4,490 genes, 88.4% of which get at least one changed functional impact — which is what
  matters for gene-based burden tests (located `PMC6084586`).

**Why load-bearing:** this is where the subject stops being a curation debate and becomes a
diagnosis. It also gives the chapter its one unambiguous verdict: the transcript set is a larger
source of variance in variant interpretation than the annotation software, and almost nobody
reports which one they used.

## Section 10 — The clinical settlement: MANE, and the cost of a single answer

What MANE is and what it buys: one representative transcript per protein-coding gene, exon
structures and sequence identical between RefSeq and Ensembl, perfect alignment to GRCh38,
coverage >99% of protein-coding genes (located `PMC9007741`, `PMC11701638`). Why HGVS changed
its guidance from "longest transcript" to MANE — because transcript sequences differed between
RefSeq and Ensembl and between transcripts and the primary assembly, which made the old rule
impossible to apply (located `PMC11660784`). Its predecessors and why they were insufficient:
CCDS covered only coding regions, LRG covered only requested loci (located `PMC9007741`,
Discussion; `PMC3965024`, `PMC2873802` for what LRG was solving).

Then the costs, which the chapter must not skip:
- MANE Plus Clinical exists because MANE Select alone cannot describe all known pathogenic
  variants at some genes (located `PMC9007741`). The single-answer policy had to be broken on
  arrival.
- MANE is anchored to GRCh38. A pipeline still on GRCh37 inherits that build's exon annotation
  and cannot see what MANE added — with a published case in which the MANE Select transcript
  revealed a coding exon missing from GRCh37 and established compound heterozygosity (located
  `PMC13703574`).
- ACMG/AMP already required a reference transcript to be identified and reported (located
  `PMC4544753`); PVS1 requires the consequence to fall in a *biologically relevant* transcript
  or exon, which MANE Select does not guarantee (located `PMC9980257` for the ClinGen SVI
  splicing position; `PMC13547840` for the explicit framing that transcript relevance gates
  PVS1).

**Why load-bearing:** MANE is the field's answer to this chapter's problem, so the chapter is
incomplete without it, and dishonest if it presents it as a solution. The right reading is that
MANE converted an unmanaged disagreement into a managed, versioned, documented one — which is
genuine progress and not the same as being right.

## Section 11 — Expression-aware annotation: the catalogue is not enough, so weight it

pext — proportion expressed across transcripts — computes per-base expression across the
isoforms a variant hits, using GTEx isoform quantifications on top of a VEP/GENCODE/LOFTEE
annotation (located `PMC7334198`, `bio_6d7355cc7517` for the construction). It filters false
positives among predicted LoF variants and gives information orthogonal to conservation; the
immune-pathway example — low conservation, high expression, real coding sequence — shows why one
axis is not enough (located `PMC7334198`). It has entered practice: "low pext", "minority of
transcripts", "weak exon conservation", "last exon" are named flags in a pLoF curation framework
(located `med_27fb9cf06cc1`), and clinical gene papers now plot pext tracks beside exon
diagrams (located `med_ea475c896183`).

**Why load-bearing:** this is the field admitting that a binary catalogue cannot answer the
question the catalogue is used for, and replacing membership with a continuous, tissue-resolved
weight. It is the most important conceptual move in the subject since MANE, and it is the
natural end of the argument that began in Section 1 with the sub-catalogue flags — pext is the
next flag, except it is a number and it is tissue-specific.

## Section 12 — What the catalogues are structurally missing

Not a list of gaps; a claim that the gaps are predictable and correlated.

- **Tissue-restricted and lowly expressed isoforms.** Highly expressed novel transcripts in
  GTEx long-read data were tissue-specific — 55.5% in a single tissue above 1 TPM — which is a
  mechanism for their prior absence, not a coincidence (located `bio_68a8e7ff6c37`). A quarter
  of placental transcripts were unannotated (located `PMC13219539`).
- **Non-European haplotypes.** Ancestry bias in gene annotation, measured by building a
  cross-ancestry catalogue and comparing intron chains against GENCODE v47, RefSeq v110, GTEx,
  ENCODE4 and CHESS (located `PMC12675792`, `bio_5d5580fa7514`). This one is important because
  it shows the bias is in the *evidence base*, so no amount of better curation removes it.
- **Non-coding and ambiguous-coding RNA.** Coding/non-coding classification is itself uncertain
  for a sizeable set of transcripts (located `bio_41fe92df7303`).
- **Anything outside human and mouse.** Only a handful of vertebrate genomes merit manual
  annotation (located `PMC2687780`); non-model catalogues inherit pipeline artefacts, including
  pervasive chimeric mis-annotation (located `PMC12220653`) and evidence-driven splicing biases
  traceable to the pipeline's own metadata (located `bio_9a5627186c85`). Livestock lncRNA
  annotations overlap poorly between NCBI and Ensembl and there is no MANE equivalent (located
  `PMC11835228`, `PMC9114084`). Plants have the same problem with version drift: Araport11 split
  and merged TAIR10 gene models (located `PMC13296998`), and triage of maize models found errors
  in 13% (located `PMC6816542`).
- **New reference sequence.** T2T-CHM13 increases the number of known genes, and its annotation
  was produced by projection (CAT + Liftoff) rather than by curation (located `PMC9186530`,
  `PMC9825462`); LiftOn exists because projection loses things (located `PMC11874971`). An
  annotation on a new assembly is a copy of an old decision, not a new one.

**Why load-bearing:** this is what converts "catalogues disagree" into a usable warning. If the
omissions were random, pooling catalogues would fix them. They are not random, they are
correlated with expression level, tissue, ancestry, biotype and species, and that is exactly the
pattern that makes "not in the annotation" look like a biological result.

## Section 13 — Downstream: quantification, differential expression, single cell

Reference-transcript-based quantifiers assume the reference is the complete set of expressible
sequences, which is false (located `bio_39515ab0703f`, `PMC8892959`, which state the assumption
and the graph-quantification alternative). Consequences: the JCC score was built to flag
transcripts whose abundance estimates are inconsistent with junction coverage, and its
distribution changes with the choice of reference annotation (located `PMC6337739`). Simulated
incomplete and inaccurate annotations degrade expression estimation in a measurable, directional
way (located `PMC4652615`). DE results depend on annotation choice (located `PMC8501603`,
`PMC13763377` — the second is a small proof-of-concept, so it should be cited as a framing, not
a result). Annotation release drift over nine years of Ensembl hg38 is documented, including
newly annotated isoforms with high relative expression (located `PMC12679773`).

Single cell is the sharpest case because the choice is a tool default nobody edits: the standard
3' reference loses reads and genes, and an optimised reference recovers them (located
`bio_1c593d967704`); biotype detection differs systematically across preprocessing workflows
(located `PMC8672463`); adding lncRNA annotation to the reference changes which lncRNAs exist in
your matrix at all (located `PMC12344142`).

**Why load-bearing:** it closes the inheritance argument. The annotation does not only decide
what you can discover and what you can diagnose; it decides the numbers in every expression
table, and in single cell it does so through a default in a vendor pipeline. This is the section
that earns the thesis its "usually invisibly".

## Section 14 — The irreducible conflict, stated as such

Clinics need one transcript, stable, versioned, identical across sites. Research needs
completeness and frequent revision. The 2021 community survey is the primary source for the
demand side — it exists because the clinical and non-clinical communities asked for a
standardised default transcript set and the resources ran a survey to find out what they wanted
(located `PMC8683622`). The chapter should end on the structural point rather than a synthesis:
these requirements cannot both be satisfied by one list, the field's response has been to ship
many lists in one file, and the result is that the choice is made by whoever wrote the tool's
default.

**Why load-bearing:** it is the claim the chapter can defend that nobody else states plainly, and
it explains the whole apparatus of Section 1 — Basic, Comprehensive, Primary, Select, Plus
Clinical, canonical, principal, TSL — as a consequence rather than as trivia.

---

## Deliberately excluded, with reasons

- **Full history of gene-count estimates.** Interesting, settled, and tells the reader nothing
  about how a catalogue is made. One sentence from `PMC6100717` is enough.
- **Per-catalogue release-note tables.** Transcript counts per GENCODE release are the kind of
  minutiae that look like evidence. Two numbers, chosen to show the gap between policies, beat
  twenty that show drift.
- **Tool-by-tool descriptions of assemblers** (StringTie2, FLAIR, TALON, IsoQuant, Bambu,
  ESPRESSO, LRAA). They belong in a long-read methods chapter. This chapter needs only that
  ~50 of them were benchmarked and none won (`PMC11543605`).
- **Pseudogene and repeat annotation specifics.** Real, but a chapter of its own.
- **Immunoglobulin/TR and HLA special-casing.** Genuinely a policy exception, but the payoff is
  small relative to the space; one clause in Section 12 at most.
- **The ENCODE "80% functional" controversy as a controversy.** Section 3 needs the boundary
  problem, not the fight.

## Where I expect the corpus to be thin

- A primary source quantifying **release-to-release identifier instability** (retired `ENST`
  IDs, version bumps per release, HGVS coordinate shifts). `PMC12679773` is adjacent, and
  `PMC5267466` gives the clinical consequence. **expected, not found** for a direct study.
- A single primary source for **GENCODE's written curation guidelines** rather than a paper
  describing them. **expected, not found.**
- A clean worked case where a **named patient's diagnosis turned on catalogue choice** and not
  on build or on a cryptic exon. `PMC13703574` is build-plus-MANE; the pseudoexon literature
  (located `med_fab8675f75f5`, `PMC7549584`) is about variants in regions no catalogue models,
  which is adjacent but not the same claim. Worth one more search in Phase 2.
