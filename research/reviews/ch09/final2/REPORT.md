# Chapter 9, second final pass: the release attribution, the own-work reading, and two one-liners

Block: `research/reviews/ch09/final2/G.yml` — fourteen records, six whole and
eight note-only patches. Nothing in `research/09-catalogs.yml` was edited by this
pass.

Every correction below was written from `PMC4502323` read directly. The worklist
and `final/REPORT.md` were treated as pointers to lines; section 8 records what
reading them nevertheless carried in, and what was done about it.

## 1. What each release in that paper actually governs

The document was read through in order: `L52` *Methods*, `L53` *GENCODE gene
annotation*, `L56` *Comparison of GENCODE and RefSeq gene and transcript
annotation*, `L59` *Analysis of exon and intron expression in GENCODE and
RefSeq*, `L61` *Analysis of variant annotation with GENCODE and RefSeq*.

| heading | lines under it | releases named there | which results it governs |
| --- | --- | --- | --- |
| L53 GENCODE gene annotation | L54, L55 | none | how the set under test is made (CAT-411) |
| **L56** transcript comparison | L57, L58 | **GENCODE v21** from an Ensembl 77 database, **RefSeq Annotation Release 106** as that import carries it; main chromosomes of GRCh38; the four geneset definitions | the results at **L31, L33** |
| L59 expression analysis | L60 | GENCODE v19 and a RefSeq set on the earlier assembly, projected onto release 21 | the results at L36 |
| **L61** variant analysis | L62, L63 | **Ensembl release 76** for the variants' mapping to GRCh38, for Ensembl/VEP and for the custom filter scripts. **No geneset release.** Only the flags `--RefSeq` and `--GENCODE_basic` | the results at **L40 to L45** |

So the release pair governs the transcript comparison and the geneset
definitions, and **nothing under the variant-analysis heading says which release
of either geneset that run read.**

The negative was tested rather than assumed, and the test narrowed it. A release
grep over the whole fetched text (`[Rr]elease [0-9]+|[Vv]ersion [0-9]+|v[0-9]+|
Ensembl [0-9]+`), the supplementary file list at L68-L85 included, finds release
numbers on seven lines only: **L17, L18 and L20** in the introduction, **L57,
L60, L62 and L63** in the methods, and one reference entry. So the negative is
*not* "the paper never says": it is "the methods for this analysis never say",
and the two claims say exactly that.

### The thing the grep turned up, which the worklist did not have

**The introduction gives RefSeq two different release labels, two lines apart.**
L18 gives a curation-status breakdown for "NCBI Homo sapiens Annotation Release
106"; L20, framing the study, names the two inputs as GENCODE "v21" and RefSeq
"Release 67". The methods use Annotation Release 106 and never use 67 again. Nothing in the document reconciles the two
numberings, and no record in this file had mentioned 67.

That matters here for a specific reason: L20 is the only line that attaches a
release to the study *as a whole*, so a negative worded as "the paper does not
say" would fail the moment a reader opened it. Both corrected claims therefore
name both RefSeq labels and say which section each belongs to, and **L20 is now
cited** on both. For this chapter that is the finding rather than a blemish: a
paper that prints two release numbers for one of its two inputs is the argument.

Which GENCODE shipped inside Ensembl 76 is an outside fact, is nowhere in the
document, and is in no claim or note of this block.

### The worklist is wrong about two of its four records

**It says `CAT-133`, `CAT-134`, `CAT-135` and `CAT-368` all attribute the L57
pair to the discordance figures. Two of them do not.**

- `CAT-133` — figures from **L41**, the discordance counts, under L61. The
  attribution was the defect. **Claim corrected.**
- `CAT-134` — figures from **L40**, the shared fractions, under L61. Same defect.
  **Claim corrected.**
- `CAT-135` — figures from **L33** with the matching rule from **L58**, both
  under L56. Its release pair is *correctly* attributed. **Claim left untouched**;
  the note now records that it was checked, and why.
- `CAT-368` — figures from **L31 and L33**, under L56, so its `GENCODE v21` is
  right too, and it carries no discordance figure at all. What was wrong was the
  opener, "The set sizes underlying the comparison of GENCODE against RefSeq
  **for variant annotation**", which tied those counts to the analysis whose
  methods name no geneset release. **Opener narrowed only.**

