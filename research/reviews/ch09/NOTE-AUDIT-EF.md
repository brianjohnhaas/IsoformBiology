# Note audit: CAT-281 to CAT-337 and CAT-341 to CAT-390

Auditor: note-audit-EF, 2026-12-04. Read: `research/SCHEMA.md`; the
"Checked against the sources, 2026-12-04" tail of `research/reviews/notes-ch09.md`;
`research/reviews/ch09/F.md` (sections 4 and 5.12-5.13, for the isoform-count
question only); all 106 records in range, with their `leads`.

No paper was opened and `paperclip` was not run. Nothing here is a judgement
about whether a note is true. Every entry answers one question: **if a writer
obeys this note, is there a sentence it will need and cannot write, because the
thing it needs lives in a `note:` and a note is not citable?**

Scope check: 106 records (281-337 = 57, 341-390 = 49). CAT-385 is absent, as
briefed. Every record carries a `note:` and every note opens with a `tier:`.
Record count by source is at the end; it matters, because most of the
independence findings below are properties of a *paper*, not of a record, and
one paper in this range carries twenty-five records.

---

## 0. The item that must become a claim before the chapter can call the question settled

**CAT-346** is the record. Confirmed: the third study is named nowhere else in
`research/09-catalogs.yml` — no claim, no lead, no other note — and
`research/reviews/ch09/F.md` reaches the same conclusion twice independently
(its section 4 says neither CAT-346's claim nor its note carries it; its section
5.12 says no record in the block carries it).

```
CAT-346  the isoform-count/quantification-accuracy trend, and the third study that contradicts it
  note says: "At L85 these authors set their result against an earlier one from Kanitz and
  colleagues, in which accuracy had shown no clear downward trend with either count, and they
  put the disagreement down to that study's simulator picking its expressed transcripts at
  random so that short ones dominated. That third result sides against this record and with
  CAT-347, and no record in this file carries it, so it needs a claim of its own before any
  chapter sentence calls the isoform-count question settled."
  the sentence a writer would need: that a third, earlier benchmark found no clear accuracy
  trend with isoform count, and that the authors of the record's own source name it and give
  a reason for the disagreement (the earlier simulator drew expressed transcripts at random)
  why the claim cannot carry it: CAT-346's claim states only its own "solid trend"; the
  countervailing result exists only in this note, and CAT-347's claim asserts the tally
  ("reached the opposite conclusion") that the third result breaks.
```

**The tally the brief states is unresolved, and I cannot settle it from the
records.** The brief says the third study makes the question "two results
against two rather than one against one". From the records I can only reach
**one for, three against**, which is a different sentence and a weaker one for
the chapter's current argument:

- for a trend: **CAT-346** (eight quantifiers, GENCODE v25, simulated).
- against: **CAT-347** (sibling-isoform count far less relevant than length or
  exon count), **CAT-353** (the annotation effect did not scale with transcripts
  per gene), and **Kanitz**, the note-only third study.
- **CAT-389** points the same way but F.md 5.12 rules it "supporting rather than
  load-bearing", so I do not count it.

The only candidate I can find for a *second* "for" is **CAT-329**'s second
finding on L59 — that agreement between two technologies' abundance estimates
loosened as a gene's count of annotated alternatives rose. That is a
between-platform agreement measurement with no truth set, not an accuracy
measurement, and no note in the range links it to the isoform-count question. If
the "two against two" count is meant to include it, that link is itself
unrecorded and needs stating; if it is not, the brief's tally is one short on the
"for" side. **Either way the operative instruction stands and gets stronger: no
chapter sentence may call the isoform-count question settled, and no sentence may
state a tally at all, until Kanitz is a claim and the status of CAT-329's L59
finding is ruled on.** CAT-347's claim as written already states a tally; see
section 5.

---

## 1. Independence and provenance

Ranked by how much the prose loses. The first five are the ones the chapter's
central argument rests on.

