# Records review — chapter 9, block B (CAT-101 to CAT-150)

Reviewer brief 2. Every record in `research/09-catalogs.yml` with an id from
CAT-101 to CAT-150: 50 records, 16 source documents. Every cited line range was
opened and read in context with `paperclip cat --lines`; no verdict below rests
on a `search` or `map` summary. All 16 documents are PMC full text and none of
the 50 records is a preprint read, so the `preprint:` trap does not arise here.

Source content is paraphrased throughout. Where a word is load-bearing I quote
at most a few words, because a reviewer's "source says" span is how the paper's
own wording gets copied into a record during the fix.

Beyond the per-record read I ran the mechanical check the chapter-9 pass
recommended — every digit in `claim:` must occur on that record's own cited
lines. It fired on 15 records: 11 were the researcher's declared arithmetic or a
publication year, and 4 were real anchor gaps with their own section below.

## Verdict table

| id | verdict | flag |
|---|---|---|
| CAT-101 | ok | |
| CAT-102 | ok | claim says "published in 2021", record's `year:` says 2022 |
| CAT-103 | ok | "independently" is not on the cited line; see borderline |
| CAT-104 | ok | "never was" is an inference, not a statement |
| CAT-105 | ok | |
| CAT-106 | ok | |
| CAT-107 | ok | |
| CAT-108 | **scope too wide** | reconciliation with CAT-107 is note-only |
| CAT-109 | **scope too wide** | the limiting qualifier is note-only |
| CAT-110 | ok | |
| CAT-111 | ok | |
| CAT-112 | ok | "at the same point in time" for releases 3 months apart |
| CAT-113 | ok | **anchor incomplete**; missing method caveat |
| CAT-114 | ok | **anchor incomplete** (month dates); missing method caveat |
| CAT-115 | ok | |
| CAT-116 | ok | |
| CAT-117 | **scope too wide** | contradicted by CAT-146's and CAT-115's numbers |
| CAT-118 | ok | |
| CAT-119 | ok | |
| CAT-120 | ok | |
| CAT-121 | ok | note's tissue-panel scope sits on an uncited line |
| CAT-122 | ok | release date taken from a figure legend |
| CAT-123 | ok | |
| CAT-124 | ok | |
| CAT-125 | ok | |
| CAT-126 | **number wrong** | the defect is in `note:`, not in `claim:` |
| CAT-127 | ok | |
| CAT-128 | ok | |
| CAT-129 | **scope too wide** | both the denominator and the neighbour are narrower |
| CAT-130 | ok | "the two resources a clinician was most likely to consult" |
| CAT-131 | ok | |
| CAT-132 | ok | |
| CAT-133 | ok | |
| CAT-134 | ok | **anchor incomplete** (the comparison itself sits at L41) |
| CAT-135 | ok | "unique" is ambiguous in the source; see borderline |
| CAT-136 | ok | |
| CAT-137 | ok | |
| CAT-138 | ok | **anchor incomplete** (four items, all correct) |
| CAT-139 | ok | |
| CAT-140 | ok | |
| CAT-141 | ok | missing method caveat |
| CAT-142 | ok | |
| CAT-143 | ok | |
| CAT-144 | **proposal as finding** | and "1,010 further" invites a double count |
| CAT-145 | ok | |
| CAT-146 | ok | |
| CAT-147 | ok | |
| CAT-148 | **qualifier lost** | the confounds are on the cited line, note-only |
| CAT-149 | ok | |
| CAT-150 | ok | |

**43 ok, 7 defects** (CAT-108, CAT-109, CAT-117, CAT-126, CAT-129, CAT-144,
CAT-148), **and 4 further records need a `lines:` amendment before the writer
uses them** (CAT-113, CAT-114, CAT-134, CAT-138). Nothing was uncheckable. The
dominant pattern across the defects is not arithmetic — every digit in this
block is right — it is that the qualifier which decides what a claim may say is
sitting in `note:`, where the digest does not show it.

---

## Defects

