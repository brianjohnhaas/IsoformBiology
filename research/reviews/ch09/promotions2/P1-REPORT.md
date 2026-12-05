# Chapter 9 promotion pass P1: what was promoted, what was declined, and why

Block: `research/reviews/ch09/promotions2/P1.yml`.
14 new records, CAT-505 to CAT-518, and 26 note patches. `research/09-catalogs.yml`
was not edited.

Worklist: `research/reviews/ch09/promotions2/REQUESTS.md`.

## Two corrections to the worklist itself

- **The file carries ten LOAD-BEARING markers, not eleven**, on requests 1, 7, 8,
  12, 20, 24, 25, 30, 34 and 35. Requests 24 and 30 each name two records
  (CAT-335 with CAT-336, CAT-403 with CAT-404), which is the likeliest source of
  the count of eleven. Its own heading says "the four marked LOAD-BEARING", which
  is staler still. All ten are reported individually below.
- **Nine of the ten produced a record; the tenth, request 35, is kind 3 and was
  declined.** Request 24 is both: its authorship half was already a claim,
  CAT-495, which lead 80 says, so that half is a routing fix rather than a
  promotion, while its other half is new as CAT-510.

## The load-bearing ten, one at a time

### 1. Lead 7, the roughly 82,000 further models -> CAT-505 (PMC12679773 L30)

Promoted as the five transcript-biotype counts the line actually prints at
Ensembl v109: protein-coding 89,374, lncRNA 56,103, retained intron 34,074,
protein-coding CDS not defined 26,471, nonsense-mediated decay 21,347.

**Two things said about this figure do not hold, and neither is promotable.**

- The figure of about 82,000 is not in the paper. The line prints five category
  counts and no total for any subset of them, so that figure is the lead-writer's
  addition of three of them. CAT-505's note says so and gives no sum, on the
  precedent of lead 74's ruling against promoting a note's own arithmetic.
- The worklist, not lead 7, calls those three "most of the gap" between the two
  counting rules. They are not. Lead 7 itself says only that this line shows why
  the two counts differ, which is the weaker and defensible statement. Their sum, 81,892, is larger than the difference between the
  gene-biotype total this chapter carries and the transcript-biotype total of
  CAT-114, and in any case the two sides of that subtraction are different
  projects' releases, so the subtraction is not licensed at all. CAT-505's note
  carries the caution; the record of the number does not. CAT-179 and CAT-180,
  which the note names for the gene-biotype side, were opened in the file and do
  carry those totals, release 35 at 154,580 and release 41 at 167,599.
- L30 also does not state that these transcripts sit at protein-coding genes,
  which is the step the lead's explanation needs. Recorded in the note.

The record carries no `figure_idea`. An earlier draft proposed one that drew the
gene-biotype rule absorbing these categories, which is the explanation the note
disowns, so it was deleted rather than redrawn.

The claim was also stripped of two things an earlier draft of it carried: an
opening sentence that was lead 7's explanation rather than the line's statement,
and which is false of lncRNA besides; and a closing sentence asserting two
absences of the whole document, now scoped to the line that reports the five
categories.

Verified: quote byte-exact on L30; L29 and L30 both opened whole; the 89,374
repeat beside CAT-114 declared on CAT-505.

### 7. CAT-487's mitigation -> CAT-506 (PMC8969366 L97)

Promoted. Under STAR in place of the Subread aligner, the annotation that
package ships was again more accurate than both comparators.

**CAT-487's note needed amending on two counts, one wrong and one unsupported.
Both are corrected in the patch to it.**

- It says "the same ranking of the three annotations held". L97 says only that
  the winner held. It makes no comparison between Ensembl and the NCBI RefSeq
  build under STAR. CAT-506 carries the narrower statement.
- It calls STAR "a third party's aligner". That is unsupported rather than
  wrong: a within-document grep with the case spelled out puts STAR on L97 and
  on no other line of this document's corpus text, so there is no reference entry
  for it here and nothing read either way. CAT-506 names the aligner and claims
  nothing about whose it is.