```
CAT-388  the controlled over-annotation experiment: removing unexpressed isoforms from the index
  note says: "the truth and the seventh method are: the reads were produced with the BEERS
  simulator in modified form, and that simulator's reference entry at L132 carries Grant and
  Lahens, two of the names on this paper; the procedure is the one from an earlier study of
  theirs, cited at L94 and listed at L120; and the naive read-proportioning baseline is an
  implementation of their own (L34)."
  the sentence a writer would need: that the simulated truth this result is scored against,
  and the baseline method among the seven compared, both come from two of the paper's own
  authors, so the design is not independent of the group that reports it
  why the claim cannot carry it: the claim names the seven methods and the direction of the
  effect and says nothing about who built the truth; this is the record the master notes
  retract the "only comparison with no stake" label from, and the retraction is note-only.

CAT-351  the designed over-annotation arm: 50 per cent surplus costs ~1 per cent against 10 per cent for a 50 per cent deficit
  note says: "LIQA is the authors' own method and the figures are their own assessment of it;
  no other tool's over-annotation numbers are given."
  the sentence a writer would need: that the asymmetry is one tool's assessment of itself and
  that no second tool's over-annotation figure exists, so the 1-against-10 ratio is a
  single-tool result and not a property of quantification
  why the claim cannot carry it: the claim opens "A designed over-annotation experiment bounds
  the cost of surplus models for long reads", which reads as a general bound. With CAT-388
  this pair *is* the master notes' preferred position — that the cost of surplus is measured
  and is small — and both of its legs have their stake only in a note.

CAT-311  the filter scored twice: AUC 99.54 against 82.41, F1 71.7 against 57.9 and 41.1, FDR 11 against 53.3 and 58.8
  note says: "The winning method is the evaluating authors' own and the two it beats are
  earlier published practice rather than tools entered by their developers, which is the
  comparison shape this project's reviewers have flagged elsewhere."
  the sentence a writer would need: that the winner is the evaluating group's own tool and the
  two losers are published rules nobody entered or tuned for the comparison
  why the claim cannot carry it: the claim states all six numbers and the word "beat" with no
  attribution of either side. This is the largest margin a writer will want to quote in the
  filtering section and the most asymmetric contest in the range.

CAT-355  RefSeq beats Ensembl against three independent truths, with normalisation making no difference
  note says: "What this note previously left out is that the mapping and counting software is
  theirs as well: the two reference entries at L110 and L111, for featureCounts and for the
  Rsubread package, both read Liao, Smyth and Shi, and two of those three names are on this
  paper. Every moving part of the comparison except the data is therefore the authors' own."
  the sentence a writer would need: that the aligner, the counter and the winning annotation
  build in this comparison are all the reporting authors' own, so the only third-party element
  is the RNA
  why the claim cannot carry it: the claim calls the three truths independent and says nothing
  about the pipeline. This is the brief's "aligner, counter and winning annotation" case; the
  same stake recurs note-only at CAT-360 and CAT-361 ("This note previously recorded no stake
  at all" on both), which are the two records that carry the unassigned-fragment and
  pseudogene results from the same paper.

CAT-381  CHESS 3's policy of excluding non-functional genes and transcripts, justified by software being confused
  note says: "The supporting citation for software being confused is that group's own earlier
  measurement, recorded here as CAT-341 to CAT-345, whose first author is this catalogue's
  first author and whose other two authors are its last two, so the policy and the evidence
  for it come from one laboratory; that measurement also varied the data rather than the
  catalogue, which is a gap between this policy and its stated justification."
  the sentence a writer would need: that the exclusion policy and the only experiment it cites
  come from one laboratory, and that the experiment varied the reads rather than the
  annotation, so it does not measure what the policy claims it measures
  why the claim cannot carry it: the claim reports the policy and its stated reason as the
  catalogue states them. Both halves of the defect — the shared authorship and the
  design/justification mismatch — are note-only, here and at CAT-341.

CAT-341  noise in the reads costs ~20 per cent of reported abundance for StringTie2, Salmon and kallisto
  note says: "This is the measurement CHESS 3 cites when excluding non-functional transcripts
  (CAT-381), and its first author is CHESS 3's first author, so the policy and its evidence
  are not independent. A second stake this record previously left out: the entry for
  StringTie2 in that paper's reference list at L93 runs to six names, the last two of them
  Salzberg and Pertea, who are two of this paper's three authors. So the method that comes out
  of the comparison best is the authors' own."
  the sentence a writer would need: that the method which suffered least is the reporting
  authors' own, and that this experiment is the sole cited evidence for a policy written by
  the same laboratory
  why the claim cannot carry it: the claim names StringTie2 first among the three affected
  tools and attributes nothing. This is the brief's "experiment by two of the three authors of
  the paper that cites it"; the same StringTie2 stake is note-only again at CAT-342, and is
  absent from CAT-343, CAT-344, CAT-345 and CAT-390, which rest on the same paper.

CAT-331  inaccurate annotation costs the short-read quantifier 2.74x and 3.27x in error
  note says: "The long-read tools were entered by their developers, many of them co-authors,
  while the short-read tool was run by the organisers as a control, so the two sides of the
  comparison were not configured by the same people."
  the sentence a writer would need: that one side of this ratio was configured by the people
  who wrote those tools and the other was run as an unconfigured control
  why the claim cannot carry it: the claim gives both multipliers as a consortium finding. The
  asymmetry is the whole content of the comparison and it exists only in the note.

CAT-308  the same mouse reads give ~90,000, 13,000 and 16,000 transcripts under three pipelines
  note says: "The authors of this comparison went on to build the filter recorded in CAT-309
  to CAT-312 and took ToFU, the middle of the three outputs, as their own starting point, so
  the comparison is not an independent one."
  the sentence a writer would need: that the group reporting this sevenfold spread then built
  a filter on top of the middle of the three outputs, so the comparison doubles as the motive
  for their own tool
  why the claim cannot carry it: the claim is a bare three-way count with no authorship at
  all. This is the most quotable single number in the tool-disagreement section.

CAT-330  13 of 13 discordant genes resolved in favour of the long reads; dPCR r = 0.97 against -0.6
  note says: "Four of the authors are authors of the consortium benchmark and the group built
  one of the quantification tools used."
  the sentence a writer would need: that four of the validating authors sit on the benchmark
  this result is read against, and that one of the quantification tools in play is theirs
  why the claim cannot carry it: the claim carries the hand-picking caveat (good) but no
  authorship. A 13-of-13 with r = 0.97 against -0.6 is the most rhetorically powerful result
  in the range and the one a writer is most likely to state flatly.

CAT-329  28,000 platform-specific major isoforms across seven cell lines
  note says: "Four of this paper's authors, including its last author, are authors of the
  consortium benchmark, and the same group built one of the tools that benchmark compared, so
  this is not an independent measurement of the platforms the consortium assessed."
  the sentence a writer would need: that this platform comparison is not independent of the
  consortium exercise whose platform findings it is set beside
  why the claim cannot carry it: the claim is a count with a cohort and no provenance.

CAT-313  manatee: 461,040 models filtered to 54,491, which score 50.1 per cent BUSCO complete
  note says: "Five of this paper's eight authors are authors of the consortium benchmark whose
  data and recommendation it applies."
  the sentence a writer would need: that the study applying the consortium's filtering
  recommendation to the consortium's own data shares five of eight authors with it, so it is
  not an outside test of that recommendation
  why the claim cannot carry it: the claim is a filtering outcome with no authorship. The same
  five-of-eight overlap is note-only again at CAT-335 ("Five of the eight authors are authors
  of the consortium exercise whose data this reuses, and they built the long-read annotation
  being compared"), and CAT-337's claim does NOT cover it — see section 6, item 3.

CAT-335  manatee reciprocal annotation comparison: 35.11 per cent one way, 24.11 per cent the other
  note says: "Five of the eight authors are authors of the consortium exercise whose data this
  reuses, and they built the long-read annotation being compared."
  the sentence a writer would need: that the authors of one of the two annotations being
  compared are the ones reporting the comparison, and the direction that favours their
  annotation is the one the abstract reports
  why the claim cannot carry it: the claim reports both directions (which is right) but names
  nobody as the builder; without that, the abstract-versus-text asymmetry the note also
  records has no explanation a reader can check.

CAT-365  GENCODE Comprehensive against RefSeq: 29,376 conflicting calls, 3.1 per cent, against Basic's 1.1
  note says: "This is GENCODE assessing GENCODE, and its first author also co-authored the
  review on which the chapter's conflicting-uses argument rests."
  the sentence a writer would need: that the catalogue's own group measured its own sets'
  discordance, and that the same first author co-wrote the review the chapter uses to frame
  the whole question
  why the claim cannot carry it: the claim attributes nothing. The second half is worse than
  the first: it makes the chapter's framing source and its evidence source overlap, and
  nothing in CAT-386 or CAT-387 (that review's records) says so from their side.

CAT-333  long-read quantifiers reach r ~0.70 against spike-in truth where Illumina reaches ~0.88
  note says: "The authors include an employee of the platform manufacturer and a co-author of
  the consortium benchmark, and the comparison is of a platform rather than of their own tool."
  the sentence a writer would need: that a platform comparison was reported by a team
  including an employee of one platform's manufacturer
  why the claim cannot carry it: the claim is a head-to-head platform accuracy figure with no
  provenance. The note's own second clause ("not of their own tool") is the mitigation, and a
  writer cannot state either half.

CAT-319  the novel discovery rate as a single interpretable dial
  note says: "The tool is the authors' own and at least four of them are authors of the
  consortium benchmark. Ying Chen, Yuk Kei Wan and Jonathan Göke appear on both author lines
  character for character. Andre Sim is the fourth, written with a middle initial on the
  consortium side. Whether Joseph Jing Xian Lee and the consortium's Joseph Lee are one
  person, which would make five, cannot be settled from the two lists."
  the sentence a writer would need: that the tool whose threshold the chapter uses to explain
  filtering was built by a group sharing at least four authors with the consortium benchmark,
  and that the count may be five
  why the claim cannot carry it: the claim is about the dial and its stated assumption and
  names nobody. The master notes list CAT-319 among the records that undercount this kind of
  overlap and raise it to "at least four rather than three"; the note now carries the
  corrected figure and its residual uncertainty, and neither is citable. Note-only scope too:
  "The calibration was checked by withholding chromosome 1's annotation and using it as
  truth", which is the only statement of how the threshold was calibrated.

CAT-383  one flow cell now yields more cDNAs than the 2009 INSDC human holdings
  note says: "The comparison is between one sequencing run and a named 2009 database snapshot,
  and that project cites a reference for it rather than measuring it here."
  the sentence a writer would need: that the annotation project is citing someone else's
  comparison rather than reporting its own measurement
  why the claim cannot carry it: the claim attributes the statement to the project ("that
  project describes"), which is right, but presents the comparison as theirs. In a three-record
  topic this is the only quantitative framing of the data-against-curation mismatch, and its
  provenance is one step further out than the claim implies.

CAT-283  the benchmark's four reference sets
  note says: "SQANTI3, whose structural categories the consortium used to score the submitted
  transcript models in its reference-based challenge, was built by a group five of whom are
  authors of this paper"
  the sentence a writer would need: that the classifier supplying the structural categories
  was built by five of the benchmark's own authors
  why the claim cannot carry it: the claim lists the four truth sets and never mentions the
  classifier. The fact itself IS citable via CAT-337's claim, so this is a pointer problem
  rather than a missing claim: the note must be read, CAT-337 must be cited, and the digest
  the writers get does not show notes. Same shape at CAT-287 and CAT-306, whose notes end
  "with their own classification software (CAT-337)" / "using their own classification
  software (CAT-337)".

CAT-304  up to tenfold differences between submissions, little pairwise overlap, low correlations
  note says: "The consortium offers this as the justification for its own benchmark, and many
  of the submitting groups are among its authors."
  the sentence a writer would need: that the pipelines whose disagreement is reported were
  submitted by groups many of whom co-authored the report
  why the claim cannot carry it: the claim is the consortium's headline disagreement finding
  with no authorship. The same note-only sentence recurs at CAT-288 ("Several of the tools'
  developers are authors of the consortium paper"), CAT-305, CAT-306, CAT-307 ("several of
  those groups being co-authors"), CAT-321 and CAT-324. Seven records, one unrecorded fact.

CAT-309  the filter removes 4,134 novel transcripts, leaving 11,970 models at 19.6 per cent novel
  note says: "The filter is the authors' own."
  the sentence a writer would need: that the only exact figure in the chapter for what a
  transcript-level filter removes was produced by the group that wrote the filter
  why the claim cannot carry it: the claim states the removals and both before/after shares
  and attributes nothing. The note also records that the consortium's own recommendation to
  filter (CAT-030) carries no number of its own, so this single self-assessed measurement is
  the whole numerical basis for the chapter's filtering paragraph. Same note-only ownership at
  CAT-310, CAT-312 (the filter it motivates), CAT-314, CAT-318, CAT-332 ("They built the
  smaller catalogue their comparison favours") and CAT-336 ("The pipeline being assessed is
  the authors' own").

CAT-349  the larger plant annotation is the more accurate: 0.722/0.804 against 0.374/0.565
  note says: "AtRTD2 is the authors' own transcriptome, so the comparison is not neutral
  between the two annotations"
  the sentence a writer would need: that the winning annotation in this comparison was built
  by the authors reporting it
  why the claim cannot carry it: the claim opens "Where everything but the annotation is held
  constant, the larger annotation was the more accurate" — the strongest pro-inclusion
  sentence available to the chapter, and its stake is note-only. See also section 5, item 5:
  the same note's CAT-389 clause contradicts the claim's framing.

CAT-350  padding transcript ends lifts agreement to 0.937/0.864
  note says: "The padding is an edit to the annotation made by the authors of that annotation
  for this purpose."
  the sentence a writer would need: that the intervention that produced the best figure in the
  benchmark was an edit the annotation's own authors made to their own annotation for this test
  why the claim cannot carry it: the claim treats the padded set as a third arm alongside two
  published annotations.

CAT-352  Ensembl 75 is less accurate than RefSeq for every method, SUPPA worst
  note says: "SUPPA is the authors' own tool and it is the method that suffered most."
  the sentence a writer would need: that the method with the largest drop is the reporting
  authors' own, which is a stake pointing against their own interest rather than for it
  why the claim cannot carry it: the claim names SUPPA as the biggest loser with no
  attribution. This is the one place in the range where the stake *strengthens* a result, and
  a writer cannot say so.

CAT-346  no stake in the tools, but not independent of CAT-358/CAT-359
  note says: "These authors overlap with those of CAT-358 and CAT-359 (Zhang and Zhao), so the
  two results are not independent."
  the sentence a writer would need: that two of the chapter's annotation-choice results come
  from one group and may not be stacked as two witnesses
  why the claim cannot carry it: neither claim mentions the other's paper; CAT-358 and
  CAT-359's notes do not state the overlap from their side at all.

CAT-298  authorship overlap between a benchmark and the methods it ranks
  note says: "Two of this paper's authors, Du and Ritchie, are also authors of the consortium
  benchmark (CAT-281), so it is not independent of that exercise either."
  the sentence a writer would need: that this benchmark and the consortium benchmark share two
  authors, so they are not two independent assessments of long-read tooling
  why the claim cannot carry it: CAT-298's claim is an exemplary independence claim — it
  carries edgeR, limma, voom, FLAMES and the competing-interests statement — but it is scoped
  entirely to this paper's own tools. The cross-exercise overlap is note-only and CAT-281
  carries nothing from its side.

CAT-295  the 78-locus, 164-isoform spike-in panel
  note says: "The line describes the panel designed by Hardwick and colleagues (CAT-294) and
  refers the reader to that paper, so these counts are a secondary account of someone else's
  design and should be re-checked against it; the design paper is held in the corpus only as
  an abstract, which gives no counts."
  the sentence a writer would need: that the panel's size is being taken from a second paper
  describing someone else's reagent, because the design paper's own abstract gives no counts
  why the claim cannot carry it: the claim states the counts as the panel's properties.
  `CONTRIBUTING.md`'s rule against citing a review for a primary finding is adjacent here, and
  the only record that could carry the primary (CAT-294) is abstract-only.

CAT-301  no stake, and twelve methods disagree by two orders of magnitude
  note says: "None of the compared tools is the evaluating authors' own."
  the sentence a writer would need: that this benchmark has no stake in any tool it ranks
  why the claim cannot carry it: a chapter arguing that most of its benchmarks are
  conflicted needs to name the ones that are not, and the clean bill of health is as
  note-bound as the conflicts. Same note-only no-stake statement at CAT-302, CAT-303
  ("None of the compared tools is the evaluating authors' own"), CAT-300, CAT-334 ("The
  comparison is of platforms and third-party tools, not of the authors' own method") and
  CAT-362 to CAT-364 (where F.md checked the reference lists and found none). **Caution:**
  CAT-388's note bars using any of this for a ranking — "Whether some other record in the file
  is freer of stake was not settled in this pass and no ranking should be built on this note."
```

