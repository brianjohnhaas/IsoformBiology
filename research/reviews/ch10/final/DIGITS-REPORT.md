# Chapter 10 closeout: the digits gate and the stale-note gate

Block file: `research/reviews/ch10/final/DIGITS.yml` (51 records: 34 whole records, 15
note-only patches, 2 new records). `research/10-variants-qtl.yml` was not edited; its md5 is
`089eed77822a6e0a7665546b0580f345` before and after this pass.

## Counts

| gate | before | after (on the merged scratch copy) |
|---|---|---|
| `check_claim_digits.py` | 277 checked, **36** flagged | 278 checked, **16** flagged |
| `check_stale_notes.py` | **5** sentences | **4** sentences, all four false positives (below) |
| `check_claim_echo.py` | 0 | 0 |
| `verify_claims.py` | not run on the base by this pass | 0 problems on the block (51); 0 problems on the merged copy (366) |
| one-sided shared-anchor declarations | 5 | 0 |

Every figure in that table was re-run against the final build of `DIGITS.yml`, after the
last round of note edits, not against an earlier one. The merged-copy figures come from
merging the block onto a scratch copy of the research file in
`scratchpad/ch10-final/mergetest/` and running the gates there against a scratch tree
that holds the other eleven research files unchanged, so the cross-file id resolution in
`check_stale_notes.py` sees VAR-038 and VAR-039. The real block carries no `.merged`
marker, so the orchestrator's merge will not be refused.

The residual is predicted, not accidental: `VAR-006 VAR-007 VAR-008 VAR-118 VAR-149
VAR-158 VAR-159 VAR-161 VAR-162 VAR-163 VAR-184` (version labels), `VAR-299 VAR-425`
(figures written as words), `VAR-413 VAR-414` (figures fused by table extraction) and
`VAR-360` (arithmetic the claim already owns). I predicted **seventeen** and got sixteen,
and the difference is itself a finding, recorded under B below: **VAR-106 fell silent for
the wrong reason.** Widening it to L16 for the 373-donor panel also brought in that
line's bibliography marker `[7]`, which is the only boundary-clean `7` on any line
VAR-106 now cites, so the gate is satisfied by a reference number while the figure the
claim means — the seven exon-level cis-eQTLs — is still only the word "seven" on L30.
Nothing in the record is wrong; the gate's silence about it is an accident, and
**reference markers in `[n]` form are a third blind spot in the digits gate**, alongside
the two below. `check_stale_notes.py` already strips `references? \d+`; this gate does
not.

Every other widening and every figure substitution was checked for the reason it
matched, not just for the fact that it matched: for each of the twenty-nine
record-and-figure pairs I reread the added line and confirmed the figure occurs there in
the quantity the claim means (the 2,865 in "RNA-seq data of 2,865 samples", the 50 in
"the expression levels of 50 genes", and so on). All twenty-nine are sound.

## Why the digit count read the way it did

`verify_claims.fetch()` used to hand this gate one line either side of every cited
line, so a figure on an uncited neighbour counted as anchored. With `pad=False` the
question became the right one. I re-tested each of the 36 with `pad=True` to tell the two cases apart. **Fourteen of
the missing tokens, across thirteen records, were in the padding**: VAR-007, VAR-008,
VAR-149 and VAR-162 (the `8` of v8), VAR-106 (373 and 7), VAR-233 (27), VAR-268 (16),
VAR-269 (37), VAR-295 (58), VAR-299 (11), VAR-314 (1909), VAR-342 (87) and VAR-425 (6).
Those are the records the old padded gate let through. The figure is not worth much on
its own, though: in four of the thirteen the padded line that supplied the match is a
figure legend — VAR-233's at L45, VAR-268's and VAR-269's at L47, VAR-295's at L34 —
which SCHEMA.md will not take as the only anchor anyway, so widening to the padded line
would have been the wrong fix in those four. The remaining tokens were further away in
the document, or were never digits at all.

Two further things made the gate's report wider than the real defect, and both are
reported here rather than fixed, because they are properties of the gate:

