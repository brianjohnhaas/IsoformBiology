# Review A — claim records against sources, `research/10-variants-qtl.yml`, VAR-001 to VAR-036

Reviewer brief 2. Read-only on the repository. All 36 records were opened at
their cited lines in the cited documents; no verdict rests on a `search` or
`map` summary. 19 distinct documents, all reachable in full text except the one
abstract-only record, which declares itself.

Verdicts: **19 `ok`, 17 not `ok`.** None of the 17 is an arithmetic error. Every
number in the block appears in the cited lines with the figure, denominator and
units the record gives, with one exception (VAR-002, where the figure is right
and the set it is attached to is not). The rest are sentences about the
evidence: an inference contradicted by the same paper's results section, an
upper bound stated as a projection, a complement taken over a union the source
never published, a title that belongs to a different version of the paper than
its DOI, a primary finding cited to the review that relays it, and the
project's own cross-source judgement written inside sentences a reader will
check against a citation.

Read the four block-level findings before the table. Three of them are
properties of the block as a whole and would otherwise have to be re-derived
record by record.

---

## 1. The block declares no `tier:` at all — read this as an absence, not as 36 failures

`grep -c "tier:"` over the whole file returns 319. Inside VAR-001 to VAR-036 it
returns **zero**. Every later block carries a tier string in `note:`; the oldest
block carries none.

A later reviewer scoring tiers must read these 36 as *undeclared*. I have scored
no record's tier, because there is nothing to score. Note also that brief 1's
three biology strings would not fit most of this block even if someone added
them: these records are QTL maps, heritability partitions, method comparisons,
guideline statements and clinical cohorts, with no isoform being perturbed, so
the descriptive form (`tier: <what was actually done>`) is the one this block
would need, and a reviewer must accept that form here.

Notes are nearly absent too. **Seven of 36 records carry a `note:`, and three of
those seven say only that the claim was restated on 2026-11-23 to remove an
8-word overlap with its own audit quote.** No record in the block states a
byline relationship, and none declares a shared anchor. Both omissions have
consequences, below.

## 2. Six shared anchors touch this block, and the block's side declares none of them

SCHEMA permits two records on one `(doc_id, lines)` anchor when the line holds
two findings and the quotes do not overlap, and requires the pair to be declared
**on both records**. I computed every collision in the 355-record file that
touches VAR-001 to VAR-036 and read each pair's quotes:

| anchor | records | quotes overlap? | declared on |
| --- | --- | --- | --- |
| PMC9842386 L41 | VAR-001, VAR-002, VAR-101, VAR-102 | no — four distinct spans | VAR-101, VAR-102 |
| PMC9842386 L67 | VAR-015, VAR-124 | no | VAR-124 |
| PMC7851174 L27 | VAR-012, VAR-178 | no | VAR-178 |
| PMC12076812 L21 | VAR-035, VAR-423 | no | VAR-423 |
| PMC12076812 L24 | VAR-034, VAR-424 | no | VAR-424 |
| PMC8059334 L50 | VAR-025, VAR-026 | no | **neither** |
| PMC11581093 L10 | VAR-020, VAR-021 | no | **neither** |

Every pair is legitimate on the merits: in each case the cited line is a whole
results or discussion paragraph, and the two records quote different spans and
state different findings. The defect is one-sided declaration. In the first five
rows the declaring record is outside this block and the silent one is inside it;
in the last two both records are inside the block and neither declares. A
reviewer who meets VAR-001, VAR-012, VAR-015, VAR-025 or VAR-034 first cannot
tell a legitimate pair from a double count.

**The asymmetry costs more than the bookkeeping.** On four of these pairs the
record outside the block carries the caveat that governs what the record inside
may be used for, and the record inside carries no pointer to it. Per the
project's own finding that the digest hides record notes, a writer will never see
these:

- **VAR-102's note** says the 8.2 per cent must not be placed beside the 43 per
  cent or the 23 per cent, because the denominators are nominated genes in one
  case and GWAS associations in the other. That governs **VAR-001 and VAR-004**,
  neither of which mentions it.
- **VAR-178** carries the authors' own attribution of the 52 per cent overlap to
  their own phenotype definition, and says the two records must be cited together
  or a phenotype artefact will be presented as a biological result. **VAR-012**
  carries the number with no such signal.
- **VAR-424's note** gives the two subgroup rates behind VAR-034's 11.9 per cent
  and says they differ by a factor of two.
- **VAR-423's note** supplies the denominators behind VAR-035's 93.5 and 98.8 per
  cent and says the two kinds of DNA-only discordance must not be merged into one
  count — which is what VAR-035's own claim does.

## 3. Independence: the block's one declared "conflict" has one group on both sides

No record in the block states a byline relationship. I computed candidate
overlaps from the YAML and then confirmed each against the documents' own byline
lines. What each link rests on differs, and that matters:

| lineage | records | basis |
| --- | --- | --- |
| Yang / Zeng, Westlake and IMB Queensland | VAR-009, VAR-010, VAR-011 and **VAR-014** | **Strong.** Four names shared between PMC9470536 L3 and med_c1a89028787d L2 (Shouye Liu, Yang Wu, Jian Yang, Jian Zeng), plus the same IMB University of Queensland affiliation block on both |
| GTEx v8 byline | VAR-004, VAR-006, VAR-007, VAR-008, VAR-024, and **VAR-012**, **VAR-031** | **Strong.** bio_f292f4666c1a L2 contains Diego Garrido-Martín and Roderic Guigo, who are PMC7851174's first and senior authors (L3); it also contains Daniel MacArthur and Stephen B Montgomery, who are on PMC4006732 L3 |
| LeafCutter and the apaQTL study | VAR-013, VAR-023 | **Name-string match.** PMC5742080 L3 gives Yang I Li; PMC7338057 L3 gives Yang Li and Yoav Gilad. Whether "Yang Li" is the same person as "Yang I Li" is this project's reading, not either document's |
| the 2016 keystone | VAR-005 | **Weakest.** Doc 59002764 is abstract-only and has **no byline at all**; its meta.json carries only title, DOI and pub_year. VAR-005's author names come from the record's own Crossref-resolved field, so any overlap with VAR-013 or VAR-023 is a match between a record field and a document, not between two documents |

The consequence lands on **VAR-015**, the only record in the block whose topic
field declares a conflict (`CONFLICT - relative trait variance explained by
splicing versus expression`). Its claim sets the colocalization audit against
"the original LCL sQTL study and the brain sQTL work". But **VAR-014** reports
2.8 per cent of heritability for the splicing-QTL annotation against 13.9 per
cent for the expression-QTL annotation, and it comes from the same four-author
lineage as the brain sQTL work the claim names as the opposition — and its
numbers sit on the audit's side of the asserted dispute. **VAR-007** likewise
records GTEx v8 inferring a greater aggregated contribution from expression
QTLs. So the block holds one record reading splicing as comparable (VAR-005,
"roughly on a par", which is about aggregate contribution to traits rather than
variance explained) against three reading it as smaller, one of which shares a
lineage with the named opposition. A chapter that writes this as two camps will
be wrong about who is on which side. Detail under VAR-015.

Separately, the three records linked by the Li/Pritchard/Gilad names are the
block's keystone (VAR-005), its quantification method (VAR-013) and its
polyadenylation mechanism class (VAR-023). A chapter counting those as three
independent lines would be overstating, subject to the caveat above about how
firm each link is.

## 4. Preprint handling is correct but inconsistent, and one check cannot see four of these records

Ten records carry `preprint: true`: VAR-004, 006, 007, 008, 014, 020, 021, 024,
027, 028. Two conventions are in use, and both are permitted:

- **VAR-004/006/007/008/024** (GTEx v8) and **VAR-014** carry the *preprint* DOI
  with `journal: bioRxiv` / `medRxiv`. For GTEx this is deliberate and
  documented: `research/ALLOCATION.md` lines 198–200 name exactly those five
  records and state that GTEx v8 is held here only as the 2019 preprint.
- **VAR-020/021** and **VAR-027/028** carry the *journal* DOI with a note saying
  the lines read were the preprint's.

The gap is in the check, not the records. `ALLOCATION.md`'s regeneration snippet
for the "read in one version, cited as another" list filters on
`str(s['doc_id']).startswith('bio_')`. VAR-020 and VAR-021 are `PMC11581093` and
VAR-027 and VAR-028 are `med_0ed2036e6c0d`, so **all four are invisible to it**,
and none appears in the fifteen-source list at `ALLOCATION.md` lines 203–209. I
ran the snippet restricted to the block to confirm. `PMC11581093` is worth
noting on its own: its L2 reads `medRxiv (2025)`, so a PMC identifier here does
not imply a published version.

I checked L2 of all nineteen documents for exactly this reason. Journal and year
agree with the record on every one: eLife 2022, Nature Genetics 2020, bioRxiv
2019, medRxiv 2025 (two of them), Nature Genetics 2022, Nature Communications
2021, Nature Genetics 2017 (record says 2018; see the note under VAR-013),
Genome Biology 2025, Nature Communications 2025, eLife 2020, AJHG 2021,
Pediatric Investigation 2022, PLoS Genetics 2014, BMC Medical Genomics 2015,
Communications Medicine 2025, Experimental Hematology & Oncology 2025, British
Journal of Cancer 2025 (the published cancer record), AJHG via abstract. No
document in the block is a disguised preprint beyond the two that declare it.

One wording point. `ALLOCATION.md` says the prose must not describe
preprint-only sources as published. VAR-007 and VAR-008 open "GTEx v8's own
reading of its enrichment results" and "GTEx v8's own summary of its results",
which reads as the consortium's published paper. The attribution is accurate to
the document; the phrasing is for a prose reviewer to see.

The GTEx byline in the records contains "Gaamzon, E. R." and "Segrć, A. V.".
Both are in the corpus document's own byline at L2, so the records copy the
source faithfully. The typos are inherited and will reach `references.bib`.
Flagged so nobody re-derives it.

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
| VAR-029 | proposal as finding |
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
  source says: The 91.1 per cent figure is right but belongs to a narrower set
    than the claim attaches it to. The cited line reports eQTL status for 134 of
    147 genes, and those 147 are only the nominated genes that fell within 1 Mb
    of a GWAS locus for the matching trait; the preceding line is where that
    filter is applied and counted. The line opens by naming the 147 as the set
    being tested, so its "these genes" is the 147. Elsewhere in the block,
    including VAR-001's own claim, "the candidate causal genes" is the full
    nominated set of 220, so the two records read together put 91.1 per cent on
    a set three-quarters the size of the one the phrase names. The line does not
    report eQTL status for the other 73 nominated genes, so the correct figure
    for the full set is not available from it and must not be back-computed.
  lines read: PMC9842386 L40-L41 (both read in full)
