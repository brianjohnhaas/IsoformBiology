# Reviewer B — claim records against their sources

Block: `research/10-variants-qtl.yml`, **VAR-101 to VAR-159** (59 records; there is
no VAR-159→VAR-160 gap to worry about — the file jumps from VAR-159 straight to
VAR-161, so VAR-160 does not exist).

## How this was checked

Every cited line opened with `paperclip cat --lines <n>-<n>` on
`papers/<id>/content.lines` and read with surrounding context. Twenty-two
documents (seventeen for the claims, five more opened for the out-of-block
section at the end). Quote byte-exactness is `verify_claims.py`'s job and was not
re-checked; every quote I read was present in the line cited.

Author lists were **not** taken from the records' `authors:` fields where a
document carries a byline. Bylines read at `content.lines` L3, except
`bio_f23419926c04` and `bio_77ddc50f6e7d` and `bio_f29672cc6d87`, which put the
byline at **L2**, and `bio_1d53487c6cf7`, also L2. Read for: PMC9842386,
PMC5374036, PMC5695635, PMC5559603, PMC6459842, PMC7192519, PMC8504726,
PMC7836161, PMC8248987, PMC8432599, PMC13754615, bio_1d53487c6cf7,
bio_77ddc50f6e7d, bio_f23419926c04, bio_f29672cc6d87. **Crossref-only, initials
only, no byline in the document:** the five abstract-only records (178378648,
37076845, 75502689, 45445921, 30587248, 175727089) and `med_681f0a9e6da7`, whose
medRxiv body begins at the introduction with no byline. Dependence findings that
rest on an initials-only side are marked as such below.

Document-level overlaps were computed as a pairwise surname-plus-initial
intersection over all 22 `authors:` fields, then every match that carries a
finding was re-confirmed against a full byline where one exists.

## Headline

The numbers in this block are in good order. **No arithmetic error, no reversed
direction, no number missing its denominator in a `claim:` sentence, and no year
inside any claim sentence at all** (so the new `source.year` rule passes
trivially across all 59). Four things are wrong, and all four are sentences about
the evidence:

1. **VAR-158's authority for "coloc performs worse" is VAR-108–111.** Barbeira et
   al. defer the comparison to their reference [25], which I read in their
   reference list: it is Hukku et al., the document behind VAR-108–111. The two
   papers share Pividori, Wen and Im.
2. **VAR-116's note denies a dependence the record itself now carries.** The note
   says the author list is unavailable so overlap with VAR-108–111 "must not be
   assumed". The record's `authors:` field shares four names with VAR-108–111,
   first author included.
3. **VAR-157's source disclaims the generalisation its note rests on.** The same
   line ends: the limitation "is not inherent to the colocalization method
   itself".
4. **The "counterweight" records are inside the lineage they counterweight.**
   VAR-145/146 (Findley et al.) share Xiaoquan Wen, Roger Pique-Regi and
   Francesca Luca with VAR-108–111 — confirmed by full first names on both
   bylines.

And one provenance error settled outright: the journal versions of
`bio_f23419926c04` (VAR-118, 149–151) and `bio_f29672cc6d87` (VAR-143/144) are
both **in the corpus**, as abstract-only records 18886770 and 12646363, with the
published counts the notes say cannot be had.

## One row per record, findings at document level

An undeclared author overlap is a property of a document pair, so it marks every
record drawn from both documents. I flag such an overlap only where the two
records bear on the **same point**, i.e. where the chapter could pair them as
independent evidence — usually because `notes-ch10.md` already pairs them. Every
other overlap is listed in the matrix without a verdict. One deliberate
exception to the materiality rule: on the 110-author eQTLGen consortium paper
(VAR-131/132) a shared mid-list name is weak evidence of a shared judgement, so
I record those overlaps against the consortium record and not against each small
paper that touches it.

---

## Verdict table

| id | verdict |
|---|---|
| VAR-101 | qualifier lost |
| VAR-102 | ok |
| VAR-103 | ok |
| VAR-104 | ok |
| VAR-105 | ok |
| VAR-106 | ok |
| VAR-107 | ok |
| VAR-108 | qualifier lost |
| VAR-109 | qualifier lost |
| VAR-110 | qualifier lost |
| VAR-111 | qualifier lost |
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
| VAR-131 | qualifier lost |
| VAR-132 | qualifier lost |
| VAR-133 | qualifier lost |
| VAR-134 | qualifier lost |
| VAR-135 | ok |
| VAR-136 | qualifier lost |
| VAR-137 | qualifier lost |
| VAR-138 | qualifier lost |
| VAR-139 | qualifier lost |
| VAR-140 | ok |
| VAR-141 | ok |
| VAR-142 | qualifier lost |
| VAR-143 | number wrong |
| VAR-144 | qualifier lost |
| VAR-145 | qualifier lost |
| VAR-146 | qualifier lost |
| VAR-147 | qualifier lost |
| VAR-148 | qualifier lost |
| VAR-149 | source metadata wrong |
| VAR-150 | source metadata wrong |
| VAR-151 | source metadata wrong |
| VAR-152 | ok |
| VAR-153 | qualifier lost |
| VAR-154 | qualifier lost |
| VAR-155 | qualifier lost |
| VAR-156 | qualifier lost |
| VAR-157 | qualifier lost |
| VAR-158 | qualifier lost |
| VAR-159 | qualifier lost |

25 `ok`; 28 `qualifier lost`; 4 `source metadata wrong`; 1 `scope too wide`;
1 `number wrong`. Of the 28 `qualifier lost`, 19 are the document-level
dependence finding and carry no defect in the claim sentence itself — they are
listed together in **D1–D7** so the writer can see at a glance which pairs may
not be cited as independent.

---

## Severe

