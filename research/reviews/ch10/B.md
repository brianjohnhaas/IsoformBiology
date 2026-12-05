# Reviewer B — claim records against their sources

Block: `research/10-variants-qtl.yml`, **VAR-101 to VAR-159** (59 records; there is no
VAR-160 — the file jumps from VAR-159 to VAR-161).

Method: every cited line opened with `paperclip cat --lines <n>-<n>` on
`papers/<id>/content.lines` and read with surrounding context. Seventeen distinct
documents. Bylines read from `content.lines` L3 (and affiliation blocks from L4
onward) rather than taken from the record's `authors:` field, except for the
medRxiv preprint `med_681f0a9e6da7`, whose body carries no byline — there the
record's Crossref-resolved list is the only source and is flagged as such below.
Quote byte-exactness is `verify_claims.py`'s job and was not re-checked; every
quote I did read was present in the line cited.

**Headline.** The numbers in this block are in unusually good order: I found no
arithmetic error, no reversed direction, no lost denominator in a `claim:`
sentence, and no year inside a claim sentence at all (so the new
`source.year` rule passes trivially across all 59). The defects are all in the
sentence about the evidence, and there are three that matter:

1. **VAR-158's authority for "coloc performs worse" is VAR-108–111.**
   Barbeira et al. defer the comparison to their reference [25], which I read in
   their reference list: it *is* Hukku et al., the document behind VAR-108 to
   VAR-111. The two papers share three authors (Pividori, Wen, Im). The chapter
   could print "the method's critics found X and GTEx independently chose
   otherwise" and be wrong.
2. **VAR-116's note denies a dependence that the record itself now carries.**
   The note says the author list is unavailable so overlap with VAR-108–111
   "must not be assumed". The record's `authors:` field (Crossref) shares four
   names with VAR-108–111, first author included.
3. **VAR-157's source disclaims the generalisation its note rests on.** The same
   line that reports the height-against-height failure ends: the limitation "is
   not inherent to the colocalization method itself". Neither claim nor note
   carries that.

Plus one provenance error I could settle outright: the journal version of
`bio_f23419926c04` **is** in the corpus (VAR-118, 149, 150, 151).

---

## Verdict table

| id | verdict |
|---|---|
| VAR-101 | qualifier lost |
| VAR-102 | ok |
| VAR-103 | qualifier lost |
| VAR-104 | ok |
| VAR-105 | ok |
| VAR-106 | ok |
| VAR-107 | ok |
| VAR-108 | ok |
| VAR-109 | ok |
| VAR-110 | ok |
| VAR-111 | ok |
| VAR-112 | ok |
| VAR-113 | ok |
| VAR-114 | ok |
| VAR-115 | ok |
| VAR-116 | qualifier lost |
| VAR-117 | qualifier lost |
| VAR-118 | source metadata wrong |
| VAR-119 | ok |
| VAR-120 | ok |
| VAR-121 | ok |
| VAR-122 | ok |
| VAR-123 | scope too wide |
| VAR-124 | ok |
| VAR-125 | ok |
| VAR-126 | ok |
| VAR-127 | ok |
| VAR-128 | ok |
| VAR-129 | ok |
| VAR-130 | ok |
| VAR-131 | ok |
| VAR-132 | ok |
| VAR-133 | qualifier lost |
| VAR-134 | ok |
| VAR-135 | ok |
| VAR-136 | qualifier lost |
| VAR-137 | qualifier lost |
| VAR-138 | qualifier lost |
| VAR-139 | ok |
| VAR-140 | ok |
| VAR-141 | ok |
| VAR-142 | ok |
| VAR-143 | cannot check |
| VAR-144 | qualifier lost |
| VAR-145 | ok |
| VAR-146 | ok |
| VAR-147 | qualifier lost |
| VAR-148 | ok |
| VAR-149 | source metadata wrong |
| VAR-150 | source metadata wrong |
| VAR-151 | source metadata wrong |
| VAR-152 | ok |
| VAR-153 | ok |
| VAR-154 | ok |
| VAR-155 | ok |
| VAR-156 | qualifier lost |
| VAR-157 | qualifier lost |
| VAR-158 | qualifier lost |
| VAR-159 | ok |

40 `ok`, 19 not. Ranked detail below: the five severe ones first, then the rest.

---

## Severe

