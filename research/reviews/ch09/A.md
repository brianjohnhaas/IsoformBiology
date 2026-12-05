# Chapter 9 records review, block A: CAT-001 to CAT-053

Reviewer: records against sources (brief 2). Scope: every record in
`research/09-catalogs.yml` with an id in CAT-001..CAT-053. That is **44 records**
present; CAT-004, CAT-013, CAT-026, CAT-034, CAT-037, CAT-040, CAT-045, CAT-048
and CAT-050 do not exist in the file.

Every cited line range was opened and read with `paperclip cat
/papers/<doc>/content.lines --lines a-b`, plus surrounding lines for context. No
record was judged from a search or map summary. Sixteen source documents, all
full-text, none abstract-only.

The `source says:` lines below are my own restatement of what the lines support.
Where a source's exact wording is the finding — a modal verb, a hedge, a tense —
the fragment is quoted and kept to a few words, because that is the defect
itself.

Two mechanical checks supplement the reading:

- **Digit audit.** Every numeral in each `claim` was checked for presence on that
  record's own cited lines, with a tolerance for rounding and for a percentage
  the researcher derived by dividing two numbers both on the line. Exactly one
  real hit: CAT-052. The other three hits were the "4" in "ENCODE4".
- **Metadata audit.** For all sixteen documents, `meta.json` title, DOI, journal
  and `pub_year` were compared against the `source:` block. Results in their own
  section below.

**The rule I applied for anchors**, since two rows turn on it: a clause that
changes what the claim asserts and is not on the cited lines is reported as a
defect (CAT-020). A corroborating detail that sits just outside the cited range
is reported as an advisory (CAT-042, where the exclusion policy is on L43 and
the range ends at L42).

---

## Verdict table

| id | verdict |
|---|---|
| CAT-001 | ok |
| CAT-002 | ok |
| CAT-003 | ok |
| CAT-005 | ok |
| CAT-006 | ok |
| CAT-007 | ok |
| CAT-008 | ok |
| CAT-009 | qualifier lost |
| CAT-010 | ok |
| CAT-011 | ok |
| CAT-012 | ok |
| CAT-014 | qualifier lost |
| CAT-015 | ok |
| CAT-016 | qualifier lost |
| CAT-017 | ok |
| CAT-018 | ok |
| CAT-019 | ok |
| CAT-020 | cannot check |
| CAT-021 | ok |
| CAT-022 | ok |
| CAT-023 | ok |
| CAT-024 | ok |
| CAT-025 | scope too wide |
| CAT-027 | ok |
| CAT-028 | ok |
| CAT-029 | ok |
| CAT-030 | ok |
| CAT-031 | ok |
| CAT-032 | qualifier lost |
| CAT-033 | ok |
| CAT-035 | ok |
| CAT-036 | ok |
| CAT-038 | source metadata wrong |
| CAT-039 | ok, flagged — see the trap entry; it carries the same superseded count as CAT-038, expressed as a ratio |
| CAT-041 | ok |
| CAT-042 | ok |
| CAT-043 | ok |
| CAT-044 | ok |
| CAT-046 | ok |
| CAT-047 | qualifier lost |
| CAT-049 | ok |
| CAT-051 | qualifier lost |
| CAT-052 | number wrong |
| CAT-053 | ok |

**34 ok, 9 defects, 1 cannot check.** CAT-039 is counted in the 34 but is the
one row a later pass may want to reclassify; the case for and against is in its
trap entry.

Two block-level findings are not per-record verdicts and are at the end: no
record in this block declares a tier, and eight anchors are shared.

---

## Detail, ranked by how much it would cost the chapter

### CAT-038  source metadata wrong

**The `source:` block itself is right and should not be edited.** `preprint:
true` is correctly set, the `note:` correctly says the lines read were the
preprint's, and carrying the journal DOI with the preprint's lines is what
SCHEMA's editorial rule 1 prescribes. The defect is in the claim sentence and
the number.

