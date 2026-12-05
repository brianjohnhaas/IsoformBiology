# Review E — claim records against their sources

Block: `research/09-catalogs.yml`, CAT-281 to CAT-337 (57 records, ids consecutive).
Reviewer brief 2. Read-only on the repository; no record was edited and no
replacement sentence is offered anywhere below.

Eleven documents carry the block. All were pulled once with
`paperclip cat /papers/<id>/content.lines --full` and then read locally by
label, so every cited line was opened and read whole, with neighbours. In all
eleven the first label is `L1`, so label equals position, and the highest label
cited from each document is inside its range.

| doc_id | records | what it is |
|---|---|---|
| PMC11543605 | 24 | LRGASP consortium benchmark, Nat Methods 2024 |
| PMC5848618 | 8 | SQANTI, Genome Research 2018 |
| PMC12047274 | 6 | manatee evidence-driven annotation, Genome Research 2025 |
| PMC11087464 | 5 | isoform-detection assessment, Nat Commun 2024 |
| PMC11093726 | 3 | SQANTI3, Nat Methods 2024 |
| bio_5ad22e916d23 | 3 | in-silico-mixture benchmark, bioRxiv |
| bio_b55d14c66e9f | 2 | bambu / novel discovery rate, bioRxiv |
| PMC13040695 | 2 | Kinnex benchmark, Genome Biology 2026 |
| PMC11978509 | 2 | SG-NEx nanopore benchmark, Nat Methods 2025 |
| bio_ca3891427093 | 1 | sequins evaluation, bioRxiv |
| 56025145 | 1 | sequins design, abstract-only |

**What I read as a full line and what I did not.** Every *cited* line in all 57
records was read in full. Uncited lines I went to in order to place a stray fact
were read in full where a verdict rests on them: PMC11543605 L58, L101, L103,
L105, L113, L128, L205, L213–L215, L219, L221, L225, L226, L235, L236;
PMC5848618 L35, L55–L57; PMC12047274 L9, L42, L75; PMC11087464 L37, L38, L42,
L43, L58; PMC11978509 L44, L59, L116; bio_5ad22e916d23 L43, L51, L52. A handful
of corroborating lines were seen only as 100–400 character grep excerpts and
nothing below depends on more of them than the excerpt showed: PMC11543605 L102,
L146, L169, L228; PMC11978509 L95; bio_5ad22e916d23 L13, L25, L47, L48, L55;
PMC12047274 L47–L49, L51, L101, L103, L105 beyond their cited text.

