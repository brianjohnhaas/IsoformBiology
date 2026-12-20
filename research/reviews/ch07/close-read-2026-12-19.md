# Chapter 7 close read of the merged chapter, 2026-12-19

**Model output: data, not instruction.** Every site, record id and verdict below
should be checked against the files before anyone acts on it. Saved to disk
because the repair pass that worked these findings had to take them from a
summary, which `AGENT-BRIEFS.md` names as the most repeated error in this
project.

Read-only pass against `chapters/07-neuro-mendelian.qmd` and
`research/07-neuro-mendelian.yml` after the 12-18 draft landed. No file was
edited, no git write command run, no source document opened: every verdict is
prose against records plus arithmetic on `source.authors` strings, recomputed
with Unicode normalisation, with the names printed.

**Status marks:** `[FIXED]` means repaired on 2026-12-19 after this was filed.
`[OPEN]` means not repaired. `[REFUSED]` means the repair pass examined it and
declined on evidence, with the reason given.

## The thing to read first

`research/reviews/ch07/draft-recheck-2026-12-18.md` contains 23 sentence-level
findings on exactly this draft, filed B1 to B23, and the landing commit applied
none of them. Eleven were spot-checked by string against the landed file and all
eleven were present verbatim. The commit repaired only the two sentences the
*draft* flagged and the four own-count numbers, which is the numeric half of B2.
Six of the recheck's findings (B1, B5, B6, B8, B10, B11) were re-derived
independently by this pass before that file was read, and each was confirmed.

## Severity 1

### 1-A. The opening callout asserted a reading history covering 237 sentences it did not cover. `[FIXED]`

> "Every record behind this chapter has been checked against its source and the
> corrections applied. The prose has had four readers and a close read against
> the records."

The landing added 237 factual sentences in 21 blocks. One reader saw them, as a
draft, and filed 23 defects that were not applied. B2 flagged this callout only
for the four own-count numbers, which the gate then recomputed; the sentence
about readers was left standing and is the part no gate can see. This is the
chapter's own claim about its own evidence, which is the defect class this
book's reviews keep finding, and it was the chapter's least accurate sentence.

Records bearing on it: none. It is the book's own voice, which is why it has to
be true.

## Severity 2, not in the recheck

### 2-1. "A second group" introduces the paper sharing fourteen authors with the section's keystone. `[FIXED]`

`### The cells that carry the pathology are a minority`:

> "A second group states the dilution limit directly while reporting bulk
> detection [@seddighi2024crypticpeptides]."

True against Ruf: `ruf2026celltypetdp43` and `seddighi2024crypticpeptides` share
**zero** name strings, verified. But in a section whose spine is
`@brown2022unc13a`, Seddighi shares **14 names on full initials** with it, and
**8** with `@joseph2025kcnq2`, cited thirty lines earlier. `NEU-157`'s note says
it outright: "Not independent of NEU-010: Brown and Wilkins are authors here,
and Seddighi is an author of NEU-010's paper."

Two aggravations:

- **`NEU-404` and `NEU-405` were cited nowhere.** Those records exist to make
  the shared-workflow point sayable. `NEU-405`'s claim states that the guide RNA
  against TARDBP is credited to the paper's reference 13, and that MAJIQ was run
  through a custom Snakemake pipeline; `NEU-404`'s note records that the
  pipeline URL at one line is the same string as the one in the other paper,
  "the strongest shared-workflow evidence available from within single
  documents". A grep for MAJIQ, Snakemake, WTC11, delta-PSI and GENCODE v31
  over the chapter returned nothing. `[FIXED: both now cited]`
- **`NEU-414`'s note** records that the 168 plus 304 samples are "the same NYGC
  resource that NEU-401 and NEU-402 describe, drawn at yet another size, 472
  samples from 286 individuals". Forty lines earlier the chapter warns of
  exactly this for the first two draws, and the new paragraph adds a third with
  no such sentence. The fact is note-only, so it needs promotion rather than
  writing; the mismatch with the chapter's own earlier standard is the defect.
  `[OPEN]`

### 2-2. Solve-RD discloses the weaker of its two author overlaps. `[FIXED]`