```
VAR-158  qualifier lost
  claim says: "chose enloc over coloc after comparing them, on the stated grounds
    that coloc's single-causal-variant assumption drastically reduces performance
    in datasets as large and as allelically heterogeneous as GTEx"
  source says: L54 says exactly that, and says they chose enloc "After evaluating
    the performance of coloc and enloc". But L54 does not contain the evaluation.
    It points elsewhere: "For a more extensive discussion on the benefits of
    Bayesian colocalization methods and comparison of enloc to other colocalization
    approaches including SMR-HEIDI, see [25]." Reference [25], read in the
    reference list at L147, is "Hukku A, Pividori M, Luca F, Pique-Regi R, Im HK,
    Wen X. Probabilistic colocalization of genetic variants from complex and
    molecular traits: promise and limitations. bioRxiv. 2020." That is the document
    behind VAR-108 to VAR-111. Bylines (PMC7836161 L3, bio_1d53487c6cf7 L2) share
    Milton Pividori, Xiaoquan Wen and Hae Kyung Im. So the note's "the comparison
    itself reported elsewhere rather than in these lines" is true but conceals that
    "elsewhere" is a paper by three of these same authors, already in this file as
    four records. VAR-110's coloc-is-half-the-power finding and this record's
    "after comparing them" are one body of work.
  lines read: PMC7836161 L54, L147; bio_1d53487c6cf7 L2, L35
```

```
VAR-157  qualifier lost
  claim says: "which those authors note cannot be attributed to lack of power
    because the second study was the larger"
  source says: that is exact — UKB n = 337,119 against GIANT n = 253,288 and "the
    low colocalization cannot be attributed to lack of power". What is missing is
    the end of the same line. After the LD explanation the authors write: "Notice
    that this limitation is not inherent to the colocalization method itself but
    the limitation of currently available large-scale GWAS meta-analysis results."
    Neither claim nor note carries it, and the note then adds "This is the sharpest
    available bound on every colocalisation fraction the chapter prints" — the
    inference the authors explicitly decline. On this record a writer can produce
    "even a positive control fails, so every colocalisation fraction is a floor",
    and the cited authors would dispute it. The caveat is a fact at a line
    (SCHEMA kind 1), so it is promotable rather than note-only.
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
    four-GWAS analysis is named one sentence later as the thing that investigates
    it. Second, "one [class] they attribute to the resolution of the colocalisation
    test itself" is not in the abstract: the abstract says the second class "can be
    understood and effectively reconciled" and that they "propose a computational
    approach for locus-level colocalization analysis". That the cause is the test's
    resolution is an inference from the remedy, on an abstract-only record whose own
    note forbids asserting beyond the abstract.
  Worse, the note's independence statement is now false: "The abstract-only record
    carries no author list, so whether this paper shares authors with VAR-108 to
    VAR-111 cannot be established here and must not be assumed." meta.json for doc
    178378648 indeed carries no authors and no journal (read in full), which is why
    the bibkey is title-derived. But the record's own `authors:` field, marked
    `metadata_source: crossref`, reads "Hukku, A.; Sampson, M. G.; Luca, F.;
    Pique-Regi, R.; Wen, X." — four names shared with VAR-108–111 (Hukku, Pividori,
    Luca, Pique-Regi, Im, Wen), first author included. The note predates
    `resolve_metadata.py` filling the field and is now stale in the one direction
    that matters: this is the same group, not a second opinion. (Both sides have
    initials only on the abstract-only side; the Hukku side is a full byline at L2.)
  lines read: 178378648 L1 and meta.json; bio_1d53487c6cf7 L2
```

```
VAR-118 / VAR-149 / VAR-150 / VAR-151   source metadata wrong
  claim says: all four claims check out exactly. VAR-118: L129 — "Given the high
    sensitivity of colocalization results to the choice of priors, we use
    model-based priors computed with enloc", with the 49 tissues and 87 traits.
    VAR-149: 43 cell type-tissue combinations at L42 (body text, not only the Fig. 1
    caption at L43) and 3,347/987, 85 per cent, 21 per cent at R2 < 0.2 at L44.
    VAR-150: 13,702 and 2,938 at 40 per cent FDR, 1,370 and 89, 467/1,370 = 34 per
    cent at L52. VAR-151: four and five tissues against 11 and 12, restricted to the
    two cell types mapped in more than ten tissues, at L49.
  source says: the provenance sentence repeated in all four notes — "no journal
    version having been located" — is wrong. `search -s abstracts` on the exact
    title returns the published version as its first hit, and I read its meta.json:
    doc **18886770**, pub_year 2020, title "Cell type–specific genetic regulation of
    gene expression across human tissues", doi **10.1126/science.aaz8528**, pmid
    32913075, pmcid PMC8051643, `text_access: abstract_only`. The body is still
    unavailable (a cat of PMC8051643/content.lines returns nothing and
    `lookup pmid 32913075` says "No documents found" — which per brief 1 is not
    evidence of absence either way), so the lines must stay the preprint's and
    `preprint: true` is right. But SCHEMA says record the journal DOI when one
    exists, and the file instead carries journal "bioRxiv", year 2019 and doi
    10.1101/806117 while the bibkey says `kimhellmuth2020celltype` — three answers
    for one work inside one record. VAR-149's note also contradicts itself: "Preprint
    lines; published in Science" in one sentence, "no journal version having been
    located" in the next.
  Also undeclared on all four: see D2 — Kim-Hellmuth is first author of this paper
    and of VAR-136–138's paper.
  lines read: bio_f23419926c04 L42, L43, L44, L49, L52, L129; 18886770 meta.json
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
    and eCAVIAR (Hormozdiari et al., 2016)". This paper's byline, read at L3, is
    "Noah J Connally, Sumaiya Nazeen, Daniel Lee, Huwenbo Shi, John
    Stamatoyannopoulos, Sung Chun, Chris Cotsapas, Christopher A Cassa, Shamil R
    Sunyaev"; the byline of Chun et al. 2017 at PMC5374036 L3 is "Sung Chun,
    Alexandra Casparino, ... Shamil R Sunyaev, Chris Cotsapas". JLIM is this group's
    own method, and JLIM is the method that implicated the most genes of the three.
    The note says only "three published methods applied to one dataset by one
    group", which reads as neutrality. VAR-103's note does record the three shared
    names against the predecessor paper, so the fact is in the file — it is absent
    exactly where the three-way comparison is made.
  lines read: PMC9842386 L41, L3; PMC5374036 L3
```