---

## 2. A scope that decides the sentence

```
CAT-303  all seven annotation-accepting methods improve as annotation completeness rises, with a crossover at ~40 per cent
  note says: "Simulated Caenorhabditis elegans data from the authors' own simulator under six
  platform error models."
  the sentence a writer would need: that the result is from simulated nematode data, not from
  any mammalian transcriptome
  why the claim cannot carry it: the claim says only "in nanopore data" and reads as a general
  statement about annotation completeness. This is the single widest gap between a claim's
  apparent reach and its actual scope in the range.

CAT-312  short-read support separates real from artefactual junctions poorly: 543 of 597
  note says: "Mouse neural PacBio transcriptome with matched Illumina libraries made from the
  same cDNA."
  the sentence a writer would need: that the result is mouse neural tissue with Illumina
  libraries built from the very same cDNA, which is why the coverage is not independent evidence
  why the claim cannot carry it: the claim says "in these data" and nothing more. The
  same-cDNA detail is what makes the finding mean what the chapter wants it to mean, and it
  is note-only.

CAT-305  the most frequent intron-chain class across 47 submissions is the one only a single pipeline found
  note says: "A pipeline here is a submission, that is a combination of tool, library
  preparation and platform, not a tool."
  the sentence a writer would need: that "47 pipelines" counts tool-by-preparation-by-platform
  combinations, so a chain found by one pipeline may still be found by one tool on other data
  why the claim cannot carry it: the claim says "pipelines" without defining it. Any sentence
  of the form "only one tool found it" is wrong and nothing citable stops it.

CAT-326  the non-model validation: 7 genes, 22 primers, 26 predictions
  note says: "Florida manatee, with PacBio sequencing of the amplicons." ... "L235, a methods
  line this record leaves out of its anchor, is where two of the seven are said to have been
  taken as positive controls on the grounds that the pipelines agreed on a single isoform for
  each."
  the sentence a writer would need: the species, and that two of the seven genes were positive
  controls chosen because the pipelines already agreed on them
  why the claim cannot carry it: the claim says only "the non-model validation" and gives "all
  isoforms validated at the five genes that had few of them" without saying that two of the
  seven were picked to succeed. The positive-control fact is additionally on an **uncited**
  line, so it cannot become a claim from this anchor at all without re-anchoring.

CAT-329  the 28,000 platform-specific major isoforms
  note says: "quantified against Ensembl release 91"
  the sentence a writer would need: the annotation release the counts were computed against
  why the claim cannot carry it: the claim gives the cohort and the counts but no release. In
  a chapter whose spine is that the denominator moves, a count with no release is unusable
  beside counts that have one.

CAT-331  the 2.74x and 3.27x error multipliers
  note says: "Simulated human data, where the truth is the set of transcripts for which reads
  were simulated."
  the sentence a writer would need: that these multipliers come from simulated reads
  why the claim cannot carry it: the claim presents them as a consortium measurement of
  quantification accuracy with no indication that no real RNA was involved.

CAT-347  sibling-isoform count matters far less than length or exon count
  note says: "Truth: simulated mouse hippocampus and liver data built to carry polymorphisms,
  intron signal and non-uniform coverage, scored against the Ensembl GRCm38 annotation (L112)."
  the sentence a writer would need: that one side of the chapter's central contradiction is
  simulated mouse data against a mouse annotation, while the other side (CAT-346) is simulated
  human data against GENCODE v25
  why the claim cannot carry it: CAT-347's claim says "two tissues" without naming species or
  annotation, so the contradiction reads as two measurements of one quantity when it is two
  measurements in two species on two annotations by two simulators. CAT-388 rests on the same
  truth set and has the same gap.

CAT-327  the 67-transcript stratified validation set
  note says: "Mouse neural and oligodendrocyte progenitor PacBio data." ... "On the cited line
  the second condition covers only the novel and fusion transcripts that had come up positive,
  together with four full splice matches, rather than the whole set of 67"
  the sentence a writer would need: the species, and that the second cDNA condition was run on
  a subset rather than on all 67
  why the claim cannot carry it: the claim describes the stratification and the second
  condition's purpose but names neither the species nor the subsetting, and the subsetting is
  what bounds CAT-328's fifteen-of-thirty.

CAT-306  many intron chains detected by all pipelines once two high-output tools are dropped
  note says: "Human WTC11 data."
  the sentence a writer would need: the sample
  why the claim cannot carry it: the claim names no sample at all, and its companion CAT-307
  carries a note saying explicitly that this family of findings must not be scoped to one cell
  line. See section 5, item 1 and section 7, item 1.

CAT-315  the per-rule price of a filter, including a protein match above 85 per cent query coverage
  note says: "For the protein requirement the cited line asks only for a BLAST hit above 85
  per cent query coverage and never says against what; the only place this paper names a
  database, L75, states the same two thresholds for the protein sequences entering the
  AUGUSTUS training set and names manually reviewed mammalian UniProt entries. The two may be
  the same rule but the paper does not say so, so no chapter sentence should name the database
  from this record."
  the sentence a writer would need: a filter rule that is complete — a protein match against
  something — which this record cannot supply
  why the claim cannot carry it: the claim states the threshold without a database, which is
  an incomplete rule; the note forbids completing it and the completion is not anchored
  anywhere else. Also note-only: "Human WTC11 nanopore and PacBio reads from the consortium
  exercise, processed with IsoSeq3 for PacBio and FLAIR for nanopore", which is the sample and
  the two tools whose output was filtered.

CAT-287  most tools reach 100 per cent sensitivity on long unspliced spike-ins on PacBio cDNA
  note says: "The same line states that a result on these transcripts combines the analysis
  tool's handling of unspliced data and end definition with the protocol's capacity to capture
  long molecules, so the consortium does not attribute it to either alone."
  the sentence a writer would need: that the measurement cannot be attributed to the tool or
  to the protocol separately
  why the claim cannot carry it: the claim gives tool sensitivity by platform and reads as a
  tool result. The samples ("human WTC11 and mouse embryonic stem cell") are note-only too.

CAT-291  the manual loci were chosen at random within constraints
  note says: "What this set cannot be is a random sample of the genome."
  the sentence a writer would need: that the gold-standard loci are not a random sample of the
  genome, which is the conclusion the list of constraints exists to support
  why the claim cannot carry it: the claim lists the constraints and says "chosen at random
  within constraints", which a reader can easily take as a random sample. The note draws the
  inference the chapter needs and the claim stops one step short of it.

CAT-292  635 transcript models, 641 poly(A) sites, twelve independent annotation sets
  note says: "External orthogonal data were used in the manual annotation - recount3 introns
  for splice sites and FANTOM CAGE for start sites - but no external long-read dataset was."
  the sentence a writer would need: what external evidence entered the gold standard and what
  did not, which decides whether the gold standard is independent of the long reads it scores
  why the claim cannot carry it: the claim covers the counts and the independence rule between
  library preparations, not the evidence sources.

CAT-353  the annotation effect does not scale with transcripts per gene
  note says: "Measured on 9,301 and 9,287 events found in both annotations in two replicates
  of cytosolic MCF7 RNA (L30)."
  the sentence a writer would need: the sample, the compartment and the event counts behind a
  null result
  why the claim cannot carry it: the claim is a bare null with no denominator, and a null
  without its sample size is the easiest result in the chapter to overstate.

CAT-358  6.9 per cent multiply-mapped under Ensembl against 1.4 and 1.8 per cent
  note says: "The source gives no release or version for any of the three annotations, only
  that the GTF files were downloaded from the UCSC genome browser, which is on L97 with the
  75-base read length, while L98 is where the genome build sits, written GRCH37.3 in that
  paper, so the counts cannot be tied to a dated release."
  the sentence a writer would need: that these three annotations are undated, so the figures
  cannot be placed on the chapter's timeline or set beside dated counts elsewhere
  why the claim cannot carry it: the claim names the three annotations by name as if they were
  releases. Any table in the book putting these beside CAT-354's dated Ensembl 75 / RefSeq
  figures will read as an error, which is exactly what SCHEMA's conflict rule warns about.

CAT-371  the CHESS inclusion funnel from 30,467,424 assembled transcripts
  note says: "The thresholds apply only to transcripts that matched neither RefSeq nor GENCODE
  and carried no coding evidence, which is why the catalogue can be both heavily filtered and
  larger than RefSeq."
  the sentence a writer would need: that the thresholds applied only to the unmatched,
  non-coding-evidence remainder, which is what reconciles heavy filtering with a large output
  why the claim cannot carry it: the claim does say "then kept the rest only if", so the
  structure is there, but the reconciliation the note draws — the reason the two facts are
  compatible — is the sentence a writer will want and it is note-only. Also note-only: "the
  filter is partly circular with respect to those catalogues" and the 13.87 threshold's
  derivation from outlier known transcripts rather than an external standard.

CAT-378  GENCODE carries 33,750 retained-intron and 20,933 NMD transcripts
  note says: "The GENCODE release the two tag counts come from is not given on this line."
  the sentence a writer would need: a release for two counts the chapter will certainly quote
  why the claim cannot carry it: the claim gives the counts with no release. SCHEMA is explicit
  that undated counts from different projects side by side read as an error, and these two
  counts are the chapter's main illustration of what CHESS 3 excludes.

CAT-369  89 of 292 neonatal epilepsy genes carry brain-expressed coding sequence outside the primary transcript
  note says: "Read as abstract only, so the panels compared, the RNA-seq source and the
  expression threshold are not recorded here."
  the sentence a writer would need: which panels, which RNA-seq and what expression threshold
  produced "expressed in brain"
  why the claim cannot carry it: the claim asserts brain expression with no threshold and no
  source. `text_access: abstract_only` is declared, which is the rule, but the missing scope
  is the kind a clinical sentence needs most. Also note-only and quotable-looking: the
  44-genome re-analysis recovering the pathogenic variant and adding two variants of uncertain
  significance across 43 controls — a second finding sitting in a note.

CAT-365  the three annotation sets behind the 3.1 and 1.1 per cent
  note says: "Releases: GENCODE v21 and NCBI Homo sapiens Annotation Release 106 as imported
  into Ensembl 77, on GRCh38 main chromosomes only (L57); the RefSeq comparator here includes
  manually annotated NM_ and NR_ models and automated XM_ models (L28)."
  the sentence a writer would need: the releases and the inclusion rule of the RefSeq
  comparator, since CAT-354's RefSeq arm excludes exactly the XM_ models this one includes
  why the claim cannot carry it: the claim says "GENCODE Comprehensive" and "all RefSeq
  transcripts" with no releases. Two records in the range compare RefSeq against Ensembl using
  RefSeq sets defined differently, and only the notes say so.

CAT-372  2.7 per cent of novel assembled transcripts and 6.3 per cent of novel loci have an intron
  note says: "Denominator: novel transcripts and loci only, meaning those overlapping no
  annotated gene or pseudogene, not the whole 30 million."
  the sentence a writer would need: the denominator, explicitly, because the neighbouring
  record states a 30-million total
  why the claim cannot carry it: the claim does give the 5,081,171/668,018 denominators, so a
  careful writer is safe — but see section 6, item 2, where this note and CAT-373's pull in
  opposite directions on what the chapter's six per cent is.

CAT-322  the 178-target validation design, with "gapless" defined as under two bases
  note says: "The two places this paper puts a number on indel tolerance do not agree: the
  validation rule at L223 is parenthesised as under two bases, while the intron-chain
  comparison at L228, a different analysis, allows up to two."
  the sentence a writer would need: that the paper states its indel tolerance two ways for two
  analyses, so a single stated tolerance for "the consortium" is wrong
  why the claim cannot carry it: the claim carries the correct figure for the validation rule
  (good — this is a corrected record) but not the existence of the second figure, and the
  chapter discusses both analyses.

CAT-366  the producers' own statement of the inclusion trade-off
  note says: "It also reports that their dominant-expression analysis found GENCODE Basic
  enriched for highly expressed transcripts, and that expression-based tissue-specific
  filtering was not yet reliable enough to use."
  the sentence a writer would need: that the smaller set is enriched for highly expressed
  transcripts, and that the obvious alternative to choosing between sets — filtering by
  tissue-specific expression — was judged not yet reliable
  why the claim cannot carry it: the claim covers the trade-off statement. These are two
  further anchored findings on the same line, one of which (the rejected alternative) is the
  answer to the question the chapter's inclusion argument raises, and both are note-only.

CAT-296  forty isoforms removed at random, then recovered: 0.28 to 0.80 across tools
  note says: "A transcript deleted from an annotation is a transcript somebody curated, so
  this design does not test discovery of a structure nobody has annotated."
  the sentence a writer would need: that this discovery test measures recovery of previously
  curated structures, not discovery of unannotated ones, so its recall figures are not a
  novelty-detection rate
  why the claim cannot carry it: the claim describes the design ("hiding truth rather than
  finding it") and gives the recovery rates, which invites exactly the reading the note bars.
  The sample scope is note-only too: "ONT PCR-cDNA PromethION libraries from two human lung
  adenocarcinoma cell lines, NCI-H1975 and HCC827, in triplicate".

CAT-289  33.01 per cent ERCC detection against 82.17 and 69.75 per cent for the two spike-in classes
  note says: "SIRV-Set 4, which contains both ERCC and SIRV components, in the human
  quantification-challenge datasets."
  the sentence a writer would need: that all three percentages come from one mix in the human
  challenge datasets, so the ERCC figure is not a separate experiment
  why the claim cannot carry it: the claim says "Within one spike-in mix" but names no sample,
  and the three figures are the chapter's main illustration that a control's behaviour depends
  on the control.

CAT-370  the CDKL5 case: a variant reported or not according to the annotation build
  note says: "Two further individuals in ClinVar carry pathogenic variants in the same extra
  region of exon 17 (L27)." ... "The laboratory's two further reasons for not reporting,
  assembly errors in that region of hg19 and prior literature on truncating variants past a
  given codon, are on L28, and the second of them these authors reject as inapplicable."
  the sentence a writer would need: that two further individuals carry pathogenic variants in
  the same region, and that the annotation build was one of three stated reasons for not
  reporting, only one of which the authors accept
  why the claim cannot carry it: the claim gives the annotation-build reason alone, which
  overstates a single-case finding in the direction the chapter wants. Both corrections are
  anchored on cited lines and both are note-only.
```