```
VAR-158  qualifier lost
  claim says: "chose enloc over coloc after comparing them, on the stated grounds
    that coloc's single-causal-variant assumption drastically reduces performance
    in datasets as large and as allelically heterogeneous as GTEx"
  source says: L54 does say exactly that, and says they chose enloc "after
    evaluating the performance of coloc and enloc". But it does not contain the
    evaluation. It points elsewhere: "For a more extensive discussion on the
    benefits of Bayesian colocalization methods and comparison of enloc to other
    colocalization approaches including SMR-HEIDI, see [25]." Reference [25], read
    in the reference list at L147, is "Hukku A, Pividori M, Luca F, Pique-Regi R,
    Im HK, Wen X. Probabilistic colocalization of genetic variants from complex and
    molecular traits: promise and limitations. bioRxiv. 2020." That is the document
    behind VAR-108, VAR-109, VAR-110 and VAR-111. The two bylines (read at L3 of
    each) share Pividori, Wen and Im. So the record's note, "the comparison itself
    reported elsewhere rather than in these lines", is true but conceals that
    "elsewhere" is a paper by three of these same authors and is already in this
    file as four records. The claim's "after comparing them" and VAR-110's
    coloc-is-half-the-power finding are one body of work, not two.
  lines read: PMC7836161 L54, L147 (reference list); bio_1d53487c6cf7 L2, L35
```

```
VAR-157  qualifier lost
  claim says: "which those authors note cannot be attributed to lack of power
    because the second study was the larger"
  source says: that part is exact — UKB n = 337,119 against GIANT n = 253,288, and
    "the low colocalization cannot be attributed to lack of power". What is missing
    is the end of the same line. After the LD explanation the authors write: "Notice
    that this limitation is not inherent to the colocalization method itself but the
    limitation of currently available large-scale GWAS meta-analysis results." The
    record's note carries the LD attribution but not this sentence, and then adds
    "This is the sharpest available bound on every colocalisation fraction the
    chapter prints" — which is the inference the authors explicitly decline. On this
    record as it stands a writer can produce "even a positive control fails, so
    every colocalisation fraction is a floor", and the cited authors would dispute
    it. The caveat is also kind 1 under SCHEMA (a fact in the paper, at a line),
    so it is promotable rather than note-only.
  lines read: PMC7836161 L57
```

```
VAR-116  qualifier lost
  claim says: "Applying colocalisation and transcriptome-wide association testing
    to the same GTEx expression QTL data and the same four complex-trait GWAS gave
    markedly different sets of implicated genes"
  source says: two separate things in the abstract, which the claim fuses. The
    "markedly different" sentence is the paper's motivating generality — "when the
    two approaches are applied to the same molecular and complex-trait data, the
    inference results can be markedly different" — and *can be* is not *gave*. The
    four-GWAS analysis is named one sentence later as the thing that
    "systematically investigates" it. Second, the claim's "one [class] they
    attribute to the resolution of the colocalisation test itself" is not in the
    abstract: the abstract says the second class "can be understood and effectively
    reconciled" and that they therefore "propose a computational approach for
    locus-level colocalization analysis". That the cause is the test's resolution is
    an inference from the proposed remedy, on an abstract-only record whose own note
    forbids asserting beyond the abstract.
  Worse, the note's independence statement is now false: "The abstract-only record
    carries no author list, so whether this paper shares authors with VAR-108 to
    VAR-111 cannot be established here and must not be assumed." meta.json for doc
    178378648 indeed carries no authors and no journal (I read it), which is why the
    bibkey is title-derived. But the record's own `authors:` field, marked
    `metadata_source: crossref`, reads "Hukku, A.; Sampson, M. G.; Luca, F.;
    Pique-Regi, R.; Wen, X." — four names shared with VAR-108–111 (Hukku, Pividori,
    Luca, Pique-Regi, Im, Wen), first author included. The note was written before
    `resolve_metadata.py` filled the field and is now stale in the one direction
    that matters: this is the same group, not a second opinion.
  lines read: 178378648 L1 and meta.json; bio_1d53487c6cf7 L2
```

