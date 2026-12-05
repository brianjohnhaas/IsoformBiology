# Corrections to VAR-401..VAR-455, from reviewer G's worklist

Block file written: `research/reviews/ch10/corrections/G.yml`, one top-level `claims:` list,
37 entries — 20 whole records where `claim`, `source` or `evidence` changed, 15 note-only
patches, and 2 new records. `research/10-variants-qtl.yml` was not touched.

Every fix below was made after opening the cited lines myself. The reviewer's "source says"
sentences were treated as pointers; where my wording ended up tracking the review's anyway,
the six-word shingle caught it and I rewrote it (see **Self-checks**).

## Method disclosure first

I truncated corpus reads, against the brief, and more often than a first draft of this report
admitted. Almost every `paperclip cat` in this pass was piped through `head -N`, and two early
greps through `cut -c`: a search of `fda_ed47a042ea9e` for the number 70 and a search of the
same document for "microarray". Three reads lost content that mattered and were re-read whole
afterwards — the first pass over `fda_ed47a042ea9e` L110-L114, and `fda_d5245f767e6b` L194 and
L203 — and one range I had cited without ever seeing all of it, `fda_6b5d9d4183dc` L75 to L79,
I have now read: it is the Cox-regression half of the carried-over RASTER analysis, so
VAR-409's note says the analysis runs to L77 rather than stopping at L76.

Nothing in `G.yml` rests on a truncated read. Every line a fix depends on was re-read with the
whole output written to a file in my own scratch subdirectory
(`.../scratchpad/VAR-401-455/srclines/`, 43 reads), and those files are also the corpus the
shingle check below runs against. The re-runs confirmed the findings rather than changing any
of them, but the frequency is the point: the instruction is easy to forget, and I forgot it
repeatedly.

---

## The seven findings the dispatch named

### 1. VAR-415 called a manufacturer's own validation independent (whole record)

Verified before writing: `PMC12170858` L3 is a byline of 32 names and L4 is a single
affiliation line, BostonGene Corporation. L116 and L119 speak of the assay in the first
person, and L71 says what is being assessed is the performance of the laboratory-developed
test itself.

The word is gone. The claim now opens on the developers measuring their own assay and states
the single affiliation, with L3, L4 and L116 added to `lines:`. The conclusion — a
manufacturer with no second party in the authorship — is in the note and marked as this
project's reading, because the corpus maps no individual author to an affiliation line and
names no corresponding author. The count thirty-two is also flagged in the note as my own
count of the byline rather than a figure the document prints.

Same record, second defect, which the review also found: the paper's 69 *de novo* fusions are
fusions called without a probe set designed in advance (L177 draws exactly that contrast in
its next clause), not fusions new to those samples. The claim now says which meaning applies.

VAR-416 rests on the same paper and asserted nothing false, so it keeps its claim and gets the
declaration in its note.

### 2. The validation arm pre-selected by the device under test (VAR-412 and VAR-414, both whole)

Verified at `fda_d5245f767e6b` L192: the 35 samples were in the study because they were
fusion-positive on the assay under test or on a predecessor assay. Both claims now carry the
selector, L192 is cited on both, and each note names the other as sharing that line with a
different span. VAR-414 is the record a chapter reaches for when it wants a raw false-positive
count, so its note says in terms that the four wrong calls were made on material the device
itself had nominated and that the count is not a rate on unselected specimens. VAR-413's note
now states the contrast from the other side.

I read L194 whole as well (the table body the footnote at L195 computes from): TP 25, FP 4,
FN 2, TN 809 over 840 outcomes, PPA 60.34 per cent adjusted, NPA 99.94 per cent. The record's
figures are right.

### 3. A threshold is not a flag (VAR-452, whole record)

Verified at `fda_d5245f767e6b` L109, footnote 5: the splice score increments by 0.1 per
supporting read at the junction and caps at 1. So the gate is a ten-read requirement. L108,
footnote 4, makes the fusion score a weighted sum rather than a read count. Both footnote
lines are now cited, the claim says what each gate actually is, and the note records that the
previous note's "binary requirement" was the wrong reading and that
`research/reviews/notes-ch10.md` builds "binary, single-junction reporting" partly on it.

