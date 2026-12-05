# Chapter 9, final pass: the drop of CAT-365 and the CAT-299 ordinal

Block: `research/reviews/ch09/final/F.yml` — nine records, four whole and five
note-only patches. Nothing in `research/09-catalogs.yml` was edited by this pass.

## 1. The duplicate, confirmed before acting

Read `PMC4502323` L41 in full and both claims, and recomputed the offsets.

| record | quote span in L41 | sits in |
| --- | --- | --- |
| CAT-133 | 130-233 | the line's second sentence, which runs 112-336 |
| CAT-365 | 268-336 | the same sentence |

The sentence boundaries in that line fall at 110 and 336, so **both quotes are
inside one sentence**: CAT-133 takes the GENCODE Comprehensive half, CAT-365 the
`compared with just ...` half that completes it. Both claims then state the whole
comparison, both arms and both datasets. CAT-365's figures are 29,376, 3.1,
9,974, 1.1, 1.7 and 0.9; CAT-133 carries all six of those plus the two ESP counts
22,499 and 11,147, so every figure the dropped record had is already in CAT-133
and it contributes no measurement of its own. Non-overlapping quotes are a necessary
condition for a legitimate shared anchor, not a sufficient one; the second
condition, that the two records state different findings, fails here.

Two further things found while reading, both against CAT-365:

- its note sourced the RefSeq NXR composition to **L28, a row of Table 1**.
  SCHEMA.md forbids a caption or table row as a sole anchor. The same definition
  is in body prose on L23 and in the methods on L57 and is already claimed at
  CAT-409, which is where CAT-133's amended note now points.
- its "one tool" was indeed uncited: the tool is named on L39 and its version on
  L63, and CAT-365 cited only L41.

**The drop itself is a hand edit.** Remove the record `- id: CAT-365` from
`research/09-catalogs.yml` (it begins at line 11019 of the file as it stands).
That takes chapter 9 from 407 claims to 406.

## 2. What moved, and where it went

CAT-133 is the survivor. Its lines widened from `L41,L57` to `L41,L57,L62,L63`
and its claim gained one clause; the rest of the move went into its note, with
each item pointed at the record that **claims** it rather than restated as a
note-only qualifier.

| item the worklist asked to move | where it now lives |
| --- | --- |
| the call sets | L62, now cited by CAT-133; the cohorts are claimed at CAT-472 and the ESP capture provenance at CAT-410 |
| the per-pair denominator | CAT-133's note, from the cited L41's own scoping of its counts to variants mapping to both genesets |
| discordant against unique | CAT-133's note; the three definitions are claimed at CAT-410 and the dominance of the unique class at CAT-134 |
| one project assessing its own work | CAT-133's note, pointing at CAT-407 (byline, addresses), CAT-408 (the first-person recommendation), CAT-411 (how the set under test is made) and CAT-498 (overlap with the framing review) |

On the last of those: `PMC4502323` **does** name the parties that produce the
annotation it tests. Its introduction says the GENCODE consortium was set up to
produce a reference annotation for ENCODE and that the set combines the HAVANA
group's manual annotation with Ensembl's computational annotation (L17), and its
methods describe that merge as what the released set is (L54, L55, claimed at
CAT-411). **What no line states is that this paper's authors are those
parties.** The contributions paragraph at L67 assigns only this study's tasks,
and the acknowledgement at L87 lists NIH, Wellcome Trust and Spanish ministry
grants without tying any of them to producing the annotation. That negative is
scoped to the lines read on this pass plus a case-explicit within-document grep
for HAVANA, consortium, funding, grant, acknowledgement and contribution. So the
amended note says the producers-scoring-their-own-set reading is this project's
inference, for the book to state in its own voice — rather than carrying
CAT-365's flat "This is GENCODE assessing GENCODE" behind the citation.

One clause went into CAT-133's **claim** rather than its note: that the variants
were annotated throughout with one tool, Ensembl VEP version 76 (L63). The worklist's four
items omit it, CAT-365's claim carried it, and **no surviving claim says the tool
was held fixed in this comparison.** CAT-131, CAT-215 and CAT-364 all say it, but
of a different study (`PMC4062061`), where it is the control that separates
annotation from software. Leaving it in a note would have made it uncitable.