CAT-506's claim calls the winning annotation only by the label L97 gives it,
RefSeq-Rsubread. What that annotation is — the April 2015 RefSeq build that the
Rsubread package ships as its default, with overlapping exons of one gene
collapsed — is on L34, which I opened to check, and is already carried by
CAT-487 and CAT-471; the claim does not restate it.

L97 also reports that Subread's own alignments gave the higher accuracy of the
two aligners in almost all comparisons; that is in the claim, because a writer
carrying the mitigation needs it.

Verified: L34, L96, L97, L98, L110 and L111 opened whole; shared anchor on L97
with CAT-487 declared on both, offsets computed (CAT-487's quote is on L110).

### 8. CAT-346's two-author overlap -> CAT-507 (PMC5547501 L3, L4, L5)

Promoted on the house byline pattern. PMC5547501 prints four names; two of them,
Baohong Zhang and Shanrong Zhao, are the **entire** byline of PMC4339237, the
read-mapping and gene-quantification evaluation behind CAT-217 and CAT-358,
printed there in the other order. Both address blocks name a Pfizer research and
development site at Cambridge, Massachusetts, spelled differently on each.

The overlap was computed from the two bylines by script, not read off by eye. One
pairing was rejected by hand: Chi Zhang against Baohong Zhang is a surname match
with a different forename. That a repeated name string is one person, and so that
the two results are not independent, stays in the note as this project's reading.

Verified: PMC5547501 L1 to L8 and PMC4339237 L1 to L8 opened whole.

### 12. CAT-035's GENCODE release -> CAT-508 (PMC11133395 L22, L24)

Promoted. The release is GENCODE version 38, stated once on L22 where the paper
introduces it and gives it the short name it then uses; the 78 per cent is on
L24 and uses only the short name. The claim also says the 78 per cent is over
the whole isoform set rather than the validated subset, because L22's
structural-category shares are over the subset and a chapter meeting both could
mix the denominators.

**An earlier draft of this record's note overstated the search for a second
statement of the release, and the note now scopes it.** Two within-document
greps with the case spelled out, one on GENCODE followed by a version word and
one on the release number in four spellings, matched L22 alone. Of the
document's other GENCODE mentions, L79 and L84 — its two methods lines that
mention GENCODE — were then opened whole and name no release, and L135 is a
reference entry for a GENCODE paper rather than a release statement, which the
earlier draft had miscounted as a version match. The document's remaining
GENCODE mentions were not opened, so this is "not found", not absent.

The structural categories are expanded in body text on L22 as well as in the
figure legend at L23, so this claim rests on the body and not on a caption.

Verified: L22, L23, L24, L79, L84 and L135 opened whole; three-way shared anchor
on L22 with CAT-035 and CAT-036 declared on all three, offsets computed and
disjoint.

### 20. CAT-332's "they built the smaller catalogue" -> CAT-509 (PMC5848618 L57)

**Split, as the house pattern requires.** The fact was promoted: those authors
state they added a transcriptome-curation function to their own tool, that its
filters removed 4134 novel transcripts from their mouse neural set, and that
their final data set held 9626 transcripts in categories they call known and
2344 novel ones.

The inference — that the comparison therefore favours a catalogue of their own
making — is kind 3 and was **declined**. It stays in CAT-332's note, now marked
as this project's judgement for the chapter to own in its own voice or leave
unwritten.

**The record cites L57 and L72, not L57 alone.** That the curated set is one of
the two references in the comparison is stated on L72, against the total RefSeq
on the other side; L57 is where the paper accounts for building it. Citing only
L57 would have left the first clause of the claim on an uncited line.

Verified: L33, L57, L64, L65 and L72 opened whole; shared anchors on L57 (with
CAT-309) and on L72 (with CAT-309 and CAT-332) declared on all three records,
offsets computed and disjoint on both lines. The curated total CAT-309 takes
from L72 is not re-derived, because adding the two components here would be the
book's own arithmetic.

### 24. CAT-335's and CAT-336's notes -> CAT-510 (PMC12047274 L46), plus a routing fix

**Half of this request was already a claim.** The five-of-eight authorship
overlap with the consortium exercise, and the shared opening institute, are
CAT-495, written by an earlier pass and routed to the benchmarks topic; lead 80
records this. It was not duplicated. What those two sections need is for CAT-495
to be routed to them as well, which is a plan change and not a promotion.

The other half was note-only and is now CAT-510: the long-read side of the
comparison is the reporting authors' own annotation, which they call theirs on
the line where they set it against the public NCBI annotation release 102,
described there as produced from short reads by NCBI's own pipeline.

**The record cites L41 and L46.** L46 gives only the possessive, "our LRB
annotation", so the clause saying they built it rests on L41, where they state
that they applied their strategy to that genome draft, generated the models and
filtered them. An earlier draft cited L46 alone and left that clause on an
uncited line.

Verified: L41, L42 and L46 opened whole; shared anchor on L41 with CAT-313
declared on both, and this record's quote is on L46, so it overlaps nothing
there. Patches on CAT-335 and CAT-336 point at both CAT-510 and CAT-495, and
CAT-495 now points back.

### 25. CAT-298's consortium overlap -> CAT-511 (bio_5ad22e916d23 L2)

Promoted. Two of the twelve names on that benchmark's byline are printed
identically on the consortium benchmark's: Mei R. M. Du, second there, and
Matthew E. Ritchie, last and asterisked.

**A third pairing was checked and rejected**, which the request's "two" did not
mention: this byline's Yunshun Chen against the consortium's Ying Chen is a
surname match only. The note records the rejection, so a later reader does not
have to re-derive it. The asterisk convention is not explained on the line, so
the claim says only that the name is marked.

Verified: bio_5ad22e916d23 L2 to L4 and PMC11543605 L3 to L4 opened whole;
overlap computed by script; shared anchor on L2 with CAT-298 declared on both
(CAT-298's quote is the competing-interests statement on L124, opened).

### 30. CAT-403's and CAT-404's notes -> CAT-512 (PMC9486585 L3)

Promoted. Three of the five names on PMC9486585's byline are printed identically
on the GENCODE report's byline at PMC9825462 L3: Fernando Pozo, Laura Martínez
Gómez and Michael L Tress, accents and the absent point after the initial
included.

**The request's "three" belongs to CAT-403 only, not to CAT-404.** PMC9579139's
byline, which I also opened, shares only Fernando Pozo identically; its Michael
L. Tress differs by the point. CAT-512's note says so and CAT-404's patch says it
again, so a chapter sentence cannot extend the three names to that paper. Of the
remaining two on CAT-403's byline, Jesús Vázquez is not on the GENCODE line at
all, and that line's Jose Manuel Gonzalez is a different surname from José Manuel
Rodriguez.

Verified: PMC9486585 L3 to L5, PMC9825462 L3 to L5 and PMC9579139 L3 to L5
opened whole; overlaps computed by script for all three pairs; shared anchor on
L3 with CAT-403 declared on both (its quote is the address line at L4).

### 34. CAT-371's threshold provenance -> CAT-513 (PMC6260756 L73)

**Split.** The facts were promoted: the alternative to the ten-sample rule
admits a transcript whose expression reaches the level of the outliers among
already known transcripts, which the methods put at a TPM above 13.87; the
pre-mRNA step works from RefSeq and GENCODE intron annotations; and the
pseudogene step is defined by identity to a known transcript, which is as far as
L73 goes — it does not name RefSeq or GENCODE for that step, and the patch to
CAT-371 now says so rather than repeating that note's looser wording. All three
facts are on L73 and CAT-371's note is right about all three.

The conclusion — that the filter is therefore partly circular with respect to
those catalogues — is kind 3 and was **declined**, and is now marked as such on
CAT-371. An earlier draft of CAT-513 opened by saying the rules were calibrated
on the catalogues the project extends rather than on an outside measurement,
which is that same conclusion in softer words; the claim now says only that the
methods state what each of the three rules is defined against. The claim also
leaves the 90-per-cent length ambiguous, because the line does not say whether
it is the novel transcript's or the known one's.

Verified: L73 and L30 opened whole; shared anchor on L73 with CAT-371 declared on
both, offsets computed and disjoint. The same threshold and the same derivation
appear a second time on L30 for the novel-protein-coding screen; L30 is
CAT-375's anchor and is not cited here.

### 35. CAT-182's force -> DECLINED, kind 3

Not promoted, and it should not be sent at again. CAT-182's note calls this "the
clearest published instance of a label changing without any new evidence about
the molecule". Both halves are this project's judgement: a superlative over the
literature, and an absence. L124, opened whole, gives the historical treatment,
the change, the release it applies from and the pangenome reason, and says
nothing about how strong a case it is or about the absence of new evidence.
L125 names a gene carrying the new flag but is a figure legend and cannot be the
sole anchor for a fact.

CAT-182's claim already carries the rule change, its release and its stated
motivation, which is everything anchorable here. The note is now marked kind 3,
so the chapter states the force of the case in its own voice or not at all.

## How far down the other requests I got: five of the other 32

Five more were promoted, chosen because two leads name them promotable and three
were cheap reads on documents already open.

- **Request 36, CAT-211's three releases -> CAT-514 (PMC10614308 L42).** Lead 69
  was right: the releases are on a body line, not caption-only as a records audit
  had listed. The claim gives GENCODE release 41 and RefSeq release 110 with
  their protein-coding gene, transcript and distinct-protein-sequence counts.
  The region, the primary chromosomes, is stated for the GENCODE figures and not
  for the RefSeq ones, so the claim says the two sets are not given on one
  footing and draws no comparison across them; an earlier draft did. **The claim
  also stops short of saying these are the releases behind CAT-211's comparison,
  because no line says so.** I opened L67, CAT-211's own anchor, and it names
  RefSeq, GENCODE and CHESS with no release or version for any of them; L64 names
  RefSeq v110 in a neighbouring comparison. The tie is lead 69's reading and this
  project's, and it now sits in CAT-514's note as such.
  **The CHESS version is not on that line**; it is on the body line CAT-042
  quotes, so a sentence naming all three releases needs both records. Shared
  anchor on L42 with CAT-042 and CAT-181 declared on all three; CAT-042's quote
  was not located on L42 or its neighbours, so it sits on another of the lines
  that record cites.
- **Request 29, second half (lead 70) -> CAT-515 (PMC13041807 L13,L28).** The
  second form of the published novel-isoform spread, up to 26 to 70 per cent with
  three citations, against the 20 to 70 per cent that CAT-276 takes from L13.
  Both forms, read whole, are that work's survey of other groups' fractions and
  not a measurement of its own. **L13 is cited as well as L28, because the claim
  names both forms**; an earlier draft cited L28 alone and called L13 the paper's
  abstract, which no line states. L28 is a long results paragraph already
  carrying four records' quotes; this is a fifth, allowed on SCHEMA's per-pair
  test, and all ten pairs of offsets were computed and are disjoint.
- **Request 31, CAT-125's significance test -> CAT-516 (PMC9579139 L43).** The
  gap is between the longest coding sequence on one side and both curated rules,
  APPRIS principal and MANE Select, on the other, which is how L43 states it; the
  difference is significant on a two-tailed Fisher exact test at p below 0.00001
  on the same line as the result, and the longest coding sequence misses 535
  pathogenic variants across ClinVar as a whole. Fisher also appears at L98,
  which was not opened and is not cited.
- **Request 17, CAT-269's detection caveat -> CAT-517 (PMC12675792 L30).** The
  authors qualify their own population-specific label on the line that defines
  it: such a transcript may be present in other populations at levels that keep
  discovery from finding it. The reading that the label therefore records the
  reach of their discovery step rather than where a transcript exists is this
  project's, and sits in the note rather than in the claim.
- **Request 10, CAT-348's own framing -> CAT-518 (PMC8145802 L88).** They
  introduce the single-read result as one example isolated in real data, call it
  an edge case, and close the line by saying their own comparison carries an
  extreme amount of differential expression next to a typical experiment.

So 15 of the 42 requests are addressed and 27 are untouched. Of those 27, these
are the ones a next pass should take first, with what I learned in passing:

- **Request 13 (CAT-244's discovery tool).** Promotable and cheap: the tool is
  named in body text at L109 of PMC11863200, which CAT-244 already cites, and the
  note says the release is also at L84 with the version number mistyped there.
  L109 already carries CAT-464's quote at offset 103, so compute offsets.
- **Request 15 (CAT-247's two comparison catalogues).** Promotable; CAT-247's
  note names them and its anchor L33 already carries three other records' quotes.
- **Requests 5, 9, 14, 16, 18, 28, 37, 38, 39, 40, 42, 2.** Not assessed against
  their lines. Request 2 and request 32 are both absences stated of a document
  ("the caption states no rule", "the paper states no reason") and are likely
  kind 2 or kind 3; they should be sorted before anyone is sent at them.
- **Requests 3, 6, 41.** Request 3 is a series-placement rule for the prose and
  request 41 is a distinction the chapter must draw, so both read as kind 2 from
  the request wording. Request 6's "the authors built none of what they counted"
  is a byline-shaped fact and probably kind 1.

A one-line disposition for every request not covered above, so none is lost:

- **4** (the dropped-or-re-identified qualifier) — kind 1 in form, since it is a
  property of what that paper counted, but it needs the line behind CAT-141's
  wording read first; not attempted.
- **5** (CAT-185, why directional counts exceed the total) — kind 1 if the paper
  says a transcript can change more than once; not attempted, and the arithmetic
  must not be promoted if it does not.
- **11** (lead 77, the selenoprotein audit's byline) — kind 1 and ready: lead 77
  records the byline at bio_a487cb086e36 L2, not L3, and names the overlap. A
  byline record on the CAT-507 pattern would close it.
- **22** (CAT-303's note pointing at CAT-299) — not a promotion. The facts are
  already inside CAT-299's claim; the request itself says so and asks for either
  a routing change or a clause, as with request 24.
- **23** (CAT-242, CAT-241, CAT-261) — three absences stated of papers ("neither
  paper states a per-transcript expression threshold", totals the paper does not
  reconcile), and lead 74 has already ruled the arithmetic under CAT-242
  unpromotable. Sort as kind 2 or 3 before dispatching anyone.
- **29, the lead-42 half** (no study rescored one catalogue against a series of
  releases) — an absence in the corpus, so not promotable; lead 42 is its home
  and the book must say it in its own voice. Only the lead-70 half was
  promotable, and that is CAT-515.
- **19's promotable sub-items**, which the request files under an absence and
  which are not absences at all: CAT-329's annotation release (Ensembl 91),
  CAT-319's calibration by withholding one chromosome, CAT-484's "not entered by
  their developers", CAT-321's no-distinguishable-region bound, and the
  two-author tie between the manatee filter and the classifier group. All five
  read as kind 1 and none was attempted. The absence in request 19 itself, how
  many PCR-confirmed transcripts a filter discards, is lead 53 and is not
  promotable.
- **7's, 8's, 12's, 20's, 24's, 25's, 30's, 34's siblings** are all covered
  above. **9** (CAT-219's five-set ordering) was not attempted and lead 73 warns
  that CAT-219's caption-only status was never re-checked, so the body should be
  grepped with the case spelled out first.

## Requests I declined, and which kind of note each was

- **Request 35, CAT-182's force.** Kind 3: a superlative over the published
  literature plus an absence. Declined in full; see above.
- **Request 20's second half, CAT-332's "their comparison favours".** Kind 3.
  The fact under it was promoted as CAT-509; the inference was not.
- **Request 34's second half, CAT-371's circularity.** Kind 3. The three
  provenance facts under it were promoted as CAT-513; the conclusion was not.
- **Request 33, CAT-123's ascertainment circularity.** Not attempted, and the
  request is right that it needs a differently sourced claim rather than a
  promotion: its own note marks it as the project's reading, which makes it kind
  3.
- **Requests 21, 26, 27, 19, and the absence in lead 40.** Out of scope by the
  dispatch: all are absences in this corpus, which lead 80 already ruled
  unanchorable, and they belong in the book's own voice with the search named.
- **Every byline inference I wrote** is marked kind 3 inside its own note, on
  the chapter 10 pattern: the claim states the printed strings and the note says
  that reading a repeated string as one person is this project's step.

## Things I noticed that belong to other passes

Not acted on, per the dispatch.

- **CAT-273's 45.54 per cent twice is NOT a transcription error.** The records
  pass lists it as looking like one. PMC13041807 L28, read whole, does give the
  same figure to two decimal places for two of the three platforms in that
  GENCODE comparison, with a different one for the third. The record matches the
  line, so the records pass can close that item without re-reading.
- **Lead 7's arithmetic does not hold**, as set out under request 1 above. It is
  a lead rather than a record, so a records pass may want it anyway.
- **The base file holds 406 claims, and its highest id is CAT-504 with 98 unused
  ids below it.** New records took CAT-505 upward on the convention that ids run
  on. A plain `grep '^- id:'` finds only 376 of the 406, which is how an earlier
  count went wrong; load the YAML instead.
- **A sibling agent is committing in this repository while this pass ran.** HEAD
  now contains an intermediate build of this block, committed at about 07:45
  along with another agent's `coverage/R2.md`. The file in the working tree is
  the finished one. Nothing was committed from here.

## Gates and self-checks

On the block:

- `verify_claims.py`: 14 claims checked, 0 problems; 26 patches correctly
  recognised as note-only and skipped. **Every new record's quote verifies
  byte-exact on the lines it cites.**
- `check_claim_echo.py`: 40 entries checked, 0 reusing a stored quote at eight
  words.
- `check_claim_digits.py`: 8 claims with numbers, 0 carrying a figure that is not
  on its cited lines. Two findings were fixed rather than argued: CAT-512 had
  carried a year belonging to the other document in the comparison, and CAT-514
  was restated when the echo gate caught it reusing its own quote.
- `merge_blocks.py --dry-run`: 14 added, 26 replaced, 420 claims total, 0
  problems. It reports fourteen shared anchors involving the new records, on
  PMC11133395 L22 and L24, PMC5848618 L57 and L72, PMC6260756 L73, PMC8969366
  L97, PMC9486585 L3, bio_5ad22e916d23 L2, PMC10614308 L42, PMC12047274 L41,
  PMC13041807 L13 and L28, PMC9579139 L43, PMC12675792 L30 and PMC8145802 L88.
  **Every one is declared on both sides and every pair of offsets was computed in
  the fetched text of the line rather than assumed**, including all ten pairs on
  PMC13041807 L28, which now carries five records. No pair overlaps.
- **Merged onto a scratch copy of the base and re-run in full**: 14 added, 26
  replaced, 420 claims, 0 problems; `verify_claims.py` over all 420 claims of the
  merged file reports **0 with problems**; the echo gate over all 420 reports
  nothing; and the digit check over the 14 new ids reports nothing.
  `research/09-catalogs.yml` and `references.bib` are untouched — the merge
  rebuilds the bibliography, and it came back byte-identical.

Beyond the gates:

- **Every quote is a slice, never retyped.** Each one was cut out of a dumped
  line file by a script between two ASCII anchors, which is why the en-dash in
  CAT-515 and the "≥" neighbourhood in CAT-513 survive.
- **Every source block was copied out of the base file by that script**, so no
  bibkey, DOI, author list or `preprint:` flag was retyped.
- **Patches were built by appending to the stored note string**, not by
  retyping it. A word-diff of all 26 shows 25 are append-only, with zero words
  removed; the twenty-sixth, CAT-487, replaces 18 words with a longer passage,
  which is the correction described under request 7. **No other note lost a
  single word.**
- **Shingled every field I wrote at six words** against the 32 dumped line files
  and against REQUESTS.md, three times: after the first batch, after the second,
  and after the last round of corrections. Eleven findings were rewritten in
  all. Five were claims carrying source phrasing: CAT-508's structural-category
  wording, CAT-513's identity rule, CAT-514 twice, and CAT-516's ClinVar clause.
  Six were notes carrying reviewer paraphrase from REQUESTS.md: CAT-507,
  CAT-508, CAT-511, CAT-512, CAT-517 and the patch to CAT-348.
- **Residue left, and why.** One source echo remains, CAT-505's biotype names
  beside their counts, which is controlled vocabulary with no synonym and is
  disclosed inside that record's own note. The request-file echoes that remain
  are: "two-tailed Fisher exact test" in CAT-516, a test's name; "printed
  identically on the byline" in CAT-511 and CAT-512, which is this file's house
  phrasing from CAT-403, CAT-404, CAT-496 and CAT-497 rather than the request's;
  the wording of CAT-487's withdrawn sentence quoted in CAT-506, and of
  CAT-335's and CAT-182's own sentences quoted where they are promoted or
  declined, which cannot be avoided when naming what is being changed; and
  record ids and numbers.
- **Extracted every document-and-line label from what I wrote and diffed it
  against the reads I made, three times.** Round one found three line references
  in my own notes that I had not opened: PMC8969366 L110, PMC5848618 L72 and
  bio_5ad22e916d23 L124. Round two found a claim describing PMC13041807 L13 as
  the paper's introduction; opening it showed it is the abstract, and the claim
  was corrected. Round three found PMC8969366 L34, which a note of mine
  described from CAT-487's account of it. In every case I opened the line rather
  than softening the sentence, and each held what the sentence said. **The only
  line labels left in my text that I have not opened are PMC9579139 L40 and
  L98**: L40 appears only as a statement of which lines CAT-125 cites, and L98
  only in CAT-516's own note saying that it was not opened and is not cited.
- **Disclosure on truncated views, which this project's brief singles out.** I
  never piped a corpus read through `cut`; every read went whole to its own file
  in my scratch subdirectory, and `cut` was used only to shorten what I printed
  to screen. Five of those printed views were shortened, so after the last review
  round I grepped the whole dump files for everything my sentences assert from
  them: PMC11133395 L79 and L84 contain no "38" anywhere in their 1,299 and 1,181
  characters, so "name no release" holds; PMC13041807 L13 carries the 20-to-70
  clause in its 1,510; PMC5848618 L72 carries all three of the strings CAT-509's
  note rests on in its 4,183; and PMC9579139 L43 carries the Fisher clause, the
  APPRIS-and-MANE wording and the 535 figure in its 597. All five held, so
  "opened whole" stands for every line I cite.
- **Re-read all 14 final claims against the dumped lines**, after the
  substitutions rather than before, which caught four defects no gate sees: six
  sentences across CAT-505, CAT-513, CAT-514 and CAT-517 that stated this
  project's inference or an unscoped absence instead of what the line says;
  CAT-506 attributing the winning annotation to the authors' own package on a
  line that gives only its label; CAT-516 naming "the two selection rules" where
  L43 sets one rule against two; and CAT-509's first clause resting on L72,
  which the record had not cited.