I did **not** carry over the review's "twice as strict as the fusion rule". The fusion gate
counts *deduplicated* reads and footnote 5 says nothing about deduplication, so the two
numbers are not comparable read for read; the note says so and tells the chapter not to rank
one gate against the other.

### 4. A gene count attributed to documents that do not contain it — three records, not two

Verified by untruncated greps: `70-gene|70 gene|70-Gene|70 Gene|70 genes|70-GENE` returns
nothing in either FDA document, and `\b70\b` returns nothing at all in `fda_6b5d9d4183dc` and
exactly one line in `fda_ed47a042ea9e`, L91, where the number is a coefficient in a Cox model
table.

- **VAR-407** no longer calls the predicate a 70-gene test. It names it as the decision does,
  MammaPrint under K062694 and K081092 (L110), and I dropped the "microarray" description from
  this claim so it does not duplicate VAR-451's content; `lines:` is L110,L114.
- **VAR-408** no longer calls its subject the 70-gene test; it is the formalin-fixed version of
  MammaPrint, which is how L23 and L24 name it.
- **VAR-451 carries the same defect and the review marked it `ok`.** Its claim said "the
  predicate 70-gene microarray test", on the very document where the number does not appear.
  Fixed the same way. A `grep -n "70-gene"` over the whole research file is what found it;
  this is the review being wrong in the direction that matters.
- **VAR-456 (new)** anchors the identity where it exists: `PMC9954278` L29, body text, "an
  FDA-cleared prognostic assay, which analyses the expression of 70 genes". It is the review
  the block already cites as VAR-449, cited as a review, confidence medium. I used L29 rather
  than the section heading at L28 or the table row at L41. The note records why the record
  exists, that the identity is also in the trial abstract behind VAR-442 and VAR-443, and two
  cautions: this test reports high or low risk, not the three bands of the 50-gene device in
  VAR-403, and the review's own clearance-number list is not the predicate list inside the
  50-gene clearance, so it must not be read as a regulatory source.

### 5. VAR-408's note was wrong twice about clearance history (note rewritten)

Both halves verified.

- It paired the labelling restriction with VAR-442 **and VAR-444** as the trials of the two
  cleared signatures. VAR-444 is the 21-gene assay's trial, and VAR-449's source states at L31
  that that assay reached practice as a laboratory-developed test and never required FDA
  approval. The argument survives for VAR-442 only, and the note now says the chapter must not
  pair the 21-gene trial with a clearance.
- It made the 70-gene test the predicate for the 50-gene one. The documents will not have it:
  K130010 names MammaPrint K062694 and K081092 (L110), while K201902's own predicate is
  MammaPrint FFPE K141142 (L46 of `fda_6b5d9d4183dc`), a device seven years later than the
  2013 clearance. VAR-449's note now carries the bound as well, since that is the record a
  writer will reach for.

### 6. Three undeclared independence relationships (notes; nothing asserted in a claim)

Each was checked against the bylines, not against the review.

- **VAR-417/418 with VAR-437/438/453.** `PMC10136625` L3 is an 18-name byline; its own citation
  of the ring study at L88 prints ten names before truncating and nine of them are on that
  byline. L33 and L62 describe the paper as work undertaken alongside the ring study.
  Declared on all five records; the "one group reporting twice" conclusion is marked as this
  project's inference from two name lists, because the ring study is abstract-only here and
  its author field is Crossref's.
- **VAR-425/427 with VAR-439/440.** `PMC6769558` L3 and `PMC13226723` L3 share five names —
  Kirchner, Budczies, Kazdal, Schirmacher, Stenzinger — and both L4 lines give the Institute of
  Pathology at Heidelberg University Hospital. Declared on all four. I wrote "listed last in
  both bylines" rather than "senior author": the corpus designates no such role.
- **VAR-423/424's source has a sequencing company in its affiliation block.** `PMC12076812` L5
  is Genecn-Biotech, Hangzhou, beside the hospital affiliation at L4, in a paper whose title
  claims superiority for the RNA approach. Recorded as a statement about the block, with the
  judgement marked as this project's.
- Also recorded, weaker: Harriet Feilotter is on `PMC9029123` L3 and on the ring-study and
  consensus bylines, so VAR-446 is not fully independent of VAR-417/418/437/438/453.

### 7. The three remaining worklist items