```
VAR-118  source metadata wrong   (same defect in VAR-149, VAR-150, VAR-151)
  claim says: (the claim is sound — L129 says "Given the high sensitivity of
    colocalization results to the choice of priors, we use model-based priors
    computed with enloc", and gives the 49 tissues and 87 traits)
  source says: the note's provenance is wrong. VAR-118's note: "the DOI recorded is
    the preprint's own, no journal version having been located." `search -s
    abstracts` on the exact title returns the published version as the first hit:
    doc 18886770, "Cell type-specific genetic regulation of gene expression across
    human tissues", Science, doi 10.1126/science.aaz8528, with a full byline. It is
    abstract-only, so the lines must still be the preprint's and `preprint: true` is
    right, but SCHEMA says record the journal DOI when one exists, and the file
    instead carries journal "bioRxiv", year 2019 and doi 10.1101/806117 while the
    bibkey says `kimhellmuth2020celltype`. Three different answers for one work
    inside one record.
  The same file also contradicts itself about this: VAR-149's note says "Preprint
    lines; published in Science" in one sentence and "no journal version having been
    located" in the next. VAR-150 and VAR-151 repeat the second.
  lines read: bio_f23419926c04 L129, L44, L49, L52; search -s abstracts hit 18886770
```

```
VAR-101  qualifier lost
  claim says: "three colocalisation methods each implicated only a handful of genes
    and did not implicate the same ones: 7 of 147 (4.8 per cent) for coloc, 10 of 147
    (6.8 per cent) for JLIM and 8 of 147 (5.4 per cent) for eCAVIAR"
  source says: every figure is exact at L41, and "Accounting for overlap, this
    represents only 18/220 ... or 18/147" supports reading 18 as the union. What the
    record does not say is who refereed the comparison. L41 names the methods with
    their citations: "coloc (Giambartolomei et al., 2014), JLIM (Chun et al., 2017),
    and eCAVIAR (Hormozdiari et al., 2016)". The byline of this paper, read at L3, is
    "Noah J Connally, Sumaiya Nazeen, Daniel Lee, Huwenbo Shi, John
    Stamatoyannopoulos, Sung Chun, Chris Cotsapas, Christopher A Cassa, Shamil R
    Sunyaev"; the byline of Chun et al. 2017 at PMC5374036 L3 is "Sung Chun,
    Alexandra Casparino, ... Shamil R Sunyaev, Chris Cotsapas". JLIM is this group's
    own method, and JLIM is the method that implicated the most genes of the three.
    The note says only "three published methods applied to one dataset by one
    group", which reads as neutrality. VAR-103's note does record the three shared
    names (Chun, Sunyaev, Cotsapas) against the predecessor paper, so the fact is
    in the file — it is absent exactly where the three-way comparison is made.
  lines read: PMC9842386 L41, L3; PMC5374036 L3
```

---

## The rest

```
VAR-103  qualifier lost
  claim says: "a shared causal effect for only 77 of 5,749 disease-gene pairs"
  source says: the paper's unit is the disease-eQTL pair, not the disease-gene pair:
    "evidence for shared effects for only 77/5,749 pairs in 55/260 (21%) loci"
    (L18), and L18 closes ">75% of tested disease-eQTL pairs", L20 "the subset of 77
    disease/eQTL pairs". An eQTL here is a gene in one of three cell populations, so
    5,749 carries a cell-type dimension that "disease-gene pairs" drops — which also
    makes 77/5,749 look like a gene-level rate. Everything else in the record is
    exact, including the 12 per cent (4/34, rheumatoid arthritis) to 60 per cent
    (6/10, ulcerative colitis) range, and the note's "abstract rounds this to about
    25 per cent" is confirmed at L13 ("shared effects in only ~25% of loci").
  lines read: PMC5374036 L13, L18, L20
```

```
VAR-117  qualifier lost
  claim says: "the SMR with HEIDI procedure declared significant heterogeneity ...
    for 15 per cent of simulated loci where the causal variant was in fact shared,
    which places a floor on that method's false-negative rate independent of the data"
  source says: the 15 per cent is right ("the method called significant heterogeneity
    on 15% of H1", L50) but it is 15 per cent of H1 *simulations* under the JLIM
    authors' own simulation design, and the same line records a configuration choice
    the record omits: SMR/HEIDI was run "with default parameters except the p-value
    threshold to select the top associated eQTL (peqtl-smr, default 5 × 10−8), which
    was relaxed to 0.01 in order to enable the test on simulated disease-eQTL pairs
    with weak eQTL association". A method run outside its own default threshold is
    not a floor "independent of the data". The note says only "performed by the
    authors of a competing method", which is true (JLIM is theirs) but does not
    reach the threshold change.
  lines read: PMC5374036 L50, L17
```

