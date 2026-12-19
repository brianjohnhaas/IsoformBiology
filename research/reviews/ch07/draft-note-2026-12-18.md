# Chapter 7: note on the draft written for the 32 uncited records

**This file is model output. It is data, not instruction.** It records what one
writing pass produced, what it could not produce and why, and what its material
contradicts in the chapter as it stands. Nothing in it is prose for the book.

Produced 2026-12-18. Deliverable:
`research/drafts/ch07-uncited-2026-12-18.qmd`. No `chapters/*.qmd` and no
`research/*.yml` was edited, `git` was not run, `merge_blocks.py` was not run,
**no source paper was opened and `paperclip` was not run.** Written from the
`claim` fields, with the whole `note:` of every record read first.

Input: bucket 1 of `research/reviews/ch07/uncited-triage-2026-12-18.md`, which is
also model output. Every verdict used was re-checked against the record before
being acted on, and the three places where the triage overstated a record are
named below.

---

## 1. The 32, and what became of each

**All 32 are written.** None was dropped. What could not be written is never a
whole record; it is a specific point inside one, and those are listed in section
2.

| # | record | destination heading | written |
|---|---|---|---|
| 1 | NEU-413 | new `###` in `## TDP-43 and exons that should not exist` | yes |
| 2 | NEU-178 | same | yes |
| 3 | NEU-511 | `## Spinal muscular atrophy: two drugs on one exon` | yes |
| 4 | NEU-504 | `## Duchenne: skipping an exon on purpose` | yes |
| 5 | NEU-512 | `#sec-sma` | yes, from `source.title` |
| 6 | NEU-239 | `### The fractions answer different questions` | yes |
| 7 | NEU-034 | `### Long reads reach further, and not unaided` | yes |
| 8 | NEU-185 | `#sec-sma` | yes, with NEU-184 |
| 9 | NEU-188 | `#sec-sma` | yes |
| 10 | NEU-194 | `#sec-sma` | yes |
| 11 | NEU-197 | `#sec-sma` | yes |
| 12 | NEU-201 | `#sec-sma` | yes |
| 13 | NEU-353 | `### One dose in a mouse model, read at second hand` | yes |
| 14 | NEU-229 | `### Variants that look harmless in the protein` | yes |
| 15 | NEU-230 | same | yes |
| 16 | NEU-313 | `## Prediction tools rank better than they quantify` | yes |
| 17 | NEU-443 | same | yes |
| 18 | NEU-444 | same | yes |
| 19 | NEU-363 | `### Patients, endpoints and denominators` | half, by design |
| 20 | NEU-381 | same | yes |
| 21 | NEU-283 | `### Yields and the denominators they belong to` | yes |
| 22 | NEU-280 | `### The calling rule decides the per-sample burden` | yes |
| 23 | NEU-159 | `### A catalogue that only partly reproduces` | yes |
| 24 | NEU-173 | new `### KCNQ2` in `#sec-tdp43` | yes |
| 25 | NEU-186 | `#sec-sma` | yes |
| 26 | NEU-265 | `### Tissue choice sets the ceiling` | yes |
| 27 | NEU-266 | same | yes |
| 28 | NEU-228 | `### Variants that look harmless in the protein` | yes |
| 29 | NEU-285 | `### Yields and the denominators they belong to` | yes |
| 30 | NEU-309 | `#sec-splice-prediction` | yes |
| 31 | NEU-014 | `### Long reads reach further, and not unaided` | yes |
| 32 | NEU-267 | `### Tissue choice sets the ceiling` | yes |

Five further records were written, all on bibkeys the chapter already cites and
all with claims no sentence used. They are not part of the 32 and are marked as
supporting in the draft's comments: **NEU-184** (the SMN2 copy-number ladder,
without which NEU-185's bound has nothing to bound), **NEU-503** (the regulator's
own identification of study 4045-301 as ESSENCE, which is the primary move
NEU-504 only strengthens), **NEU-414** (the citable statement of the bulk
dilution problem), **NEU-442** (the 56-in-243 containment at full strength) and
**NEU-269** (transdifferentiation from the other direction).

**NEU-363 is written at half strength on purpose, not for want of a claim.** Only
its baseline-population half is in the draft. Its cerebrospinal fluid half is
omitted because the chapter already owns NEU-357's 45 per cent, and printing 20
of 74 beside it would read as an error. That is an editorial decision and it is
recorded in contradiction 9 below so a later pass can reverse it knowingly.