- **Table extraction fuses adjacent cells into one digit string.** In
  `fda_d5245f767e6b` L194 a table row renders as `Not Detected28091811` and L199 as
  `Total1352675280`. The figures 809, 840 and 5,280 are on the cited lines; the gate
  cannot see them because `present()` requires a digit boundary and the neighbouring
  cell supplies a digit. Same cause as the footnote marker in `1809 calculated as 35
  samples x 24 fusion outcomes/sample`, where the leading `1` is a footnote number.
- **The gate's haystack includes the reader's own output.** `_read_line` returns
  `paperclip cat`'s stdout whole, so the `L<n>: ` label and the trailing
  `[N more lines not shown] cat --full ...` hint are part of the text every figure is
  tested against. A claim figure equal to that N would pass on any line of that
  document. Not exploited here; worth closing.

## The 36, by outcome

### A. The figure is a version label, not a number (11 records, left as they are)

`VAR-006 VAR-007 VAR-008 VAR-118 VAR-149 VAR-158 VAR-159 VAR-161 VAR-162 VAR-184`
are flagged for `8`, which in every case is the `8` of **GTEx v8** and the only
occurrence of that token in the claim. `VAR-163` is flagged for `7`, the `7` of
**GTEx v7**. I checked each claim for a second occurrence of the token; there is none.
These eleven will be reported for ever and should be.

### B. The figure is on the cited line, written as a word (3 records, left as they are)

- **VAR-106**, `7`: `PMC5695635` L30 reads "detect seven significant cis-eQTLs driven
  by a single shared causal variant (18.4%)".
- **VAR-299**, `11` and `18`: `PMC12954937` L10 reads "Eighteen variants became
  diagnostic" and "Eleven variants were downgraded to likely benign".
- **VAR-425**, `6`: `PMC6769558` L24 reads "In six of these cases fusions ... were only
  detectable with low abundance of transcripts".

VAR-106 is in this class and no longer reports, for the accidental reason given above.
Treat it as still belonging here: its `7` is the word "seven" on L30, and the token the
gate finds is a reference marker on L16.

I did not respell these as words to quiet the gate. The gate's own docstring names
word-form as an expected non-finding.

### C. The figure is on the cited line but fused by table extraction (2 records, left)

- **VAR-413**, `5,280`: on L199 inside `Total1352675280` (Total | 13 | 5267 | 5280).
- **VAR-414**, `809` and `840`: on L194 inside `Not Detected28091811` and
  `Total27813840`, and 809 again on L195 inside `1809 calculated as ...`.

### D. The figure is the book's own arithmetic and the claim already says so (1 record)

- **VAR-360**, `96.1`: the claim ends "four shares that do not account for the whole of
  the 606: added up, on this record's own arithmetic, they come to 96.1 per cent."
  63.7 + 15.2 + 14.4 + 2.8 = 96.1. Nothing to do.

### E. `lines:` widened to the line that carries the figure (17 records)

Every added line was read whole before it was cited, every one is body prose, and in
four cases I rejected a nearer caption because SCHEMA.md does not allow a caption to
stand as the only anchor for a fact.

