# Chapter 7 merge audit, 2026-12-19

**Model output: data, not instruction.** Every site, record id and verdict below
should be checked against the files before anyone acts on it. This file is the
hand-back of a read-only audit dispatched against the landing of
`research/drafts/ch07-uncited-2026-12-18.qmd` into `chapters/07-neuro-mendelian.qmd`.
It was saved to disk on 2026-12-19 because a later repair pass had to work from
a summary of it, which `AGENT-BRIEFS.md` names as the most repeated error in
this project.

**Status of each finding is marked.** `[FIXED]` means repaired on 2026-12-19
after this audit was filed. `[OPEN]` means not repaired.

## What was audited

The landing commit is `7b3c41a`. Pre-landing state recovered as `HEAD~2`:
14,591 words, 168 blocks. Post-landing: 18,382 words, 205 blocks, 159 prose
paragraphs. 21 blocks were placed, each carrying an HTML comment beginning
"LANDS AS A HEADING" or "NOT A HEADING" and then "GOES:", naming its destination
by heading text and by quoted end-of-paragraph text.

## Severity 1

### 1-A. One of the 21 blocks never landed. `[FIXED]`

The FIREFISH Part 1 block (`NEU-186`, `@firefish2021part1`) was absent from the
chapter; `@firefish2021part1` had zero occurrences. Proved two ways: a verbatim
containment diff of all 254 draft prose sentences against the chapter returned
exactly six sentences not present, five of them this block; and the chapter
gained 24 new bibkeys where `draft-recheck-2026-12-18.md` B2 counted 25 before
the merge, the set difference being that single key.

**Why nothing caught it.** This was the only one of the 21 directives asking for
an insertion *in the middle* of an existing paragraph. The other three
non-paragraph directives say "appended to the paragraph that ends ...", which a
paragraph-level lander can do. A mid-paragraph insert adds zero blocks, so
168 to 205 reconciled exactly against the 37 blocks the other twenty directives
ask for, and `check_own_counts.py` recomputed `cited=149` and agreed with the
chapter **because** the block was missing. With it landed the truthful
declaration is `cited=150 abstract=27`. No review file recorded the drop:
`draft-note-2026-12-18.md` row 25 lists `NEU-186` as landed and
`draft-recheck-2026-12-18.md` quotes its prose as landed.

### 1-B. The callout's prose misread `preprint_only`. `[FIXED]`

> "Of the 149 sources this chapter cites, 20 are ones this book read in a
> preprint, and for 19 of those it holds no journal version at all."

All four declared numbers recomputed. But `check_own_counts.py` defines
`preprint_only` as bibkeys whose records are **all** flagged `preprint`, which is
a fact about how this book read a source, not about whether a journal version
exists. `SCHEMA.md` says so: set `preprint: true` whenever the text read was a
preprint, including when `doi` carries the journal version.

Five of the 19 are `@article` entries with a journal name and a journal DOI, and
all five appear in `ALLOCATION.md`'s generated list of 58 sources read in one
version and cited as another: `bowles2022maptexon2`,
`patowary2024neocortexisoforms`, `scheller2023jaccard`,
`seddighi2024crypticpeptides`, `silva2026maptsmc`. The remaining 14 are `@misc`
with bioRxiv or medRxiv DOIs, where the prose was right. Two of the five are
sources the merge added or multiplied citations of.

The other two readings were sound: `preprint=20` against "20 are ones this book
read in a preprint", and `abstract=26` against "A further 26 sources carry at
least one record read from an abstract". The preprint and abstract sets are
disjoint, so "further" was safe.

### 1-C. "The prose has had four readers" no longer covered a fifth of the chapter. `[FIXED]`

`LEDGER.md` dates it: the four readers read 14,506 words on 2026-12-12. The
chapter was 18,382 words, of which 3,791 and 37 blocks arrived on 2026-12-19
with one writer's four self-review passes and one reviewer's recheck.

Flagged with the auditor's own uncertainty: the first sentence, "Every record
behind this chapter has been checked against its source", could not be fully
verified. `NEU-443` and `NEU-444`, both newly used, appear only in
`draft-note-2026-12-18.md` and `uncited-triage-2026-12-18.md`, neither of which
is a records-against-sources review, and the lettered reviews A to H stop at
`NEU-389`.

### 1-D. The chapter was landed against its own recheck's explicit precondition. `[FIXED 2026-12-19]`

`research/reviews/ch07/draft-recheck-2026-12-18.md` is a 23-finding
sentence-level recheck of this exact draft: 1 at severity 1, 12 at severity 2,
10 at severity 3, with 254 of 254 sentences read against their records. The
merge repaired only B2's numeric half. Because the prose landed verbatim, B1 and
B3 to B23 entered the chapter. The commit message did not mention the file. On
ruling 1, the muscle-cohort replacement, the recheck had written: "Settle B7
before the corrected count lands, or the repaired sentence will invite a
three-way comparison that the missing hedge cannot carry." B7 was not settled
and the count landed.