```
CAT-108  scope too wide
  claim says: "the tag admits only protein-coding transcripts whose CDS is
    complete with both start and stop codons identified, which excludes ... any
    transcript whose biotype is nonsense-mediated decay, retained intron or
    processed transcript"
  source says: that is the definition the 2015 comparison used, and it is exact
    at the word level — but the cited line defines Basic inside a study that had
    already thrown out every non-coding locus. The same line sets out all four
    genesets at protein-coding loci only, and L23 says so again. The source
    therefore supports "only protein-coding transcripts" as that study's
    operational filter, not as what the basic tag does. The chapter's own
    CAT-107 says Ensembl in 2025 describes Basic as also carrying one transcript
    per locus for every other biotype, lncRNAs included. The record knows this:
    its note spells the reconciliation out. But the note is where the digest
    hides it, so a writer sees a flat "only protein-coding transcripts" and a
    flat CAT-107 and has no way to tell they are two scopes rather than a
    contradiction.
  lines read: PMC4502323 L57 (cited), L23; PMC11701638 L114 for the comparison
```

```
CAT-109  scope too wide
  claim says: "MANE Select and Ensembl Canonical ... amount to less than a
    seventh of the comprehensive set"
  source says: less than a seventh of *that paper's* comprehensive set, which
    the cited line defines as the transcripts of protein-coding genes in GENCODE
    48 and then calls the Comprehensive set as shorthand. GENCODE Comprehensive
    as GENCODE distributes it also holds lncRNA, pseudogene, small RNA and IG/TR
    transcripts — at GENCODE 47 the lncRNA transcripts alone outnumber the
    protein-coding-gene ones (CAT-116). So the real comprehensive set is far
    larger than the denominator behind "one-seventh", and the ratio would be
    smaller against it. The record's note states the restriction correctly and
    the note is the only place it appears.
  lines read: PMC13689501 L47 (cited); PMC11701607 L86-L89 for the comparison
```

```
CAT-117  scope too wide
  claim says: "for pseudogenes and small RNAs a gene is defined to contain
    exactly one transcript model, so the gene and transcript columns are
    identical for those biotypes by definition rather than by measurement"
  source says: the cited caption does state that rule, in those words, for its
    own table. The clause after "so" does not follow. That table prints no
    transcript count at all for pseudogene, small RNA or IG/TR, so nothing in it
    is identical; and in the two GENCODE tables that do print pseudogene
    transcript counts the columns differ — GENCODE 41 at 14,737 pseudogene genes
    against 19,737 pseudogene transcripts, which is the table this book's own
    CAT-146 cites, and GENCODE 35 at 14,767 against 18,664, which is CAT-115.
    Only small RNA is equal in both (7,566 and 7,569). The chapter would print a
    statement two of its own records disprove. The readthrough half of the claim
    is exact and fine.
  lines read: PMC11701607 L84-L89 (cited); PMC9825462 L90-L93 and PMC7778937
    L85-L88 for the contradicting tables
```

```
CAT-126  number wrong  (the defect is in `note:`, not in `claim:`)
  claim says: "manual curation validated an effect on an alternative protein for
    only 13 of the 32 misses, reported as 0.042 per cent"   [correct as written]
  note says: "The 0.042 per cent is the paper's figure and its denominator is
    the PubMed-supported pathogenic total rather than the 31,291 of this subset."
  source says: the denominator is the 31,291 of this subset. 13/31,291 = 0.0415
    per cent, which rounds to the paper's 0.042. The rivals do not: 13/33,736 is
    0.039 and 13/34,833 is 0.037. The note asserts the opposite of what the
    arithmetic supports, and under this project's own rule that writers must now
    read record notes, it would attach the wrong denominator to a figure the
    chapter is likely to quote.
  lines read: PMC9579139 L44 (cited), with L37 and L40 for the two rival totals
```