---

## 3. A number the note forbids, or forbids reading a particular way

```
CAT-332  470 discrepant genes printed next to 57.2 per cent
  note says: "On the cited line 57.2 per cent is printed next to n = 470 and those genes are
  called the greater part of the discrepant set, which a denominator of 1,433 will not allow:
  470 of 1,433 is under a third, and no figure near 822, the denominator 57.2 per cent
  implies, appears anywhere in that paper. The count recurs twice more on the line and the
  percentage once, so this record carries the count alone and states no share; a chapter must
  not call those 470 genes a majority."
  the sentence a writer would need: that the source's own percentage cannot be the share of
  the count beside it, so the 470 genes are a minority of the discrepant set and the source's
  "greater part" wording must not be repeated
  why the claim cannot carry it: the claim gives 470 and 1,433 and no share, which is correct
  but silent. A writer who reads only the claim will naturally compute 470/1,433 and may well
  write "a third"; a writer who glances at the source's own prose will write "most". Both
  sentences need the note. This is the brief's "percentage that cannot be the stated share of
  the count beside it".

CAT-362  a 44 per cent agreement rate that will be read beside a 30 per cent conflict rate
  note says: "There is no ground truth: this is disagreement between two annotations, not
  error in either."
  the sentence a writer would need: that the 44 per cent is an agreement rate between two
  annotations with no truth set, so neither annotation is being shown to be wrong; and that
  the companion figure in the chapter (CAT-367's "about 30 per cent in conflict") is the
  opposite polarity, differently defined
  why the claim cannot carry it: the claim says "left 85 per cent of all calls matching but
  only 44 per cent of putative loss-of-function calls", which reads as an error rate for
  whichever annotation the reader distrusts. **This is the brief's "two agreement figures of
  opposite polarity", and the warning is one-sided in exactly the way the master notes
  describe for CAT-214/CAT-216**: CAT-367's note carries the definition warning ("it is not
  the complement of the earlier 44 per cent agreement; the chapter should not subtract one
  from the other"), and CAT-362's note carries nothing about CAT-367 at all. A writer who
  reaches CAT-362 first has nothing stopping them putting 44 and 30 side by side. CAT-367
  additionally shares its anchor with CAT-216, so if CAT-367 is the record dropped from that
  duplicate pair, the only warning on this pair goes with it. **Appendix A: that is exactly
  what the rulings pass does. CAT-216 survives and carries the warning in a stronger form, but
  CAT-362 itself is dropped and its no-ground-truth qualifier has no home on the record that
  inherits the 44 per cent.**

CAT-350  Pearson and Spearman disagree about the direction of trimming (a second polarity case)
  note says: "Trimming instead of padding raised the Spearman correlation to 0.824 but dropped
  the Pearson to 0.421 (L69), so the two coefficients disagree about trimming." ... "The two
  coefficients do not agree about how the padding compares with the annotation change. Working
  the two gains out: in Pearson the padding is roughly three-fifths the size of the annotation
  change, in Spearman nearer a quarter."
  the sentence a writer would need: that end-coordinate editing helps or hurts depending on
  which agreement statistic is read, and that the padding/annotation comparison is
  three-fifths or a quarter depending on the same choice
  why the claim cannot carry it: the claim carries the padding figures and the comparison
  hedge ("though by less than changing the annotation had and by much less on one of the two
  coefficients") but carries neither trimming figure. A second instance of the same hazard as
  CAT-362/CAT-367, inside one record rather than across two: the same intervention helps or
  hurts according to which agreement statistic is read.

CAT-328  fifteen of thirty, which coincides with the consortium's 50 per cent on another species
  note says: "The consortium's 50 per cent for the same structural class (existing record
  CAT-028) was measured on a human cell line, with a different selection rule, and without a
  second cDNA condition, so the two rates differ in criterion as well as in sample; the
  15-of-30 arithmetic is this record's own reading of the two counts on the cited line."
  the sentence a writer would need: that two validation rates agreeing at 50 per cent come
  from different species under different selection rules and different cDNA conditions, and
  that one of the two is this project's own arithmetic rather than a figure the source states
  why the claim cannot carry it: the claim states "fifteen of thirty in all under that
  condition" as a finding. The master notes' ruling — "That fifteen of thirty is also 50 per
  cent is a coincidence across two experiments, and the chapter must not build the claim on
  it" — has no citable home. This is the brief's "two validation experiments on different
  species that must not be compared although their rates coincide", and it is the item most
  likely to produce a confident wrong sentence.

CAT-364  "roughly half the size of the transcript-set effect"
  note says: "the tool effect is real but roughly half the size of the transcript-set effect,
  and those authors trace much of it to the two tools defining splicing variants differently"
  the sentence a writer would need: a comparison of the two effects' sizes
  why the claim cannot carry it: the claim says only "a smaller disagreement", and the note's
  "roughly half" does not follow from the records' own figures. From CAT-362 and CAT-364 the
  loss-of-function disagreements are 56 per cent (annotation swap) and 35 per cent (tool
  swap): 35/56 is nearly five-eighths, not a half, and the two are computed on different
  variant denominators (590,893 against 637,841). Given the master notes' own correction of a
  "threefold" that was nearer four, no chapter sentence should put a ratio on this pair at
  all, and the note as written invites one.

CAT-367  about 30 per cent of loss-of-function calls in conflict, which is not the complement of 44 per cent
  note says: "The 30 per cent is non-concordance, which these authors define to include both
  discordant and set-unique calls, so it is not the complement of the earlier 44 per cent
  agreement; the chapter should not subtract one from the other." ... "coding variants were
  over 90 per cent concordant in all conditions while non-coding and untranslated-region
  variants reached 56 per cent discordance"
  the sentence a writer would need: that the two studies' "conflict" figures are defined
  differently, and that the headline depends on which variant class is counted
  why the claim cannot carry it: the claim does say "the conflicting fraction", and the
  definition difference is half-stated — but the class dependence (over 90 per cent against 56
  per cent) is entirely note-only, and CAT-365's claim uses the word "conflicting" for a third
  quantity again (variants both sets annotate, 3.1 per cent). Three "conflict" figures, three
  definitions, one of them note-only.

CAT-359  2038 genes, 9.3 per cent, and a common-set size the source gives twice two ways
  note says: "The source is internally inconsistent about the size of the common gene set,
  giving 21,958 on L8 and L39 and 21,598 on L37."
  the sentence a writer would need: that the denominator is reported two ways in one paper, so
  a stated percentage of it carries that uncertainty
  why the claim cannot carry it: the claim states 21,958 as the common set. The note also
  resolves the source's 9.3-per-cent attachment ambiguity correctly, and that resolution is
  the reason the claim's "9.3 per cent of the common set" is safe — a writer who distrusts it
  has only a note to reassure them. **Superseded in part: see Appendix A.** The rulings pass
  drops this record, and the surviving CAT-217 states the total three ways rather than two, so
  the right outcome is the count and neither percentage.

CAT-377  266,347 against 266,331 in one paper, and 13.1 isoforms per gene
  note says: "The text on L74 says 266,347 where that paper's own Table 1 row says 266,331
  (L46), a discrepancy of 16 transcripts within the same paper. The denominator for 13.1 is
  the 20,352 protein-coding genes of CAT-373."
  the sentence a writer would need: which of two figures the paper gives for its own transcript
  count, and the denominator behind 13.1
  why the claim cannot carry it: the claim gives 266,347 and 13.1 with neither the alternative
  figure nor the denominator. A reader checking the paper's table will find a different number.

CAT-368  "more than three times as many" and "roughly half"
  note says: "The absolute transcript counts are in that paper's Additional file 3 Table S1
  rather than the text, so only the ratios are quotable"
  the sentence a writer would need: the absolute transcript counts, which the chapter's
  size-comparison table will want
  why the claim cannot carry it: the claim is correctly restricted to ratios. The note is the
  only place the restriction and its reason are written, and a writer who finds the counts in
  the supplement will not know they are barred. The note also holds a number nothing else
  carries: "The two sets share more than 32,000 translations."

CAT-346  the truncated eXpress figure
  note says: "The eXpress figure for mean absolute relative difference is truncated in the
  corpus text, which reads 'MARDS increased by 0.', so only its R2 change can be quoted."
  the sentence a writer would need: nothing — but a writer wanting the largest loss on both
  metrics will go looking for a figure that cannot be read
  why the claim cannot carry it: the claim gives the R2 figure only, with no indication that
  the companion figure was sought and is unreadable.

CAT-348  one read moves a two-isoform gene by 137 counts against zero
  note says: "The authors present it as an edge case they isolated, not as a typical
  magnitude, and the chapter should say so."
  the sentence a writer would need: that the magnitude is an isolated edge case and not
  representative
  why the claim cannot carry it: the claim says "at one highly expressed two-isoform gene",
  which conveys that it is one gene but not that it is atypical. 137-against-zero is the most
  vivid number in the quantification section and the most likely to be generalised. The same
  note also carries the simulator stake note-only ("Two of this paper's authors, Grant and
  Lahens, wrote the simulator that defines the ground truth for the rest of its results"),
  with the mitigation that this particular example is from real data.

CAT-293  the re-review that upheld the manual annotation against failed PCRs
  note says: "A failed PCR therefore did not revise the manual annotation, and the two
  measurements are reported side by side. A chapter sentence that treats the PCR validation
  rate as a false-discovery rate for the annotation would contradict this line."
  the sentence a writer would need: that the validation rate is not a false-discovery rate for
  the gold standard, because a failed amplification never revised a model
  why the claim cannot carry it: the claim reports the re-review and its outcome. The
  prohibition is the useful half, it applies to every validation rate in the range
  (CAT-321 to CAT-328), and it is stated once, in a note, on the record a writer is least
  likely to open.

CAT-324  abundance correlates with validation rate
  note says: "Read together with the selection rule in CAT-321, which prioritised isoforms
  above 10 TPM, it is the reason the chapter should not generalise those rates to all reported
  novel isoforms."
  the sentence a writer would need: that the validation rates cannot be generalised to all
  reported novel isoforms, because the sample was enriched for abundance and abundance drives
  the outcome
  why the claim cannot carry it: the claim states the correlation only. The inference that
  closes the loop between CAT-321's selection rule and CAT-028's headline rates is drawn
  across three records and lives in one note.

CAT-344  noise accounts for 17 to 32 per cent of simulated transcription
  note says: "This is the denominator for CAT-341's 20 per cent, which would be smaller if the
  noise load were smaller."
  the sentence a writer would need: that the 20 per cent abundance penalty is conditional on a
  noise load of roughly a quarter, and scales with it
  why the claim cannot carry it: the claim gives the load and its GTEx calibration but never
  says it is the other record's denominator. Without that, CAT-341's 20 per cent reads as a
  property of quantification rather than of this simulation's noise fraction. The note also
  holds a figure nothing else carries: "the same line reports that 80 to 90 per cent of a
  typical gene's reads came from known isoforms".

Effect sizes that exist only in figures or supplements — a cluster, not one record.
  Fourteen notes in this range say in substance that the direction is quotable and the
  magnitude is not: CAT-341 ("plotted in that paper's Supplemental Fig. S6"), CAT-342 ("the
  per-arm rates are in the paper's Supplemental Figs. S7 and S8"), CAT-343, CAT-303 ("the line
  gives the 40 per cent crossover and the rankings but no effect sizes; those are in the
  figures only"), CAT-351, CAT-352 ("The per-method accuracy values are in that paper's Table
  1 and supplemental figures"), CAT-355 ("The correlation coefficients and mean squared errors
  themselves are in that paper's Figs. 5 to 7 rather than in the text"), CAT-357 ("in that
  paper's Figure 3f-g and Supplementary Figures 2 to 5, so no effect size is quotable from the
  text"), CAT-360 ("the direction is quotable and the magnitudes are not"), CAT-361, CAT-368,
  CAT-380, CAT-384 and CAT-388 ("accuracy is read off percentile plots ... so the word
  marginally is the authors' own and no effect size is given in the text").
  the sentence a writer would need: in each case, a number
  why the claim cannot carry it: SCHEMA rule 4 bars building a claim on a figure, so these
  magnitudes are permanently unavailable. The writers need to know that *before* they plan a
  paragraph around a quantity, and right now that knowledge is spread across fourteen notes
  none of them will see. **This is the single most mechanical thing a pre-writing pass can
  fix: give the writers the list.**
```