| record | lines | figure | line added | note |
|---|---|---|---|---|
| VAR-106 | L17,L30 -> L16,L17,L30 | 373 | `PMC5695635` L16 | the Geuvadis panel and the five resolutions |
| VAR-170 | L24,L26 -> L22,L24,L26 | 2,865 | `PMC9470536` L22 | methods statement of samples and donors |
| VAR-179 | L39 -> L19,L39 | 731 | `PMC11291278` L19 | caption at L20 rejected |
| VAR-186 | L67 -> L24,L67 | 12,794 | `PMC9470536` L24 | caption at L30 rejected |
| VAR-213 | L50 -> L28,L50 | 599 | `bio_523946b16c12` L28 | |
| VAR-215 | L53 -> L28,L53 | 599 | `bio_523946b16c12` L28 | |
| VAR-233 | L46 -> L44,L46 | 27 traits | `med_c1a89028787d` L44 | Fig. 5 caption at L45 rejected |
| VAR-268 | L48 -> L44,L48 | 16 tissues | `PMC10589627` L44 | Fig. 1 legend at L47 rejected |
| VAR-269 | L46,L48 -> L44,L46,L48 | 37 traits | `PMC10589627` L44 | Fig. 1 legend at L47 rejected |
| VAR-314 | L1,L22,L23 -> L1,L21,L22,L23 | c.1909+22G>A | `med_a4a241257e11` L21 | the variant designation |
| VAR-342 | L56,L57 -> L55,L56,L57 | 87 | `PMC10890775` L55 | |
| VAR-401 | L23,L24 -> L23,L24,L64 | 50 genes | `fda_ed47a042ea9e` L64 | device description |
| VAR-407 | L110,L114 -> L64,L110,L114 | 50 genes | `fda_ed47a042ea9e` L64 | |
| VAR-412 | ...,L203 -> ...,L203,L205 | 24 fusion genes | `fda_d5245f767e6b` L205 | |
| VAR-425 | L24 -> L18,L24 | 517 | `PMC6769558` L18 | |
| VAR-450 | L69,L77 -> L66,L69,L77 | 0 to 100 | `fda_ed47a042ea9e` L66 | the score range |
| VAR-451 | L112 -> L64,L112 | 50 genes | `fda_ed47a042ea9e` L64 | |

`anchor:` was recomputed with `lines:` on every one of these.

### F. The claim carried the book's own conversion or rounding; it now carries the source's own figure (5 records)

This is the gate's "arithmetic" outcome. In each case the cleaner fix was not a clause
saying the book did the arithmetic but printing the figure the cited line prints, since
that is both checkable and more precise.

- **VAR-184**: "a range from 39.4 to 54.9 per cent" -> the paper's own
  `(range 0.394..0.549)` on `bio_f292f4666c1a` L472. The same line prints the median
  as `46.2%`, so the paper mixes the two forms and the claim had silently unified them.
- **VAR-210**: "100 kilobases ... 10 kilobases" -> "100,000 base pairs ... 10,000 base
  pairs", as `PMC11387194` L70 states them. The cross-study kilobase comparison stays
  in the note, where it belongs, being this file's comparison and not any paper's.
- **VAR-224**: "the 11 per cent figure" -> "the average share of heritability mediated
  by assayed expression at 0.11", which is what `PMC7276299` L33 says. It is the same
  quantity VAR-003 carries as 11 per cent from its own lines, and the note now says so.
- **VAR-261**: "The 52 per cent figure" -> "which this results line puts at 52.4 per
  cent" (`PMC12449480` L34), and the topic with it. The bare 52 is the preprint
  abstract's figure, which VAR-020 carries from its own line. Keeping the exact figure
  also separates it from the *other* 52 per cent in this file, VAR-012's overlap of
  splicing and expression QTLs, which VAR-218's note already warns are different
  quantities.
- **VAR-412**: 87.3, 67.8 and 96.4 -> 87.29, 67.83 and 96.35, as `fda_d5245f767e6b`
  L203 prints them. The record's note already confessed the rounding, which is a
  caveat living where no writer would be bound by it; the claim now carries the figures.

### G. The figure exists only in a caption, and is the book's own sum (1 record)

- **VAR-295**: "the HEK293 version, with 58 controls". `PMC11437130` L33 gives that arm
  as "30/31 concordant P/LP variants and 27/27 concordant B/LB variants"; 58 is 31 + 27.
  The only place the document prints 58 is the Fig. 5 legend at L34. The claim now
  names the two component counts L33 does state and leaves the addition to the reader.

## The five stale-note sentences

| record | verdict |
|---|---|
| VAR-170 -> VAR-009 | **genuinely stale, fixed** |
| VAR-314 -> VAR-291 | **false positive, left** |
| VAR-449 -> VAR-444 | **false positive, left** |
| VAR-143 -> VAR-139 | **false positive, left** |
| VAR-144 -> VAR-139 | **false positive, left** |

**VAR-170** said "VAR-009 owes the other half of this declaration." VAR-009's note now
names VAR-170 for the L26 anchor, so the complaint sends a reader after a defect that
is fixed. Replaced. One further sentence in the same note was out of date and is corrected with
it: it described VAR-009 as citing "L9 and L26", where VAR-009 cites L9, L22 and L26.