```
VAR-143  number wrong
  claim says: "1,052 expression QTLs colocalising with at least one of 25
    neurological traits, 485 of them found only in that dataset, which the authors
    describe as roughly 10 per cent more colocalisation events than the 5,028
    obtained from expression QTLs across all 48 GTEx tissues"
  source says: all of that is exact against the preprint lines (L19, L52, L53).
    But the record is cited by the journal DOI 10.1038/s41588-021-00801-6, and the
    published version of this work **is in the corpus**: doc **12646363** (pub_year
    2021, same DOI, pmid 33664506, abstract-only). Its abstract, found with
    `grep --source abstracts "1,284 eQTL" /papers/`, reads "...1,284 eQTL colocalize
    with known neurological trait risk loci, and 46% are not found in the
    Genotype-Tissue Expression (GTEx) catalog." So the note's assertion that the
    counts moved between versions is **correct and anchorable** — my earlier reading
    that it could not be checked was wrong, and the fix is a promotion, not a
    deletion: the published counts are SCHEMA kind 1 (a missing fact at a line) and
    now have an anchor, 12646363 L1. As the record stands, a chapter sentence citing
    `jerber2021populationscale` will print 1,052 and 485 and ~10 per cent, three
    numbers the cited paper does not contain, while its own note forbids using them.
    (The note's "46 per cent" is independently derivable from the preprint —
    485/1,052 = 46.1 per cent, and the preprint abstract itself says "nearly half" —
    so the whole weight of the version discrepancy sits on 1,284.)
  lines read: bio_f29672cc6d87 L19, L52, L53 and meta.json; 12646363 meta.json and
    abstract via grep --source abstracts
```

---

## Claim-level defects

```
VAR-117  qualifier lost
  claim says: "the SMR with HEIDI procedure declared significant heterogeneity ...
    for 15 per cent of simulated loci where the causal variant was in fact shared,
    which places a floor on that method's false-negative rate independent of the data"
  source says: the 15 per cent is right ("the method called significant heterogeneity
    on 15% of H1", L50) but the same line records a configuration choice the record
    omits: SMR/HEIDI was run "with default parameters except the p-value threshold to
    select the top associated eQTL (peqtl-smr, default 5 × 10−8), which was relaxed
    to 0.01 in order to enable the test on simulated disease-eQTL pairs with weak
    eQTL association". A method run outside its own default threshold, in a rival's
    simulation design, is not a floor "independent of the data". The note says only
    "performed by the authors of a competing method" — true (JLIM is theirs, L17 and
    L50) but it does not reach the threshold change.
  lines read: PMC5374036 L17, L50
```

```
VAR-123  scope too wide
  claim says: "The authors of the colocalisation audit list context dependency as
    their leading candidate explanation"
  source says: L76, the anchor, is a row of Table 4 and ranks nothing — the note
    correctly says it is "drawn from a table headed as proposed explanations", and the
    three forms (cell type L76, developmental timing L77, cell state or environment
    L78) are right. Ranking language can only come from the body at L73, which says
    "One likely model involves context-dependent gene expression" and then names a
    second: "A complementary model may incorporate heterogeneity of gene expression
    or the variance of expression across relatively short time scales", with both
    qualified by thresholding or buffering. A grep for
    "most likely explanation|leading|likeliest|most plausible" over the document
    returns nothing. "One likely model" among several is not "their leading candidate
    explanation". The protective half of the claim — "present each as a model to be
    tested rather than as a result" — is well supported (L74: "A summary of proposed
    models").
  lines read: PMC9842386 L73, L74, L76-L78
```

```
VAR-136  qualifier lost
  claim says: "Stimulating monocytes from 134 individuals with three microbial
    ligands at two time points ..."
  source says: L52 — "In total, 185 healthy male volunteers of German descent were
    recruited", reduced to 134 after quality control. Neither claim nor note records
    that the cohort is male-only and of one ancestry, in a chapter where VAR-135
    does name its cohort ("432 healthy Europeans") and where an ancestry section
    exists. Everything else checks: 417 reQTLs and the 3-18 per cent range (L19,
    L33), 13-51 per cent treatment-specific and 32-64 per cent time-point specific
    (L34). Note for a later reviewer: the *abstract* says "three time points" while
    the claim says two — the claim is right, not the abstract. L24, L27 and L28 all
    give two post-stimulation time points (90 min and 6 h) for the 134-donor eQTL
    cohort and seven conditions in total, which is what the note says.
  Also undeclared: see D2.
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
    1,128 and 1,165 relaxed-threshold annotations while VAR-136 next door reports
    417, and a paragraph that puts the two together will read them as one set.
    (In the paper's favour, L89 also reports robustness across three input cut-offs.)
  Also undeclared: see D2.
  lines read: PMC5559603 L43, L89
```

