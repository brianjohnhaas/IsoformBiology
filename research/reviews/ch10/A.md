# Review A — claim records against sources, `research/10-variants-qtl.yml`, VAR-001 to VAR-036

Reviewer brief 2. Read-only on the repository. Every one of the 36 records was
opened at its cited lines in the cited document; nothing below rests on a
`search` or `map` summary. 19 distinct documents, all reachable.

Verdicts: **19 `ok`, 17 not `ok`.** None of the 17 is an arithmetic error. Every
number in the block that I could check appears in the cited lines with the
figure the record gives. The failures are, with two exceptions, sentences about
the evidence: a denominator attached to the wrong set, a complement taken over a
union the source never published, an inference contradicted by the same paper's
own results paragraph, an upper bound stated as a projection, and the project's
own cross-source judgement written inside a citable claim.

---

## Four block-level findings, before the table

### 1. The block declares no `tier:` at all — and this is an absence, not 36 failures

`grep -c "tier:"` over the whole file returns 319. Inside VAR-001 to VAR-036 it
returns **zero**. Every later block in the file carries a tier string in `note:`;
the oldest block carries none. This is the same shape chapter 9's oldest block
had.

A later reviewer scoring tiers must read these 36 as *undeclared*, not as
mis-declared. I have not scored any record's tier, because there is nothing to
score. For what it is worth, almost none of these records is about an isoform
being perturbed — they are QTL maps, heritability partitions, method
comparisons, guideline statements and clinical cohorts — so brief 1's three
biology strings would not fit them anyway, and the descriptive form
(`tier: <what was actually done>`) is what this block would need.

Notes generally are nearly absent too: **7 of 36 records carry a `note:` at all,
and 3 of those 7 say only "Claim restated 2026-11-23 to remove an 8-word span
shared with its own audit quote."** No record in the block carries an
independence note, and none declares a shared anchor. Both omissions have
consequences, below.

### 2. Four undeclared shared anchors, all with the declaring side outside the block

SCHEMA permits two records on one `(doc_id, lines)` anchor when the line holds
two findings and the quotes do not overlap, and requires the pair to be declared
**on both records**. I checked every collision in the file that touches the
block:

| anchor | records | quotes overlap? | declared on |
| --- | --- | --- | --- |
| PMC9842386 L41 | VAR-001, VAR-002, **VAR-101, VAR-102** | no — four distinct spans | VAR-101 and VAR-102 only |
| PMC7851174 L27 | VAR-012, **VAR-178** | no | VAR-178 only |
| PMC8059334 L50 | VAR-025, VAR-026 | no | neither |
| PMC11581093 L10 | VAR-020, VAR-021 | no | neither |
| PMC12076812 L21 | VAR-035, **VAR-423** | no | VAR-423 only |
| PMC12076812 L24 | VAR-034, **VAR-424** | no | VAR-424 only |

Every pair is legitimate on the merits — in each case the cited line is a whole
results paragraph and the two records quote different spans and state different
findings. The defect is one-sided declaration, and the undeclared side is always
a record in this block. A reviewer who meets VAR-001, VAR-012, VAR-034 or
VAR-035 first cannot tell a legitimate pair from a double count.

**The asymmetry carries a second cost, which is worse than the bookkeeping.** On
three of these pairs the record outside the block carries the caveat that decides
what the record inside the block may be used for, and the record inside carries
no pointer to it:

- **VAR-102's note** states that the 8.2 per cent must not be placed beside the
  43 per cent or the 23 per cent, because the denominators are nominated genes
  and GWAS associations. That warning governs **VAR-001 and VAR-004**, neither of
  which says anything about it.
- **VAR-178** carries the authors' own attribution of the 52 per cent overlap to
  their own phenotype definition, and says the two "must be cited together or the
  chapter will present a phenotype artefact as a biological result." **VAR-012**
  carries the number with no such signal.
- **VAR-424's note** gives the two subgroup rates behind VAR-034's 11.9 per cent
  and says they differ by a factor of two. **VAR-423's note** supplies the
  denominators behind VAR-035's 93.5 and 98.8 per cent and says the two kinds of
  DNA-only discordance must not be merged — which is exactly what VAR-035's own
  claim does.

### 3. Independence: the block's one explicit "conflict" puts one group on both sides

No record in the block states a byline relationship. I computed the overlaps from
the YAML and confirmed each against the document's own byline line (L2 or L3).

| lineage | records | shared names (confirmed in the documents) |
| --- | --- | --- |
| Li / Pritchard / Gilad, Stanford then Chicago | VAR-005, VAR-013, VAR-023 | Yang I. Li on all three; Knowles and Pritchard on VAR-005 and VAR-013; Gilad on VAR-005 and VAR-023 |
| Yang / Zeng, Westlake and IMB Queensland | VAR-009, VAR-010, VAR-011, **VAR-014** | Shouye Liu, Yang Wu, Jian Yang, Jian Zeng — four names, plus a shared IMB affiliation block |
| GTEx v8 byline | VAR-004, VAR-006, VAR-007, VAR-008, VAR-024, and **VAR-012**, **VAR-031** | Garrido-Martín and Guigó are GTEx v8 co-authors; MacArthur and Montgomery are on both GTEx v8 and Kukurba |