The error is traceable: `final/REPORT.md` section 2 says the attribution "is
carried identically by CAT-134, CAT-135 and CAT-368", and the worklist repeats
it. CAT-133's note said the same and now says the opposite.

### Lines added, and why

Stating the negative needs the methods lines, so `L20`, `L56`, `L61`, `L62` and
`L63` went onto both corrected records' anchors: the two headings because the
claims distinguish one methods section from another, L62 and L63 because that is
where a reader checks that no geneset release is given, and L20 because that is
where the introduction's own framing and its second RefSeq label sit.

One side effect worth having: `CAT-134`'s claim says "1000 Genomes" and cited no
line carrying "1000" before. Citing L62 clears that standing
`check_claim_digits.py` finding (section 7).

## 2. The own-work reading: the negative re-verified, and twelve records narrowed

The negative was re-established from the lines before anything was changed.

- **L54, L55** describe the annotation in the third person and the passive:
  manual curation follows guidelines the HAVANA group publishes, Ensembl
  annotates through an automated pipeline, the released set is their merge, and
  flagged models are returned to HAVANA for a second look. A case-explicit grep
  (`HAVANA|Havana|havana`) hits exactly three lines — L17, L54, L55 — and none
  joins the authors to either party.
- **L67**, the contributions paragraph, divides up only this study's jobs: the
  design, the dataset comparison, the expression analysis, the dominant-transcript
  analysis, the variant-annotation analysis and the drafting.
- **L87**, the acknowledgement, names NHGRI, Wellcome Trust and Spanish ministry
  grants and an EBI-Sanger fellowship, and ties none of them to making the
  annotation.
- A first-person grep (`\b[Ww]e\b|\b[Oo]ur\b`) over the full text returns 28
  spans and **every one is about this study's own analysis.** There is no "our
  geneset", no "we annotate", no "our annotation".

So the own-work reading is this project's inference. It is legitimate for the
book to state in its own voice and it is not a statement of the document.

**The worklist's hint is wrong.** It says "two of them rest on different papers".
All five named records cite `PMC4502323` and nothing else. The only *evidence*
that reaches another paper is CAT-108's sentence about GENCODE's annotation
papers, and `CAT-498` already anchors the cross-document part properly, on L3,
L101 and L102 of this same document.

### The five named records, and seven more

| record | form it carried | form |
| --- | --- | --- |
| `CAT-134` | note, "Not independent: those authors built GENCODE." | whole (item 1 too) |
| `CAT-135` | note, same sentence | patch |
| `CAT-108` | note, "Those authors are GENCODE's own annotators: Frankish, Mudge, Guigo and Harrow all appear on GENCODE's annotation papers." | patch |
| `CAT-366` | tier, "annotation producers' own statement of the trade-off **their** sets impose", and "the catalogue's own curators" in the note body | patch |
| `CAT-368` | tier, "catalogue's own statement of what its sets include" | whole (item 1 too) |
| `CAT-177` | **claim**, "by the project's own account"; tier, "a reference project's own explanation" | whole |
| `CAT-162` | note, "written by GENCODE annotators comparing **their own** geneset with RefSeq's" and "**Not an independent comparison: the first, seventh and last authors are GENCODE and HAVANA staff.**" | patch |
| `CAT-163` | note, "Same GENCODE authorship as CAT-162." | patch |
| `CAT-208` | note, "Reported by GENCODE authors about RefSeq" | patch |
| `CAT-216` | note, "GENCODE authorship, so the comparison is not independent of one of the two genesets being compared" | whole (item 4 too) |
| `CAT-407` | note, "all four of which say those authors built GENCODE" and "The other three were not changed on this pass and still state the relation flatly" | whole (both now stale) |
| `CAT-131` | note, "which distinguishes this from CAT-130 and CAT-133 to CAT-135" | patch |

**None of the five was left.** Not one cites a line that says anything about who
the authors are: CAT-108 cites L23 and L57, CAT-134 L40, L41 and L57, CAT-135
L33, L57 and L58, CAT-366 L49, CAT-368 L31, L33 and L57. There was no record
whose own source supports the reading, so there was nothing to leave.