```
VAR-138  qualifier lost
  claim says: "10 of them with no expression QTL at all in unstimulated cells"
  source says: L41 — "For ten of these reQTL genes the eQTL was absent under
    baseline condition (p baseline > 0.01)". "Absent at a nominal p above 0.01" is a
    detection threshold; "no expression QTL at all" is an unscoped absence. The
    four-locus count and the 29 high-LD genes are exact, and the note's "coloc with
    a shared-variant prior of ten to the minus six" is confirmed at L84. Not
    recorded anywhere: the colocalisation call used a non-standard rule,
    "PP3 + PP4 ≥ 0.90 and PP4/PP3 ≥ 3" (L41, L84), so "four loci with strong
    evidence" is not comparable with the PP4 > 0.5 and rcp > 0.5 counts elsewhere
    in this file.
  Also undeclared: see D2.
  lines read: PMC5559603 L41, L84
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
  Also undeclared: see D5; and the version problem in VAR-143 applies to this
    record's source block too.
  lines read: bio_f29672cc6d87 L53
```

```
VAR-156  qualifier lost
  claim says: "that cohort showed higher overall specificity than the first, 63 per
    cent against 34 per cent"
  source says: exact at L52. The problem is that the file now gives three figures
    for OneK1K specificity, in three records, with no note reconciling them: 31.1
    per cent (L36, VAR-133), 30 per cent (L38, VAR-153, where the source itself
    rounds) and this 34 per cent (L52). L36 and L38 say explicitly that theirs are
    cis-eQTL specificity; **L52 does not say what its 34 per cent is specificity
    of**, only that it is OneK1K against CLUES in a sentence about cis-eQTL
    heritability. So I cannot say the three are the same quantity, which is exactly
    the problem: nor can a writer. The replication framing is otherwise sound, and
    the note's "independent cohort of different ancestry and health state" is
    confirmed by the methods at L96 (70 European controls, 65 European patients, 74
    Asian patients).
  Also undeclared: see D3.
  lines read: PMC13754615 L36, L38, L52, L96
```

---

## Undeclared dependences (D1–D7)

Each block below is the finding for every record listed. These records carry no
defect in the claim sentence; the defect is a missing sentence in the note, which
brief 1 requires ("in `note:` say whether the two share authors or a laboratory").

```
D1  VAR-108, VAR-109, VAR-110, VAR-111, VAR-157, VAR-158, VAR-159
  The method critique and the colocalisation figures are one lineage.
  bio_1d53487c6cf7 L2 "Abhay Hukku, Milton Pividori, Francesca Luca, Roger
  Pique-Regi, Hae Kyung Im, Xiaoquan Wen" against PMC7836161 L3, which contains
  Milton D. Pividori, Xiaoquan Wen and Hae Kyung Im. Full first names on both
  sides. The two also share data and software: Hukku's 4,091-trait analysis uses
  fastENLOC (Wen's method) over PhenomeXcan, and L115 confirms reference [6] is
  "Pividori, M. et al. Phenomexcan" — their own GWAS resource; Barbeira's analysis
  uses enloc over GTEx v8. See VAR-158 above for the citation that closes the loop.
  Declared nowhere. VAR-110's note does say the power comparison is "by the authors
  of one of the two methods", which is the right instinct applied to the wrong
  scope.
  Also in this lineage: VAR-116 (four shared names, see above), VAR-118/149-151
  (Wen and Im, declared on VAR-118 for the VAR-157-159 direction only), and
  VAR-145/146 (D4).
```

```
D2  VAR-136, VAR-137, VAR-138  (and noted on VAR-118, VAR-149, VAR-150, VAR-151)
  Sarah Kim-Hellmuth is **first author of both** PMC5559603 (L3: "Sarah
  Kim-Hellmuth, Matthias Bechheim, ... Stephane E. Castel, ... Tuuli Lappalainen,
  ...") and bio_f23419926c04 (L2: "Sarah Kim-Hellmuth *, François Aguet, ...
  Stephane E. Castel, ... Tuuli Lappalainen *"). Three shared names, full first
  names both sides: Kim-Hellmuth, Castel, Lappalainen. Kim-Hellmuth and
  Lappalainen are also on PMC7836161 L3 (VAR-157-159). These are the file's two
  "context explains the gap" measurements — stimulation response QTLs and
  cell-type interaction QTLs — and the chapter is likely to pair them. Declared
  nowhere.
```

```
D3  VAR-133, VAR-147, VAR-148, VAR-153, VAR-154, VAR-155, VAR-156
  Same cohort, shared author. VAR-133/153-156 analyse 928 OneK1K donors
  (PMC13754615 L31); VAR-147/148 analyse 982 OneK1K donors (med_681f0a9e6da7 L1,
  L6). PMC13754615 L3 gives "Joseph E. Powell"; med_681f0a9e6da7 carries no byline
  in the document and its Crossref list gives "Powell, J. E." — so this match is
  full-name on one side and initials on the other. These are the file's two
  "modelling context recovers hidden regulation" results and they are one cohort.
  Declared nowhere. (The L1 anchor shared by VAR-147 and VAR-148 **is** properly
  declared on both sides, as SCHEMA requires.)
```

```
D4  VAR-145, VAR-146
  The counterweight is inside the lineage. PMC8248987 L3: "Anthony S Findley, Alan
  Monziani, Allison L Richards, Katherine Rhodes, Michelle C Ward, Cynthia A
  Kalita, Adnan Alazizi, Ali Pazokitoroudi, Sriram Sankararaman, **Xiaoquan Wen**,
  David E Lanfear, **Roger Pique-Regi**, Yoav Gilad, **Francesca Luca**" — three
  names shared with bio_1d53487c6cf7 L2, full first names on both sides, and one
  (Wen) shared with VAR-116, VAR-157-159 and VAR-118/149-151 as well.
  `notes-ch10.md` presents VAR-145/146 as "the counterweight" to the
  context-dependence explanation; it comes from the same laboratory group as the
  colocalisation critique. Declared nowhere.
```

