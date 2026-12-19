# Chapter 2 merge audit: the landing of `d26bbff`

2026-12-18. Audit of **where the two drafts of 2026-12-12 landed** — placements,
heading levels, the three surgical edits, the contradiction lists, the callout's
two numbers, and scaffolding — not of what the prose claims against the records.
Read-only. No chapter or research file was edited.

**Verdict.** The mechanical landing is clean: all 17 `GOES:` instructions are
obeyed, all 29 draft-sourced headings carry the draft's level, the four
fly-cascade `###` are correctly nested inside `#sec-sexdet-fly` ahead of the `##`
that follows them, both drafts' prose landed verbatim, nothing was dropped at any
surgical edit, no scaffolding came with it, and both callout numbers reproduce
independently. **Every defect is in the thirteen sentences the merger wrote
himself**, and six of those thirteen carry one — each a repair that moved or
misdirected a reference, and in four of the six a smaller version of the defect
the sentence was written to fix. All six were also found by the close read that
ran against the same commit, and all six are now repaired: two in `0d53d47`, four
in `be6f1da`. What this audit adds beyond that report is four section- and
project-level findings that are all still open, the 13 contradiction rulings, and
the placement verification nobody else performed.

## Which file state this audits

The chapter moved four times during this audit, twice while I was reading it.

| state | identity | what was checked against it |
|---|---|---|
| **A** `d26bbff^` | pre-merge, 998 lines | deletion accounting, pre-merge baselines |
| **B** `d26bbff` | **the commit the brief names**, 1,742 lines | everything below; all line numbers are state B |
| **C** `0d53d47` | +42 lines; "the five severity-1 findings of its first close read", landing `research/reviews/ch02/fable-read-2026-12-18.md` | re-verified; repairs noted per finding |
| **D** `be6f1da` | +17 lines, 1,759; "chapter 2's fourteen severity-2 findings" | A1-A4 re-verified against it and all four still hold |

States C and D are two repair passes that ran on the same chapter while this
audit was in progress, both from the close read. **All four seams the merge made
that the close read ranked severity 2 are now repaired in `be6f1da`**, which
names them in its own message. Section B below marks what is fixed.

**All line numbers below are state B (`d26bbff`)**, which is immutable and which
the close read also used ("1,742 lines, as on disk after the merge"), so the two
reports' sites cross-reference directly. Snapshots kept at
`/tmp/claude-4108/-home-unix-bhaas-projects-GITHUB-MDL-IsoformBiology/4f6be56d-8db6-4eb1-8900-d1eca34f3bc6/scratchpad/at/chapters/02-animals.qmd`
(state B) and `…/scratchpad/ch02-snapshot.qmd` (state C).

Two further drifts worth recording, because both bear on this audit:

- **`research/reviews/PICKUP.md` was rebuilt and no longer contains the six
  pre-merge decisions the brief sent me to.** The version I read and ruled
  against is `d26bbff:research/reviews/PICKUP.md`, byte-identical to
  `d26bbff^`'s; the rebuilt file on disk says of itself that the previous pair
  "had drifted" and tells a reader to check it against the repo.
- **`scripts/merge_blocks.py` is modified and uncommitted**, with
  `research/reviews/merge-blocks-fixes-2026-12-18.md` untracked. Not examined.

## Counts

| what | count |
|---|---|
| `GOES:` instructions verified against the landed anchors | **17** (6 tree, 11 worked-cases) — **17 of 17 correct** |
| headings checked | **67** in the chapter at state B; **28** new from the merge, **1** retained by a surgical edit; all 29 at the draft's level |
| contradictions ruled on | **13** — 4 numbered in the tree draft, 8 in the worked-cases draft, plus the tree draft's unnumbered "Outside chapter 2" entry |
| callout number 1, recomputed | **42 of 114** abstract-only — reproduces exactly, at state B and state C alike |
| callout number 2, recomputed | **5** on an any-record basis, **4** on an all-records basis — the chapter's "five" reproduces on the basis state C now states |
| sentences the merger wrote (in neither draft nor the pre-merge chapter) | **13**, of which **6** carry a defect |