- **`tier wrong` with no denominator (VAR-424, whole record).** `PMC12076812` L24 gives
  10.3 per cent as 61/595 and gives the 22 per cent with no count and no group size; an
  untruncated grep for the not-otherwise-specified group returns that line only. The claim now
  says so, and the tier claims a denominator for one category instead of each. The note adds
  what the chapter must not do: these two subgroups cannot be shown to be the parts behind
  VAR-034's 94 of 788, and L24 leaves a third reading open in the patients whose diagnoses were
  confirmed or refined.
- **"In many cases" turned into "each" (VAR-419, whole record).** L77: the fusions of 50 of the
  229 patients were selected for orthogonal confirmation and all 50 were confirmed; the legend
  at L44 says it happened in many cases. The claim now reports the subset, L77 is cited, and
  the note records the unit shift (67 fusions against 50 patients, so not a ratio).
- **Two of seven rows (VAR-422, whole record).** All seven rows read at L37-L43 and the header
  at L36. The claim now gives all seven pairs and the pattern they make — the three
  lowest-calling callers are also the three least sensitive, and the best sensitivity belongs
  to a caller averaging 1,134 calls a case — so the discarded inference is not available. The
  note adds the denominator's provenance from L17 and L77 via VAR-419: each caller is scored
  against a target list the ensemble of those same callers produced.

---

## The other records changed

| id | form | what changed and what was verified first |
|---|---|---|
| VAR-401 | whole | L24 itself says "to be treated with adjuvant endocrine therapy alone" and L23 restricts to women already through surgery and locoregional treatment. Both are in the claim; L23 cited. A woman scheduled for chemotherapy is in neither indication. |
| VAR-403 | whole | L89 ("the two or three ... risk groups ... by nodal status") and L108 ("where indicated") are now cited and in the claim. The comparison table at L112-L113 reports three groups for node-negative and two for the node-positive indication; it is in the note without its counts, because those are one trial's analysed sets and not the cleared population. |
| VAR-409 | whole | The eligible population (Stage I or II, tumour ≤ 5.0 cm, node-negative) is promoted from the old note's broken pointer into the claim, with L24 cited; the old note sent a writer to VAR-408, whose claim does not carry it. The note also records what no record said: K201902 is a scanner-modification 510(k) (L55) whose clinical evidence is a RASTER analysis carried over from K141142 (L70-L76). Shared L24 anchor declared here and on VAR-408. |
| VAR-410 | patch | Declares the duplication VAR-430's note already declared one-sidedly: the document states the same three figures in the indications (L6) and the device description (L19). |
| VAR-417, VAR-418 | whole (`source.title`) | `meta.json` for 171996773 carries the bare acronym, no authors, no journal. The full title, journal, volume and pages are printed in this corpus at `PMC10136625` L88, with the DOI already recorded here; the title now comes from that line, on both records, since they are the only two places it appears. Authors and journal stay Crossref's and are declared unverifiable. |
| VAR-421 | whole | L17 says the deployed pipeline keeps fusions three or more algorithms agree on; the three-caller figures (90.3 per cent precision unfiltered, 100 per cent after filtering and rescue, sensitivity 100 per cent) are on L45 beside the two-caller ones. Claim now carries both arms. The note adds, as this project's reading, that the comparison is the ensemble's own authors judging their own method (L31). |
| VAR-423 | patch | Shared L21 anchor with VAR-035 declared, with the quotes read and confirmed non-overlapping, plus the content overlap and the affiliation-block point. |
| VAR-425, VAR-427 | patches | "Consecutive" appears nowhere in `PMC6769558` (grep of the whole document). Tier strings now say "clinical referral series"; the cohort is 517 cases out of standard options (L10) in routine diagnostics (L41). VAR-427's note adds the two dropout causes at L20 and corrects the notes file's comparator: against VAR-426 the comparable figure is its 7.2 per cent sequencing failure. |
| VAR-434 | whole | L10 scopes 324 genes to substitutions, indels and copy-number changes and adds rearrangements with no count; L22 gives the composition and is now cited. Rearrangement content is intronic capture in 34 genes. "With no RNA input" is out of the claim: L21-L22 describe a DNA-only workflow, which makes it an inference, not a stated exclusion. The note records that this document labels its first line L0. |
| VAR-437, VAR-438, VAR-439, VAR-440, VAR-443, VAR-448, VAR-453 | patches | Independence declarations and, on VAR-448, a note that the inference from VAR-447 is this project's reasoning rather than the guideline's. |
| VAR-442 | whole | The opening clause no longer says the trial moved the test into practice: the abstract says only that the investigators sought prospective evidence of clinical utility, and the predicate clearances already existed when the 2013 decision cited them. The note records that the manufacturer-affiliation question cannot be settled from this corpus. |
| VAR-444 | whole | "The other signature" replaced by naming the 21-gene assay in the first clause, with the note explaining that it is not a cleared signature. |
| VAR-446 | patch | The note's "adjunct to a decision rather than the decision" understated the guideline. Recommendation 2 is now a record (VAR-457); recommendations 3 and 4 are named with their sections (L73, L82) and are still in no record. |
| VAR-447 | whole | L46 states three things and connects none of them, and "not interchangeable" was the record's phrase. The claim now keeps the three apart; the note says the joined-up version is defensible from L52 (VAR-448's anchor) but reads as the guideline's reasoning when it is ours. |
| VAR-449 | patch | Carries the bound that the 21-gene assay is not a cleared signature, and points at L29 for VAR-456. |
| VAR-457 | new | `PMC9029123` L60 (recommendation 2) and L62 (its qualifying statement), read in the body rather than from the abstract at L14. A low-risk result from any of the five may stand behind a decision against adjuvant chemotherapy; patients under 50 may benefit anyway. |

