# R2 — What the field itself treats as the problems in transcript annotation catalogues

**Phase 1 outline. Written before reading `chapters/09-catalogs.qmd` or `research/09-catalogs.yml`.**
Angle: not "what should a chapter contain" but "what does the literature state as the live
problems, the settled decisions, and the practical costs — and what would a working
transcriptomicist be annoyed to find missing."

Bias of this pass, declared: I deliberately weighted perspectives, consortium/standards
documents, and practice sources (clinical lab behaviour, pipeline and device defaults,
browser defaults) over primary papers reporting a number. I also deliberately looked for
disagreements the field has **closed**, because the records in a project like this tend to
accumulate open tensions.

Tags per item: **[open]** / **[settled]** / **[settling]**; and kind:
**[review-stated]** (a perspective names it as the problem), **[standard]** (a consortium
document states the rule), **[practice]** (what labs, pipelines, devices or browsers
actually do), **[history]** (explains why things are as they are).

Every source below is one I opened and read in this pass. Line numbers are from
`paperclip cat --full /papers/<id>/content.lines` (or `/fda/<id>/content.lines`).

---

## Tier 1 — a chapter on this subject is incomplete without these

### 1. The two-catalogue structure is a deliberate design, not an accident [settled] [history] [review-stated]

GRC defines the assembly and submits it to INSDC; **GENCODE and RefSeq annotate the same
genome in parallel**, and Zerbino/Frankish/Flicek say why: "This two-pronged effort serves
to stimulate research by providing a point of comparison." CCDS then reconciles the coding
regions; HGNC assigns one gene name across both sets; dbSNP/Ensembl map variants; Ensembl,
UCSC and NCBI distribute.

- `PMC7116059` L48–L50 (Annu Rev Genomics Hum Genet 2020), Figure 2 at L84.
- Load-bearing because the whole "how they disagree" discussion is misread as a failure of
  coordination unless the chapter first says the duplication is intentional. It also gives
  the chapter its cast of institutions in one paragraph.

### 2. Manual curation is the thing that cannot yet be replaced — and there is a community assessment that proves it [settled] [history]

HAVANA's first-pass manual annotation of the human genome took **~13 years**. EGASP (2006,
ENCODE pilot regions, 1% of the genome) found the best automated pipelines broadly
recovered manually annotated *loci* but **all** methods failed to reproduce the manually
determined exon–intron structures, worst where transcripts were alternatively spliced.
RGASP repeated the exercise on RNA-seq and **no method reached the quality of the earlier
Sanger-cDNA-based pipelines**; the authors call the short-read-to-long-transcript assignment
problem "insurmountable". GENCODE today is ~100% of protein-coding loci and ~95% of
transcripts at protein-coding genes manually annotated; RefSeq by contrast had **~45% of
transcripts computationally annotated** in NCBI *Homo sapiens* Annotation Release 106.

- `PMC7116059` L26 (13 years), L27 (EGASP), L31 (RGASP).
- `PMC5448149` L111–L113 (who curates; GENCODE manual fraction), L112 (RefSeq 45%),
  Table 3 at L99–L110 (automatic vs manual, feature by feature).
- `PMC1810551`, `PMC1810546` (EGASP papers, located, not read).
- Load-bearing: this is a *settled* disagreement with a published bake-off behind it, and it
  explains why only two genome-wide manual catalogues exist. Without it, "who builds them"
  reads as an org chart rather than a cost structure.

### 3. RefSeq and GENCODE are built on different data models, and that is the root of most disagreement [open] [standard] [practice]

RefSeq transcripts are curated **independently of the genome, from the mRNA sequence
alone**, then aligned — so some RefSeq transcripts do not perfectly match the reference
assembly. GENCODE models are built **on** the genome. RefSeq's model-predicted set (XM_,
XR_, XP_) is released as an adjunct to the manually curated NM_/NR_/NP_ set and is not
further curated. GENCODE's corresponding decision was to **not** adopt short-read assembly
sets (FANTOM CAT, MiTranscriptome) into the reference at all.