```
CAT-129  scope too wide
  claim says: "about 17 per cent of genes have at least one transcription start
    site within a kilobase of a start site belonging to a different gene, and
    restricting to MANE Select annotations alone brings that to about 10 per
    cent"
  source says: both figures are exact, but the cited line states that the
    authors deliberately narrowed to the case of two separate *protein-coding*
    genes with adjacent start sites. So the denominator is protein-coding genes,
    not genes, and a start site only counts as a neighbour if it belongs to
    another protein-coding gene — which means the 17 per cent is a floor for
    genomic crowding, not a measure of it, since lncRNA and pseudogene
    neighbours were excluded by design. Nothing in the claim or the note carries
    either restriction. The seven-point drop the record builds its argument on
    survives the correction; the absolute figures do not travel as stated.
  lines read: PMC13689501 L48 (cited), L47 for the annotation release
```

```
CAT-144  proposal as finding
  claim says: "Part of the gap between a representative transcript and the
    expressed one is the tissue panel rather than the choice"
  source says: the authors offer the tissue panel as one possible reason among
    several and hedge it twice — it is "another possible reason", and the 1,010
    transcripts "may be partially attributed" to the difference in tissue
    coverage. They offer a competing explanation in the same breath, that MANE
    assignment rests on evidence their expression ranking does not use. The
    claim converts a hedged candidate explanation into the reading of the
    result. The record's note firms it up the same way, saying those authors
    attribute the 1,010 to tissue coverage rather than to the choice.
    Two smaller things on the same line. The enrichment in testis, colon and
    spleen is asserted with citations to other work and no test statistic, which
    the note records and the claim states flatly. And the source's "additional
    1,010" is additional to the 13,245 matching transcripts, so the 1,010 sit
    inside the 3,153 that differ in V9; the claim's "1,010 further MANE Select
    transcripts" reads as 1,010 on top of the 3,153 and invites a chapter
    sentence that adds them.
  lines read: PMC9518666 L38 (cited)
```

```
CAT-148  qualifier lost
  claim says: "Which transcript is the expressed one is itself unstable between
    data releases: selecting one top-ranked protein-coding transcript per gene
    gave 19,591 genes in GTEx V8 and 18,516 in GTEx V9, and only 13,542 genes
    kept the same top-ranked transcript across the two"
  source says: the counts are exact and the partition is clean (13,542 + 4,974 =
    18,516). But the cited line does not leave the instability unexplained: in
    the same breath those authors name the difference in tissue types, the
    difference in sequencing depth, published reports of discrepancies between
    Illumina and Oxford Nanopore, and the possibility that part of the variation
    is a short-read against long-read effect. The companion line, cited by
    CAT-144, puts numbers on it: V8 covers 54 tissue types and V9 covers nine,
    and V9 is the long-read release. So V8 and V9 are not two releases of one
    measurement; they differ in platform and in tissue panel, which is most of
    what the chapter wants the comparison to control for. All of this sits in
    the record's note and none of it in the claim, and the claim is the thing
    the writer gets. As stated it supports "the expression ranking is unstable
    between releases"; what the line supports is "it is unstable between two
    releases that also changed platform and tissue panel".
  lines read: PMC9518666 L32 (cited), L38
```

---

## Anchor incomplete — claim correct, part of it not on the cited lines

This is the class the chapter-9 pass flagged (28 claims carrying a release or a
denominator from an uncited line). In each case I found the missing element
elsewhere in the same paper and confirmed the claim is accurate; the gap is in
`lines:`/`anchor:`, not in the finding.

```
CAT-113  anchor incomplete
  claim says: "across ten sampled Ensembl releases, RNA isoform annotations rose
    from 194,305 in Ensembl v76 of August 2014 to 252,798 in Ensembl v109 of
    February 2023"
  cited line holds: both totals, the 58,493 increase, the 19,291 added between
    the 2019 and 2020 releases, and the 2,091/1,638/47 Venn counts — with the
    years given only as bare "2014" and "2023", and v76 named but not v109.
  where the rest is: L25 gives both release numbers with their release months;
    L55, in methods, gives the ten representative annotations, one per year.
  lines read: PMC12679773 L28 (cited), L25, L55
```