Recomputation method: 114 distinct `@` keys in the chapter with HTML comments
stripped and `@sec-` excluded; each key resolved against `evidence.text_access`
and `source.preprint` over every `claims` entry in all of `research/*.yml`. Zero
cited keys lack a record. The 42 are `abstract_only` on every one of their
records, with no mixed key. The five preprint keys are `dong2022selfavoidance`,
`dscam2021splicingbias`, `eleftheriadi2025isoseqclustering`, `mcleod2025pcdhgc4`
and `mitchell2025dungbeetlesexcascade` — exactly the set the callout enumerates.
Arrived at independently of the close read, which recomputed the same counts and
agrees.

---

# A. Findings this audit adds

These are not in `research/reviews/ch02/fable-read-2026-12-18.md`.

## A1. `## Sex determination in Drosophila: a chain of splice choices` is now mostly not about *Drosophila* — `:476`

The section spans `:476-712`, 237 lines. 139 of them — 59 per cent — sit under
`### The memory sits elsewhere in other insects` and the four new `###`, and
concern tephritids, the honeybee, the broad-horned beetle, the dung beetle, the
termites and *Onthophagus*. Pre-merge the section was 121 lines with 23
non-fly (19 per cent).

The landing is exactly what the `GOES:` instructions and PICKUP decision 4
required, so no reader had to rule on this and nobody did. It is the section-scope
cost of putting the four `###` where they had to go, and it is the one heading in
the chapter whose scope the merge falsified by placement rather than by wording.
The close read catches four headings that overstate their paragraphs (2.6, 2.7,
3.6, 3.9); this is a fifth, of a different kind.

## A2. The callout's preprint figures are undeclared corpus counts, and the gate's silence is an accident — `:11-15`

`<!-- own-count: 114 42 -->` declares the abstract-only pair. The preprint
figures are facts about this project's own corpus by exactly the same argument
and neither is declared. The commit message says both counts "carry an own-count
declaration"; only one does.

I tested whether the gate would catch it and **it would not, for two unrelated
reasons**: `4` sits in `check_citations.py`'s `IGNORE_NUMBERS`, and `5` is
licensed for this section because `ANM-041` and `ANM-071` are
`graubove2018exonskipping` claims containing the word "five", which the gate's
`WORDS` table converts to the digit. So writing the figures as digits would pass
too. The gate's silence here is coincidence, not verification — which matters
for a project whose rule is that a corpus count must be declared so a reader can
check it against the bibliography.

## A3. The mite section's `##` level is load-bearing for `#sec-one-lab`, and the draft's own prose says to break it