```
CAT-038  source metadata wrong
  claim says: "added just under 100,000 previously unannotated transcripts to
    already-annotated genes. Figures here are from the preprint; the journal
    version was not available in the corpus."
  source says: The preprint lines do give that rounded figure. But the version
    of record is in the corpus after all, as an abstract-only document under
    the same DOI, and its abstract puts the same quantity at just over 70,000 —
    roughly 30,000 fewer. The claim therefore states, under a journal DOI, a
    count that journal's abstract replaced, and its sentence about the corpus
    is false. The abstract-only record also changes the protein-validation
    statement from a comparison of proportions to a flat 10 per cent of novel
    transcripts.
  lines read: bio_68a8e7ff6c37 L23 (preprint); 175536821 L1 and its meta.json
    (published, text_access abstract_only, pmcid PMC10337767); PMC10337767
    itself returns nothing, so no full text of the published version is held.
```

Three things make this the most consequential row in the block.

1. The assertion about the corpus is a claim about the evidence sitting inside a
   `claim:` field, which is the defect class this project keeps finding. I
   reproduced the retrieval independently: `paperclip grep --source abstracts
   "Transcriptome variation in human tissues revealed by long-read sequencing"
   /papers/` returns document 175536821 on the first attempt.
2. The same research file now contains CAT-221, which cites document 175536821
   directly. The file contradicts itself about whether that document exists.
3. Anything the chapter says about this dataset's protein validation, sourced
   from this document, is also superseded.

### CAT-052  number wrong

```
CAT-052  number wrong
  claim says: "reports MANE Plus Clinical as having grown to 64 transcripts by
    release v47 - up from the 55 at first publication"
  source says: The cited line reports 64 annotated transcripts, with "so far"
    and no release attached to the figure. No 55 appears anywhere on it. The 55
    comes from a different paper, the MANE publication itself (recorded as
    CAT-018), and there it counts genes, not transcripts.
  lines read: PMC11701607 L121-L122; PMC9007741 L22
```

So the growth statement subtracts a gene count from a transcript count. It is
also the only digit in the block that the mechanical audit could not find on its
own cited lines. The first half of the claim — that GENCODE states a single
transcript often fails to capture all the functionally and clinically important
sequence in a gene — is exactly supported and unaffected.

"By release v47" is a second, smaller problem: the paper describes v47
throughout, but the line itself dates the 64 only as "so far". In a chapter
whose own thesis is that a count without its release is not a number, a record
that supplies the release from context rather than from the line should be
fixed at the same time.

### CAT-032  qualifier lost

```
CAT-032  qualifier lost
  claim says: "cut the apparent novel fraction from roughly 27-52 per cent down
    to 2-5 per cent, a reduction of up to 26-fold"
  source says: The line gives a two-by-three grid, not a range. One
    individual's transcript sets were scored against two reference releases on
    three platforms: against the GENCODE release the novel fractions were 26.7,
    45.54 and 45.54 per cent for PacBio, Nanopore and Illumina; against the
    RefSeq release the same three sets gave 42.86, 51.55 and 50.51. The
    population-catalog row is 1.98, 2.46 and 4.84. So the claim's low end is
    one platform against one reference and its high end is another platform
    against the other reference: part platform effect, part reference effect,
    presented as a single quantity. Holding the platform fixed, swapping only
    the reference moves PacBio from 26.7 to 42.86 per cent. The fold reduction
    is the paper's own, and is right, but the 26-fold is the maximum of the
    RefSeq row; the GENCODE row runs 9.41 to 13.48.
  lines read: PMC13041807 L28, with L27 and L29 for context
```

The research pass's note on this is correct, and CAT-273 now carries all six
numbers separately with their own anchor. Flagged here because CAT-032 is the
record a writer reaches for first.

### CAT-047  qualifier lost

```
CAT-047  qualifier lost
  claim says: "maximal transcript representation helps gene-level read
    assignment and transcript discovery but degrades isoform-level
    quantification by spreading reads across near-identical models"
  source says: The line grants the benefit for transcript identification and
    gene-level quantification, then states the isoform-level cost as a
    possibility — "may instead hinder" — by over-dispersing counts across
    structurally similar isoforms or assigning reads to isoforms absent from
    the sample. A hedged possibility has become an asserted result. The line
    supports the mechanism and carries no citation for the effect, and the
    article is a Perspective rather than a measurement. The claim's framing
    word "incoherent" is also firmer than the source, which says only that
    different users' needs may appear incompatible and then recommends a
    minimal reference for isoform-level work.
  lines read: PMC12047247 L28-L33, plus L1-L6 for the article type and byline
```

### CAT-014  qualifier lost