```
VAR-123  scope too wide
  claim says: "The authors of the colocalisation audit list context dependency as
    their leading candidate explanation"
  source says: L76, the anchor, is a row of Table 4 and ranks nothing — the note
    correctly says it is "drawn from a table headed as proposed explanations", and
    the three forms (cell type L76, developmental timing L77, cell state or
    environment L78) are right. The ranking language has to come from the body at
    L73, which says "One likely model involves context-dependent gene expression"
    and then names a second: "A complementary model may incorporate heterogeneity of
    gene expression or the variance of expression across relatively short time
    scales", with both qualified by thresholding or buffering. A grep for "most
    likely explanation|leading|likeliest|most plausible" over the document returns
    nothing. "One likely model" among several is not "their leading candidate
    explanation". The protective half of the claim — "present each as a model to be
    tested rather than as a result" — is well supported (L74: "A summary of proposed
    models").
  lines read: PMC9842386 L73, L74, L76-L78
```

```
VAR-133  qualifier lost   (and VAR-147, same relation from the other side)
  claim says: "Fitting a variance-component model to single-cell data from 928
    OneK1K donors ..."
  source says: the numbers are exact (L31: 928 individuals, seven cell types,
    OneK1K; L36: 25% against 3% median heritability, 59.4% against 31.1% specific,
    and the jackknife testing the note mentions is confirmed at L24 and L69). The
    gap is that VAR-147 reanalyses the *same cohort* — 982 OneK1K donors, L1 and L6
    of med_681f0a9e6da7 — and the two share an author: Joseph E. Powell, read in the
    byline at PMC13754615 L3 and present in VAR-147's Crossref author list (that
    preprint's `content.lines` carries no byline, so Crossref is the only source
    there). Neither record's note says so. These are the file's two
    "modelling context recovers hidden regulation" results and they are one cohort,
    not two. VAR-147 additionally shares Cuomo with VAR-143/VAR-144.
  lines read: PMC13754615 L3, L24, L31, L36, L69; med_681f0a9e6da7 L1, L6
```

```
VAR-136  qualifier lost
  claim says: "Stimulating monocytes from 134 individuals with three microbial
    ligands at two time points ..."
  source says: L52 — "In total, 185 healthy male volunteers of German descent were
    recruited", reduced to 134 after quality control. Neither the claim nor the note
    records that the cohort is male-only and of one ancestry, in a chapter where
    VAR-135 does name its cohort ("432 healthy Europeans") and where an ancestry
    section exists. Everything else checks: 417 reQTLs and the 3-18 per cent range
    (L19, L33), 13-51 per cent treatment-specific and 32-64 per cent time-point
    specific (L34). Note for a later reviewer: the *abstract* says "three time
    points" while the claim says two — the claim is right, not the abstract. L24,
    L27 and L28 all give two post-stimulation time points (90 min and 6 h) for the
    134-donor eQTL cohort, and seven conditions in total, which is what the note
    says.
  lines read: PMC5559603 L19, L24, L27, L28, L33, L34, L52
```

```
VAR-137  qualifier lost
  claim says: "response expression QTLs were significantly enriched for GWAS signal
    in seven, while the constant expression QTLs from the same experiment were
    enriched in only three of those seven"
  source says: exact at L43, narcolepsy included. But the sets tested are not the
    ones the neighbouring records report. L89: "Due to the limited number of 417
    reQTLs and 677 ceQTLs, we loosened the eQTL cutoffs ... which resulted in 1128
    reQTLs ... which resulted in 1165 ceQTLs", with FDR replacing Bonferroni for the
    response set and p > 0.005 for the constant set. So the enrichment rests on
    1,128 and 1,165 relaxed-threshold annotations, while VAR-136 next door reports
    417. Neither claim nor note says this, and a paragraph that puts VAR-136 and
    VAR-137 together will read them as one set. (In the paper's favour, L89 also
    says the result was robust across three input p-value cut-offs.)
  lines read: PMC5559603 L43, L89
```

```
VAR-138  qualifier lost
  claim says: "10 of them with no expression QTL at all in unstimulated cells"
  source says: L41 — "For ten of these reQTL genes the eQTL was absent under
    baseline condition (p baseline > 0.01)". "Absent at a nominal p above 0.01" is a
    detection threshold, not the absence of an eQTL; "no expression QTL at all" is
    an unscoped absence of the kind the chapter brief lists. The four-locus count and
    the 29 high-LD genes are exact. The note's "coloc with a shared-variant prior of
    ten to the minus six" is confirmed at L84. Not recorded anywhere: the
    colocalisation call used a non-standard rule, "PP3 + PP4 ≥ 0.90 and PP4/PP3 ≥ 3"
    (L41, L84), so "four loci with strong evidence" is not comparable with the
    PP4 > 0.5 and rcp > 0.5 counts elsewhere in this file.
  lines read: PMC5559603 L41, L84
```