---

## 4. Absences

```
CAT-282  what followed the consortium exercise
  note says: "OpenEBench is the only continuation the paper itself names; see the leads for
  what was and was not found by way of follow-up work."
  the sentence a writer would need: that no second round of the exercise and no re-analysis of
  its submissions by an outside group was found, and that the substantial re-use that does
  exist shares five of eight authors with the exercise
  why the claim cannot carry it: the note delegates to `leads` entry 49, and a lead is
  explicitly not citable (SCHEMA hard rule 5). The chapter's strongest available sentence
  about the exercise's standing — that it has not been independently audited — is therefore
  two steps from any citable record. Lead 49's own scoping is good (greps and counts given);
  it needs promoting, not re-running.

CAT-382  what manual curation costs
  note says: "This is the only quantitative consequence of curation cost found in this pass:
  no person-year or cost-per-locus figure was located anywhere in the corpus."
  the sentence a writer would need: that no cost figure for annotation curation exists in the
  corpus, so the ceiling on the gold standard (50 loci per species) is the whole of the
  evidence
  why the claim cannot carry it: the claim states the 50-loci ceiling and its stated cause.
  The "who pays for annotation" topic has three records and its central negative is note-only.
  `leads` entry 56 scopes the search (greps named, the one unavailable review named), so this
  is promotable as a scoped absence rather than a bare one. Also note-only: "The same line
  claims very high sensitivity and specificity for that manual process, which is the
  annotators' own assessment and not a measurement against an independent truth."

CAT-390  how often a non-functional judgement is wrong
  note says: "This is the nearest thing found in this pass to an estimate of how often a
  non-functional judgement is wrong, and it is not an estimate: no rate is given."
  the sentence a writer would need: that no rate exists for the error in the judgement every
  exclusion policy in the chapter depends on
  why the claim cannot carry it: the claim carries the authors' admission and their argument
  for why it does not matter, which is right. The absence of a rate — and the fact that this
  is the closest thing to one in the whole pass — is the sentence that closes the chapter's
  exclusion-policy argument, and it is note-only. Note also that the master notes correct the
  earlier reading of this record ("CAT-390 is a limitation statement ... It varies no
  annotation and measures no cost"), so a writer must not use it as the second leg beside
  CAT-351.

CAT-313  what the filter cost, as opposed to what survived it
  note says: "The paper reports no BUSCO score for the unfiltered 461,040 models, so the
  completeness figures describe the surviving set and are not a measured loss attributable to
  the filter."
  the sentence a writer would need: that 50.1 per cent complete and 46.8 per cent missing
  describe the filtered set and cannot be read as the filter's cost, because the unfiltered
  set was never scored
  why the claim cannot carry it: the claim puts the filtering step and the BUSCO figures in
  one sentence, which is precisely the reading the note forbids. Highest-risk absence in the
  range: the forbidden sentence is the natural one.

CAT-380  whether a confidence score tracks function
  note says: "A predicted-confidence score is being used as a proxy for function, which is a
  stronger assumption than expression recurrence and is not validated against known
  non-functional proteins in that paper."
  the sentence a writer would need: that the structure-prediction gate was never tested
  against proteins known not to be functional
  why the claim cannot carry it: the claim is the funnel's counts. The comparison with
  CAT-374's expression-recurrence standard — which of the two assumptions is stronger — is an
  inference across two records and lives in one note.

CAT-376  four of 224 candidate genes confirmed by proteomics
  note says: "Four of 224 is an absence of confirmation rather than a refutation, and the
  authors' explanation for the small number is theirs, not a measurement."
  the sentence a writer would need: that 4 of 224 does not refute the other 220
  why the claim cannot carry it: the claim gives the four and the authors' attribution. A
  writer reaching for the chapter's "catalogues include what they cannot confirm" argument
  will read 4/224 as a refutation unless something citable stops them, and nothing does.

CAT-375  the domain-homology screen down to 317 transcripts and 224 candidate genes
  note says: "The authors describe discarding domain-free transcripts as the conservative
  choice and acknowledge that some could be real coding genes, so the rule is calibrated to
  avoid false positives at a known cost in false negatives."
  the sentence a writer would need: that the rule's authors accept it discards real coding
  genes, so the 224 is a floor set by a stated preference rather than a count
  why the claim cannot carry it: the claim says "the authors chose to discard any transcript
  without a domain hit", which carries the choice but not the acknowledged cost. The
  acknowledged cost is what makes this record evidence for the chapter's thesis that catalogue
  size is editorial, and it is note-only.

CAT-316  the cost of each filter rule separately
  note says: "The rules are as the methods section states them; the paper does not report a
  count for each rule separately."
  the sentence a writer would need: how much each rule removes, which is the question the
  record's own topic invites
  why the claim cannot carry it: the claim lists the rules. CAT-315 prices some of them from a
  different paper's data, and the two records' topic headings are identical, so a writer may
  well attribute CAT-315's per-rule figures to CAT-316's filter.

CAT-301  which version of the spike-in panel
  note says: "The panel's own size is in CAT-295, from a different paper, and the spike-in
  version used here is not stated."
  the sentence a writer would need: the panel version, before the panel's size from another
  paper may be attached to this benchmark's results
  why the claim cannot carry it: the claim says "a panel whose exact content is known" — which
  is the claim's own argumentative point and is exactly what the note qualifies. Spike-in sets
  are revised between versions (CAT-295's note says so), so "exact content is known" is
  unsupported without a version.

CAT-337  what the classifier was and was not used for
  note says: "across the whole body of that paper, as this corpus carries it, the word turns
  up three times and never once on the submissions" ... "for the reference-free challenge the
  only place the corpus text ties the tool to the submissions is a figure caption, so this
  record does not cover it"
  the sentence a writer would need: that the classifier scored the reference-based challenge
  only, and that it was not used to filter submissions
  why the claim cannot carry it: the claim is scoped to the reference-based challenge, so the
  positive half is citable. The two negatives — no filtering, and nothing anchored for the
  reference-free challenge — are note-only, and they are what stops the chapter overstating a
  conflict of interest it is otherwise right about. This is a note whose absences protect a
  source rather than indict it, which makes it the easiest to lose.

CAT-331  how the inaccurate annotation was built
  note says: "The paper does not state anywhere in its text how the inaccurate annotation was
  constructed, pointing only to a supplementary figure, so the size of the perturbation behind
  these factors is unknown"
  the sentence a writer would need: how badly the annotation was degraded to produce a 2.74x
  penalty
  why the claim cannot carry it: the claim gives the multipliers with no perturbation size. A
  multiplier without the size of the insult it responds to is not interpretable, and the note
  says so and then the claim prints it anyway.

CAT-389  AtRTD1's correlation
  note says: "Nowhere in this paper is a correlation given for AtRTD1 at all, and the
  benchmark figure runs to four panels, one each for AtRTD2, for Araport11 and for the trimmed
  and the padded versions of AtRTD2, so AtRTD1 has none (L63)." ... "what that earlier study
  measured it on was not checked in this pass"
  the sentence a writer would need: that the comparison which complicates CAT-349 has no
  figure in the paper that reports it, and that the earlier study's measurement was not
  checked
  why the claim cannot carry it: the claim does say the authors cite their earlier publication
  "rather than running an AtRTD1 arm on these reads" — good, and rare. What it cannot carry is
  the absence of any AtRTD1 number anywhere in the paper, and the unchecked status of the
  earlier one. Both bound how hard the chapter may lean on CAT-389 against CAT-349.
```