### Three of the twelve the worklist did not name, found by sweeping the document

The worklist's five were found by looking for the phrases it quoted. Every record
in the file on `PMC4502323` was therefore read — CAT-162, CAT-163, CAT-208,
CAT-408, CAT-409, CAT-410, CAT-411 and CAT-498 as well as the named ones —
because the reading takes forms a phrase grep cannot catch. CAT-408, CAT-410,
CAT-411 and CAT-498 are clean, and CAT-411's note is the model: it says outright
that the authors being HAVANA or Ensembl staff "is nowhere in this document and
is not claimed". Three were not.

**`CAT-162` is the worst case in the file, and it is worse than the five.** Its
note said "Not an independent comparison: **the first, seventh and last authors
are GENCODE and HAVANA staff**". That is not a loose shorthand; it is a specific
positional assignment of three named people to two organisations, it is nowhere
in the document, and it **directly contradicts CAT-411's note on the same
paper.** Narrowed. Its tier string ("written by GENCODE annotators comparing
their own geneset with RefSeq's") and its release sentence (which attached L57's
pair to a finding taken from the introduction at L19, where no release is named)
were narrowed too.

`CAT-163`'s "Same GENCODE authorship as CAT-162" inherited it, and `CAT-208`'s
"Reported by GENCODE authors about RefSeq" is the mild form. Both narrowed.

### CAT-177 is the item-2 defect in a `claim`

"The retained-intron and processed-transcript labels in GENCODE are, **by the
project's own account**, often a statement about the evidence" makes
`PMC4502323` GENCODE speaking about its own labels — exactly the reading the
document does not support. By the worklist's own criterion, a defect in a claim
blocks because a writer obeys the claim, so this blocked and was fixed: the
clause now attributes the reading to the comparison.

### One sub-claim inside CAT-108's note was not merely unsupported

It named Frankish, Mudge, Guigo and Harrow as all appearing on GENCODE's
annotation papers. Checked against the documents this file holds: `CAT-412`'s
byline (`PMC9825462` L3) prints Frankish, Mudge and Guigo but **not Harrow**,
which `CAT-407`'s note already recorded. So the four-name list is contradicted by
the one full byline available.

It is **not** contradicted by this paper's own reference entries for the
catalogue (L101, L102, claimed at CAT-498). Those print Harrow, Frankish and
Gonzalez — and they stop at the first ten names of each paper, so nothing can be
read out of them about a name they do not reach. The amended note says so, to
stop the next pass reading absence into a truncated author string.

## 3. CAT-177's stale sentence, and the wrong line beside it

`CAT-177`'s note said "CAT-368 does not yet declare the pair", and also placed
CAT-368's quote "elsewhere on the same paragraph line" as this record's.
**Both halves were wrong**, and the second was not in the worklist. Offsets were
recomputed by locating each stored quote in the fetched lines:

- CAT-177's quote: `L31`, offset **545**.
- CAT-368's quote: **not in L31 at all** — offset **0 of L33**.

So the two could not overlap under any reading, and CAT-368's note has declared
the pair from its side since 2026-12-04. One sentence replaced with what is true.

## 4. CAT-216: the ordinal is removed, and no bar was ruled

`CAT-216`'s claim opened "A second attempt at the same measurement, with a
different annotation tool and later releases of both genesets". It now reads "A
comparison of GENCODE against RefSeq for variant effect prediction". Nothing
else in the claim was touched.

**The decision, with the case for the other side first.** This ordinal is *not*
CAT-299's. CAT-299's "second benchmark" counted this project's own records;
CAT-216's referent is on the cited line itself — L45 sets the earlier study's 44
per cent beside this paper's roughly 30 per cent, so "second" is the source's own
ordering. That is a real difference, and it is why the instruction to check for
load-bearing use was worth taking seriously.

It is still not load-bearing, for two reasons found in the record rather than in
the worklist.

1. **The claim already carries the relation twice without the opener.** Sentence
   2 names "the earlier study's 44 per cent, which the same line quotes", and
   sentence 4 gives those authors' own attribution of the difference. Delete the
   ordinal and nothing is lost.
