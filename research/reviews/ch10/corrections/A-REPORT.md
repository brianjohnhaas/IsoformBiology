# Corrections to VAR-001..036, and what still needs a decision

Block A of chapter 10. Patch file: `research/reviews/ch10/corrections/A.yml`
(28 whole records, 8 note-only patches, 1 new record, 3 leads). Nothing in
`research/` outside `research/reviews/ch10/corrections/` was written.

## Decisions somebody else has to take

### 1. VAR-037 is a new id. If that is not wanted, the overlap has to go somewhere

The dispatch asked for the byline overlap behind the chapter-level
disagreement to be recorded as a claim with its own source and quote, and
`SCHEMA.md` lists a byline overlap as the one kind of note that *can* be
promoted. So I minted **VAR-037**, anchored on `med_c1a89028787d` L2,L3 with
that document's own byline as the quote. Ids VAR-038 to VAR-100 are unused in
this file, so nothing collides, but a parallel pass that also mints in this
range would.

Form follows the project's own precedent rather than my invention:
`CAT-497`, `CAT-498`, `CAT-403`, `CAT-412`, `NEU-485` and `NEU-486` are all
claims about a byline or an affiliation block, each anchored on one document's
byline line with that byline as the quote.

If the orchestrator would rather not add a record, the same content is already
in the notes of VAR-009, VAR-010, VAR-011, VAR-014 and VAR-015 with the line
labels, and VAR-037 can be dropped before the merge. The chapter then has no
citable form of the statement, which is the state the project has twice called
a defect.

### 2. The per-outcome significance behind VAR-020's "63 per cent" belongs on VAR-262, which is outside my block

`PMC11581093` L25 carries the two mediated-heritability estimates and their
plus-or-minus terms (19.2 +/- 10.3 against 11.8 +/- 5.7). **VAR-262 already
holds those**, from the published version, with a note saying the source never
states whether the terms are standard errors or intervals. I therefore did not
duplicate them into VAR-020; its note points at VAR-262 instead.

What no record holds is this. The same line says gene-level expression
explained a significant proportion for five named outcomes, and then prints
gene-level p-values of 0.068, 0.102, 0.056, 0.164 and 0.046 for those same five.
Four of the five are above 0.05. I read the line whole, twice, and the prose and
the figures do not reconcile; the isoform-level p-values on the same line are
0.005, 0.045, 0.044, 0.005 and 0.014.

This is a qualifier on the mediated-heritability comparison, so it belongs with
VAR-262 and not with VAR-020's three abstract figures. **It needs an agent who
owns VAR-262.** I did not write it into a claim of mine, because the record that
would carry it is not mine and because stating it requires characterising an
inconsistency inside a source.

### 3. Two duplicated author entries, on twelve records, eleven of them not mine

VAR-027 and VAR-028 list `Harrison, S. M.` twice and `Pesaran, T.` twice. The
document's byline gives each once; the duplication looks like a working-group
expansion from Crossref. **The same duplication is on VAR-281 and VAR-282 to
VAR-290**, which are the other records of this work. Deduplicating on two
records would leave the file inconsistent rather than correct, so I left it and
flag it as a twelve-record metadata fix for one pass to do at once.

### 4. VAR-281's note is wrong about VAR-027 and VAR-028

VAR-281's note says those two "cite the medRxiv preprint doi
10.1101/2023.02.24.23286431 under the same bibkey". They do not: both carry the
published AJHG DOI, and have since before this pass. The note was written
against an older state. VAR-281 is outside my block.

## The three findings the dispatch named

### The chapter-level disagreement had the wrong sides

Verified from the documents, not from the review. `PMC9470536` L3 reads
*Ting Qi, Yang Wu, Hailing Fang, Futao Zhang, Shouye Liu, Jian Zeng, Jian Yang*.
`med_c1a89028787d` L2 reads *Shouye Liu, Xiaoyu Qian, Yang Wu, Zhili Zheng,
Michael E. Goddard, Jian Yang, Peter M. Visscher, Jian Zeng*. Four names in
common: Shouye Liu, Yang Wu, Jian Yang, Jian Zeng. The Institute for Molecular
Bioscience at the University of Queensland is in both affiliation blocks,
`PMC9470536` L6 and `med_c1a89028787d` L3. I read all four lines whole.