`## A mite trans-splices one Dscam locus` landed at `:437` as a `##`, exactly as
its `GOES:` instruction says ("new `##` section at the end of
`## Dscam1: diversity by combination`"). A `##` cannot sit inside another `##`,
so the mite is **not** within `#sec-dscam` — which the same draft's "Records I
could not place" asserts it is ("They went to the end of `#sec-dscam`") and which
worked-cases contradiction 3 relies on ("the counter-example now sits in the same
section"). The draft contradicts itself and the merger followed the explicit
level, which was right.

Measured, and this is the point: `## Dscam1` (`:194-436`) cites exactly **20**
sources as landed; the mite section adds a 21st, `hou2022sdscamtranssplicing`.
`#sec-one-lab:361` says "Of the twenty sources this section cites". **Had the
mite landed as a `###` inside `#sec-dscam` — the draft's stated destination —
that disclosure would now be wrong.** Recorded so that nobody "corrects" the
level later on the strength of the draft's prose.

## A4. The commit's headline word counts do not reproduce, and the error has propagated

`chapter 2: the animal tree lands, and 8,685 words become 14,965`.

| | `scripts/wordcount.py` | raw `wc -w` |
|---|---|---|
| `d26bbff^` | **8,462** | **8,685** |
| `d26bbff` | **14,656** | **15,129** |

The "before" figure is raw `wc -w`; the "after" figure is neither method. The
headline mixes two counting definitions and its second number reproduces under
neither. Like-for-like growth is 8,462 → 14,656 by the project's own canonical
counter, or 8,685 → 15,129 by `wc -w`. PICKUP's pre-merge estimate of "about
18,900" was also well over.

The rebuilt `PICKUP.md` now records the merge as "8,685 words to 14,656", which
takes the "before" from one method and the "after" from the other. Sentence count
and mean do reproduce (780 at 18.2 at state B, 782 at 18.2 at state C).

## A5. Lower-value notes

- **`## An ancient programme acting on new targets`, `:715`** — "The chapter's
  fly cases and its mammalian cases sit side by side, with one comparison running
  between them", which is HANDBACK's stated reason for routing the record here.
  The adjacency was already imperfect before the merge (23 lines of tephritid and
  honeybee material stood between), and the merge took it to 139. The close read
  reports a different defect at `:736-738` (its 2.14, an undisclosed Srrm234
  overlap) and does not touch this sentence.
- **`:736`, "The survey earlier in this chapter"** — verified to mean
  `graubove2018exonskipping`, which shares "Irimia, M." as last author with
  `torresmendez2022parallelsplicing`. The referent was already under-determined in
  the draft, where the coleoid and *Trichinella* surveys stood between; what the
  merge added is "A comparative survey of twelve *Anastrepha* species" at `:586`,
  last author Sánchez, 150 lines nearer. Low: the claim is true of its intended
  referent and the chapter never calls the Srrm234 paper a survey.
- **Line wrapping at the closing seam.** The merge left two lines over 95
  characters inside the closing paragraph (`:1685` at 118, `:1696` at 115) where
  state A had four over 95 in the whole chapter. State C reflowed one. Cosmetic,
  and the fingerprint of hand-editing at the site the brief names riskiest.
- **The callout's "Three limits" still parses**, as abstracts, one laboratory and
  taxon sampling, with the preprint sentence as a rider on the second — the same
  shape as the pre-merge "Two limits". The residual is that the rider has grown
  past Dscam1 to cover the benchmark, the protocadherin knockout and the dung
  beetle, so it no longer reads as a rider on the laboratory limit.
- **The preprint enumeration folds two situations together.**
  `dscam2021splicingbias` (Cell Reports) and `dong2022selfavoidance` (Current
  Biology) have journal versions this corpus does not hold; `mcleod2025pcdhgc4`
  and `eleftheriadi2025isoseqclustering` carry `journal: bioRxiv` and have no
  journal version to hold. State C's "For four the corpus holds nothing else" is
  literally true of all four, so this is precision rather than error.

---

# B. Landing defects the close read already reports

Listed so the caller does not receive them twice, and because this audit reached
nine of these ten sites independently from the landing side before reading that
report. Not re-argued; its finding numbers are authoritative.

| site (state B) | defect | close read | repaired |
|---|---|---|---|
| `:12-15` callout | the because-clause for five preprint sources is false for the dung beetle, and `:646-648` contradicts it | **1.2** | **yes** |
| `:1657-1660` | the frame-preservation sentence spliced into the closing presents two contrasts as one quantity | **1.3** | **yes** |
| `:1683-1685` | the narrowed "comes from the second group" is still unsupported; spastin, *neflb* and *tardbpl* cannot belong to it | **1.5** | **yes** |
| `:577-578`, `:671-673` heading | "the termites lack it" and "the three termite genomes available" restore a reading `ANM-090` was reworded to remove | **1.4** | **yes** |
| `:365-372` `#sec-one-lab` | the inserted mite sentence stands between "one primary study" and "That study", so the LC4 result reads as the mite paper's | **2.1** | **yes**, `be6f1da` |
| `:1272-1274` fruitless | "the beetle case below" points 650 lines the wrong way | **2.3** | **yes**, `be6f1da` |
| `:215-216` Dscam1 | "one animal below" drops the cell-line scope the mite section is written twice over to keep | **2.10** | **yes**, `be6f1da` |
| `:26-33` opening | the inserted sentences re-point "They" at `:31` | **2.13** | **yes**, `be6f1da` |
| `:1467-1469` | the section's opening count is not supported by the records under it | **2.9** | **yes**, `be6f1da` |
| `:1278-1279` | "One is a measurement" reads as the only one; the turtle is a second | **3.7** | no — still open at `be6f1da:1285` |

Two of these I would rank differently from the close read. **2.1** is the worst
defect in the commit, not a severity 2: on the nearest-antecedent reading it
attributes the non-generality finding to the laboratory whose account it
contradicts, which inverts a byline disclosure. And **2.10** is the merge's own
PKM lesson broken by the merge — the cell-line scope is what the mite section
exists to carry.

`:1467-1469` is draft-internal, not merge-made: "Two animal lineages" is the
tree draft's own opening and its own `### Recoding gained again inside the
insects` is the third lineage. The merge landed it verbatim.

---

# C. Checks that came back clean

All at state B unless marked.

- **All 17 `GOES:` instructions land where instructed**, judged by named anchor
  headings, never by line number — every chapter line number in both drafts was
  stale, as PICKUP warned, and none was followed. Tree: `#sec-animal-tree`
  (`:39`) between the opening paragraphs and `## Dscam1` (`:194`);
  `## Isoform identity` (`:1465`) between `## Splicing regulators` (`:1446`) and
  `#sec-how-functional` (`:1610`); `## An ancient programme` (`:713`) before
  `## Sex determination in humans` (`:740`); the two `#sec-how-functional`
  paragraphs between the *C. elegans* paragraph and "Some of it is error";
  the closing append; the callout replacement. Worked cases: the mite section
  (`:437`) between `### Clustered protocadherins` (`:397`) and `#sec-sexdet-fly`
  (`:476`); the memory replacement; the four `###` in their stated order; the
  beetle receptor (`:1229`) between `### A risk allele` (`:1205`) and
  `## fruitless` (`:1252`); period (`:1276`), zebrafish (`:1319`) and the turtle
  (`:1390`) in that order before `## Splicing regulators`; the closing question.
- **The four fly-cascade `###` are nested correctly** — `:600`, `:627`, `:661`,
  `:695`, under the `##` at `:476` and all before `## An ancient programme` at
  `:713`. This was the single thing most likely to go wrong, PICKUP decision 4
  was explicit about it, and the merge got it right.
- **All 29 draft-sourced headings carry the draft's level.** No `##` became a
  `###` and no `###` became a `##`. Every other `##`'s scope sentence covers its
  children; the two exceptions are A1 and close read 2.9.
- **Every draft sentence landed verbatim.** Paragraph-by-paragraph comparison of
  both drafts' prose against state B finds only the two intended departures: the
  closing paragraph's opener and the callout's placeholder and preprint sentence.
  The worked-cases draft landed with no departure at all. (State C has since
  changed four of those sentences and one heading, per `0d53d47`.)
- **Nothing was dropped at any of the three surgical edits, and nothing survived
  that was meant to go.** Edit 1 (`### The memory sits elsewhere in other
  insects`) keeps the first sentence and replaces only the second, as instructed.
  Edit 2 (closing) takes the worked-cases three sentences inside the existing
  paragraph behind the chapter's own retained "The question is always whether the
  mix changed" sentence, then the tree paragraph as its own paragraph opening
  "The mix-versus-amount distinction" with the second clause "and the 65-species
  survey closes on it" retained — exactly the collision note's recommendation and
  PICKUP's ruling, and the riskiest edit is the one most carefully done. Edit 3
  (callout) keeps the first sentence and the one-laboratory sentence; the second
  Dscam1 sentence was **rewritten rather than kept**, which is a deliberate and
  correct departure from the `GOES:` text, since PICKUP item 5 records that
  "several Dscam1 records" mis-described a set including a protocadherin source.
  Every one of the 15 pre-merge deleted lines is accounted for by an intended
  replacement.
- **`### The memory sits elsewhere in other insects` appears exactly once**, at
  `:574`.
- **No draft scaffolding landed.** Zero `GOES:`, zero `ANM-` ids, zero
  `## Records needed`, `## Records I could not place`, contradiction callouts or
  merge-collision callouts. The chapter holds exactly **one** HTML comment, the
  `own-count` declaration at `:11`.
- **All cross-references resolve.** Seven distinct `@sec-` targets
  (`animal-tree`, `as-nmd`, `class-balance`, `how-functional`, `kinetic`,
  `one-lab`, `sl-distribution`); `check_xrefs.py` over the book reports 0 issues
  against 267 defined identifiers. `#sec-animal-tree` is new and collides with
  nothing.
- **No duplicated passage from the two drafts covering the same ground.** The
  method is a verbatim 9-gram scan, so it catches reuse and not paraphrase. It
  returns the book's recurring idiom ("read from the author lists this project
  records"), the deliberate 23-species restatement, and one genuine doubling the
  close read also found and ranked: "the active ingredient is the level of one
  isoform rather than the absence of the other" at `:779-781` and `:790-791`
  (its 3.15). That one is **pre-merge** — it sits in the WT1 section, untouched
  by this commit. The two drafts overlapped at exactly two destinations and
  neither produced a doubled passage.
- **No twin of the removed claim.** `bottom half`, `conserved` and
  `conservation` return nothing anywhere in `:476-712`, so the "conserved bottom
  half" sentence was removed cleanly.
- **Both 23-species statements carry the floor scope** ("with enough events to
  test", `:105` and `:1659`) — the thing PICKUP said must not be dropped. The
  close read's 1.3 faults `:1657-1660` for a different reason, the quantity, not
  the scope.
- **No animal subtotal of the 65 species anywhere**, in either direction, which
  is the other thing PICKUP forbade.
- **"Three bodies of evidence" (`:1612`) and "The three results" (`:1680`) still
  hold**: the two inserted surveys extend the conservation body rather than
  adding a fourth.
- **Gates.** All 11 pass at state B and, re-run for this audit, at state C.
  `check_style`: 0 issues, mean 18.2 — the style gate PICKUP expected to fight
  did not fight, because both drafts were written short on purpose and the merged
  mean fell from 18.9. One thing to watch rather than fix: `0d53d47`'s rename of
  `### Termites replaced the splice switch` to `### What the termite transcripts
  show instead` makes a second Wh-opener beside `## How much of this is
  functional`, which the worked-cases draft's heading-budget note puts at a cap
  of two. That budget now has no headroom.

---

# D. Contradiction rulings: 13

## Tree draft — 4 numbered, plus 1 unnumbered

**T1. The opening's inclusion test excludes most of this material. — SETTLED.**
The phenotype test is kept and a clause for the two other kinds of evidence is
added, which is PICKUP item 3's ruling; the draft's own proposal, narrowing the
closing to "the worked cases", is the one PICKUP called too strong and it was not
taken. Collateral: the insertion re-points "They" at `:31` (close read 2.13).

**T2. The closing ties the functional minority to conservation; `ANM-069`,
`ANM-066` and `ANM-061` cut across it. — NOT ADDRESSED BY THE COMMIT; PARTLY
SETTLED AT STATE C; STILL OPEN AT THE BUNDLING SENTENCE.** None of the merge's
five repairs touches this. The merge put all three contradicting records into the
chapter and left `:1681-1682`, "A minority are switch-like, frame-preserving and
conserved", untouched. `0d53d47` has since fixed the half the draft stressed
most — the frame-preservation-versus-conservation conflation at `:1657-1660`
(close read 1.3) — and has withdrawn the filing of the chapter's own cases (its
1.5). What remains open is the bundling itself, asserted three paragraphs below
two inserted surveys saying splicing is well conserved in only some tissues and
that organ profiles group by species within six million years.

**T3. The callout's "Two limits" and its abstract count. — SETTLED, with
residuals.** "Three limits", count recomputed to 42 of 114, preprint sentence
widened past Dscam1 and enumerated. The because-clause the commit attached to all
five was wrong and is repaired at state C (close read 1.2); see A2 for the
undeclared figures and A5 for the rider and the two-situations point.

**T4. One nematode stands for the invertebrates. — SETTLED, and the draft entry
was stale.** The chapter already read "The same split appears in one
invertebrate. In *C. elegans*, …" before the merge; the draft quotes the older
wording, so this contradiction was answered before it was landed against. The
merge added the multi-species pointer the entry asked for, which is the sentence
the close read's 1.3 then faults on a different ground.

**T-outside. Chapter 2 against chapter 3's `#sec-class-balance`. — SETTLED as far
as this chapter can settle it.** `ANM-117`'s scope clause sits at both places
where the chapter states the retention-over-skipping ordering (`:68-70`,
`:159-162`), which its kind-2 rule requires, and the non-independence sentence
carries no citation, as its kind-3 status requires. Neither chapter says the other
is wrong and neither averages them. The close read's 2.4 faults the hedging at
`:158-165` on note-provenance grounds, which is a claims matter, not a placement
one. Still owed outside this chapter: the reciprocal note on `PFO-427`, a record
for `ANM-048`'s comparator half, and the re-run grep behind the animal-subtotal
absence.

## Worked-cases draft — 8

**C1. "Every case earlier in this chapter comes from the second group" becomes
false. — SETTLED WRONGLY BY THE COMMIT; SETTLED AT STATE C.** The commit narrowed
it to "Every case earlier in this chapter **that ties an isoform difference to a
phenotype** comes from the second group." That excludes the turtle and the period
case, two of the three the entry names, but not the third: `ANM-083`'s section
does tie an isoform difference to a phenotype, through the female-specific pair.
It also widened the claim onto cases neither draft raised — spastin, which the
chapter says in the same breath is two start codons on one message and not a
splice choice at all, and *neflb*, a forced retention that is a splicing event but
not a frame-preserving conserved one. The close read reached the same list
independently (its 1.5, spastin / *neflb* / *tardbpl*) and `0d53d47` has
withdrawn the filing entirely.

**C2. The opening promise. — SETTLED for the turtle; stretched for `ANM-105`.**
The turtle is covered by "measurements that stop short of the tie". The horn
primary is a whole-gene knockdown carried defensively, which fits that clause only
on a generous reading of "the tie" as the isoform-level tie. Workable; the close
read's 2.13 makes the same judgement from the other side ("true of the chapter and
not sufficient").

**C3. The Dscam1 section's framing, which `ANM-094` contradicts. — SETTLED, with
the repair itself defective.** Narrowed to "in the fly" plus a forward pointer,
which is the right repair; the pointer drops the cell-line scope (close read
2.10). The entry's own premise, that the counter-example "sits in the same
section", is false as landed — see A3, where that is a good thing.

**C4. The honeybee needs Tra2 and the dung beetle does not. — SETTLED AS THE
DRAFT INTENDED, which is stated and unresolved.** The dung-beetle section carries
both halves: "The honeybee result above is the opposite" (`:636-638`) and the
three surviving adults (`:650`). No repair was needed at the merge and none was
made; the draft prose does the work. For the record, the honeybee passage at
`:588-592` carries no forward pointer, so a reader meeting it first sees no sign
of the disagreement. The close read's 2.2 faults a neighbouring antecedent at
`:649-654`.

**C5. `#sec-one-lab`'s "found one primary study from another group". — SETTLED,
and better than asked.** The entry asked only that the mite section keep saying so;
the merge moved the disclosure into `#sec-one-lab` itself, so the sentence no
longer depends on a section 70 lines down. The right repair, and close read 2.1 is
the collateral damage it did. A3 records why the surrounding counts survived.

**C6. The callout's abstract count and preprint sentence. — SETTLED NUMERICALLY,
SETTLED WRONGLY ON THE REASON.** Both counts reproduce and the enumerated five are
the right five. See T3, A2, close read 1.2.

**C7. The PKM lesson applies to two of the new results. — SETTLED in the new
sections, VIOLATED in a repair.** The mite closing says "measured in a
heterologous insect cell line"; `ANM-104` says "That experiment is in a cell line
rather than in the animal"; the turtle says the measured variable is incubation
temperature and that its authors call the result a hypothesis needing functional
testing. All three hold. The one sentence that breaks the lesson is the merge's
own Dscam1 repair (close read 2.10).

**C8. "A repertoire can be both redundant in expression and non-redundant in
function". — SETTLED WRONGLY.** The qualification is right and points the wrong
way (close read 2.3).

---

# E. What to do next, in order

`be6f1da` has closed items 1-4 of the list this audit first carried — the
`#sec-one-lab` antecedent, the fruitless pointer, the Dscam1 cell-line scope and
the opening's "They" — so what remains is the part the close read does not cover,
plus one of its own severity 3s.

1. **`#sec-sexdet-fly`'s heading scope** (A1). Still 140 of 238 lines
   non-*Drosophila* at `be6f1da`. Unruled by anyone; the landing order that
   caused it was correct and mandatory, so this needs a decision rather than a
   repair.
2. **The conserved-minority bundling** (T2), the one contradiction the commit
   left wholly untouched. States C and D fixed the conflation beside it and
   withdrew the filing of the chapter's own cases; the bundling sentence itself
   still stands three paragraphs below two surveys that cut across it.
3. **Declare the preprint figures, or record knowingly that they are spelled
   out** (A2). Do not rely on the gate: it passes them by accident, because `4`
   is ignored outright and `5` is licensed by an unrelated `graubove` claim.
4. **Record A3** wherever heading levels are revisited, so the mite `##` is not
   "corrected" into `#sec-dscam` on the strength of the draft's own prose, taking
   `#sec-one-lab`'s "twenty sources" disclosure with it. Still exactly twenty at
   `be6f1da`.
5. **Correct the word-count claim** if the commit message or `PICKUP.md` is
   quoted (A4). `scripts/wordcount.py` is the project's definition: 8,462 →
   14,656 at the merge, 14,881 at `be6f1da`. The commit's 14,965 matches no
   method at any state.
6. Close read 3.7, "One is a measurement", still open at `be6f1da:1285`.

---

# F. Method, and what it does not cover

- Read in full: both drafts, `d26bbff:research/reviews/PICKUP.md`,
  `git show d26bbff`, `git show d26bbff^:chapters/02-animals.qmd`, state B, state
  C, and `research/reviews/ch02/fable-read-2026-12-18.md`.
- Placements judged by named anchor headings only. Heading levels compared
  draft-to-chapter one by one. Draft prose compared to the chapter
  paragraph-by-paragraph, falling back to sentence level on any mismatch.
- The two callout numbers recomputed from `evidence.text_access` and
  `source.preprint` across all of `research/*.yml`, at state B and state C.
- `git` used only for `show`, `log`, `diff` and `status`.
- **Not covered**: the prose against the records, which is the close read's remit
  and which it has done to 800 sentences; the prose as `be6f1da` now leaves it,
  beyond re-verifying A1-A4 against it; `scripts/merge_blocks.py`; and paraphrase-level duplication, since the
  duplication scan is verbatim.

One observation on shape, since the brief asks for the landing. Of the **13
sentences the merger wrote**, six carry a defect: the callout's because-clause,
the Dscam1 "one animal below", the mite insertion that stole "That study"'s
antecedent, the fruitless "below", the closing narrowing, and the opening trio
that re-pointed "They". Every one is a repair that moved or misdirected a
reference, and in four of the six the repair reintroduces a smaller version of the
defect it was written to fix. The drafts themselves landed clean, and the
mechanical landing — seventeen placements, twenty-nine heading levels, three
surgical edits, the nesting decision the whole merge turned on — has no errors in
it at all.
