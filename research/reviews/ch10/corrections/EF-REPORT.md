# Corrections for reviewers E and F — VAR-281..327 and VAR-341..385

Block: 92 records of `research/10-variants-qtl.yml`, 28 of them flagged by
`research/reviews/ch10/E.md` and `F.md`.

- **Written:** `research/reviews/ch10/corrections/EF.yml` — one `claims:` list of
  **75 records (38 patches, 37 whole)**, plus a `leads:` list of 3.
- **`research/10-variants-qtl.yml` was not touched.** The merge was rehearsed with
  `--dry-run` and then applied to a scratch copy under the session scratchpad; the
  real file is unchanged and carries no `.merged` marker.
- **No new record ids were minted.** Every promotable fact was folded into the claim
  of the record that already carried it, with the line added to `lines:`. Three
  passes run concurrently on this chapter and a minted id can collide; the one
  earlier corrections file that minted five has five ids that are not in its base
  file today.

## Method, and what was read before anything was written

Every source document behind the 92 records was dumped once with
`paperclip cat --full papers/<id>/content.lines` into a per-block scratch
directory, and every line is addressed from the dump. Nothing was piped through
`cut` or a truncating `sed`; the dumps are whole. 29 documents, 15 for block F and
14 for block E. Bylines and affiliation blocks were read for every document an
independence finding rests on, and read against each other rather than against the
reviewers' transcriptions.

A reviewer's "source says" sentence was treated as a pointer only. Each fix was
written after opening the line. That intention is not self-certifying, and twice it
was not enough: the output was shingled against the reviews afterwards and the
first attempt failed badly (last section), and a separate review found nine notes
attesting to reads this pass had taken on the reviewers' word rather than made
(section "The notes' own attestations, checked"). Both were fixed before this file
went out, and both are set out below rather than summarised away.

## The six findings that mattered, and what was done

**1. The study the notes offer as the clean case does not hold platform constant
(VAR-357, VAR-377).** Verified on the lung preprint's own lines: the library
methods say the same cDNAs went into the companion study's short-read libraries;
the cell-calling section says the barcode-matched short-read set uses those cDNA
samples; the results paragraph leans on that set; the sequencing paragraph puts the
isoform phenotype on PacBio long reads. So donors, cells, barcodes and cDNA are
held constant and platform and read length are exactly what differ, which makes it
a milder instance of the confound VAR-377 names in cattle, not an exception to it.
VAR-357 is a whole record: the claim now states the platform split, and `lines:`
gained the introduction, the sample-collection, library and cell-calling lines that
carry it. VAR-377's note is patched to withdraw the sentence and to say that on the
evidence read **no study in either block** holds platform constant while varying
phenotype. Also newly declared on VAR-357: the gene-level set is the same group's
own companion paper, described in the first person in the document — while the
match between its first-author surname and the second surname on this byline is
recorded as this project's reading, not as the document's statement.

**2. A method's own authors report its win three times and declare it once.**
- *txrevise* — the document says "we also developed" it in the abstract and again
  in the results. Declared only on VAR-350. VAR-349 is now a whole record saying so
  in the claim, and VAR-352, VAR-353 and VAR-354 are patched to carry it. The 55 per
  cent end-of-gene share is partly an artefact of that taxonomy: the same line
  describes lengthening truncated transcripts and masking non-terminal alternative
  exons out of the end-of-gene events, and concedes splicing near gene ends may be
  missed for that reason.
- *jaxQTL* — the lung preprint cites it as reference 37 and its own reference list
  gives that reference five authors, three of whose name strings recur on the
  preprint's byline as read in `meta.json`. VAR-356 and VAR-355 are patched. The
  three-name identification is marked as this project's reading: the reference-list
  entry gives initials only.
- *IsoPhase* — "we developed IsoPhase" is in the abstract line the record already
  cites. VAR-380 is a whole record, and its note also records that the affiliation
  block contains the sequencing platform's manufacturer, as a statement about the
  block, since the byline carries no affiliation markers.
- VAR-347's own note was already the model and is named as such on all four.