An error in CAT-133's existing note was found and withdrawn: it said the cited
methods line named "both releases and the VEP version". L57 names the releases
and the main-chromosome restriction; **the VEP version is on L63**, which is why
L63 was added.

### An open defect found while reading those methods, reported not rewritten

Reading L56-L63 in order shows that **the document gives two release numbers and
does not say which geneset release the variant run read.** L57 sits under the
methods heading at L56 for the transcript comparison and names GENCODE v21 and
Annotation Release 106 by way of its Ensembl 77 import. The variant-annotation
methods have their own heading at L61, and under it the mapping to the assembly,
the tool and the filtering scripts are all on **Ensembl release 76** (L62, L63),
with only the VEP flags naming the two genesets — no geneset release. The
expression analysis under a third heading runs on **GENCODE v19** (L60), so this
paper does change release between sections.

CAT-133's claim attributes v21 and Release 106 to the discordance figures. That
attribution predates this pass and is carried identically by CAT-134, CAT-135 and
CAT-368, so it was **not** rewritten here; the note states both release numbers
and their scopes, and flags the attribution as an open question. Nothing was
reconciled from memory.

## 3. Records changed

| record | form | fields | what changed |
| --- | --- | --- | --- |
| CAT-133 | whole | claim, evidence, note | one-tool clause; lines widened to `L41,L57,L62,L63`; note rewritten to absorb the move, correct the VEP sentence, scope the own-work negative, declare four shared anchors from recomputed offsets, and name the topic it now has to cover |
| CAT-299 | whole | claim, note | ordinal opener replaced (section 5) |
| CAT-366 | whole | claim, note | "The same authors" replaced by naming the comparison; closing phrase moved off an eight-word verbatim run of L49 |
| CAT-368 | whole | claim, note | "The sizes behind those numbers" replaced by naming the comparison; reciprocal sentence updated because CAT-133 now declares the L57 pair; CAT-135's unresolved conflict recorded from this side too |
| CAT-407 | patch | note | its "all four of which say those authors built GENCODE" no longer holds of CAT-133 |
| CAT-408 | patch | note | its description of CAT-133's note dated to the promotion |
| CAT-409 | patch | note | its "CAT-133's note attributes this definition to Table 1" no longer holds |
| CAT-472 | patch | note | declares the new shared L62 anchor with CAT-133 |
| CAT-498 | patch | note | "Written for CAT-365" repointed at CAT-133 |

## 4. Still referencing the dropped record after this block merges

Three places, none of which this block can reach.

1. **`research/09-catalogs.yml`, lead 57.** Its `why` ends "a review whose second
   author also co-authored CAT-365 to CAT-368". `merge_blocks.py` only ever
   appends leads, so this is a **hand edit**: the range should read CAT-366 to
   CAT-368. The worklist's "Lead 57" is correct — `writer_input.py` indexes leads
   from zero and prints that index, and 57 is the 58th of the file's 82 leads.
   Note that CAT-367 does not exist, so the range was already loose.
2. **`research/reviews/notes-ch09.md` line 131**, "CAT-365 to CAT-368 are GENCODE
   assessing GENCODE". Same hand edit. That file is the chapter's cross-cutting
   notes file rather than a research file.
3. Historical review artefacts, left as the record of what was reviewed:
   `ch09/F.md` (lines 54, 86, 208, 454, 458, 474, 547), `ch09/NOTE-AUDIT-EF.md`
   (212, 534, 701, 1362), `ch09/rulings2/REPORT.md`,
   `ch09/rulings2/OUTSTANDING.md` and `ch09/promotions/Q3.yml`.

Checked and **not** affected: lead 79 scopes itself "CAT-281 to CAT-393" but then
lists its fourteen ids explicitly, and CAT-365 is not among them. Every id range
in the file's claims, notes, topics and leads was scanned for one bracketing 365,
allowing "to", "through", hyphen, en dash, em dash and an omitted second
`CAT-`; those two are the only hits.