2. **The opener contradicted the claim's next sentence.** It called this "a
   second attempt at **the same measurement**" while sentence 2 says the two
   figures are a rate of agreement and a rate of conflict and "are not the single
   series the source treats them as". The opener asserted the very conflation the
   rest of the claim exists to block.

A third defect in the same clause: "with a different annotation tool and later
releases of both genesets" stated as fact what L45 offers only as two possible
explanations, in its own hedged wording ("**may** be due to"). Dropping the clause fixes
that too, and sentence 4 keeps the attribution where the line puts it.

**No bar was ruled for CAT-216's question**, as instructed.

## 5. Two more defects found while reading

### 5.1 CAT-407's claim counted the addresses wrong — fixed, because it is a claim

`CAT-407`'s claim said "three addresses printed under them" and named the Sanger
Institute, the CRG and the EBI, citing L3 to L6. **The document prints four**:
`L7` is a fourth, numbered 4, a bioengineering and bioinformatics faculty at
Moscow State University. A writer obeying that
claim would have called this three-institution work from two countries when a
fourth institution on a third continent is on the byline. The claim now says four
and names the fourth, and L7 is cited. No gate could see this: "three" has no
digit in it.

### 5.2 CAT-410 and CAT-472 are a genuine double count on L39 — reported, not fixed

Both records cite `PMC4502323` L39 and **both store the byte-identical quote**,
the sentence on the ESP capture library, at the same offset 358, and both claims
state that the
exome arm was captured against RefSeq. That is overlapping quotes on a shared
anchor, which `SCHEMA.md` calls double counting outright. CAT-472 adds the cohort
sizes and the mapping from L62; CAT-410 adds the concordant / discordant / unique
definitions from the same L39. **Neither note declares the other.**

Not touched here: a drop is a hand edit and this is outside the four items. It
needs a ruling on which record survives and which facts move — the same shape as
the CAT-365 and CAT-367 drops.

## 6. Records changed

| record | form | fields | what changed |
| --- | --- | --- | --- |
| CAT-133 | whole | claim, evidence, note | release pair out of the claim, the scoped negative and both RefSeq labels in; lines `L20,L41,L56,L57,L61,L62,L63`; note records the methods order, the release grep's actual reach, and that CAT-135 and CAT-368 were checked and left; "three printed addresses" withdrawn |
| CAT-134 | whole | claim, evidence, note | same correction for the L40 fractions; lines `L20,L40,L41,L56,L57,L61,L62,L63`; own-work sentence narrowed; shared anchors declared |
| CAT-135 | patch | note | release attribution checked and left, with the reason; own-work sentence narrowed |
| CAT-368 | whole | claim, note | opener off the variant analysis; tier narrowed; note records that the worklist's charge did not fit this record |
| CAT-108 | patch | note | own-work sentence narrowed; its four-name list withdrawn and the truncation of L101/L102 recorded |
| CAT-366 | patch | note | tier and "the catalogue's own curators" narrowed |
| CAT-177 | whole | claim, note | "by the project's own account" out of the **claim**; tier narrowed; the stale CAT-368 sentence and its wrong line replaced |
| CAT-162 | patch | note | the three-author positional assignment withdrawn; tier narrowed; release sentence scoped |
| CAT-163 | patch | note | its inherited "Same GENCODE authorship" narrowed |
| CAT-208 | patch | note | "Reported by GENCODE authors" narrowed |
| CAT-216 | whole | claim, note | ordinal opener replaced (section 4); the note's v21/Release-106 attribution corrected; own-work sentence narrowed |
| CAT-407 | whole | claim, evidence, note | three addresses to four, L7 cited; two sentences about the other records' notes rewritten |
| CAT-131 | patch | note | its contrast with CAT-133 to CAT-135 no longer holds |
| CAT-472 | patch | note | declares the L62 anchor it now shares with CAT-134 as well |

Shared anchors introduced on `PMC4502323`: `L20`, `L56` and `L61` (CAT-133 and
CAT-134, all three new), `L62` (CAT-133, CAT-134, CAT-472) and `L63` (CAT-133,
CAT-134). Every one is declared on every side. Offsets were recomputed on this
pass by locating each record's stored quote in the fetched lines; neither
CAT-133's quote (L41, offset 130) nor CAT-134's (L40, offset 272) sits in any of
the five, and CAT-472's is on L39 at 358.