**VAR-314** names VAR-291 and the figures 1 and 7 in one sentence, which is the gate's
first false-positive class: those are VAR-314's own figures, 1.1 and 7.0 per cent
rounded, and the sentence does not attribute them to VAR-291. VAR-291's claim carries
80 and 20. Left alone. One observation I did **not** act on: the sentence says the
reading "sits far below either of the calibrated bands", and a reading of 1.1 or 7.0
per cent is below both the 80 and the 20 per cent lines but is *inside* VAR-291's
benign-strong band rather than outside the scheme. VAR-314's own `figure_idea` treats
the bands as the 20 and 80 per cent lines, so the sentence is consistent with how this
record uses the word; rewriting it would put a patient-cell coverage fraction inside a
construct-assay category, which is a new and weaker inference than the one there now.
Flagged for whoever owns the calibration argument.

**VAR-449** says the review gives the TAILORx enrolment as 10,253 "while the trial's own
abstract says 10,273 (VAR-444); use the trial's figure." VAR-444's claim does carry
10,273. The 10,253 is attributed to the review, not to VAR-444; the gate attached it to
the only id in the sentence. Correct as written.

**VAR-143 and VAR-144** both say the research notes "lean on VAR-139 ... though that
file does not name it". "That file" is `research/reviews/notes-ch10.md`, not a record,
and the two records share no anchor with VAR-139 at all: different documents
(`bio_f29672cc6d87` against the abstract-only `45445921`). The gate's `UNDECLARED`
pattern matched "does not name". Correct as written.

### Five more stale sentences the gate did not report

- **VAR-272** attributed to VAR-224 the statement that "the method's own authors put
  their individual-tissue panels typically below 500", and VAR-224's claim says nothing
  about panel sizes. The gate's `NEGATED` filter suppressed it, on the sentence's own
  "was" and "without". The statement is real and is on `PMC7276299` L27, which no record
  cited, so the note's instruction to "cite both records" could not be followed. **Fixed,
  and the fact promoted to its own record, VAR-039** — SCHEMA.md's kind 1.
- **VAR-282** said "VAR-027 ... does not yet declare the pair from its side." It does.
  The gate's pattern has "does not declare" but not "does not yet declare". Fixed.
- **VAR-423** and **VAR-424** each said "the reciprocal declaration is owed on
  VAR-035 / VAR-034, which is outside this block and has no note." Both now declare and
  both have notes. The pattern has "owes the" but not "is owed on". Fixed.
- **VAR-216** became stale *because of this pass*: it said "VAR-140 owes the other half
  of this declaration", and I added that half. Fixed in the same block. Any pass that
  closes a one-sided declaration should expect this cascade.

## The four cross-block items

### 1. Duplicated `Harrison` and `Pesaran` entries on twelve records -- done

Verified first: all twelve records of `walker2023application` (VAR-027, VAR-028,
VAR-281, VAR-282 to VAR-290) carried a 35-entry `authors` string with `Pesaran, T.` and
`Harrison, S. M.` each twice, and no other record in the file carried that string. I
read the byline myself at `med_0ed2036e6c0d` L2: sixteen entries, and neither surname
occurs twice in it. The duplication is what a journal byline concatenated with the
ClinGen SVI working-group roster looks like in Crossref, where the same two people stand
in both. One pass, all twelve, first occurrence kept, 33 entries, byte-identical across
the twelve.

Three notes that described the defect as unfixed are corrected with it: VAR-027's "Not
fixed here", VAR-028's "left alone for the same reason", and VAR-281's "It runs to 35
names and repeats two of them". **33 entries are still a byline plus a roster**, so
VAR-281's warning that no overlap computed from that field may be reported as a byline
read is kept and restated.

**`resolve_metadata.py --write` will put the duplicates back**, since Crossref is where
they come from. Whoever runs it next needs to know.

### 2. VAR-281's note on VAR-027 and VAR-028's DOI -- done, and a second stale sentence with it