Four records in this block mention the dropped record without naming its id
("the record dropped on that pass as a duplicate of CAT-133"). That is deliberate
provenance, in the form this file already uses elsewhere.

## 5. CAT-299: the ordinal is not load-bearing

`CAT-299`'s claim opened "A second benchmark of long-read isoform detection".
Rewritten to "A benchmark that scored long-read isoform-detection methods on
their precision and sensitivity", which is what the already-cited L38 says the
simulated arm was for — and the simulated arm is the arm this claim describes.
Nothing else in the claim was touched.

The ordinal is not load-bearing. CAT-299 compares itself with nothing earlier,
and the topic it sits under, "benchmarks outside the consortium", holds thirteen
records drawn from nine different sources, so "second" is a count of results and
an arbitrary one. A grep for ordinal openers found one other, reported here neutrally rather than
judged: CAT-216, whose claim opens "A second attempt at the same measurement,
with a different annotation tool and later releases of". It is on a third
question again, and the worklist says one such opener remains, so whether it
needs the same treatment is the orchestrator's call. **No bar was ruled for
CAT-299's question**, as instructed, and its note records only what the opener
now rests on.

No record's note calls CAT-299 the second benchmark; the phrase appears only in
the review documents.

## 6. Topic

The two records carried different topics, and `writer_input.py` routes a record to
a chapter section by keyword-matching `topic:`, or by an explicit `by_id`
override. So the topic question is a routing question.

**The worklist is slightly wrong here**: dropping CAT-365 does not leave the topic
string "annotation-dependence of a reported result" empty, because CAT-366 still
carries it. What leaves that topic is these figures. CAT-133's note now says so,
and says a writer working that topic must take them from CAT-133.

Recommendation, not applied: CAT-133's own topic, "catalogues against each other",
is right and should not change. When `research/drafts/ch09/routes.json` is written
— it does not exist yet, unlike ch07's and ch08's — route CAT-133 by id into the
section that takes "annotation-dependence of a reported result", or the figures
reach that section through a note alone.

## 7. Gates

On the block, all clean:

```
verify_claims.py        4 claims checked, 0 problems, 5 note-only patches skipped
check_claim_echo.py     9 claims checked, 0 reusing a stored quote at 8 words
check_claim_digits.py   2 claims with a number, 0 carrying a figure off its cited lines
check_stale_notes.py    0 findings
merge_blocks.py --dry-run   0 added, 9 replaced, 407 total, 0 problems
                            CAT-133 claim numbers: lost [], gained ['76']
```

`check_claim_digits.py --ids CAT-133` flagged "1000" against the old `L41,L57`
before this pass; widening to L62, the methods line that names the 1000 Genomes
Project and the release used, clears it.

**None of these gates can see a word dropped from a claim**, and an edit to
CAT-133's claim did drop one: every gate above passed while the claim read "of
the 1000 variants". Each of the four rewritten claims was therefore diffed
against its previous text word by word, and the only differences are the intended
ones — the clause inserted in CAT-133, the opener in CAT-299, and the antecedents
in CAT-366 and CAT-368.

Merged onto a scratch copy, CAT-365 then removed there, and re-run on the result:

- `check_stale_notes.py` reports **the same 24 sentences as the untouched base
  file, byte for byte**, so neither the block nor the drop falsifies a note
  anywhere in the chapter that this gate can see.
- `verify_claims.py`: 406 claims checked, 0 problems.
- `check_claim_echo.py`: 406 claims, 0 findings.
- `check_claim_digits.py`: 282 claims with a number and **36** findings, against
  283 and **37** on the untouched base. The delta is exactly CAT-133's "1000";
  CAT-365 carried numbers but no digit finding, or the drop would have cost two.

**The merge and the drop are one step.** Five of these notes say a record "was
dropped on 2026-12-05", so the block should not be merged and left sitting while
CAT-365 is still in the file. Also: `promotions/Q3.yml` holds CAT-498 and
`corrections/EF.yml` holds CAT-299, both already merged and byte-identical to the
base, so there is no ordering problem now — but re-merging either of those blocks
after `F.yml` would silently restore the pre-F versions of those two records.

