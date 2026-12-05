# Reviewer F — claim records against sources, `research/09-catalogs.yml`, CAT-341 to CAT-390

Reviewer brief 2. Read-only pass; no `research/*.yml` file touched, no replacement claim
sentences drafted. Source findings are stated in my own words; where exact wording decides a
verdict, only the few words at issue are reproduced.

## Scope

The dispatch said 46 records. The file holds **49** ids in CAT-341 to CAT-390: every id except
**CAT-385**, which does not exist anywhere in `research/`. All 49 were reviewed. The block
spans lines 9221–10863 of `research/09-catalogs.yml`.

Three records outside the block had to be read because the "From agent E" section of
`research/reviews/notes-ch09.md` rests on them: **CAT-047**, **CAT-041**, **CAT-042**. They
are reported in the checklist (§5), not in the verdict table.

Every cited line of every record was opened with `paperclip cat --lines a-b` and read in full,
with surrounding lines where context mattered. Eighteen source documents. Four reference lists
and five `meta.json` files were read to settle authorship and metadata questions.

## 1. Verdict table

`†` marks a row whose **`note:` omits an authorship stake I confirmed from the source's own
reference list**. The claim sentence itself is sound in each case; the gap is in the record's
independence statement. Reported in §3, kept out of the verdict column so the table keeps
brief 2's vocabulary.

| id | verdict | source |
|---|---|---|
| CAT-341 | ok † | PMC7849408 L33, L71 |
| CAT-342 | ok † | PMC7849408 L27 |
| CAT-343 | ok | PMC7849408 L34, L57 |
| CAT-344 | ok | PMC7849408 L22 |
| CAT-345 | ok | PMC7849408 L50 |
| CAT-346 | ok | PMC5547501 L31, L61 |
| CAT-347 | ok | PMC8145802 L59, L60 |
| CAT-348 | ok | PMC8145802 L88 |
| CAT-349 | ok | PMC5435985 L62, L65 |
| CAT-350 | **qualifier lost** | PMC5435985 L68, L69, L71 |
| CAT-351 | ok | PMC8212471 L29 |
| CAT-352 | ok | PMC4536314 L26, L28, L49 |
| CAT-353 | ok | PMC4536314 L30, L43 |
| CAT-354 | ok | PMC4536314 L49 |
| CAT-355 | ok † | PMC8969366 L12, L31–L34, L85, L89, L96, L100 |
| CAT-356 | ok | PMC8969366 L96 |
| CAT-357 | **qualifier lost** | bio_b55d14c66e9f L43, L44 |
| CAT-358 | ok | PMC4339237 L21, L24, L27 |
| CAT-359 | ok | PMC4339237 L8, L37, L39 |
| CAT-360 | ok † | PMC8969366 L32–L34, L65, L66 |
| CAT-361 | ok † | PMC8969366 L68 |
| CAT-362 | ok | PMC4062061 L53, L54 |
| CAT-363 | ok | PMC4062061 L92 |
| CAT-364 | ok | PMC4062061 L117, L118 |
| CAT-365 | ok | PMC4502323 L41, L57 |
| CAT-366 | ok | PMC4502323 L49 |
| CAT-367 | ok | PMC4502323 L45, L46 |
| CAT-368 | ok | PMC4502323 L31, L33, L57 |
| CAT-369 | ok | 37046564 L1 (abstract-only) |
| CAT-370 | ok | PMC7335342 L27, L28 |
| CAT-371 | ok | PMC6260756 L73 |
| CAT-372 | ok | PMC6260756 L28 |
| CAT-373 | ok | PMC6260756 L38–L46 |
| CAT-374 | ok | PMC6260756 L84 |
| CAT-375 | ok | PMC6260756 L30, L31 |
| CAT-376 | ok | PMC6260756 L96, L97 |
| CAT-377 | ok | PMC6260756 L46, L74 (+ CAT-042) |
| CAT-378 | ok | PMC10614308 L43 |
| CAT-379 | ok | PMC10614308 L44, L45 |
| CAT-380 | ok | PMC10614308 L26–L30 |
| CAT-381 | ok | PMC10614308 L20, L143 |
| CAT-382 | ok | PMC11543605 L205, L206 |
| CAT-383 | ok | PMC11701607 L80 |
| CAT-384 | ok | PMC11701607 L125 |
| CAT-386 | **qualifier lost** (borderline) | PMC12047247 L30 |
| CAT-387 | ok | PMC12047247 L35, L36 |
| CAT-388 | ok † | PMC8145802 L34, L39, L66, L67 |
| CAT-389 | **scope too wide** | PMC5435985 L45, L51, L63, L68, L142 |
| CAT-390 | ok | PMC7849408 L48 |