**3. A figure reported against the wrong arm of a simulation (VAR-347).** The body
line defines true FDR by reference to genes that really do differ, so the quantity
exists only in the arm where some do; the null arm's results on the same page are
type I error and false positive rates. The figure-2 caption is the only place the
panels' change values and the 0.05 threshold appear. Whole record: the claim now
places the 0.464 in the arm where half the genes were given a real difference — the
body's own wording at L55 — and spells out what a true FDR is; `topic:` loses the
derived ninefold, which needed the caption's threshold; "widely used" is gone,
having no anchor anywhere. The change value and the threshold go to a **lead**, per
the caption rule. Reviewer F's inference that the 0.464 is an artefact of the
method's own filter is *not* recorded as anyone's finding; only the authors'
statement about the filter is.

**4. Two laboratories the notes treat as separate are one; three numbers are one
unread primary.** Both bylines read. The targeted-RNA series and the eligibility
audit share two name strings and each document carries a single affiliation line
naming the same commercial laboratory in the same town — patched onto VAR-299,
VAR-300 and VAR-308, with the identification marked as this project's reading. And
the GT>GC paper restates its own group's reference 12 for the figures at VAR-313,
VAR-324 and VAR-325, verified on all three lines ("In our 2019 study", "was shown
by FLGSA", "in our previous study"); with VAR-322 and VAR-323 that is five records
from one group and three from a primary none of them read. Patched onto all five,
with a lead asking for the primary.

**5. An overlap the notes and a record put at one author is three (VAR-318).** Read
side by side, the concordance-study byline and the recommendations byline share
three name strings, and both affiliation blocks name the same two companies.
Patched, with the identification marked as this project's reading and the
institutional point scoped to the blocks. Whether the working-group roster in
VAR-281's Crossref author field makes a fourth is **left open**, because that field
is not a byline read in any document — which is itself a correction to VAR-281
(below).

**6. The two blocks' own flagged lists.** All 12 of block E's and all 16 of block
F's were worked; see the next two sections.

## Every record changed

**Whole records (claim, topic or evidence changed) — 37**

| id | fields | verified first |
|---|---|---|
| VAR-282 | claim, topic, note | both abstracts; the published body is not held, so the causal framing goes |
| VAR-283 | claim, note | L68 scopes the annotation to canonical dinucleotide variants |
| VAR-285 | claim, note | L75 is hedged twice; the control requirement is the one obligation on it |
| VAR-291 | evidence, note | L46 carries the extraction date, L139 the two subtotals; byline and affiliations of both documents |
| VAR-293 | claim, note | L159 in full: four considerations for *any* clinical calibration, not caveats on their own |
| VAR-295 | claim, note | L33 and L147; the scheme and the code differ from VAR-291's |
| VAR-296 | claim, evidence, note | L12, L23, L38; the comparison was the project's own and is removed |
| VAR-302 | claim, note | L63, L64; no fraction of any kind is on either |
| VAR-303 | evidence, note | L11, L28, L30, L33, L47 |
| VAR-309 | claim, note | L50: the rating is the paper's own two-tier taxonomy |
| VAR-311 | evidence, note | L38 carries the 202 total; L77 the 23 cases |
| VAR-312 | claim, note | L79 scopes the 50 per cent to the allele carrying the variant |
| VAR-314 | evidence, note | L1 is where the specimen type is stated |
| VAR-321 | claim, evidence, note | L40 carries the 100-variant denominator; L42 how the categories were counted |
| VAR-323 | claim, evidence, note | L115 lists five grounds; L117 separates the two attributions |
| VAR-325 | evidence, note | L46 carries the ascertainment-bias reading, not L45 |
| VAR-326 | claim, topic, note | the abstract says nothing about what the recommendations call missing |
| VAR-341 | claim, note | L50's "some"; L16's self-proposal |
| VAR-342 | claim, note | "lymphoblastoid" is absent from the whole document (0 matches, case written out and abbreviation) |
| VAR-343 | claim, note | L18, L49, L56; the finding is about one named procedure |
| VAR-345 | claim, note | L23, L24: prior citations throughout, and "hinders" |
| VAR-346 | claim, note | L124's "frequently", twice, with no rate |
| VAR-347 | claim, topic, evidence, note | L55, L58, L60, L61, L62 |
| VAR-348 | claim, note | L16's inline citation and its modal verbs; L44 |
| VAR-349 | claim, note | L19, L22, L23, L25, L26; six conditions; Ensembl 87 at L55, L59, L63 |
| VAR-353 | evidence, note | L76's direction-blind replication definition |
| VAR-357 | claim, evidence, note | L9, L33, L58, L62, L64 |
| VAR-358 | evidence, note | L27 carries the 1,562 denominator; L31 does not |
| VAR-360 | claim, note | L12's low-expression qualifier; the four shares come to 96.1 per cent |
| VAR-361 | claim, note | L14 says "for the same gene"; L17 does not |
| VAR-367 | claim, topic, note | L33's "equally powered" is about conditions; L29 gives the two units |
| VAR-368 | claim, note | L30 gives each twofold figure for a different pair of conditions |
| VAR-371 | claim, note | L35: first and last two bases, conserved junction sites |
| VAR-372 | claim, note | L28 gives the percentage with no denominator and no "tested" |
| VAR-380 | claim, note | L7, L39, L83: five classes, and the tool is theirs |
| VAR-381 | evidence, note | L54 carries all three headline figures; L32 none of them; L97 the third cohort |
| VAR-383 | claim, note | L29's 462/421 split; L60 is the caption and L61 the header row |

**Patches (note only) — 38**

VAR-281, VAR-289, VAR-292, VAR-297, VAR-298, VAR-299, VAR-300, VAR-301, VAR-304,
VAR-307, VAR-308, VAR-310, VAR-313, VAR-318, VAR-319, VAR-320, VAR-322, VAR-324,
VAR-327, VAR-344, VAR-350, VAR-351, VAR-352, VAR-354, VAR-355, VAR-356, VAR-359,
VAR-362, VAR-369, VAR-370, VAR-373, VAR-374, VAR-375, VAR-376, VAR-377, VAR-378,
VAR-379, VAR-382.

Each is the record's **existing note with named surgery**, not a rewrite: a wrong
sentence replaced in place, or a paragraph appended, or both. Two failures of my
own were caught and fixed here, and both are worth recording.

The first attempt rewrote notes wholesale. That would have deleted sound content
from at least four of them — VAR-301's PM4-is-the-in-frame-code reasoning,
VAR-319's resolution-rate caveat, VAR-300's placement of the two unplaced missense
variants, VAR-304's scheme attribution — and it was also what carried reviewer
phrasing in. The surgical form cannot do either.

The second attempt then over-corrected by appending only. That left a **superseded
sentence standing ahead of its own correction in nine notes** — VAR-318 still began
"One author, S. Harrison…", VAR-357 still said "platform is held constant",
VAR-360 still sent the reader to the wrong record, VAR-303 still gave the wrong
denominator, VAR-342 and VAR-369 still named an absent cell type, VAR-345 still
carried the wrong tier, VAR-349 still named one quantifier for three, VAR-291 still
listed four names with no reading marker — which is the worst direction for a note
to fail in, because the false sentence is the one a writer reads first. A third
defect of the same kind: most block-E notes end with their `tier:` string and no
full stop, so appending buried the tier in the middle of about 23 of them. The
builder now inserts the appended text before a trailing tier, and every note in the
file ends with its tier again. Found by
scanning every generated note for the strings this pass declares false, and fixed
by excising each in place; the scan now returns only the three cases where the
struck phrase appears *inside* the sentence that says it was struck. Six notes also
duplicated a sentence between base and appendix, and those were trimmed.

The note defects fixed: VAR-281's provenance (the author field is a 35-name
Crossref roster with two names twice, not the preprint's 16-name byline — and the
abstract-only record's `meta.json`, read in full, has no `authors` and no `journal`
field at all); VAR-289's wrong cross-reference (VAR-305, not VAR-308); VAR-303's
wrong denominator; VAR-307's and five of block F's stale `RESOLVE_FROM_DOI`
sentences (VAR-373 to VAR-376, VAR-379 — all five now carry a Crossref byline and
a journal, and the old wording would have sent a reader past the very independence
check that surfaced one overlap — and all six, VAR-307 included, still carry a
title-derived bibkey, which is now recorded on each); VAR-327's outlier gloss; VAR-351's
"different lines" assertion about a pair that shares L25; VAR-352's natural-log
gloss, which lives only in a figure caption; VAR-362's heritability qualifier;
VAR-369's and VAR-342's absent cell type; VAR-370's reversed gloss; VAR-377's
platform sentence; VAR-378's candidate count; VAR-381's missing third replication
cohort; VAR-382's finding-overlap with an out-of-block record.