The stale gate compares numbers only, so three notes that **describe CAT-133's
old note** needed reading by hand, and all three are patched in this block:
CAT-407, CAT-408 and CAT-409. One pre-existing miss of the same kind is reported
rather than fixed, being outside this block: **CAT-177's note says "CAT-368 does
not yet declare the pair", and CAT-368's note has declared it since 2026-12-04.**
Related and also untouched: CAT-131's note says "these authors built neither
RefSeq nor Ensembl, which distinguishes this from CAT-130 and CAT-133 to
CAT-135", which rests on the same inference CAT-133's note now scopes.

Shared anchors were re-derived by locating each sharing record's quote in its own
cited lines, not by reading its note. On L41 CAT-133's quote runs 130-233 and
CAT-134's is not in that line at all, sitting on L40 from 272. On L57 only
CAT-108's quote is actually in the line, from 1114; CAT-134's, CAT-135's,
CAT-368's and CAT-409's are on L40, L33, L33 and L23. On L62 neither CAT-133's
quote nor CAT-472's is in the line, CAT-472's being on L39 from 358. L63 is cited
by no other record. The merge report gains the row `PMC4502323 L62: CAT-133,
CAT-472`, declared on both sides, and the row `L41: CAT-133, CAT-134, CAT-365`
becomes a legitimate pair once the hand drop is made.

## 8. Contamination check

Every field this pass changed was diffed against its previous text, and each
changed span, plus five words of context either side, was shingled at six words
against five corpora: the **full text of both documents** (`cat --full`, not just
the lines opened); every stored `quote` in `research/09-catalogs.yml`; **the
dropped record's own claim and note**, which is the text this pass was told not
to copy; the claim and note of **every other record in the file**; and the review
documents this pass read or displayed lines from
(`rulings2/OUTSTANDING.md`, `rulings2/REPORT.md`, `notes-ch09.md`, `ch09/F.md`,
`ch09/NOTE-AUDIT-EF.md`, `ch09/E.md`).

**No changed span overlaps either document's text at six words**, after one fix:
CAT-133's note had reproduced six words of L62 in naming the ESP release, and now
reads "the ESP's last release, which that paper labels ESP6500". Two further
rewrites came out of the wider check. The note had carried a seven-word run of
**the dropped record's** denominator sentence, and now states the denominator per
pair in its own terms; and it had carried a phrase for the independence reading
that also appears in the review documents, now replaced. **Nothing from the
dropped record and nothing from either source survives in any changed span.**