## 7. Gates

On the block:

```
verify_claims.py         6 claims checked, 0 problems, 8 note-only patches skipped
check_claim_echo.py      14 claims, 0 reusing a stored quote at 8 words (2 exempt)
check_claim_digits.py    4 claims with a number, 0 carrying a figure off its cited lines
check_stale_notes.py     0 findings
merge_blocks.py --dry-run   0 added, 14 replaced, 406 total, 0 problems
    CAT-133 claim numbers: lost ['77'] gained ['21', '38', '67', '76']
    CAT-134 claim numbers: lost ['77'] gained ['38', '67', '76']
```

**The number movement is the pass, not a regression.** `77` leaves both claims
because the Ensembl 77 database the genesets came out of is a fact about the
transcript comparison, which is where the notes now keep it. `21` and `106` stay
in the claims but now scoped to the section that states them; `67` is the
introduction's second RefSeq label, new to this file; `38` and `76` are GRCh38
and Ensembl release 76 off the newly cited L62 and L63.

Merged onto a scratch copy of the base file and re-run there,
`check_stale_notes.py` reports **the same 24 sentences as the untouched base
file, byte for byte**, so nothing in this block falsifies a note anywhere else in
the chapter that this gate can see.

Re-run on the whole merged file:

```
verify_claims.py         406 claims checked, 0 with problems
check_claim_echo.py      406 claims, 0 reusing a stored quote at 8 words (2 exempt)
check_claim_digits.py    282 claims with a number, 35 findings
                         (the untouched base file: 282 and 36)
```

**The one finding this block clears is CAT-134's.** It was
`[CAT-134] PMC4502323 L40,L41,L57 / not on the cited lines: 1000` — the claim
says "1000 Genomes" and no line it cited carried the string. Confirmed both
ways: `check_claim_digits.py --ids CAT-133,CAT-134` reports that finding on the
base file and none on the merged file, and the full-file diff of the two
findings lists differs by exactly that row. Nothing else moves, so none of the
four digits new to these claims — 21, 38, 67 and 76 — is off its cited lines.

### The word diff, because no gate can see a dropped word in a claim

Every rewritten claim was diffed against its previous text word by word. The
only differences are the intended ones, and there are no deletions beyond them:

- **CAT-133**: `-"Comparing GENCODE v21 against RefSeq Annotation Release 106 as imported into Ensembl 77, and annotating"` → `+"Annotating"`; two sentences appended.
- **CAT-134**: `-"comparing GENCODE v21 against RefSeq Annotation Release 106 in Ensembl 77,"` deleted; two sentences appended.
- **CAT-368**: `-"underlying"` → `+"reported in"`; `-"for variant"` → `+"gene"`.
- **CAT-177**: `-"project's own account,"` → `+"account of the comparison that sets GENCODE beside RefSeq,"`.
- **CAT-216**: `-"second attempt at the same measurement, with a different annotation tool and later releases"` → `+"comparison"`; `-"both genesets,"` → `+"GENCODE against RefSeq for variant effect prediction"`.
- **CAT-407**: `-"three"` → `+"four"`; `-"Barcelona and"` → `+"Barcelona,"`; `-"Institute."` → `+"Institute, and a bioengineering and bioinformatics faculty at Moscow State University."`.

Those are the whole diff of all six rewritten claims, insertions included.

## 8. Contamination check

Every field this pass changed was shingled at six words. Rather than extract
spans by hand, the check takes **every six-word shingle present in the new text
and absent from the old**, which covers each changed span plus its boundary
context automatically. Corpora: the **full text of `PMC4502323`** (`cat --full`,
not only the lines opened); every stored `quote` in `research/09-catalogs.yml`;
the `claim` and `note` of every other record in that file; the base versions of
the records this pass changed; `final/REPORT.md`; this pass's own brief;
`SCHEMA.md`; and `AGENT-BRIEFS.md`.

**The first build was contaminated, and it had been written with the intention of
copying nothing.** The check returned 319 hits. One was against the source and
**65 were reviewer or orchestrator prose that exists in no record of this file**:

- **the source.** CAT-133's note had reproduced six words of L62 in "L62 maps
  the variants to GRCh38 by Ensembl release 76". It now reads "L62 places the
  variants on GRCh38 at Ensembl release 76".
- **`final/REPORT.md`**, in seven notes: "the contributions paragraph assigns
  only this study's tasks", "the acknowledgement ties no grant to producing the
  annotation", "no line in it says this paper's authors are those parties", "the
  parties that produce the annotation it tests", "the producers-scoring-their-
  own-set reading", "Annotation Release 106 by way of", "attributing L57's pair
  to the discordance figures", and CAT-472's "on L62 neither CAT-133's quote
  nor". All rewritten from L67 and L87 as read on this pass — which is why the
  notes now say what the contributions paragraph actually divides up and what the
  acknowledgement actually names, rather than repeating a summary of it.
- **this pass's brief**, in three notes: "says its authors make the annotation"
  and "the tool and the filter scripts".

After the rewrite the check is **clean against the source, clean against every
stored `quote`, and clean against `final/REPORT.md` and the brief for anything
not already in the record file.** The final build was re-checked against all
eight corpora after the last edit, not before it.

**Residue left, and what it is.** Against the sources: none. Against this file's
own records: the house formulas this project already uses — "is this project's
inference, for the book to state in its own voice rather than behind this
citation" (CAT-133's existing wording), the shared-anchor formulas ("so the two
cannot overlap and the findings differ", "this record's quote is on"), the
amendment formulas ("Amended 2026-12-05", "the claim opened by"), and the phrase
"the comparison that sets GENCODE beside RefSeq", which is CAT-407's own claim
wording, reused deliberately in CAT-177's claim so the two records name the same
work the same way. Also left: record ids, line labels, offsets, dates, the
figures, the dataset and release names (GENCODE v21 and v19, RefSeq Annotation
Release 106, RefSeq Release 67, Ensembl 76 and 77, Ensembl VEP version 76,
GRCh38, GENCODE Basic and Comprehensive, RefSeq NXR and NR, 1000 Genomes,
ESP6500), the tier strings, and the unchanged parts of fourteen notes. Against
the brief: the phrase "a second attempt at the same measurement", quoted inside
CAT-216's note to say what the claim used to open with — the brief quotes it for
the same reason.

`check_review_leak.py` was also run in strict mode against the chapter 9 review
directory with `--base research/09-catalogs.yml`, excluding this pass's own
report so the check is not circular. It reports seven fields sharing a span, and
**every one is the single house formula "is this project's inference, for the
book to state in its own voice"**, which is CAT-133's existing wording; the
script subtracts prior wording per record, so a formula borrowed from a sibling
record shows up. An independent run of the same comparison — every six-word
shingle new in this block, against the whole review directory, minus every
record in the base file — returns **zero**.

**This report was shingled against the same corpora.** Against `PMC4502323` it
retains twenty six-word runs, and every one is a name or a label the report has
to print to be checkable: the four methods-section headings, "NCBI Homo sapiens
Annotation Release 106", "GENCODE v21 and RefSeq Release 67", the phrase from
CAT-368's own claim quoted in section 9, and the contaminated sentence quoted in
this section precisely because it was removed. Against the stored `quote` fields
it retains one, which is that same phrase of CAT-368's claim. Its overlap with
`final/REPORT.md` is gate output, record ids, file paths and the worklist
statements quoted in order to say where they are wrong. **No sentence of the
source is reproduced in it as the report's own prose.** Five longer source
quotations in the first draft of this report were trimmed to fragments for that
reason.

## 9. Still open after this block

1. **`CAT-410` and `CAT-472` are a duplicate pair on L39 with byte-identical
   quotes** (section 5.2). Needs a ruling and a hand drop, like CAT-365 and
   CAT-367 before it.
2. **`research/reviews/notes-ch09.md` carries the flat own-work form twice**, and
   both are hand edits that no block can reach. Line 131: "**CAT-366 to CAT-368
   are GENCODE assessing GENCODE**". Line 208: "CAT-216 is also **that geneset's
   own authors comparing their own geneset.**" Both are now the opposite of what
   the records they name say.