The consequence lands on **VAR-015**, the one record in the block whose topic
field declares a conflict (`CONFLICT - relative trait variance explained by
splicing versus expression`). Its claim sets Connally and colleagues against
"the original LCL sQTL study and the brain sQTL work". But **VAR-014**, which
reports 2.8 per cent of heritability for the splicing-QTL annotation against 13.9
per cent for the expression-QTL annotation, comes from the same four-author
lineage as the brain sQTL work — and its numbers sit on Connally's side of the
asserted dispute, not against it. And **VAR-007** records GTEx v8 inferring a
greater aggregated contribution from expression QTLs, also on Connally's side.
So the block supports one claim about splicing-versus-expression variance
(VAR-005's "roughly on a par") against three that read the other way, one of
which shares a lineage with the record VAR-015 names as the opposition. Detail
under VAR-015.

Separately, the three Li/Pritchard/Gilad records are the block's keystone
(VAR-005), its quantification method (VAR-013, LeafCutter) and its
polyadenylation mechanism class (VAR-023). A chapter sentence counting those as
three independent lines would be wrong.

### 4. Preprint handling is correct but internally inconsistent, and one check cannot see four of these records

Ten records in the block carry `preprint: true`: VAR-004, 006, 007, 008, 014,
020, 021, 024, 027, 028. Two conventions are in use:

- **VAR-004/006/007/008/024** (GTEx v8) and **VAR-014** carry the *preprint*
  DOI and `journal: bioRxiv`/`medRxiv`. For GTEx this is deliberate and
  documented: `research/ALLOCATION.md` lines 198–200 name exactly these five
  records and state that GTEx v8 is held here only as the 2019 preprint. Correct
  as recorded.
- **VAR-020/021** and **VAR-027/028** carry the *journal* DOI with a note saying
  the lines read were the preprint's. Also correct per SCHEMA.

The problem is that `ALLOCATION.md`'s own regeneration snippet for the
"read in one version, cited as another" list filters on
`str(s['doc_id']).startswith('bio_')`. VAR-020 and VAR-021 are `PMC11581093`
and VAR-027 and VAR-028 are `med_0ed2036e6c0d`, so **all four are invisible to
that check**, and none of the four appears in the fifteen-source list at
`ALLOCATION.md` lines 203–209. I ran the snippet restricted to the block to
confirm. This is a gap in the check, not in the records.

One wording point on the GTEx records: `ALLOCATION.md` says the prose must not
describe preprint-only sources as published. VAR-007 and VAR-008 both open with
"GTEx v8's own reading of its enrichment results" / "GTEx v8's own summary of its
results", which reads as the consortium's published paper. The attribution is
accurate to the document; the phrasing is the kind a prose reviewer should see.

The GTEx byline in the records contains "Gaamzon, E. R." and "Segrć, A. V.".
Those are **in the corpus document's own byline at L2** of `bio_f292f4666c1a`, so
the records copy the source faithfully; the typos are inherited and will reach
`references.bib`. Not a record defect, flagged so nobody re-derives it.

---

## Verdict table

| record | verdict |
| --- | --- |
| VAR-001 | ok |
| VAR-002 | number wrong |
| VAR-003 | ok |
| VAR-004 | qualifier lost |
| VAR-005 | scope too wide |
| VAR-006 | ok |
| VAR-007 | qualifier lost |
| VAR-008 | direction wrong |
| VAR-009 | qualifier lost |
| VAR-010 | scope too wide |
| VAR-011 | ok |
| VAR-012 | qualifier lost |
| VAR-013 | qualifier lost |
| VAR-014 | ok |
| VAR-015 | scope too wide |
| VAR-016 | ok |
| VAR-017 | ok |
| VAR-018 | ok |
| VAR-019 | ok |
| VAR-020 | qualifier lost |
| VAR-021 | ok |
| VAR-022 | ok |
| VAR-023 | ok |
| VAR-024 | ok |
| VAR-025 | qualifier lost |
| VAR-026 | ok |
| VAR-027 | source metadata wrong |
| VAR-028 | source metadata wrong |
| VAR-029 | source metadata wrong |
| VAR-030 | ok |
| VAR-031 | ok |
| VAR-032 | cannot check |
| VAR-033 | ok |
| VAR-034 | ok |
| VAR-035 | qualifier lost |
| VAR-036 | ok |

---

## Detail blocks

```
VAR-002  number wrong
  claim says: "more than nine in ten of the candidate causal genes had a
    detectable eQTL in at least one trait-relevant tissue"
  source says: The 91.1 per cent is 134 of 147, and the 147 are only those
    candidate genes that fell within 1 Mb of a GWAS locus for the matching
    trait. L40 gives that step: 147 of the 220 nominated genes, 67 per cent.
    The sentence the record quotes opens "We next looked for evidence that the
    trait-associated variants were also altering the expression of our 147
    genes", so "these genes" is the 147, not the 220. Against the full
    nominated set the figure is 134 of 220, about 61 per cent. "The candidate
    causal genes" is the 220 everywhere else in the block, including VAR-001's
    own claim, so the two records read side by side put 91.1 per cent on the
    wrong denominator.
  lines read: PMC9842386 L40-L41
```

```
VAR-004  qualifier lost
  claim says: "colocalized 43 per cent with a cis-eQTL and 23 per cent with a
    cis-splicing QTL, leaving a majority of loci with no expression explanation
    even in the best-powered multi-tissue resource"
  source says: L133 gives the two proportions separately and nothing more. It
    never reports the union, so no complement follows from the pair; the
    record's own figure_idea says as much ("the published numbers do not give
    the overlap"). The complement is a majority only if "expression
    explanation" means cis-eQTL colocalisation alone, which the sentence's own
    second clause makes unavailable. The same document also argues against
    treating the two as separable at the locus level: L134 reports that
    colocalisation of a cis-eQTL raises the odds of an independent cis-sQTL
    colocalising in that locus (OR 4.27) and the reverse (OR 4.54), and
    concludes the two often mediate the same association. Separately, "the
    best-powered multi-tissue resource" is the project's assessment, not
    something L133 states. The counts themselves are right: 5,385 associations,
    1,167 LD blocks, 87 traits, 43 and 23 per cent.
  lines read: bio_f292f4666c1a L133, and L132, L134 for context
```

```
VAR-005  scope too wide
  claim says: "an early and influential statement of this chapter's central
    argument"
  source says: The document is one line, the abstract, and it supports
    everything else in the claim exactly — Yoruba lymphoblastoid cell lines,
    2,893 splicing QTLs, "most of which have little or no effect on gene-level
    expression", and "These splicing QTLs are major contributors to complex
    traits, roughly on a par with variants that affect gene expression levels."
    Nothing in it speaks to the paper's influence or to its place in this
    book's argument. That clause is the project's own judgement sitting inside
    a sentence a reader will check against a citation, which SCHEMA's third
    kind of note says the book must either own in its own voice or not write.
    Two further things a writer cannot see from this record: the record shares
    its first author and its senior author with VAR-013 and two authors with
    VAR-023, and the record is abstract-only, so how the 2,893 were called is
    not available anywhere in this corpus.
  lines read: 59002764 L1 (abstract-only, correctly declared)
```

```
VAR-007  qualifier lost
  claim says: "GTEx v8's own reading of its enrichment results is cautious"
  source says: The cited line's second half is recorded accurately — the
    relative enrichments were similar, the difference was not significant under
    QTLEnrich and LD-score regression, and the larger number of cis-eQTLs
    discovered is what suggests the greater aggregated contribution. But the
    line opens with the opposite emphasis, and the record drops it: joint
    enrichment analysis of cis-eQTLs and cis-sQTLs shows an independent
    contribution to complex trait variation from both, which the authors call
    consistent with the two sets' limited overlap. The record's topic field
    labels it COUNTERWEIGHT, so it is the record a chapter will reach for when
    it wants GTEx against the splicing argument, and the half of the sentence
    that cuts the other way is not in it.
  lines read: bio_f292f4666c1a L132 (the whole line), L131 for the matched
    enrichment figures
```

```
VAR-008  direction wrong
  claim says: "so finding one tells you little about the other at the same gene"
  source says: The first half of the claim is right: the Discussion does say
    cis-eQTL and cis-sQTL effects on the same gene are typically driven by
    distinct causal variants. The appended inference is contradicted by the
    same paper twice. L134 reports that a colocalised cis-eQTL raises the odds
    of an independent cis-sQTL colocalising in the same locus (OR 4.27,
    p < 10e-16) and the reverse (OR 4.54), and the authors read this as
    multiple regulatory effects for the same gene often mediating the same
    association. L152 itself continues, in the next sentence after the quoted
    one, that the joint complex trait contribution of independent cis-eQTLs and
    cis-sQTLs shows how different variants converge at the gene level on
    similar physiological effects. Distinct causal variants is not the same
    statement as uninformative about each other, and the paper makes the first
    while denying the second.
  lines read: bio_f292f4666c1a L152 (whole line), L134, L132
```

```
VAR-009  qualifier lost
  claim says: "put roughly 61 per cent of sQTLs outside the eQTL map"
  source says: The 61 per cent is (4,377 + 3,405) / 12,794, and all three of
    those are counts of genes — 4,377 overlapping genes with COLOC PP3 > 0.8,
    3,405 sGenes with no eQTL, over 12,794 sGenes. The abstract states it that
    way: 12,794 genes with cis-sQTLs, "approximately 61% of which were distinct
    from eQTLs". The body line is looser and the claim follows the body, so the
    unit becomes sQTLs. The paper reports 1,342,073 unique cis-sQTL SNPs, so
    "61 per cent of sQTLs" is a figure the source does not support and invites
    a chapter to compute on. Two further scope items from the same analysis
    that the record does not carry: the data are 2,865 samples from 2,443
    unrelated individuals, all of European ancestry (L22), and the record's
    "2,865 human brain transcriptomes" is samples, not people. The 12,794 and
    the 4,377 and the PP3 > 0.8 threshold are all correct.
  lines read: PMC9470536 L9, L22, L26
```

```
VAR-010  scope too wide
  claim says: "the keystone modern demonstration that splicing variation
    carries disease risk that expression variation does not"
  source says: The numbers and the method claim are right and well anchored —
    244 trait-associated genes through cis-sQTLs across 12 brain-related
    traits, about 61 per cent not discoverable through the eQTL data, and the
    eQTL data genuinely were generated from the same samples (L26, "an eQTL
    analysis using the same data as above"), which is the strongest part of the
    record. What the lines do not support is the record's assessment of the
    study's standing. As with VAR-005 this is the project's judgement inside a
    citable claim. It also sits badly beside the block's independence picture:
    this record shares four authors with VAR-014, and neither says so. The
    European-ancestry restriction (L22) is absent here as in VAR-009.
  lines read: PMC9470536 L9, L22, L26, L41
```

```
VAR-012  qualifier lost
  claim says: "a multivariate transcript-ratio analysis of GTEx v7 found 52 per
    cent of its splicing QTLs were also expression QTLs for the same gene and
    tissue"
  source says: Both figures are exact and the GTEx v7 attribution is right
    (L18 and L70: the main analyses use the V7 release, 10,361 samples, 620
    donors, 48 tissues with n >= 70). What the record omits is in the same
    sentence pair as the numbers it quotes: the authors call the overlap
    "relatively large", say it departs from some previous studies, and
    attribute it partly to their own phenotype definition, because their sQTLs
    can involve transcriptional termini as well as canonical splicing events.
    That caveat exists in the file only on VAR-178, which declares the shared
    anchor and warns that the two must be cited together or a phenotype
    artefact will be presented as a biological result. VAR-012 carries no
    pointer, and a writer reading the digest will not see VAR-178's note at
    all. The record also shares two authors with the GTEx v8 records it is
    implicitly being contrasted with.
  lines read: PMC7851174 L18, L27, L70
```

```
VAR-013  qualifier lost
  claim says: "A transcriptome-wide association study of rheumatoid arthritis
    run on intron-excision phenotypes named 18 candidate genes, 13 of which the
    same analysis run on gene expression levels did not find - a locus-by-locus
    demonstration that splicing and expression nominate different genes."
  source says: The 18 and the 13 are exact. Three things on the cited line are
    missing. The 18 is explicitly after excluding genes in the extended MHC
    region, and the record's own stored quote contains that parenthesis while
    the claim drops it. The splicing models were trained on GEUVADIS data and
    applied with S-PrediXcan, so the tissue behind the predicted phenotype is
    lymphoblastoid, not synovium or blood from the RA cohort. And the authors
    report their own negative in the same line: no overall enrichment of
    functional categories among either the 18 or the 13. "Locus-by-locus" also
    overstates the design; no locus-level colocalisation was done here, these
    are counts of associated genes from a summary-statistic test. The record
    shares its first and senior authors with VAR-005.
  lines read: PMC5742080 L41
```

```
VAR-015  scope too wide
  claim says: "The literature does not agree on how much trait variance
    splicing explains: ... the opposite emphasis from the original LCL sQTL
    study and the brain sQTL work."
  source says: The quoted ground is verbatim from the source and the record is
    right that these authors set regulatory mechanisms other than cis-eQTLs
    aside: the body at L63 lists non-expression-mediated mechanisms among the
    explanations it concludes are not applicable. Three problems.
    First, the framing sentence is a judgement about the literature as a whole,
    and PMC9842386 cannot be checked for it. Read against the rest of the
    block it is also doubtful: VAR-007 has GTEx v8 inferring a greater
    aggregated contribution from expression QTLs, and VAR-014 puts 2.8 per cent
    of heritability on the splicing-QTL annotation against 13.9 per cent on the
    expression-QTL annotation. VAR-014 shares four authors with the brain sQTL
    work this claim names as the opposing camp, so the asserted two-sided
    dispute has one group on both sides. The one record that genuinely reads
    the other way is VAR-005's "roughly on a par", which is about aggregate
    contribution to complex traits rather than about variance explained — two
    estimands, which is what VAR-102's note at this same document warns about.
    Second, the cell carries a second ground the claim drops: that splice QTLs
    cannot explain the many GWAS associations falling in intergenic regions.
    Third, the anchor is a cell in the right-hand column of Table 3, whose
    caption is L64. A case-correct grep for Splice/Splicing/sQTL across the
    document returns this line and nothing else, so this is the only place the
    paper mentions splicing at all, it carries no citation of its own, and the
    body supports only the generic "non-expression-mediated mechanisms". The
    record does not say its evidence is a table cell.
  lines read: PMC9842386 L63, L64, L67, and a document-wide grep for
    Splice|Splicing|sQTLs
```

```
VAR-020  qualifier lost
  claim says: "attributed an estimated 63 per cent greater share of cancer risk
    SNP heritability to isoform expression than to gene expression"
  source says: The abstract does say exactly this, and the other two figures in
    the claim are abstract-exact too (6,163 against 2,336; 52 per cent more
    independent GWAS loci). But the record anchors only the abstract, and the
    body of the same document gives the two estimates the ratio is built from:
    isoform-level 19.2 +/- 10.3 per cent against gene-level 11.8 +/- 5.7 per
    cent, which the authors there call 62.7 per cent more. Those intervals
    overlap across most of their range. The body also reports that gene
    expression reached a significant mediated proportion for five of the twelve
    outcomes, so the two estimators are not uniformly separated. Nothing in the
    record carries the uncertainty, so a chapter citing it will state a 63 per
    cent improvement that the underlying estimates do not establish. The same
    applies in kind to the 52 per cent, which is likewise a ratio reported
    without its counts in the abstract.
  lines read: PMC11581093 L10 and L25
```

```
VAR-025  qualifier lost
  claim says: "a clinical laboratory projected that 31 per cent of its 16,965
    unique splicing variants of uncertain significance would cross a
    classification threshold"
  source says: The source's projection is bounded: up to 5,200, 31 per cent, of
    the 16,965 unique splicing VUSs *could* reach likely-pathogenic or
    likely-benign with evidence from RNA analysis. The claim turns an upper
    bound into a projection of what would happen. The 93 and 7 per cent split
    is accurately recorded and is a split of the reclassifications, as the
    claim says. Two things for a writer: 4,851 plus 389 is 5,240, not the 5,200
    the same line gives, so the source is internally inconsistent by 40 and
    neither figure should be back-computed; and the one point of evidence is one
    point in Sherloc, this laboratory's own semiquantitative framework, which
    the claim renders as "one supporting-strength point" — a mapping the line
    does not make. The claim's closing sentence, that this describes where
    variants sit relative to thresholds rather than observed RNA results, is a
    genuine strength and is the right place for that guard.
  lines read: PMC8059334 L50, L51
```

```
VAR-027  source metadata wrong
  claim says: (metadata, not claim text) title "Application of the ACMG/AMP
    framework to capture evidence relevant to predicted and observed impact on
    splicing..." with doi 10.1016/j.ajhg.2023.06.002
  source says: The title recorded is the preprint's, and matches L1 of
    med_0ed2036e6c0d. The DOI is the published American Journal of Human
    Genetics record, which the corpus also holds as doc 165536344, and whose
    meta.json title is "Using the ACMG/AMP framework to capture evidence
    related to predicted and observed impact on splicing: Recommendations from
    the ClinGen SVI Splicing Subgroup". Two words differ, not one: "Application
    of" became "Using", and "relevant to" became "related to". So title and DOI
    on this record describe two different strings, and build_bib.py will emit a
    reference whose title does not match its DOI.
    The author field also lists Harrison, S. M. twice and Pesaran, T. twice;
    the document's byline at L2 gives each once.
    The claim's substance holds against both versions: the six codes PVS1, PS3,
    PP3, BS3, BP4 and BP7 are enumerated with their meanings at L15, and the
    absence of a standardised approach is at L18 and in the published abstract.
    One strengthening: the source says the lack of guidance "has contributed to"
    variation in expert-panel specifications, and the claim says it "is why"
    the panels diverged.
  lines read: med_0ed2036e6c0d L15, L18, L2; 165536344 L1 and meta.json
```

```
VAR-028  source metadata wrong
  claim says: (metadata, not claim text) same title/DOI pair and same author
    list as VAR-027
  source says: Identical defect to VAR-027 — preprint title against published
    DOI, and two duplicated author entries. The claim itself is accurate: L55
    states that most technologies, naming conventional RT-PCR and both targeted
    and whole-transcriptome RNA-seq, analyse partial transcript sequences and
    give information on alternative splicing events rather than the complete
    exon structure of alternative mRNA isoforms, and that comprehensive
    long-read RNA-seq data is currently lacking for many disease
    susceptibility genes. "Stated by the guideline subgroup itself" is right.
  lines read: med_0ed2036e6c0d L55, L2; 165536344 meta.json
```

```
VAR-029  source metadata wrong
  claim says: "pathogenic splicing variants detected in fibroblasts have been
    reported as undetected in blood"
  source says: The cited document is a review — Peymani, Farzeen and Prokisch,
    "RNA sequencing role and application in clinical diagnostic", Pediatric
    Investigation 2022 — and the cited line attributes the finding to someone
    else: "Murdock et al.[34] indicated that some pathogenic splicing variants
    detected in fibroblast remained undetected in blood." The record names
    peymani2022rna as the source of a result that document reports at second
    hand, and CONTRIBUTING.md line 183 says not to cite a review for a primary
    finding. The claim's "have been reported" is honest about the result's
    status, but the citation a reader follows lands on the review, not on
    Murdock.
    The same line also carries the quantitative context the claim omits while
    asserting that tissue choice determines whether an assay can see a variant
    "at all": blood covers about 50 per cent of OMIM genes, and muscle biopsy
    and fibroblast about 70 per cent.
  lines read: PMC8960934 L36, L1-L3
```

```
VAR-032  cannot check
  claim says: "the PAM50 signature was retrained on a 50-gene counting platform
    for formalin-fixed material"
  source says: At the cited lines I can confirm the rest of the claim and not
    these two elements. L14 gives the 50-gene PAM50 definition and Prosigna on
    the NanoString nCounter Dx platform intended for decentralized testing in
    clinical laboratories; L20 gives "the FDA-cleared and CE marked Prosigna
    test", the distant-recurrence risk estimate in hormone-receptor-positive
    disease, and intrinsic-subtype calling. Neither line says anything about
    formalin-fixed material, and neither uses "retrained". Both facts are in
    the document, at lines the record does not cite: L16 reports training on
    514 formalin-fixed, paraffin-embedded breast cancer samples, and L26 states
    that a de novo retraining on the nCounter was performed rather than
    transferring the existing PCR-based signature. So the anchor is incomplete
    rather than the claim being wrong.
  lines read: PMC4546262 L14, L16, L20, L26
```

```
VAR-035  qualifier lost
  claim says: "orthogonal testing of DNA-only fusion calls indicated several
    were non-functional events"
  source says: The cited line reports seven DNA-only fusions, of which four
    were tested further. Two (intergenic::NTRK1, PLEKHH2::ALK) were
    FISH-negative. The other two (PAPPA2::NTRK1, SYT11::NTRK1) were
    FISH-positive but IHC-negative, and it is these two that the authors call
    non-functional events. A FISH-negative call and a FISH-positive,
    IHC-negative call are different findings — the first was not confirmed by
    any method, the second was confirmed at the DNA level and showed no protein
    — and "several were non-functional" merges them into one count. The
    denominators are also absent: four re-tested out of seven called. VAR-423
    carries all of this and says explicitly that the two kinds should not be
    merged.
    The 93.5 per cent sensitivity and 98.8 per cent specificity are exact, and
    the claim is right that the comparator is DNA-NGS over shared targets; the
    scope word on the line is "Among overlapping coverage regions", and the
    sample counts behind the two percentages are in a supplementary table, not
    in the body.
  lines read: PMC12076812 L21
```

---

## Flags on `ok` rows

None of these is a defect against the cited lines. Each is something a writer
working from the digest cannot see and could get wrong.

- **VAR-001** — undeclared shared anchor (above). The warning against placing
  this 8.2 per cent beside VAR-004's 43 and 23 per cent exists only in
  VAR-102's note. The cited line also gives a second denominator the claim does
  not use, 18 of 147, 12.2 per cent, and the record's stored quote contains it.
- **VAR-003** — exact. 42 traits (average N = 323K), 48 GTEx tissues, 11 +/- 2
  per cent, all at L10.
- **VAR-006** — the 20 and 43 per cent are correctly read as proportions of all
  variants tested for QTLs, which is the comparison set L128 names. L130, the
  next line, is the authors' own caveat on precisely this analysis: it does not
  use the full power of the statistics and does not account for LD
  contamination, which is why they moved to QTLEnrich and S-LDSC, where the
  matched figures are 1.43 and 1.52-fold (L131). The claim phrases the
  enrichment as GWAS variants being enriched among QTLs, where the source asks
  whether GWAS variants are enriched for QTLs.
- **VAR-011** — accurate in both directions, including that eQTLs lie closer to
  the TSS. The enrichments are computed on lead SNPs of 12,794 sGenes and
  16,704 eGenes against MAF- and TSS-distance-matched controls, and the cohort
  is European-ancestry brain, neither of which is in the claim.
- **VAR-014** — all five figures exact at L38, and SBayesRC is the named method.
  One trap: per annotated SNP the splicing QTLs are the more enriched class
  (2.8 over 0.1 against 13.9 over 1.0), so a chapter that reads "2.8 against
  13.9" as splicing mattering less will have inverted the comparison. The claim
  does state both the annotation sizes and the shares, so the computation is
  available. Shares four authors with VAR-009 to VAR-011.
- **VAR-016** — the strongest record in the block. 67 immortalised B cell lines
  from healthy Japanese individuals (L20), 17,119 ieQTLs with 12,094 of them
  ieQTL-specific (L27, L50), and the methods claim is anchored: L74 states the
  gene-level values were the summed isoform read counts, standardised to RPM,
  with gene eQTL calling conducted similarly to the ieQTL procedure. Nothing to
  add.
- **VAR-017** — exact. The same line also says what those variants affect: the
  1,135 differential ieQTLs hit 661 isoforms in 254 genes, and the 153
  opposite-effect ones hit 75 isoforms in 22 genes. Without that, 153 reads as
  broader than it is.
- **VAR-018** — the three rates and their denominators are all at L39 (10/1,325,
  242/12,094, 120/5,025, summing to the 372), and the claim's count-versus-rate
  correction is sound arithmetic on them. It is the project's correction, not the
  authors': at L39 and L55 they draw the opposite emphasis, that the isoform
  analysis aids identification of novel disease mechanisms and could address
  part of the missing-regulation concern. A chapter must own the correction in
  its own voice rather than attribute it.
- **VAR-019** — all three figures at L23. The 1,870 is a selection, one sentinel
  per chromosome per isoform out of more than 130,000 trans-irQTLs, and 31 per
  cent of those pairs involve chromosome 6 with more than half of those genes in
  the HLA region (L89). The claim's word "sentinel" is doing a lot of work. The
  study also replicated 72 per cent of sentinel cis-irQTLs in WHI (n = 2,005),
  which the record does not carry.
- **VAR-021** — all three genes and both cancers correct at L10; undeclared
  shared anchor with VAR-020.
- **VAR-022** — exact, including that these are the ieQTL-specific variants and
  that both splice sites and the three other classes are enriched. The same line
  shows promoter enrichment is *stronger* in the gene-eQTL-specific set (OR 5.2
  against 3.1) and that the direct comparison between the two sets puts
  promoters on the gene-level side (OR 0.6). The claim does not claim otherwise,
  but a chapter reading promoter enrichment as what distinguishes isoform QTLs
  would be wrong.
- **VAR-023** — 602 nuclear apaQTLs in 479 genes at 10 per cent FDR, exact, and
  the lead-variant clustering is on the same line. Two things: the source says
  the lead SNPs are enriched near the PAS they most strongly correlate with,
  where the claim says "whose usage they changed"; and the document's abstract
  (L9) reports 602 apaQTLs in total of which 152 were nuclear-specific, while
  L25 reports 602 in the nuclear fraction and 443 in the total fraction, so the
  abstract and the results are not reconcilable and the two must not be
  combined. The cohort is 52 HapMap Yoruba LCLs. Shares two authors with
  VAR-005.
- **VAR-024** — exact. Median rho 0.82 for cis-eQTL effect size against allelic
  expression, median rho -0.05 for sQTL heterozygotes, and the consortium's
  conclusion as stated. "Essentially nil" is fair for -0.05.
- **VAR-026** — exact: 69 per cent, and 11,765 of 16,965 is 69.3 per cent.
  Undeclared shared anchor with VAR-025.
- **VAR-030** — the claim keeps both of the source's hedges ("can trigger",
  "likely to result in"), which is right. The source is the same review as
  VAR-029 and relays the dose-response correlate to its own reference [7]. NMD
  is background rather than a primary finding, so CONTRIBUTING.md's rule bites
  less hard here, but the citation is still to a review.
