# Corrections to VAR-001..036, and what still needs a decision

Block A of chapter 10. Patch file: `research/reviews/ch10/corrections/A.yml` —
**30 whole records, 6 note-only patches, 1 new record, 2 leads**. Nothing in
`research/` outside `research/reviews/ch10/corrections/` was written.

Patches (note only): VAR-011, VAR-014, VAR-016, VAR-020, VAR-021, VAR-030.
Everything else is a whole record, because its `claim`, `source` or `evidence`
changed. New record: VAR-037.

## Decisions somebody else has to take

### 1. VAR-037 is a new id

The dispatch asked for the byline overlap behind the chapter-level disagreement
to be recorded as a claim with its own source and quote, and `SCHEMA.md` lists a
byline overlap as the one kind of note that *can* be promoted. So I minted
**VAR-037**, anchored on `med_c1a89028787d` L2,L3 with that document's own byline
as the quote. VAR-038 to VAR-100 are unused; I checked the four sibling blocks in
this directory (`B.yml`, `CD.yml`, `EF.yml`, `G.yml`) and none mints VAR-037.

Form follows this project's own precedent: `CAT-497`, `CAT-498`, `CAT-403`,
`CAT-412`, `NEU-485` and `NEU-486` are all claims about a byline or an
affiliation block, each anchored on one document's byline with that byline as the
quote. If the orchestrator would rather not add a record, the same content sits
in the notes of VAR-009, VAR-010, VAR-011, VAR-014 and VAR-015 with the line
labels, and VAR-037 can be dropped before the merge.

**The claim states only what the two documents print** — four shared name
strings, and one institute standing in both affiliation blocks. Reading a
repeated name string as the same person, and therefore the two works as not
independent, is in the note marked `kind 3`. No document checked here maps an
individual author to an individual affiliation line, so the claim says the
institute stands in both blocks and not that those four people are at it.

### 2. VAR-029 was re-sourced, so it needs metadata resolution and a new bib entry

VAR-029 no longer cites the clinical-diagnostics review. It cites the primary:
abstract-only document **17046753**, `10.1172/jci141500`, 2021, bibkey
**`transcriptome2021directed`**.

- `authors` and `journal` are the literal `RESOLVE_FROM_DOI`, because that
  document's metadata carries neither. **`resolve_metadata.py --check` then
  `--write` has to run before `build_bib.py`.** `source.year` is the corpus
  `pub_year`, 2021, and Crossref may move it.
- The bibkey is title-derived, as SCHEMA requires for a record with no byline,
  and follows the file's existing pattern (`scapatrap2021singlecell`,
  `movapa2021dynamics`). **No collision:** a case-insensitive grep for
  `jci141500`, `10.1172`, `murdock`, `transcriptome2021directed` and `17046753`
  across all twelve `research/*.yml` and `references.bib` returns no entry for
  this work. The one `Murdock` hit is a name inside an unrelated byline in
  chapter 7.
- **The chapter's citation for that sentence changes**, from the review to the
  primary. Any prose already written against VAR-029 needs its reference
  swapped.

### 3. The per-outcome significance behind VAR-020's "63 per cent" is ambiguous, and belongs on VAR-262

`PMC11581093` L25 carries the two mediated-heritability estimates and their
plus-or-minus terms (19.2 +/- 10.3 against 11.8 +/- 5.7). **VAR-262 already holds
those**, from the published version, with a note saying the source never states
whether the terms are standard errors or intervals. I did not duplicate them;
VAR-020's note points at VAR-262.

The sentence carrying them says gene-level expression explained a significant
proportion for five named outcomes, then prints gene-level p-values of 0.068,
0.102, 0.056, 0.164 and 0.046 for those same five. I read the line whole on the
preprint and again on the published version (`PMC12449480` L36): **identical
wording, identical figures.** The sentence parses two ways — the five listed may
be the outcomes where the *isoform-level* test was significant, and all five
isoform-level p-values (0.005, 0.045, 0.044, 0.005, 0.014) are below 0.05. So
this is **ambiguous, not an inconsistency**, which is also why the reviewer
declined to resolve it. It bears on VAR-262, not on VAR-020's three abstract
figures, and **needs an agent who owns VAR-262.**

### 4. Two duplicated author entries, on twelve records, ten of them not mine