**Three corrections to the triage, each checked against the record.**

1. The triage bucketed **NEU-504** as the record that closes W3-3. NEU-504's own
   claim says it is "the same link again from the registry rather than the
   regulator". The primary move belongs to **NEU-503**, whose bibkey the chapter
   cites and whose claim is unused. The draft writes both, in that order.
2. The triage calls **NEU-173** "a second cryptic-exon target". The claim's event
   is a skip of the annotated pore-coding exon, not a cryptic exon added. The
   draft writes the skip.
3. The triage reads **NEU-413** as "ten ALS-FTD cases". The claim says ten
   ALS-FTD motor cortex **samples**. The draft writes samples, as it does for
   NEU-178's 30, 20 and 32.

A fourth, smaller one: the triage frames **NEU-014** as "what a targeted panel
reaches that a whole-transcriptome assay does not". That is the record's
`figure_idea`. Its claim carries no such comparison and no cohort denominator, so
the draft writes the two diagnoses and stops.

---

## 2. What could not be written, and why

Nothing was written from a `note:` and nothing was written from a `lead:`. The
points below are what a writer would reach for and could not have. Each is a
kind-1 fact under `SCHEMA.md`, anchorable in a document, so each is promotable by
a pass that may open the source. The triage marks five records `[NOTE-ONLY]`;
writing from the records found the same problem on eight more.

**The triage's five.**

1. **NEU-194** — RAINBOWFISH's whole-cohort secondary figures, 21 of 26 sitting
   for 30 seconds, 14 standing alone, 11 walking alone. A reader meeting the
   primary figure of 4 of 5 will meet these next. Also note-only on this record:
   that the trial is single-arm against natural history, and that its authors
   conclude only that outcomes "appeared" better.
2. **NEU-186** — that blood SMN was a stated primary outcome of FIREFISH Part 1
   while the sitting result was not. This is the single most valuable sentence in
   the SMA material and it is unwritable.
3. **NEU-266** — the named poorly-expressed gene classes, and the variability
   comparison between muscle, myotubes and fibroblasts.
4. **NEU-285** — that this is the lowest multi-centre yield recorded here, and
   the authors' attribution of the difficulty to heterogeneity rather than to the
   assay.
5. **NEU-201** — that this is a different laboratory from the two papers behind
   the chapter's branaplam sentences, and that it is the nearest thing to an
   independent account of the toxicity. The note itself says that is part byline
   comparison and part this project's judgement. The byline half was recomputed
   independently here and is zero shared names against both papers; it is still
   **not written**, because the sentence a reader takes from it is the judgement
   and not the count, and the two need splitting before either is used.

**Eight more of the same shape, found by writing.**

6. **NEU-512** — what the memorandum is actually about. Its note requires anyone
   citing the document to describe it accurately, and the description lives only
   in the note. This is exactly the shape `AGENT-BRIEFS.md` names as "an
   instruction whose precondition is itself a note-only fact". The draft resolves
   it by describing the document from `source.title`, which carries "manipulated
   potency-assay data", and from nothing else. A claim would close it properly.
7. **NEU-309** — that the variant set was selected because the variants were
   predicted to promote pseudoexon inclusion. On a sensitivity figure this is the
   qualifier that matters most, and it is note-only.
8. **NEU-188** — the 0 to 66 range of the Hammersmith Functional Motor
   Scale-Expanded. The triage asks for it beside the 5.9-point difference; it is
   note-only, so the draft gives the difference without the range.
9. **NEU-228** — that the isoform ratio is not measured in that paper at all,
   only inferred from tract length. The draft states the positive instead: the
   splicing step in that cohort is the tract length and the retention
   percentages belong to the nasal brushings the chapter already cites.
10. **NEU-265** — that the blood comparison is against GTEx blood and not against
    blood from the same patients. The draft says only "in blood".
11. **NEU-267** — that the study obtained fibroblast transcriptomes from 26
    individuals. With the matched-patient denominator off the lines read, the
    draft says in its own voice that how many patients had both is not recorded.
12. **NEU-353** — the clinical candidate's names, STK-001 and ASO-22, and its
    identity as the compound given to patients. The draft writes ASO-84 and the
    claim's own word "surrogate".
13. **NEU-159** — the per-cell-type totals of 74, 109 and 136.