---

## Flagged items left alone, and why

- **VAR-403's share of patients with two bands.** The review stopped short of turning it into a
  share and so did I: the 1,047 and 382 are one trial's analysed sets, not the cleared
  population. The claim states the classifier, not a proportion.
- **VAR-416's claim.** It asserts nothing about independence, so it stands; only its note
  changed.
- **VAR-413, VAR-414, VAR-416, VAR-427, VAR-439's note figures.** The review flagged fourteen
  notes carrying uncitable numbers. I promoted none of them. Each is either arithmetic over
  figures already in the claim (VAR-413's 92.3 per cent is 12 of 13; VAR-414's four in 813 is
  4 of 809+4) or a second measurement that would need its own record and its own anchor, which
  is a research pass and not a corrections one. The two the review called most likely to be
  wanted are both derivable from their claims as they stand.
- **VAR-442's "randomised trial of the decision rather than of the test".** The review
  considered `scope too wide` and did not use it; neither did I. Only the unverifiable framing
  clause changed. The abstract's own description of the randomisation supports the rest.
- **Authors, journal and year for the five abstract-only sources.** Left exactly as they are,
  including the CANTRK author list. I took only the *title* from the corpus, from a printed
  reference list, and said so in both notes. `source.year` 2023 against that reference list's
  2022 is the online-against-issue gap the schema expects and no claim in the pair states a
  year.
- **Whether any MINDACT author is affiliated with the test's manufacturer.** Not settleable
  here: abstract-only record, no affiliations in `meta.json` or at L1. Recorded as open on
  VAR-442 and VAR-443, asserted in neither direction.
- **The three `note:` statements the review could not check** (VAR-439's excluded cost
  categories, VAR-448's pre-menopausal remark, VAR-454's PDUFA date) and **whether K201902's
  labelling ever carried a therapy-selection exclusion.** Not opened, not changed.
- **VAR-402's note.** The review found the notes file wrong about "intrinsic subtype" and this
  record's own scoped version right. It needed no change, and it is the model for how the
  notes file should have said it.

## Where the review is itself wrong, or incomplete

1. **VAR-451 is marked `ok` and carries the chapter's third "70-gene" against a document that
   does not contain the number.** The review caught this on VAR-407 and VAR-408 and listed
   VAR-451 under "Holds". Corrected here.
2. **The review's VAR-407 block says the predicate's "microarray-and-single-site description is
   at L112", and reports the substantial-equivalence comparison as running across L111-L113.**
   That is right, but it is the same table cell VAR-451 quotes, so writing the description into
   VAR-407 would have put one cell's content in two records. VAR-407 now stops at the
   predicate's identity and L112 stays with VAR-451 — which also keeps the anchor unshared.