```
CAT-114  anchor incomplete
  claim says: "from 79,431 in v76 of August 2014 to 89,374 in v109 of February
    2023"
  cited line holds: both counts, the 9,943 increase, both release numbers, and
    the 2,248 and 5 Venn counts. Only the month precision is missing.
  where the rest is: L25.
  lines read: PMC12679773 L29 (cited), L25
```

```
CAT-134  anchor incomplete
  claim says: "Most of the difference between the two catalogues is which
    variants get annotated at all rather than which annotation they get"
  cited lines hold: the four shared fractions (68 per cent of 1.36 million, 82
    per cent of 1.1 million, 93 per cent of 1.4 million, 98 per cent of 1.33
    million), all exact, and both release identifiers. They do not hold the
    comparison the headline makes, which needs the discordance rate as its
    smaller term.
  where the rest is: L41, the line CAT-133 cites, where those authors say the
    larger source of difference between consequence predictions is variants
    mapping to only one dataset. So the claim is their own reading, correctly
    stated, anchored one line short of where they state it.
  lines read: PMC4502323 L40, L57 (cited), L41
```

```
CAT-138  anchor incomplete (four items, all verified correct)
  claim says: "between Ensembl v96 of April 2019 and v109 of February 2023 and
    were expressed above a threshold of median unique counts above one and at
    least one count per million ... and more than 75 per cent in at least one
    tissue for 50 genes, 10.1 per cent"
  cited line holds: the 497 denominator, 171 at 34.4 per cent above a quarter in
    all nine tissues, 50 at 10.1 per cent above three quarters with no tissue
    scope at all, and the 184-of-452 companion. It names neither release,
    neither date, nor the threshold.
  where the rest is: L39 names both releases with their months and states the
    threshold, and L62 restates it; the missing tissue scope is in the Fig. 3c
    legend at L44, which does say "in >= 1 tissue" for the 50 genes. So the
    record's qualifier is right rather than invented — but on L41 alone the
    50-gene figure is unscoped, and anyone writing from L41 would be guessing.
  caution for the writer: the paper states its threshold two ways. The methods
    and the results text put the ">" on the counts and the ">=" on CPM; the
    Fig. 3c legend reverses the two operators. The record follows the methods,
    which is the right choice.
  lines read: PMC12679773 L41 (cited), L39, L44, L62
```

---

## Borderline — reported because a false positive is cheap

- **CAT-103, "independently".** The claim says a coding region enters CCDS only
  when NCBI and Ensembl "have independently annotated identical CDS
  coordinates". The requirement of identical CDS coordinates in both annotations
  is exact on the cited line; the word "independently" is not there. The next
  line, which the record does not cite, describes expert curators from the
  collaborating groups reviewing flagged identifiers together and resolving
  protein-annotation differences through a voting process. That is a negotiated
  agreement at the margin, not two independent votes, and this chapter cares
  about exactly that distinction — the record's own note elsewhere makes the
  point for MANE and APPRIS. The substance of the claim is unaffected; the one
  word should either be dropped or anchored to the line that supports it.

- **CAT-104, "never was".** "CCDS is not one transcript per gene and never was"
  is a claim about every past release. The cited line supports the present tense
  (32,524 identifiers across 18,892 genes) and says recent growth comes from
  adding identifiers for alternatively spliced transcripts inside genes that
  already had one. The historical half rests on the inclusion rule in CAT-103's
  line rather than on anything in this one, and the per-release history is in a
  figure. Defensible as a statement about the rule; not anchored as a statement
  about the releases.

- **CAT-102, the year.** The claim sentence opens "An Ensembl tutorial published
  in 2021" while the record's `source.year` is 2022 and the bibkey is
  `hunt2021vep`. `meta.json` gives `pub_year: 2021` and `pub_date: 2021-12-02`;
  2022 is Crossref's issue year, which is what `metadata_source: crossref` put
  in the field. Both are defensible, but the chapter would print a sentence
  saying 2021 beside a numbered reference saying 2022. Eight other records in
  this block carry the same bibkey-against-`year:` offset (CAT-104/105,
  CAT-107/110, CAT-111, CAT-115, CAT-146/149/150), so the convention is
  consistent and CAT-102 is the only one that puts the other year into a claim.

