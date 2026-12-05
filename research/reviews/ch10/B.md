# Reviewer B — claim records against their sources

Block: `research/10-variants-qtl.yml`, **VAR-101 to VAR-159**. All 59 ids in that
range exist; the file's next id after VAR-159 is VAR-161, so there is no VAR-160
to look for.

## How this was checked

Every cited line opened with `paperclip cat --lines <n>-<n>` on
`papers/<id>/content.lines` and read with surrounding context. The block's 59
claims sit in **22 documents**; six more were opened for the out-of-block
checklist section and the provenance checks (PMC7851174, PMC9470536,
PMC11387194, and the three published-version records 12646363, 18886770 and
32525871; PMC6459842 was already in the block), so 28 in all. Quote
byte-exactness is `verify_claims.py`'s job and was not re-checked; every quote I
read was present in the line cited.

The year rule was tested rather than eyeballed: a script matched the `claim:`
block of all 59 records (59 of 59, printed, so it could not pass silently by
matching nothing) and scanned both `claim:` and `topic:` for any four-digit year.
**None contains one**, so no claim can disagree with its `source.year`.

Author lists were **not** taken from the records' `authors:` fields where a
document carries a byline. Bylines read at `content.lines` L3, except
`bio_1d53487c6cf7`, `bio_77ddc50f6e7d`, `bio_f23419926c04` and
`bio_f29672cc6d87`, which put the byline at **L2**. Read for: PMC9842386,
PMC5374036, PMC5695635, PMC5559603, PMC6459842, PMC7192519, PMC8504726,
PMC7836161, PMC8248987, PMC8432599, PMC13754615, PMC11387194, and those four
preprints. **No byline in the document:** the six abstract-only records
(178378648, 37076845, 75502689, 45445921, 30587248, 175727089), where Crossref
initials in the record are all there is. For `med_681f0a9e6da7` the medRxiv body
begins at the introduction, but its **meta.json carries full first names**, which
is what the dependence finding there rests on.

Document-level overlaps were computed as a pairwise surname-plus-initial
intersection over all 22 `authors:` fields (output pasted in the matrix below),
then every match carrying a finding was re-confirmed against a full byline where
one exists. Matches that remain initials-only on a side are marked.

## Headline

The numbers in this block are in good order. **No arithmetic error, no reversed
direction, no number missing its denominator in a `claim:` sentence, and no year
inside any claim or topic line** (so the new `source.year` rule passes trivially
across all 59 — tested, see above). The defects are elsewhere:

1. **VAR-158's authority for "coloc performs worse" is VAR-108–111.** Barbeira et
   al. defer the comparison to their reference [25], which I read in their
   reference list: it is the Hukku et al. document behind VAR-108–111. The two
   bylines share Pividori, Wen and Im.
2. **VAR-116's note denies a dependence the record itself now carries.** The note
   says the author list is unavailable so overlap with VAR-108–111 "must not be
   assumed". The record's `authors:` field shares four names with VAR-108–111,
   first author included.
3. **VAR-157's source disclaims the generalisation its note rests on.** The same
   line ends by saying the limitation is not inherent to the colocalisation
   method but to the GWAS meta-analysis data.
4. **"No journal version having been located" is wrong, in five notes across two
   works, and always the same way.** `bio_f23419926c04` (VAR-118, 149, 150, 151)
   is published as doc **18886770** (Science 2020, 10.1126/science.aaz8528) and
   `37076845` (VAR-134) as doc **32525871** (Cell 2019,
   10.1016/j.cell.2019.04.014), both held in the corpus as abstract-only records.
   A third work, `bio_f29672cc6d87` (VAR-143/144), makes no such claim — it records
   the journal DOI correctly — but is published as doc **12646363** (Nature
   Genetics 2021), whose abstract gives **1,284** colocalising eQTLs where the
   claim gives 1,052. So that row is a different defect: a version mismatch
   between the claim's numbers and the DOI the record cites, and its note is
   right that the counts moved.
5. **Eight undeclared dependence pairings, covering 23 rows**, between records
   the chapter is likely to pair: among them the two OneK1K-based context models
   (VAR-133/153–156 and VAR-147), the two explanations of the gap that share a
   senior author (VAR-125–130 and VAR-134), and Kim-Hellmuth as first author of
   both VAR-136–138's paper and VAR-118/149–151's.

## One row per record, findings at document level

An undeclared author overlap is a property of a document pair, so it marks every
record drawn from both documents. I flag such an overlap only where the two
records bear on the **same point**, i.e. where the chapter could pair them as
independent evidence — usually because `notes-ch10.md` already pairs them. Every
other overlap is in the matrix without a verdict. One stated exception: on the
110-author eQTLGen consortium paper (VAR-131/132) a shared mid-list name is weak
evidence of a shared judgement, so I record those overlaps against the consortium
record and not against each small paper that touches it. Where two *small* papers
share a senior author directly (VAR-125–130 and VAR-134), I do flag both.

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
| VAR-125 | qualifier lost |
| VAR-126 | qualifier lost |
| VAR-127 | qualifier lost |
| VAR-128 | qualifier lost |
| VAR-129 | qualifier lost |
| VAR-130 | qualifier lost |
| VAR-131 | qualifier lost |
| VAR-132 | qualifier lost |
| VAR-133 | qualifier lost |
| VAR-134 | source metadata wrong |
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

19 `ok`; 33 `qualifier lost`; 5 `source metadata wrong`; 1 `scope too wide`;
1 `number wrong`. Of the 33 `qualifier lost`, **23 are the document-level
dependence finding alone** and carry no defect in the claim sentence; they are
grouped in **D1–D8** so the writer can see which pairs may not be cited as
independent. The ten with a claim-level defect are VAR-101, 116, 117, 136, 137,
138, 144, 156, 157, 158.

---

## Severe

```
VAR-158  qualifier lost
  claim says: "chose enloc over coloc after comparing them, on the stated grounds
    that coloc's single-causal-variant assumption drastically reduces performance
    in datasets as large and as allelically heterogeneous as GTEx"
  source says: L54 supports both halves, including that the choice followed an
    evaluation of the two methods. But the evaluation is not on that line: L54
    refers the reader to its reference [25] for the comparison of enloc against
    other approaches. Reference [25], read in the reference list at L147, is the
    Hukku et al. bioRxiv paper — the document behind VAR-108 to VAR-111. Bylines
    (PMC7836161 L3, bio_1d53487c6cf7 L2) share Milton Pividori, Xiaoquan Wen and
    Hae Kyung Im. So the note's "the comparison itself reported elsewhere rather
    than in these lines" is true but conceals that "elsewhere" is a paper by three
    of these same authors, already in this file as four records. VAR-110's
    coloc-is-half-the-power finding and this record's "after comparing them" are
    one body of work, not two.
  A second point on the same line: L54 justifies enloc by citing its method paper
    as reference [16], which the reference list at L138 gives as Wen, Pique-Regi
    and Luca, 2017. Xiaoquan Wen is a co-author of this analysis (L3). So the
    method chosen is a co-author's, and the comparison that justifies the choice is
    by three co-authors. Neither fact is anywhere in the record.
  lines read: PMC7836161 L3, L54, L138, L147; bio_1d53487c6cf7 L2, L35
```