**Shared `(doc_id, line)` anchors now declared on both sides.** Pre-existing and
undeclared: `PMC13753216 L123` (VAR-291/292), `PMC12547740 L23` (VAR-296/298),
`PMC12120114 L63` (VAR-301/302, one side only), `PMC11919142 L43` (VAR-303/304),
`PMC10890775 L18` (VAR-343/344), `PMC6349408 L19` (VAR-349/354) and `L25`
(VAR-349/350), `bio_af830efd6f52 L10` (VAR-359/377, one side only). Newly created
by this pass and declared on both: `PMC5600649 L42` (VAR-320/321),
`PMC12547740 L38` (VAR-296/297/311), `PMC13129441 L115` (VAR-322/323),
`med_a4a241257e11 L1` (VAR-314/326), `bio_8d0d37ad90b8 L27` (VAR-356/358). In every
case the quoted spans are distinct and the findings differ.

## Flagged or reported items left alone, and why

- **"In peer review" on VAR-282** — the corpus holds the published work as an
  abstract-only record, confirmed here by reading its `meta.json` in full, so what
  changed the recommendation is unread. (Reviewer E also reports two search routes
  returning only the preprint and the abstract record; this pass did not re-run
  them and the note says so.) The claim and topic now say only that the two
  abstracts differ. Not resolved either way.