**CAT-385: does not exist** — CAT-384 is followed directly by CAT-386. Nothing in `research/`
cites CAT-385, so this reads as a numbering gap rather than a lost record, but a chapter
sentence citing it would be citing nothing.

Four defects in 49 records. The quantitative records in this block are unusually accurate:
every digit in CAT-342, CAT-344, CAT-346, CAT-349, CAT-350, CAT-351, CAT-354, CAT-358,
CAT-359, CAT-361, CAT-362, CAT-363, CAT-364, CAT-365, CAT-369, CAT-371, CAT-372, CAT-373,
CAT-375, CAT-376, CAT-378, CAT-379 and CAT-380 was found on the cited lines with the stated
denominator, unit and cohort.

## 2. Detail blocks

```
CAT-350  qualifier lost
  claim says: "editing where transcripts start and end moved the result almost as far as
    changing annotation had"
  source says: that comparison holds for Pearson and fails for Spearman, and the claim names
    neither. Swapping Araport11 for AtRTD2 moved Pearson from 0.374 to 0.722 and Spearman
    from 0.565 to 0.804. Padding then moved Pearson from 0.722 to 0.937 and Spearman from
    0.804 to 0.864. So padding is about three-fifths of the annotation effect in Pearson and
    about a quarter of it in Spearman. The record's note works the Pearson arithmetic and
    does not say the Spearman arithmetic runs the other way, and the note is not citable.
    Everything else is exact: both padded coefficients on the same 127 events, trimming at
    0.824 Spearman against 0.421 Pearson, and a ten-fold shift in one CRY2 alternative-3'
    splice-site ratio relative to unpadded AtRTD2 and to Araport11.
  lines read: PMC5435985 L62, L65, L68, L69, L71
```

```
CAT-357  qualifier lost
  claim says: "Extending an annotation with transcripts discovered in the sample itself
    improved rather than degraded the quantification of the transcripts already in the
    reference, and the improvement grew as the discovery threshold was relaxed"
  source says: two different results, which the claim merges into one. For Bambu itself the
    line reports that discovery makes abundance estimates for already-annotated isoforms
    steadier: more consistent run to run on the same data, and more reproducible as the
    novel-discovery-rate threshold is raised. That is precision, not accuracy, and no ground
    truth enters it. The error-reduction result on the same line belongs to the other arm:
    when Bambu's extended annotations are handed to quantification-only tools, the error on
    annotated transcripts falls. So the second half of the claim is supported and the first
    half restates reproducibility as accuracy.
    Two qualifiers from the setup line are also absent. The evaluation used spike-in RNAs
    whose annotation had been made deliberately incomplete, so what is measured is recovery
    from omission rather than the effect of carrying models beyond the truth. The same line
    warns that more sensitive discovery admits more false-positive transcripts and that the
    threshold choice therefore matters.
    The direction of the threshold in the claim is right: a higher rate admits more novel
    models.
  lines read: bio_b55d14c66e9f L16, L23, L43, L44, L45
```

```
CAT-386  qualifier lost (borderline — reported because it is cheap to dismiss and
         expensive to miss)
  claim says: "comprehensive annotation of infrequently included exons and splice sites can
    reveal that such variants matter"
  source says: that such annotation *may highlight possible* functional significance for
    previously unannotated or under-annotated variants. The first half of the claim keeps the
    hedge faithfully, and the 100-base-pair definition of a deep intronic variant is exact.
    The second half converts a double hedge into a capability. The sentence that follows on
    the same line is conditional throughout. The record's note does say the mechanism is
    offered as a possibility, but that qualifier lives only in the note.
  lines read: PMC12047247 L30
```

```
CAT-389  scope too wide
  claim says: "Size is not what made the better annotation better in that plant benchmark,
    because the same authors' own earlier and smaller transcriptome scored higher than the
    new one"
  source says: that AtRTD2's correlations were unexpectedly lower than AtRTD1's, and it cites
    the earlier AtRTD publication at that point. No AtRTD1 correlation value appears anywhere
    in the text, and the figure that carries this benchmark has four panels — AtRTD2,
    Araport11, AtRTD2-trimmed, AtRTD2-padded — with no AtRTD1 panel. So the text does not
    establish that the AtRTD1 numbers came from these reads, this quantifier and these 127
    events; the only place a reader can obtain them is the 2015 AtRTD paper, which used
    different data and a different validated event set. "In that plant benchmark" therefore
    asserts a matched arm the source does not show. What the source does support is the
    weaker statement that these authors report their newer, larger transcriptome scoring
    below their earlier, smaller one, and attribute the shortfall to transcripts differing in
    5' and 3' untranslated-region length that their redundancy filters passed because the
    intron coordinates were unique. That diagnosis is explicitly their own reasoning, not a
    controlled test, which the record's note states correctly.
    Separately, the note's AtRTD1 size is off by one line: 33,673 is the number of AtRTD1
    transcripts that went *into* AtRTD2 (L45); AtRTD1's own total in the paper's own table is
    33,625 (L51). AtRTD2's 82,190 is right.
  lines read: PMC5435985 L45, L51, L63, L68, L142
```