```

```
VAR-004  qualifier lost
  claim says: "colocalized 43 per cent with a cis-eQTL and 23 per cent with a
    cis-splicing QTL, leaving a majority of loci with no expression explanation
    even in the best-powered multi-tissue resource"
  source says: The counts and both proportions are exact — 5,385 associations,
    1,167 approximately independent LD blocks, 87 traits, 43 per cent and 23 per
    cent. What the line does not give is the union of the two colocalised sets,
    and the record's own figure_idea says so. So the complement in the claim's
    final clause does not follow from the numbers as recorded: it is a majority
    only if "no expression explanation" means no cis-eQTL colocalisation alone,
    which the sentence's own second clause makes unavailable to the reader. Two
    lines later the same document reports that a colocalised cis-eQTL raises the
    odds of an independent cis-sQTL colocalising in the same locus, and the
    reverse; that positive association means the union is smaller than the sum,
    which happens to favour the claim's direction, but it does not supply the
    number, and a chapter asserting a majority still has no anchor for it. The
    characterisation of GTEx v8 as the best-powered multi-tissue resource is the
    project's assessment and not on the line.
  lines read: bio_f292f4666c1a L133, with L132 and L134 for context
```

```
VAR-005  scope too wide
  claim says: "an early and influential statement of this chapter's central
    argument"
  source says: Everything else in the claim is exactly supported by the one line
    this abstract-only record cites: the Yoruba lymphoblastoid setting, the count
    of 2,893 splicing QTLs, the finding that most of them move gene-level
    expression little or not at all, and the authors' assessment that their
    aggregate contribution to complex traits is comparable to that of variants
    acting on expression levels. Nothing on the line speaks to the paper's
    influence, its priority, or its relation to this book's argument. That clause
    is the project's own judgement sitting inside a sentence a reader will check
    against a citation, which is SCHEMA's third kind of note — to be owned in the
    book's voice or not written, not smuggled in behind a citation.
    Two further things a writer cannot see here: the record is abstract-only, so
    how the 2,893 were called is not available anywhere in this corpus; and the
    document carries no byline, so the record's author list is Crossref-resolved
    rather than read, which is what makes the independence link to VAR-013 and
    VAR-023 weaker than it looks.
  lines read: 59002764 L1 (abstract-only, correctly declared), and meta.json
```

```
VAR-007  qualifier lost
  claim says: "GTEx v8's own reading of its enrichment results is cautious"
  source says: The second half of the cited line is recorded accurately — the
    relative enrichments of the two QTL classes were similar, the difference was
    not significant under the QTLEnrich and LD-score analyses, and it is the
    larger number of cis-eQTLs discovered that the consortium reads as implying
    the greater aggregated contribution. But the line opens with the opposite
    emphasis and the record drops it: a joint enrichment analysis of the two
    classes is reported as showing an independent contribution to trait
    variation from both, which the authors read as consistent with the two sets'
    limited overlap. The record's topic field labels it COUNTERWEIGHT, so it is
    the record a chapter will reach for when it wants this consortium against
    the splicing argument, and the half of the sentence that cuts the other way
    is not in it.
  lines read: bio_f292f4666c1a L132 in full, with L131 for the matched
    enrichment figures
```

```
VAR-008  direction wrong
  claim says: "so finding one tells you little about the other at the same gene"
  source says: The first half of the claim is right — the discussion does state
    that where a gene carries both, the two effects are typically driven by
    distinct causal variants. The appended inference is contradicted by the same
    paper in two places. Its results section reports that a colocalised cis-eQTL
    raises the odds of an independent cis-sQTL colocalising at that locus by
    better than four-fold, with the same result in the reverse direction, and
    reads this as the two regulatory effects often mediating the same trait
    association. And the discussion line the record cites continues, in its next
    sentence, by treating the joint trait contribution of the two as evidence
    that different variants converge at the gene level on similar physiological
    effects. Distinct causal variants is not the same statement as
    uninformative about each other; this paper makes the first and denies the
    second.
  lines read: bio_f292f4666c1a L152 in full, L134, L132
```

```
VAR-009  qualifier lost
  claim says: "put roughly 61 per cent of sQTLs outside the eQTL map"
  source says: This one is a judgement call and I am reporting it because the
    unit decides whether a chapter can compute on the figure. The 61 per cent is
    formed, on the cited line, by adding 4,377 overlapping genes whose two
    signals were distinct to 3,405 genes with a splicing QTL and no expression
    QTL, over 12,794 — all three counts of genes. The source states the result
    in both units: the abstract attaches the 61 per cent to the 12,794 genes,
    while the results line and the discussion line both phrase it as a
    percentage of sQTLs. The claim follows the looser of the source's two
    phrasings. Since the same paper reports over 1.3 million unique cis-sQTL
    SNPs, "61 per cent of sQTLs" is a figure no count in the paper divides into,
    and the chapter needs the gene unit to avoid inviting one.
    Two scope items from the same analysis that the record does not carry: the
    data are 2,865 samples from 2,443 unrelated individuals, all of European
    ancestry, so the record's "2,865 human brain transcriptomes" is samples and
    not people. The 12,794, the 4,377 and the PP3 > 0.8 threshold are all
    correct, and the 12,794 does require both mapping strategies — the method the
    paper introduces gave 9,305 on its own.
  lines read: PMC9470536 L9, L22 in full, L26, L41