- **Rehm as a fourth shared author on VAR-318** — turns on whether the ClinGen
  working-group roster counts, and that roster reaches this project only through a
  Crossref field, not a document. Left open in the note.
- **VAR-307/VAR-310's four-name overlap with the recommendations** — real if the
  Crossref field is, and the field cannot be checked in the document, whose
  `meta.json` has no `authors` key. Recorded as a Crossref-roster overlap and
  explicitly not as something checked. Reviewer E flagged it the same way.
- **The Dermitzakis thread (VAR-376, VAR-383 to VAR-385, VAR-348)** — a surname
  with one initial beside it, plus a citation string with no initials. Recorded on
  VAR-376 as enough to require a check and not enough to assert a shared
  laboratory. Not resolved.
- **The 317-sample comparison dataset in VAR-376** — not named in the abstract, so
  whether the comparison runs against the group's own cohort cannot be decided from
  the corpus. That unresolvability is now the record's qualifier.
- **The PacBio affiliation on VAR-380** — stated as a property of the affiliation
  block. No document in either block maps an author to an affiliation line.
- **The Wen consortium roster matches (VAR-364, VAR-365)** — `source.authors` is the
  journal version's roster while the document read is the preprint, so those matches
  describe a field that does not describe the document. Left as reviewer F left
  them, as a list so they need not be rediscovered.
- **VAR-299's "18"** — the number gate reports it absent from the cited lines. It is
  there, written out as a word. No change; noted on the record so the next pass does
  not chase it.
- **VAR-306's eight-against-nine, VAR-297/VAR-311's 37-against-23,
  VAR-301's PS4_PM, VAR-359's 94,712-against-94,713, VAR-362's 90 traits** — all
  source-internal inconsistencies already handled honestly by the records. Only the
  unrecorded one was added (VAR-303, abstract 24 against body 23) and VAR-359's was
  spelled out, since a chapter that adds the two components will not match the
  total it also cites.
- **VAR-319's promotable fact** — the authors do say the 242 were a chosen subset,
  on two lines this record does not cite. Flagged in the note as promotable rather
  than promoted, because anchoring it needs a judgement about whether it belongs in
  this record or its own, and that is a research decision rather than a correction.
- **VAR-384, VAR-385, VAR-363, VAR-364, VAR-365, VAR-366, VAR-287, VAR-288,
  VAR-290, VAR-294, VAR-305, VAR-306, VAR-315, VAR-316, VAR-317** — read, nothing
  to change.

## Out of block: reported, not patched

- **VAR-027** shares `med_0ed2036e6c0d L15` with VAR-282 and does not declare it.
  VAR-282 now declares it from its side. VAR-027 and VAR-028 also still title the
  work with the preprint's wording while VAR-281 to VAR-290 use the published title,
  so eleven records under one bibkey carry two titles for one work.