VAR-027 and VAR-028 list `Harrison, S. M.` twice and `Pesaran, T.` twice. I
opened `med_0ed2036e6c0d` L2 and read the byline whole: sixteen names, with
*Tina Pesaran* once and *Steven Harrison* once. **The same duplication is on
VAR-281 and on VAR-282 to VAR-290**, the other records of this work.
Deduplicating on two records would leave the file inconsistent rather than
correct, so I left it: a twelve-record metadata fix for one pass to do at once.

### 5. VAR-281's note is wrong about VAR-027 and VAR-028

VAR-281's note says those two "cite the medRxiv preprint doi
10.1101/2023.02.24.23286431 under the same bibkey". They do not, and did not
before this pass: both carry the published AJHG DOI. VAR-281 is outside my block.

### 6. `PMC9842386` L67's pairing is declared on neither record, and the other side is not mine

VAR-015 now declares it. **VAR-124 does not**, and the review's table wrongly
says it does — VAR-124's note names VAR-132, VAR-133 and VAR-134. I deliberately
left that observation out of VAR-015's note and put it here, because if whoever
owns VAR-124 adds the declaration, a note of mine complaining of its absence
would go stale on merge.

Same for the other one-sided pairs: **VAR-423, VAR-424 and VAR-382 declare only
by description** ("the chapter's existing record on this document"), not by id,
and **VAR-170 and VAR-282 not at all.** All five are outside my block.