```
D5  VAR-139, VAR-143, VAR-144
  45445921's Crossref list gives "HIPSCI Consortium; Alasoo, K.; ... Gaffney, D.
  J."; bio_f29672cc6d87 L2 gives "... MA Lancaster, JC Marioni, FT Merkle, O
  Stegle *, DJ Gaffney" with HipSci also on the record. Gaffney on both, initials
  on both sides. `notes-ch10.md` uses VAR-139 as "the mechanism that bounds the
  whole explanation" against the context records, VAR-143/144 among them.
  Declared nowhere.
```

```
D6  VAR-142
  30587248's Crossref list gives "Strober, B. J.; Elorbany, R.; **Rhodes, K.**;
  Krishnan, N.; Tayeb, K.; Battle, A.; **Gilad, Y.**"; both names appear in full on
  PMC8248987 L3 as Katherine Rhodes and Yoav Gilad (VAR-145/146). Two records about
  dynamic and environment-dependent effects from one laboratory. Initials only on
  the Strober side, which is abstract-only. Declared nowhere.
```

```
D7  VAR-131, VAR-132, VAR-134
  VAR-124's note names "VAR-132, VAR-133 and VAR-134" as the three records bearing
  on whether trans effects can be set aside. All three pairs among them are linked:
  PMC8432599 L3 and bio_77ddc50f6e7d L2 share Jonathan K. Pritchard (full name both
  sides), as do PMC8432599 and 37076845 (Crossref "Pritchard, J. K."); PMC8432599
  L3 and PMC13754615 L3 share Joseph Powell; and 37076845's "Liu, X." is Xuanyao
  Liu, who appears by full name on PMC13754615 L3 — so VAR-134's omnigenic trans
  model and VAR-133's trans heritability estimate share an author. The VAR-134 side
  is Crossref initials only, so that one pair rests on initials plus the shared
  Pritchard-group provenance. Declared nowhere, and VAR-124's note invites exactly
  the reading these overlaps forbid.
```

### Overlaps recorded but not flagged

Material only if the chapter pairs the records; it currently has no reason to.
PMC8432599 (VAR-131/132), a 110-author consortium paper, accounts for most of
them, which is why I do not flag its counterparts: with bio_f23419926c04 (Andrew
Brown, Dermitzakis, Kasela), bio_f29672cc6d87 (Bonder, Stegle), med_681f0a9e6da7
(Powell), 30587248 (Battle), 75502689 (Fairfax, Knight). Also 175727089 ×
PMC5374036 (De Jager, mid-list on a 17-author paper, different point —
VAR-152 therefore stays `ok`); 178378648 × PMC8248987 (Luca, Pique-Regi, Wen —
covered by D1 and D4).

**Genuinely unconnected.** Only three islands, not five: PMC5695635
(VAR-106/107, three authors), PMC6459842 (VAR-140/141, three authors) and the
Wallace pair PMC7192519 + PMC8504726 (VAR-112–115), which share only each other —
sole authorship verified as "Chris Wallace" at L3 of both, so VAR-115's note is
right that these four records are one person on their own method.

---

## Minor observations on rows marked `ok`

- **VAR-103** — the unit wording is the paper's own. L18 "77/5,749 pairs" and
  ">75% of tested disease-eQTL pairs", L20 "the subset of 77 disease/eQTL pairs";
  but L20 also says "59/77 (77%) of effects are restricted to one cell population"
  and "The remaining 18 effects are detected in multiple cell populations", so a
  pair is counted once across the three populations and "disease-gene pairs" is a
  fair rendering. (An earlier draft of this report flagged it; that was wrong.)
  The rest is exact, including 4/34 = 12 per cent and 6/10 = 60 per cent, and the
  note's "abstract rounds this to about 25 per cent" is confirmed at L13.
- **VAR-109** — "better-powered" is the source's "well-powered", defined at L66 as
  more than 50 expected colocalisation sites; neither claim nor note gives the
  definition. "Upper bound on empirical power" is the source's own phrase at L66.
- **VAR-121** — the 128 genes are the paper's "Mendelian subset of putatively
  causative genes" (L55); the claim says "128 of the candidate genes". The chain
  128 → 37 → 32/25 → 5/25 keeps the scope traceable.
- **VAR-124** — anchored on a row of Table 3 ("Proposed explanations for negative
  results", caption L64), i.e. the authors' rebuttal column, not body prose. The
  claim describes it accurately as "the stated grounds", but unlike VAR-123's note
  this note does not say the anchor is a table. The substance is also at L63.
- **VAR-120** — the note's "inconsistent effect directions" is not at L54 but is
  exact at L104.
- **VAR-132** — the note's "the authors' own earlier analysis" is confirmed:
  reference [5] at L236 is Westra et al. 2013, and Harm-Jan Westra is the third
  author here (L3). Cohort overlap not verified directly.
- **VAR-153** — "cancels much of the cell-type-specific signal rather than merely
  diluting it" is the project's mechanism gloss; L38 says only that the deflation
  "is expected because bulk tissues mix cell types" and points to Supplementary
  Note 1.
- **VAR-154** — the comparator is right: L46 defines GCTA eGenes as "the top 200
  bulk eGenes, as defined by applying GCTA to OP expression", and OP is the bulk
  proxy. The source's other comparators are omitted from the claim (DEGs 4.9 per
  cent, cell-type-shared eGenes 3.1 per cent), so 3.1 per cent must not be written
  as "every other gene set".
- **VAR-152** — the note's "direction of the constraint result agrees with VAR-125
  and VAR-156" compares unlike contrasts: VAR-125 is eQTL genes against matched
  control variants; VAR-152 and VAR-156 are cell-type-level against tissue-level.
  Compatible, not the same measurement.