```

```
VAR-010  scope too wide
  claim says: "the keystone modern demonstration that splicing variation carries
    disease risk that expression variation does not"
  source says: The numbers and the method claim are right and well anchored —
    244 trait-associated genes through cis-sQTLs across 12 brain-related traits,
    about 61 per cent of them not discoverable through the eQTL data, and the
    eQTL data were genuinely generated from the same samples by the same group,
    which is the strongest thing in the record and the reason the comparison is
    meaningful at all. What the lines do not support is the assessment of the
    study's standing in the field. As with VAR-005, that is the project's
    judgement inside a citable claim. It also reads badly against the block's
    independence picture: this record shares four authors with VAR-014, and
    neither says so. The European-ancestry restriction is absent here as in
    VAR-009.
  lines read: PMC9470536 L9, L22 in full, L26, L41
```

```
VAR-012  qualifier lost
  claim says: "a multivariate transcript-ratio analysis of GTEx v7 found 52 per
    cent of its splicing QTLs were also expression QTLs for the same gene and
    tissue"
  source says: Both figures are exact and the GTEx v7 attribution is right; the
    methods line and the data line both put the main analyses on the V7 release,
    10,361 samples from 620 donors, 48 tissues at n >= 70. What the record omits
    is in the same sentence pair as the numbers it quotes. The authors call the
    overlap relatively large, say it departs from what some earlier studies
    reported, and attribute it partly to their own phenotype definition, because
    their splicing QTLs can involve transcriptional termini and not only
    canonical splicing events. In the file that caveat exists only on VAR-178,
    which declares the shared anchor and warns that the two must be cited
    together or a phenotype artefact will read as a biological result. VAR-012
    carries no pointer, and a writer working from the digest will not see
    VAR-178's note. The record also shares two authors with the GTEx v8 records
    it is implicitly contrasted with.
  lines read: PMC7851174 L18, L27, L70
```

```
VAR-013  qualifier lost
  claim says: "A transcriptome-wide association study of rheumatoid arthritis
    run on intron-excision phenotypes named 18 candidate genes, 13 of which the
    same analysis run on gene expression levels did not find - a locus-by-locus
    demonstration that splicing and expression nominate different genes."
  source says: The 18 and the 13 are exact. Three things on the cited line are
    missing from the claim. The 18 is explicitly a count after excluding genes in
    the extended MHC region, and the record's own stored quote contains that
    parenthesis while the claim drops it. The splicing phenotypes were predicted
    from models trained on GEUVADIS data and applied with a summary-statistic
    method, so the training panel is a named external dataset rather than the
    rheumatoid arthritis cohort itself — I report that the line names the panel,
    not what tissue it is, which the line does not say. And the authors state
    their own negative in the same line: no overall enrichment of functional
    categories among either the 18 or the 13. "Locus-by-locus" also misdescribes
    the design; no locus-level colocalisation was done here, these are counts of
    associated genes.
    Metadata, and not a defect: the document's L2 reads "Nature genetics (2017)"
    and its meta.json pub_year is 2017, while the record says year 2018 and the
    bibkey is li2017annotation. SCHEMA states that source.year is the journal
    issue year and is often one later than the corpus pub_year, so this is the
    documented normal case rather than a disagreement to fix. No year appears
    inside the claim sentence, so there is nothing for it to conflict with.
  lines read: PMC5742080 L41, L2
```

```
VAR-015  scope too wide
  claim says: "The literature does not agree on how much trait variance splicing
    explains: ... the opposite emphasis from the original LCL sQTL study and the
    brain sQTL work."
  source says: The ground the record attributes to these authors is theirs. The
    cited line is a cell in the right-hand column of a table whose caption says
    the table sets out explanations inconsistent with the authors' results, and
    the body states the same conclusion in general terms, listing
    non-expression-mediated mechanisms among the explanations ruled out. The
    paper's introduction also carries a compatible statement in its own voice,
    that equivalent splicing-QTL analyses of exon usage have shown a more modest
    overlap with trait-associated alleles. So this is not a caption-only or
    table-only fact, and I withdraw that concern.
    What does not hold is the framing. The opening sentence is a judgement about
    the literature as a whole and cannot be checked against this document at all,
    and read against the rest of the block it is doubtful: VAR-007 and VAR-014
    both sit on these authors' side of the asserted dispute, and VAR-014 shares
    four authors with the brain sQTL work the claim names as the opposition. The
    one record genuinely reading the other way, VAR-005, states a comparable
    aggregate contribution to complex traits, which is a different estimand from
    variance explained — the distinction VAR-102's note at this same document
    exists to protect.
    The record also drops the second ground in the same cell: that splicing QTLs
    cannot account for the many trait associations falling in intergenic regions.
  lines read: PMC9842386 L19, L63, L64, L67, L90, all in full, plus a
    case-correct document-wide grep for Splice|Splicing|sQTL|sQTLs