3. **Two block files would restore the old versions if re-merged.**
   `research/reviews/ch09/promotions/Q1.yml` holds CAT-108, CAT-133 and CAT-407
   as they were before this pass and before the previous one, including the
   three-addresses claim; `research/reviews/ch09/final/F.yml` holds CAT-133,
   CAT-366, CAT-368, CAT-407 and CAT-472 as of yesterday. Merging either after
   this block would silently undo it.
4. **Lead "Independence, by source"** (around line 15871 of
   `research/09-catalogs.yml`) still reads "Papers whose authors built one of the
   sets being compared: Harrow et al. (CAT-119, CAT-120) and Frankish et al.
   (CAT-108, CAT-115, CAT-133, CAT-134, CAT-135, CAT-146, CAT-149, CAT-150), both
   GENCODE's own annotators". `merge_blocks.py` only ever appends leads, so this
   is a hand edit. The whole lead is this project's reading and should say so;
   seven of the ids it lists now say so on their own records.
5. **`CAT-131`'s own positive claim of independence** — "these authors built
   neither RefSeq nor Ensembl" — is an absence about `PMC4062061`, a paper this
   pass did not open. It is the mirror image of the defect fixed here and was
   left alone for that reason.
6. **`CAT-135` and `CAT-368` still disagree** over whether L33's ratios are sizes
   of whole sets or of what each set holds alone. L58 defines the calculation as
   pairwise common-and-unique, which is CAT-135's reading, while CAT-368's claim
   says "held more than three times as many transcript structures". That wording
   was left byte-identical by this pass precisely because it is the subject of a
   recorded unsettled conflict, and settling it would be ruling a bar. It still
   needs a ruling.
7. **`CAT-216`'s `figure_idea` asks for two things this pass's findings remove.**
   It wants "the tool and **release** labelled on each" bar — and the release
   behind the 30 per cent is now, by this pass's own finding, unstated — and it
   wants the 56 drawn, which that record's note says neither paper prints. A
   figure pass should re-specify it.
8. **`CAT-216`'s tier string** still reads "a second measurement of the same
   quantity under different tooling ... rather than smoothed into the first". It
   is a field value describing the evidence type against the earlier study named
   on the cited line, not a claim, so it was left; a pass that disagrees can
   change it as a note-level patch.
9. **The paper's two RefSeq release labels** (section 1) are recorded in CAT-133's
   and CAT-134's claims and notes. Nothing reconciles them, and nothing should
   from memory: whether Annotation Release 106 and RefSeq Release 67 are the same
   data is a question for a RefSeq source, not for this paper.

---

# Applied, 2026-12-05

The block merged (14 replaced), taking nothing out and leaving chapter 9 at 406
claims. All seven gates pass.

## The two hand edits this pass could not reach, done

`research/reviews/notes-ch09.md` said in two places that records were a
geneset's own authors assessing their own geneset. Both now record that the
reading was **withdrawn** on 2026-12-05, and why: nothing in that document says
its authors are the parties it names as the annotation's producers, verified
against the contributions statement, the acknowledgement and a case-explicit
grep.

## The re-merge hazard is now a guard, not a note

This pass identified two already-applied block files that would silently revert
its work if merged again. Chapter 9 accumulated **eleven** block files over two
days, and later passes corrected records that earlier blocks also carry, so
every one of those eleven was a loaded gun and nothing stopped any of them from
being reapplied.

`merge_blocks.py` now leaves a `.merged` marker beside each block after a
successful merge and **refuses a marked block** unless `--force` is passed. All
eleven of chapter 9's blocks and all three of chapter 8's are marked.

## Reported and not fixed: a genuine double count

`CAT-410` and `CAT-472` share one line, their stored quotes are **byte-identical
at the same offset**, both claims state the same point, and neither note
declares the other. `research/SCHEMA.md` calls that double counting outright. A
drop is a hand edit and needs a ruling on which record survives, so it is left
here rather than guessed at.

Also left: two records differ on whether a line's ratios are whole-set or
unique-to-each sizes, which cannot be settled without ruling a bar; one record's
absence about a paper nobody opened; and one record's figure idea asking for a
release this pass has just shown is unstated.