- **VAR-134** — claim and quote are exact against L1, and meta.json confirms
  pub_year 2018 with doi 10.1101/425108, so the bioRxiv metadata and
  `preprint: true` are right. "No journal version having been located" is a
  statement about the corpus and is the acceptable form of that sentence — compare
  VAR-118 and VAR-143, where the journal version is in fact present.
- **VAR-139** — the record's `authors:` puts "HIPSCI Consortium" ahead of Alasoo, a
  Crossref group-author artefact that will render as the first author. Same pattern
  mid-list in VAR-131/132. No claim names an author, so nothing is misattributed in
  prose yet.
- **VAR-141** — the note's "the authors state explicitly that colocalisation and
  Mendelian randomisation would be needed" is confirmed at L64, not at the anchor.
  Worth keeping: the paper's own Fig. 5c caption calls its LD overlap
  "colocalization" (L47) and the record correctly refuses that word.
- **VAR-114** — the note's claim about the published version holds: 5 × 10−6 appears
  at both L31 and L50. The preprint's L45/L65 could not be checked from the
  published record.
- **VAR-150** — the handling of the mislabelled percentages is exactly right and
  worth keeping: the source writes "1,370 (10.3%) ... and 89 (3.7%)", while
  1,370/13,702 = 10.0 per cent and 89/2,938 = 3.0 per cent, so the record omits the
  percentages and says why.
- **VAR-151** — the claim ends with an interpretive clause the source does not
  carry; L49 concludes only that "incorporating cell type composition is essential
  for characterizing the sharing of genetic regulatory effects across tissues".
  VAR-149's 3,347 drops the source's "protein coding and lincRNA".

---

## Anchor sharing