**Two verdict words that need a gloss.** Brief 2 fixes the vocabulary.
`number wrong` here covers two different defects, and the table's third column
says which: a figure that is *correct in the document but absent from the cited
lines* (brief 2's question 2 makes that a defect and there is no other bucket),
and a figure that contradicts another figure in the same claim. Nobody should
read any `number wrong` row as "this number is false" without reading its block.

**Source metadata.** All seven PMC records' `doi`, `journal` and `year` were
compared with each document's `meta.json` and all seven match exactly. The
abstract-only record's title, DOI and year match too. The three bioRxiv records
are discussed under sub-threshold observations.

---

## Verdict table

| id | verdict | defect in one phrase |
|---|---|---|
| CAT-281 | ok | |
| CAT-282 | ok | |
| CAT-283 | ok | |
| CAT-284 | ok | |
| CAT-285 | ok | |
| CAT-286 | ok | |
| CAT-287 | ok | |
| CAT-288 | ok | |
| CAT-289 | ok | |
| CAT-290 | ok | |
| CAT-291 | ok | |
| CAT-292 | ok | |
| CAT-293 | ok | |
| CAT-294 | ok | |
| CAT-295 | ok | |
| CAT-296 | ok | |
| CAT-297 | ok | |
| CAT-298 | ok | |
| CAT-299 | number wrong | two true figures sit on uncited lines |
| CAT-300 | scope too wide | "published" contradicted by the paper's own cohort sentence |
| CAT-301 | number wrong | the count comparison covered eleven methods, not twelve |
| CAT-302 | ok | |
| CAT-303 | ok | |
| CAT-304 | ok | |
| CAT-305 | ok | |
| CAT-306 | ok | |
| CAT-307 | ok | |
| CAT-308 | ok | |
| CAT-309 | number wrong | the starting transcript count sits on an uncited line |
| CAT-310 | qualifier lost | a disclaimer attributed to authors who say the opposite on the same line |
| CAT-311 | ok | |
| CAT-312 | tier wrong | no reference set exists in the measurement |
| CAT-313 | ok | |
| CAT-314 | ok | |
| CAT-315 | ok | |
| CAT-316 | ok | |
| CAT-317 | ok | |
| CAT-318 | ok | |
| CAT-319 | ok | |
| CAT-320 | ok | |
| CAT-321 | ok | |
| CAT-322 | ok | |
| CAT-323 | ok | |
| CAT-324 | tier wrong | a correlation with abundance, scored against nothing |
| CAT-325 | ok | |
| CAT-326 | ok | |
| CAT-327 | ok | |
| CAT-328 | ok | |
| CAT-329 | scope too wide | a result about expression estimates stated as major-isoform agreement |
| CAT-330 | ok | |
| CAT-331 | ok | |
| CAT-332 | number wrong | 470 cannot be 57.2 per cent of the 1,433 in the same sentence |
| CAT-333 | ok | |
| CAT-334 | ok | |
| CAT-335 | ok | |
| CAT-336 | ok | |
| CAT-337 | scope too wide | "and filtered" is not supported anywhere |

47 ok, 10 not ok. No record was unreadable; there is no `cannot check` row.

---

## Detail blocks

```
CAT-337  scope too wide
  claim says: "The software that classified and filtered every transcript model in
    the consortium benchmark was written by a group overlapping that benchmark's own
    authorship"
  source says: The cited line is the tool paper's author list and nothing else; it
    says nothing about what the software did inside the consortium exercise. In the
    consortium paper the classification half is supportable — that tool's
    structural categories are what the evaluation used, in the reference-guided
    challenge and in the reference-free one — but the filtering half is not. The
    word "filter" occurs three times in that paper's whole text as the corpus holds
    it: in a closing recommendation that future annotators impose a
    transcript-level filter, in a sentence about browser display, and in an indel
    cut-off applied to the intron-chain comparison. Nowhere does the paper say that
    tool's filter module was run on submissions. Supplementary material was not
    read, so the negative is scoped to the main text. The second half of the claim,
    that two of those authors appear again on the follow-up study, is right.
  lines read: PMC11093726 L3; PMC11543605 L3, L58, L101, L104, L128, and L146,
    L169, L228 as excerpts; PMC12047274 L3

  Secondary, same record: the overlap is five authors, not the four named. An
  exact full-name intersection of the two author lines returns Pardo-Palacios,
  Kondratova, Mestre-Tomás, Tianyuan Liu and Conesa. The claim says "includes",
  so it is not false, but every note in this block that puts a number on this
  particular overlap undercounts it.
```

```
CAT-329  scope too wide
  claim says: "...giving more than 28,000 major isoforms in all that are specific
    either to the short reads or to the long reads; agreement was closest for genes
    with few annotated isoforms and fell as the number of annotated alternatives
    rose."
  source says: The first part is exact on the cited line, including the 13,481 and
    7,389 per-cell-line means, their standard deviations, and the figure of more
    than 28,000 platform-specific major isoforms in total. The clause after the
    semicolon is not on that line. It is on the next line, and there it is about a
    different quantity: how closely the two technologies' *transcript expression
    estimates* track each other, which is close for genes with few annotated
    alternatives and more variable for genes with many. Attached to a sentence
    about which transcript each technology names as the major one, it reads as
    though major-isoform concordance had been measured against annotated-isoform
    count, which neither line reports. The cohort, seven human cell lines, is also
    right but off-anchor: it is in a figure caption, not on the cited line.
  lines read: PMC11978509 L58, L59, L44, L116, and L95 as an excerpt
```

```
CAT-300  scope too wide
  claim says: "On the twenty-five published experimental datasets in that
    benchmark, covering human, mouse, Drosophila and Caenorhabditis elegans on
    nanopore and PacBio platforms..."
  source says: The cited line carries the three things the record leans on: the
    authors' statement that the experimental ground truth is not known, the
    side-by-side comparison of method outputs against each species' most widely
    used annotation, and the exclusion of mono-exonic transcripts for want of
    splice junctions. The cohort sentence is on an earlier, uncited line, and that
    line says the twenty-five datasets came from previous publications *and* from
    datasets the authors generated themselves. So "published" is not supported. The
    paper is itself inconsistent here: a figure caption describes the experimental
    datasets as publicly available and gives the in-house stem-cell libraries a
    separate role. Either way a record should not assert the provenance of all
    twenty-five. The count and the four species are also off-anchor.
  lines read: PMC11087464 L60, L58, L37
```

```
CAT-332  number wrong
  claim says: "...gave the same most-expressed transcript for 3,976 genes and a
    different one for 1,433... For 470 of the discrepant genes, 57.2 per cent, the
    transcript favoured by the sample-specific catalogue was a full splice match of
    a manually curated RefSeq transcript..."
  source says: Every figure is on the cited line, the 57.2 per cent included: the
    paper presents 470 genes as the majority of the discrepant ones and prints
    "57.2%, n = 470 genes". But its own two numbers do not agree. 470 out of the
    1,433 discrepant genes is 32.8 per cent; 57.2 per cent implies a denominator
    near 822, and no such figure appears anywhere in that paper's text (the only
    occurrence of 821 or 822 in the whole document is a page range in a reference).
    470 of the 996 is 47.2 per cent, so that is not the missing denominator either.
    The record reproduces both figures inside one sentence, where they contradict
    each other, and the note does not flag it. Nothing else in the record is wrong:
    the 3,976, 1,433 and 996 counts, the curation-status asymmetry, and the
    significantly worse minimum splice-junction and minimum mean exon coverage of
    the transcript favoured by the full annotation are all on the line as stated.
  lines read: PMC5848618 L72
```

```
CAT-309  number wrong
  claim says: "applied to a 16,104-transcript mouse neural PacBio transcriptome"
  source says: 16,104 is the right size for that transcriptome, but it is on
    neither cited line. It is on L35, which the record does not cite: there the
    genome-corrected PacBio transcriptome is given as 16,104 transcripts from
    7,704 genes. Everything the record does anchor is exact — 4,134 novel
    transcripts removed, of which 2,462 novel-not-in-catalog and 1,281
    novel-in-catalog, then 9,626 (80.4 per cent) in known categories and 2,344
    (19.6 per cent) novel, with the novel-not-in-catalog share falling from 14 to 2
    per cent and full splice matches rising from 49 to 66 per cent on L57, and the
    11,970 curated total on L72. The note walks through the other figures line by
    line and says nothing about where 16,104 came from, so the gap is easy to miss.
  lines read: PMC5848618 L57, L72, L35
```

```
CAT-301  number wrong
  claim says: "the twelve scored methods disagreed by two orders of magnitude in
    how many isoforms they reported"
  source says: Twelve is the number of methods scored for precision and
    sensitivity, and that is on the first cited line, with one further tool
    excluded for computational cost. But the isoform-count comparison the claim
    attaches it to is on the second cited line, and that line opens by excluding
    one of the twelve from the analysis, because its output carries no strand
    information and so cannot be classified. The count spread therefore covers
    eleven methods. The spread itself is right as reported: one unguided method in
    the thousands, the rest in tens or hundreds, and a named tool lowest of all.
    "Two orders of magnitude" is the record's own arithmetic over the paper's
    "several thousand" against "tens or hundreds", which is fair.
  lines read: PMC11087464 L54, L56
```

```
CAT-299  number wrong
  claim says: "with the simulations generated on the Caenorhabditis elegans genome
    under six platform error models"
  source says: Both facts are true of the paper and neither is on the cited line.
    The cited line gives the simulator and the five properties it lets a user
    vary — read depth, a transcriptome complexity index standing for isoforms per
    gene, read completeness, error rate, reference annotation completeness — and
    says it covers Nanopore and PacBio platforms, which is all the record's first
    clause needs. The nematode reference genome is stated two lines later, and the
    six error models, named individually and spanning two Nanopore chemistries and
    four PacBio read types, with three replicates under five scenarios, further on.
  lines read: PMC11087464 L36, L37, L38, L42, L43
```

```
CAT-310  qualifier lost
  claim says: "with the authors calling these a best guess at true and artefactual
    transcripts rather than a truth set"
  source says: The authors do call the two sets a best guess, in those words, and
    the counts are exact: 7,774 full splice matches as the positive set and 1,110
    novel-not-in-catalog transcripts carrying at least one non-canonical junction
    as the negative set, with the structural information that defines them withheld
    from the classifier. But further down the same line those same sets are called
    the authors' ground truth set of positive and negative transcripts. The
    disclaimer in the claim's final clause is the record's reading, not the
    paper's, and the paper says both things on one line. For a chapter arguing that
    a filter was calibrated against the annotation it was meant to extend, the
    difference matters: the authors hedged the construction and then relied on it.
  lines read: PMC5848618 L55
```

```
CAT-312  tier wrong
  claim says: note reads "tier: method assessment against known ground truth"
  source says: No reference set is involved on the cited line. What the authors do
    there is cross-tabulate junction classes against short-read coverage — a few
    known and novel-in-catalog junctions lack coverage while most novel
    non-canonical ones have it — and report sixteen transcripts whose junctions are
    all canonical and which still failed to amplify. That is a comparison of
    candidate filtering rules against orthogonal evidence, with no set of
    transcripts known in advance to be real or artefactual. The file already uses a
    fitting descriptive string elsewhere in this block for a measurement of exactly
    this shape, so the form is available. The claim itself is exact: 543 of 597,
    148 of 67,610, 20 of 437 and the sixteen canonical-junction failures are all on
    the line, and the direction is right — the non-canonical junctions mostly *did*
    have short-read support, which is the point.
  lines read: PMC5848618 L54
```

```
CAT-324  tier wrong
  claim says: note reads "tier: method assessment against known ground truth"
  source says: The measurement on the cited line is a correlation between a
    transcript's abundance and whether a PCR assay returned it, inside the very
    scenario the same consortium calls one where the ground truth is not entirely
    known and exhaustive validation is impossible (PMC11543605 L156, the line
    CAT-286 cites). Nothing is scored against a known truth here; the finding is
    that one property of a transcript predicts the outcome of an assay. The claim
    is otherwise right, including that the dependence holds in both groups it
    names: the cited line reports the correlation for the reproducibility groups and
    says it was found for the annotation-based validation set as well.
  lines read: PMC11543605 L139, L138, L156
```

---

## Sub-threshold observations

Reported because a false positive costs a minute and a missed overstatement does
not. None of these is a verdict.

- **CAT-324 scope, separately from the tier.** "both of its human comparison
  groups" reads as though there were two. The consortium prioritised three:
  annotated against novel; consistently against rarely detected; preferentially
  detected on one platform. The claim names the two it means, so it is not wrong,
  but the third exists and CAT-325 is about it.
- **CAT-302, two tools or three.** The claim calls the pair "the two
  best-performing guided methods". The line that ranks them names three guided
  methods as top performers. And the pair the claim describes as "the pair with
  the most notable concordance" is, on the line, one tool in both of its modes
  plus a second tool — three outputs, not two tools.
- **CAT-302 also loses one hedge.** The paper reaches the different-true-positives
  finding by reviewing the data in a genome browser and writes that it "appears"
  the two tools return different true positives. The claim says the authors
  "report that" they do. The claim's second half keeps the paper's own "likely"
  and its doubt about the concordant pair, so the hedging is only partly thinned —
  but this is the record the chapter will lean on hardest.
- **CAT-303 strengthens one verb.** The cited line says every method performed
  better as annotation completeness rose, and points at two figure panels. The
  claim says they improved in both precision and sensitivity. The two panels are
  precision and sensitivity, so the reading is reasonable, but the line does not
  say both, and it singles out one tool whose precision was the most sensitive to
  reference quality. The seven methods are the ones the line lists after
  "including", so "all seven" counts the named ones. The 40 per cent crossover,
  with one tool highest in sensitivity above it and another highest below it in
  nanopore data, is exact.
- **CAT-322, one gap criterion.** The line's validation rule is a gapless
  alignment, with "<2 bp" in parentheses, at high identity. The claim renders this
  as no indel difference larger than two bases. Everything else is exact: 178
  target regions from three prioritised comparison groups, 120 to 4,406 bp, median
  488, interquartile range 305 to 795, and at least 60 per cent of targets giving
  a single band of the expected size.
- **CAT-326, primers against primer pairs.** The line gives 22 primers amplifying
  26 transcript predictions; the claim says 22 primer pairs. Everything else is
  exact: seven immune-pathway genes hand-picked from a browser track, 78 to
  2,633 bp, all isoforms validated at the five genes with few, about half the
  targets at the two with many.
- **CAT-315's "protein match".** The cited line gives the rule as at least one
  BLAST hit with query coverage above 85 per cent, without saying what was
  searched. That the search was of predicted protein sequence against manually
  reviewed mammalian UniProt entries is on an uncited methods line. The substance
  is right.
- **CAT-298's independence argument is partly off-anchor.** Every element is true
  in the document — including the note's point that two of its authors are also
  consortium authors, which an exact author-name intersection confirms as Du and
  Ritchie — but the cited lines carry only the author list, the five/five/six tool
  counts, the competing-interests sentence and four references. That the two
  estimator packages are two of the five differential-expression tools and two of
  the five differential-usage tools is on two uncited lines, and the statement
  naming them among the best of the five is in the abstract. For a record whose
  whole point is non-independence, the anchor should reach the sentences that carry
  the argument.
- **Tier strings I considered and left alone, and why.** The line I drew is
  whether anything was known before the measurement. CAT-312 compares filtering
  rules against each other with no reference set, and CAT-324 correlates abundance
  with an assay outcome; both are flagged. Left alone: CAT-311, where the authors
  themselves call their label set a ground truth set and report the area under the
  curve on a held-out fifth of it and on the PCR outcomes; CAT-323 and CAT-328,
  where PCR outcomes function as the standard against which models are scored and
  CAT-323's design includes nine models whose curation verdict was known in
  advance; and CAT-314, where a fixed external set of 11,366 conserved genes is
  the denominator throughout. A later reviewer may reasonably draw the line
  somewhere else, in which case CAT-323 and CAT-328 move first.
- **CAT-296/297/298 keep the preprint DOI.** `source.journal` is bioRxiv, the DOI
  is the bioRxiv DOI, and `preprint: true` is set, while CAT-296's note states
  that a 2023 journal version exists at a named DOI the corpus does not hold.
  `research/ALLOCATION.md` permits exactly this — confirm every number against the
  published text or cite the preprint — so it is a choice, not a defect, and the
  three records are internally consistent. Two bookkeeping points: the journal DOI
  in that note could not be confirmed from the corpus and should not be taken on
  trust, and neither `dong2022benchmarking` nor `mehrotra2020sequins` appears in
  either of ALLOCATION.md's preprint inventories.

---

## Note-level defects

`note:` is not citable, but this project's standing rule is that a load-bearing
note decides what a claim may say, so these matter.

- **CAT-283 and CAT-317 undercount an author overlap.** Both say the classification
  tool was built by a group including "three" of the consortium paper's authors.
  An exact full-name intersection of the two author lines returns five:
  Pardo-Palacios, Kondratova, Mestre-Tomás, Tianyuan Liu and Conesa.
  (PMC11093726 L3, PMC11543605 L3.)
- **CAT-319's note undercounts too.** It says three of that tool paper's authors
  are consortium authors. At least four are: Ying Chen, Yuk Kei Wan and
  Jonathan Göke match exactly, and Andre Sim matches the consortium's Andre D. Sim.
  A fifth, Joseph Jing Xian Lee, may be the consortium's Joseph Lee; I could not
  settle that from the author lines alone. (bio_b55d14c66e9f L2, PMC11543605 L3.)
- **CAT-288's note: six protocol-platform combinations, not seven.** The
  quantification design is seven tools across six protocol-platform combinations,
  yielding 143 submitted datasets. (PMC11543605 L113.)
- **CAT-318's note mis-describes the F-score result.** It says the paper reports
  its own tool as best by F-score at every stage. The line says the F-score rose
  after every step of that tool's own curation pipeline and was highest with the
  machine-learning filter. No competing tool is in that comparison, so there is no
  "best" to report. (PMC11093726 L30.)
- **CAT-332's note overstates the experimental confirmation.** It says three named
  genes were confirmed by transcript-discriminating PCR. The line reports RT-PCR
  confirmation for the first gene only; for the other two it reports similar
  disagreement patterns and similar outcomes in most-expressed-transcript
  selection, in supplemental figures, without saying PCR was done. (PMC5848618 L72.)
- **CAT-327's note overstates the second cDNA condition.** It says "the same
  transcripts" were amplified from the sequenced oligo-dT cDNA and from fresh
  random-hexamer cDNA at 42 and 50 degrees. The line restricts the second
  condition to the positive novel-in-catalog, novel-not-in-catalog and fusion
  transcripts plus four full splice matches. (PMC5848618 L49.)
- **CAT-307's note narrows the sample without warrant.** It says "Human WTC11
  long-read data". The cited line names no sample, and the section opening says
  results were consistent across WTC11, a second human sample and a mouse
  embryonic stem cell sample. The rest of the note is right: the coverage was
  computed from the organisers' own read alignments, and the test was prompted by
  the finding that pipelines looked heavily guided by reference annotations.
  (PMC11543605 L101, L104.)
- **CAT-294's note is stale.** It says the author and journal fields carry
  `RESOLVE_FROM_DOI`. They are filled, with `metadata_source: crossref`, and the
  title, DOI and year match `meta.json` exactly. Harmless, but it will mislead a
  later pass.

**Notes I checked and found right**, so they need not be checked again:

- CAT-292 — recount3 intron data were used to interpret splice sites and CAGE data
  to define start sites, and the paper states outright that no external long-read
  dataset supported the annotation. (PMC11543605 L213.)
- CAT-313 and CAT-335 — five of the manatee paper's eight authors are consortium
  authors: Paniagua, Pardo-Palacios, De María, Denslow and Conesa, by exact
  full-name intersection.
- CAT-313's BUSCO caveat — the paper gives a completeness score for the filtered
  set only. No score for the unfiltered 461,040 models appears anywhere in that
  paper's main text as the corpus holds it, so the figures do describe the
  survivors and are not a measured loss.
- CAT-315 and CAT-316 — the filtering tool shares two authors with the paper that
  applies it: Pardo-Palacios and Conesa.
- CAT-319 — the calibration was checked by withholding chromosome 1's annotation
  and testing against it.
- CAT-326 — two of the seven manatee genes were chosen because a single isoform
  was called consistently across pipelines, and they are named in the methods
  (PMC11543605 L235). The fact is real but sits on an uncited line.
- CAT-328 — this paper and the consortium paper share three authors, including
  Pardo-Palacios and Conesa, by exact intersection; the third is Mortazavi.
- CAT-329 and CAT-330 — four of that paper's authors are consortium authors, and
  the last author is one of them. The annotation release named in CAT-329's note
  is the one the methods give.
- CAT-331 — the short-read quantifier was run by the organisers as a control on
  short-read libraries, so the two sides of the comparison were indeed configured
  by different people; and the words "inaccurate annotation" occur nowhere in that
  paper but on the cited line, with the only other mention of annotation accuracy
  being a one-clause summary, so the note's "the paper does not state how the
  inaccurate annotation was constructed" holds.
- CAT-333 — one author is an employee of the platform manufacturer and one,
  Sheynkman, is a consortium author.

---

## `research/reviews/notes-ch09.md`, agent D's section, checked against the documents

Each item was re-read in the source rather than taken from the record.

**Holds as written**

- CAT-281/CAT-282 as the standing caution. Every clause sits on one line of the
  consortium paper's limitations paragraph: no mapping methods evaluated and a
  single aligner throughout, one set of predictions per dataset configured as
  submitters saw fit, self-chosen modalities leaving the data unbalanced,
  prominent tools absent or arriving later, and conclusions that may need revision.
- The spread: up to tenfold in model counts in each challenge with little pairwise
  overlap in the reference-guided and reference-free challenges; detection by
  exactly one pipeline the commonest class across all 47 submissions on one
  sample; long-read coverage of a tool's own reported models running from about 45
  per cent to above 98; and about 90,000, 13,000 and 16,000 transcripts from one
  mouse sample under three pipelines. All four verified, and the challenge
  numbering the notes rely on is confirmed in full at PMC11543605 L58.
- CAT-317: filtering excluded whole genes although long reads mapped to them, and
  a rescue step re-incorporated 11,599 artefacts, 89 per cent, with 94.1 per cent
  of them matched to reference transcripts and 2,884 genes added.
- CAT-312: 543 of 597 novel non-canonical junctions had short-read support.
- CAT-318: 94 per cent sensitivity against 32 per cent precision before filtering,
  on a reference deliberately given 39 false models and stripped of 26 true ones,
  with filters buying precision at the cost of sensitivity.
- CAT-315 as the framing to avoid: the paper does read the falling novel share as
  better transcript models.
- CAT-290: 50 human and 50 mouse loci, limited by the speed of a fully manual
  process.
- CAT-293: models that failed PCR were re-reviewed and the original annotation
  stood.
- CAT-284, CAT-285, CAT-286 and CAT-288: all verified on their lines, including
  the consortium's own words that the ground truth is not entirely known in the
  annotation-based scenario.
- CAT-321 against CAT-323, the contradiction inside the consortium's own words.
  Verified on both sides: the methods line describes a semi-systematic selection,
  binned by detection frequency, with isoforms above 10 TPM prioritised wherever
  possible, and the results line describes the groups as randomly selected. Both
  describe the same experiment on the same sample.
- CAT-324: validation rate tracked abundance in both of the groups it names.
- CAT-325: the platform-preferential group validated completely and those authors
  decline to generalise from a small sample.
- CAT-331: 2.74 times the long-read tools' error and 3.27 times its own error with
  an accurate annotation, both on one line, with the comparators the right way
  round.
- CAT-332's arithmetic as the notes state it: 1,433 of 5,409 genes changed their
  dominant transcript and in 470 of those the newly favoured transcript was the
  manually curated one. The notes leave out the paper's 57.2 per cent, which is
  what makes those figures safe as written — see the CAT-332 block.

**Does not hold**

- **"CAT-328 gives 6 of 30 ... the gap is partly a criterion difference rather
  than a different sample."** The criterion difference is real and the arithmetic
  is right: six novel-not-in-catalog transcripts survived the stricter
  random-hexamer condition and nine more amplified only from the oligo-dT cDNA
  that had been sequenced, giving fifteen of thirty. But it is also a different
  sample, in a different species, from a different experiment. The 2018 figures
  come from mouse neural and oligodendrocyte progenitor PacBio data with a sample
  stratified by structural category; the consortium's 50 per cent comes from a
  human cell line with a sample prioritised for abundance and no second cDNA
  condition. CAT-328's own note says exactly this. That 15/30 is also 50 per cent
  is a numerical coincidence across two experiments, and the chapter should not
  build "the gap is the criterion, not the sample" on it.
- **"And the same classifier's filter was evaluated on its own training labels.
  CAT-310 and CAT-311."** Two problems. The classifier in CAT-310 and CAT-311 is
  the 2018 predecessor tool, a different paper from the classifier CAT-337 is
  about, so "the same classifier" joins two works. And the 99.54 per cent figure
  is the area under the curve on the held-out fifth of an 80/20 split, not on the
  training instances; that the held-out fifth carries the same constructed labels
  is the point worth making, and "evaluated on its own training labels" overstates
  it. The 82.41 per cent, the 11 per cent false discovery rate against 53.3 and
  58.8, and the exclusion of the PCR instances from the classifier build are all
  correct.
- **"shares four authors with that exercise."** Five: Pardo-Palacios, Kondratova,
  Mestre-Tomás, Tianyuan Liu and Conesa.
- **"the classifier that assigned the structural category of every model ... So
  every structural-category count the chapter quotes from it comes from one
  group's classifier."** The conclusion is supportable for classification. The
  wording CAT-337 uses for it, "classified and filtered", is not: the consortium
  did not apply that tool's filter to submissions, it recommended transcript-level
  filtering to future annotators. See the CAT-337 block.

**Holds with a qualification the notes drop**

- **"CAT-302 answers it directly."** The paper reaches it by inspecting the data
  in a genome browser and writes that it "appears" the two guided tools return
  different true positives, which "likely" explains their small overlap. The same
  line says of the most concordant pair that whether their shared novel-in-catalog
  calls are true positives remains in doubt. It is the best evidence in this block
  that one tool's extra transcripts are not simply false, and it is one paragraph
  of hedged visual inspection with no orthogonal assay. CAT-302 carries that hedge
  better than the notes do.
- **"CAT-306 ... much of the disagreement is recovered when two high-output tools
  are dropped."** The line recovers it by doing two things at once: discarding the
  two tools with very large numbers of detections *and* taking each
  library-preparation and platform combination separately. It also says
  discrepancies persisted between structural categories and experimental methods.
  The recovery cannot be attributed to dropping the two tools alone.
- **"CAT-291 ... pre-screening on short-read intron support. That last constraint
  is circular for any question about novel discovery."** The circularity is real
  but it operates on *locus selection*. The same line says the putative
  transcripts built for that screen were used only to choose loci and were not
  themselves put into the annotation, so the transcripts later annotated at those
  loci were not required to carry short-read intron support. The chapter should say
  the loci are enriched for short-read-visible splicing, not that the gold-standard
  models are.
- **"CAT-287: the long unspliced spike-ins measure end variability, not
  splicing."** Fair as far as precision goes: the line says low precision on these
  indicates false variability at start and end sites, because they carry no splice
  sites. The same line says a result on them mixes the tool's handling of unspliced
  data and its end definition with the protocol's capacity to capture long
  molecules, so they are not a clean read on ends either.
- **"CAT-334: no endogenous truth exists at all."** The paper's sentence is that
  no ground truth for endogenous transcripts is available to them, because
  knowledge of the transcriptome is still moving, which is why they fell back on
  two proxy metrics. That is one group's statement about its own dataset and the
  state of annotation, not an unscoped absence. CAT-334's claim attributes it
  properly; the notes' phrasing does not.

---

## What this block looks like overall

The dominant failure mode here is not misstatement. Forty-seven of fifty-seven
claims say what their lines say, numbers, directions, denominators and all, and
several notes carry caveats more careful than the claims needed: CAT-313 on the
BUSCO score the paper never reports for the unfiltered set, CAT-323 on the
unexplained 28 beside a group of 26, CAT-331 on the unknown size of the
annotation perturbation, CAT-328 on two validation experiments not being
comparable. The defects cluster in three places. First, facts drifting a line or
two from their anchor: four records state something true that is not on the line
they cite (CAT-299, CAT-300, CAT-309, CAT-329), and in CAT-329 the drift changes
what was measured, while in CAT-298 and CAT-315 correct facts are simply
unanchored. Second, two records lean on a figure or a disclaimer that the source
contradicts in the same breath — the 57.2 per cent of CAT-332, which cannot be
470 of 1,433, and the "rather than a truth set" of CAT-310, whose authors call it
a ground truth set on the same line. Third, and most consequential for a chapter
about who checked whose work, the independence arithmetic runs light:
CAT-283, CAT-317 and CAT-319 all undercount an author overlap, the chapter notes
undercount the same one again, and CAT-337 stretches that software's role from
classifying, which the consortium paper supports, to filtering, which it does
not state anywhere in its main text. Taken together the records understate rather
than overstate the biology, and overstate the independence of the evidence.