- **VAR-031** — well handled. The 30 per cent figure is the review-of-literature
  number from this paper's references [4] and [5], and the claim says so
  ("earlier work cited here"), which is the honest form. Ten tissues from a
  single individual, mmPCR-Seq, and higher between-tissue variability of allelic
  than of gene expression are all anchored. The source frames the consequence as
  a suggestion — that expression level alone may be insufficient to predict a
  damaging allele's exposure — where the claim opens by asserting that ASE is a
  meaningful modifier.
- **VAR-033** — exact, and the year inside the claim (2025) matches source.year.
  The claim opens "Clinical status should be stated carefully", which is an
  instruction to the writer rather than a statement about the paper; SCHEMA's
  second kind of note says a rule cannot be written as prose, and a rule inside
  a claim sentence has the same problem.
- **VAR-034** — 11.9 per cent (94/788) and 13.3 per cent (105/788) exact. The
  same line splits the first figure by starting point: 10.3 per cent (61/595)
  among patients who already had a defined subtype, and 22 per cent among those
  called not otherwise specified, which the authors note is higher than
  previously reported Western cohorts. The aggregate alone understates one group
  and overstates the other, and only VAR-424 says so. The cohort is Chinese,
  which the authors themselves make load-bearing in that comparison, and the
  claim does not state it.