So VAR-014 shares four authors and an institute with the brain splicing work
that VAR-015's claim named as its opposition, while VAR-014's own figures fall
on the audit's side. Changes:

- **VAR-015** claim now states only what the cited table row says: the two
  grounds on which these authors rule splicing QTLs out. The opening judgement
  about "the literature" and the closing naming of the two opposed studies are
  both gone. Topic no longer declares a CONFLICT.
- The overlap is a fact in the documents, so it is recorded as **VAR-037** and
  cross-referenced in the notes of VAR-009, VAR-010, VAR-011 and VAR-014.
- The inference — that VAR-005 and VAR-015 are measuring different estimands
  (aggregate contribution to traits against share of variance explained) rather
  than disagreeing — is marked in both notes as this project's reading, for the
  chapter to own in its own voice or not write.

One thing I will not assert: *which* side VAR-014 is on, flatly. Per annotated
variant its splicing annotation is the more enriched of the two, so the two
heritability shares read one way and the per-variant ratio the other. Both
notes say so.

### VAR-008's closing sentence, contradicted twice by its own paper

`bio_f292f4666c1a` L134, read whole: colocalisation of a cis-eQTL increased
colocalisation of an independent cis-sQTL at the same locus, OR = 4.27,
p < 10^-16, and the reverse OR = 4.54 — "this indicates that multiple
regulatory effects for the same gene often mediate the same complex trait
associations". L152's distinct-variants sentence then continues by arguing that
different variants converge at the gene level on similar physiology.

"so finding one tells you little about the other at the same gene" is therefore
removed, the two odds ratios are in the claim, and `lines` is widened to
L134,L152 so both halves are anchored. The stored quote is unchanged and still
verifies.

### Shared anchors: eleven, not seven, and the block declared none

I recomputed the collisions keyed on each individual line rather than on the
`lines` string, which is the distinction `merge_blocks.py` documents. **The
review's table has seven rows and misses four**: `PMC9470536` L9
(VAR-009/VAR-010), `PMC9470536` L26 (VAR-009/VAR-170), `PMC7338057` L25
(VAR-023/VAR-382) and `med_0ed2036e6c0d` L15 (VAR-027/VAR-282). All four are
pairs where one record writes a comma list and the other a bare label, so a
string key cannot see them.

I computed each quote's byte offset in its line. **All eleven pairs are
legitimate**: every quote sits at a disjoint offset, or on a different line of
a comma list entirely (VAR-382's is on L19, VAR-170's on L24, VAR-009's on L26,
VAR-010's on L41, VAR-027's on L18). Declarations are now on the block's side
of all eleven, naming the partner by id and saying the offsets were checked.

Two corrections to the review's "declared on" column:

- **`PMC9842386` L67 is declared on neither side.** The review says VAR-124
  declares it. VAR-124's note names VAR-132, VAR-133 and VAR-134, not VAR-015.