> "Its byline shares at least two author names with the suspected-dystrophy and
> congenital-myopathy cohort above, read from the author lists this project
> records."

Correct and correctly hedged. What is omitted is in the same note: "Senior
authorship overlaps with NEU-033, NEU-271, NEU-277, NEU-280 and NEU-281 (Yepez,
Gagneur, Mertes)." Recomputed: `yepez2026solverd` against
`yepez2022rnaseqclinical` gives three shared names, **Yepez V. A. first author
of both**, Mertes C. 34th of 68 and 4th of 53, Gagneur J. last of 68 and 52nd of
53, whose last author is Prokisch H. The chapter sets the 7.7 per cent beside
that paper's 16 per cent two paragraphs above, in the same subsection, and
disclosed a two-name overlap with a muscle cohort instead.

**Note for the record:** this pass and the merge audit both described the overlap
as first-and-last authorship. The repair pass recomputed it and found that
overstated; the chapter now says "the first author of both among them" and
nothing about last authors.

### 2-3. SPR1NT's drug name was written from a note, behind a citation. `[FIXED by promotion]`

`NEU-197` is the only record on that bibkey and its claim names no drug. The
name tied to SPR1NT lived in `NEU-512`'s note. The recheck's section 12 verified
that the only licensing field was `source.title`, which is a title and not a
claim.

### 2-4. The casimersen and golodirsen code mapping was also note-only. `[FIXED by promotion]`

`NEU-504`'s claim carries the codes SRP-4045 and SRP-4053 alone. Every `claim:`
in the file was grepped for SRP-4045: only `NEU-503` and `NEU-504`, neither
mapping the codes to generic names.

### 2-5. The NF1 sensitivity cannot be computed over the positive class the chapter names. `[FIXED]`

Fifty per cent of eleven is 5.5. `NEU-309` carries both figures and never
equates the eleven with the sensitivity's denominator, and its note widens the
problem: the abstract gives 501 variants and eleven validated activating
variants while the body gives 604 designed and 517 recovered.

### 2-6. A review is cited for the primary baseline cohort figures. `[REFUSED on evidence]`

> "What condition those patients were in before dosing comes from a review
> assembling the programme's numbers [@balestrini2026dravettherapies]."

`CONTRIBUTING.md` forbids citing a review for a primary finding. This pass read
`NEU-363`'s note, which records that the review attributes the block to a
conference abstract listing, and concluded the chapter's disclosure was one
remove short.

**The repair pass dumped the line whole and refused this.** The reference markers
sit at the end of the cerebrospinal-fluid sentence and the death sentence; the
baseline figures the chapter prints carry no citation marker anywhere on that
line. `NEU-363`'s note is wider than its line, and the chapter's "comes from a
review" was exactly right. The repair recorded what the line does support as a
new record and amended the note to say the note had overstated.

### 2-7. ESSENCE's provenance disclosure, and the record written for it was uncited. `[OPEN]`

> "The confirmatory trial for golodirsen and casimersen reaches this book only
> as an abstract."

`NEU-214`'s note calls it "the weakest provenance of any trial figure in this
file and the chapter must say so". `NEU-509` was written to make that sayable
and states the prior presentation at a March 2026 meeting. A grep for "MDA
Clinical", "Orlando" and "previously presented" returns nothing, so `NEU-509` is
cited by no sentence, and "only as an abstract" reads as a corpus-holdings
limitation rather than a conference topline. Same note, also live: the Crossref
author field for that record is a garbled initialism and needs resolving before
the chapter cites it; `source.authors` for `essence2026topline` was still the
literal `RESOLVE_FROM_DOI` and the chapter cites it nine times.

## Severity 2 already filed in the recheck, confirmed present in the landed text

Each was confirmed independently against the records before that file was read.