```

```
VAR-020  qualifier lost
  claim says: "attributed an estimated 63 per cent greater share of cancer risk
    SNP heritability to isoform expression than to gene expression"
  source says: The abstract does say this, and the claim's other two figures are
    abstract-exact (6,163 against 2,336; 52 per cent more independent GWAS loci).
    But the record anchors only the abstract, and the body of the same document
    gives the two estimates the ratio is built from: 19.2 with a +/- 10.3 term for
    isoform-level against 11.8 with a +/- 5.7 term for gene-level, which the body
    calls 62.7 per cent more. The line does not say what the +/- term is, so I
    cannot call these confidence intervals or test the overlap formally; what is
    plain is that each term is large relative to the 7.4-point difference the
    ratio is built on. The same line attaches per-outcome p-values, and of the
    five outcomes it names the gene-level p-values are 0.068, 0.102, 0.056, 0.164
    and 0.046, so only one of the five clears 0.05 at the gene level — the line's
    own prose and its own numbers are not easy to reconcile, and I report the
    numbers rather than resolve it. None of this is in the record, so a chapter
    citing VAR-020 will state a 63 per cent improvement with no access to the
    spread behind it. The same applies in kind to the 52 per cent, likewise a
    ratio given in the abstract without its counts.
  lines read: PMC11581093 L10 and L25, both in full
```

```
VAR-025  qualifier lost
  claim says: "a clinical laboratory projected that 31 per cent of its 16,965
    unique splicing variants of uncertain significance would cross a
    classification threshold"
  source says: The source's projection is explicitly an upper bound — up to
    5,200, which is the 31 per cent, *could* reach a likely-pathogenic or
    likely-benign classification given RNA evidence. The claim turns that bound
    into a projection of what would happen. The 93 and 7 per cent split is
    accurately recorded and is correctly scoped to the reclassifications rather
    than to the pool. Two things for a writer: 4,851 plus 389 is 5,240, not the
    5,200 on the same line, so the source is internally inconsistent by 40 and
    neither figure should be back-computed from the other; and the line awards
    the RNA evidence one point in a named framework called Sherloc, where the
    claim renders it as "one supporting-strength point" — a mapping onto
    ACMG/AMP evidence strengths that the line does not make.
    The claim's closing sentence, that this describes where variants sit relative
    to thresholds rather than observed RNA results, is a real strength and is the
    right place for that guard.
  lines read: PMC8059334 L50, L51
```

```
VAR-027  source metadata wrong
  claim says: (metadata) title "Application of the ACMG/AMP framework to capture
    evidence relevant to predicted and observed impact on splicing..." with
    doi 10.1016/j.ajhg.2023.06.002
  source says: The recorded title is the preprint's and matches L1 of
    med_0ed2036e6c0d. The DOI is the published American Journal of Human Genetics
    record, which this corpus also holds as doc 165536344, and whose meta.json
    title opens "Using the ACMG/AMP framework to capture evidence related to
    predicted and observed impact on splicing". Two words differ, not one:
    "Application of" became "Using" and "relevant to" became "related to". So the
    title and the DOI on this record describe two different strings, and
    build_bib.py will emit a reference whose title does not match its DOI.
    The author field also lists Harrison, S. M. twice and Pesaran, T. twice; the
    document's byline at L2 gives each once, and the extra names appear to be a
    working-group expansion from Crossref.
    The claim's substance holds against both versions. The six codes are
    enumerated with their meanings on the cited line and again in the published
    abstract, and the absence of a standardised approach is on the second cited
    line. One strengthening: the source says the lack of guidance has
    *contributed to* variation in expert-panel specifications, where the claim
    says it *is why* the panels diverged.
  lines read: med_0ed2036e6c0d L15, L18, L2; 165536344 L1 and meta.json
```

```
VAR-028  source metadata wrong
  claim says: (metadata) same title/DOI pair and same author list as VAR-027
  source says: Identical defect to VAR-027 — a preprint title against a
    published DOI, and two duplicated author entries. The claim itself is
    accurate: the cited line states that most technologies, naming conventional
    RT-PCR and both targeted and whole-transcriptome RNA-seq, read partial
    transcript sequences and so report which splicing events occurred rather than
    the complete exon structure of the resulting isoform, and that comprehensive
    long-read data is currently lacking for many disease-susceptibility genes.
    "Stated by the guideline subgroup itself" is right.
  lines read: med_0ed2036e6c0d L55, L2; 165536344 meta.json
```

```
VAR-029  proposal as finding
  claim says: "pathogenic splicing variants detected in fibroblasts have been
    reported as undetected in blood"
  source says: The finding is not this document's. The cited document is a review
    of RNA sequencing in clinical diagnostics, and the cited line attributes this
    result by name and reference number to a different study, which is the
    pattern brief 2 lists as presenting someone else's result cited by them.
    CONTRIBUTING.md line 183 says not to cite a review for a primary finding and
    to read the primary paper instead. The claim's "have been reported" is honest
    about the result's secondhand status, but the citation a reader follows lands
    on the review, not on the study that made the observation, and the primary
    paper has not been read.
    The same line also carries the quantitative context the claim omits while
    asserting that tissue choice decides whether an assay can see a variant at
    all: it gives approximate OMIM-gene coverage figures for blood on the one
    hand and for muscle biopsy and fibroblast on the other, from two different
    cited studies.
  lines read: PMC8960934 L36, L1-L3
```

```
VAR-032  cannot check
  claim says: "the PAM50 signature was retrained on a 50-gene counting platform
    for formalin-fixed material"
  source says: At the cited lines I can confirm the rest of the claim and not
    these two elements. The first cited line gives the 50-gene PAM50 definition,
    the NanoString nCounter Dx platform and the intent of decentralised testing
    in clinical laboratories; the second gives FDA clearance and CE marking, the
    distant-recurrence risk estimate in hormone-receptor-positive disease, and
    intrinsic-subtype calling consistent with the earlier PCR-based assay.
    Neither line mentions formalin-fixed material and neither uses "retrained".
    Both facts are in the document at lines the record does not cite: one results
    line reports 514 formalin-fixed, paraffin-embedded samples used to train the
    subtype centroids on this platform, with 304 more for the risk model and 232
    for verification, and an introduction line states that de novo retraining
    rather than porting the existing signature was the study's primary aim. So
    the anchor is incomplete rather than the claim being wrong. Note that the
    introduction line states the retraining as an aim and a best practice; the
    results line is the one that establishes it happened.
  lines read: PMC4546262 L14, L16, L20, L26, all in full