```
VAR-157  qualifier lost
  claim says: "which those authors note cannot be attributed to lack of power
    because the second study was the larger"
  source says: that is right, and the two sample sizes on the line bear it out.
    What is missing is how the line ends. After the linkage-disequilibrium
    explanation the authors say in one sentence that the limitation is not inherent
    to the colocalisation method at all, but a limitation of the large GWAS
    meta-analysis results available. Neither claim nor note carries that sentence,
    and the note then adds "This is the sharpest available bound on every
    colocalisation fraction the chapter prints" — the inference those authors
    explicitly decline. On this record a writer can produce "even a positive
    control fails, so every colocalisation fraction is a floor", and the cited
    authors would dispute it. The caveat is a fact sitting at a line (SCHEMA kind
    1), so it is promotable rather than note-only.
  lines read: PMC7836161 L57
```

```
VAR-116  qualifier lost
  claim says: "Applying colocalisation and transcriptome-wide association testing
    to the same GTEx expression QTL data and the same four complex-trait GWAS gave
    markedly different sets of implicated genes"
  source says: the abstract makes two separate statements, which the claim fuses.
    The "markedly different" wording is the paper's motivating generality, and it
    is hedged — the results *can be* markedly different when the two approaches are
    applied to the same data. The four-GWAS analysis is named one sentence later as
    the thing that investigates it. *Can be* is not *gave*. Second, "one [class]
    they attribute to the resolution of the colocalisation test itself" is not in
    the abstract: the abstract says the second class can be understood and
    reconciled, and that they propose a locus-level colocalisation approach. That
    the cause is the test's resolution is an inference from the remedy, on an
    abstract-only record whose own note forbids asserting beyond the abstract.
  Worse, the note's independence statement is now false: it says the abstract-only
    record carries no author list, so overlap with VAR-108–111 "cannot be
    established here and must not be assumed". meta.json for doc 178378648 indeed
    carries no authors and no journal (read in full), which is why the bibkey is
    title-derived. But the record's own `authors:` field, marked
    `metadata_source: crossref`, reads "Hukku, A.; Sampson, M. G.; Luca, F.;
    Pique-Regi, R.; Wen, X." — four names shared with VAR-108–111 (Hukku, Pividori,
    Luca, Pique-Regi, Im, Wen), first author included. The note predates
    `resolve_metadata.py` filling that field and is now stale in the one direction
    that matters: this is the same group, not a second opinion. Initials only on
    the abstract-only side; the Hukku side is a full byline at L2.
  lines read: 178378648 L1 and meta.json; bio_1d53487c6cf7 L2
```

```
VAR-118 / VAR-149 / VAR-150 / VAR-151   source metadata wrong
  claim says: all four claims check out exactly. VAR-118: L129 states the prior
    sensitivity and the replacement of defaults with enloc-computed priors, with the
    49 tissues and 87 traits. VAR-149: 43 cell type-tissue combinations at L42
    (body text, not only the Fig. 1 caption at L43), and 3,347/987, 85 per cent,
    21 per cent at R2 < 0.2 at L44. VAR-150: 13,702 and 2,938 at 40 per cent FDR,
    1,370 and 89, 467/1,370 = 34 per cent at L52. VAR-151: four and five tissues
    against 11 and 12, restricted to the two cell types mapped in more than ten
    tissues, at L49.
  source says: the provenance sentence repeated in all four notes — "no journal
    version having been located" — is wrong. `search -s abstracts` on the exact
    title returns the published version first, and I read its meta.json and its
    abstract: doc **18886770**, pub_year 2020, title "Cell type–specific genetic
    regulation of gene expression across human tissues", doi
    **10.1126/science.aaz8528**, pmid 32913075, pmcid PMC8051643,
    `text_access: abstract_only`. Its L1 abstract describes the cell-type
    interaction QTL mapping and "hundreds of previously unidentified colocalized
    loci that are masked in bulk tissue" — **no counts**, so nothing in these four
    records can be re-anchored there and the preprint lines must stay. What has to
    change is the `source` block and the notes: SCHEMA says record the journal DOI
    when one exists, and the file instead carries journal "bioRxiv", year 2019 and
    doi 10.1101/806117 while the bibkey says `kimhellmuth2020celltype` — three
    answers for one work inside one record. VAR-149's note also contradicts itself:
    "Preprint lines; published in Science" in one sentence, "no journal version
    having been located" in the next.
  Also undeclared on all four: see D2.
  lines read: bio_f23419926c04 L42, L43, L44, L49, L52, L129; 18886770 L1 and
    meta.json; PMC8051643 (cat returns nothing) and `lookup pmid 32913075`
    ("No documents found") — neither being evidence of absence per brief 1
```

```
VAR-134  source metadata wrong
  claim says: (the claim is exact against L1 — the partition into direct effects of
    core genes and indirect effects of peripheral trans-regulators, and the
    co-regulation amplification argument, both stated by those authors as a proposal,
    which the note correctly records)
  source says: the same provenance error as VAR-118. The note says "no journal
    version having been located"; `search -s abstracts` on the exact title returns
    doc **32525871** as its first hit, and its meta.json gives pub_year 2019, title
    "Trans Effects on Gene Expression Can Drive Omnigenic Inheritance", doi
    **10.1016/j.cell.2019.04.014**, pmid 31051098, `text_access: abstract_only`. So
    the model the chapter wants to cite was published in Cell in 2019 and is in this
    corpus, while the record cites a 2018 bioRxiv preprint by its preprint DOI. The
    preprint metadata itself is internally consistent (meta.json confirms pub_year
    2018 and doi 10.1101/425108) and `preprint: true` is right; it is the "no journal
    version" conclusion and the resulting DOI choice that are wrong.
  Unlike VAR-143, the claim survives the published version. I read 32525871 L1: the
    Cell abstract is reworded but states the same partition into direct effects of
    core genes and indirect effects of peripheral genes acting in trans, and the same
    amplification argument — that if core genes are co-regulated, peripheral
    variation can be amplified until nearly all the genetic variance runs through
    weak trans effects. So this row is a provenance fix only, with no number at risk.
  Also undeclared: see D7.
  lines read: 37076845 L1 and meta.json; 32525871 L1 and meta.json
```