- **CAT-112, "at the same point in time".** The claim names RefSeq release 57 of
  January 2013 against Ensembl version 69 of October 2012 — both correct, both
  on the cited lines — then says the two differed in size by about a factor of
  two "at the same point in time". They are three months apart. The factor is
  right (208,677 / 105,258 = 1.98); it is the phrase that is loose, and in a
  chapter arguing that a count without its release is not a number it is the
  kind of phrase the chapter should not inherit.

- **CAT-121, the tissue panel.** Everything in the claim is on the cited lines.
  But the claim calls the comparator GTEx V9 long-read transcript expression and
  the note scopes the ranks to the nine tissue types in V9, and both facts live
  on L38, which this record does not cite (CAT-144 does). The note's other
  observation is exact and worth keeping: the paper calls 16,398 matched
  transcript records on one line and matched protein-coding genes on another.

- **CAT-122, a date from a figure legend.** The ClinVar VCF release of 4 April
  2021 exists in that paper only in the Fig. 3 legend, and the record cites the
  legend line to carry it. CAT-101's note is praised in `notes-ch09.md` for
  *refusing* a figure-legend source for the Ensembl Canonical rule; CAT-138's
  tissue scope is a third instance. The three records are not consistent with
  each other about whether a caption may be cited for a fact. SCHEMA's rule 4
  forbids reproducing figures and captions, which is not the same as citing a
  release identifier stated in one — but it should be settled once rather than
  per record.

- **CAT-130, "the two resources a clinician was most likely to consult".** The
  cited line says those authors picked two representative resources, gnomAD and
  ClinVar, because they reflect data the clinical community uses, give
  orthogonal views, and had broad enough gene coverage to make the analysis
  informative. "Most likely to consult" is a shade stronger than that.
  Everything numeric is exact, and the note's denominator caution checks out:
  that paper puts its manually curated clinically relevant set at n = 3,803,
  while 2,945 + 1,779 = 4,724, so the record is right to refuse a denominator.

- **CAT-135, what "unique" means.** The note asserts that unique here means
  found only in that set rather than non-redundant within it. The Fig. 2 legend
  says the opposite in so many words, glossing unique as non-redundant. I think
  the record's reading is still right, because it is the only one under which
  the magnitudes cohere — GENCODE Comprehensive at protein-coding loci is not
  three times RefSeq NXR in total transcript count, and each ratio is paired
  with a shared-translation figure, which is Venn language. But the source is
  genuinely ambiguous and the note resolves it more flatly than the source
  permits. The three ratios are faithful to the cited line.

---

## `notes-ch09.md` items that touch this block, checked against the documents

The file is a checklist, so each item was re-derived from the source. Items from
agents B, C, D and E concern ids outside CAT-101-150 and are not assessed.

**Holds, verified at the cited lines:**

- *"CAT-140 is the record to read before writing any agreement sentence …
  concordance with one of those other conventions is an explicit scoring
  component, and prior clinical-reporting use is the top-ranked parameter of the
  companion pipeline."* Confirmed at PMC9007741 L53, both halves. The Ensembl
  side scores expression, coding constraint, CDS length and concordance with the
  APPRIS principal and UniProt canonical isoforms into a composite and takes the
  highest; the RefSeq side ranks binary parameters with prior clinical use and
  coding-region conservation at the top. The circularity drawn from it is fair.
- *"CAT-150 … 267 translations, resolved mostly by the other database moving to
  match."* Confirmed at PMC9825462 L110.
- *"CAT-148 … 19,591 … 18,516 … only 13,542 unchanged and 4,974 reassigned."*
  The counts are confirmed at PMC9518666 L32, but see the CAT-148 defect block:
  the checklist's gloss that the expression rule "fails the same stability test"
  is not what the line supports, because the line itself names platform and
  tissue-panel differences between the two releases. 13,542 + 4,974 = 18,516
  exactly, so the V9 set partitions cleanly; the drop from 19,591 is lost gene
  coverage, not reassignment, which the checklist does not claim.