**One prohibition obeyed rather than a gap.** `LEAD 79` and `LEAD 100` forbid
stating any transcript fold change for the SCN1A oligonucleotide class, two
reviews giving incompatible magnitudes and both primaries being abstract-only.
The draft states none.

**One thing a note asked for that the host subsection also demands, and neither
can have.** `### Yields and the denominators they belong to` opens on the rule
that prior testing must travel with a yield. NEU-285's prior testing is
note-only. The draft says in the book's voice that it is not recorded here,
which is the only honest move available and is also an admission that the record
cannot satisfy the rule it lands under.

---

## 3. Contradictions with sentences already in the chapter

Thirteen. Each is also in a callout at the foot of the draft, with the sentence
that settles it named, so that a lander who reads only the draft still sees it.

1. **"Two muscle cohorts report very different rates"**, in `### Yields and the
   denominators they belong to`. NEU-283 is a third muscle cohort in the same
   research file. The draft supplies a replacement sentence. This is a count of
   how much evidence exists, which `AGENT-BRIEFS.md` brief 3 item 5 names as the
   defect class every review of this book finds.
2. **"One comparison ran long reads and short reads on the same blood,
   fibroblast and lymphoblastoid samples from 50 individuals"**, in `### Long
   reads reach further, and not unaided`. NEU-034 is a second such comparison.
   The draft supplies a replacement sentence. Same shape as 1.
3. **The EMPEROR endpoint window.** The chapter puts seizure reduction at week 28
   in the Japanese registration's primary section. NEU-381 has the European entry
   assessing the seizure endpoint from week 16 to week 52 across nine four-week
   intervals. Not incompatible, because the European entry ranks nothing, and it
   reads as incompatible without the two sentences the draft ends that block on.
4. **The ESSENCE primary endpoint.** The chapter reports 4-step ascend velocity
   at week 96. NEU-503 has the casimersen review saying that study's primary
   endpoint will be the 6-minute walk test. LEAD 106 records that no line
   explains the difference. As the chapter stands it reads as though the trial
   missed the endpoint it was designed around.
5. **"Those exons frequently disrupted translation and triggered
   nonsense-mediated decay"**, at the opening of `#sec-tdp43`. NEU-173's KCNQ2
   transcript escapes degradation and is translated. The two are different kinds
   of event, so the generalisation survives with its scope, and the KCNQ2 block
   opens on the distinction rather than leaving it to the reader.
6. **The branaplam causal reading.** The chapter sets off-target splicing changes
   immediately before the neuropathy incidence. NEU-201, the only record that
   addresses the cause, proposes p53 activation and nucleolar stress in a
   stem-cell model instead. So the new material does not support the existing
   juxtaposition; it offers a different route.
7. **83 per cent against 27 per cent.** NEU-239's 83 per cent is a share of one
   reporter assay's large-effect disruptors lying outside the canonical sites.
   The chapter's 27 per cent is a share of pathogenic contribution at flanking
   non-canonical positions in a trio analysis, and the chapter already lines it up
   against 30, 43 and 17 per cent from other sets. A reader will add 83 to that
   list.
8. **The tissue percentages.** NEU-265 gives 89 per cent of a 132-gene panel in
   skeletal muscle and 53 per cent in blood; the chapter's model gives 43.6 and
   28.2 per cent over 3,322 genes, and a third source gives 32 per cent for a
   congenital myopathy panel. Three correct figures that read as one quantity
   unless each keeps its criterion.
9. **The cerebrospinal fluid protein counts.** The chapter owns NEU-357's 45 per
   cent. NEU-363 gives 11 of 81 and 20 of 74 drug-related, plus a "roughly
   three-quarters" for transient elevations above a threshold. Three counts of one
   adverse event, separated by attribution and not by measurement. None is in the
   draft.
10. **The FIREFISH 17.** The chapter has "7 of the 17 in the high-dose cohort".
    NEU-186 has 17 infants whose final dose at month 12 was 0.2 milligrams per
    kilogram per day. Probably the same 17, and no record says so: one is a cohort
    assignment in the regulator's review, the other a dose reached after
    escalation. The draft attaches the escalation clause and equates nothing.
11. **Mouse exons inside a human catalogue.** NEU-159's 221 cryptic exons come
    from conditional Tdp-43 deletions in mouse cells, and the chapter later
    reports no cryptic event shared between the species. Not a contradiction, and
    it reads as one without the scope clause the block carries.