```
VAR-143  cannot check
  claim says: (the claim is supported — 215 lines, three stages plus rotenone at
    L19; 25 neurological traits and COLOC at L52; 1,052 colocalising eQTLs, 485
    dataset-only, "an additional ~10%" against "5,028 across 48 tissues" at L53)
  source says: the note is what I cannot check. It states "the published abstract
    gives 1,284 colocalising expression QTLs and 46 per cent not found in GTEx, so
    the counts moved between versions and the published figures must be used in the
    book." `search -s abstracts` on the exact title returns one record only — the
    bioRxiv document itself, bio_f29672cc6d87, annotated "Published (2021):
    10.1038/s41588-021-00801-6" — and no separate published-version record. So the
    corpus holds no line where 1,284 or that 46 per cent can be read. As it stands
    the record carries preprint figures in its claim and an instruction in its note
    not to use them, with nothing to use instead; under SCHEMA those published
    counts are a missing fact (kind 1) and need their own anchored record, or the
    note's source has to be named.
  lines read: bio_f29672cc6d87 L19, L52, L53; search -s abstracts (1 hit)
```

```
VAR-144  qualifier lost
  claim says: "298, or 61 per cent, involved expression QTLs detected only at the
    latest differentiation stage or only after oxidative stress, so the added signal
    came from the contexts a mature tissue sample could not have provided"
  source says: L53 — "Notably, 298 (61%) of the co-localizations in our data were
    associated with eQTL detected in later differentiation stages (D52) or upon
    stimulation (D52 ROT)". "Detected in" is not "detected only in", and the claim's
    conclusion needs the exclusivity it adds. The denominator reasoning is sound and
    well declared (298/485 = 61 per cent, not 298/1,052), and the shared-anchor
    declaration with VAR-143 is present on both records as SCHEMA now requires.
  lines read: bio_f29672cc6d87 L53
```

```
VAR-147  qualifier lost
  claim says: (the claim is exact against L1 — 1.2 million cells, 982 OneK1K
    donors, 3,155 associations, 2,022 eGenes with no static effect, 374
    colocalisations across 94 traits, 270 loci, 197 not recovered statically)
  source says: nothing is wrong with the reading. The missing sentence is the same
    one as on VAR-133: this is OneK1K, as is VAR-133/VAR-153/VAR-154/VAR-155, and
    Powell is an author of both works. The notes on VAR-147 and VAR-148 declare
    their shared L1 anchor on both sides, correctly, but say nothing about the
    cohort or the byline. VAR-147 also shares Cuomo with VAR-143/VAR-144.
  lines read: med_681f0a9e6da7 L1, L6; PMC13754615 L3, L31
```

```
VAR-149 / VAR-150 / VAR-151  source metadata wrong
  claim says: (all three claims check out exactly. VAR-149: 43 cell type-tissue
    combinations at L42 — body text, not only the Fig. 1 caption at L43 — and
    3,347/987, 85 per cent, 21 per cent at R2 < 0.2 at L44. VAR-150: 13,702 and
    2,938 at 40 per cent FDR, 1,370 and 89, 467/1,370 = 34 per cent at L52.
    VAR-151: four and five tissues against 11 and 12, restricted to the two cell
    types mapped in more than ten tissues, at L49.)
  source says: the provenance sentence repeated in all three notes — "no journal
    version having been located" — is wrong; see VAR-118 above. VAR-149's note also
    contradicts it in the preceding sentence.
  Two smaller things. VAR-150's note handling of the mislabelled percentages is
    exactly right and worth keeping: the source writes "1,370 (10.3%) cell type
    ieQTLs and 89 (3.7%) isQTLs", and 1,370/13,702 is 10.0 per cent while 89/2,938
    is 3.0 per cent, so the record omits the percentages and says why. VAR-151's
    claim ends with an interpretive clause the source does not carry — "the broad
    tissue sharing that makes bulk expression QTLs easy to find also makes them
    uninformative about where an effect acts"; L49 concludes only that
    "incorporating cell type composition is essential for characterizing the sharing
    of genetic regulatory effects across tissues". VAR-149's 3,347 drops the source's
    "protein coding and lincRNA".
  lines read: bio_f23419926c04 L42, L43, L44, L49, L52
```