## 3. Independence stakes confirmed from the sources, missing from the records

Each finding below was read out of the source paper's own reference list or acknowledgements,
not from memory. They belong here because the notes build an argument about which comparisons
are disinterested, and the records understate the problem in four places.

**CAT-341, CAT-342 † — the winning tool is two of the three authors' own.** PMC7849408's
reference list at L93 gives StringTie2's authors as Kovaka, Zimin, Pertea GM, Razaghi,
Salzberg and Pertea M. The paper's authors are Varabyou, Salzberg and Pertea. StringTie2 is
the tool that in CAT-342 had both the fewest false positives without noise and the smallest
increase with it, and in CAT-341's note is credited with the better failure mode. Neither
record's note says so. This is the record pair that **CHESS 3 cites as the justification for
its exclusion policy** (CAT-381), so the stake propagates into that argument.

**CAT-355, CAT-360, CAT-361 † — the aligner, the counter and the winning annotation all
belong to the authors.** PMC8969366's reference list at L110 and L111 gives featureCounts and
the Rsubread package as Liao, Smyth and Shi; the paper's authors are Chisanga, Liao and Shi.
CAT-355's note says the best-performing annotation ships inside the authors' own package
(confirmed: L85, L89, L96 and L100 all put RefSeq-Rsubread first, L96 saying so for almost
all comparisons, and L85 and L89 adding that Ensembl was worst in every comparison). It does
not say the Subread aligner and featureCounts are also theirs. CAT-360 and CAT-361 rest
entirely on featureCounts' assignment behaviour — unassigned for ambiguity, unassigned for no
exon overlap, share of fragments reaching pseudogenes — and their notes mention no stake at
all.

**CAT-388 † — the ground truth is the authors' own simulator, and so is the baseline
method.** The note says these authors wrote neither the annotation nor the quantifiers being
compared, which makes this the least interested comparison in the file. Literally true: the
annotation is Ensembl 75 GRCm38 and the six compared quantifiers are third-party. But L29 says
the data came from a modified version of the BEERS simulator and L94 that the generation
method follows an earlier paper of theirs; reference [15] at L132 is Grant, Farkas, Pizarro,
Lahens and others, and reference [3] at L120 is Norton, …, Lahens, Grant, Barash. Lahens and
Grant are authors of this paper. The seventh method, NRP, is the authors' own implementation
(L34). The truth against which every accuracy statement in CAT-347, CAT-348 and CAT-388 is
scored was therefore built by two of the authors. That invalidates nothing, but it is not the
clean no-stake comparison the notes make it.