```
VAR-101  qualifier lost
  claim says: "three colocalisation methods each implicated only a handful of genes
    and did not implicate the same ones: 7 of 147 (4.8 per cent) for coloc, 10 of
    147 (6.8 per cent) for JLIM and 8 of 147 (5.4 per cent) for eCAVIAR"
  source says: every figure is exact at L41, and the line's "Accounting for
    overlap" phrasing supports reading the headline 18 genes as the union of the
    three. What the record does not say is who refereed the comparison. L41 names
    each method with its citation, JLIM as Chun et al. 2017. This paper's byline,
    read at L3, runs Connally, Nazeen, Lee, Shi, Stamatoyannopoulos, **Chun,
    Cotsapas**, Cassa, **Sunyaev**; the byline of Chun et al. 2017 at PMC5374036 L3
    is **Chun**, Casparino, Patsopoulos, Croteau-Chonka, Raby, De Jager, **Sunyaev,
    Cotsapas**. JLIM is this group's own method, and it is the method that
    implicated the most genes of the three. The note says only "three published
    methods applied to one dataset by one group", which reads as neutrality.
    VAR-103's note does record the three shared names against the predecessor paper,
    so the fact is in the file — it is missing exactly where the three-way
    comparison is made.
  lines read: PMC9842386 L41, L3; PMC5374036 L3
```

```
VAR-143  number wrong  (version mismatch between the claim's numbers and the DOI
                        the record cites)
  claim says: "1,052 expression QTLs colocalising with at least one of 25
    neurological traits, 485 of them found only in that dataset, which the authors
    describe as roughly 10 per cent more colocalisation events than the 5,028
    obtained from expression QTLs across all 48 GTEx tissues"
  source says: all of that is exact against the preprint lines (L19, L52, L53).
    But the record is cited by the journal DOI 10.1038/s41588-021-00801-6, and the
    published version of this work **is in the corpus**: doc **12646363** (pub_year
    2021, same DOI, pmid 33664506, abstract-only), found with
    `grep --source abstracts "1,284 eQTL" /papers/`. Its abstract gives **1,284**
    colocalising eQTLs and 46 per cent not in the GTEx catalogue. So the note's
    assertion that the counts moved between versions is correct and now anchorable
    at 12646363 L1 — under SCHEMA that is a kind-1 missing fact and promotable, not
    a note. Scope of what is established: **1,052 against 1,284** is a direct
    conflict. The 485 and the ~10 per cent are not contradicted by the published
    abstract; they are simply absent from it, and I did not read a published-version
    body (there is none in the corpus). The note's "46 per cent" is also
    independently derivable from the preprint, since 485/1,052 = 46.1 per cent and
    the preprint abstract itself says "nearly half", so the whole weight of the
    version discrepancy sits on 1,284.
  Also undeclared: see D5.
  lines read: bio_f29672cc6d87 L19, L52, L53 and meta.json; 12646363 meta.json and
    its abstract via grep --source abstracts
```

---

## Claim-level defects

```
VAR-117  qualifier lost
  claim says: "the SMR with HEIDI procedure declared significant heterogeneity ...
    for 15 per cent of simulated loci where the causal variant was in fact shared,
    which places a floor on that method's false-negative rate independent of the data"
  source says: the 15 per cent is right — the line reports that this method called
    significant heterogeneity on 15 per cent of the shared-variant simulations. But
    the same line records a configuration choice the record omits: SMR/HEIDI was run
    at defaults except for the eQTL selection threshold, which was relaxed from
    5 × 10−8 to 0.01 so the test could run on simulated pairs with weak eQTL
    signal. A method run outside its own default threshold, inside a rival's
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
    correctly says it is drawn from a table of proposed explanations, and the three
    forms (cell type L76, developmental timing L77, cell state or environment L78)
    are right. Ranking language could only come from the body at L73, where
    context-dependent expression is introduced as **one** likely model and a second
    is named alongside it — heterogeneity or short-timescale variance of expression —
    with both qualified by thresholding or buffering effects. A grep for
    "most likely explanation|leading|likeliest|most plausible" over the document
    returns nothing. One likely model among several is not "their leading candidate
    explanation". The protective half of the claim — that each is presented as a
    model to be tested rather than a result — is well supported by the Table 4
    caption at L74.
  lines read: PMC9842386 L73, L74, L76-L78
```

```
VAR-136  qualifier lost
  claim says: "Stimulating monocytes from 134 individuals with three microbial
    ligands at two time points ..."
  source says: the methods at L52 state that the 185 volunteers recruited, reduced
    to 134 after quality control, were all male and all of German descent. Neither
    claim nor note records the sex or the ancestry of the cohort, in a chapter where
    VAR-135 does name its cohort ("432 healthy Europeans") and where an ancestry
    section exists. Everything else checks: 417 response QTLs and the 3-18 per cent
    range (L19, L33), 13-51 per cent treatment-specific and 32-64 per cent
    time-point specific (L34). Note for a later reviewer: the *abstract* says three
    time points while the claim says two — the claim is right, not the abstract.
    L24, L27 and L28 all give two post-stimulation time points (90 min and 6 h) for
    the 134-donor eQTL cohort and seven conditions in total, which is what the note
    says.
  Also undeclared: see D2.
  lines read: PMC5559603 L19, L24, L27, L28, L33, L34, L52
```

```
VAR-137  qualifier lost
  claim says: "response expression QTLs were significantly enriched for GWAS signal
    in seven, while the constant expression QTLs from the same experiment were
    enriched in only three of those seven"
  source says: exact at L43, narcolepsy included. But the annotations tested are
    not the sets the neighbouring records report. The methods at L89 say the eQTL
    cut-offs were deliberately loosened for this analysis because 417 response QTLs
    and 677 constant ones were too few, yielding 1,128 and 1,165 respectively — FDR
    in place of Bonferroni for the response set, a relaxed beta-p threshold for the
    constant set. So the enrichment rests on relaxed-threshold sets while VAR-136
    next door reports 417, and a paragraph that puts the two together will read them
    as one set. In the paper's favour, L89 also reports the result robust across
    three input cut-offs.
  Also undeclared: see D2.
  lines read: PMC5559603 L43, L89
```

```
VAR-138  qualifier lost
  claim says: "10 of them with no expression QTL at all in unstimulated cells"
  source says: L41 says the eQTL was absent at baseline for ten of those genes, and
    gives the criterion as a nominal p above 0.01. "Absent above a nominal
    threshold" is not "no expression QTL at all", which is an unscoped absence. The
    four-locus count and the 29 high-linkage genes are exact, and the note's coloc
    prior of ten to the minus six is confirmed in the methods at L84. Not recorded
    anywhere: the colocalisation call used a non-standard rule combining the
    distinct-variant and shared-variant posteriors with a ratio cut-off (L41, L84),
    so "four loci with strong evidence" is not comparable with the PP4 > 0.5 and
    rcp > 0.5 counts elsewhere in this file.
  Also undeclared: see D2.
  lines read: PMC5559603 L41, L84
```