The note said the two "cite the medRxiv preprint doi 10.1101/2023.02.24.23286431 under
the same bibkey". They do not: each carries `10.1016/j.ajhg.2023.06.002`, the journal
DOI, and did before this file was last repaired. The sentence was already contradicted
two sentences later in its own note. Corrected.

The residue that note claimed is also spent: it said the two "still carry the preprint's
title wording, giving one bibkey two titles". Both now carry the published title, the one
with "related to". Corrected. `walker2023application` appears in no other research file.

### 3. One-sided shared-anchor declarations -- done, and the handed-over list was half wrong

I did not work from the handed-over eight. I recomputed every shared `(doc_id, line)` in
the file and tested both directions, because `merge_blocks.py` reports a shared anchor
only when two or more records cite the same line, and a line cited by one record plus one
of mine is invisible to it until the merge.

Of the eight named, **three were real**: VAR-124 (owed VAR-015), VAR-168 (owed VAR-009),
VAR-175 (owed VAR-012). **Five were already two-sided**: VAR-170, VAR-282, VAR-382,
VAR-423, VAR-424 — in four of those five what remained was a *stale complaint* about the
other side, handled above, which is probably how they came to be listed.

**Two real ones were not on the list at all**: VAR-020 owed VAR-021 on `PMC11581093` L10,
and VAR-140 owed VAR-216 on `PMC6459842` L5.

All five fixed. Offsets computed, not assumed, in a single convention stated inside every
declaration: character positions in the whitespace-collapsed line with its `L<n>: ` label
and the reader's trailing usage hint removed. That convention reproduces VAR-009's
existing "characters 1239 to 1360 of L26" and VAR-216's "472 to 628 of L5" exactly; my
first run was 5 characters high on every figure because `_read_line` returns the label as
part of the line and my dump added a second copy of it.

| line | records | offsets | overlap |
|---|---|---|---|
| `PMC11581093` L10 | VAR-020, VAR-021 | 853 / 1248 | 0 |
| `PMC6459842` L5 | VAR-140, VAR-216 | 472 / quote on L34 | none possible |
| `PMC7851174` L18 | VAR-175, VAR-012 | 1319 / quote on L27 | none possible |
| `PMC9470536` L22 | VAR-168, VAR-009, VAR-170 | 1573 / L26 / L24 | none possible |
| `PMC9842386` L67 | VAR-015, VAR-124 | 45 / 215 | 0 |
| `med_0ed2036e6c0d` L15 | VAR-282, VAR-027 | 1642 / L18 at 22 | none possible |

This pass took the file from 42 shared anchors to 49. **Seven are new** —
`PMC9470536` L24 (VAR-170, VAR-186), `bio_523946b16c12` L28 (VAR-213, VAR-215),
`med_c1a89028787d` L44 (VAR-233, VAR-237), `PMC10589627` L44 (VAR-268, VAR-269),
`fda_ed47a042ea9e` L64 (VAR-401, VAR-404, VAR-407, VAR-451), `fda_ed47a042ea9e` L66
(VAR-403, VAR-450) and `PMC7276299` L27 (VAR-039, VAR-225) — and **one grew from two
records to three**, `PMC9470536` L22, which VAR-170 joined. Every one is declared on
every side. On L64 only VAR-404 has a span, at 192, and VAR-401, VAR-407 and VAR-451
quote L24, L114 and L112, so every pair is disjoint and SCHEMA.md's amended rule is
satisfied per pair. After the merge, **no shared anchor in the file is one-sided**, which
I tested by recomputing every shared `(doc_id, line)` on the merged copy and checking
both directions.

### 4. VAR-103's "not independent" -- done, but the handover had the wrong field

The assertion is in VAR-103's **`note:`**, not its `claim:`. Its claim is only the
77-of-5,749 mapping result and always was. So the "move it out of the claim" half of the
instruction had nothing to move; what was wrong is that the note stated the inference
flatly, as though it followed, where VAR-101's note on the same overlap marks it as this
project's reading.