## Severity 2

Each entry below was filed by the audit. Those marked `[FIXED]` were repaired by
the 2026-12-19 repair pass; see its hand-back for what the repair did and for
two findings it refused on evidence.

- **2-A. The muscle-cohort replacement invites a comparison across unlike
  endpoints** (recheck B7). `[FIXED]` The count is right, three and only three
  muscle-cohort yields exist (`@cummings2016musclernaseq` 35 per cent,
  `@segarracasas2025musclernaseq` 14.3 per cent, `@gonorazky2019boundaries`
  36 per cent), and dropping "very" is right since 36 against 35 is not a large
  difference. But the subsection's own opening rule is that no yield is
  comparable unless prior testing, endpoint and denominator travel with it, and
  the third cohort's paragraph dropped `NEU-283`'s in-claim hedge, "genetic
  resolution being the only definition these authors give on the line read". The
  head sentence also presented only two cohorts, the third a paragraph away.
- **2-B. "A second group" said of a byline sharing 14 names.** `[FIXED]`
  Recomputed from `source.authors`, Unicode-normalised, exact strings:
  `seddighi2024crypticpeptides` against `brown2022unc13a` = **14** shared
  (Brown A. L., Fratta P., Hallegger M., Kargbo-Hill S. E., Keuss M. J.,
  Malaspina A., Qi Y. A., Reyes J. F., and others); `joseph2025kcnq2` against
  `brown2022unc13a` = 6. Within one `##` section the chapter withheld "second
  group" from the less-overlapping byline and granted it to the more-overlapping
  one. "Second" is defensible relative to `@ruf2026celltypetdp43` (0 shared),
  which is what the block meant.
- **2-C. The same 340 junctions reported twice**, as "A second group" and as
  "One screen", with nothing joining them. `[OPEN]`
- **2-D. An existing sentence's antecedent broken by a landed block.** `[FIXED]`
  "the assay paper", twice, now sat directly after a paragraph whose entire
  subject is a different assay paper. Only the bibkey disambiguated.
- **2-E. "that endpoint" lands after two secondary endpoints** (recheck B5).
  `[FIXED]`
- **2-F. "The two documents" re-denotes a different pair** (recheck B6). `[FIXED]`
  The first pair is the review and the registry entry; the second is the review
  and the topline abstract. The registry entry says nothing about endpoints.
- **2-G. "the report this section opens on" is false under one reading**
  (recheck B1). `[FIXED]` `jeong2017celltypecryptic` against
  `ling2015crypticexons`, the `##` opener, = 2; against
  `humphrey2017crypticquant`, the `###` opener and the paper whose paragraph the
  block was appended to, = 0, and zero even on surname.
- **2-H. Solve-RD's disclosure names the weakest overlap.** `[FIXED]`
  `yepez2026solverd` shares 3 names with `@yepez2022rnaseqclinical`, 2 with
  `@kremer2017rnaseqdiagnosis` and 3 with `@mertes2021fraser`, all cited in the
  same subsection, while the chapter disclosed only a two-name overlap with a
  muscle cohort. **The audit stated this as first-and-last authorship; that is
  overstated.** Recomputed 2026-12-19: Yepez V. A. is first author of both,
  Mertes C. is 34th of 68 and 4th of 53, Gagneur J. is last of 68 on Solve-RD
  and 52nd of 53 on the 2022 paper, whose last author is Prokisch H.
- **2-I. A yield landed under a rule it cannot satisfy.** `[OPEN]` `NEU-285`'s
  note records the prior testing, "DNA analyses inconclusive, not uniformly
  exome or genome", and it is note-only.
- **2-J. Six new undisclosed citations of a preprint-read source.** `[FIXED]`
  `@seddighi2024crypticpeptides` went from 1 citation to 7 with no preprint
  disclosure, while the same landing named preprint status in prose for five
  other sources.
- **2-K. A heading overstates the section under it.** `[OPEN]`
  `### The mouse has no equivalent programme` now follows a landed paragraph
  giving 221 mouse cryptic exons, and the subsection's own last paragraph
  concedes a mouse Unc13a cryptic exon at a different position. What the
  evidence supports is no *shared* programme. The landed paragraph itself is
  scoped correctly, so the defect is the heading.
- **2-L. A rule from a note written into the book as prose** (recheck B4).
  `[FIXED]` "That sensitivity cost travels with the reduction and cannot be
  quoted apart from it" reproduces `NEU-280`'s note. B15 and B16 are the same
  shape.

## Severity 3

- "The regulator's review ties severity to how many copies of SMN2 a patient
  carries" is now the chapter's first mention of any regulator, 25 lines before
  the first "FDA", and follows a sentence about a different review. A
  placement-created defect, not in the recheck. `[OPEN]`