```
VAR-144  qualifier lost
  claim says: "298, or 61 per cent, involved expression QTLs detected only at the
    latest differentiation stage or only after oxidative stress, so the added signal
    came from the contexts a mature tissue sample could not have provided"
  source says: L53 says those 298 colocalisations were associated with eQTLs
    detected *in* later differentiation stages or upon stimulation. "Detected in" is
    not "detected only in", and the claim's conclusion needs the exclusivity it
    adds. The denominator reasoning is sound and well declared (298/485 = 61 per
    cent, not 298/1,052), and the shared-anchor declaration with VAR-143 is present
    on both records as SCHEMA now requires.
  Also undeclared: see D5; and VAR-143's version mismatch applies to this record's
    source block too, since both cite the same journal DOI.
  lines read: bio_f29672cc6d87 L53
```

```
VAR-156  qualifier lost
  claim says: "that cohort showed higher overall specificity than the first, 63 per
    cent against 34 per cent"
  source says: exact at L52. The problem is that the file now gives three figures
    for OneK1K specificity across three records with no note reconciling them: 31.1
    per cent (L36, VAR-133), 30 per cent (L38, VAR-153, where the source itself
    rounds) and this 34 per cent (L52). L36 and L38 say explicitly that theirs are
    cis-eQTL specificity; **L52 does not say what its 34 per cent is specificity
    of**, only that it is OneK1K against the second cohort inside a sentence about
    cis-eQTL heritability. So I cannot say the three are the same quantity — and
    neither can a writer, which is the problem. The replication framing is otherwise
    sound, and the note's "independent cohort of different ancestry and health
    state" is borne out by the methods at L96 (70 European controls, 65 European
    patients, 74 Asian patients).
  Also undeclared: see D3.
  lines read: PMC13754615 L36, L38, L52, L96
```

---

## Undeclared dependences (D1–D8)