- `PMC5448149` L112 (RefSeq annotated from mRNA, mapping difficulty).
- `PMC12047247` L28 (XM/XR/XP as adjunct; why FANTOM/MiTranscriptome were not adopted).
- `PMC9007741` L10 ("differences in curation timing, methodology and interpretation of
  evidence in data-poor genomic regions"; "a few RefSeq transcripts do not perfectly match
  the reference genome sequence").
- Load-bearing: a chapter that explains disagreement only by "different evidence thresholds"
  has missed the mechanical cause. It also explains why mapping a reported variant onto the
  genome can fail.

### 4. The size of the disagreement, quantified — and its anatomy [open→settling] [review-stated]

- **MANE's own starting point:** on GRCh38 as of May 2018 the GENCODE and RefSeq pipeline
  picks were identical for only **14%** of protein-coding genes; **73%** differed only in
  UTRs; **11%** differed in CDS. To reach end-to-end identity, **94%** of the chosen
  transcripts had to be updated (86–88% of updates in UTR; 1.5–1.8% changed the CDS,
  usually the start codon). (`PMC9007741` L16, L25, Table 1 at L27–L33.)
- **Three-way, 2025:** merging GENCODE v45 + RefSeq + UniProtKB gives 21,871 coding genes;
  19,268 agreed by all three; **2,603 (~12%, almost one in eight) have different coding
  status in at least one set**. Anatomy of those 2,603: readthrough genes 669 (25.7%),
  tagged pseudogene elsewhere 484 (18.6%), IG/TR fragments 429, antisense 239, lncRNA 217,
  retrovirus-derived 72, intergenic 114, UTR ORF 90, intronic 84.
  (`PMC12462614` L7, L45, L47, L48.)
- **lncRNA, where there is no consensus at all:** RefSeq 17,948 · GENCODE 19,933 ·
  FANTOM CAT 27,919 · LNCipedia 56,946 · miTranscriptome 58,648 · NONCODE 96,411 ·
  LncBook 95,243 (late 2022). (`PMC10055485` Table 1 at L76–L85.)
- Load-bearing: these are the numbers a reader will want and they are *not* interchangeable
  — 14% is agreement between two automated picks, 12% is three-way disagreement about
  coding status, and the lncRNA spread is a fivefold disagreement about existence.

### 5. The disagreement has a **stated mechanism** for lncRNAs: manual curation vs automatic inclusion [settled] [review-stated]

Guigó states it plainly: the GENCODE-vs-NONCODE gap "originate[s] from the stringent manual
curation in GENCODE, compared with NONCODE, which automatically includes RNA-seq-derived
computational models." Zerbino et al. generalise: "different resources have different
criteria for annotation, making direct comparison difficult." Zerbino's Table 1 gives the
actual evidence requirement per biotype — protein-coding needs transcription + terminal
(CAGE/polyA) + protein homology + proteomics/Ribo-seq + conservation; **lncRNA needs only
transcription + terminal data**; pseudogenes are annotated on protein homology alone; IG/TR
come from IMGT.

- `PMC10435374` L22; `PMC7116059` L41, Table 1 at L88–L96.
- Load-bearing: it converts "the catalogues disagree" into "they disagree *because* the
  evidence gate for lncRNA is one data type wide." That is the sentence the chapter needs.

### 6. The inclusion rules, in the words of the people who apply them — and the fact that they are probability judgements, not thresholds [open] [standard]

- GENCODE on isoforms: "we have to date pursued a **permissive annotation policy** regarding
  isoforms, whereby alternative transcripts will generally be annotated as coding where the
  translation appears to be mechanistically plausible… we are often essentially certain that
  a given gene is protein-coding, but substantially less confident in assessing the true
  complement of isoforms." (`PMC11701607` L100.)
- Two worked cases of the rule being a judgement: **MYH16**, a long-standing pseudogene, is
  now protein-coding on the balance of probability (modulated, 5'-truncated CDS, 36 unique
  peptides) — "we make decisions in this regard not as an appeal to certainty rather as to
  how we assess the balance of probability"; **URAD** stays protein-coding despite the
  pathway being absent in humans and no protein evidence, because of "the philosophical
  difficulty in proving that a gene has no function." (`PMC11701607` L104–L105, L107.)
- Operational biotype rules in their crisp form: NMD = CDS ends >50 bp from a downstream
  splice site; "novel coding" = shares >60% length with a known RefSeq/Swiss-Prot CDS;
  bidirectional promoter = TSSs within 200 bp on opposite strands; polymorphic pseudogene =
  broken by an SNV/indel but translated on other haplotypes. (`PMC5448149` Table 2,
  L57–L82.)
- MANE's rule made concrete: conservation (PhyloCSF) **and** expression. *MEN1* — an
  alternatively spliced exon excluded for low expression and no constraint; *TSC2* — an exon
  included despite lower expression because it is constrained. (`PMC9007741` L17–L18.)
- Load-bearing: "inclusion rules" is the chapter's subject, and the rules are mostly not
  numeric cut-offs. A chapter that presents them as thresholds will be wrong in kind.

### 7. The two-sided cost of comprehensiveness, which is the field's central unresolved design question [open] [review-stated]

Monzó, Frankish & Conesa lay out both sides explicitly:

- **For comprehensive:** maximises correct read-to-gene assignment for gene-level analysis;
  LRGASP showed reference-*guided* tools found far more transcripts than reference-free ones,
  so a complete reference feeds back into discovery; comprehensive annotation surfaces deep
  intronic variants that pipelines would otherwise not consider. (`PMC12047247` L29–L30.)
- **Against comprehensive:** annotating multiple CDSs in different frames means "the same
  variant being called as synonymous, nonsynonymous or as a loss-of-function variant"
  depending on which transcripts are annotated; and comprehensiveness "may hinder accurate
  isoform-level quantification by causing over-dispersion of counts between structurally
  similar isoforms, or even assigning reads to rare isoforms not expressed in the analyzed
  sample." (`PMC12047247` L31–L32.)
- And there is **empirical evidence on the against side that is easy to miss**: against SEQC
  ground truth (>800 qPCR-validated genes, titration ratios, microarray), the *conservative*
  RefSeq annotation quantified better than the comprehensive Ensembl one, and "the recent
  expansion of the RefSeq annotation has led to a **decrease** in its annotation accuracy."
  (`PMC8969366` L12, L14.) Isoform prefiltering improves differential transcript usage
  (`PMC4729156`, located, not read).
- The authors' own resolution: **capture everything, label everything, let users subset** —
  "a goal for reference annotation should be to capture everything… If the transcript set is
  maximally inclusive… then it must be maximally labeled." With the historical argument for
  it: NMD transcripts, retained introns, pseudogenes and non-coding transcripts were all
  annotated before anyone knew what they were for, and all turned out to matter.
  (`PMC12047247` L35–L38.)
- Load-bearing: this is the one genuinely open question, the field has articulated both
  horns, and there is a measurement against the inclusive side. A chapter that only says
  "more complete is better" is taking a side the literature has not taken.

### 8. The filtered sets are the actual interface, and the default changed [settled] [practice] [standard]

A reader's practical question is "which file do I download," and the answer is a named
subset: GENCODE **Comprehensive** / **Basic** (full-length CDS only) / **Primary** (new),
**MANE Select** / **MANE Plus Clinical**, **APPRIS principal** (TRIFID), with **TSL** "in
the process of being superseded." GENCODE Primary = MANE Select + MANE Plus Clinical + a
minimal set of extra transcripts with highly expressed exons/junctions (recount3) or
PhastCons/PhyloCSF-supported CDS; it averages **~2 transcripts per protein-coding gene** and
**is now the default annotation view in the UCSC and Ensembl genome browsers**. The WEE1
worked example: 10 models, 6 coding, Basic shows 4; partial-CDS, NMD and retained-intron
models are excluded.

- `PMC11701607` L119–L122, Figure 2 at L120; `PMC12047247` L37 (the subsets enumerated, and
  called "somewhat naive… the beginning of the possibility rather than an end point").
- `PMC4502323` L11, L13: GENCODE Comprehensive is richer in alternative splicing, novel
  CDSs, novel exons and genomic coverage; **GENCODE Basic is very similar to RefSeq**;
  recommendation is Comprehensive for discovery, Basic for interpretation.
- Load-bearing twice over: it is what a working transcriptomicist actually chooses, and the
  browser default change is a settled practice shift a literature-only pass will not notice.

### 9. What the choice costs in variant annotation — with the numbers [settled] [practice]

- **Transcript set:** only **44%** agreement on putative loss-of-function variants between
  RefSeq and Ensembl transcript sets (Annovar, 80M variants); 79% for LoF+nonsynonymous;
  83% for all exonic. (`PMC4062061` L12, L14: "Variant annotation is not yet a solved
  problem.")
- **Software, same transcripts:** Annovar vs VEP on the same Ensembl transcripts agreed on
  only **65%** of LoF variants, 87% of all exonic, with splicing variants the worst
  category. (`PMC4062061` L12.)
- **GENCODE vs RefSeq specifically:** large differences, "predominantly confined to
  non-coding transcripts and UTR sequence, with at most ~30% of LoF variants annotated
  discordantly." (`PMC4502323` L11.)
- **And the variant's *name* is discordant too, independently of the transcript:** across
  SnpEff/VEP/Variation Reporter against a curated 126-variant truth set, 80–90% accuracy for
  coding and 50–70% for protein descriptors; >99.5% exact concordance with ClinVar for SNV
  syntax but <90% for non-SNVs; <15% for COSMIC insertions. (`PMC5267466` L11, L13.)
- **The dominant source of false LoF calls is annotation error itself:** reference sequence
  and gene annotation errors accounted for **44.9%** of candidate LoF variants in NA12878;
  reannotation found 243 gene-model errors, 47 of which moved protein-coding → pseudogene.
  (`PMC5448149` L85.)
- Load-bearing: this is the hardest available evidence that the choice has a cost, and the
  last item inverts the usual framing — annotation is not a neutral lens on variants, it is
  the leading cause of the false ones.

### 10. What a clinical laboratory actually does, measured [settled] [practice]

The Ensembl 2018 survey (788 respondents, 32 countries, 285 clinical / 503 non-clinical) is
the only hard data on this and it is full of things a chapter would otherwise guess wrong:

- Clinical respondents reported using **RefSeq 73% vs Ensembl/GENCODE 24%**, and
  **GRCh37 71% vs GRCh38 19%**; LRG 27% clinical vs 4% non-clinical. Non-clinical was split
  roughly evenly on both axes. (`PMC8683622` L32–L33.)
- Clinical and research communities want *different* transcripts: clinical prefers the
  transcript covering the most clinically relevant variants (64%); non-clinical prefers the
  most abundant (75%, 68%). (`PMC8683622` L25.)
- **Stability is not the priority people assume:** only <10% prioritised "the sequence never
  changes"; 6% chose "never update." The top priority was that the transcript matches the
  reference assembly (48%). (`PMC8683622` L29, L38.)
- 77% would not use a single transcript for *interpretation*; clinical preference is to
  report on the primary transcript *and* the affected transcript. (`PMC8683622` L31.)
- Where the literature leaves it unclear, labs pick by **length or date of first
  appearance**. (`PMC10055485` L57; `PMC9007741` L11.) The ACMG recommendation of "the
  longest transcript" is itself ambiguous about longest-CDS vs longest-including-UTR, and the
  two differ for ~30% of genes (`PMC9579139` L117, located and read in search output only).
- Published variant reports commonly omit the transcript and the version, and use legacy
  numbering (CFTR del-508, BRAF V600E). (`PMC8683622` L16.)
- Load-bearing: the chapter's claim about "what the choice costs downstream" is otherwise
  abstract. This is the measurement, and the stability result is counter-intuitive enough
  that a chapter is likely to assert the opposite.

### 11. MANE: what the rule is, what it is *not*, and the collaborations it retired [settled] [standard]

- MANE Select for **97% (18,584)** of protein-coding genes at v0.95, including all ACMG SF
  v3.0 genes and >99% of 3,803 curated disease genes. MANE Plus Clinical: 55 genes at v0.95,
  64 by GENCODE v47. (`PMC9007741` L20, L22; `PMC11701607` L122.)
- Its measured effect: MANE Select matched both the gnomAD canonical **and** the most-used
  ClinVar submission transcript for only **62.3%** of reviewed disease genes — i.e. before
  MANE, 37.7% of these genes were being reported against different transcripts in the two
  resources clinicians look at. (`PMC9007741` L36.)
- **Lineage, and a closure:** CCDS (2005, coding regions only, no UTRs) → LRG (2008, stable
  sequences for a limited clinical gene set) → MANE (2018, end-to-end, all coding genes,
  exact GRCh38 match). **LRG expansion has been stopped**; MANE is recommended over LRG; and
  **HGVS now recommends MANE transcripts** in its reference-sequence guidelines.
  (`PMC9007741` L42.)
- **Its own stated limits:** protein-coding only (no non-coding genes); excludes
  mitochondrial genes and ribosomal-slippage genes such as PEG10; some genes unmatched
  because of errors in the GRCh38 primary assembly (ABO, FUT3, MUC1, ORAI1, POLR2A, SHANK3);
  MANE Plus Clinical only covers P/LP variants that labs have *publicly deposited*, so it
  inherits the data-sharing bias; and explicitly "Selection of one transcript does not imply
  that the rich biology of the human genome can be reduced to one transcript at each locus."
  (`PMC9007741` L44–L45.)
- Load-bearing: MANE is the single clearest case in this subject of a disagreement being
  *closed*, and its caveat list is the honest answer to "so is the problem solved."

### 12. The GRCh37 trap, which is where the clinical standard and clinical practice collide [open] [practice] [standard]

MANE is GRCh38-only **by design**. GENCODE annotation is updated only on GRCh38 (a UCSC
liftover to hg19 is produced per release, but MANE is not available there). GRCh37 and
GRCh38 differ in coordinates, in which genes exist, in gene symbols and in exon–intron
structures, "and there is no standard way to translate coordinates between genomes without
creating artifacts." Transcripts mapped from MANE to GRCh37 have sequence differences for
~5% of genes. MANE's authors: "Failure to transition could cause discordance in variant
identification… making variant interpretation vulnerable to outdated or incomplete genome
annotation."

- `PMC9007741` L46; `PMC11701607` L124; `PMC8683622` L40; `PMC10055485` L61.
- **And it is not hypothetical.** The FDA PMA summary for TruSight Oncology Comprehensive
  (P230011) specifies alignment to **hg19**, annotation by RefSeq via Nirvana, with a
  **static, non-updatable** annotation database for the companion-diagnostic and TMB outputs
  and an updatable RefSeq only for the non-claim tumour-profiling output; RNA splice variants
  are called by comparing junctions "against a database of known transcripts and a splice
  variant baseline of non-tumor junctions." (`/fda/fda_d5245f767e6b/content.lines` L67, L69,
  L72, L77, L79; metadata: P230011, 176 pages.)
- Load-bearing: this is the item I most expect a records-driven pass to miss, and it is the
  sharpest available answer to "what does the choice cost." A regulated device's definition
  of an abnormal splice event *is* an annotation release, deliberately frozen, on a
  superseded assembly. A chapter that presents annotation as a scientific resource and not
  also as a regulated dependency is missing half the story.

### 13. The catalogue is not stable, and net counts hide the churn [open] [review-stated] [practice]

- GENCODE 41 → 47 (Apr 2022 → Oct 2024), human: protein-coding genes 19,370 → 19,433 and
  coding transcripts 167,599 → 170,270 — but **lncRNA genes 19,095 → 35,934 and lncRNA
  transcripts 54,291 → 191,106** (a ~3.5-fold jump), driven by CLS3/TAGENE (+140,000 human
  and +132,000 mouse novel lncRNA transcripts from capture long-read sequencing over 300,000
  targeted regions and 1.5 billion reads). Mouse lncRNA transcripts 25,419 → 156,135.
  (`PMC11701607` Table 1 at L85–L93, L96.)
- **Churn is invisible in those totals:** "over 37 000 existing models have been modified for
  human and mouse combined in the last two years… close to a quarter of human and mouse
  protein-coding genes, lncRNA genes or pseudogenes that existed… two years ago have been
  modified in some way." (`PMC11701607` L83.)
- Counts move **both ways**: three recent Ensembl/GENCODE releases had 33 protein-coding
  additions and 48 removals in human, 80 additions and 188 removals in mouse.
  (`PMC7116059` Figure 4 at L86.) GENCODE's coding count fell for 20 years mainly by
  retiring early ab initio predictions. (`PMC11701607` L101.)
- Ensembl hg38, 2014–2023: total genes 58,812 → 62,710 but **not monotonically** (2016
  dropped); protein-coding 19,953 (2014) → 19,825 (2015) → 19,961 (2016) → 19,828 (2017) →
  20,048 (2023). One gene, *PCBP1-AS1*, carries 296 annotated isoforms. Of isoforms new
  between 2019 and 2023, 2,054 were expressed in cerebellar hemisphere, and "for many genes
  the relative expression of the 'new' isoforms was much greater than the previously known
  isoforms." (`PMC12679773` L11.)
- Format and tracking: GFF3's flat structure records no provenance; gene merges, splits and
  ID reassignments appear to a diff as wholesale replacements, so annotation versions cannot
  be computationally compared; GRCh38 has had 14 non-coordinate-changing patches and
  **GRCh39 is indefinitely postponed**; GRCm38 → GRCm39 forced MGI to remap everything.
  (`PMC13331350` L13, L25–L26, L29, L39; `arx_2202.07782` located, not read.)
- Release cadence, for the practical reader: GENCODE up to four releases/year, changes
  published within 24 h via a track hub; CCDS at least annually; stable IDs change only when
  structure changes. (`PMC11701607` L129; `PMC5448149` L116.)
- Load-bearing: "the newly added isoforms are often the dominant ones" means an old
  annotation did not merely omit transcripts, it attributed their expression to the wrong
  model. That is the version problem stated as a measurement rather than a caution.

### 14. Most of the tree of life has no reference catalogue at all [open] [practice] [review-stated]

- As of Dec 2024, NCBI had annotated **1,101 of 9,651** metazoan reference genomes and
  **169 of 1,913** flowering-plant reference genomes — **<50%** of its hosted eukaryotic
  reference genomes and **<20%** of all eukaryotic genomes; and submission requires a
  chromosome-level assembly *plus* RNA-seq for that species. "It is hard to imagine that it
  will keep pace." (`PMC12047660` L10.)
- So outside human/mouse the catalogue is something you build: ab initio HMM
  (AUGUSTUS/BRAKER1-3), RNA-seq assembly (StringTie, Scallop + TransDecoder), or annotation
  transfer (TOGA, Liftoff, Comparative AUGUSTUS, CAT). TOGA, BRAKER3 and StringTie were the
  consistent top performers across 21 species; **liftover degrades with divergence from the
  source**, badly in monocots. (`PMC12047660` L9, L54, L59; `PMC6028123` CAT, located.)
- Two consequences a chapter should state: **7 of 12 methods predict protein-coding genes
  only** (no ncRNA, no UTRs), so most non-human annotations are coding-only and 3'-UTR-poor
  (`PMC12047660` L56–L57) — which is exactly why 3'-biased single-cell protocols lose reads
  on them; and **errors in automatic predictions propagate across genomes** because
  annotations are projected from one species to the next (`PMC10435374` L41).
- Automatic pipelines systematically fail on the same classes: selenoproteins (UGA recoding),
  U12 introns, short/intronless/antisense/chimeric transcripts, pseudogenes, bicistronic
  genes, non-canonical splice sites, very short exons. (`PMC10435374` L40–L41;
  `PMC10055485` L36.)
- Scale, for proportion: ~10,000 of ~2 million known eukaryotic species sequenced by end
  2022 (0.5%); Guigó's hierarchical proposal is whole-body single-cell long-read atlases for
  one species per ~300 eukaryotic classes, bulk long-read per ~1,500 orders, tissue
  long-read per ~13,000 families, short-read per ~200,000 genera. (`PMC10435374` L32–L34.)
- Load-bearing, and the item I would be most annoyed to find missing. Almost everything else
  in this subject is a human-genomics story; a book on isoform biology across the tree of
  life cannot describe annotation as a thing that already exists.

---

## Tier 2 — should be present, at a paragraph or an example

### 15. The gene-count history, including the disagreement that turned out not to be one [settled] [history]

50,000–100,000 (1980s) → 30,000–40,000 (2001 drafts) → 20,000–25,000 → <20,000; GENCODE 41:
19,370; GENCODE 47: 19,433; Amaral et al. "stabilizing around 19,500." The part worth the
space is the **resolution**: EST-based estimates (60,000–120,000) and
conservation-based estimates (28,000–34,000) looked irreconcilable but "this discrepancy…
was only apparent because these estimates were unknowingly counting different molecular
entities" — genes vs transcripts, coding vs non-coding. "The paradox… illustrates how
difficult it is to make sense of experimental data without the appropriate conceptual
framework."
- `PMC10435374` L15; `PMC10055485` L33, L73; `PMC11701607` L101; `PMC6100717`,
  `PMC6101605`, `arx_1312.7111` (located, not read).
- Load-bearing as *history that explains the present*: the same confusion between counting
  loci and counting transcripts is live again in the lncRNA numbers.

### 16. Transcript-count disagreement, and how little of it is the "main" isoform [open] [review-stated]

GENCODE: ~60,000 genes / ~250,000 transcripts, of which >19,000 genes and ~89,000 transcripts
coding; RefSeq reports a similar gene number but only **~155,000 transcripts**. Of GENCODE
v41's ~250,000 transcripts, only ~19,000 (**8%**) may correspond to major protein isoforms.
- `PMC10435374` L20, L45.
- Pairs with item 7: the reduced representation is where most of the biology is claimed to be.

### 17. The "which transcript is principal" question is largely settled for coding genes [settled] [standard]

APPRIS principal and MANE Select agree on the main transcript in ~95% of coding genes; their
isoforms agree with the main proteomics isoform in 95%; principal-transcript exons are under
purifying selection while alternative-transcript exons are not; and MANE/APPRIS reference
transcripts capture **99.9% of PubMed-supported pathogenic variants**. "All analyses found
that there were no significant differences between APPRIS principal and MANE Select
transcripts."
- `PMC12462614` L39; `PMC9486585`, `PMC9579139`, `PMC4053754` (located; PMC9579139 read via
  search excerpt only).
- Load-bearing as a **balance** item: this is the strongest evidence that the single-transcript
  convention, much criticised, mostly works for its stated purpose. A chapter that presents
  "canonical transcript" purely as a hazard is one-sided.

### 18. The gene itself stops being countable [open] [review-stated]

Classical definition — a gene is the union of overlapping transcripts at a locus, neighbours
separated by a gap — breaks under deep long-read data: "annotations are approaching a point
at which read-through transcription events will begin to unite nearly all pairs of
neighbouring genes… the result could be a single 'super gene' on each chromosome, which is
clearly not a useful abstraction." Guigó: transcripts "may rather form a transcriptional
continuum and be intrinsically uncountable," the gene/pseudogene and coding/non-coding
distinctions are "partially artificial," and the same transcript can act as both. And it is
already operational: readthrough genes are 25.7% of three-way coding disagreements, and
GENCODE plans to reclassify readthrough genes as not coding — which will remove many of the
disagreements.
- `PMC10055485` L48; `PMC10435374` L28–L30; `PMC7116059` L65–L68 (read-through and the
  lncRNA locus merge/split problem; "incorrectly merging annotations has downstream
  ramifications for… locus-level expression quantification"); `PMC12462614` L48, L54.

### 19. Ribo-seq ORFs: a standards process, and a catalogue design decision driven by user behaviour [settled] [standard]

Community roadmap consolidated 8,805 Ribo-seq ORF sequences from seven studies onto a fixed
Ensembl release as "a pragmatic interim solution"; GENCODE's consensus catalogue now holds
7,264 human Ribo-seq ORFs, of which **just 10** have been annotated as new protein-coding
genes. PhyloCSF shows few are constrained as CDS within mammals; proteomics support is low;
GENCODE **does not** annotate a Ribo-seq ORF as a new coding gene on immunopeptidomics
evidence alone. The design decision worth quoting: GENCODE, UniProt and HGNC agreed to
annotate protein-coding uORFs/intORFs/dORFs as **genes distinct from the known protein at
the same locus**, explicitly because "many users — and in particular large clinical projects
— commonly choose to work with one or few transcript models per gene," so a merged
annotation would get them filtered out.
- `bio_12f0efcd6fff` L73, L75–L76, L96, L99; `PMC11701607` L109–L112; `PMC13010147`
  (located, not read).
- Load-bearing: the only clean example in this subject of the catalogue's *shape* being
  chosen to survive what downstream users do to it.

### 20. Annotation determines what gets studied, and what gets named [settled] [practice] [history]

"Representation in reference annotation databases maximises visibility, and the importance of
this cannot be overstated." The same small protein was published as MTLN, MOXI, MPM and LEMP
before HGNC settled on MTLN; the mouse one as Myomixer, Myomerger and Minion before MYMX. And
there is a structural bias in catalogue growth: "it is more rewarding to find new coding
genes than it is to demonstrate that predicted coding genes do not produce proteins," and it
is not possible to prove an ORF does not code — so only a few groups ever work on removal,
and the removals they propose do land (of 2,001 potential-non-coding genes flagged in 2014,
908 were withdrawn or reclassified; of 2,278 flagged in 2018, 379 since reclassified).
Up to ~3,000 currently annotated coding genes may be misclassified.
- `bio_12f0efcd6fff` L73; `PMC12462614` L7, L13, L14; `PMC9664783`, `PMC7073466`,
  `PMC9877250` (HGNC/ncRNA naming, located, not read).

### 21. Incompleteness with named clinical casualties [open] [practice]

Concrete harms, which are more use than a general caution: a false-negative diagnosis from
**missing exons in a CDKL5 transcript**, resolved by WGS after reannotation; a **Dravet
syndrome** diagnosis made only after reannotation of an *SCN1A* isoform revealed a missing
poison exon; and the reverse direction — truncating variants in *BRCA1* exons 9 and 10,
previously called pathogenic, reassessed as probably not conferring increased risk once
native alternative splicing at the locus was understood. Exome panels are "snapshots of
sequence at a particular point in time," so variants in not-yet-annotated exons are
undetectable; "clinicians do not consider unannotated exons as candidates for
interpretation"; capture bait and primer design depend on annotated exon boundaries, and
GENCODE is embedded in the two most widely used commercial WES kits.
- `PMC10055485` L54–L55; `PMC5448149` L115, L141–L143; Table 4 at L133–L140 (including
  "a biotype conflict in annotation datasets will cause incorrect variant calls").

### 22. Transcript ends are the weakest part of every catalogue, and it is a quantification bug [open] [standard] [practice]

Most models are incomplete at their 5' and 3' ends; incomplete 5' UTRs undermine uORF
annotation and make biotype assignment hard; and "the truncation of 3' UTRs can have specific
consequences for RNAseq quantification based on poly-A priming, **whereby entire genes can
incorrectly show up as non-expressed**." Causes: incomplete reverse transcription giving
wrong 5' ends, post-mortem degradation giving fragmented models and wrong TSSs, oligo-dT
protocols omitting non-polyA and circular RNAs. Fixes in use: CAGE, RAMPAGE, polyA-seq,
PRO-cap + ProCapNet for TSSs; pA-seq + long reads for 3' extensions; MANE Select ends are
computed from these data, and GENCODE's new "promoter window" is a fixed 1,000 bp upstream of
the MANE Select TSS. There is a documented downstream artefact of bad 5' UTRs too:
**false-positive IRESes** in *Hoxa9* and other genes traced to mammalian 5'-UTR annotation
errors.
- `PMC11701607` L114–L116; `PMC10055485` L46; `PMC7116059` L83, Figure 3 at L85;
  `PMC9456764` (located, not read); `PMC12970594` (GeneExt, the non-model 3'-UTR extension
  tool, located, not read).

### 23. The reference annotation is one person's, and not even that [open] [review-stated]

Current human annotation is "biased toward transcripts present in individuals of European
ancestry due to their skewed representation in genomic datasets." Measured: 800M+ full-length
long reads across 43 lymphoblastoid lines from 8 genetically diverse populations show
transcripts from non-European samples are underrepresented in reference annotation, leading
to incomplete characterisation of allele-specific transcript usage; personal genome
assemblies improve transcript discovery over GRCh38. Plus CNV: "the genome of each individual
encodes a slightly different set of genes," some gene-containing CNVs unique to a population
or an individual — so "even with a complete gene annotation of a finished genome, we will have
only one example of the human gene catalogue, one that will not apply to all humans." The
pangenome answer: haplotype-specific annotation is partly projected from the reference, so a
transcript excluded from the reference becomes a false negative on every haplotype, while
one included becomes a false positive on haplotypes that lack it; WASHC1 on T2T-CHM13 appears
to be the real gene with the GRCh38 paralogs potentially pseudogenic; segmental duplications
with CNV and acrocentric p-arms resist computational annotation.
- `PMC10435374` L26–L27; `PMC12675792` L8; `PMC10055485` L62, L75; `PMC12047247` L34, L36;
  `PMC11701607` L124–L125.

### 24. Things a linear annotation cannot represent [open] [review-stated]

circRNAs (need specific library prep; "present challenges to representation in standard
linear genome browsers"), intragenic trans-spliced RNAs (non-collinear splicing, "likely to be
classified incorrectly without specific mapping strategies"), and IG/TR loci, where V(D)J
recombination means "it is therefore difficult to provide a meaningful consensus annotation
of that region" — which is why the three catalogues treat IG/TR fragments differently and why
429 of the 2,603 three-way coding disagreements are IG/TR.
- `PMC12047247` L28; `PMC7116059` L72; `PMC12462614` L23, L50.
- One short paragraph; the point is that some of the disagreement is not about evidence but
  about what the file format can hold.

### 25. Visualisation and usability as a real constraint on catalogue design [open] [practice]

Transcript inflation at a locus "can negatively affect the browsing experience even where
compression options are available… where there are many transcripts it reduces the space on
the screen to display other data tracks." GENCODE names usability as a design driver — "as
the complexity of our resources increases, the natural tendency will be for usability to move
in the opposite direction" — and survey free-text asked for ranking and filtering in browsers
and for flags marking transcripts as computationally predicted, validated, or expert-chosen
as clinically relevant.
- `PMC12047247` L33; `PMC11701607` L118–L119, L127; `PMC8683622` L28.
- Load-bearing lightly: it is the reason the filtered sets in item 8 exist, and "what a genome
  browser shows" is part of the brief.

---

## Where I expect to be able to say less than I would like

Items I judged relevant but could not ground in a source I read in this pass. Recording the
exact queries so Phase 2's "can the corpus support it" is honest rather than assumed.

| Topic | Query run | Outcome |
|---|---|---|
| Pipeline defaults (nf-core, iGenomes, stale bundled annotations) | `search -s papers "pipeline default reference annotation iGenomes outdated nf-core reproducibility RNA-seq workflow"` | No on-topic hits. Nearest usable: `PMC7820846` "Current RNA-seq methodology reporting limits reproducibility" (located, not read). Treat as **not supported** without further work. |
| VEP consequence-picking order / `--pick` / Ensembl canonical as a tool default | `search -s papers "Ensembl canonical transcript VEP default consequence picking pipeline"` | Returned unrelated population-genetics papers. The *fact* that tools each had their own default is supported (`PMC8683622` L42; `PMC9007741` L38), but not the specific picking rules. |
| UCSC knownGene becoming GENCODE-identical | `search -s papers "UCSC genome browser knownGene track GENCODE switch annotation display"` and `"UCSC knownGene GENCODE identical track default gene set browser"` | UCSC browser update papers are in the corpus (`PMC7779060`, `PMC9825520`, `PMC10767968`, `PMC11701590`) but I did not read them. The weaker claim — GENCODE is the default in both Ensembl and UCSC, and GENCODE Primary is now the default view — **is** supported (`PMC11701607` L122, L129). |
| HGVS nomenclature as a standard in its own right | `search -s papers "HGVS nomenclature recommendations reference sequence version variant description"` | `PMC11660784` "HGVS Nomenclature 2024" is in the corpus, located, not read. The MANE-recommendation fact is supported second-hand (`PMC9007741` L42). |
| CCDS primary sources | `search -s papers "CCDS consensus coding sequence database human mouse Pruitt Farrell"` | `PMC5753299`, `PMC3965069`, `PMC3308164` all in corpus, located, not read. CCDS facts above are second-hand from `PMC9007741` L42, `PMC8683622` L38, `PMC5448149` L114. |
| Gene/transcript stable-ID retirement and remapping as a practical hazard | `search -s abstracts "annotation version reproducibility gene identifier stability retired Ensembl stable ID"` | Mostly microarray-era probe-annotation papers. The conceptual version of the problem is supported (`PMC13331350` L29). `PMC3604632` "Where in the genome are we? A cautionary tale of database use in genomics research" located, not read. |
| Frozen consortium annotation versions (GTEx on GENCODE v26, TCGA on v22) | `search -s papers "GTEx v8 GENCODE v26 annotation version frozen consortium reprocessing recount3 TCGA"` | No paper found that states the version-pinning practice directly. `PMC8628444` (recount3) and `bio_7fecb965b946` (GEO reprocessability audit) located, not read. The regulated analogue **is** solid via the FDA document in item 12. |
| Splice-site annotation quality | not searched as such | `PMC11928937` "Conservation assessment of human splice site annotation based on a 470-genome alignment" surfaced incidentally; located, not read. Would strengthen item 6 if needed. |

---

## Yardstick for Phase 2

If the chapter covers Tier 1 items 1–14 with their mechanisms (not just their conclusions),
and touches most of Tier 2, it covers its subject. Items I will treat as the test cases,
because they are the ones a records-driven pass is structurally likely to drop:

- **2** (EGASP/RGASP: a settled bake-off, not an opinion about manual curation)
- **3** (RefSeq curated off-genome — the mechanical cause of disagreement)
- **5** (the *stated reason* lncRNA catalogues differ, and the per-biotype evidence table)
- **7** (the cost of comprehensiveness, with the SEQC measurement on the inclusive side)
- **8** (the filtered sets, and the browser default change)
- **10** (survey data on clinical practice, including the counter-intuitive stability result)
- **12** (GRCh37 + a frozen annotation inside an FDA-approved device)
- **14** (most of the tree of life has no catalogue)
- **17** (the principal-isoform question is mostly settled — the balance item)