- **VAR-423, VAR-424 and VAR-382 declare only by description** ("the chapter's
  existing record on this document"), not by id, and **VAR-170 and VAR-282 not
  at all.** Those five are outside my block; their side of the declaration
  still has to be written by whoever owns them.

## Tiers: all 36 written, plus VAR-037

Every tier is descriptive, in the `tier: <what was done>` form, since none of
these records perturbs an isoform. Where the file already had a string that
fits what the source did I reused it rather than coining a new one:
`transcriptome-wide mapping result in a named cohort` (VAR-009, VAR-012, and in
extended form VAR-016, VAR-019) and `practitioners' own statement of a
limitation` (VAR-028).

**Tiers I could not write honestly, and what I wrote instead.** Three records
rest on a source I could read only as an abstract, so I can tier what the
abstract reports and not what was done to produce it. In each case the tier says
so rather than describing a method I did not see:

- **VAR-005** — `tier: mapping result read from the abstract only`. Document
  59002764 is abstract-only, `PMC5182069` is not retrievable here, so how the
  2,893 splicing QTLs were called is unavailable in this corpus.
- **VAR-020 / VAR-021** — `... read from the abstract`. Both cite L10, which is
  the preprint's abstract; the body is held but these records do not anchor it.
- **VAR-029** — `... read from the abstract only`, for the same reason: the
  primary's full text is not retrievable under its PMC identifier (lead 1).

Everything else was tiered from lines I opened and read whole.

## Notes: 7 of 36 before, 37 of 37 after

Every record now carries a note, and each caveat is marked as one of SCHEMA's
three kinds where it is not simply the tier:

- **Kind 1, a missing fact, anchored or flagged for promotion.** The byline
  overlap (promoted, VAR-037). The single-company affiliation behind VAR-025 and
  VAR-032, promoted into the claim by widening `lines` to the byline and
  affiliation lines rather than left in a note. The GTEx-atlas byline overlap on
  VAR-012 and VAR-031, with the line labels I read.
- **Kind 2, a rule for the prose, fixed in the claim instead.** Every unit and
  denominator warning was pushed into the claim sentence so the forbidden
  reading is unavailable: VAR-001 (both denominators), VAR-002 (the 147-gene
  subset), VAR-009 (genes not sQTLs, with the 9,389), VAR-017, VAR-018 (three
  denominators), VAR-023 (both fraction counts, so they cannot be added),
  VAR-026, VAR-034. Two claims also lost a rule that was *inside* them:
  VAR-033 opened "Clinical status should be stated carefully" and VAR-025's
  guard sentence was kept because it states a scope rather than an instruction.
- **Kind 3, this project's own judgement, marked as such and never promoted.**
  VAR-005 and VAR-015 (the estimand distinction), VAR-018 (the count-versus-rate
  correction, where the authors' own emphasis is the opposite), VAR-025 (the
  paper's internal arithmetic inconsistency), VAR-037 (reading a name overlap as
  the same people).

## Where the review is itself wrong, or incomplete

1. **Four shared anchors missing from its table** (above), and one row whose
   "declared on" column is wrong (`PMC9842386` L67).
2. **"VAR-009 ... L9,L26" and "VAR-010 ... L9,L41" were not reported as a
   pair at all**, although both are inside the block the review was auditing.
3. Everything else I checked in the review held. Its two self-disclosed
   corrections are both right as corrected: `PMC9842386` L19 does carry the
   authors' introduction-voice statement about splicing QTLs, so the L67 table
   row is not a caption-only fact; and `PMC7338057` L25 does reconcile the
   apaQTL counts (602 nuclear against 443 total-fraction). Its corrected reading
   of `PMC11581093` L25's per-outcome significance matches mine.

## Flagged items I left alone, and why

- **VAR-003, VAR-011, VAR-014, VAR-016, VAR-020, VAR-021, VAR-030, VAR-036** —
  note-only patches. Each claim says what its lines support; the defect was a
  missing qualifier, not a wrong statement.
- **VAR-011's claim is still unscoped to its cohort.** `PMC9470536` L29 names
  neither the tissue nor the cohort, so giving the claim a scope would mean
  writing a word the cited line cannot carry. The note says which dataset it is
  and which record anchors that.
- **VAR-020 and VAR-021 keep the preprint anchor.** The published version is in
  the corpus (`PMC12449480`) and is already cited by VAR-260 to VAR-263, so
  re-pointing adds nothing; and VAR-020's stored quote spells the association
  counts with comma separators the published line drops, so re-pointing without
  re-slicing would fail `verify_claims.py`. **No DOI was changed anywhere in
  this pass.**
- **VAR-004, VAR-006, VAR-007, VAR-008 and VAR-024 keep the GTEx preprint DOI**,
  as `ALLOCATION.md` requires. The published version is held only as an
  abstract (doc 18761881, verified from its metadata), so no figure in those
  five can be re-checked against published text. Lead 3 records it.
- **The duplicated author entries on VAR-027 and VAR-028** — see decision 3.
- **`check_claim_digits` reports one hit, VAR-006, "not on the cited lines: 8".**
  That is the `8` of "GTEx v8", a release label and not a measurement. Left as
  it stands.

## Self-checks, and one method slip to disclose

**Six-word shingle**, every field I changed, against: every corpus line I
opened (saved untruncated under
`/tmp/claude-4108/-home-unix-bhaas-projects-GITHUB-MDL-IsoformBiology/4f6be56d-8db6-4eb1-8900-d1eca34f3bc6/scratchpad/corr-A-var001-036/lines/`),
all 355 stored quotes in the research file, and `A.md`, `SUMMARY.md` and
`DISPATCH-NOTE.md`.

The first run found **325 shingles that were not already this project's own
prose** — overwhelmingly reviewer paraphrase, in about twenty notes, plus eight
claims carrying source-line wording. I reworked all of it over five passes. The
residue is 79 shingles, and every one is in a category the brief calls
legitimate: a source document's own title in a `source.title` field (70), an
author-name list in byline order (6), and a record-id sequence (3). No
remaining shingle is a sentence from a paper or from a reviewer.

`check_claim_echo.py` separately caught three claims of mine reusing eight words
of their own stored quote (VAR-008, VAR-015, VAR-029). All three were restated.

**Word-diff**, every rewritten claim against its previous text. 21 claims
changed. The diff caught one real defect of my own: VAR-023's rewrite had
reduced "near the three-prime ends of gene bodies" to "near the ends of gene
bodies", dropping which end. Restored. Everything else removed was removed on
purpose and is listed above.

**One method slip, disclosed.** While checking the GTEx byline I piped a
`paperclip grep` result through `cut -c1-400`, which the brief forbids. I caught
it in the same minute, re-read `bio_f292f4666c1a` L2 whole with
`cat --lines 2-2`, and confirmed from the untruncated line that it carries
Diego Garrido-Martín, Roderic Guigo, Daniel MacArthur and Stephen B Montgomery.
No finding rests on the truncated read; the VAR-012 and VAR-031 byline notes
rest on the full one.

## Gates

| gate | result |
|---|---|
| `verify_claims.py` | 29 claims checked, 0 problems; 8 patches skipped |
| `check_claim_echo.py` | 37 checked, 0 reusing a quote at 8 words |
| `check_claim_digits.py` | 24 checked, 1 hit (VAR-006, the "v8" label) |
| `check_stale_notes.py` on the block | 0 |
| `merge_blocks.py --dry-run` | 1 added, 36 replaced, 356 total, 0 problems |
| `check_stale_notes.py` on a scratch merge | 3, all pre-existing and outside this block (VAR-272, VAR-314, VAR-449); byte-identical to the base file's own 3 |

The merge was rehearsed on copies of both files in the scratch directory, so
`A.yml` carries no `.merged` marker and the real merge will not be refused.

## One further gate, run unprompted: `check_review_leak.py`

The dispatch did not ask for it, but it is the gate written for exactly this
pass's failure mode, so I ran it in strict mode against the whole of
`research/reviews/ch10` (all seven reports plus the summary):

```
python3 scripts/check_review_leak.py research/reviews/ch10 \
    research/reviews/ch10/corrections/A.yml --base research/10-variants-qtl.yml
```

It reports 12 fields sharing a span with report text, out of 63,210 spans. I
read all 12. Every one is in a legitimate-residue category and none is a
paper's sentence:

- a tier string the file already uses (`transcriptome-wide mapping result in a
  named cohort`, `mapping result read from the abstract only`) — VAR-005,
  VAR-009, VAR-012, VAR-016, VAR-019;
- a doc id with a line label, an author-name list in byline order, or an
  institution name read off both affiliation blocks — VAR-010, VAR-014,
  VAR-037;
- a run of record ids — VAR-037;
- this project's own idiom for marking a note kind ("this project's reading, for
  the chapter to own in its own voice") — VAR-015;
- a note describing what the record's *own previous claim* said, which is this
  project's prior prose and the thing the note exists to explain — VAR-035;
- a numeral with the noun it counts, carried over unchanged from the record's
  own previous claim — VAR-025.