The records listed in each block carry no defect in the claim sentence; the defect
is a missing sentence in the note, which brief 1 requires ("in `note:` say whether
the two share authors or a laboratory").

```
D1  VAR-108, VAR-109, VAR-110, VAR-111, VAR-157, VAR-158, VAR-159
  The method critique and the colocalisation figures are one lineage. The Hukku
  byline (bio_1d53487c6cf7 L2: Hukku, Pividori, Luca, Pique-Regi, Im, Wen) against
  the Barbeira byline (PMC7836161 L3) shares Milton D. Pividori, Xiaoquan Wen and
  Hae Kyung Im, full first names on both sides. They also share software and data
  lineage, anchored rather than assumed: the enloc method paper Barbeira cites at
  L54 is reference [16], listed at L138 as Wen, Pique-Regi and Luca; Hukku's
  analysis applies fastENLOC and has Wen as its last author; and Hukku's
  4,091-trait GWAS resource is their reference [6] at L115, the PhenomeXcan paper,
  whose author list there includes Pividori, Wen and Im. VAR-158 above closes the
  loop through the comparison citation. Declared nowhere. VAR-110's note does say
  the power comparison is "by the authors of one of the two methods" — the right
  instinct at the wrong scope.
  Also in this lineage: VAR-116 (four shared names, above), VAR-118/149-151 (Wen
  and Im, declared on VAR-118 but only for the VAR-157-159 direction), VAR-145/146
  (D4).
  lines read: bio_1d53487c6cf7 L2, L115; PMC7836161 L3, L54, L138, L147, L155
```

```
D2  VAR-136, VAR-137, VAR-138  (also noted on VAR-118, VAR-149, VAR-150, VAR-151)
  Sarah Kim-Hellmuth is **first author of both** papers: PMC5559603 L3 and
  bio_f23419926c04 L2. Three shared names, full first names on both sides —
  Kim-Hellmuth, Stephane E. Castel, Tuuli Lappalainen — and Kim-Hellmuth and
  Lappalainen also appear on PMC7836161 L3 (VAR-157-159). These are the file's two
  "context explains the gap" measurements, stimulation-response QTLs and cell-type
  interaction QTLs, which the chapter is likely to pair. Declared nowhere.
  lines read: PMC5559603 L3; bio_f23419926c04 L2; PMC7836161 L3
```

```
D3  VAR-133, VAR-147, VAR-148, VAR-153, VAR-154, VAR-155, VAR-156
  Same cohort, shared author, **full first names on both sides**. VAR-133/153-156
  analyse 928 OneK1K donors (PMC13754615 L31) and **VAR-147** analyses 982 OneK1K
  donors (med_681f0a9e6da7 L1). **VAR-148 is not OneK1K** — it is the 118-donor
  adipose mesenchymal stem cell cohort at L6 of the same preprint, so it shares the
  paper and the author but not the cohort, and is listed here for the author
  overlap only. PMC13754615 L3 gives "Joseph E. Powell"; med_681f0a9e6da7 has no
  byline in its body but its meta.json `authors` field gives "Joseph E. Powell" in
  full, alongside "Anna S.E. Cuomo". VAR-133/153-156 and VAR-147 are the file's two
  "modelling context recovers hidden regulation" results and they are one cohort.
  Declared nowhere. (The L1 anchor shared by VAR-147 and VAR-148 **is** properly
  declared on both sides, as SCHEMA requires.)
  lines read: PMC13754615 L3, L31; med_681f0a9e6da7 L1, L6 and meta.json
```

```
D4  VAR-145, VAR-146
  PMC8248987 L3 contains Xiaoquan Wen, Roger Pique-Regi and Francesca Luca — three
  names shared with bio_1d53487c6cf7 L2, full first names on both sides, and Wen
  shared with VAR-116, VAR-157-159 and VAR-118/149-151 as well. These records and
  the colocalisation critique are both bounds on what standard catalogues and
  methods can find, so the chapter may well use them together; this is a weaker
  pairing than D6's, which is why D6 is the reason these two rows are flagged and
  this is recorded alongside it.
  lines read: PMC8248987 L3; bio_1d53487c6cf7 L2
```

```
D5  VAR-139, VAR-143, VAR-144
  Daniel J. Gaffney appears on both, and HipSci/HIPSCI on both: 45445921's Crossref
  list ("HIPSCI Consortium; Alasoo, K.; ... Gaffney, D. J.") and bio_f29672cc6d87
  L2 ("... O Stegle *, DJ Gaffney"). **Initials only on both sides** — 45445921 is
  abstract-only and the Jerber preprint's byline is itself initialised.
  `notes-ch10.md` uses VAR-139 as "the mechanism that bounds the whole explanation"
  against the context records, VAR-143/144 among them. Declared nowhere.
  lines read: bio_f29672cc6d87 L2; 45445921 L1 (authors from the record's Crossref
    field, no byline in the document)
```

```
D6  VAR-142, VAR-145, VAR-146
  30587248's Crossref list gives "Strober, B. J.; Elorbany, R.; Rhodes, K.;
  Krishnan, N.; Tayeb, K.; Battle, A.; Gilad, Y."; both Rhodes and Gilad appear in
  full on PMC8248987 L3 as Katherine Rhodes and Yoav Gilad. Two records about
  dynamic and environment-dependent regulatory effects from one laboratory, and
  `notes-ch10.md` groups both into its context-dependence section. Initials only on
  the Strober side, which is abstract-only. Declared nowhere.
  lines read: PMC8248987 L3; 30587248 L1 (authors from the record's Crossref field)
```

```
D7  VAR-125, VAR-126, VAR-127, VAR-128, VAR-129, VAR-130, VAR-134
  Two explanations of the gap, one senior author. Jonathan K. Pritchard is last
  author of bio_77ddc50f6e7d (byline at L2: Mostafavi, Spence, Naqvi, Pritchard)
  and, as "Pritchard, J. K.", last author of VAR-134's record — so this match is
  **full name on one side, Crossref initials on the other**, 37076845 carrying no
  byline. And the pairing is **my expectation, not the notes'**: `notes-ch10.md`
  does not put these two together; what it does is pair VAR-134 with VAR-132 and
  VAR-133 through VAR-124's note, and I judge that a chapter explaining the gap
  will set the selection-driven discovery model beside the omnigenic trans model.
  Six rows hang on that judgement, so it is worth saying plainly. Declared nowhere.
  **Unconfirmed and stated as such:** VAR-134's "Liu, X." and the "Xuanyao Liu" on
  PMC13754615 L3 (VAR-133) are a single-initial match on a common surname, which is
  precisely what brief 1 warns about. 37076845 carries no byline, its meta.json
  carries no authors, and the published Cell record 32525871 carries none either,
  so **no document I read confirms that these are the same person** and I make no
  finding on it. VAR-124's note names "VAR-132, VAR-133 and VAR-134" as the three
  records bearing on trans effects, so a confirmed VAR-133/VAR-134 link would
  matter; someone with a non-corpus route should settle it.
  Separately, VAR-205 out of block (PMC11387194 L3: "... Yang I. Li") shares that
  name with VAR-134's "Li, Y. I." — full name on one side, initials on the other.
  lines read: bio_77ddc50f6e7d L2; 37076845 meta.json; 32525871 meta.json;
    PMC13754615 L3; PMC11387194 L3
```

```
D8  VAR-131, VAR-132
  The eQTLGen consortium record is linked to six other documents in the block (see
  the matrix). The links that matter are the ones inside the trans trio VAR-124's
  note names, "VAR-132, VAR-133 and VAR-134": PMC8432599 L3 shares Jonathan K.
  Pritchard with 37076845 (VAR-134) — full name on the consortium side, Crossref
  initials on the other — and Joseph Powell with PMC13754615 L3 (VAR-133), full
  names both sides. So all three records that VAR-124's note offers as bearing on
  whether trans effects can be set aside are pairwise author-linked, and VAR-131 is
  separately used to argue that eQTL discovery is not the limiting factor while
  VAR-125-130 argue selection suppresses discovery at trait genes, Pritchard being
  on both. Per the stated rule, these overlaps are recorded here, against the
  110-author consortium record, rather than against each small paper it touches.
  VAR-132's note does declare the one dependence inside its own claim — reference
  [5] at L236 is Westra et al. 2013 and Harm-Jan Westra is the third author here —
  which is the right instinct.
  lines read: PMC8432599 L3, L236; bio_77ddc50f6e7d L2; PMC13754615 L3;
    37076845 meta.json
```

### The overlap matrix

Pairwise surname-plus-initial intersection over all 22 `authors:` fields,
consortium-only matches dropped. Rows not covered by D1–D8 carry no verdict.

```
178378648   x PMC7836161        Wen X
178378648   x PMC8248987        Luca F, Pique-Regi R, Wen X          (D1/D4)
178378648   x bio_1d53487c6cf7  Hukku A, Luca F, Pique-Regi R, Wen X (VAR-116)
178378648   x bio_f23419926c04  Wen X
175727089   x PMC5374036        De Jager P
30587248    x PMC8248987        Gilad Y, Rhodes K                    (D6)
30587248    x PMC8432599        Battle A
37076845    x PMC13754615       Liu X                                (D7, unconfirmed)
37076845    x PMC8432599        Pritchard J                          (D8)
37076845    x bio_77ddc50f6e7d  Pritchard J                          (D7)
45445921    x bio_f29672cc6d87  Gaffney D                            (D5)
75502689    x PMC8432599        Fairfax B, Knight J
PMC13754615 x PMC8432599        Powell J                             (D8)
PMC13754615 x med_681f0a9e6da7  Powell J                             (D3)
PMC5374036  x PMC9842386        Chun S, Cotsapas C, Sunyaev S        (VAR-101, declared on VAR-103)
PMC5559603  x PMC7836161        Kim-Hellmuth S, Lappalainen T        (D2)
PMC5559603  x bio_f23419926c04  Castel S, Kim-Hellmuth S, Lappalainen T (D2)
PMC7192519  x PMC8504726        Wallace C                            (declared on VAR-115)
PMC7836161  x PMC8248987        Wen X                                (D4)
PMC7836161  x bio_1d53487c6cf7  Im H, Pividori M, Wen X              (D1)
PMC7836161  x bio_f23419926c04  Aguet F, Ardlie K, Barbeira A, Bonazzola R,
                                Hamel A, Im H, Kim-Hellmuth S, Lappalainen T,
                                Segrè A, Stephens M, Wang G, Wen X   (declared on VAR-118)
PMC8248987  x bio_1d53487c6cf7  Luca F, Pique-Regi R, Wen X          (D4)
PMC8248987  x bio_f23419926c04  Wen X
PMC8432599  x bio_77ddc50f6e7d  Pritchard J                          (D8)
PMC8432599  x bio_f23419926c04  Brown A, Dermitzakis E, Kasela S
PMC8432599  x bio_f29672cc6d87  Bonder M, Stegle O
PMC8432599  x med_681f0a9e6da7  Powell J                             (D8)
bio_1d53487c6cf7 x bio_f23419926c04  Im H, Wen X                     (D1)
bio_f29672cc6d87 x med_681f0a9e6da7  Cuomo A                         (D3/D5 adjacent)
```

**Genuinely unconnected.** Three islands, not five: PMC5695635 (VAR-106/107, three
authors), PMC6459842 (VAR-140/141, three authors) and the Wallace pair PMC7192519 +
PMC8504726 (VAR-112-115), which share only each other — sole authorship verified as
"Chris Wallace" at L3 of both, so VAR-115's note is right that those four records
are one person assessing their own method.

---

## Minor observations on rows marked `ok`

- **VAR-103** — the unit wording is the paper's own. L18 counts "77/5,749 pairs"
  and L20 calls them disease/eQTL pairs, but L20 also reports that 59 of the 77
  effects are restricted to one cell population and the remaining 18 are detected
  in several, so a pair is counted once across the three populations and
  "disease-gene pairs" is a fair rendering. (An earlier draft of this report flagged
  it; that was wrong.) The rest is exact, including 4/34 = 12 per cent and
  6/10 = 60 per cent, and the note's "abstract rounds this to about 25 per cent" is
  confirmed at L13.
- **VAR-109** — "better-powered" is the source's "well-powered", defined at L66 as
  more than 50 expected colocalisation sites; neither claim nor note gives the
  definition. "Upper bound on empirical power" is the source's own characterisation
  on that line.
- **VAR-121** — the 128 genes are the paper's Mendelian subset of the candidate
  genes (L55); the claim says "128 of the candidate genes". The chain
  128 → 37 → 32/25 → 5/25 keeps the scope traceable.
- **VAR-124** — anchored on a row of Table 3 (caption at L64), the authors'
  rebuttal column, not body prose. The claim describes it accurately as "the stated
  grounds", but unlike VAR-123's note this note does not say the anchor is a table.
  The substance is also in the body at L63.
- **VAR-120** — the note's "inconsistent effect directions" is not at L54 but is
  supported at L104.
- **VAR-153** — "cancels much of the cell-type-specific signal rather than merely
  diluting it" is the project's mechanism gloss; L38 says only that the deflation is
  expected because bulk tissue mixes cell types, and points to a supplementary note.
- **VAR-154** — the comparator is right: L46 defines the GCTA eGene set as the top
  200 bulk eGenes obtained by applying GCTA to the overall-pseudobulk expression,
  which is the bulk proxy. The source's other comparators are omitted from the claim
  (differentially expressed genes 4.9 per cent, cell-type-shared eGenes 3.1 per
  cent), so 3.1 per cent must not be written as "every other gene set".
- **VAR-152** — the note's "direction of the constraint result agrees with VAR-125
  and VAR-156" compares unlike contrasts: VAR-125 is eQTL genes against matched
  control variants; VAR-152 and VAR-156 are cell-type-level against tissue-level.
  Compatible, not the same measurement.
- **VAR-139** — the record's `authors:` puts "HIPSCI Consortium" ahead of Alasoo, a
  Crossref group-author artefact that will render as the first author. Same pattern
  mid-list in VAR-131/132. No claim names an author, so nothing is misattributed in
  prose yet.
- **VAR-141** — the note's statement that the authors call for colocalisation and
  Mendelian randomisation to establish causality is supported at L64, not at the
  anchor. Worth keeping: the paper's own Fig. 5c caption calls its linkage overlap
  "colocalization" (L47) and the record correctly refuses that word.
- **VAR-114** — the note's claim about the published version holds: the 5 × 10−6
  recommendation appears at both L31 and L50. The preprint's L45/L65 could not be
  checked from the published record.
- **VAR-150** — the handling of the mislabelled percentages is right and worth
  keeping: the source labels 1,370 and 89 as 10.3 and 3.7 per cent, while
  1,370/13,702 = 10.0 and 89/2,938 = 3.0, so the record omits the percentages and
  says why.
- **VAR-151** — the claim ends with an interpretive clause the source does not
  carry; L49 concludes only that incorporating cell-type composition is essential
  for characterising how regulatory effects are shared across tissues. VAR-149's
  3,347 drops the source's restriction to protein-coding and lincRNA genes.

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

No record in VAR-101–159 rests on a caption as its sole anchor. Closest: VAR-123
(Table 4 row, declared) and VAR-124 (Table 3 row, not declared). VAR-149's "43 cell
type-tissue combinations" is in the body at L42, not only in the Fig. 1 caption at
L43.

---

# Out of block: the `notes-ch10.md` checklist

Nothing in this part produces a verdict row. Where a section's records are outside
VAR-101–159 I read the cited lines to test the notes' statement about them, and
nothing more.

## "From agent B (splicing QTLs)"

Every record this section names (VAR-170, 176, 177, 178, 203, 205, 219) is outside
my block.

**Item 1 — the 52-per-cent overlap. Holds, but one-sided.** PMC7851174 L27 reports
that 52 per cent of the sQTLs are also eQTLs for the same gene and tissue while the
top sQTL coincides with the top eQTL in only 3 per cent of cases, and then, exactly
as VAR-178 reports, attributes the large overlap *partly* to their sQTLs being able
to involve transcriptional termini as well as canonical splicing events. But the
**next sentence of the same line** gives a second reason the note drops: the overlap
also indicates substantial genuine co-regulation of expression and splicing, either
at transcription or through transcript stability. So the authors give two reasons,
one methodological and one biological. A chapter that qualifies the 52 per cent as a
phenotype artefact, full stop, would overcorrect.

**Item 1, second half — VAR-177's 58 against 34 per cent. Numbers hold; the
comparison does not.** L26 gives around 34 per cent of sQTLs related to *at least
one* event involving internal exons or introns, and 58 per cent associated with
events affecting first or last exons and UTRs. The same line opens by saying sQTLs
generally involve multiple events, on average 2.63. The two categories are therefore
**not disjoint and partition nothing**; the notes' "58 per cent ... against about 34
per cent internal exons" reads as a partition and must not be written that way.

**Item 2 — the figure caption. Not checkable from here.** It is a statement about
the chapter, which brief 2 forbids me to read, plus a caption in an unnamed
consortium document. Within-document greps for
"direction of splicing|splicing direction|difficult to define" over the two
consortium documents my out-of-block reads touched (PMC7851174, PMC9470536) return
nothing, and a grep for allelic imbalance in PMC7851174 finds only allele-specific
RBP binding (L44, L45, L110), a different measurement. Scope this as "not found by
within-document grep in those two documents", not as absence. Someone who can read
the chapter should identify which document the caption is in.

**Item 3 — "the independence argument has two independent bounds".** Three parts,
different answers.

- *"Independent" holds.* The two documents are PMC11387194 (L1-L3: Fair, Buen Abad
  Najar, Zhao, Lozano, Reilly, Mossian, Staley, Wang, Li — "Global impact of
  unproductive splicing on human gene expression", Nature Genetics 2024) and
  PMC6459842 (L3: Rotival, Quach, Quintana-Murci). **No shared authors.**
- *VAR-205: the notes' own verb is right, and the record must keep it.* L42 accepts
  that previous studies found the lead eQTL and lead sQTL signals tend to be
  independent, and offers two explanations to *reconcile* that with the authors'
  own enrichment result: that an eGene's top sQTL signal is often a p-sQTL rather
  than an expression-modifying u-sQTL, and that many genes have several eQTLs so a
  u-sQTL can contribute to expression without being the lead eQTL. (Those terms are
  defined on that paper's own L40: a u-sQTL affects an unproductive splice junction,
  a p-sQTL merely switches between alternative productive protein-coding isoforms —
  so the notes' gloss "a productive switch" is right.) The notes say VAR-205
  "argues", which
  is properly attributional. Two points for the writer: the authors call their two
  explanations *mutually compatible*, not independent, and this is a proposal to
  reconcile, not a measurement that the independence is artefactual.
- *VAR-219: numbers hold; a material omission.* L39 and L40 give the figures
  exactly — of 155 sQTLs overlapping an eQTL, 21 causal (~14 per cent) and ~57 per
  cent reactive — and the notes scope them correctly to the overlapping set. What
  the notes omit is the rest of L40 and L41: extending the analysis to the 513
  sQTLs that correlate marginally with expression but do **not** overlap an eQTL,
  the causal share rises to 34 per cent and the reactive share falls to about 5 per
  cent, and L41 concludes that the genetic determinants of isoform usage and gene
  expression are largely independent, with transcription-rate modulation the
  predominant model where they are not. The notes say "Neither says the chapter is
  wrong", which is consistent with that; but a writer given only the 14/57 split
  would not know the split reverses on the larger set, or that the paper's own
  conclusion favours independence. This belongs in the record.
- *VAR-203 holds and is narrower than it sounds.* L41 gives the odds ratio of 24.2
  for a transcription-rate effect among reactive sQTLs against sQTLs that do not
  correlate with expression (89 against 25 per cent). It bounds the mechanism of the
  reactive minority, not the independence claim.

**"The phenotype decides the catalogue" — holds.** PMC7851174 L59, in the
discussion, states that the splicing phenotype used for sQTL mapping is a major
determinant of the resulting catalogue, comparing the authors' own transcript-ratio
set against the consortium's intron-excision set.

**VAR-170 — holds, and it is as good as the notes say.** PMC9470536 L24 reports
12,794 sGenes from combining the two sQTL pipelines, 4,192 and 3,489 unique to one
or the other, 5,113 common, and 2,858 of those 5,113 with signals called distinct at
a COLOC distinct-variant posterior above 0.8. So the 12,794 is indeed the union of
two phenotypes, and the distinctness test is the same criterion the same paper
applies at L26 to the sQTL-against-eQTL comparison, where it yields the roughly 61
per cent figure. Not verifiable on these lines: "the same 2,865 brain
transcriptomes", which is stated elsewhere in that paper.

**"A ruling needed" — the amendment already settles it.** VAR-178 and VAR-012 share
PMC7851174 L27 with non-overlapping quotes (the 52-per-cent sentence against the
transcriptional-termini sentence) and different findings, and L27 is a long results
paragraph. SCHEMA's exception was **widened on 2026-12-04 to cover exactly this
case**, so the pair is permitted and VAR-178 need not be folded into VAR-012. What
is missing is the declaration: **VAR-012 has no `note:` field at all**, so only one
side declares the pair — the same defect as VAR-001/VAR-002 above.

**Unchecked in this section, and someone should check it.** The 11 per cent at a
linkage threshold and the median 46.2 per cent of expression-QTL credible sets; the
three provenance bullets (the 2016 keystone still abstract-only with no byline, the
GTEx v8 published version abstract-only with a 2020 Science doi, the TOPMed work now
published with a 2026 Science doi); and the shared author that the section's
independence paragraph rests on ("Two sources share an author, and that group's own
earlier paper describes the 2016 keystone work as its own"). I did not open those
records. Given that five "no journal version located" notes in my own block, across
two works, all
turned out to be wrong in the same direction, the two provenance bullets about
published versions deserve a direct check rather than inheritance.

### Analogues in my own block

These are **not** checks of the agent B items above; they are the same questions
asked of my own records, and the lineage involved is a different one (Hukku /
Barbeira / the GTEx cell-type companion, not the splicing keystone lineage the
notes' section describes).

- **Overlap figures.** My block adds at least seven further non-interchangeable
  quantities to the ones agent B counts: 8.2 per cent of 220 nominated genes and
  12.2 per cent of 147 (VAR-001); 4.8/6.8/5.4 per cent per method of 147 (VAR-101);
  21 per cent of 260 autoimmune loci, with ~25 per cent in the same paper's abstract
  (VAR-103); 5.3 → 18.4 per cent and 24 per cent of 38 lupus loci (VAR-106/107);
  10.7 per cent of *expected* colocalisations (VAR-109); ~8 per cent of GWAS hits
  and ~10 per cent *additional* colocalisations, both second-hand (VAR-127); 15 per
  cent of 23,963 genes and 5 per cent with a colocalised splicing event (VAR-159);
  ~10 per cent additional against 5,028 (VAR-143). VAR-159's note names four
  denominators explicitly and is the model the others should follow. Only two pairs
  in my block are matched-denominator comparisons: VAR-106/VAR-107 (one cohort, five
  resolutions) and VAR-154 (equal-size gene sets). Out of block, VAR-170 is a third
  and the best of them.
- **Provenance.** The same shape as agent B's bullets, for three more works, and
  worse. Two of them (`bio_f23419926c04`, five notes across VAR-118/149/150/151,
  and `37076845` at VAR-134) assert that no journal version was located while the
  published version sits in the corpus as doc 18886770 and doc 32525871. The third
  (`bio_f29672cc6d87`, VAR-143/144) records its journal DOI correctly but states
  the preprint's counts, and the published record 12646363 gives a different one.
  See headline 4, VAR-118, VAR-134 and VAR-143.
- **Lineage.** My block has two. From Hukku / Barbeira / the GTEx cell-type
  companion (Wen and Im throughout, Pividori across the first two, twelve shared
  names between the last two, counted off the two bylines) come the method critique,
  the false-negative rates, the coloc-against-fastENLOC power ratio, the
  prior-sensitivity statement, the height-against-height control, the GTEx
  colocalisation counts and the interaction-QTL counts — and Barbeira's stated
  reason for choosing enloc cites Hukku. Findley (VAR-145/146) is in the same
  lineage (D4), and Kim-Hellmuth 2017 (VAR-136–138) joins it through its own first
  author (D2). The second lineage: Connally (VAR-001/002, 101/102, 119–124), Chun
  (VAR-103–105, 117) and JLIM — one of the three methods VAR-101 compares — share
  Chun, Cotsapas and Sunyaev.

## "From agent A (the colocalisation gap)" — my own block's section

**Holds as written.** VAR-101's three per-method figures and the 18-gene union;
VAR-102 as the authors' own estimand statement; VAR-157's 66.2 and 48.9 per cent and
"not a power problem"; VAR-118's prior sensitivity and the replaced defaults;
VAR-111's single inflating factor; VAR-108's 59.0 and 22.0 per cent;
VAR-106/VAR-107's 5.3 → 18.4 → 24 per cent with the warning that the denominators
differ; VAR-135, VAR-136, VAR-140, VAR-141, and VAR-138's four loci; VAR-121's 86,
68 and 20 per cent; VAR-150's mislabelled 10.3 and 3.7 against actual 10.0 and 3.0;
"the audit shares three authors with its own predecessor" (Chun, Cotsapas, Sunyaev,
both bylines read); "two context-mapping methods share an author and both reanalyse
the same cohort" (Powell, OneK1K — verified, full names both sides, and **neither
record declares it**, which is D3).

**Does not hold, or would be wrong if copied into prose.**

1. **"VAR-157 ... it bounds every colocalisation fraction in the chapter."** The
   authors say on that same line that the limitation is not inherent to
   colocalisation but to the GWAS meta-analysis data. The bound is the project's
   extrapolation; the chapter must own it in its own voice or not write it.
2. **"VAR-125 ... trait genes are more constrained, 26 against 12 per cent."**
   Wrong comparison. L32 gives two controlled contrasts: GWAS-linked genes 26 per
   cent against *their* matched controls at 21 per cent, and eQTL-linked genes 12
   per cent against *their* matched controls at 18 per cent. The checklist collapses
   them into 26-against-12 and drops both control arms. VAR-125 itself states all
   four numbers correctly. The same collapse appears in "43 against 22 per cent
   within 10 kilobases", which is eQTLs against GWAS hits with the 23 and 17 per
   cent matched controls dropped — VAR-129 again has all four.
3. **"VAR-139 ... about 60 per cent of stimulus-specific QTLs already alter
   chromatin in the naive state."** The denominator is stimulus-specific eQTLs
   *with a detectable effect on chromatin*. The abstract says so and VAR-139's note
   says so; the checklist sentence drops it.
4. **"VAR-109 ... across 4,091 traits, detected colocalisations are 10.7 per cent of
   expected."** The 10.7 per cent applies only to the well-powered trait-tissue
   pairs, defined at L66 as those with more than 50 expected sites. VAR-109 scopes
   it correctly.
5. **The counterweight grouping — the reading is the project's, and those authors
   read their own result the other way.** The notes' counterweight paragraph names
   VAR-138 as the counterweight and appends VAR-145/146 to it, so the label is not
   applied to these two records in those words; the grouping is what I am checking.
   The numbers hold (L45: 338
   treatment-dependent allelic-imbalance genes in cardiomyocytes, 170 and 178 of
   them eGenes in the two matching GTEx heart tissues, odds ratios 1.02 and 0.95 so
   no enrichment, and a significant depletion at 0.55 in lymphoblastoid lines). But
   the closing sentence of that same line draws the opposite moral: that sampling
   different environmental contexts, even in few individuals, finds genetic
   regulation that large eQTL studies miss — i.e. the authors treat the result as
   support for the context explanation, not as a counterweight to it. The
   counterweight reading is available (effects that are absent from catalogues are
   also not concentrated where the gap is), but it is the project's inference and
   belongs in the book's own voice.
6. **Id pairings are loose in three places.** "VAR-147 and VAR-148: ... 197 of 270
   colocalised loci not recovered statically" — that is VAR-147; VAR-148 is the
   adipose 36-92 per cent record. "VAR-145 and VAR-146: ... not enriched, and in one
   cell type depleted" — both halves are VAR-145; VAR-146 is the 80.5 per cent
   one-treatment-only record. "VAR-112 ... only four allowing multiple causal
   variants" — the source says four *considered* the possibility, which is what
   VAR-112's claim says.
**Also holds, in part.** "No reply to the audit exists": a grep for
"Reviewer #|eLife assessment|Decision letter|Author response" over PMC9842386
returns nothing, so the review material is indeed not in that record, as the notes
say. I did not attempt the corpus-wide title grep the rest of that item rests on,
and per brief 1 a corpus grep returning nothing is not a clean negative anyway.

**Unchecked in this section:** the claim that no paper recomputes the audit's figure
on the same 220 genes, and the "readable supplementary tables" item.

---

## Scope of my negatives

- The two "no journal version located" claims (five notes) were refuted by
  `search -s abstracts`, and the third work's published version was found with
  `grep --source abstracts`; each was confirmed by reading the published record's
  meta.json (18886770, 32525871, 12646363). **I did not run that check for
  `bio_1d53487c6cf7` (VAR-108–111) or `bio_77ddc50f6e7d` (VAR-125–130).** Those two
  already carry journal DOIs, but VAR-143 is the case that shows a journal DOI is no
  protection: the claim's counts can still be the preprint's and differ from the
  published paper's. **Both should be checked for version drift**, and
  `bio_77ddc50f6e7d` additionally carries the **preprint title** ("Limited overlap
  of eQTLs and GWAS hits due to systematic differences in discovery") against the
  journal DOI, whose published title, read in Chen et al.'s reference list at L150,
  is "Systematic differences in discovery of genetic effects on gene expression and
  complex traits".
- Whether a PMC full-text record of the Science version of `bio_f23419926c04`
  exists is unresolved: a cat of PMC8051643 returns nothing and
  `lookup pmid 32913075` says "No documents found", and brief 1 says neither is
  evidence of absence.
- The figure-caption item is scoped as "not found by within-document grep in
  PMC7851174 and PMC9470536", not as absence.
- Cohort overlap between Võsa et al. and Westra et al. 2013 was not verified, only
  the shared byline and the reference.
- Dependence findings resting on an initials-only author list on one side are marked
  so in D5, D6, D7 and VAR-116; the VAR-133/VAR-134 "Liu, X." identity is left
  explicitly **unconfirmed**. Everything else was confirmed against full names on
  both sides.
- `paperclip grep` with a pattern containing `1284` returned an unrelated 30 KB
  figure-description line twice; the corpus-wide `grep --source abstracts` with a
  longer phrase worked and is what the VAR-143 finding rests on.
- Verdicts are about the records, not the chapter, which I did not read.