```
CAT-014  qualifier lost
  claim says: "only 54,840 of the 251,614 transcript models ever annotated -
    about 21.7 per cent - kept the same annotation in every release, with
    biotype reassignment and outright deletion affecting the rest"
  source says: Both figures and the percentage are on the cited lines, and the
    arithmetic checks (54,840/251,614 = 21.79 per cent). The causal attribution
    does not follow. The paper's own compendium line puts the v1 transcript
    count at 87,852 against 251,614 across all 24 releases, so about 163,762 of
    those models did not exist in v1 and could not have carried the same
    annotation in every release — and the consistent set, 54,840, is itself
    smaller than the v1 total. Being annotated later is the commonest reason a
    model is not "consistent", and it is not churn. The paper's Fig. 2 legend
    makes the same point about its own NA class, which pools models that were
    deleted with models that never existed in that version.
  lines read: PMC5084464 L9, L63 (cited) and L23, L28, L30, L31, L64
    (mechanism and the v1 total)
```

The deletion and reassignment figures the claim gestures at are real — an
average of 2,160 deletions per release, 11,410 in the worst — but they live on
L28 to L31, which this record does not cite. As written the claim invites a
chapter sentence saying roughly four fifths of GENCODE models were reassigned or
deleted, which the paper does not support.

### CAT-016  qualifier lost

```
CAT-016  qualifier lost
  claim says: "they agreed on the same transcript for only 14 per cent of
    protein-coding genes, which is the concrete measure of the problem MANE was
    built to fix"
  source says: The 14 per cent counts selections that were identical, which in
    this workflow means the same coding sequence and exon structure including
    the extent of the ends. The same line then decomposes the remainder: 73 per
    cent of genes differed only in untranslated regions, in the extent of an
    end or in the choice of UTR exons; 11 per cent differed in the coding
    sequence; 2 per cent were other cases such as a transcript missing from one
    source. So the two groups picked transcripts with different coding sequence
    for 11 per cent of genes, not 86.
  lines read: PMC9007741 L15-L16
```

The number is right; the decomposition is what makes it readable. A chapter
sentence built on 14 per cent alone overstates how far the two projects
disagreed about which isoform matters, which is the opposite of the point MANE's
own authors were making on that line.

### CAT-051  qualifier lost

```
CAT-051  qualifier lost
  claim says: "GENCODE Primary takes every MANE Select and MANE Plus Clinical
    transcript plus a minimal computationally selected remainder, averages two
    transcripts per protein-coding gene in its first human release, and became
    the default browser view - while the full comprehensive set stays
    available."
  source says: The line supports the composition and the average of two
    transcripts per protein-coding gene. It adds a membership rule the claim
    drops: Primary at present considers only full-length protein-coding
    transcripts, so partial-CDS and non-coding models are excluded by
    construction rather than merely not selected — the worked WEE1 example in
    the figure legend on the preceding page shows two partial-CDS models kept
    out on exactly that ground. "Became the default browser view" renders the
    line's "will now become the default annotation view" in the two named
    browsers as already accomplished. And the final clause, that the full
    comprehensive set stays available, is not on the line; it can be inferred
    from the line offering Primary and Basic as options for users who do not
    want full complexity, but it is not read.
  lines read: PMC11701607 L119-L122
```

### CAT-025  scope too wide

```
CAT-025  scope too wide
  claim says: "so one library design cannot be optimal for both"
  source says: The lines report that longer and more accurate reads give more
    accurate transcript structures while greater depth gives better abundance
    estimates, and the recommendations section names different library types
    for the two goals. Neither says that no design can serve both; what was
    shown is that the designs tested traded one against the other. As written
    the claim is an impossibility statement, and it is the record's own
    inference.
  lines read: PMC11543605 L54, L64-L65, L146
```

Everything in the claim before that clause is exactly supported.

### CAT-009  qualifier lost

```
CAT-009  qualifier lost
  claim says: "added over 140,000 new human and 132,000 new mouse lncRNA
    transcript models in a single annotation generation"
  source says: The line gives both counts and both fold-changes exactly, and
    then says the "vast bulk" first appeared in one named release per species —
    not all of them. The additions are the output of a multi-year capture
    long-read project, reported across a two-year window.
  lines read: PMC11701607 L95-L96
```

Low severity: every number is exact. Flagged because "in a single annotation
generation" is the kind of phrase a chapter turns into "in one release".

### CAT-020  cannot check