Following VAR-037 and VAR-275 to VAR-278, the byline fact now has its own record:
**VAR-038**, on `PMC5374036` L3, whose claim states that the joint-likelihood paper's
byline prints three names that also stand on the audit's, with their positions. I read
both bylines whole. `PMC5374036` L3: Sung Chun, Alexandra Casparino, Nikolaos A
Patsopoulos, Damien C Croteau-Chonka, Benjamin A Raby, Philip L De Jager, Shamil R
Sunyaev, Chris Cotsapas. `PMC9842386` L3: Noah J Connally, Sumaiya Nazeen, Daniel Lee,
Huwenbo Shi, John Stamatoyannopoulos, Sung Chun, Chris Cotsapas, Christopher A Cassa,
Shamil R Sunyaev. All three shared names are spelled out in full on both sides. No record
in this file cited `PMC5374036` L3, so VAR-038 creates no shared anchor.

VAR-103's note now points at VAR-038 for the fact and marks the independence step as
kind 3, this project's judgement, for the chapter to own in its own voice or not write.

## The new record from the stale-note work

**VAR-039**, `PMC7276299` L27: the estimator's authors report it unbiased or nearly so
once the expression panel passes 500 samples, and only with their best expression-score
method, and put the usual single-tissue panel below the same figure. Both conditions are
inside the claim, because a sentence dropping either would overstate the unbiasedness.
L27 is shared with VAR-225 (spans 1227-1320 against 1446); declared on both.

## What I could not settle