```
VAR-156  qualifier lost
  claim says: "that cohort showed higher overall specificity than the first, 63 per
    cent against 34 per cent"
  source says: exact at L52. The problem is that the file now gives three figures
    for the same cohort's cis-eQTL cell-type specificity, in three records, with no
    note reconciling them: 31.1 per cent (L36, carried by VAR-133), 30 per cent
    (L38, carried by VAR-153, where the source itself rounds), and this 34 per cent
    (L52). All three are OneK1K cis eQTLs. The source is loose; the records inherit
    the looseness without flagging it, and a writer meeting two of them will read
    them as two measurements. The replication framing is otherwise sound and the
    note's "independent cohort of different ancestry and health state" is confirmed
    by the methods at L96 (70 European controls, 65 European patients, 74 Asian
    patients).
  lines read: PMC13754615 L36, L38, L52, L96
```

---

## Minor observations on rows marked `ok`

Not defects; recorded so the next pass need not re-derive them.

- **VAR-109** — the claim's "better-powered trait-tissue pairs" is the source's
  "well-powered", defined at L66 as more than 50 expected colocalisation sites.
  Neither claim nor note gives the definition. The note's "upper bound on empirical
  power" is the source's own words at L66 and is correct.
- **VAR-121** — the 128 genes are the paper's "Mendelian subset of putatively
  causative genes" (L55); the claim says "128 of the candidate genes". The chain
  128 → 37 → 32/25 → 5/25 is otherwise explicit enough to keep the scope traceable.