Four records now rest on **PMC9842386 L41**: VAR-001, VAR-002, VAR-101, VAR-102.
The four quoted spans are mutually non-overlapping and state four different
findings (91.1 per cent of genes have an eQTL; the per-method counts; the 18-gene
union; the authors' estimand distinction), and L41 is a long results paragraph, so
this is the legitimate case the amended rule describes. Two problems anyway:

- the declaration is one-sided. VAR-101 and VAR-102 both name the others; VAR-001
  and VAR-002 have **no `note:` field at all**. SCHEMA requires it on both, and a
  reviewer meeting VAR-001 first cannot tell this from a double count.
  VAR-001/VAR-002 are outside my block.
- the written exception says "**two** records may share an anchor". Four is beyond
  its wording though within its spirit. A ruling would settle it.

In my block the sharing is handled correctly and on both sides: VAR-143/VAR-144
(bio_f29672cc6d87 L53) and VAR-147/VAR-148 (med_681f0a9e6da7 L1).

No record in VAR-101–159 rests on a caption as its sole anchor. Closest:
VAR-123 (Table 4 row, declared), VAR-124 (Table 3 row, not declared). VAR-149's
"43 cell type-tissue combinations" is in the body at L42, not only in the Fig. 1
caption at L43.

---

## Out of block: the `notes-ch10.md` checklist

### "From agent B (splicing QTLs)" — the three live claims

Every record this section names (VAR-170, 176, 177, 178, 203, 205, 219) is outside
VAR-101–159. I read the cited lines anyway, as instructed. **No verdict rows**:
these are not my records and I checked only the notes' statements about them.

**Item 1 — the 52-per-cent overlap. Holds, but it is one-sided.** PMC7851174 L27
says "We found that 52% of the identified sQTLs are also eQTLs for the same gene
and tissue, although the top sQTL coincides with the top eQTL only in 3% of the
cases", and then, exactly as VAR-178 reports, "This is partially due to our sQTLs
being able to involve transcriptional termini, in addition to canonical splicing
events." But the **next sentence of the same line** gives a second reason the note
drops: "It also indicates a substantial degree of co-regulation of gene expression
and splicing, either at the level of transcription ... or at the level of
transcript stability". So the authors attribute the overlap partly to their
phenotype definition and partly to real co-regulation. A chapter that qualifies
the 52 per cent as a phenotype artefact, full stop, would overcorrect in the
other direction.

**Item 1, second half — VAR-177's 58 against 34 per cent. Numbers hold; the
comparison does not.** L26: "Around 34% of sQTLs are related to at least one AS
event involving internal exons and/or introns ... In addition, 58% of sQTLs are
associated with events affecting first/last exons and UTRs." The same line opens
"sQTLs generally involve multiple events (on average 2.63)", and the 34 per cent
is "at least one" such event. The two categories are therefore **not disjoint and
do not partition anything**; the notes' "58 per cent ... against about 34 per cent
internal exons" reads as a partition and must not be written that way.

**Item 2 — the figure caption. Cannot check from here.** It is a statement about
the chapter, which brief 2 forbids me to read, plus a caption in an unnamed
consortium document. Within-document greps for
"direction of splicing|splicing direction|difficult to define" over the two
consortium documents my out-of-block reads touched (PMC7851174 and PMC9470536)
return nothing, and a grep for allelic imbalance in PMC7851174 finds only
allele-specific RBP binding (L44, L45, L110), which is a different measurement.
Scope this as "not found by within-document grep in those two documents", not as
absence.

**Item 3 — "the independence argument has two independent bounds". Does not hold
as written, and one half inverts its source.**

- *VAR-205 is a proposal, not a finding.* PMC11387194 L42: "previous studies have
  found that the leading eQTL and sQTL signals for a given gene tend to be
  independent. To reconcile these observations, we provide two mutually compatible
  explanations: (1) an eGene's top sQTL signal is often a p-QTL, not an
  expression-modifying u-sQTL ... and (2) many genes have multiple eQTLs, and
  u-sQTLs may contribute to expression even when they are not the lead eQTL." The
  content is as the notes describe, but the authors offer it to *reconcile* an
  observation they accept, and call their two explanations "mutually compatible" —
  not independent. "Argues the apparent independence is an artefact" states as a
  result what the source offers as a proposal.
- *VAR-219's own paper concludes the opposite of the bound it is cited for.*
  PMC6459842 L39 and L40 give the figures exactly: of 155 sQTLs overlapping an
  eQTL, 21 causal (~14 per cent) and ~57 per cent reactive. But L40 continues:
  "Extending our analysis to the 513 sQTLs that present marginal associations with
  gene expression but do not overlap an eQTL, we found that the occurrence of
  causal sQTLs increased to 34%, whereas that of reactive sQTLs decreased to ~5%."
  The split reverses on the larger set, and L41 concludes: "these analyses indicate
  that the genetic determinants of isoform usage and gene expression are **largely
  independent**; yet, when they are not, the regulation of AS through modulation of
  the transcription rate seems to be the predominant model." So this paper supports
  the chapter's independence statement and bounds only the overlapping minority.
  Cited as a bound on independence, it would invert its own conclusion.
- *VAR-203 holds and is narrower than it sounds.* L41: "We detected a significant
  effect for 89% of reactive sQTLs, compared with 25% of sQTLs that do not
  correlate with expression (OR = 24.2, Fisher's exact p < 9.1 × 10−28)". The odds
  ratio is about transcription-rate effects within the reactive subset, so it
  bounds the mechanism of that minority, not the independence claim.
- *And the two bounds are not two.* VAR-219 and VAR-203 are adjacent lines of one
  document, PMC6459842 — **the same document as VAR-140 and VAR-141 in my block**.
  So item 3 rests on one paper plus VAR-205's proposal, not on two independent
  bounds.

**"The phenotype decides the catalogue" — holds.** PMC7851174 L59, in the
discussion, ends "...showing that the splicing phenotype employed for sQTL mapping
is a major determinant of the resulting sQTL catalog", comparing their
RSEM + sQTLseekeR2 set against the consortium's LeafCutter + FastQTL set.

**VAR-170 — holds, and it is as good as the notes say.** PMC9470536 L24: "Combining
the sQTL results from THISTLE and LeafCutter and QTLtools, there were 1,864,200
unique cis-sQTL SNPs for 12,794 sGenes ... There were 4,192 and 3,489 sGenes unique
to THISTLE and LeafCutter and QTLtools, respectively, and 5,113 common sGenes for
both ... For 2,858 of the 5,113 common sGenes, the THISTLE sQTL signal was distinct
from the LeafCutter and QTLtools sQTL signal as indicated by a COLOC PP3 value
>0.8". So the 12,794 is indeed the union of two phenotypes, and the distinctness
test is the same COLOC PP3 > 0.8 criterion the same paper uses at L26 for the
sQTL-against-eQTL comparison, where it yields "approximately 61%,
(4,377 + 3,405)/12,794". Not verifiable on these lines: "the same 2,865 brain
transcriptomes" — that figure is elsewhere in the paper.

**"A ruling needed" — the amendment already settles it.** VAR-178 and VAR-012 share
PMC7851174 L27 with non-overlapping quotes ("We found that 52% of the identified
sQTLs are also eQTLs for the same gene and tissue" against "This is partially due
to our sQTLs being able to involve transcriptional termini...") and different
findings, and L27 is a long results paragraph. SCHEMA's exception was **widened on
2026-12-04 to cover exactly this case**, so the pair is permitted and VAR-178 need
not be folded into VAR-012. What is missing is the declaration: **VAR-012 has no
`note:` field at all**, so only one side declares the pair — the same defect as
VAR-001/VAR-002 above.

### "From agent A (the colocalisation gap)" — my own block's section

**Holds as written.** VAR-101's three per-method figures and the 18-gene union;
VAR-102 as the authors' own estimand statement; VAR-157's 66.2 and 48.9 per cent
and "not a power problem"; VAR-118's prior sensitivity and the replaced defaults;
VAR-111's single inflating factor; VAR-108's 59.0 and 22.0 per cent;
VAR-106/VAR-107's 5.3 → 18.4 → 24 per cent with the warning that the denominators
differ; VAR-135, VAR-136, VAR-140, VAR-141, and VAR-138's four loci; VAR-121's 86,
68 and 20 per cent; VAR-150's mislabelled 10.3 and 3.7 against actual 10.0 and
3.0; "the audit shares three authors with its own predecessor" (Chun, Cotsapas,
Sunyaev, both bylines read); "two context-mapping methods share an author and both
reanalyse the same cohort" (Powell, OneK1K — verified, and **neither record
declares it**, which is D3).

**Does not hold, or would be wrong if copied into prose.**

1. **"VAR-157 ... it bounds every colocalisation fraction in the chapter."** The
   authors say on that same line that the limitation is not inherent to
   colocalisation but to GWAS meta-analysis data. The bound is the project's
   extrapolation; the chapter must own it in its own voice or not write it.
2. **"VAR-125 ... trait genes are more constrained, 26 against 12 per cent."**
   Wrong comparison. L32 gives two controlled contrasts: GWAS genes 26 per cent
   against *their matched controls* 21 per cent, and eQTL genes 12 per cent against
   *their matched controls* 18 per cent. The checklist collapses them into
   26-against-12 and drops both control arms. VAR-125 itself states all four
   numbers correctly. Same collapse in "43 against 22 per cent within 10
   kilobases", which is eQTLs against GWAS hits with the 23 and 17 per cent matched
   controls dropped — VAR-129 again has all four.
3. **"VAR-139 ... about 60 per cent of stimulus-specific QTLs already alter
   chromatin in the naive state."** The denominator is stimulus-specific eQTLs
   *with a detectable effect on chromatin*. The abstract says so and VAR-139's note
   says so; the checklist sentence drops it.
4. **"VAR-109 ... across 4,091 traits, detected colocalisations are 10.7 per cent
   of expected."** The 10.7 per cent applies only to the well-powered trait-tissue
   pairs (more than 50 expected sites). VAR-109 scopes it correctly.
5. **Id pairings are loose in three places.** "VAR-147 and VAR-148: ... 197 of 270
   colocalised loci not recovered statically" — that is VAR-147; VAR-148 is the
   adipose 36-92 per cent record. "VAR-145 and VAR-146: ... not enriched, and in one
   cell type depleted" — both halves are VAR-145; VAR-146 is the 80.5 per cent
   record. "VAR-112 ... only four allowing multiple causal variants" — the source
   says four *considered* the possibility, which is what VAR-112's claim says.
6. **"Five other sources share no authors with it or with each other"** (the
   independence section). False: see D1–D7 and the matrix. Only three islands exist
   in my block.

**"Four incompatible overlap figures are now in one file."** Understated for my
block alone, which adds at least seven further non-interchangeable quantities: 8.2
per cent of 220 nominated genes and 12.2 per cent of 147 (VAR-001); 4.8/6.8/5.4
per cent per method of 147 (VAR-101); 21 per cent of 260 autoimmune loci, with ~25
per cent in the same paper's abstract (VAR-103); 5.3 → 18.4 per cent and 24 per
cent of 38 lupus loci (VAR-106/107); 10.7 per cent of *expected* colocalisations
(VAR-109); ~8 per cent of GWAS hits and ~10 per cent *additional* colocalisations,
both second-hand (VAR-127); 15 per cent of 23,963 genes and 5 per cent with a
colocalised splicing event (VAR-159); ~10 per cent additional against 5,028
(VAR-143). VAR-159's note names four denominators explicitly and is the model the
others should follow. Only two pairs in the block are matched-denominator
comparisons: VAR-106/VAR-107 (one cohort, five resolutions) and VAR-154 (equal-size
gene sets). Out of block, VAR-170 is a third and the best of them.

**"Provenance, three answers."** Confirmed, and for two more works than the section
names. `bio_f23419926c04` has three answers inside the file (bioRxiv 2019 plus
preprint DOI in `source`, "published in Science" in VAR-149's note, "no journal
version located" in all four notes), and the published record — doc 18886770,
Science, 10.1126/science.aaz8528 — is in the corpus and was missed.
`bio_f29672cc6d87` is the same shape: the published record is doc 12646363, and it
carries counts that differ from the claim's (see VAR-143).

**"One lineage carries three load-bearing things."** In my block that lineage
carries seven, and there is a second lineage the section does not name. From
Hukku / Barbeira / the GTEx cell-type companion (Wen and Im throughout, Pividori
across the first two, twelve shared names between the last two — Aguet, Ardlie,
Barbeira, Bonazzola, Hamel, Im, Kim-Hellmuth, Lappalainen, Segrè, Stephens, Wang,
Wen, counted off the two bylines) come: the method critique, the false-negative
rates, the coloc-against-fastENLOC power ratio, the prior-sensitivity statement,
the height-against-height control, the GTEx colocalisation counts and the
interaction-QTL counts — and Barbeira's stated reason for choosing enloc cites
Hukku. Findley (VAR-145/146), the "counterweight", is in the same lineage (D4),
and Kim-Hellmuth 2017 (VAR-136–138) joins it through its own first author (D2).
The second lineage: Connally (VAR-001/002, 101/102, 119–124), Chun (VAR-103–105,
117) and JLIM — one of the three methods VAR-101 compares — share Chun, Cotsapas
and Sunyaev.

---

## Scope of my negatives

- "No journal version located" was refuted for `bio_f23419926c04` and
  `bio_f29672cc6d87` by `search -s abstracts` and `grep --source abstracts`
  respectively, each confirmed by reading the published record's meta.json. I did
  **not** run the same check for every preprint-sourced record:
  `bio_1d53487c6cf7`, `bio_77ddc50f6e7d` and `bio_f29672cc6d87` already carry
  journal DOIs, and `37076845` and `med_681f0a9e6da7` carry preprint DOIs
  consistently. `bio_77ddc50f6e7d` carries the **preprint title** ("Limited overlap
  of eQTLs and GWAS hits due to systematic differences in discovery") against the
  journal DOI, whose published title, read in Chen et al.'s reference list at L150,
  is "Systematic differences in discovery of genetic effects on gene expression and
  complex traits" — worth a look by whoever owns the bibliography, though the
  bibkey `mostafavi2023systematic` matches the published title.
- Whether a PMC full-text record of the Science version of `bio_f23419926c04`
  exists is unresolved: a cat of PMC8051643 returns nothing and
  `lookup pmid 32913075` says "No documents found", and brief 1 says neither is
  evidence of absence.
- The figure-caption item (agent B's item 2) is scoped as "not found by
  within-document grep in PMC7851174 and PMC9470536", not as absence.
- Cohort overlap between Võsa et al. and Westra et al. 2013 was not verified, only
  the shared byline and the reference.
- Dependence findings resting on an initials-only author list on one side are
  marked so in D3, D5, D6, D7 and VAR-116. Everything else was confirmed against a
  full byline on both sides.
- `paperclip grep` with a pattern containing `1284` returned an unrelated 30 KB
  figure-description line twice; the corpus-wide `grep --source abstracts` with a
  longer phrase worked and is what the VAR-143 finding rests on.
- Verdicts are about the records, not the chapter, which I did not read.