- **VAR-036** — exact at L25, and the number is in the body rather than only in
  the figure it cites, so this is not a caption anchor. How many specimens were
  heavily degraded is not stated anywhere readable; it is in Additional file 1
  Fig. S3B. So the 40 per cent has no retrievable denominator.

---

## `research/reviews/notes-ch10.md`, checked where it touches this block

Six items bear on VAR-001 to VAR-036. **Three hold, two are wrong as written,
and one is stale.**

**Holds — "VAR-033's 'adoption remains limited' still has no number."** L17 of
PMC12170858 gives no number and no denominator; the sentence is a bare
qualitative statement. VAR-033 itself asserts no number, so the record is not
the problem; the warning is for the prose.

**Holds — the one-lineage independence finding.** The note says the keystone
claim, the quantification method and the independence argument come from one
lineage. Confirmed from the documents' own bylines: Yang I. Li is first author
on VAR-005's source and on VAR-013's, Knowles and Pritchard are on both, and
Gilad and Y. Li are on VAR-023's. I found a second lineage the note does not
name, four authors shared between VAR-009/010/011 and VAR-014, which is the one
that undermines VAR-015.

**Holds, with a correction worth more than the note — "The cancer isoform study
is published. Journal version located, every quoted figure byte-identical. The
chapter's VAR-020 and VAR-021 should be re-pointed."** The published version is
in the corpus as PMC12449480, British Journal of Cancer 2025, same title, same
byline. VAR-021's stored quote is byte-identical there. **VAR-020's is not.** The
preprint writes "(6,163 vs. 2,336)" and the published version writes "(6163 vs.
2336)" — the thousands separators are gone. The values are unchanged, so "every
quoted figure byte-identical" is true of the figures and false of the quote
bytes. `verify_claims.py` is byte-exact, so re-pointing VAR-020 to PMC12449480
without re-slicing its quote from the published line will fail the verifier. The
published body also carries the 19.2 +/- 10.3 against 11.8 +/- 5.7 estimates
behind the 63 per cent.