```
CAT-020  cannot check
  claim says: "part of which reflects transcript-ID mismatch between the
    GENCODE releases used rather than disagreement about which isoform is
    highest"
  source says: The one cited line supports the first half of the claim exactly
    — the matched-gene count and the count of MANE Select transcripts that were
    also the top-ranked protein-coding transcript — and says nothing about
    release mismatch. The clause is nevertheless true of this paper, and is
    supported by two lines the record does not cite: the expression data were
    quantified against an older GENCODE release than the one MANE was taken
    from, 1,685 of the matched genes had no matching transcript identifier at
    all, and the paper's own four-way split of its 19,062 MANE genes is 13,245
    matching, 3,153 with a genuinely different top-ranked transcript, 1,685
    identifier-unmatched and 979 gene-unmatched. The number for actual
    disagreement about which isoform is highest is therefore 3,153 genes, not
    the 4,838 that subtracting 13,245 from 18,083 implies.
  lines read: PMC9518666 L7 (cited), L17, L31, L34, L42 (where the clause is
    supported)
```

"Cannot check" is meant literally: a reader auditing the cited anchor cannot
confirm the clause. The substance is right and the fix is an anchor, not a
claim — and the chapter would be better served by 3,153, which is a number
rather than a hedge.

---

## Rows that are `ok` but carry a trap for the writer

Not defects. Each is a place where the record is faithful to its lines and a
chapter sentence could still go wrong.

- **CAT-039 — the flagged one.** The claim's "77 per cent novel" is exactly what
  the preprint line says, so against its cited lines the record is sound. But
  0.77 × 127,478 is about 98,200, and CAT-222 records the preprint's own exact
  novel-transcript count as 98,372 (98,372/127,478 = 77.2 per cent). So this
  ratio **is** the superseded count of CAT-038 in another form: the published
  abstract replaced it with just over 70,000. Two consequences. First, any
  chapter sentence pairing "127,478 transcripts" with "77 per cent novel" will
  carry the preprint's arithmetic under a Nature citation. Second, whether the
  published version still supports 77 per cent **cannot be checked**: the
  published record is abstract-only, and its abstract gives neither a total
  transcript count nor a percentage. The preprint caveat for this record lives
  only in `note:`, which the digest does not show writers. I have left the
  verdict at `ok` because the claim matches its anchor, and flagged it here
  because a later pass may reasonably decide it belongs with CAT-038.
- **CAT-002.** The claim's derived "about 37 per cent" (76,469/206,806 = 36.98)
  sits on the same line as the paper's unrelated 37.3 per cent of exon junction
  chains being novel, which is what CAT-003 cites. Two different quantities
  round to the same number on one line. If the chapter prints 37 per cent once,
  it must be unambiguous whether it means transcripts or junction chains.
- **CAT-005.** The body line gives 73.0 per cent, which the record uses; the
  paper's own abstract gives 74 per cent for the same quantity. The source is
  internally inconsistent by a point and the record picked the body figure,
  which is the right choice. Separately, and this is my reading rather than
  something the line states: the denominator looks like protein-coding genes for
  which a predominant transcript was called in this dataset, not all
  protein-coding genes, and the line does not say which.
- **CAT-006.** The cited line does name the single-representative-transcript
  assumption and names MANE as its instance, and the paragraph does set
  transcript diversity up as a challenge for basic and preclinical biology.
  "Framed their own work as a direct challenge" is a fair reading of the paper
  as a whole but is not what that line says in those terms. Reported because it
  is a claim about the evidence rather than about the biology.
- **CAT-017 and CAT-018.** Both are release-stamped: the 97 per cent and 18,584
  genes belong to MANE v0.95 of June 2021, and the 55 belongs to the same
  release and counts *genes*. CAT-102 elsewhere in the file carries 78 per cent
  from an Ensembl release 104 statement a month apart. Neither record is wrong;
  they are two counters. CAT-018's "at first release" is also not something the
  line says — the line says "we have released".
- **CAT-021.** The cited line supports selection from protein structure,
  function features and cross-species conservation. The claim's itemised list
  (mapped structures, functional domains, conserved residues, cross-species
  alignment) is the core-module inventory and is not broken out on that line,
  and "a single principal isoform per coding gene" is firmer than the source:
  the following line says the core modules suffice for the vast majority of
  genes and that ties sometimes need external information.