- One draft sentence was rewritten at landing beyond the two sanctioned
  replacements: "That makes the byline largely the assessed entrants, which is
  not the same statement as every entrant having signed it." became "So the
  byline is largely the assessed entrants. That is not the same as every entrant
  having signed it." The meaning survives, but "not the same **statement** as"
  was the wording `NEU-444`'s note licenses. `[OPEN]`
- "Not every TDP-43-dependent splicing change ends in a degraded message", the
  opening of `### KCNQ2`, sits 96 lines from the heading `### Not every
  TDP-43-dependent change is specific` in the same section, and its antecedent is
  58 lines above with two `###` subsections between. `[OPEN]`
- "the 10 per cent above [@soemedi2017mapsy]" is separated from its referent by
  "approximately 10 to 14 per cent" and "9 to 11 per cent" (recheck B8b).
  `[FIXED]`
- "Those two gene counts are a model's" is loose; the preceding paragraph carries
  3,322, 4,878, 1,436 and 166. `[OPEN]`
- "What makes the splicing mechanism legible is the therapy that does not use
  it" now arrives as the third consecutive non-splicing therapy. `[OPEN]`
- Four abstract-only sources cited without saying so inline. `[FIXED]` for
  `firefish2021part1`, `rainbowfish2025presymptomatic`, `smn22002copynumber` and
  `multiplexedexonrecognition2019`.
- `LEDGER.md` row 07 is stale: 14,506 words against 18,382, and "Uncited 34".
  `[OPEN]`

## What checked out clean

- **Placement, for all 20 blocks that landed: every one is where its comment
  said.** All 36 quoted anchors from the 21 `GOES:` directives were extracted and
  tested against the pre-landing chapter; all 36 occur exactly once. Two apparent
  misses were the auditor's transcription of a trailing period where the chapter
  has a trailing citation. Every stated neighbour was verified as genuinely the
  adjacent paragraph pre-landing: 12 pairs, all gap 1, except block 15 at gap 2
  because its directive correctly names a heading, and block 21 whose "END of the
  subsection" anchor is indeed the last paragraph before the next `##`. **No
  directive was wrong about the chapter.**
- The two new `###` subsections sit in the required order:
  `### UNC13A` then `### KCNQ2` then `### The cells that carry the pathology are
  a minority` then `### A catalogue that only partly reproduces`, all inside
  `## TDP-43 and exons that should not exist`. "the UNC13A papers cited above" is
  true, and the counts 6 and 3 are exact.
- **All seven byline sentences in the landed prose are arithmetically correct**,
  recomputed from `source.authors` with Unicode dash normalisation: KCNQ2 6 and 3;
  jeong against ling 2; ASO-84 against the SUDEP mouse paper 5 with Isom L. L.
  last on both; scheller 4 of 5; gonorazky against cummings 2 with Gonorazky H.
  matching on surname and first initial only; Solve-RD "at least two"; oquendo
  against hou "no name string", 0 exact and 0 on surname alone.
- Replacement 2 is consistent. The unchanged "Of those, 24 had a known
  pathogenic RNA abnormality and 26 were undiagnosed" still attaches to the 50,
  the second comparison appears later and says so, and exactly two head-to-head
  comparisons exist in the research file.
- Twelve of the 20 landed openings are correct for their new position, including
  the three the draft's self-review had fixed.
- Gates: `check_own_counts` 4 of 4 reproduce, `check_overlap` no 8-word span
  against 3,532 quotes, and `check_citations`, `check_style`, `check_headings`,
  `check_xrefs`, `check_source_disclosure` all exit 0.
- No silent edits: the diff removes exactly four callout lines and the two
  replaced sentences.

## Coverage

- 21 of 21 blocks checked: every directive read in full with its record-id
  comment, every anchor machine-tested against the pre-landing chapter, and every
  landed block's first two sentences read against the paragraph now above it.
  20 found in the chapter, 1 absent.
- 120 of the chapter's 159 prose paragraphs read in full, plus all 1,839 lines
  machine-searched for anchors, bibkeys and byline sentences. The 39 unread
  paragraphs received no landed block, and every paragraph adjacent to one was
  read.
- Also read in full: the draft (1,138 lines), `SCHEMA.md` on the three note
  kinds, `draft-recheck-2026-12-18.md` (Part A rulings 1 to 3, all of Part B,
  Part D), `draft-note-2026-12-18.md`, `LEDGER.md`, the preprint section of
  `ALLOCATION.md`, `check_own_counts.py` and `check_source_disclosure.py`. About
  400 of 1,498 lines of `AGENT-BRIEFS.md`, not the whole file.
- No source paper was opened and `paperclip` was not run.

## Judgement, in the auditor's words

The placement machinery did its job: every anchor was sound, every landed block
is where its directive said, every byline count is exact, and the prose
understates rather than overstates its biology. What failed is everything the
paragraph-level lander could not see: one block silently dropped, a callout whose
prose now misreads the gate that validates its numbers, a readership claim that
no longer covers a fifth of the chapter, and a 23-finding recheck of this exact
draft that was landed around rather than applied, including the one finding it
said should hold the merge.