**Wrong — "No record in the chapter 10 research file carries `preprint: true`,
and ten are affected."** The file holds 112 `preprint: true` flags, ten of them
inside this block alone: VAR-004, 006, 007, 008, 014, 020, 021, 024, 027, 028.
Whatever this described, it does not describe the file as it now stands.

**Wrong — "the existing VAR-027 and VAR-028 still carry the preprint DOI under
the same bibkey."** Both records carry `doi: 10.1016/j.ajhg.2023.06.002`, which
is the published American Journal of Human Genetics DOI, with `journal: The
American Journal of Human Genetics`, `year: 2023`, `preprint: true` and a note
saying the lines read were the preprint's. That is the arrangement the note asks
for. The real metadata defect on those two records is the opposite one and the
note does not mention it: the *title* is still the preprint's while the DOI is
the published record's. The published title differs by two words, not one —
"Application of" became "Using" and "relevant to" became "related to" — which I
read from doc 165536344's meta.json. The note's related claim about BP7 holds:
the published abstract limits BP7 to intronic and synonymous variants and drops
the preprint's missense clause. Nothing in VAR-027 or VAR-028 depends on it.

**Stale — "A ruling needed: VAR-178 shares a full-text anchor with the existing
VAR-012 ... SCHEMA's one-line exception was written for abstract-only documents
and this is a long paragraph ... If the shared anchor is unacceptable, fold
VAR-178 into VAR-012."** No ruling is needed and the proposed remedy would lose
material. SCHEMA was widened on 2026-12-04 to cover exactly this case: a
full-text `content.lines` line is usually a whole paragraph, and two records may
share the anchor when they quote non-overlapping spans and state different
findings. VAR-012 and VAR-178 satisfy both. What is actually missing is the
declaration on VAR-012's side, which the amended rule requires on both records.