- **VAR-382 and VAR-023 both print the 602 and 443 polyadenylation counts.** They share
  `PMC7338057` L25, their quotes are disjoint (VAR-382's is on L19), and their primary
  findings differ — VAR-382's subject is the phenotype definition and the fraction
  dependence, VAR-023's is the counts. VAR-382's note raises, correctly, whether it
  should carry that count at all. That is a content decision about which record owns a
  figure, not a declaration defect, and nobody handed it to me. The declaration half is
  now two-sided; the question is left open and VAR-382's note still carries it.
- **At least twenty more records carry duplicated `authors` entries, on seven other
  works.** VAR-034/035/036 and VAR-423/424 (`Yang, Q.` twice), VAR-131/132 (four Dutch
  names twice), VAR-307/310 (a fifty-one-name roster duplicated entire), VAR-359 to
  VAR-363 and VAR-377 (`Li, J.` twice), VAR-364/365 (three names twice), VAR-375
  (`Chen, Y.` twice). Same Crossref artefact by the look of it, and VAR-281's note
  already says doc 3715694 behind VAR-307 and VAR-310 "is in the same position". **I did
  not touch any of them**, because `Li, J.` twice may be two different people and
  deduplicating it would delete an author. Each needs its byline read first, as I read
  the Walker byline. The handover said twelve records; twelve is the Walker work alone.
- **VAR-106 calls cis-eQTLs "loci".** `PMC5695635` L30 reads "the number of causal
  cis-eQTLs to four (10.5% of the 38 total SLE loci)" and "detect seven significant
  cis-eQTLs ... (18.4%)", where the claim says "4 loci, 10.5 per cent ... and 7 loci,
  18.4 per cent". The percentages are of the 38 loci but the counts are of cis-eQTLs.
  Noticed while anchoring the 373; it is a unit question, not a digit one, and outside
  this pass.

## Self-checks run before handing back

- **Shingles at six words** on every field I changed, counting only the shingles the edit
  *introduced*, against (a) every corpus line I dumped, (b) every stored quote in the
  file, (c) the five corrections reports and the nine review files. **Zero matches
  against source line text and one against a stored quote**, that one being the paper
  title in VAR-039's copied `source` block, which matches VAR-003's quote because the
  quote is of the title. The first run found five real contaminations and I reworked all
  five: VAR-039's claim and VAR-272's note had each reproduced `PMC7276299` L27's own
  wording about panel sizes; the shared sentence in the twelve dedupe notes had reproduced
  A-REPORT's phrasing of the Walker byline; VAR-281's note had reproduced review A's
  phrasing of the DOI; and VAR-038's note had reproduced review E's "as strong as a name
  match gets". Hits went 157 -> 91 -> 35.
  **The 35 left are disclosed residue, all of it project boilerplate**: the byline-record
  formula this pass was told to copy from VAR-275 to VAR-278 (19), SCHEMA.md's own
  phrases "a claim with its own source and quote" (5), "the quotes do not overlap and the
  findings differ" (4) and "in its own voice or not write", AGENT-BRIEFS.md's "an
  individual author to an individual affiliation line" (4), VAR-037's "a writer working
  from the digest", and the `PMC9842386` byline name sequence itself, which is the fact.
- **Word-diff of every rewritten claim and topic** against its previous text. This caught
  a real defect of exactly the kind the brief predicts: my VAR-210 rewrite had replaced
  the claim's closing "so a variant acting at distance could be found as an expression
  QTL and not tested as a splicing one" with "could not be found at all", a change in
  meaning that removed no digit and would have passed every gate. Restored verbatim; only
  the two window figures differ now. The other five diffs are the intended figure
  substitutions and nothing else.
- **Document-and-line labels in the text I introduced, against the lines I actually
  read.** 63 labels. 184 lines were dumped whole to
  `scratchpad/ch10-final/reads/<doc>-L<n>.txt`, but that directory is the wrong yardstick
  and I say so plainly: the triage script dumped padding lines I never looked at, so
  diffing against the directory would score a line as "opened" that I had only fetched.
  Diffed instead against the **71 lines I printed and read as prose**, 20 of the 63 labels
  are lines I did not print. Two of those are artefacts of my own extractor, which
  attributes a bare `L2` and `L27` to the record's own document; the lines meant,
  `med_0ed2036e6c0d` L2 and `PMC7276299` L27, were both printed and read.
  **About the other eighteen I assert nothing that was not mechanically established on the
  line's bytes.** They fall into two kinds. Most are offset statements — where a record's
  own stored quote sits in a line — and each was located by a byte-exact search that
  returned a character position or "NOT on this line"; that is a stronger test than
  reading, and it reproduced two offsets already in the file (VAR-009's 1239 on
  `PMC9470536` L26, VAR-140's 472 on `PMC6459842` L5). The rest are negatives of the form
  "the figure was on no line this record cited" — `PMC11291278` L39, `PMC10890775`
  L56/L57, `bio_523946b16c12` L50/L53, `med_a4a241257e11` L1/L22/L23, `fda_ed47a042ea9e`
  L69/L77/L110/L114, `PMC10589627` L48 — each established by the digits gate's own miss
  plus a case-spelled within-document grep that located the figure elsewhere, not by my
  reading the line. **No line is characterised by its content unless I printed it.** The
  one assertion I had originally made on trust — VAR-282's "VAR-027's quote sits on L18
  and this record's on L15" — I then read both lines whole and confirmed, and the offsets
  are in the note.
- **A sentence-level scan** of every changed field for a full stop followed by a capital
  with no space, a lower-upper join, a double space and a doubled word. The first run gave
  22 flags, every one a real token (bioRxiv, medRxiv, SuSiE, sVariants, eGenes, ParSE-seq,
  TruSight, DeGorter, MacArthur, LaPierre, sepQTL, sGene); with those whitelisted the
  final build gives **0**. No lost space at a string join, which is the defect this scan
  exists for, and two that the scan cannot see were caught by reading every
  sentence-replaced note whole instead: VAR-168's reword had produced "and the declaration
  was did not carry it until this pass", and VAR-170's replacement had left "That
  complaint is spent" with nothing to refer to. Both rewritten.
- **Manifest diff on the merged copy**: every record that differs from the base appears in
  my intended-change manifest with exactly the intended key set, nothing else differs, and
  the merge report's per-claim lost/gained numbers match the six figure substitutions
  one for one (39.4/54.9 -> 0.394/0.549; 10/100 -> 10,000/100,000; 11 -> 0.11; 52 -> 52.4;
  58 -> 31/27; 87.3/67.8/96.4 -> 87.29/67.83/96.35). 0 mismatches.
- `merge_blocks.py --dry-run`: width 105, round-trip differs on 0 lines, 2 added,
  49 replaced, 366 total, 0 problems.