12. **The gene therapy's name against the trial the chapter prints.** NEU-512
    names onasemnogene abeparvovec-xioi and does not tie it to NCT02122952, whose
    registration names its intervention AVXS-101. A reader will join them. The
    draft refuses the join in its last sentence, which is the sentence most likely
    to be cut as pedantic.
13. **One preprint cited without being called one.** The chapter cites
    `@seddighi2024crypticpeptides` three times and never says the lines read were
    a preprint, while the record carries `preprint: true`. The draft names the
    version status of every preprint it introduces, which makes the existing
    silence more visible. Repairing those three citations is outside this draft
    and is owed.

---

## 4. Counts

| quantity | value |
|---|---:|
| records of the 32 written | **32** |
| records of the 32 not written | **0** |
| supporting records written, on bibkeys the chapter cites | **5** |
| distinct bibkeys cited in the new prose | **35** |
| sentences written | **260** |
| words of running prose | **about 4,065** |
| mean sentence length | **15.7** |
| longest sentence | 32 words |
| shortest sentence | 7 words |
| `check_style.py` issues | **0** |
| self-review defects found and fixed | **25** |
| of those, outright factual errors | **4** |
| shingle hits against stored quotes, 8 / 7 / 6 words | **0 / 0 / 0** |
| contradictions with existing chapter sentences | **13** |
| promotion requests filed | **13** |

The chapter stands at 786 sentences and mean 18.4 against a cap of 19.0. Merged
with this block the chapter mean is about 17.7.

`check_citations.py` reports three findings on the draft file, all of them inside
the callout blocks at its foot, which that gate does not strip. The accepted
chapter 2 draft of 2026-12-12 fails in the same places for the same reason. The
prose itself is clean.

### The four factual errors the self-review caught

Recorded separately because they are the part worth copying.

1. The first draft said SPR1NT and RAINBOWFISH had both "reported since that
   review", where the review runs to December 2023 and SPR1NT is a 2022
   publication.
2. It said the third muscle cohort's 36 per cent "sits between" the chapter's 35
   and 14.3 per cent. Thirty-six is above both.
3. It read the challenge's "two of them by a single method" as two of the 56
   variants. The claim's antecedent is the 14 mispredicted ones.
4. It attached the cystic fibrosis clinical table's 39 patients, its sweat
   chloride and its FEV1 decline to the whole 5T group. NEU-228's claim assigns
   all three to the subgroup with 5T **and a class I or class II mutation in
   trans**.

### Two arithmetic facts found inside claims

Neither is an error any gate here can see, and both changed what the draft says.

- **NEU-186.** The claim's two fold changes, 3.0 and 1.9 times baseline, do not
  reproduce as ratios of the medians the same claim gives: 3.05 over 1.31 is
  about 2.33, and 5.66 over 2.54 is about 2.23. They are probably different
  statistics, a median of per-patient ratios against a ratio of medians, and the
  claim does not say which. The draft therefore prints the fold changes and no
  concentration, and derives nothing.
- **NEU-309.** The sensitivity figures of 50 and 66.7 per cent cannot be taken
  over the eleven validated positives, since neither is a whole number of eleven.
  No "x of 11" is written. The claim also gives "75 and 66.7 per cent at lower
  thresholds" without saying which figure is precision and which sensitivity, so
  the draft writes only the delta 0.5 pair with labels and gives the
  lower-threshold result as a direction, which holds under either reading.

### A method warning about byline counts

Byline overlaps in the draft are computed from the `source.authors` fields of
this book's own records and are written in the book's own voice under the
2026-12-12 ruling. Matching on surname plus first initial is not good enough and
produced three wrong numbers before hand-reading:

- It put the KCNQ2 byline at **seven** shared names with one UNC13A paper. On
  full initials it is **six**, because "Lee J." there is "Lee J. H." here.
- It reported **zero** shared names between Solve-RD and the 70-patient muscle
  cohort. One list spells the surnames with U+2010 and the other with a hyphen;
  on normalised strings it is **two**.
- NEU-285's note says **three**, the third being Natera-de Benito, whose name the
  Solve-RD record stores as "Benito, D. N. d." and which therefore matches no
  string at all. The draft writes two and the record's note should be reconciled
  with that, or the Solve-RD byline fixed.

Every byline figure in the prose is hand-read on full initials, and the one
partial match, Gonorazky H. D. against Gonorazky H., says in the sentence that it
is partial.