---

## 5. Notes that contradict their own claim

These cannot be fixed in prose at all. Each is a claim edit.

1. **CAT-307.** The claim says the coverage figures come from "the same human
   cell-line data". The note says: *"No sample is named on the line this record
   cites, and the opening of that section reports the same pattern holding in all
   three of the samples that challenge used, two human and one mouse, so nothing
   here may be scoped to one cell line."* The claim asserts the scope the note
   forbids.
2. **CAT-323.** The claim prints "26 annotated ones validated at 81 per cent".
   The note says: *"the line does not relate that 28 to the group size of 26, and
   the two may count different things, so a chapter quoting the 81 per cent should
   not also quote a denominator."* The claim quotes the denominator.
3. **CAT-331.** The claim states 2.74 and 3.27 as findings. The note says *"the
   figures should be presented as a direction with that caveat"*.
4. **CAT-352.** The claim's frame is size: *"Choosing the larger of two human
   annotations also lowered accuracy"*. The note says: *"Those authors attribute
   the drop to incomplete transcript annotation in Ensembl rather than to its
   size, which is the opposite reading from the chapter's."* A writer obeying the
   note cannot use the claim's opening clause.
5. **CAT-328.** The claim states "fifteen of thirty in all under that condition";
   the note calls that *"this record's own reading of the two counts on the cited
   line"*, and the master notes forbid building on it. A derived figure asserted
   in a claim and disowned in its note.

**Near misses, deliberately not counted above.** Four more look like
contradictions and are not, and the distinction matters because only the five
above require a claim edit:

- **CAT-349, CAT-351, CAT-388.** The claim opener is broader than the note allows,
  but the note adds a stake or a scope rather than denying anything the claim
  says. These are section 1 and section 2 findings — promote the note, leave the
  claim.
- **CAT-377.** The claim's "tightened its own rule" and the note's "stricter than
  previous versions ... rather than as a reversal" agree; what the note bars is
  only the stronger word *reversal*, which the claim does not use. The claim's
  "catalogue size is editorial" is this project's gloss, not a contradiction.
- **CAT-347 against CAT-346.** A cross-record conflict (section 0), not a
  claim-against-its-own-note.
- **CAT-290 and CAT-382.** A duplicate pair (section 7), not a contradiction;
  both claims are accurate.

---

## 6. Notes that contradict each other across two records

1. **CAT-341 undercounts an overlap CAT-381 states in full — settled here, from
   the records.** CAT-341 says only *"its first author is CHESS 3's first
   author"*; CAT-381 says *"whose first author is this catalogue's first author
   and whose other two authors are its last two"*. Intersecting the two
   `source.authors` fields in the file: PMC7849408 is Varabyou, Salzberg and
   Pertea, and **all three appear on PMC10614308**, so CAT-381 is right and
   CAT-341 is an undercount, not a contradiction. It is the same undercounting the
   master notes flag for CAT-283, CAT-317 and CAT-319. A writer reading CAT-341
   alone gets "one shared author" for the chapter's strongest circularity example,
   where the answer is "the whole author list".
2. **CAT-372 against CAT-373, on what the chapter's six per cent is.** CAT-372:
   *"These 41,979 intron-bearing novel loci are not the same statistic as the
   about 42,000 functional loci of CAT-041 ... the two statistics have different
   denominators and the source does not say they are the same, so the chapter
   should not conflate them."* CAT-373: *"This total is consistent with the 'about
   42,000 functional loci' of CAT-041, which suggests the chapter's six per cent is
   the share of transcribed locations that ended up in the catalogue at all rather
   than the output of any single filter; the source does not state that identity."*
   One note forbids the conflation; the other builds an interpretation on a near
   coincidence while admitting the source does not state it. Three records
   (CAT-371, CAT-372, CAT-373) give three accounts of the same six per cent and
   only the notes distinguish them. **No chapter sentence should say what the six
   per cent is the share of until this is ruled on.**
3. **Seven notes outsource their independence statement to CAT-337; one of the
   seven points at a paper CAT-337 does not cover.** The seven are CAT-283,
   CAT-287, CAT-306, CAT-315, CAT-316, CAT-317 and CAT-328 (the only notes in the
   file containing the string CAT-337). Six are sound: CAT-283, CAT-287, CAT-306
   and CAT-317 rely on the classifier-against-consortium overlap, and CAT-315 and
   CAT-316 on the two-author overlap with the later annotation study — both are
   inside CAT-337's own claim. **CAT-328 is not.** Its note says *"this paper and
   the consortium paper share three authors, including Pardo-Palacios and Conesa
   (CAT-337)"*, but CAT-328's source is the 2018 predecessor classifier paper
   (PMC5848618), while CAT-337's claim is about the 2024 successor (PMC11093726).
   Nothing citable carries CAT-328's three-author overlap, and the pointer makes
   it look as though something does. **Separately**, the five-of-eight overlap at
   CAT-313 and CAT-335 is also outside CAT-337's claim; those notes carry no
   pointer at all and are reported as their own section 1 items.
4. **CAT-306's note against its own corrected claim and against the master
   notes.** See section 7, item 1.
5. **CAT-285 against CAT-301/CAT-302/CAT-303.** CAT-285's note draws a bound
   across papers — *"Library-preparation artefacts are what the filters recorded
   in CAT-309 to CAT-319 are built to remove, so this bounds what a simulation
   benchmark can say about a filter"* — which, if a writer obeys it, limits what
   the simulation-based benchmarks at CAT-299 to CAT-303 may be said to establish
   about filters. The bound is an inference between two papers' notes, so neither
   side is citable and no record states it.