- *"CAT-144 … 1,010 match under a 54-tissue panel and not under a 9-tissue
  one."* The count and both panel sizes are confirmed at L38. See the CAT-144
  defect block for the hedge the claim drops and for the subset question.
- *"CAT-121 … 12,375 rank first by expression, and only 125 fall outside the top
  ten."* Confirmed at L35.
- *"CAT-139 … 100 per cent of that gene's expression in one brain region and
  above 80 in two more."* Confirmed at PMC12679773 L43: putamen 100.0,
  cerebellar hemisphere 83.9, frontal cortex 80.0, with the transcript
  identifier on the same line and the other four tissues where it is detected
  but is not the primary isoform.
- *"CAT-102 against CAT-017: coverage of 78 per cent and 97 per cent."* The 78
  per cent half is exact at PMC7613081 L31, with the release and its month on
  the same line, and LAMA3 and SCN2A named there as genes needing a second
  transcript. CAT-017 is outside this block.
- *"The clinical-supplement set is 55 genes at one version, 58 transcripts at the
  next, 64 transcripts at the one after. Three version-labelled points, two of
  them comparable."* All three verified: 55 genes at Ensembl release 104
  (PMC7613081 L31), 58 transcript models at MANE v1.0 (PMC9518666 L16 and
  PMC9825462 L109 independently), 64 transcripts at MANE v1.3 (PMC11701638
  L112). The unit warning is right — the first really is a gene count.
- *"The Ensembl Canonical rule is now anchored in body prose (CAT-101)."*
  Confirmed: PMC7613081 L32 is body prose under a "Transcript selection"
  heading, and it carries both halves of the claim — one default transcript for
  every gene in every species, and the same algorithm picking both, so the two
  coincide wherever a MANE Select exists.
- *"The 83,725-against-87,852 inconsistency is anchored (CAT-118)."* Confirmed:
  PMC5084464 L18 carries 83,725 with citations to earlier reports, L23 carries
  87,852 as that paper's own integration, and 43,415 + 44,437 = 87,852.
- *"The gap is about 82,000 models in the retained-intron, CDS-not-defined and
  NMD biotypes."* Confirmed and anchored, at PMC12679773 L30, which tabulates
  the top five transcript biotypes at Ensembl v109: retained intron 34,074,
  protein-coding CDS not defined 26,471 and NMD 21,347, summing to 81,892. That
  line is not cited by any record in this block and is where the chapter should
  anchor the figure if it uses it.
- *"The GENCODE 41 row is numerically identical between the 2023 and the 2024
  report, so the wording changed and the numbers did not"* (CAT-117's note).
  Confirmed digit for digit: both reports give GENCODE 41 as 19,370 genes /
  167,599 transcripts and 19,095 / 54,291, although the 2023 caption says counts
  are by gene functional biotype and the 2024 caption says they are separated
  into gene and transcript functional biotypes.

**Needs correcting:**

- *"CAT-138: … 50 genes exceed three quarters in at least one [tissue]."* True,
  but not from the line CAT-138 cites. See the anchor-incomplete block: the
  tissue scope is in the Fig. 3c legend, and the cited line leaves the 50-gene
  figure unscoped.

- *"And CAT-142's 87,814 sits on the second series, not the first."* Stated more
  firmly in the checklist than the record allows, and I agree with the record
  after reading its line: the line attributes 87,814 to the V40 GENCODE dataset
  while naming a `.basic.annotation.gff3` file as what was retrieved, and never
  says which counting rule produced the number. CAT-142's own note has it right
  — which of the two sets it describes cannot be settled from that line. If the
  chapter needs the two series separated, use the records that state their own
  rule (CAT-116 and CAT-114) and anchor the gap at the L30 biotype table above.

**Scoped rather than contradicted:**