3. **The review treats VAR-409's note pointer as "literally true".** It is worse than stale: no
   claim in the block carried the population at all, so a writer following it had nowhere to
   land. Fixed by promotion rather than by rewording the pointer.
4. Minor: the review's "two untruncated greps" for VAR-407 report no hits for the spelled forms
   and one for `\b70\b`. Both reproduce exactly. Its claim that `fda_6b5d9d4183dc` contains the
   number nowhere also reproduces.

## Checked against the sibling correction blocks

`A.yml`, `B.yml`, `CD.yml` and `EF.yml` were written into this directory while I worked, so I
re-checked for collisions after finishing:

- **No id collision.** No sibling block carries any `VAR-4xx` id, and the new ids they add are
  VAR-037, VAR-160, VAR-220 and VAR-275 to VAR-278, none of them mine.
- **A five-block dry-run merge** (`A`, `B`, `CD`, `EF`, `G` onto the base) reports 9 added, 234
  replaced, 364 claims, 0 problems and no duplicate id.
- **Both reciprocal declarations I was going to leave owed now exist.** `A.yml` declares the
  `(PMC12076812, L24)` pair on VAR-034 and the `(PMC12076812, L21)` pair on VAR-423's partner
  VAR-035, in both cases saying the offsets were checked. Every shared anchor touching my block
  in the combined merge is declared on both sides.
- **One consequence for my own text:** `A.yml` also *drops* VAR-035's closing clause about
  non-functional DNA-only calls. VAR-423's note is written so it is true either way — it says
  the overlap has existed, that block A's corrections remove it, and that the counts and the
  distinction between the two kinds of discordance belong in VAR-423 regardless.

## Still owed outside this block