6. **CAT-297 states the chapter's benchmark thesis in a note.** *"The shape
   generalises across the benchmarks recorded here: on synthetic controls there is
   truth and little complexity, and on real data there is complexity and no
   truth."* This is the generalisation the whole benchmark section is built to
   deliver, it is drawn across every benchmark record in the range, and it is in
   one record's note. CAT-297's own claim is scoped to its paper's real human
   transcripts. The generalisation is this project's synthesis rather than any
   source's finding, so it cannot be promoted to a claim as it stands — it is
   either a chapter sentence supported by several claims at once, or it is
   nothing, and the writers need to be told which.

---

## 7. Notes now stale, because today's corrections changed the record

1. **CAT-306.** The claim was corrected to include the second condition —
   "taking each library-preparation and platform combination separately" and
   "discrepancies persisted between structural categories and experimental
   methods". The note still reads: *"The restricted comparison matters for how
   much of the headline disagreement is a property of two high-output
   submissions."* The master notes rule that *"The recovery cannot be charged to
   dropping the two tools alone"*, so the note now points a writer at the reading
   the claim was corrected away from.
2. **Five duplicate-pair instructions addressed to the orchestrator, not to a
   writer.** CAT-290/CAT-382, CAT-323/CAT-205, CAT-359/CAT-217, CAT-367/CAT-216,
   CAT-379/CAT-173. Each surviving note says "the orchestrator should keep one",
   which will be false of the survivor the moment the decision is made, and the
   dropped record's note content vanishes with it. **Which side holds the
   load-bearing note matters and differs by pair:**
   - CAT-290 vs CAT-382: **CAT-382** carries the corpus-wide cost absence. Keep
     CAT-382's note whichever claim survives.
   - CAT-323 vs CAT-205: **CAT-323** carries the denominator prohibition and the
     "nine rejected models are the only negative control" point.
   - CAT-359 vs CAT-217: **CAT-359** carries the 9.3-per-cent resolution and the
     21,958/21,598 inconsistency; the note says CAT-217 "additionally cites a
     second line", so the notes must be merged, not chosen between.
   - CAT-367 vs CAT-216: **CAT-367** carries the non-concordance definition and
     the class dependence; the note says CAT-216 "additionally carries the
     class-dependence figures", and the master notes say CAT-216 is the only one
     of its pair carrying the polarity warning. Merge.
   - CAT-379 vs CAT-173: **CAT-379** carries the reversibility point (*"The
     catalogue ships the transcripts this rule removes as a separate set (L45),
     so the filter is reversible by a user who disagrees with it"*), which
     materially changes any sentence about that filter and which the note itself
     says CAT-173 does not have.
3. **Twenty-nine correction receipts, of two different kinds.** Counted from the
   file:
   - **19 retractions from today's pass**, which say what an earlier version of
     the claim or note asserted: CAT-300, CAT-303, CAT-309, CAT-310, CAT-318,
     CAT-322, CAT-327, CAT-329, CAT-337, CAT-341, CAT-350, CAT-355, CAT-357,
     CAT-359, CAT-360, CAT-361, CAT-386, CAT-388, CAT-389.
   - **10 restatement notices from 2026-11-23**, the identical sentence "Claim
     restated 2026-11-23 to remove an 8-word span shared with its own audit
     quote; content unchanged": CAT-294, CAT-295, CAT-305, CAT-314, CAT-319,
     CAT-325, CAT-329, CAT-330, CAT-334, CAT-378. CAT-329 carries both kinds.

   Both are provenance for the corrections passes and they are now the longest
   thing in several notes. A writer obeying them learns nothing about the source;
   a writer skimming them may mistake the retracted reading for the current one.
   Three are worth keeping because the retraction is itself the instruction
   (CAT-337's "the filtering half is unsupported"; CAT-388's "It cannot carry
   that"; CAT-290/CAT-382's duplicate flags). The ten 2026-11-23 notices carry no
   instruction at all and are pure build history. The rest belong in the
   corrections log, not in a field the writers are told to obey.
4. **Build trivia in writer-facing fields.** CAT-283 explains why
   `check_claim_digits.py` cannot see a version string; CAT-369 explains a
   PyYAML/`merge_blocks.py` `TypeError`; CAT-361 explains LaTeX markup in the
   corpus text. None of this changes a sentence. It lengthens the three notes a
   writer most needs to read carefully (CAT-283 carries the five-author overlap,
   CAT-369 is abstract-only, CAT-361 holds two unquotable percentages).
---

## 8. Qualifiers the claim already carries

A writer who reads the note here will be re-reading the claim. Listed so the
promotion pass does not create duplicate claims, and so the digest does not grow
for no reason.

- **CAT-298** — the independence of a benchmark from the methods it ranks is
  stated in the claim, with edgeR, limma, voom, FLAMES and the competing-interests
  statement. This is the model the other independence records should follow. (Its
  one note-only addition is in section 1.)
- **CAT-299** — "writing its own simulator" and the nematode genome are both in
  the claim.
- **CAT-320** — "The same tool's authors measured the two jobs against each other".
- **CAT-317** — "The successor tool's own paper reports" carries the ownership,
  and the five-author overlap its note states is inside CAT-337's own claim. This
  is the one independence note in the range that is fully covered by a claim, and
  it is the shape the other independence notes should be brought to.
- **CAT-345** — "Those authors state that their own estimate of the cost is a
  lower bound"; the note's "the chapter should attribute it" is already obeyed.
- **CAT-349** — Arabidopsis, 127 events, 62 genes, 762 data points, both
  annotation sizes: the scope is fully in the claim. (The stake is not; section 1.)
- **CAT-356** — the denominator is in the claim ("RefSeq transcripts for
  vertebrate mammals"), and so is the attribution ("which the authors attribute
  to models built from sequencing data").
- **CAT-366** — "The same authors state the trade-off as a choice rather than a
  defect"; the producers' own voice is in the claim.
- **CAT-374** — "The catalogue's own authors say plainly what the functional
  judgement rests on".
- **CAT-375** — "the authors chose to discard any transcript without a domain hit".
- **CAT-383, CAT-384** — "stated by the annotation project itself", "The same
  project has already concluded"; both attribute in the claim.
- **CAT-386** — the source's double hedge was moved into the claim by today's
  corrections, and the note says so. Correctly done; the model for hedges.
- **CAT-387** — "Those authors' own answer ... they propose". (Its note-only
  content is the L35 argument; section 9.)
- **CAT-389** — "for which they cite their earlier AtRTD1 publication rather than
  running an AtRTD1 arm on these reads" is in the claim.
- **CAT-390** — "the authors who built it say so".
- **CAT-325** — the consortium's own small-sample caveat is the claim.
- **CAT-334** — the substitution of proxy metrics for truth is the claim.
- **CAT-321, CAT-291** — the selection rules are the claims; only CAT-291's
  inference (section 2) is missing.
- **CAT-281, CAT-282, CAT-284, CAT-285, CAT-286, CAT-293** — all six are
  practitioners' limitations stated in the claim in the researcher's own words.
  These six are the cleanest block in the range.

**Notes with no writer-relevant content at all** — tier, line provenance and
sibling pointers only, or a qualifier the claim already carries and nothing
else: **CAT-284, CAT-286, CAT-320, CAT-356, CAT-363.** Five of 106. CAT-345,
CAT-354, CAT-384 and CAT-386 are clean on their own terms but are named inside
other records' entries, so they are not in that count; see the coverage table in
section 10.

---

## 9. One more item that has nowhere to live

Not an independence or scope defect, but the same failure mode as section 0 and
it changes the chapter's last paragraph.

```
CAT-387  the review's own resolution of the inclusion question
  note says: "The same paper sets out the two broad options, inclusive capture or exclusion of
  transcriptional diversity, on L35, and argues there that an exclusionary approach presupposes
  knowledge the field does not have."
  the sentence a writer would need: that the review states the two options and argues against
  exclusion on the ground that it presupposes knowledge the field lacks
  why the claim cannot carry it: CAT-387's claim covers the recommendation on L36. The
  argument for it is on L35, which the record does not cite, so the chapter's closing position
  has a citable conclusion and an uncitable reason. The note already warns that the chapter
  currently "reads as though the source left the question open"; fixing that needs L35
  anchored, which is a research action, not a writing one.
```

---

## 10. Count and judgement

**Examined:** 106 records (CAT-281 to CAT-337, CAT-341 to CAT-390; CAT-385 absent
as briefed). All 106 carry a `note:`; all 106 carry a tier.

**Coverage, computed from this file so that silence reads as checked** (the three
buckets sum to 106; no record is unaccounted for):

| | records |
|---|---|
| a finding reported as its own entry | **70** |
| a finding reported inside another record's entry, or as one side of a pair in sections 5-7 | **31** |
| no finding: the note holds only tier, line provenance and sibling pointers, or a qualifier the claim already carries | **5** (CAT-284, CAT-286, CAT-320, CAT-356, CAT-363) |

Bucket 2 in full: CAT-281, 285, 288, 290, 294, 297, 299, 300, 302, 307, 310, 314,
317, 318, 321, 323, 325, 334, 336, 342, 343, 345, 354, 357, 360, 361, 373, 374,
379, 384, 386.

By class. The entry count is exact; the "records named" column counts every
in-range record named anywhere in that section, including cross-references, so
the columns overlap and must not be summed:

| class | entries | records named |
|---|---|---|
| 0. needs a claim before the question can be called settled | 1 (CAT-346) | 3 |
| 1. independence and provenance | 26 | 60 |
| 2. a scope that decides the sentence | 25 | 31 |
| 3. a number the note forbids, or forbids reading one way | 14, plus the figure/supplement cluster of 14 records | 30 |
| 4. an absence | 12 | 17 |
| 5. note contradicts its own claim | 5 strict (CAT-307, 323, 328, 331, 352), 4 near misses excluded | 11 |
| 6. notes contradict each other | 6 pairs or groups | 20 |
| 7. stale | 1 substantive (CAT-306), 5 duplicate-pair instructions, 29 correction receipts of two kinds, 3 build-trivia notes | 27 |
| 8. qualifier already carried | 23 | 23 |
| 9. a claim with a citable conclusion and an uncitable reason | 1 (CAT-387) | 1 |

**Needs a new claim before any chapter sentence can rest on it:** CAT-346's third
study (section 0), CAT-387's L35 argument (section 9), and the two scoped
absences that CAT-282 and CAT-382 delegate to `leads` entries 49 and 56.

**Is this block more or less exposed than chapter 8?**

**More exposed, and differently.** On chapter 8, five prose reviewers found that
about half of their most serious findings could not be fixed in prose because the
qualifier was in a note. Here the proportion is worse and the reason is
structural rather than accidental:

1. **The qualifier is the finding.** In chapter 8 the notes carried caveats about
   claims. In this range, for the whole independence class, the note *is* the
   result the chapter is arguing from. "The winner is the authors' own tool" is
   not a caveat on CAT-311's F1 figures; it is the chapter's thesis about
   benchmarks, and it is unciteable in the 26 records where it is the entry and
   in most of the 60 named in section 1. The chapter 8 failure cost a writing
   pass. This one would cost the argument.
2. **It concentrates.** Twenty-five records rest on one paper (PMC11543605) and
   seven on another (PMC6260756). A single unrecorded provenance fact — "many of
   the submitting groups are among its authors" — is note-only in seven records at
   once. One promoted claim fixes seven records; seven unfixed records all break
   the same sentence. Chapter 8's defects were distributed; these are correlated,
   which is better for the repair and worse for the exposure.
3. **Five claims now disagree with their own notes** (CAT-307, CAT-323, CAT-328,
   CAT-331, CAT-352), and four more come close enough that I had to check them
   one at a time. Five is a small number and it is the worst class here, because
   it is the one where a careful writer produces a wrong sentence *by following
   the claim*, which is what they are told to do. Each of the five will produce a
   defect in a first draft with no reviewer able to attribute it to anything but
   the writer.
4. **Two tallies are asserted and both are wrong or unresolved.** CAT-347's claim
   states a two-way count that CAT-346's note breaks (section 0); CAT-364's note
   states a ratio its own records' numbers do not give (section 3). The master
   notes already caught one "threefold" that was nearer four. A chapter that
   argues from counts of results needs its counts audited, and this range has not
   had that.
5. **One thing is better than chapter 8.** The corrections pass of today left a
   visible trail — nineteen notes say what they used to say — and several records
   (CAT-386, CAT-389, CAT-322, CAT-300) had their qualifier moved *into the
   claim*, which is exactly the right repair. CAT-317 shows what the finished
   state looks like: ownership in the claim, the overlap in a second claim the
   note points to. That pattern should be applied to the independence notes
   rather than invented again.

**Minimum set before a writer is dispatched**, in the order the prose depends on
them: CAT-346's third study (section 0); the stake on CAT-388 and CAT-351, which
are the two legs of the chapter's position that the cost of surplus is measured
and is small; CAT-311's and CAT-355's "every moving part is the authors' own";
CAT-341/CAT-381's policy-and-evidence circularity with its author count settled;
the ruling on what the six per cent is the share of (section 6, item 2); the
species on CAT-303, CAT-312 and CAT-347; and the list of quantities that exist
only in figures (section 3, final entry), which costs nothing to produce and
prevents a paragraph being planned around an unquotable number.

---

## Appendix A. A rulings pass is staging changes that collide with this audit

`research/reviews/ch09/rulings/R.yml` appeared while this audit was running
(27 records, 3 of them new). It is **unmerged staging**, not the file writers
obey, so everything in sections 0 to 10 above audits `research/09-catalogs.yml`
as it currently stands. But R.yml drops seven records in my range and adds one
that answers my top item, so the orchestrator needs both files read together.
I read R.yml only; I did not open any paper.

**It drops seven of my 106: CAT-290, CAT-323, CAT-359, CAT-362, CAT-367,
CAT-378, CAT-379.** Each is one side of a duplicate pair I flagged in section 7,
item 2. On the four pairs where I named a side as holding the load-bearing note,
the ruling kept the *other* side in every case — and checking the survivors'
text, the content is preserved anyway, in several cases better than before:

| dropped | survives | the note content I flagged |
|---|---|---|
| CAT-290 | CAT-382 | **kept** — the corpus-wide absence of any cost figure is in CAT-382's note. My guidance agreed with the ruling here. |
| CAT-323 | CAT-205 | **kept** — CAT-205's note carries the denominator prohibition, the 28, and the nine rejected models as the only negative control. |
| CAT-359 | CAT-217 | **improved** — CAT-217's note gives the common-gene total *three* ways (21,958, 21,598 and 25,958) and identifies the 9.3-per-cent attachment as the source's own inconsistency between L39 and L90. CAT-359's note had two values and treated the attachment as settled, so my section 3 entry understated it: the correct outcome is the count and **neither** percentage. |
| CAT-367 | CAT-216 | **improved** — CAT-216's note states the like-for-like pair as 56 against 30 per cent disagreement, "not 44 against 30", which is the polarity warning in its strongest form. |
| CAT-378 | CAT-181 | **resolved** — CAT-181's *claim* names GENCODE release 41, so the missing-release absence I report in section 2 is answered and citable. Delete that item on merge. |
| CAT-379 | CAT-173 | **resolved** — CAT-173's *claim* carries the separate-set fact, so the reversibility point I flag in section 7 is citable. Best outcome in the range: the qualifier ends up in a claim, not a note. |
| CAT-362 | CAT-131 | **LOST** — CAT-131 keeps the 85 and 44 per cent figures, and its note records independence from both catalogues, but **nothing on CAT-131 carries CAT-362's "There is no ground truth: this is disagreement between two annotations, not error in either."** My section 3 entry therefore survives the drop and gets worse: after the merge the 44 per cent has no home for the qualifier that stops it reading as an error rate. Move it to CAT-131 before CAT-362 goes. |

**It also adds CAT-391, which is the claim my section 0 asks for — and it
contradicts the note I was asked to promote.** CAT-391 is written from the third
study's own lines (PMC4511015 L53, L55), not from CAT-346's account of it, and
its note says so: *"CAT-346 reports the result as no clear trend; what these
authors state is a small effect with one exception at the single-isoform end,
which is the opposite end of the range from where CAT-346 finds its loss. The
unit also differs: here genes are binned by their own annotated isoform count,
while CAT-346 bins transcripts by their gene's count, so the two must not be
pooled."*

Three consequences, and they strengthen the section 0 instruction rather than
retiring it:

1. **CAT-346's note mis-describes the third study.** Promoting its wording would
   have written "no clear downward trend" into a claim, which the third paper's
   own lines do not say. This is the failure mode the project memory names —
   writing a fix from a secondhand characterisation — occurring inside a note
   nobody had checked against the paper it describes. That note should be
   corrected or deleted, not promoted.
2. **The tally is still not two against two, and now cannot be stated at all.**
   The three results bin different units (CAT-346 bins transcripts by their
   gene's count; CAT-391 bins genes by their own count; CAT-347 tests sibling
   count against length and exon count), and CAT-391's note forbids pooling.
   **No chapter sentence may state a count of results on this question**, which
   is a stronger prohibition than "do not call it settled".
3. **My section 0 caveat about CAT-329's L59 is unaffected** and still
   unresolved: nothing in R.yml rules on whether that between-platform agreement
   finding belongs to this question.

**One further R.yml addition bears on this range.** CAT-392 is written on
PMC8969366 L85 and L89 to settle a statement that had been carried in CAT-218's
note "and scoped there as unanchored" — the same note-only defect this audit is
about, fixed the right way. It restricts CAT-355's comparison to genes common to
all three annotations and reports that the RT-PCR truth does not separate Ensembl
from the 2020 RefSeq while the microarray truth does. A writer using CAT-355's
"beat Ensembl against all three truths" needs CAT-392 beside it.

---

## Appendix B. Records per source

Promised in the header, because most independence findings are properties of a
paper rather than of a record: one promoted claim can fix every record in a row,
and one unfixed row breaks the same sentence as many times as it has records.

| doc_id | source (short) | records |
|---|---|---|
| PMC11543605 | the long-read consortium benchmark | **25** — CAT-281 to 293, 304 to 307, 321 to 326, 331, 382 |
| PMC6260756 | CHESS 1 | **7** — CAT-371 to 377 |
| PMC7849408 | transcriptional noise and quantification | **6** — CAT-341 to 345, 390 |
| PMC12047274 | evidence-driven annotation (manatee) | **6** — CAT-313 to 316, 335, 336 |
| PMC5848618 | the 2018 classifier and filter | **8** — CAT-308 to 312, 327, 328, 332 |
| PMC10614308 | CHESS 3 | **4** — CAT-378 to 381 |
| PMC8969366 | annotation choice and quantification | **4** — CAT-355, 356, 360, 361 |
| PMC4502323 | GENCODE against RefSeq | **4** — CAT-365 to 368 |
| PMC11087464 | isoform-detection methods assessment | **5** — CAT-299 to 303 |
| PMC4062061 | transcript choice and variant annotation | **3** — CAT-362 to 364 |
| bio_b55d14c66e9f | the context-aware quantifier | **3** — CAT-319, 320, 357 |
| PMC11093726 | the 2024 successor classifier | **3** — CAT-317, 318, 337 |
| PMC5435985 | the Arabidopsis transcriptome | **3** — CAT-349, 350, 389 |
| PMC4536314 | splicing from transcript quantification | **3** — CAT-352, 353, 354 |
| PMC8145802 | full-length isoform quantification | **3** — CAT-347, 348, 388 |
| bio_5ad22e916d23 | in-silico-mixture benchmark | **3** — CAT-296, 297, 298 |
| PMC11978509 | nanopore benchmark | **2** — CAT-329, 330 |
| PMC13040695 | PacBio benchmark | **2** — CAT-333, 334 |
| PMC4339237 | Ensembl/RefSeq/UCSC evaluation | **2** — CAT-358, 359 |
| PMC11701607 | GENCODE 2025 | **2** — CAT-383, 384 |
| PMC12047247 | the long-read-challenges review | **2** — CAT-386, 387 |
| six further sources | one record each | CAT-294, CAT-295, CAT-346, CAT-351, CAT-369, CAT-370 |

27 distinct sources, 106 records; the rows sum to 106.

The concentration is the repair plan: **the consortium row alone is a quarter of
the range**, and the single unrecorded fact that submissions came from groups
many of whom co-authored the report is note-only in seven of its records at
once.