- **VAR-023** shares `PMC7338057 L25` with VAR-382, undeclared on its side, and the
  pair is the one case in either block where SCHEMA.md's *second* limb is in doubt:
  the quotes differ but VAR-023's whole claim is the count VAR-382's claim restates.
  A ruling is needed on whether VAR-382 should carry that count at all.
- **VAR-019** anchors the abstract line of PMC12660940 that repeats VAR-381's
  headline figures, which is why VAR-381 was re-anchored to the unused results line
  instead.
- **VAR-001 and VAR-002** carry no `note:` at all and four records share their L41
  anchor with only two declaring it (reviewer E's agent-A side check).
- The two stale-note hits outside these ranges (VAR-272, VAR-449) are unchanged
  from the base file.

## Where a review is itself wrong

1. **VAR-362 — reviewer F says the document does not state that the heritability
   shares are corrected for the number of QTLs.** It does, in the figure-8 caption,
   in those words. The note is still wrong to assert the qualifier, because a
   caption may not be the sole anchor for a fact, but it is wrong for a different
   reason than the review gives, and the note now says so.
2. **VAR-291 — reviewer E reports the 83 and 28 reference-set subtotals as
   unanchored and `check_claim_digits.py` disagrees.** The reviewer is right. The
   gate's `fetch` reads one line either side of every cited line, so citing L138 and
   L140 silently pulls in L139, where the subtotals are. L139 is now cited
   explicitly. That widening is a reason not to treat a clean digits run as proof
   of an anchor, and this pass did not run a strict exact-line variant of the check
   to find out how many other anchors it hides, so no claim is made about that.
3. **VAR-349 — reviewer F gives the Ensembl release as stated at L59, L61, L63 and
   L80.** Read with the case written out, the string appears at L55, L59 and L63.
   The reviewer's larger point — that the release *is* stated, so the note's caveat
   was removable — holds.
4. **VAR-323 — reviewer E attributes both the incompleteness caveat and the masking
   observation one way.** On L117 the acknowledgement that the effect may be partial
   carries the second group's citation, and only the masking sentence reads as the
   reporting authors' own. The claim now separates them.
5. **VAR-303 — reviewer E says three body lines give 23 of 31.** Two of them do;
   the third gives 23 without a denominator. The point stands — the body figure is
   repeated and the abstract's 24 is the outlier — and the note now states the
   detail correctly.

## Gates

Run on `EF.yml`, then on a scratch copy of the research file with the block merged
onto it.

| check | on `EF.yml` | on the merged copy |
|---|---|---|
| `verify_claims.py` | 37 checked, **0 problems**; 38 patches skipped | 355 checked, **0 problems** |
| `check_claim_echo.py` | 75 checked, **0** at 8 words | 355 checked, **0** at 8 words |
| `check_claim_digits.py` | 32 rewritten claims carrying a number, **1** flagged | 77 numbered claims in the block, **2** flagged, both explained below |
| `check_stale_notes.py` | 1 hit, pre-existing | 3 hits, **identical to the base file** |
| `merge_blocks.py --dry-run` | 0 added, 75 replaced, 355 total, **0 problems** | merge applied to the scratch copy, same counts |

Both corpus-reading gates were run directly on the final `EF.yml` as well as on the
merged copy, so the numbers above are for the file as it stands rather than for an
earlier draft; the merged-copy figures come from a run whose claims and `lines:` are
identical to the final file's, confirmed field by field.

The digits check went from **8 unanchored figures in this block to 2**. Both
survivors are accounted for: VAR-299's 18 is written as a word on its line, and
VAR-360's 96.1 is declared inside the claim as this record's own addition, which is
what the check's own message asks for. Every `fields=` line in the merge report
matches the intended set for that record, checked record by record.

## The two self-checks the brief requires

**Six-word shingles of every changed field, against the lines opened, each
record's own stored quote, and `E.md` and `F.md`.**

The first attempt failed this badly: **1,016 shared six-word runs**, including
single runs of 30, 22, 21 and 20 words against the review reports. The cause was
structural — notes had been rewritten from scratch with the review open, which is
exactly the failure the brief warns of. Two things fixed it. Notes were rebuilt as
named surgery on the record's own existing note, so most of the text is the
project's own prose and was never retyped; and the remaining new sentences were
reworded after re-reading the line.

The residue is **14 runs, none above 20 words**, and each was read:

- 8 are this pass quoting the record's **own previous wording** in a "this used to
  say" sentence — which the reviewers also quoted, so the overlap is with the record,
  not with the review (VAR-282, VAR-296, VAR-326, VAR-345, VAR-360, VAR-367,
  VAR-378, VAR-383). The longest, 20 words, is VAR-282's quotation of its own former
  claim.
- 2 are SCHEMA.md's own rule wording about shared anchors and author-affiliation
  mapping (VAR-356, VAR-382).
- The three `leads:` notes were shingled too, after the first version of the check
  looked at `claims:` only. One hit, 10 words, where a lead had taken reviewer F's
  gloss on the caption rule; reworded to SCHEMA.md's own phrasing, and the leads are
  now clean.
- 4 are proper nouns, record ids and figures: two institution names, a dataset name
  with a panel name, a list of three record ids, and one percentage with its noun.

Nothing else remains. Four rounds of rewording were needed to get there, and one of
them existed only because round two overwrote three of round one's rewordings
instead of extending them; that was caught by re-running the check rather than by
reading. `check_claim_echo.py` separately confirms no claim in the
merged file reuses eight words of any stored quote.

**Word-diff of every rewritten claim against its previous text.** All 29 were
diffed word by word. Every deletion is intentional and every one was checked for a
change of meaning. The two that needed a second pass and got one: the first draft
of VAR-302 had dropped the class number from the downgrades, and the first draft of
VAR-321 had dropped the 2015 guidelines that the 36 per cent is measured against.
Both are restored. VAR-312's first draft had also quietly changed a gene symbol to
match the cited line's abbreviation; the full symbol is back, with the discrepancy
recorded in the note.

## The notes' own attestations, checked

A note that says "read at L82, L86 and L103" is a claim about this pass's work, and
on review nine of them rested on reviewer E's or F's report rather than on a read
of mine. Every one was then opened and confirmed, and one was wrong in detail:

| attestation | result |
|---|---|
| VAR-299: the two PVS1 rows and their explanation | holds — both rows are nonsense variants, and the explanation line says the RNA result decided whether an in-frame rescue transcript could spare the nonsense codon |
| VAR-303: three body places give 23 | **imprecise, fixed** — two of the three carry the denominator 31 and the third gives 23 alone; the note now says which |
| VAR-307: the reference-list entry, and this document's metadata | holds — journal, year and DOI all match, and the `meta.json`, read in full, has no `authors` and no `journal` key |
| VAR-310, VAR-281: the same metadata point | holds, same read |
| VAR-376: the abstract-only record carries no byline | holds — its `meta.json` has neither field |
| VAR-319: the authors say the 242 were selected | holds, on both lines, and one of them also supplies what VAR-321 needed |
| VAR-352: the body line does not name the logarithm | holds |
| VAR-353: what the overlap line says, and the replication-definition line | holds, every figure |
| VAR-282: the preprint abstract's BP7 wording | holds |
| VAR-362: the methods trait list | holds — it sums to 90 and includes the metabolites |
| VAR-379: the abstract's distance-independence wording | holds, and it is about the method rather than its power, which the note already said |

Two statements were also narrowed as a result. **VAR-321's claim** used to end by
saying the per-category shares were counted per criterion "rather than one category
per variant"; the lines support the per-criterion counting but not the
non-exclusivity, which is an inference, so the claim now ends at "were applied" and
the inference sits in the note marked as this project's reading. **VAR-381's note**
no longer prints the third cohort's replication rate, because the line that carries
it is not one this record cites; the note gives the line pointer instead.

## One thing this pass did not verify for itself

VAR-282's note used to be written on reviewer E's report of two corpus searches —
a read of the published paper's PMC id returning nothing, and a title search
returning only the preprint and the abstract record. This pass did not re-run
either. The note now rests on what was read here instead: the abstract-only
record's own `meta.json`, read in full, which declares `text_access:
abstract_only` and carries no body. The note says so, and says the searches are
reviewer E's rather than this pass's.

## Leads written

1. The change value and the eFDR threshold behind VAR-347's 0.464 exist only in a
   figure caption, so the claim carries neither and the derived ninefold is gone
   from `topic:`.
2. No document in either block maps an author to an affiliation line, which is what
   makes three of this pass's independence findings readings rather than facts.
3. The unread primary behind VAR-313, VAR-324 and VAR-325.