- *"No per-release transcript count series exists in prose anywhere … none
  carries a human gene or transcript count in prose; the statistics are
  figures."* I did not re-run the ten-database-paper sweep that negative is
  scoped to, so I cannot say whether it holds for those papers, and I am not
  reporting it as wrong. Two things I did verify sit awkwardly with the blanket
  phrasing. GENCODE's counts are in **tables**, not figures, and this block
  cites three of them as text lines (CAT-115, CAT-116, CAT-146). And
  PMC12679773 carries endpoint counts in running prose, including, at **L50**, a
  dated point that no record in this block holds: that paper's discussion gives
  the Ensembl v114 annotation of May 2025 at 387,954 isoform annotations, which
  it calls roughly a 1.5-fold increase over the 252,798 of v109 that its own
  analysis uses. That is a 2023-to-2025 step on CAT-113's own counter, in prose,
  with both releases named — a lead worth chasing rather than a record I am
  making. The accurate form of the negative is CAT-113's own note: the
  *intermediate* per-release values are in a figure and a supplemental table, so
  only the endpoints are anchorable.

**A method caveat none of the four Page-2025 records carries.** That paper's
methods state that the 2014 and 2015 annotations carried additional alternative
contigs which those authors excluded from all of these analyses. So the 2014
endpoint in CAT-113 (194,305), CAT-114 (79,431) and CAT-141 (58,764) is a
filtered recount rather than the release's own figure, and the increases of
58,493, 9,943 and 3,946 are computed across a scaffold rule imposed on the early
releases only. The exclusion makes the series more comparable, not less, so this
is not a number defect — but it is a statement about the evidence, which is
where this project's reviews keep finding the damage, and no record says it.

---

## What I checked mechanically and found clean

- **Anchors.** All 50 `anchor:` fields match
  `https://paperclip.gxl.ai/citations/papers/<doc_id>#<lines>` exactly.
- **Shared anchors.** No record in CAT-101-150 shares a `(doc_id, lines)` pair
  with any other record in the file, so the ruling `notes-ch09.md` asks for on
  seven long-read records does not arise in this block.
- **Bibkeys.** No bibkey in the file maps to more than one DOI or doc_id, so the
  two-bibkeys-for-one-work gate is clean for all 16 of this block's sources.
- **Source metadata.** Every DOI and journal in the 50 records matches
  `meta.json` for its document. Author strings are all in the project's
  `Lastname, A. B.;` form with `metadata_source: crossref`, so the eleven
  corpus-format author blocks `notes-ch09.md` warns about are not in this block.
- **Tiers.** All 50 use descriptive tiers, which brief 1 requires for an
  annotation and measurement chapter, and I checked each against what the source
  did rather than against the three biology strings. No mismatch, including the
  three that could have gone wrong: CAT-127 is tiered as a plan rather than an
  outcome and its claim says "expected to"; CAT-139 states that there is no
  perturbation and no functional test; CAT-128's tier names the authors' own
  scope limitation, which really is on the cited line.
- **Independence notes.** Spot-checked the load-bearing ones against author
  lists. CAT-122 to CAT-126's "these authors build APPRIS" is right — that paper
  is Pozo, Rodriguez, Vázquez and Tress. CAT-149's "the same authors co-authored
  the MANE paper" is right — Frankish and Cunningham appear on both. CAT-102's
  "share the EMBL-EBI annotation group" understates it: Flicek and Cunningham
  are named authors on both papers.
- **Derived arithmetic.** Eleven claims carry a number the researcher computed,
  each says so, and each checks out: CAT-104 (32,524/18,892 = 1.72), CAT-112
  (208,677/105,258 = 1.98), CAT-115 (154,580/19,954 = 7.75; transcript sum
  230,163), CAT-116 (19,433 − 19,370 = 63), CAT-118 (87,852 − 83,725 = 4,127),
  CAT-125 (47/33,736 = 0.139 per cent, and 143/34,833 = 0.411, which confirms
  the note's reading of which total the paper used), CAT-130 (2,945 + 1,779 =
  4,724), CAT-136 (100 − 85.7 = 14.3), CAT-146 (transcript sum 249,613, gene sum
  61,178), CAT-148 (13,542 + 4,974 = 18,516). CAT-131's 488,113/590,893 = 82.6
  per cent is the paper's own 83.