**Two further pairs exist because of this pass**, and their other side is also
not mine: widening VAR-009 to L22 pairs it with **VAR-168**, and widening
VAR-012 to L18 pairs it with **VAR-175**. I declared both on my side and checked
the offsets (VAR-168's quote sits at 1578 on L22, VAR-009's on L26; VAR-175's at
1324 on L18, VAR-012's on L27). A dry run over all five block files in this
directory confirms those two are the only anchors my widening created.

### 7. VAR-103 asserts an independence inference inside a claim

Out of block, and the parallel case to VAR-037: VAR-103's claim reads "Three
authors are shared with the gene-based audit recorded as VAR-001 and VAR-101,
namely Chun, Sunyaev and Cotsapas, so the two results are not independent." The
names are a fact; the closing inference is the same `kind 3` step I moved into a
note on VAR-037, VAR-014 and VAR-031. Worth applying the same treatment.

## The three findings the dispatch named

### The chapter-level disagreement had the wrong sides

Verified from the documents, not from the review. `PMC9470536` L3 reads
*Ting Qi, Yang Wu, Hailing Fang, Futao Zhang, Shouye Liu, Jian Zeng, Jian Yang*.
`med_c1a89028787d` L2 reads *Shouye Liu, Xiaoyu Qian, Yang Wu, Zhili Zheng,
Michael E. Goddard, Jian Yang, Peter M. Visscher, Jian Zeng*. Four names in
common: Shouye Liu, Yang Wu, Jian Yang, Jian Zeng. The Institute for Molecular
Bioscience at the University of Queensland stands in both affiliation blocks,
`PMC9470536` L6 and `med_c1a89028787d` L3. I read all four lines whole.

So VAR-014 shares four names and an institute with the brain splicing work that
VAR-015's claim named as its opposition, while VAR-014's own figures fall on the
audit's side. Changes:

- **VAR-015** claim now states only what the cited table row says: the two
  grounds on which these authors rule splicing QTLs out. The opening verdict on
  "the literature" and the closing naming of the two opposed studies are gone,
  and the topic no longer declares a CONFLICT.
- The overlap is recorded as **VAR-037** and cross-referenced from VAR-009,
  VAR-010, VAR-011 and VAR-014.
- That VAR-005 and VAR-015 measure different estimands (aggregate contribution to
  traits against share of variance explained) rather than disagreeing is marked
  `kind 3` on both.

I do not assert which side VAR-014 is on, flatly: per annotated variant its
splicing annotation is the more enriched of the two, so the heritability shares
read one way and the per-variant ratio the other. Both notes say so.

### VAR-008's closing sentence, contradicted twice by its own paper

`bio_f292f4666c1a` L134, read whole: colocalisation of a cis-eQTL increased
colocalisation of an independent cis-sQTL at the same locus, OR = 4.27,
p < 10^-16, and the reverse OR = 4.54 — "this indicates that multiple regulatory
effects for the same gene often mediate the same complex trait associations".
L152's distinct-variants sentence then continues by arguing that different
variants converge at the gene level on similar physiology.

"so finding one tells you little about the other at the same gene" is removed,
both odds ratios are in the claim, and `lines` is widened to L134,L152 so each
half is anchored. The stored quote is unchanged and still verifies.

### Shared anchors: eleven, not seven, and the block declared none

I recomputed the collisions keyed on each individual line rather than on the
`lines` string, which is the distinction `merge_blocks.py` documents. **The
review's table has seven rows and misses four**: `PMC9470536` L9
(VAR-009/VAR-010), `PMC9470536` L26 (VAR-009/VAR-170), `PMC7338057` L25
(VAR-023/VAR-382) and `med_0ed2036e6c0d` L15 (VAR-027/VAR-282). In each, one
record writes a comma list and the other a bare label, so a string key cannot see
them. Widening VAR-009 to L22 and VAR-012 to L18 adds two more (with VAR-168 and
VAR-175); both are declared.

I computed each quote's byte offset in its line. **All of them are legitimate**:
every quote sits at a disjoint offset, or on a different line of a comma list
entirely (VAR-382's is on L19, VAR-170's on L24, VAR-009's on L26, VAR-010's on
L41, VAR-027's on L18). Declarations are now on the block's side of every pair,
naming the partner by id and saying the offsets were checked.

## Tiers: all 36, plus VAR-037

Every tier is descriptive, in `tier: <what was done>` form, since nothing in this
block perturbs an isoform. Where the file already had a string that fits what the
source did I reused it: `transcriptome-wide mapping result in a named cohort`
(VAR-009, VAR-012, extended on VAR-016 and VAR-019) and `practitioners' own
statement of a limitation` (VAR-028).

**Tiers I could not write honestly, and what I wrote instead.** Four records rest
on text I could read only as an abstract, so I can tier what the abstract reports
and not the method behind it. Each tier says so:

- **VAR-005** — `tier: mapping result read from the abstract only`. Doc 59002764
  is abstract-only; `PMC5182069` returns nothing here, so how the 2,893 splicing
  QTLs were called is unavailable in this corpus.
- **VAR-020 / VAR-021** — `... read from the abstract`. Both cite L10, the
  preprint's abstract; the body is held but these records do not anchor it.
- **VAR-029** — `... read from the abstract only`: the primary's full text is not
  retrievable under its PMC identifier (lead 1).

Everything else was tiered from lines I opened and read whole.

## Notes: 7 of 36 before, 37 of 37 after, with each caveat's kind marked

**18 of the 37 records carry an explicit `kind 1` / `kind 2` / `kind 3`
label** — every note that holds a caveat beyond its tier and the facts behind
it. The other 19 carry a tier plus anchored facts and have no caveat to label.
No sibling corrections file in this directory marks kinds at all, so there was
no house form to follow; I used the bare words so the labels are greppable.

- **Kind 1, a missing fact — anchored, not left in a note.** The byline overlap
  (promoted to VAR-037). The single-company affiliation behind VAR-025 and
  VAR-032, promoted into the claim by widening `lines` to the byline and
  affiliation lines. The GTEx-atlas byline overlap on VAR-012 and VAR-031, with
  the line labels. VAR-029's missing denominator, now stated in the claim.
- **Kind 2, a rule for the prose — fixed in the claim, per SCHEMA's remedy.**
  Every unit and denominator warning was pushed into the claim sentence so the
  forbidden reading is unavailable: VAR-001 (both denominators), VAR-002 (the
  147-gene subset), VAR-003 (the average, and the unnamed plus-or-minus term),
  VAR-009 (genes not sQTLs, with the 9,389), VAR-017, VAR-018 (three
  denominators), VAR-019 (what a sentinel is and what it was drawn from, now
  anchored on L89), VAR-023 (both fraction counts, so they cannot be added),
  VAR-026, VAR-034, VAR-036 (the absent denominator). **VAR-003 and VAR-036 were
  note-only patches until that remedy was applied, which is why they are now
  whole records.** Two rules survive in notes because they cannot live anywhere
  else: VAR-012's and VAR-020's pairing rules, both of which are shared-anchor or
  sibling-record declarations that SCHEMA requires in a note.
- **Kind 3, this project's own judgement — marked, never promoted.** VAR-004 (the
  "best-powered" assessment, removed), VAR-005 and VAR-015 (the estimand
  distinction), VAR-010 (the "keystone" assessment, removed), VAR-014, VAR-018
  (the count-versus-rate correction, where the authors' emphasis is the
  opposite), VAR-025 (the paper's internal arithmetic), VAR-031, VAR-037.

## Where the review is itself wrong, or incomplete

1. **Four shared anchors missing from its table**, and one row whose "declared
   on" column is wrong (`PMC9842386` L67, above).
2. **VAR-009/VAR-010 on L9 was not reported as a pair at all**, although both
   records are inside the block it was auditing.
3. Everything else I checked held, including both of its self-disclosed
   corrections: `PMC9842386` L19 does carry the authors' introduction-voice
   statement about splicing QTLs, so the L67 table row is not a caption-only
   fact; `PMC7338057` L25 does reconcile the apaQTL counts (602 nuclear against
   443 total-fraction); and its corrected reading of `PMC11581093` L25 matches
   mine.

## Flagged items I left alone, and why

- **VAR-011, VAR-014, VAR-016, VAR-020, VAR-021, VAR-030** — note-only patches.
  Each claim says what its lines support; the defect was a missing qualifier.
- **VAR-011's claim is still unscoped to its cohort.** `PMC9470536` L29 names
  neither tissue nor cohort, so scoping it would mean writing a word the cited
  line cannot carry. The note says which dataset it is and which record anchors
  that.
- **VAR-022 keeps no branchpoint odds ratio.** I added only the two promoter
  figures. VAR-217's note turns on VAR-022 lacking the branchpoint odds ratio, so
  adding it later would make that note stale — flagged so nobody does.
- **VAR-020 and VAR-021 keep the preprint anchor.** The published version
  (`PMC12449480`) is already cited by VAR-260 to VAR-263, so re-pointing adds
  nothing; and VAR-020's stored quote spells the association counts with comma
  separators the published line drops, so re-pointing without re-slicing would
  fail `verify_claims.py`.
- **VAR-004, VAR-006, VAR-007, VAR-008 and VAR-024 keep the GTEx preprint DOI**,
  as `ALLOCATION.md` requires. The published version is held only as an abstract
  (doc 18761881, verified from its own metadata), so no figure in those five can
  be re-checked against published text. **I drafted a lead for this and then
  dropped it**: the base file's own `leads` section already records doc 18761881
  in more detail, including that `PMC7737656` is not in the corpus, so appending
  mine would have merged a duplicate. Two leads ship, not three.
- **No DOI was re-pointed on any record that kept its source.** The one DOI that
  changed is VAR-029's, because its source was replaced wholesale (decision 2).
- **The duplicated author entries on VAR-027 and VAR-028** — decision 4.
- **The inherited byline typos.** The GTEx author field carries `Gaamzon, E. R.`
  and `Segrc, A. V.`; I read `bio_f292f4666c1a` L2 whole and both misspellings
  are in the document's own byline, so the records copy their source faithfully.
  They will reach `references.bib`. Fixing them means overriding a source, which
  is not a corrections-pass call, and it would have to be done on all ten GTEx
  records at once.
- **`ALLOCATION.md`'s regeneration snippet cannot see four of this block's
  preprint records.** It filters on a `bio_` doc_id prefix, and VAR-020/VAR-021
  are `PMC11581093` while VAR-027/VAR-028 are `med_0ed2036e6c0d`, so none of the
  four appears in its "read in one version, cited as another" list. The records
  are right and the snippet is narrow; it is a change to `ALLOCATION.md`, which
  is outside this directory.
- **VAR-007 still opens "GTEx v8's own reading".** `ALLOCATION.md` says prose
  must not describe a preprint-only source as published, and that phrasing reads
  as the consortium's published paper. It is accurate to the document, the
  record declares `preprint: true`, and the claim is a statement about what the
  consortium says, so I did not reword it; it is a question for the prose
  reviewer rather than a defect in the record.
- **VAR-005's topic still reads `KEYSTONE - ...`.** I removed the "early and
  influential" judgement from its claim and the "keystone" judgement from
  VAR-010's, so the editorial marker in this topic is now the only place that
  assessment survives. Topics are the file's own routing labels rather than
  claims, and other records may be keyed to it, so I left it and flag it as a
  decision.
- **The review's two "cannot check" items are still unchecked.** Whether the
  isoTWAS heritability-mediation estimator is the same as VAR-003's would need
  the two methods sections read side by side, and VAR-364's byline is outside my
  block. Neither bears on a claim of mine.
- **`check_claim_digits` reports three hits, VAR-006, VAR-007 and VAR-008, each
  "not on the cited lines: 8".** In all three that is the `8` of "GTEx v8", a
  release label and not a measurement. The other GTEx records escape the check
  only because a bare 8 happens to appear on their cited lines.

## Six facts I re-read rather than take from the review

The shingle check catches copied wording, not restated facts, so each of these
was opened:

- `med_0ed2036e6c0d` **L2** — the Walker byline, for decision 4. Sixteen names,
  Pesaran and Harrison each once.
- `PMC5742080` **L2** and its `meta.json` — "Nature genetics (2017)",
  `pub_year` 2017, against the record's `year: 2018`. SCHEMA's ordinary
  journal-issue case; no year appears inside the claim.
- `PMC12660940` **L54** and **L89** — the definitions of a sentinel cis- and
  trans-irQTL, and the figure the 1,870 was drawn from. L89 is now cited by
  VAR-019, so the qualifier is anchored instead of noted.
- `PMC12076812` — a case-spelled within-document grep for `degraded|Degraded|
  DV200` returns **only L25** in the whole document, which is what lets VAR-036
  say the denominator is nowhere readable.

For VAR-004 I also grepped `bio_f292f4666c1a` (case-spelled) for a union or a
both-colocalized count and found none in the body; the paper sends the two
classes' overlap to supplementary figures this corpus does not hold. The claim's
absence is therefore **scoped to the cited line** ("gave on that line no
figure"), not asserted of the whole paper, which is what the earlier draft did.

Two claim errors of my own, caught the same way and fixed:

- **VAR-013** named "an external lymphoblastoid panel" and then "a
  summary-statistic transcriptome-wide association test". Neither word is on
  L41: the line names GEUVADIS and S-PrediXcan and says nothing about tissue.
  Both now follow the line, and the tier string with them.
- **VAR-003** asserted that the source never says what its plus-or-minus term
  is. That was false, and came of reading only the abstract line. A case-spelled
  within-document grep returns `standard error` on a dozen lines of
  `PMC7276299`, and **L24** says these authors obtain the standard error of
  every quantity they report by jackknifing over blocks of SNPs. L24 is now
  cited and the claim states it. This is the defect this pass was most at risk
  of: a confident absence, stated from one line of a 250-line paper.

Two more claim scopings in the same vein:

- **VAR-024** no longer prints the 0.82. `bio_f292f4666c1a` L112 puts a
  reference marker straight after that figure, so it may be a result the
  consortium is citing rather than measuring, and I could not settle which from
  the reference list. The claim keeps the -0.05, which carries no marker and
  points at this paper's own supplementary figure, and the note says why the
  other figure is absent.
- **VAR-032** now attaches the 514 samples to the subtype centroids and names
  the separate 304 behind the risk model, both from L16. The earlier draft
  attached 514 to the whole test, which L16 does not support.
- **VAR-023** says the lead variants are *enriched* near the site, which is the
  line's own statistical verb; an intermediate draft of mine had weakened it to
  "falling near".

## Self-checks

**Six-word shingle**, every field I changed, against: every corpus line I opened
(saved untruncated under
`/tmp/claude-4108/-home-unix-bhaas-projects-GITHUB-MDL-IsoformBiology/4f6be56d-8db6-4eb1-8900-d1eca34f3bc6/scratchpad/corr-A-var001-036/lines/`),
all 355 stored quotes in the research file, and `A.md`, `SUMMARY.md` and
`DISPATCH-NOTE.md`.

The first run found **325 shingles that were not already this project's own
prose** — overwhelmingly reviewer paraphrase, in about twenty notes, plus eight
claims carrying source-line wording. I reworked all of it over seven passes; the
last pass caught one more, VAR-003's claim having picked up six words of L24.
**The residue is 89 shingles, in three categories, all of them legitimate:**

| residue | spans | fields |
|---|---|---|
| a source document's own title, in `source.title` | 83 | VAR-027, VAR-028, VAR-029, VAR-034, VAR-035, VAR-036 |
| an author-name list in byline order | 5 | VAR-014 note, VAR-037 claim |
| a run of record ids | 1 | VAR-037 note |

No remaining shingle is a sentence from a paper or from a reviewer.
`check_claim_echo.py` separately caught three claims of mine reusing eight words
of their own stored quote (VAR-008, VAR-015, VAR-029); all three were restated.
`check_review_leak.py` in strict mode is below.

**Word-diff**, every rewritten claim against its previous text. **29 claims
changed.** The diff caught one real defect of my own: VAR-023's rewrite had
reduced "near the three-prime ends of gene bodies" to "near the ends of gene
bodies", dropping which end. Restored. Everything else removed was removed on
purpose and is listed above.

**One method slip, disclosed.** While checking the GTEx byline I piped a
`paperclip grep` result through `cut -c1-400`, which the brief forbids. I caught
it in the same minute, re-read `bio_f292f4666c1a` L2 whole with
`cat --lines 2-2`, and confirmed from the untruncated line that it carries Diego
Garrido-Martín, Roderic Guigo, Daniel MacArthur and Stephen B Montgomery. No
finding rests on the truncated read.

## Gates

| gate | result |
|---|---|
| `verify_claims.py` | 31 claims checked, 0 problems; 6 patches skipped |
| `check_claim_echo.py` | 37 checked, 0 reusing a quote at 8 words |
| `check_claim_digits.py` | 26 checked, 3 hits (VAR-006, VAR-007, VAR-008 — each the "8" of the release label "GTEx v8") |
| `check_stale_notes.py` on the block | 0 |
| `merge_blocks.py --dry-run` | 1 added, 36 replaced, 356 total, 0 problems |
| `check_stale_notes.py` on a scratch merge | 3, all pre-existing and outside this block (VAR-272, VAR-314, VAR-449); identical to the base file's own 3 |
| `merge_blocks.py --dry-run` with all five block files | 9 added, 234 replaced, 364 total, **0 problems, no duplicate id** — so VAR-037 collides with nothing a sibling adds |

The merge was rehearsed on copies of both files in the scratch directory, so
`A.yml` carries no `.merged` marker and the real merge will not be refused.

## Cross-block check

All 20 out-of-block records that name a VAR-001..036 id were read against what I
changed: VAR-101, VAR-102, VAR-103, VAR-178, VAR-217, VAR-221, VAR-223, VAR-231,
VAR-233, VAR-236, VAR-244, VAR-254, VAR-256, VAR-260, VAR-262, VAR-281, VAR-296,
VAR-300, VAR-326, VAR-415. **None is made stale by this pass.** The three that
came closest:

- **VAR-244** rests on VAR-004's 43 and 23 per cent. Both are kept; what VAR-004
  lost is the unsupported majority clause, which VAR-244 does not use.
- **VAR-296** rests on VAR-025's denominator being every splicing VUS in a
  laboratory's database. Kept, and the claim now states it as an upper bound,
  which strengthens VAR-296's contrast.
- **VAR-217** rests on VAR-022 having no branchpoint odds ratio. Still true; see
  above.

`check_stale_notes.py` cannot see any of this, because it only compares numbers.

## One further gate, run unprompted: `check_review_leak.py`

```
python3 scripts/check_review_leak.py research/reviews/ch10 \
    research/reviews/ch10/corrections/A.yml --base research/10-variants-qtl.yml
```

Strict mode, against all seven reports plus the summary. It reports **14 fields
sharing a span, out of 74,537**. I read all 14, and every one is in a
legitimate-residue category:

- a tier string the file already uses — VAR-005, VAR-009, VAR-012, VAR-016,
  VAR-019;
- a doc id with a line label, an author-name list in byline order, or the
  institution name read off both affiliation blocks — VAR-010, VAR-014, VAR-037;
- a run of record ids — VAR-037;
- this project's own idiom for what the corpus does and does not hold — VAR-004;
- the brief's own idiom for a case-spelled within-document grep — VAR-036;
- my own analytic phrasing about which test was significant, which is not source
  text — VAR-020;
- a note describing what the record's *own previous claim* said, which is this
  project's prior prose and the thing the note exists to explain — VAR-035;
- a numeral with the noun it counts, carried over unchanged from the record's own
  previous claim — VAR-025.

None is a sentence from a paper.

## Every record changed, and the lines opened first

| record | form | fields changed | lines read before changing it |
|---|---|---|---|
| VAR-001 | whole | `claim,note` | PMC9842386 L40,L41 |
| VAR-002 | whole | `anchor,claim,lines,note` | PMC9842386 L40,L41 |
| VAR-003 | whole | `anchor,claim,lines,note` | PMC7276299 L10,L24 + grep |
| VAR-004 | whole | `claim,note` | bio_f292f4666c1a L128-L134 + grep |
| VAR-005 | whole | `claim,note` | 59002764 L1 + meta; PMC5182069 absent |
| VAR-006 | whole | `anchor,claim,lines,note` | bio_f292f4666c1a L128,L130,L131 |
| VAR-007 | whole | `claim,note,topic` | bio_f292f4666c1a L131,L132 |
| VAR-008 | whole | `anchor,claim,lines,note` | bio_f292f4666c1a L132,L134,L152 |
| VAR-009 | whole | `anchor,claim,lines,note` | PMC9470536 L9,L22,L26,L41 |
| VAR-010 | whole | `claim,note` | PMC9470536 L9,L41; L3,L6 byline |
| VAR-011 | patch | `note` | PMC9470536 L29 |
| VAR-012 | whole | `anchor,claim,lines,note` | PMC7851174 L18,L27; L3 byline |
| VAR-013 | whole | `claim,note` | PMC5742080 L41,L2 + meta |
| VAR-014 | patch | `note` | med_c1a89028787d L2,L3,L38 |
| VAR-015 | whole | `claim,note,topic` | PMC9842386 L19,L63,L64,L67 |
| VAR-016 | patch | `note` | PMC12060498 L20,L50,L74 |
| VAR-017 | whole | `claim,note` | PMC12060498 L27 |
| VAR-018 | whole | `claim,note` | PMC12060498 L39,L55 |
| VAR-019 | whole | `anchor,claim,lines,note` | PMC12660940 L23,L54,L89 |
| VAR-020 | patch | `note` | PMC11581093 L10,L25; PMC12449480 L36 |
| VAR-021 | patch | `note` | PMC11581093 L10 |
| VAR-022 | whole | `claim,note` | PMC12060498 L29 |
| VAR-023 | whole | `claim,note` | PMC7338057 L25 |
| VAR-024 | whole | `claim,note` | bio_f292f4666c1a L112 + ref grep |
| VAR-025 | whole | `anchor,claim,lines,note` | PMC8059334 L3,L4,L50,L51 |
| VAR-026 | whole | `claim,note` | PMC8059334 L50 |
| VAR-027 | whole | `claim,note,title` | med_0ed2036e6c0d L2,L15,L18; 165536344 meta |
| VAR-028 | whole | `note,title` | med_0ed2036e6c0d L2,L55; 165536344 meta |
| VAR-029 | whole | `anchor,claim,confidence,lines,note,quote,source,text_access` | 17046753 L1 + meta; PMC8960934 L34,L36,L77 |
| VAR-030 | patch | `note` | PMC8960934 L19 |
| VAR-031 | whole | `claim,note` | PMC4006732 L3,L10,L13,L15 |
| VAR-032 | whole | `anchor,claim,lines,note` | PMC4546262 L3,L4,L14,L16,L20,L26 |
| VAR-033 | whole | `claim,note` | PMC12170858 L3,L4,L17 |
| VAR-034 | whole | `anchor,claim,lines,note` | PMC12076812 L1,L24 |
| VAR-035 | whole | `claim,note` | PMC12076812 L21 |
| VAR-036 | whole | `claim,note` | PMC12076812 L25 + grep |
| VAR-037 | new | `all` | med_c1a89028787d L2,L3; PMC9470536 L3,L6 |

Every line in the right-hand column was opened with `paperclip cat --lines N-N`
and read whole. Greps noted there were case-spelled within-document greps, never
`-i`, and nothing was piped through a truncating command (one slip, disclosed above).