- **CAT-028.** The 90 per cent and 50 per cent carry no denominator anywhere in
  the body text; the whole validation panel is 178 primer targets, and the next
  line states the set is small and limits general conclusions. The record
  reports its line faithfully. Note that CAT-328's "6 of 30" is a **different
  experiment** (PMC5848618, mouse neural PacBio), not a recount of this one —
  see the notes-ch09 section.
- **CAT-029.** The two ranges are the paper's own wording on the cited line and
  the record says "roughly". The figure legend on the following line lists
  per-pipeline counts running wider, about 15,000 to 192,000 for mouse and
  1,911 to 695,167 for manatee. If the chapter wants the extremes it should take
  them from one place, not mix the two.
- **CAT-041.** The record restates its line accurately and attributes it ("the
  authors judged"), so it should not be amended — but the line's own "about
  42,000 (6%)" is ambiguous in the source, and I verified why inside the
  document. Two other figures round to the same pair: 41,979 novel loci at 6.3
  per cent, being the novel loci with at least one intron out of 668,018, and a
  total gene count of 42,611 in the paper's own comparison table. The chapter
  must pick one and name its denominator.
- **CAT-042.** The GENCODE protein-coding transcript count of 110,309 is CHESS's
  recount of GENCODE under CHESS's counting rule — primary chromosomes only,
  alternative scaffolds excluded — not a figure GENCODE published. The claim's
  "by excluding anything judged non-functional" is supported one line past the
  cited range. Both matter for a side-by-side table, under SCHEMA's rule that
  each project's inclusion rule must be printed.
- **CAT-043.** "Collapsed to 155,875 after reproducibility filtering" compresses
  a filter the line describes as varying by gene biotype and structural
  category; the 59 per cent discarded is class-dependent, not one threshold.
- **CAT-049.** The 21 and 61 per cent are transcript-level figures — exact
  matches to a reference transcript, and novel isoforms of reference genes — from
  the abstract paragraph. They are not comparable with any novel-*loci*
  percentage, which is the trap the research pass flagged for the chicken
  comparison.

---

## Source metadata audit

Compared against each document's `meta.json`. Titles, journals and DOIs agree
with the `source:` blocks throughout, with the two deliberate exceptions and the
two year discrepancies below. No record in this block needed the
`RESOLVE_FROM_DOI` treatment; all sixteen documents carry full metadata.

**Deliberate and correct, stated here so nobody "fixes" them.**

- `bio_68a8e7ff6c37` (CAT-038, CAT-039). The corpus record carries the
  **preprint** DOI, 10.1101/2021.01.22.427687. The YAML carries the **journal**
  DOI, 10.1038/s41586-022-05035-y, with `preprint: true`. That is exactly
  SCHEMA's editorial rule 1. It may also be where the notes-ch09 claim that
  these records "still carry the preprint doi" came from: that is true of
  `meta.json`, not of the YAML.
- `PMC13041807` (CAT-031 to CAT-033). A PMC-style document id does not imply a
  journal version. Its `meta.json` gives `journal: bioRxiv`, `pub_year: 2026`
  and a bioRxiv-style DOI, so `preprint: true` on all three records is right and
  verified, not assumed.

**Two year discrepancies, both the familiar online-ahead-of-issue split.**

- `PMC11701607`, GENCODE 2025 (CAT-007 to CAT-012, CAT-051, CAT-052).
  `meta.json` says `pub_year: 2024`; the YAML says `year: 2025`. The bibkey,
  `mudge2024gencode`, follows the corpus.
- `PMC8728124`, APPRIS (CAT-021, CAT-022). `meta.json` says `pub_year: 2021`;
  the YAML says `year: 2022`. The bibkey, `rodriguez2021appris`, follows the
  corpus.

Neither is wrong in itself — the journal issue year and the online publication
year genuinely differ for both — but the YAML year and the bibkey year disagree
inside the same record, and `resolve_metadata.py` may move one of them. Worth a
decision rather than a surprise at bibliography build time.

---

## The notes-ch09 checklist, where it touches this block

Checked against the documents and against the current `09-catalogs.yml`, not
taken on trust.

**Holds.** "The published version of the GTEx long-read paper IS in the corpus
... just over 70,000 ... the chapter prints the preprint figure as just under
100,000." Confirmed independently; see CAT-038. Document 175536821, L1,
`text_access: abstract_only`, same DOI, pmcid PMC10337767 which is not held as
full text. The change in the protein-validation statement is confirmed on the
same line.

**Holds, and extends further than the note says.** The preprint figure is also
embedded in CAT-039 as a ratio; see that trap entry.

**Holds.** "The chapter's existing 27 to 52 per cent at CAT-032 turns out to be
the corners of that grid, part platform and part reference." Confirmed on
PMC13041807 L28; see CAT-032.

**Holds.** "CAT-047 overstates its own source. That line says a comprehensive
annotation may instead hinder isoform-level quantification and cites nothing."
Confirmed on PMC12047247 L32: the modal is "may instead hinder" and the sentence
carries no citation. See CAT-047.

**Holds, in a stronger and now verified form.** "Two sources the chapter reads as
agreeing actually overlap." The Perspective behind CAT-046 and CAT-047 is by
Monzó, Frankish and Conesa (PMC12047247 L3). Checking the author strings
recorded in the file: **A. Frankish is a co-author of the GENCODE 2025 paper**
behind CAT-007 to CAT-012, CAT-051 and CAT-052, and **also a co-author of the
LRGASP paper** behind CAT-024 to CAT-030; **A. Conesa is a co-author of the
LRGASP paper** as well. So the Perspective is not independent of either record
group, and CAT-046's "GENCODE and benchmarking authors jointly warn" is
accurate. I have written "co-author" throughout: no line I read states anyone's
project role or that either was an organiser.

**Does not hold.** "The chapter's existing CAT-038 and CAT-039 still carry the
preprint doi under that same bibkey, and two dois under one bibkey renders as
whichever the builder reads last." In the YAML, CAT-038 and CAT-039 both carry
the journal DOI with `journal: Nature`, `year: 2022` and `preprint: true`. I
then ran the check the note's worry is really about, across the whole
bibliography rather than one file: **over all `research/*.yml`, 1,174 distinct
bibkeys, none carries more than one DOI.** `glinos2021transcriptome` resolves to
one DOI across all eight records that use it (CAT-038, CAT-039, CAT-221 to
CAT-223, CAT-227 to CAT-229). The identical warning inside CAT-221's own `note:`
is stale for the same reason. Nothing to reconcile.

**Does not hold.** "The same inconsistency exists for the Isopedia records, where
the new ones set `preprint: true` and the existing CAT-031 to CAT-033 do not."
All three carry `preprint: true`, with the bioRxiv DOI and `journal: bioRxiv`,
and the corpus `meta.json` agrees. Verified by reading the YAML for all three.

**Does not hold as a criticism of CAT-041, but its underlying worry is real and
I confirmed the numbers.** The note says the ~42,000 at 6 per cent "is CHESS's
final total gene count, 42,611, not the output of a filter". The cited line does
present ~42,000 at 6 per cent, in the authors' own voice, as the subset of
approximately 700,000 transcribed locations that appear to be functional gene
loci, and 42,000/700,000 is 6 per cent on that same line. CAT-041 restates that
with attribution and is `ok`. What I did verify inside the document is that the
source is genuinely tangled here: 41,979 loci at 6.3 per cent appears as the
novel loci carrying at least one intron, out of 668,018 novel loci, and 42,611
appears as a total gene count in the paper's comparison table. Three nearby
numbers, three denominators. The hazard is for chapter prose, not for the
record.

**Partly misleading.** "CAT-328 gives 6 of 30 for novel-not-in-catalogue
validation; the existing CAT-028 gives 50 per cent. The gap is partly a criterion
difference rather than a different sample." Read against the records it is mostly
a different sample: CAT-328 cites PMC5848618, a mouse neural PacBio
transcriptome, while CAT-028 is human WTC11 in the consortium paper. CAT-328's
own `note:` says so explicitly. The digest in notes-ch09 drops the species
difference, which is the larger half of it. CAT-028 stands as `ok`.

**The ruling asked for.** "Seven records share a `(doc_id, lines)` anchor with a
sibling, and one shares an anchor with an existing record." For this block the
exact count is eight shared anchors; the table is below. My reading is that
SCHEMA's exception does not cover them, because every document involved is
full-text, but that in every case the quotes are non-overlapping and the findings
differ, which is what the rule actually cares about. It is a convention question
for the project, not a claim defect, and no record is marked down for it.

---

## Two block-level findings

**No record in CAT-001..CAT-053 declares a tier.** Only three records in the
block have a `note:` at all (CAT-038, CAT-039, CAT-049), and none states a tier.
The convention begins at CAT-101: from there to the end of the file, 274 lines
carry `tier:`, in the descriptive form brief 1 prescribes for an annotation
chapter ("tier: resource's own coverage statement, by its own staff", "tier:
method assessment against known ground truth"). This block is the oldest in the
file, dated 2026-11-21, and predates the convention. I have not marked 44 rows
`tier wrong`, because there is no tier to mismatch — but brief 2 asks the
question explicitly, and a later reviewer will read the absence as 44 failures
unless it is recorded.

Related and more consequential: the block carries almost no independence notes.
CAT-022 is the exception and is exemplary — it states in the claim itself that
APPRIS principal isoforms are an input to MANE Select curation, so the 97.2 per
cent is not an independent check. Nothing comparable exists for the eight
GENCODE-authored records (CAT-007 to CAT-012, CAT-051, CAT-052, all PMC11701607,
GENCODE describing GENCODE), for the five MANE records (CAT-015 to CAT-019, MANE
describing MANE), or for the shared authorship between the Perspective and both
the GENCODE and LRGASP record groups documented above.

**Shared anchors.** Eight `(doc_id, lines)` collisions involve this block:

| anchor | records |
|---|---|
| bio_ad940b766ccc L54 | CAT-002, CAT-003 |
| PMC11701607 L96 | CAT-008, CAT-009 |
| PMC11543605 L139 | CAT-027, CAT-028, CAT-324 |
| PMC13041807 L28 | CAT-032, CAT-273, CAT-274 |
| bio_68a8e7ff6c37 L31 | CAT-039, CAT-227 |
| PMC12675792 L21,L23 | CAT-043, CAT-268 |
| PMC12675792 L31 | CAT-044, CAT-270 |
| PMC11701607 L122 | CAT-051, CAT-052 |

Two further near-collisions: CAT-024 cites L54,L65 and CAT-025 cites L54 of
PMC11543605; CAT-035 cites L22,L24 and CAT-036 cites L22 of PMC11133395.

In every case I read both quotes and they are non-overlapping spans of what is a
single long paragraph line, stating different findings. The cause is structural:
in this corpus one `content.lines` label is a whole paragraph, so L54 of the
ENCODE4 preprint carries the transcript totals, the triplet-feature novelty
percentages and the external-support percentages in one addressable unit. SCHEMA
as written excuses this only for abstract-only records.

---

## What I read, for anyone re-checking

| doc_id | lines read | records |
|---|---|---|
| bio_ad940b766ccc | L36-L46, L53-L55, L61-L63 | CAT-001,002,003,005,006 |
| PMC11701607 | L82-L84, L93-L97, L99-L101, L118-L123 | CAT-007..012, 051, 052 |
| PMC5084464 | L8-L10, L22-L24, L28, L30, L31, L62-L64 | CAT-014, 053 |
| PMC9007741 | L5-L7, L15-L23, L43-L45 | CAT-015..019 |
| PMC9518666 | L7, L11, L13, L17, L19, L21, L23, L31, L34, L42, L47 | CAT-020 |
| PMC8728124 | L10-L12, L18-L20 | CAT-021, 022 |
| PMC9486585 | L49-L57 | CAT-023 |
| PMC11543605 | L53-L55, L64-L66, L73, L103, L109, L126-L128, L136, L138-L140, L145-L150 | CAT-024..030 |
| PMC13041807 | L17-L19, L22-L29 | CAT-031..033 |
| PMC11133395 | L21-L25 | CAT-035, 036 |
| bio_68a8e7ff6c37 | L22-L24, L30-L32 | CAT-038, 039 |
| 175536821 | L1, meta.json | CAT-038, CAT-039 cross-check |
| PMC6260756 | L28, L45, L125-L129 | CAT-041 |
| PMC10614308 | L35-L43 | CAT-042 |
| PMC12675792 | L20-L24, L30-L32 | CAT-043, 044 |
| PMC12047247 | L1-L6, L27-L33 | CAT-046, 047 |
| PMC8173071 | L4-L6 | CAT-049 |

Plus `meta.json` for all sixteen documents, for the metadata audit.

No corpus-wide negative result is relied on anywhere in this report. The one
search I ran was a positive retrieval (`grep --source abstracts` on the GTEx
title). The one read failure I report — PMC10337767 returning nothing — is
corroborated by 175536821's own `meta.json`, which lists that pmcid while
declaring `text_access: abstract_only`.