---

## Method and limits

- Every cited line was opened with `paperclip cat --lines N-N` and read whole.
  No read in this review was piped through `cut -c`, `head -c` or any other
  truncating filter, on any line a verdict rests on.
- Within-document greps were written with the case spelled out in an
  alternation, not with `-i`. This mattered once: `-nE "splice|splicing|sQTL"`
  on PMC9842386 returned two body lines and three reference-list lines, and
  missed L67, the only line in that document that mentions splice QTLs at all,
  because it reads "Splice QTLs".
  `-nE "Splice|Splicing|SQTL|sQTLs"` found it.
- Shared anchors, bibkey/DOI collisions and preprint flags were computed over
  the whole 355-record file with short scripts in
  `/tmp/claude-4108/-home-unix-bhaas-projects-GITHUB-MDL-IsoformBiology/4f6be56d-8db6-4eb1-8900-d1eca34f3bc6/scratchpad/ch10-A-var001-036/`,
  a directory named for this block.
- **One negative I could not close.** `notes-ch10.md` states that the GTEx v8
  published version is in the corpus as an abstract-only record with a 2020
  Science DOI. Three routes found nothing: `search -s abstracts` on the exact
  title (returns only the bioRxiv preprint), `sql ... where doi ilike
  '%aaz1776%'` (no rows), and a keyword `search -s abstracts`. A sibling GTEx
  Science 2020 paper is present as an abstract-only record (doc 18136784,
  10.1126/science.aba3066), so that class of record does exist here. Per the
  standing rule I report this as **not found by three routes**, not as absence.
  It does not change any verdict: `ALLOCATION.md` lines 198–200 deliberately
  cite the preprint for VAR-004, 006, 007, 008 and 024, and name those five
  records.
- I did not open the chapter. Verdicts are against the sources only.
- Nothing in `research/` was edited. No replacement claim sentence appears
  anywhere above; where a claim is wrong I have said what the lines support, in
  my own words, and stopped there.