This report was shingled against the same corpora. Its remaining hits are all
deliberate quotation marked as such: the claim opener being removed ("A second
benchmark of long-read isoform detection"), which the worklist quotes for the
same reason, and the worklist statements quoted in section 9's verdict table. No
phrase of either source survives anywhere in it.

Residue left, and what it is. Against the sources: none. Against this file's own
records, nine shingles, every one of them house phrasing or a deliberate
quotation — the shared-anchor formulas ("this record's quote is on", "in
different lines of the pair and the findings differ", "this record's quote runs
from"), the amendment formula ("Amended 2026-12-05", "the claim opened"), the
cross-reference formulas ("rather than from that paper's Table 1", "the paper's
own account of how the"), "to state in its own voice", and CAT-108's own words
"those authors are GENCODE's own annotators", quoted in CAT-407's patch to say
which form that record carries. Against the review documents, one: the topic
string "annotation-dependence of a reported result", a field value.

Also left: record ids, line labels, offsets, the figures in CAT-133's claim, the
dataset and release names (GENCODE v21, RefSeq Annotation Release 106, Ensembl
77, Ensembl VEP version 76, RefSeq NXR, GENCODE Basic and Comprehensive, ESP6500,
1000 Genomes, GRCh38, Caenorhabditis elegans), the tier strings SCHEMA.md and
AGENT-BRIEFS.md prescribe, and the unchanged parts of seven notes.

One pre-existing echo was found rather than left: CAT-366's claim closed with an
eight-word verbatim run of L49, the sentence in which those authors name the
dichotomy, sitting where a writer would reach for it. It now reads "they present
this trade-off as the central dichotomy of variant annotation".
That change goes beyond what the worklist asked for and can be reverted without
disturbing the antecedent repair. The check does not reach the rest of the file's
claims; that would be a pass of its own.

## 9. Where the worklist was right and where it was not

| worklist statement | verdict |
| --- | --- |
| CAT-365 and CAT-133 are a duplicate, non-overlap notwithstanding | right, and confirmed from L41 independently |
| CAT-365's figures are a subset of CAT-133's | right; the two missing ones are the ESP absolute counts |
| "Lead 57" names the dangling range | right — leads are indexed from zero by `writer_input.py`, so lead 57 is the 58th |
| CAT-498's note, CAT-366's and CAT-368's antecedents dangle | right, all three fixed in this block |
| dropping CAT-365 "leaves one topic without this finding" | half right: the finding leaves that topic, but the topic string survives on CAT-366, so nothing is emptied |
| the four things that must move | incomplete: the single annotation tool, which CAT-365's claim carried and no surviving claim says of this comparison, is a fifth, and it is now in CAT-133's claim |
| CAT-133's L57 "carries both releases" and so most of what is needed is inside its anchor | wrong twice: the call sets are on L62 and the tool and its version on L63, both outside the old anchor, and L57's releases are stated under the heading for the transcript comparison rather than the variant analysis (see the open defect in section 2) |
| CAT-299's ordinal is a count of results | right; rewritten, no bar ruled |

---

# Applied, 2026-12-05, plus what is still open

The block merged (9 replaced), `CAT-365` was dropped by hand taking the chapter
to **406 claims**, lead 57's range was corrected to CAT-366 to CAT-368, and
`research/reviews/notes-ch09.md` now records the drop beside its
GENCODE-assessing-GENCODE line. All seven gates pass.

## Four open defects this pass found and deliberately did not rewrite

Each is reported rather than fixed because each spans records outside the pass,
and a flat correction applied from a report is how a wrong note becomes a wrong
claim on this project.

1. **The document gives two release numbers and never says which geneset release
   the variant run read.** The transcript comparison's methods name one pair via
   one Ensembl release; the variant-annotation methods have their own heading and
   name a different release for the mapping, the tool and the filter scripts;
   and the expression analysis runs on a third. So the paper does change release
   between sections. `CAT-133`'s claim attributes the first pair to the
   discordance figures, and **CAT-134, CAT-135 and CAT-368 carry it
   identically**, so it predates this pass and was flagged rather than changed.
2. **Nothing in the document says those authors make the annotation they
   assess.** It names the producing parties and says the merge is the released
   set, but the contributions statement assigns only that study's tasks and the
   acknowledgement ties no grant to producing the annotation. The negative is
   scoped to the lines read plus a case-explicit grep. `CAT-133`'s note now
   calls the own-work reading this project's inference, for the book to state in
   its own voice. **Still carrying the flat form: CAT-134, CAT-135 ("those
   authors built GENCODE"), CAT-108 ("GENCODE's own annotators"), and the
   producers'-own tiers on CAT-366 and CAT-368.**
3. **`CAT-177`'s note says CAT-368 does not yet declare the pair.** It has since
   2026-12-04. One sentence.
4. **One more ordinal opener: `CAT-216`**, "A second attempt at the same
   measurement". Same defect as the one fixed here, on a third question. Narrow
   fix available without ruling anything: say what the attempt was.

## The gate gap worth more than the fixes

**Every gate passed while an edit had silently dropped a word from a claim.** The
agent caught it by reading, then word-diffed all four rewritten claims against
their previous text.

No gate can see this and none ever will. A claim is the project's own prose, so
there is no external text to compare it against: `verify_claims.py` checks the
stored quote, `check_claim_echo.py` checks for *too much* shared wording, and
`check_claim_digits.py` checks the figures. A dropped word that changes meaning
and removes no digit is invisible to all three.

**So any pass that rewrites a claim should word-diff it against the previous
text before handing back.** That is now the practice, and it came from an agent
noticing its own near-miss rather than from any check.