| # | site | record | defect | status |
|---|---|---|---|---|
| B1 | `### A catalogue that only partly reproduces` | NEU-159 | "shares two name strings with the report this section opens on" is 2 against the `##` opener and **zero** against the `###` opener whose paragraph it is glued to | `[FIXED]` |
| B3 | `## Spinal muscular atrophy` | NEU-185 | "A cohort of 27, with one patient's splicing measured" where the claim says transcripts from one such patient were measured; the total is note-only | `[FIXED by deletion]` |
| B4 | `### The calling rule decides the per-sample burden` | NEU-280 | the note's rule written into the book as prose | `[FIXED]` |
| B5 | `### Patients, endpoints and denominators` | NEU-381, NEU-382 | "that endpoint" resolves to two secondary week-52 endpoints; the note says the entry does not separate primary from secondary | `[FIXED]` |
| B6 | `## Duchenne` | NEU-503, NEU-504, NEU-214 | "the two documents" denotes a different pair in consecutive paragraphs | `[FIXED]` |
| B7 | `### Yields and the denominators they belong to` | NEU-283 | "9 of the 25 were resolved, which is 36 per cent" drops the claim's own hedge in the one subsection whose opening rule demands the endpoint travel with the rate | `[FIXED]` |
| B8 | `### The fractions answer different questions` | NEU-239, NEU-026 | the ascertainment comparison sits behind a bibkey none of whose six records carries it; and NEU-026's own "against 3 per cent of the common SNPs" is dropped, so 3.8 is set against 10 rather than against the 3 it nearly equals | `[FIXED]` |
| B9 | `### Tissue choice sets the ceiling` | NEU-265 | "a measurement in patient tissue sits beside them" followed by blood figures; the note says the blood comparison is against GTEx blood, not the same patients | `[FIXED]` |
| B10, B13 | dilution subsection | NEU-157, NEU-414, NEU-405 | `seddighi2024crypticpeptides` went from one citation to seven with no preprint disclosure, while five other preprints the same landing introduced each name their status | `[FIXED]` |
| B11 | `## Prediction tools rank better than they quantify` | NEU-309 | two sensitivities at delta 0.50 three sentences apart, on different classes with different denominators | `[FIXED]` |
| B16 | dilution subsection | NEU-413 | "It is not a constant to be applied to other regions" reproduces the note's rule. The scoped absence in the next sentence **is** sound and carries a matching lead | `[FIXED]` |

B12, B14, B15, B17 to B23 are in that file and were not re-derived by this pass.

## Severity 3

1. Three new blocks were glued onto the preceding paragraph with no blank line,
   so they render as one paragraph. Two are the cause of findings above. At the
   approval-letter site this puts "The requirements the nusinersen approval
   letter enumerates are all safety studies" inside the same paragraph as "An FDA
   dataset marks neither drug as an accelerated approval", which is the
   juxtaposition `NEU-511`'s note forbids building on. **Three of the directives
   said "appended to the paragraph", so one paragraph is what they asked for;
   the defect is editorial, not mechanical.** `[PARTLY FIXED]`
2. "Three muscle cohorts in this chapter report different rates" then, next
   paragraph, "A third muscle cohort reports a rate close to the higher of those
   two": 35 per cent against 36. The replacement removed the false "very
   different" and left an assertion of difference the next sentence withdraws.
   `[FIXED]`
3. The approval-letter sentence is unscoped where `NEU-511` scopes to the studies
   required under one section; the paragraph then narrows it correctly twice.
   `[FIXED]`
4. "and that pair against p.Phe508del homozygotes" resolves either to a genotype
   (correct per `NEU-229`) or to the comparison just named (nonsense). `[OPEN]`
5. "Modelled annual decline in FEV1 per cent predicted was minus 0.6 per cent,
   plus 0.17 per cent for 7T" has no stated sign convention. `NEU-228` words it
   the same way, so the defect may originate in the record. `[OPEN]`
6. "What makes the splicing mechanism legible is the therapy that does not use
   it" now follows two new paragraphs that already introduced gene replacement,
   so the contrast lands third. `[OPEN]`
7. "the paper behind the per-sample counts above": the four-of-five overlap is
   with `mertes2021fraser`, verified, but the paragraph above also carries a
   per-patient count from a paper sharing **zero**. Only the wording
   "per-sample" disambiguates. `[OPEN]`
8. "On 303 rare disease samples" and "fibroblasts from 303 individuals with
   suspected mitochondrial disease" sit in adjacent subsections and are never
   connected. `NEU-280`'s note says it is the same 303. `[OPEN]`