```

```
VAR-035  qualifier lost
  claim says: "orthogonal testing of DNA-only fusion calls indicated several were
    non-functional events"
  source says: The cited line reports seven fusions called by DNA only, of which
    four were tested further. Two were negative by fluorescence in situ
    hybridisation. The other two were positive by that method but negative by
    immunohistochemistry, and it is these two that the authors describe as
    non-functional. A call that no method confirmed and a call confirmed at the
    DNA level that showed no protein are different findings, and "several were
    non-functional" merges them into one count. The denominators are absent too:
    four re-tested out of seven called. VAR-423 carries all of this and says in
    terms that the two kinds should not be merged.
    The 93.5 per cent sensitivity and 98.8 per cent specificity are exact, and
    the claim is right that the comparator is the DNA panel over shared targets;
    the scope on the line is overlapping coverage regions, and the counts behind
    the two percentages are in a supplementary table rather than the body.
  lines read: PMC12076812 L21
```

---

## Flags on `ok` rows

None of these is a defect against the cited lines. Each is something a writer
working from the digest cannot see and could get wrong.

- **VAR-001** — undeclared shared anchor (above); the warning against lining this
  8.2 per cent up with VAR-004's figures exists only in VAR-102's note. The cited
  line also gives a second denominator the claim does not use, 18 of 147 or 12.2
  per cent, and the record's stored quote contains it.
- **VAR-003** — exact. 42 traits, 48 GTEx tissues, 11 +/- 2 per cent, all on the
  cited line, and the claim names the method.
- **VAR-006** — the 20 and 43 per cent are correctly read as proportions of all
  variants tested for QTLs, which is the comparison set the line names. The next
  line is the authors' own caveat on precisely this analysis: it does not use the
  full power of the genome-wide statistics and does not account for LD
  contamination, which is why they moved to the matched and LD-score analyses,
  where the figures become 1.43 and 1.52-fold. The claim phrases the result as
  GWAS variants being enriched among QTLs where the source asks whether GWAS
  variants are enriched for QTLs; same overlap, inverted containment.
- **VAR-011** — accurate in both directions, including that expression QTLs lie
  closer to the transcription start site. The enrichments are computed on lead
  SNPs for 12,794 sGenes and 16,704 eGenes against controls matched on minor
  allele frequency and TSS distance, and the cohort is European-ancestry brain;
  neither is in the claim.
- **VAR-014** — all five figures exact, and the method is named. One trap: per
  annotated SNP the splicing-QTL class is the more enriched (2.8 over 0.1 against
  13.9 over 1.0), so a chapter reading "2.8 against 13.9" as splicing mattering
  less will have inverted the comparison. The claim does state both the
  annotation sizes and the shares, so the computation is available to a careful
  reader. Shares four authors with VAR-009 to VAR-011.
- **VAR-016** — the strongest record in the block. 67 immortalised B cell lines
  from healthy Japanese individuals, 17,119 isoform QTLs of which 12,094 were
  isoform-specific, and — unusually — the methods assertion is anchored: a
  methods line states that gene-level values were the summed isoform read counts,
  standardised per sample, with the gene-level QTL calling done as for the
  isoform-level. That is what makes the 70.6 per cent interpretable, and most
  records in this block would not survive the same test.
- **VAR-017** — exact. The same line says what those variants affect: the 1,135
  differential ones hit 661 isoforms in 254 genes, the 153 opposite-direction
  ones hit 75 isoforms in 22 genes. Without that, 153 reads as broader than it is.
- **VAR-018** — the three rates and all three denominators are on the cited line
  and sum to the 372, and the claim's count-versus-rate correction is sound
  arithmetic on them. It is the project's correction, not the authors': on that
  line and in the discussion they draw the opposite emphasis, that the
  isoform-level analysis aids discovery of disease mechanisms and could address
  part of the missing-regulation concern. A chapter must own the correction in
  its own voice rather than attribute it to them.
- **VAR-019** — all three figures on the cited line. The 1,870 is a selection,
  one sentinel per chromosome per isoform out of more than 130,000 trans
  associations, and 31 per cent of those pairs involve chromosome 6 with over
  half of those genes in the HLA region. The claim's word "sentinel" is carrying
  all of that. The study also replicated 72 per cent of sentinel cis associations
  in a second cohort, which the record does not carry.
- **VAR-021** — all three genes and their cancers correct on the cited line.
  Undeclared shared anchor with VAR-020, and the published version of this paper
  is in the corpus (see the notes section).
- **VAR-022** — exact, including that these are the isoform-specific variants and
  that splice sites as well as the three other classes are enriched. The same
  line shows promoter enrichment is *stronger* in the gene-level-only set (odds
  ratio 5.2 against 3.1) and that the direct comparison between the two sets puts
  promoters on the gene-level side. The claim does not say otherwise, but a
  chapter reading promoter enrichment as what distinguishes isoform QTLs would
  be wrong.
- **VAR-023** — 602 nuclear apaQTLs in 479 genes at 10 per cent FDR, exact, and
  the lead-variant clustering is on the same line. Three things. The source says
  the lead SNPs are enriched near the site they most strongly correlate with,
  where the claim says "whose usage they changed". The abstract's 602 is the same
  602 as the results line, with 152 of them specific to the nuclear fraction, so
  the two reconcile — what must not happen is adding the 602 to the 443 reported
  for the total fraction. And the abstract gives 52 cell lines while the methods
  line says 54 were cultured; I did not resolve which is the analysed n.
  Name-string author overlap with VAR-013.
- **VAR-024** — exact. Strong correlation between expression-QTL effect size and
  allelic expression, essentially none for splicing-QTL heterozygotes, and the
  consortium's conclusion as the record states it. "Essentially nil" is fair for
  a median rank correlation of -0.05.
- **VAR-026** — exact: 69 per cent, and the two counts on the line divide to
  69.3 per cent. Undeclared shared anchor with VAR-025.
- **VAR-030** — the claim keeps both of the source's hedges, which is right. The
  source is the same review as VAR-029 and relays its dose-response correlate to
  its own reference. Nonsense-mediated decay is background rather than a primary
  finding, so CONTRIBUTING.md's rule bites less hard here, but the citation is
  still to a review.
- **VAR-031** — well handled. The 30-per-cent figure belongs to two studies this
  paper cites, and the claim says so, which is the honest form. Ten tissues from
  a single individual, the targeted deep-sequencing assay, and higher
  between-tissue variability of allelic than of gene expression are all anchored
  on the cited lines. The source frames the consequence as a suggestion, that
  expression level alone may be insufficient to predict a damaging allele's
  exposure, where the claim opens by asserting that allele-specific expression
  is a meaningful modifier.
- **VAR-033** — exact, and the year inside the claim matches source.year. The
  claim opens "Clinical status should be stated carefully", which instructs the
  writer rather than stating anything about the paper; SCHEMA's second kind of
  note says a rule is unwritable as prose, and a rule inside a claim sentence has
  the same problem.
- **VAR-034** — 11.9 per cent (94/788) and 13.3 per cent (105/788) exact. The
  same line splits the first figure by starting point: 10.3 per cent of 595
  patients who already had a defined subtype, against 22 per cent of those
  called not otherwise specified, which the authors note is higher than
  previously reported in Western cohorts. The aggregate understates one group and
  overstates the other, and only VAR-424 says so. The cohort is Chinese, which
  the authors make load-bearing in that very comparison, and the claim does not
  state it.
- **VAR-036** — exact, and the figure is in the body rather than only in the
  supplementary figure it cites, so this is not a caption anchor. How many
  specimens were heavily degraded is not stated anywhere readable, so the 40 per
  cent has no retrievable denominator.

---

## `research/reviews/notes-ch10.md`, checked where it touches this block

The notes name block records by description more often than by id, so I searched
for the figures as well as the ids. Ten items bear on VAR-001 to VAR-036:
**five hold, three are stale, one is partly right in a way that matters, and one
I could not check.**

**Holds — the GTEx v8 published version is in the corpus.** Verified
independently: doc **18761881**, title identical to the preprint, doi
10.1126/science.aaz1776, pub_year 2020, abstract-only. **My own first three
routes failed and one of them failed for a reason worth recording**: a title
search on `-s abstracts` returned only the bioRxiv record, a keyword
`-s abstracts` search returned the same, and `sql ... where doi ilike
'%aaz1776%'` returned no rows — which it would, since SQL does not reach
abstract-only records, so that was never an independent route. The route that
works is `paperclip grep --source abstracts "<phrase>" /papers/`, and the
**file operand is required**: `grep --source abstracts "<phrase>"` with no path
fails with "missing file operand", which looks nothing like a search that found
nothing. This block's own leads already record the find. The body is not held
under either identifier, so no figure in VAR-004, 006, 007, 008 or 024 can be
re-checked against the published text, which is what makes citing the preprint
the right call under ALLOCATION.md. What changes is that the chapter must not
describe that work as unpublished.

**Holds — "VAR-033's 'adoption remains limited' still has no number."** The
cited line gives no number and no denominator. VAR-033 asserts no number either,
so the record is not the problem; the warning is for the prose.

**Holds — "the keystone 2016 paper is still abstract-only ... with no authors
and no journal in its metadata."** Doc 59002764's meta.json carries pub_year,
title and DOI and no authors or journal field, and L1 is the whole abstract.
This is why VAR-005's independence link is weaker than the other two in my
section 3.

**Holds — the one-lineage independence finding.** Confirmed from the documents'
bylines, with one qualification the note does not make: the link from the 2016
keystone rests on a record field rather than on that document, which has no
byline. See section 3 for what each link rests on. I also found a second lineage
the note does not name — four authors shared between VAR-009/010/011 and
VAR-014 — and that is the one that undermines VAR-015.

**Holds, with a correction worth more than the note — "The cancer isoform study
is published. Journal version located, every quoted figure byte-identical. The
chapter's VAR-020 and VAR-021 should be re-pointed."** The published version is
in the corpus as PMC12449480, British Journal of Cancer 2025, same title, same
byline, and its body carries the two mediated-heritability estimates. VAR-021's
stored quote is byte-identical there. **VAR-020's is not.** The preprint writes
the two association counts with thousands separators and the published version
writes them without. The values are unchanged, so "every quoted figure
byte-identical" is true of the figures and false of the quote bytes. Since
`verify_claims.py` is byte-exact, re-pointing VAR-020 without re-slicing its
quote from the published line will fail the verifier.

**Partly right, and the part it gets wrong matters — agent C's "the chapter's
'63 per cent more' is two overlapping intervals."** The two estimates are in the
preprint body as the note says, and the spread is large relative to the
difference, so the substance of the warning stands and it does bear on VAR-020.
But the line does not say what the +/- term is, so calling them intervals and
asserting that they overlap goes past what is readable; and the note does not
mention that the same line's per-outcome p-values put only one of five outcomes
below 0.05 at the gene level. Detail under VAR-020.

**Stale — "No record in the chapter 10 research file carries `preprint: true`,
and ten are affected, including five for one widely cited dataset."** The file
now holds 112 `preprint: true` flags, ten of them in this block, and the five
for one dataset are exactly the five GTEx records. The note describes the state
before those flags were added, so it reads as already applied rather than wrong,
but as a checklist item it does not hold.

**Stale, and the real defect is the opposite one — "the existing VAR-027 and
VAR-028 still carry the preprint DOI under the same bibkey."** Both records
carry the published AJHG DOI, with the journal name, the issue year,
`preprint: true` and a note saying the lines read were the preprint's, which is
the arrangement the note asks for. The actual metadata defect on those records
is that the *title* is still the preprint's while the DOI is the published
record's, and the note does not mention it. The note's related claim about BP7
holds: the published abstract limits that code to intronic and synonymous
variants and drops the preprint's missense clause. Nothing in VAR-027 or VAR-028
depends on that clause.

**Stale — "A ruling needed: VAR-178 shares a full-text anchor with the existing
VAR-012 ... SCHEMA's one-line exception was written for abstract-only documents
and this is a long paragraph ... fold VAR-178 into VAR-012."** No ruling is
needed and the proposed remedy would lose material. SCHEMA was widened on
2026-12-04 to cover exactly this case, on the stated grounds that a full-text
line is usually a whole paragraph. VAR-012 and VAR-178 meet both conditions.
What is missing is the declaration on VAR-012's side, which the amended rule
requires on both records.

**Could not check — agent C's "the same estimator as the chapter's existing
VAR-003", and agent E's "VAR-364 shares two authors with the isoform-level
association study behind VAR-020 and VAR-021."** The first would need the
isoTWAS paper's heritability-mediation methods compared against the MESC paper's,
which I did not read; the cited abstract and results lines name the quantity but
not the estimator. The second needs VAR-364's source, which is outside my block.
I can confirm the nine-name byline of PMC11581093 for whoever checks it.

**One further item bearing on VAR-025, which the notes raise as a chapter
problem rather than a record problem.** Agent D is right that the projection and
the observed reclassification series point in opposite directions, and VAR-025's
own claim already carries the guard sentence that it describes threshold
positions rather than observed RNA results. What neither the note nor the record
carries is that the projection is an upper bound; see VAR-025.

---

## Method, and where I corrected myself

- Every line a verdict rests on was read whole with
  `paperclip cat --lines N-N`. **My early reads were not.** The first pass
  through four documents piped `paperclip cat` output through `cut -c` or a
  `sed` character limit, which truncated six lines mid-sentence. I re-read all
  six in full before fixing the verdicts, and two of them changed my findings:
  - PMC9842386 **L19** was cut mid-word on the first pass. Read whole, it
    contains the authors' own introduction-voice statement about splicing QTLs,
    which removes the "the table cell is the only mention of splicing in the
    paper" claim I had drafted against VAR-015. That claim was wrong and is gone.
  - PMC7338057 **L9** and **L50**, read whole, reconcile the apaQTL counts I had
    flagged as irreconcilable. The 602 in the abstract is the nuclear-fraction
    count, 152 of them specific to that fraction. That flag was wrong and is
    gone.
  - PMC9470536 L22, PMC4546262 L16 and L26, and PMC11581093 L25 were re-read in
    full and confirmed the findings they support, with one correction: on
    PMC11581093 L25 I had read the per-outcome significance backwards. The
    corrected reading is in VAR-020's detail block.
- Within-document greps were written with the case spelled out in an
  alternation, not with `-i`. This mattered once: `-nE "splice|splicing|sQTL"`
  on PMC9842386 returned two body lines and three reference-list lines and
  missed L67, because that line reads "Splice QTLs".
  `-nE "Splice|Splicing|SQTL|sQTLs"` found it.
- Shared anchors, bibkey-to-DOI collisions and preprint flags were computed over
  the whole 355-record file with short scripts kept in
  `/tmp/claude-4108/-home-unix-bhaas-projects-GITHUB-MDL-IsoformBiology/4f6be56d-8db6-4eb1-8900-d1eca34f3bc6/scratchpad/ch10-A-var001-036/`,
  a directory named for this block.
- Two bibkeys in the block now resolve to one DOI each but to two documents:
  `chang2025isoform` to PMC11581093 and PMC12449480, and `walker2023application`
  to med_0ed2036e6c0d and 165536344. In both cases the second document is the
  published version a later pass found. Neither is the two-DOI case that fails a
  gate.
- I did not open the chapter. Verdicts are against the sources only.
- Nothing in `research/` was edited. No replacement claim sentence appears
  anywhere above; where a claim is wrong I have said what the lines support in my
  own words and pointed to the line, rather than reproducing the source's
  sentences, so that nothing here can be pasted into a record.