- **VAR-124** — anchored on a row of Table 3 ("Proposed explanations for negative
  results", caption at L64), i.e. the authors' rebuttal column, not body prose. The
  claim describes it accurately as "the stated grounds", but unlike VAR-123's note
  this record's note does not say the anchor is a table. The substance is also in
  the body at L63.
- **VAR-120** — the note's "inconsistent effect directions" is not at L54 but is
  exact at L104 ("identified as hits in multiple tissues, but with an inconsistent
  direction of effect").
- **VAR-132** — the note's "the authors' own earlier analysis" is confirmed:
  reference [5] at L236 is Westra et al. 2013, and Harm-Jan Westra is the third
  author of this paper (byline L3). I did not verify cohort overlap directly.
- **VAR-153** — "cancels much of the cell-type-specific signal rather than merely
  diluting it" is the project's mechanism gloss; L38 says only that the deflation
  "is expected because bulk tissues mix cell types" and points to Supplementary
  Note 1.
- **VAR-154** — the comparator is right: L46 defines GCTA eGenes as "the top 200
  bulk eGenes, as defined by applying GCTA to OP expression", and OP is the bulk
  proxy. The source's other two comparators are omitted from the claim (DEGs 4.9
  per cent, cell-type-shared eGenes 3.1 per cent), so 3.1 per cent must not be
  written as "every other gene set".
- **VAR-152** — the note's "direction of the constraint result agrees with VAR-125
  and VAR-156" compares unlike contrasts: VAR-125 is eQTL genes against matched
  control variants, VAR-152 and VAR-156 are cell-type-level against tissue-level
  eQTLs. Compatible, not the same measurement.
- **VAR-134** — claim and quote are exact against L1, and meta.json confirms
  pub_year 2018 with doi 10.1101/425108, so the bioRxiv metadata and
  `preprint: true` are right. The note's "no journal version having been located"
  is a statement about the corpus and is the acceptable form of that sentence —
  compare VAR-118, where the journal version is in fact present.
- **VAR-139** — the record's `authors:` puts "HIPSCI Consortium" ahead of Alasoo, a
  Crossref group-author artefact that will render as the first author. Same pattern
  mid-list in VAR-131/VAR-132. No claim names an author, so nothing is misattributed
  in prose yet.
- **VAR-141** — the note's "the authors state explicitly that colocalisation and
  Mendelian randomisation would be needed" is confirmed at L64, not at the anchor.
  Worth keeping: the paper's own Fig. 5c caption calls its LD overlap
  "colocalization" (L47) and the record correctly refuses that word.
- **VAR-114** — the note's claim about the published version holds: 5 × 10−6 appears
  at both L31 and L50 of PMC7192519. I could not check the preprint's L45/L65 from
  the published record.
- **VAR-115** — sole authorship verified from bylines: "Chris Wallace" at L3 of both
  PMC7192519 and PMC8504726, so VAR-112 to VAR-115 are indeed one person's
  assessment of their own method.

---

## Anchor sharing

Four records now rest on **PMC9842386 L41**: VAR-001, VAR-002, VAR-101, VAR-102.
The four quoted spans are mutually non-overlapping and state four different
findings (91.1 per cent of genes have an eQTL; the per-method counts; the 18-gene
union; the authors' estimand distinction), and L41 is a long results paragraph, so
this is the legitimate case the amended rule describes. Two problems anyway:

- the declaration is one-sided. VAR-101 and VAR-102 both name the others; VAR-001
  and VAR-002 carry **no `note:` field at all**. SCHEMA now requires the
  declaration on both records, and a reviewer meeting VAR-001 first cannot tell this
  from a double count. VAR-001/VAR-002 are outside my block, so this is for whoever
  owns them.
- the written exception says "**two** records may share an anchor". Four is beyond
  its wording even though it is within its spirit. A ruling would settle it.

Elsewhere in my block the sharing is handled correctly and on both sides:
VAR-143/VAR-144 (bio_f29672cc6d87 L53) and VAR-147/VAR-148 (med_681f0a9e6da7 L1).

No record in VAR-101–159 rests on a caption as its sole anchor. The two closest
cases are VAR-123 (Table 4 row, declared) and VAR-124 (Table 3 row, not declared);
VAR-149's "43 cell type-tissue combinations" is in the body at L42, not only in the
Fig. 1 caption at L43.

---

## The notes-ch10 checklist, item by item

The three "live claims" named under **"From agent B (splicing QTLs)"** — the 52 per
cent phenotype artefact (VAR-178, VAR-177), the figure-caption explanation, and the
two independence bounds (VAR-205, VAR-219, VAR-203) — all point at records outside
VAR-101–159. I could not check them without reading another reviewer's block, and
did not. My block is the one the file's **"From agent A (the colocalisation gap)"**
section describes, and I checked that section's claims against the documents:

**Holds as written.** VAR-101's three per-method figures and the 18-gene union;
VAR-102 as the authors' own estimand statement; VAR-157's 66.2 and 48.9 per cent
and "not a power problem"; VAR-118's "highly sensitive to the choice of prior" and
the replaced defaults; VAR-111's single inflating factor; VAR-108's 59.0 and 22.0
per cent; VAR-106/VAR-107's 5.3 → 18.4 → 24 per cent and the warning that the
denominators differ; VAR-135, VAR-136, VAR-140, VAR-141, VAR-137 and VAR-138's
four loci; VAR-121's 86, 68 and 20 per cent; VAR-150's mislabelled 10.3 and 3.7 per
cent against actual 10.0 and 3.0; "the audit shares three authors with its own
predecessor" (Chun, Cotsapas, Sunyaev, read in both bylines); "two context-mapping
methods share an author and both reanalyse the same cohort" (Powell, OneK1K —
verified, and **neither record declares it**, which is the finding against VAR-133
and VAR-147 above); "no reply to the audit exists" in the weak sense that the
Connally record contains no eLife review material (a grep for "Reviewer #|eLife
assessment|Decision letter|Author response" returns nothing).

**Does not hold, or would be wrong if copied into prose.**

1. **"VAR-157 ... it bounds every colocalisation fraction in the chapter."** The
   authors say on that same line that the limitation is not inherent to
   colocalisation but to GWAS meta-analysis data. The bound is the project's
   extrapolation, and the chapter has to own it in its own voice or not write it.
   This is the single most consequential item in the section.
2. **"VAR-125 ... trait genes are more constrained, 26 against 12 per cent."**
   Wrong comparison. L32 gives two controlled contrasts: GWAS genes 26 per cent
   against *their matched controls* 21 per cent, and eQTL genes 12 per cent against
   *their matched controls* 18 per cent. The checklist collapses them into
   26-against-12 and drops both control arms; the enrichment is 26 vs 21 and the
   depletion is 12 vs 18. VAR-125 itself states all four numbers correctly. The same
   collapse appears in the next clause, "43 against 22 per cent within 10
   kilobases", which is eQTLs against GWAS hits with the 23 and 17 per cent matched
   controls dropped — VAR-129 again has all four.
3. **"VAR-139 ... about 60 per cent of stimulus-specific QTLs already alter
   chromatin in the naive state."** The denominator is stimulus-specific eQTLs
   *with a detectable effect on chromatin*, not all stimulus-specific QTLs — the
   abstract says so and VAR-139's note says so. The checklist sentence drops it.
4. **"VAR-109 ... across 4,091 traits, detected colocalisations are 10.7 per cent
   of expected."** The 10.7 per cent applies only to the well-powered trait-tissue
   pairs (more than 50 expected sites), not across the 4,091 traits. VAR-109 scopes
   it correctly.
5. **Id pairings are loose in three places.** "VAR-147 and VAR-148: ... 197 of 270
   colocalised loci not recovered statically" — the 197/270 is VAR-147; VAR-148 is
   the adipose 36-92 per cent record. "VAR-145 and VAR-146: environment-dependent
   allelic effects are not enriched, and in one cell type depleted" — both halves
   are VAR-145; VAR-146 is the 80.5 per cent one-treatment-only record. "VAR-112
   ... only four allowing multiple causal variants" — the source says four
   *considered* the possibility, which is what VAR-112's claim says.

**"Four incompatible overlap figures are now in one file."** Understated for my
block alone, which adds at least seven further non-interchangeable colocalisation
quantities: 8.2 per cent of 220 nominated genes and 12.2 per cent of 147
(VAR-001); 4.8/6.8/5.4 per cent per method of 147 (VAR-101); 21 per cent of 260
autoimmune loci, with ~25 per cent in the same paper's abstract (VAR-103); 5.3 →
18.4 per cent and 24 per cent of 38 lupus loci (VAR-106/107); 10.7 per cent of
*expected* colocalisations (VAR-109); ~8 per cent of GWAS hits and ~10 per cent
*additional* colocalisations, both second-hand (VAR-127); 15 per cent of 23,963
genes and 5 per cent with a colocalised splicing event (VAR-159); and the
preprint's ~10 per cent additional against 5,028 (VAR-143). VAR-159's note names
four denominators explicitly and is the model the others should follow. Only two
pairs in the block are matched-denominator comparisons: VAR-106/VAR-107 (same
cohort, five resolutions) and VAR-154 (equal-size gene sets).

**"Provenance, three answers."** Confirmed in my block, for a different work than
the ones that section names: `bio_f23419926c04` has three answers inside the file
(bioRxiv 2019 + preprint DOI in `source`, "published in Science" in VAR-149's note,
"no journal version located" in VAR-118/149/150/151), and the fourth answer — the
published Science record, doc 18886770 — is in the corpus and was missed.

**"One lineage carries three load-bearing things."** In my block it carries five.
Hukku et al. (VAR-108-111), Barbeira et al. (VAR-157-159) and the GTEx cell-type
companion (VAR-118, 149-151) share Wen and Im throughout, Pividori across the first
two, and Kim-Hellmuth, Aguet, Lappalainen and about ten more across the last two.
From that one lineage come: the method critique, the false-negative rates, the
coloc-against-fastENLOC power ratio, the prior-sensitivity statement, the
height-against-height control, the GTEx colocalisation counts, and the
interaction-QTL counts — and Barbeira's stated reason for choosing enloc *cites
Hukku*. There is a second such lineage the section does not name: Connally et al.
(VAR-001/002, 101/102, 119-124), Chun et al. (VAR-103-105, 117) and JLIM — one of
the three methods VAR-101 compares — share Chun, Cotsapas and Sunyaev. Five other
documents in the block share no authors with these two lineages or with each other:
Wallace (VAR-112-115), Mostafavi et al. (VAR-125-130), Võsa et al. (VAR-131/132),
Rotival et al. (VAR-140/141), Findley et al. (VAR-145/146).

---

## Scope of my negatives

- "No journal version located" was refuted for `bio_f23419926c04` by one
  `search -s abstracts` on the exact title. I did **not** run the same check for
  every other preprint-sourced record in the block; `bio_1d53487c6cf7`,
  `bio_77ddc50f6e7d` and `bio_f29672cc6d87` already carry journal DOIs, and
  `37076845` and `med_681f0a9e6da7` carry preprint DOIs consistently.
- The absence of a published-version record for Jerber et al. rests on one
  abstracts search returning a single hit. Semantic search was not reported as
  degraded in either search I ran.
- I did not check cohort overlap between Võsa et al. and Westra et al. 2013, only
  the shared byline and the reference.
- `paperclip grep` with a pattern containing `1284` returned an unrelated
  30 KB figure-description line twice, so I abandoned that route rather than
  trusting it; the VAR-143 finding rests on the abstracts search instead.
- Verdicts are about the records, not the chapter, which I did not read.