- **`research/reviews/notes-ch10.md`** carries four statements this block's corrections
  contradict: the two "cleared signatures" tested in 6,693 and 10,273 patients (the second
  trial's assay has no clearance), the three-part therapy-selection exclusion attributed to
  K201902, the flat "intrinsic subtype appears in neither clearance", and "1,909 against 71 at
  the same sensitivity". Its "binary, single-junction reporting" rests on VAR-452's old note.
  A notes-file pass is needed; nothing in this block's records now asserts any of it.

## Merge dependency

The notes on VAR-407, VAR-408, VAR-446, VAR-449 and VAR-451 name VAR-456, and VAR-446's names
VAR-457, so **the two new records have to merge together with the patches**. Merging the
patches without them leaves six notes pointing at records that do not exist, which is the state
`check_stale_notes.py` reports on `G.yml` today and which clears as soon as the new records land
in a research file (verified by running the check in a scratch repo where they do).

## Four late fixes, after a second read of my own output

- **VAR-456's claim** was narrowed. It had opened by identifying the test the FDA documents call
  MammaPrint with the test this review counts 70 genes for, and L29 does not make that
  identification; the claim now states only what the review says and the cross-document link
  sits in the note, marked as this project's reading.
- **VAR-424's note** attributed "94 of 788" to VAR-034, whose claim carries 11.9 and 13.3 per
  cent but not the count. The note now attributes the 94 to L24, which this record cites.
- **VAR-407's note** said the predicate's 302 and 131 patients are "at L113", which was the
  review's label. My own read puts 302 in the cell that closes L112 and 131 at L113, and the
  note now says that.
- **VAR-409's note** cited "L70 to L76" for the carried-over RASTER analysis, a range I had not
  read to its end. Having read L75 to L79, the analysis runs in two parts to L77 and the note
  says so.

---

## Self-checks before hand-back

**Gates, on `G.yml`:**

- `verify_claims.py` — 22 claims checked, 0 problems, 15 note-only patches skipped.
- `check_claim_echo.py` — 0 claims reusing a stored quote at 8 words, run both on `G.yml` and
  on the merged file (357 claims), so no claim of mine collides with another record's quote.
- `check_claim_digits.py` — 5 records carry a figure not on their cited lines, and **all five
  are pre-existing**: running the same check on the unmodified baseline of the records I
  touched reports the same tokens *plus* `70` on VAR-407 and VAR-451 and `229, 67` on VAR-422,
  which this pass removed. What remains is the "50-gene" shorthand on VAR-401, VAR-407 and
  VAR-451 (the count is anchored by VAR-404 at L64), VAR-412's rounding of the document's
  87.29, 67.83 and 96.35, its "24 fusion genes", and VAR-414's 840 and 809, which sit inside
  longer digit runs because this corpus renders that table's cells and footnote marker fused.
  The last two cases are now stated in the notes so a later checker does not re-report them.
- `check_stale_notes.py` — on `G.yml`, two hits: VAR-449's deliberate 10,253-against-10,273
  contrast (pre-existing) and VAR-408 naming VAR-456, which the script cannot resolve because
  VAR-456 does not yet live in a `research/*.yml`.
- `merge_blocks.py --dry-run` — 2 added, 35 replaced, 357 total, 0 problems. Number changes per
  claim all as intended.
- **Merged onto a scratch copy** and re-checked: stale notes identical to the pre-merge set (3
  hits, all pre-existing and all documented false positives of the script's own three kinds),
  and with the merged file placed in a scratch repo so VAR-456 resolves, the VAR-408 hit
  disappears. So this pass adds no stale note.
- New shared anchors it creates, each declared on **both** sides: `(PMC8642973, L17)` VAR-419
  and VAR-421; `(fda_6b5d9d4183dc, L24)` VAR-408 and VAR-409; `(fda_d5245f767e6b, L192)`
  VAR-412 and VAR-414.

**Six-word shingle** of every field I changed against the source lines I opened (40 reads kept
whole in my scratch subdirectory), every stored quote in the chapter file, and the review
reports (`G.md`, `SUMMARY.md`, `DISPATCH-NOTE.md`, `notes-ch10.md`).

The first run was bad, and the measured numbers are these: **49 field/corpus pairs shared a
six-word run**, across 26 of the fields I had changed. The worst were VAR-414's note at 27
shared runs, VAR-425's note at 31, VAR-422's note at 25, VAR-434's claim at 8 against the
source text and VAR-446's note at 23 — reviewer phrasing in roughly twenty notes and source
wording in half a dozen claims, which is exactly the failure the brief predicts. Everything
flagged was rewritten over three passes.

Two corrections to the check itself, both of which changed what it reported. My first corpus
accidentally swept in my own earlier shingle output, which made reviewer phrases look like
source text; and when I narrowed the corpus I dropped the two trial abstracts (`56141821` and
`40591399`), so VAR-442 and VAR-444 went unshingled against their own sources for one run. Both
are fixed and the figures below are from the corrected run.

**Final residue: 18 field/corpus pairs**, each of which I have read and keep deliberately:

- **Clinical and regulatory terminology that cannot be restated without changing what is
  meant**: VAR-401's staging and endpoint wording ("at 10 years in post-menopausal women",
  "Stage II with one to three positive nodes"), VAR-409's "qualitative in vitro diagnostic".
  Both pre-date this pass and both clear the 8-word gate.
- **Numerals and the nouns they count, and an endpoint's name**: VAR-412's "255 unique RNA
  samples from 14 tissue types", VAR-413's "92.3 per cent (12 of 13)", and VAR-442's "rate of
  survival without distant metastasis", which is the trial's endpoint and was in the claim
  before this pass.
- **The bibliographic title** on VAR-417 and VAR-418, which is verbatim on purpose.
- **Quotations of each record's own superseded wording**, which is how a note says what was
  removed: VAR-415's "fusions not previously described in those samples", VAR-419's "reported
  into the medical record after clinical confirmation", VAR-422's "a twenty-seven-fold
  difference in calls bought no detectable difference in what mattered", VAR-446's "an adjunct
  to a decision rather than the decision", VAR-447's "their results are not interchangeable",
  VAR-452's "binary" sentence and "fixed numbers in the labelling".
- **A tier string** (VAR-425) and **VAR-442's own pre-review phrase** about a trial of the
  decision rather than of the test.

**Word-diff**, every rewritten claim against its previous text: 18 claims — the 20 whole
records less VAR-417 and VAR-418, where only `source.title` changed — every opcode read.
All insertions and deletions are the intended ones; the only deletions of content are the three
`70`s (VAR-407, VAR-408, VAR-451), VAR-422's `229` (the cohort size, which is not on the table
lines that record now cites and which VAR-419 carries), VAR-434's "with no RNA input", and
VAR-447's "not interchangeable" clause. No number was lost silently and no claim lost a word
that changed its sense.