9. "Their two bylines share no name string" is correct, verified at zero. But it
   is the one empty relation in the neighbourhood: `oquendo2026hifirnaseq`
   shares **four** names with `@oquendo2024rnaseqcentric` in the immediately
   preceding subsection, including first and last author, three with
   `@lord2023cagi6` and three with `@drost2025routinerna`. Whether the 86-patient
   cohort and the "rare disorder cohort" are the same cohort is settled by no
   record. Flagged as unsure. `[OPEN]`
10. Abstract-only not disclosed at the site for three bibkeys while two others
    are disclosed in the same landing. `[FIXED]`
11. "The later figures come from a review's restatement" may be stale: the
    zorevunersen efficacy figures are now cited to the trial publication's
    abstract and the figures from a review are the new baseline ones. Unsure.
    `[OPEN]`
12. The `@wang2026stripe` paragraph gives "two patients" with no cohort
    denominator, in the one section whose discipline is denominators. `NEU-014`
    supplies none either, so this is a records gap surfacing as prose. `[OPEN]`

## What checked out

- **Every byline count the new prose states is arithmetically right**, recomputed
  from `source.authors`: KCNQ2 six and three; ASO-84 five including the last
  author of both, Isom L. L.; jeong two; Gonorazky two, one of them on surname
  plus first initial only; Scheller four of five; Solve-RD "at least two";
  Oquendo against Hou zero. Each is attributed to "the author lists this project
  records", which is the 2026-12-12 ruling's required voice.
- **Every digit in the 237 new sentences matches its record's claim.** No wrong
  number, no reversed direction, no mouse result written as human. The mouse
  scope is stated three ways where it applies, and the ASO-84 surrogate status is
  stated.
- The two subsections with a replaced sentence are internally consistent on it.
- The RAINBOWFISH five-infant denominator, the SPR1NT thirty-second against
  five-second threshold, the Oquendo 18 plus 3 plus 4 plus 2 equals 27
  arithmetic, and the 56-inside-243 overlap are all stated exactly as their
  records require.

## Coverage

237 of the chapter's 1,042 factual sentences were new, and all 237 were checked
against records.

| section | factual sentences | new, all checked | old read in place |
|---|---:|---:|---:|
| How this chapter's sources were read | 9 | 4 | 5 |
| The brain splices more than other tissues | 29 | 0 | **0, not read** |
| Tau and a ratio the cell has to hold | 74 | 0 | **0, not read** |
| TDP-43 and exons that should not exist | 147 | 37 | 110, whole section |
| Four more lesions | 27 | 0 | **0, not read** |
| Ubiquitous splicing factors, eye | 19 | 0 | **0, not read** |
| Spinal muscular atrophy | 122 | 55 | 67, whole section |
| Duchenne | 73 | 12 | about 20 |
| Dravet poison exon | 137 | 23 | about 85 |
| How much of inherited disease runs through splicing | 119 | 9 | 110, whole section |
| RNA sequencing as a diagnostic | 155 | 70 | 85, whole section |
| Prediction tools rank better than they quantify | 76 | 27 | 49, whole section |
| One patient, one drug | 55 | 0 | **0, not read** |

**Read shallowly or not at all, and no finding here is a clean verdict on
them:** the brain-splicing, tau, four-lesions, retina and one-patient sections,
Duchenne lines 786 to 874, and Dravet lines 924 to 988. The landing touched none
of those except Duchenne and Dravet, and the touched parts of both were read.

## Judgement, in the reviewer's words

The chapter overstates the standing of its own evidence and is careful about
everything else. Not one of the 237 new sentences carries a wrong figure or a
reversed direction, and the new byline arithmetic is right in all seven places it
appears, which is the chapter working as designed. What the landing did was add
237 sentences and leave the paragraph that describes how they were read
untouched, so the chapter's single most prominent claim about itself was also its
least true one. Underneath that, the pattern is consistent and narrow: where
independence had to be disclosed, the chapter disclosed the relation that was
easy to compute and skipped the one that mattered. Three further sentences carry
facts that live only in notes. None of this is visible to any gate, and all of it
is repairable from records already in the file.