**Where the records get this right**, verified: CAT-381's note (the policy's citation [13]
resolves at PMC10614308 L143 to Varabyou, Salzberg and Pertea 2021 — the CAT-341 source
exactly, this catalogue's first author plus its last two); CAT-365's note (Frankish is first
author of PMC4502323 and a co-author of PMC12047247, the review); CAT-349's and CAT-389's
notes (AtRTD2 is the authors' own); CAT-351's note (LIQA is the authors' own); CAT-352's note
(SUPPA is the authors' own and is the method that suffered most); CAT-346's note (Zhang and
Zhao shared with CAT-358 and CAT-359); CAT-357's note (Bambu is the authors' own).

**Where I checked for a stake and found none**, each against the paper's own reference list:

- CAT-346 — PMC5547501's eight quantifiers resolve at L115–L120 to Li and Dewey, Roberts and
  Pachter, Nariai and others, Patro, Mount and Kingsford, Patro, Duggal, Love, Irizarry and
  Kingsford, and Bray, Pimentel, Melsted and Pachter. None of them is Zhang, Zhang, Lin or
  Zhao. No stake in the tools, and GENCODE v25 is not theirs.
- CAT-358, CAT-359 — PMC4339237 used the third-party Omicsoft aligner (L98, reference [16] at
  L121 = Hu, Ge, Newman, Liu) and thanks Omicsoft for assistance (L102). No stake in any of
  the three annotations or in the aligner.
- CAT-362 to CAT-364 — PMC4062061's two tools resolve at L176 and L177 to Wang, Li and
  Hakonarson for ANNOVAR and McLaren and others for VEP; none is an author of this paper. No
  stake found in either tool, and none apparent in RefSeq or Ensembl, though the authorship of
  a consortium byline cannot be checked exhaustively from the paper.

## 4. Minor and mechanical observations on `ok` rows

- **CAT-346** — the source records a disagreement the record does not. L85 states that these
  authors reached different conclusions from Kanitz and colleagues, who had found no clear
  accuracy trend as isoform or exon number rose, and attributes the difference to the earlier
  study's simulator having drawn many short transcripts at random. So a third study sides
  against CAT-346, named by CAT-346's own source, and neither the claim nor the note carries
  it. The note's flag that the eXpress mean-absolute-relative-difference figure is truncated
  in the corpus is correct: L61 ends exactly there.
- **CAT-349** — the claim is sound, but its note inherits CAT-389's problem by saying L68
  "reports" that AtRTD2 scored below AtRTD1. L68 states the comparison and cites the earlier
  paper for it; no AtRTD1 figure is in this paper. See the CAT-389 block.
- **CAT-352** — "restored much of that method's accuracy" is the record's reading rather than
  the source's. L28 reports a significant increase for the affected method under each of two
  quantifiers, strongest in one of the two sample arms, and adds that two competing methods
  still outperformed it under Ensembl; the magnitudes are in that paper's Table 1, as the note
  says. Everything factual checks out, including the three different event counts across arms,
  which the claim itself discloses.
- **CAT-359** — the note's text is garbled, a sentence fragment having collided with the next
  one ("no external truth. There is no The source writes …"). The substance is sound and I
  confirmed the arithmetic independently. The source attaches 9.3 per cent to the preceding
  subset by its wording, but 2038 of 21,958 is 9.28 per cent while 9.3 per cent of the 28.1
  per cent subset would be about 574, and later on the same line the parallel UCSC comparison
  plainly reports its 50-per-cent-or-more figure as a share of the whole common set. The
  record's corrected reading is right. The internal inconsistency the note flags is real:
  21,958 at L8 and L39, 21,598 at L36 and L37.
- **CAT-358** — the note cites L97 for both the GTF source and the genome build. The GTF
  sentence is on L97; the build, which the paper spells GRCH37.3, is on **L98**.
- **CAT-377** — "about five per protein-coding gene" is not on L74. The claim attributes it in
  sentence to CAT-042, whose stored quote supports it (19,839 genes, 99,202 transcripts). A
  declared cross-reference rather than a smuggled number, but it is a figure living outside the
  record's own anchor. The discrepancy the note flags is real: L74 says 266,347 and Table 1 at
  L46 says 266,331.
- **CAT-388** — the claim names four of the five methods the source puts on that side. L67
  says all methods except the two that discard ambiguous reads, and L34 lists seven methods,
  so the naive read-proportioning baseline also improved; the claim's gloss "the methods that
  apportion ambiguous reads" describes it too. Understated rather than overstated, so not a
  defect, but a chapter sentence built on "the four apportioning methods" would be wrong about
  the count. The claim's other half is right and matters: for the two methods that discard
  ambiguous reads, removing unexpressed isoforms sharply *reduced* accuracy, so the direction
  of the surplus effect is method-dependent, not uniform.
- **CAT-383, CAT-384** — `source.year: 2025` against `pub_year: 2024` in
  `papers/PMC11701607/meta.json`, with bibkey `mudge2024gencode`. Crossref is authoritative per
  `SCHEMA.md` and `metadata_source: crossref` is set, so I read this as the 2025 database issue
  of a 2024-online paper rather than an error. Flagged only because a gate comparing bibkey
  year to source year would trip.
- **CAT-357 metadata** — correct as recorded. `papers/bio_b55d14c66e9f/meta.json` carries the
  preprint DOI while the record carries the journal DOI with `preprint: true`, which is what
  `SCHEMA.md` requires, and the pairing is listed in `research/ALLOCATION.md` line 205 as
  `chen2023context`.
- **Bibkeys and DOIs** — all 18 sources have exactly one bibkey, one doc_id and one DOI across
  every file in `research/`. No duplicate-bibkey gate failure.
- **Tiers** — all 49 use descriptive tiers, which brief 1 permits in an annotation and
  measurement chapter, and each matches what its source did. No tier errors. CAT-345, CAT-374,
  CAT-382 and CAT-390 are correctly tiered as practitioners' own statements of a limitation,
  CAT-353 as a null result, CAT-348 as a worked example rather than a distributional result.

## 5. The "From agent E" checklist in `research/reviews/notes-ch09.md`, claim by claim

The section heading asserts **THE CHAPTER'S CLOSING ARGUMENT IS WRONG IN ITS DIRECTION**. I
have not read the chapter (brief 2 forbids it), so I rule only on whether the sources support
each stated premise.

### 5.1 "CAT-047 overstates its own source" — **holds**

PMC12047247 L32, read in full, says that although a comprehensive annotation would help
transcript identification and gene-level quantification, it **"may instead hinder"**
isoform-level quantification by over-dispersing counts across structurally similar isoforms or
assigning reads to isoforms not expressed in the sample, and that a minimal representation
plus personal genome sequences **may** therefore give more accurate isoform-level results. The
sentence is hedged twice and **carries no citation**. The lines around it are citation-dense,
which makes the bare sentence conspicuous.

CAT-047's claim renders this as **"degrades"**, unhedged. That is the overstatement the notes
allege, and it is real. CAT-047 also frames the authors as arguing the one-right-annotation
goal is **"incoherent"**, where L29 says only that different users' needs may *appear*
incompatible; and L35–L36 show the paper resolving the question rather than leaving it open,
which is what CAT-387 records correctly.

CAT-047 is outside my block, so I report the defect without a verdict row.

### 5.2 "No measurement found in this pass varies catalogue size and shows an isoform-level cost" — **does not hold**

Two records in my block vary the catalogue with the data and the truth held fixed and report a
cost, and the notes cite both in the same paragraph:

- **CAT-351** varies only the catalogue. Reads were simulated from 66 per cent of GENCODE v37
  and quantified against the whole release, so the index carried 50 per cent more models than
  the truth, and LIQA's Spearman correlation came out 1 per cent lower. One per cent **is** a
  measured isoform-level cost of surplus. The notes assert no such measurement exists and then
  quote it two lines later.
- **CAT-388** varies only the annotation. Removing every unexpressed isoform marginally
  improved accuracy for the five apportioning methods, so carrying those models costs those
  methods accuracy at the isoform level. Same direction as the chapter's claim, same magnitude
  word as CAT-351's. The two methods that discard ambiguous reads moved the other way, which
  the record states.

A third record is close but not clean. **CAT-352** holds the reads, the quantifiers and the
RT-PCR truth fixed and swaps RefSeq for a nearly three-fold larger Ensembl, and every method
got worse, worst of all the transcript-quantification-based one. It is not a strictly matched
comparison — the RefSeq arm scored 60 validated events and the Ensembl arm the 91 common to
all approaches — and those authors attribute the loss to incomplete transcript structures
rather than to size, a reading CAT-353 supports. So it is a measurement in which the larger
catalogue produced worse event-level numbers, but not evidence about size.

**What the sources support** is the weaker and more useful statement: the isoform-level cost
of surplus has been measured and is small — about 1 per cent of correlation for one tool at
50 per cent surplus, and "marginal" for five quantifiers when unexpressed models come out.
"Small" and "not measured at all" are different claims and only the first is anchored. A
chapter rewritten on the notes' wording would assert an absence that records in this block
contradict.

### 5.3 "CAT-351 is the bound: 50 per cent surplus costs about 1 per cent, 50 per cent missing costs 10 per cent" — **holds, within the scope the note already states**

PMC8212471 L29 verified word for word: both arms, both Spearman, 5 million simulated reads,
GENCODE v37, surplus about 1 per cent and omission 10 per cent. The asymmetry is roughly ten
to one. The scope is one tool, LIQA, assessed by LIQA's own authors; the text gives no
over-annotation figure for any other method, though the supplementary figure it points to
covers several. The note says all of this. Any chapter sentence built on "ten times" rests on
a single self-assessed long-read simulation.

### 5.4 "CAT-388 and CAT-390 agree" — **half holds**

CAT-388 agrees, as above. **CAT-390 does not bear on the question.** PMC7849408 L48 is the
authors' caveat that some transcripts they classed as noise may turn out to be rarely
expressed functional isoforms, plus their argument that their abundance conclusions would
survive that. No annotation is varied and no cost is measured. CAT-390's own note says so:
no rate is given. The notes cite it for something it does not do.

### 5.5 "CAT-349, CAT-355 and CAT-357 find the larger or extended annotation more accurate" — **does not hold; CAT-355 is backwards**

- **CAT-349** holds, and it is the cleanest contrast in the block. Same reads, same
  quantifier, same 127 events, same RT-PCR truth: the larger AtRTD2 gave 0.722 Pearson and
  0.804 Spearman against Araport11's 0.374 and 0.565. The named mechanism is omission, with
  two worked loci.
- **CAT-355 is the reverse of what the notes say.** PMC8969366 L12 states the headline — the
  RefSeq models gave better quantification accuracy — against three independent truths, and
  L96 repeats it in the discussion while adding that the *older, smaller* RefSeq release beat
  the newer one in almost all comparisons. L85 and L89 add that Ensembl was worst in every
  comparison. The smaller annotation won twice over. The record's own claim says this plainly,
  so the notes contradict the record they cite, not merely the source.
- **CAT-357** holds only for the second half of its own claim; see its detail block. The
  extension runs back toward an annotation the experiment had deliberately made incomplete,
  and the Bambu arm measures reproducibility rather than accuracy.

So of the three records named, one supports the notes, one is the reverse, and one supports it
only with a qualifier the record itself loses. The clause "including one case where extending
an annotation with sample-supported models reduced quantification error" does hold: that is
CAT-357's other-tools arm.

### 5.6 The direction ruling

On the sources alone, **the notes' direction claim is not established, and neither is the
chapter's as the notes describe it.** What the block actually measures:

- The isoform-level cost of **surplus** has been measured twice and is small both times:
  1 per cent of Spearman at 50 per cent surplus for one tool (CAT-351), and "marginal" for
  five quantifiers when unexpressed models are removed (CAT-388). Two further measurements of
  surplus are real but not isoform-level accuracy: the largest of three annotations left 6.9
  per cent of reads multi-mapping against 1.4 and 1.8 per cent for the smaller two (CAT-358,
  a read-assignability measurement), and about 6 against under 1 per cent of fragments went to
  pseudogenes (CAT-361, gene-level assignment). Neither is small, and neither is an accuracy
  figure.
- The cost of **omission** is much larger in the one place both arms were run: 10 per cent
  against 1 per cent (CAT-351), and a dramatic loss for every apportioning method when the
  top-expressed isoform is removed (PMC8145802 L67, L69).
- The chapter's **gene-level** premise, that a maximal annotation helps gene-level read
  assignment, is contradicted by a gene-level benchmark against three ground truths (CAT-355)
  and by direct fragment counting (CAT-360). Both of those run against the chapter, not with
  it.
- Where the **mechanism** was tested, size was usually not the operative variable: transcript
  count did not predict the annotation effect and those authors concluded completeness was the
  determinant (CAT-353); sibling-isoform count mattered far less than length or exon count
  (CAT-347); end-coordinate editing alone moved a benchmark substantially (CAT-350); and the
  authors of the larger plant transcriptome traced its shortfall to untranslated-region end
  definition (CAT-389, with the scope caveat in its block). **The exception is CAT-346**,
  which found accuracy falling across bins of increasing isoform count within one annotation —
  and whose own source explains why it disagrees with a third study that found no such trend
  (§4). So the mechanism question is contested, two results to two, not settled.

The defensible shape of the evidence is therefore neither "surplus degrades isoform
quantification" nor "the cost of surplus has not been measured". Which models are present and
how their ends are defined dominates how many there are; the measured penalty for surplus is
small at the isoform level and larger in read assignability; the measured penalty for omission
is large; and the gene-level half of the chapter's premise is the part the records most
clearly contradict. I state the evidential shape only; drafting is not mine.

### 5.7 "A figure in the live chapter conflates two statistics" — **holds**

Both statistics exist in PMC6260756 and they are genuinely different:

- **L127** reports over 30 million distinct transcripts at approximately 700,000 genomic
  locations, of which only about 42,000, or 6 per cent, appear to be functional gene loci.
  That is the authors' own summary over all transcribed locations, and it rounds the
  catalogue's final total gene count, which Table 1 gives at L45 as **42,611** against
  RefSeq's 36,082 (CAT-373). It is not the output of any single filter.
- **L28** reports that of 5,081,171 novel transcripts at 668,018 novel loci, only 139,289
  (2.7 per cent) at 41,979 loci (6.3 per cent) carried even one intron (CAT-372). Denominator:
  novel loci only, meaning loci overlapping nothing in RefSeq or GENCODE.

41,979 against 42,611 and 6.3 per cent against 6 per cent, on unrelated denominators. The
filter stack itself is CAT-371 (L73), verified in full against the source. CAT-372's and
CAT-373's notes both already warn against the conflation and both correctly say the source
never asserts the identity. The warning stands.

### 5.8 "The exclusion policy's justification does not measure what it is cited for" — **holds, on both counts**

- **The citation.** PMC10614308 L20 says that the authors have described elsewhere how these
  non-functional transcripts are likely to confuse analysis software and produce misleading
  results, citing reference [13]. Reference [13] at L143 is Varabyou, Salzberg and Pertea,
  *Genome Research* 2021, doi 10.1101/gr.266213.120 — the CAT-341 to CAT-345 source exactly.
  CHESS 3's author list begins with Varabyou and ends with Salzberg and Pertea. The policy and
  its evidence are one laboratory, as the note says.
- **The mismatch.** PMC7849408 L71 states that the annotation used throughout was a fixed
  CHESS 2.2 catalogue tailored for transcriptome assembly, on the primary chromosomes of
  GRCh38.12. What varied was whether noisy transcription was present **in the simulated
  reads**. So that experiment measures what unannotated transcription in a sample does to
  quantification against a catalogue that lacks it. It does not measure what excluding models
  from a catalogue buys. If anything it points the other way, since the damage described at
  L33 and L42 comes from reads that have nowhere correct to go.

Anyone writing that a catalogue excludes transcripts because they were shown to mislead
software has to carry both facts. CAT-381's note already does.

### 5.9 "Two sources the chapter reads as agreeing actually overlap" — **holds**

CAT-365 to CAT-368 are PMC4502323, first author Frankish, with Mudge, Guigo and Harrow —
GENCODE assessing GENCODE against RefSeq and concluding its comprehensive set captures more
(L31, L33, L49). Frankish is also the middle author of PMC12047247, the review behind CAT-047
and CAT-387. Both author lists are in the records themselves, so this is verifiable without
the corpus. CAT-365's note states it.

The stronger sentence, **"CAT-388 is the only comparison written by authors with no stake in
either the annotation or the quantifiers"**, **does not hold**:

- CAT-388's own authors wrote the simulator that defines its ground truth and the baseline
  method (§3).
- CAT-346 scores eight third-party quantifiers against GENCODE v25 and wrote none of them
  (reference-list verified).
- CAT-358 and CAT-359 compare three third-party annotations with a third-party aligner they
  thank an outside company for (reference-list verified).
- CAT-362 to CAT-364 compare two annotations and two annotation tools, none of which is
  theirs (reference-list verified).

And the stake count is higher than the notes' "four": AtRTD2 (CAT-349, CAT-350, CAT-389), LIQA
(CAT-351), SUPPA (CAT-352 to CAT-354), Rsubread plus featureCounts plus the Subread aligner
(CAT-355, CAT-360, CAT-361), Bambu (CAT-357), GENCODE (CAT-365 to CAT-368), CHESS (CAT-371 to
CAT-381) and StringTie2 (CAT-341, CAT-342) — eight, including the one the exclusion policy
rests on.

### 5.10 "CAT-362 against CAT-367 is a real dispute … and the two are not complements" — **holds**

- The disagreement is on the record, named, in the later paper's own words. L45 cites the
  earlier study's 44 per cent agreement among loss-of-function calls, puts its own conflicting
  fraction at approximately 30 per cent, and offers two reasons for the gap: a different
  annotation tool, and both genesets having changed substantially since the releases the
  earlier study used. So a real difference with the later authors' own two-part
  reconciliation — a discrepancy one side explains, not an unresolved fight, which is how
  CAT-367 records it.
- **Not complements, confirmed from the figure legend.** L46 defines that figure's
  non-concordance as variants annotated in only one dataset *or* annotated differently between
  datasets. The 30 per cent therefore pools set-unique with discordant calls, while the 44 per
  cent is an agreement rate among variants both sets annotate (PMC4062061 L53, L54). Taking
  one from a hundred and comparing it with the other is meaningless. CAT-367's note says
  exactly this and the note is right.
- The class dependence the note flags is also on L45: coding variants above 90 per cent
  concordant in all conditions, non-coding and untranslated-region variants up to 56 per cent
  discordant.

### 5.11 "The clinical cost is now measured" — **holds**

CAT-362 (44 per cent loss-of-function agreement across 80 million variants, 85 per cent
overall, 83 per cent of the 590,893 either set called exonic), CAT-364 as the tool-swap
control (86.5 per cent exact of 637,841, 65 per cent for loss-of-function, and the table
caption at L117 confirms Ensembl transcripts throughout) and CAT-370 as the case (the
alternative transcript added to RefSeq in April 2016, absent from the commercial laboratory's
pipeline, with the matching Ensembl transcript absent from the research build) all verify
against their lines. The asymmetry in CAT-363 — the larger set gaining over 2,000 frameshift
indels and over 1,000 stop-gain or stop-loss calls, with 208,677 transcripts against 105,258 —
is on L92 with every figure present.

### 5.12 "Does isoform count drive quantification error: CAT-346 yes, CAT-347 no" — **holds, and the 'no' side is stronger than the notes say**

- The contradiction is real and both records are accurate against their lines.
- "The two author sets share nobody" — confirmed from the two author lists.
- "CAT-346's own source explains why it disagrees with a third study" — confirmed at L85, the
  third study being Kanitz and colleagues 2015, who found no clear trend; the explanation
  offered is that their simulator drew many short transcripts at random. That third result
  sides with CAT-347 and no record in the block carries it.
- "CAT-353 and CAT-389 side with CAT-347" — CAT-353 holds outright: L43 ends by concluding
  that completeness of transcript structures rather than the number of transcripts per gene is
  the determinant, and the effect did not scale with transcript count on 9,301 and 9,287
  events. CAT-389 points the same way but carries the scope problem in its block, so it is
  supporting rather than load-bearing.

### 5.13 "Two clean negatives" — **cannot confirm, and one is narrower than stated**

These are negative search results from the research pass. I did not re-run them: a corpus grep
returning nothing is not a clean negative (brief 1), and re-running would spend the shared rate
limit without settling anything. What I can say:

- "No curation cost in money or person-years. CAT-382 to CAT-384 are the whole of what exists"
  — all three verified and correctly described. CAT-382 (50 human and 50 mouse loci, a ceiling
  the source attributes to the speed of fully manual review), CAT-383 (one flow cell against
  the 2009 INSDC human holdings, which GENCODE cites to a reference rather than measuring) and
  CAT-384 (manual annotation of further genomes neither practical nor necessary, with
  computational projection broadly effective except in segmental duplications,
  copy-number-variable regions and non-reference sequence). CAT-382's note states outright
  that no person-year or cost-per-locus figure was found.
- "No quantitative projection of transcripts per protein-coding gene" — unverified. Note that
  CAT-377 does carry a measured 13.1 isoforms per protein-coding gene for the first CHESS
  release (L74, denominator 20,352 from Table 1), which is a count rather than a projection,
  so a chapter sentence of the form "no number exists" needs scoping against it.

### 5.14 "28 claims carrying a release or a denominator from an uncited line" — **consistent with what I found**

I did not re-run that check. Within my block I found one instance of the pattern, CAT-377's
"about five per protein-coding gene", and it is attributed in sentence to CAT-042 rather than
smuggled in. Several records carry releases that **are** on the cited lines: CAT-362's RefSeq
57 and Ensembl 69 from L92, CAT-365's GENCODE v21 and Annotation Release 106 from L57,
CAT-355's three annotation releases from L31 to L34. So the pattern does not look widespread
here, but promoting the check into the gates is sound on this block's evidence. Note that
CAT-389's note shows the adjacent failure mode: a number taken from a line the record does not
cite and, in that case, taken from the wrong line.

## 6. What was read

Every line listed below was read with `paperclip cat --lines a-b`, which returns whole lines.
Lines reached first through `paperclip grep` were re-read with `cat` wherever a verdict or a
figure depended on them — PMC8969366 L65, L66, L68, L85, L89, L96 and L100, and PMC5547501 L85
— because `grep` output in this session was piped through `cut` for width and a paragraph-long
line truncates silently. The reference-list and `meta.json` lines in the table are the
exception: those were read through `grep` only, and each is a single short record whose end is
visible in the output.

| document | lines read |
|---|---|
| PMC7849408 (Varabyou 2021 noise) | L20–L23, L26–L28, L32–L35, L41–L43, L47–L50, L57, L66–L67, L70–L71; L93 (refs, grep) |
| PMC5547501 (Zhang 2017 isoform tools) | L30–L32, L43, L60–L62, L85; L112, L115–L120 (refs, grep) |
| PMC8145802 (Sarantopoulou 2021) | L58–L60, L64–L69, L87–L89, L112; L29, L33–L34, L39, L42–L43, L46–L47, L94, L96 (grep); L120, L128, L132 (refs, grep) |
| PMC5435985 (AtRTD2) | L45, L62, L65, L68–L69, L71; L19, L24–L25, L40, L42, L51, L56, L63 (grep); L142, L153 (refs, grep) |
| PMC8212471 (LIQA) | L28–L30 |
| PMC4536314 (SUPPA) | L26–L28, L30, L43, L49 |
| PMC8969366 (Chisanga 2022) | L12, L31–L34, L65–L66, L68, L85, L89, L96, L100; L35–L63, L70–L84, L88, L95, L97–L99 (grep, width-truncated, not relied on); L108–L114 (refs, grep) |
| bio_b55d14c66e9f (Bambu preprint) | L43–L45; L16, L23 (grep); meta.json |
| PMC4339237 (Zhao 2015) | L8, L21, L24, L27, L36–L37, L39, L97–L98; L17, L23, L33, L93, L99, L101–L102 (grep); L121 (refs, grep); meta.json |
| PMC4062061 (McCarthy 2014) | L53–L54, L92, L116–L118; L176–L177 (refs, grep) |
| PMC4502323 (Frankish 2015) | L28, L31, L33, L41, L45–L46, L49, L57 |
| 37046564 (Bodian 2019, abstract-only) | L1; meta.json |
| PMC7335342 (Schoch 2020) | L27–L28 |
| PMC6260756 (CHESS 1) | L28, L30–L31, L38–L47, L73–L74, L84, L96–L97, L127 |
| PMC10614308 (CHESS 3) | L20, L26–L30, L43–L45; L143 (refs, grep) |
| PMC11543605 (LRGASP) | L205–L206 |
| PMC11701607 (GENCODE 2025) | L80, L125; meta.json |
| PMC12047247 (Monzó 2025) | L28–L37; meta.json |

No `search` call was made, so the shared rate limit was untouched. No `paperclip cat` output
was piped through `cut`. One grep negative was scoped rather than trusted: a within-document
grep for "GRCh37" in PMC4339237 returned nothing because the paper spells it "GRCH37.3", and
the build was then found by reading L98 directly.
