# Audit — the evidence-standing prose written into six chapters and the front matter on the evening of 2026-12-12

Reviewer pass over every prose change to `chapters/*.qmd` and `index.qmd` in
today's commits from `f958909` onward. **The body of this audit was made against
`b980c4b`**, which was `HEAD` when the pass started, and every chapter line cited
below was opened at that revision. Ten further commits landed under the pass; the
revision note immediately below re-checks every finding against
`b250706` and labels each one **standing**, **reworded** or **fixed since**, with
line numbers re-read at `b250706`. Line numbers given in the body are
`b250706`'s wherever a finding stands there.

Scope, by file and by commit:

| file | today's commits in scope |
|---|---|
| `chapters/01-foundations.qmd` | `f958909`, `e37dacf`, `8823120`, `9093d4a`, `cd688cf` |
| `chapters/02-animals.qmd` | `4808202`, `d4d0d0b` |
| `chapters/05-long-reads.qmd` | `c58f626`, `26c4408`, `cbd877b` |
| `chapters/11-transcript-to-protein.qmd` | `eb7e1d1` |
| `chapters/12-proteoforms-drugs.qmd` | `6c6a989`, `7c3f1d1` |
| `chapters/13-accounting.qmd` | `ba927c7`, `3295a5e` |
| `index.qmd` | `a7e9f1e` |

Nothing was edited; nothing was staged or committed. No source-paper text is
quoted: quotations are of the chapter and of record `claim` sentences, both of
which are this project's own prose. Stored `evidence.quote` spans were read in
the audit and appear nowhere here.

**Summary of what is wrong, counted from the sections below.**

Wrong numbers and internal contradictions, five:

1. `12-proteoforms-drugs.qmd:76` makes the ceiling a property of the instrument,
   which `DRG-046` does not say and which the same paragraph pair contradicts
   nine lines up from the same bibkey (§2).
2. `02-animals.qmd:189-192`, three of its four figures about this project's own
   records do not reproduce from the repository (§4).
3. `12-proteoforms-drugs.qmd:9`, "Seven sources are abstract-only" counts a
   source held as full text (§4).
4. `13-accounting.qmd:40`, the ENCODE4 row carries no preprint tag though every
   record behind it is a preprint (§4).
5. `13-accounting.qmd:38`, the cattle row's assay names one platform where the
   row's own figure compares two (§4).

Relations asserted of a whole from a part, five: `12-proteoforms-drugs.qmd:154`
"one laboratory's" (three names of nine and sixteen); `11-transcript-to-protein.qmd:1409`
and `:1496` "not two groups'" (two of forty-eight, two of forty-three);
`11-transcript-to-protein.qmd:909` "A group bounding its own method" (one shared
author); `01-foundations.qmd:459` "and the third does not" (an absence `FND-359`
refuses); `02-animals.qmd:92` "not independent of each other" (one shared last
name across sixteen, nineteen and eighteen).

Facts resting on a lead, a note or a bare metadata field rather than on a claim,
four: `05-long-reads.qmd:509` (a lead that says the identification was not
established); `12-proteoforms-drugs.qmd:470-474` (a note's qualifier dropped);
`12-proteoforms-drugs.qmd:120-123` (a note's wording, correctly placed but
unpromoted); `05-long-reads.qmd:291-293` (a note's limitation dropped).

Wrong or missing referents, three: `11-transcript-to-protein.qmd:2588` "the same
authors"; `11-transcript-to-protein.qmd:2751` "The three papers" and "the
tissue-proportion analysis"; `01-foundations.qmd:1667` "the quantifier this
chapter cites for the generative model".

This project's internal apparatus in published prose, two:
`12-proteoforms-drugs.qmd:438` "is not stated in the record" and
`02-animals.qmd:189` "Of the thirty records behind this section" (§4).

Front matter, one definition that contradicts the usage and its own next
sentence, and one clause that misdescribes the common case (§7).

Chapter 13's assay column: six cells assert a method or platform no record
behind the row states (§5).

Two items of the afternoon audit are still open (§6). **Fourteen** of its
findings are confirmed fixed, three of them under this pass, together with six
fixes made by today's own chapter 2, 5 and 12 review passes (§8). Every ordinal
and byline count in the new chapter 1 and chapter 11 prose checks out against its
claim, as do six of the seven new chapter 13 figures.

---

## 0. Revision note — ten commits landed under this pass

The pass began at `b980c4b` and finished at `b250706`. In between, ten commits
touched chapters, four of them files in scope:

```
b250706 chapter 2: fifteen records, and the titin section stops inheriting a review's wording
59e1952 chapter 2: the rescue was scoped to one cluster's alleles, not to all of them
59306ec chapter 2: one nematode was standing for the invertebrates, and three superlatives
31c414a chapter 2: three sources cited for more than they measured
0ab92f5 chapter 2: a result in the opposite direction, dropped from the paragraph it contradicts
221af23 chapter 2: the model disclosure counted in the unit it did not name
b7ab0de chapters 1 and 9: a heading over-claimed, and two references to a line a reader cannot see
6ec77f7 chapter 12: seven dropped qualifiers and one verdict the records do not carry
5171a90 chapter 12: seven more, mostly sentences about how much is known
abb5d91 chapter 2: four more from its review, three of them sentences about evidence
```

`git diff --stat b980c4b..b250706 -- chapters index.qmd` touches only
`01-foundations.qmd` (8 lines), `02-animals.qmd` (125), `09-catalogs.qmd` (2) and
`12-proteoforms-drugs.qmd` (91). So **every finding below about chapters 5, 11
and 13 and about `index.qmd` stands untouched at `b250706`**, and
`git diff --stat f958909~1..b250706 -- chapters index.qmd` confirms no chapter
outside the seven in scope carries in-scope prose except `04-technology-arc.qmd`
(`2718e8a`, a byline-record commit outside this brief) and the two lines of
`09-catalogs.qmd` noted in §6.

Status of each finding at `b250706`, each re-grepped by its quoted text:

| finding | status at `b250706` |
|---|---|
| ch12 instrument clause (§2) | **standing**, at `:76`; survived `6ec77f7` and `5171a90`, both of which edited the same paragraph |
| ch12 "Seven sources are abstract-only" (§4) | **standing**, `:9` |
| ch12 "one laboratory's" (§1) | **standing**, `:154` |
| ch12 CD20 morpholino qualifier (§8) | **standing**, `:470-474` |
| ch12 `elhamraoui` note wording (§2) | **standing**, `:120-123` |
| ch12 AR-V7, mehlferber (passes) | **standing**, `:624`, `:720` |
| ch02 titin (§3) | **reworded**, and the first half is fixed; see §3 |
| ch02 Dscam "not independent of each other" (§1) | **standing**, `:92` |
| ch02 PKM "the pancreas byline" (§1) | **standing**, `:775-777` |
| ch02 `wilhelm` rewrite (pass) | **standing**, `:195-199` |
| ch01 "On the next line" (§6) | **fixed since**, by `b7ab0de` |
| ch01 "the same two papers" (§6) | **fixed since**, by `b7ab0de` |
| ch09 "The next line of the paper" (§6) | **fixed since**, by `b7ab0de` |
| ch01 `@sec-ends` heading (afternoon item) | **fixed since**, by `b7ab0de` |
| all other ch01 findings | **standing**; the only other ch01 change is the heading |
| every ch05, ch11, ch13 and `index.qmd` finding | **standing**; those files are untouched |

**In flight at the moment this report was saved.** `chapters/12-proteoforms-drugs.qmd`
and `research/12-proteoforms-drugs.yml` are both modified and uncommitted in the
working tree, by another agent, and the uncommitted text repairs two of this
report's findings. I did not audit uncommitted work and the findings below stand
as written against `b250706`; what follows is a pointer so nobody reports them
twice.

- The instrument clause of §2 is gone from the working tree. The paragraph now
  reads "The two studies differ in three ways", names both instruments and their
  makers against their own bibkeys, and closes "Which of the three sets the
  window is not settled by anything read for this book". That is the right fix
  and a better one than the deletion I suggested.
- The "one laboratory's" sentence of §1 is **strengthened** rather than softened,
  to "one document establishes that they are one laboratory's", and the yml diff
  shows new records `DRG-150` and `DRG-151` written for it, anchored on the
  targeted paper's own reference list and on its own statement naming the
  laboratory its tool was developed in. If those records say what the diff
  suggests, the stronger sentence is licensed and the finding in §1 is answered
  in the only way that answers it — by a document, not by a name match. Worth a
  reviewer's eye on the new records rather than on the sentence.
- `12-proteoforms-drugs.qmd:9` ("Seven sources are abstract-only", §4),
  `:454` ("is not stated in the record", §4) and the CD20 qualifier (§8) are all
  still present in the working tree.

**Not audited.** The 125 new lines of chapter 2 and the 91 of chapter 12 are
their own writing pass and most of them are new evidence-standing prose. I
audited one sentence of it in full — the records count at `02-animals.qmd:189-192`,
§4, which is the highest-risk number in it — and one phrase,
`12-proteoforms-drugs.qmd:438`, §4. The rest needs its own hour. The sentences I
would send a reviewer at first are, in chapter 2, "Counted by source rather than
by record it is seven of sixteen" (§4), "twenty sit on sources that share one
last-author name string", "That cascade is the cleanest example in this book of a
splicing switch running a developmental programme", "the most thoroughly
dissected one in it", and the three-tissue CD45 dose comparison at "three dose
effects rather than one comparison at matched dose"; and in chapter 12, "A review
reports thousands of protein forms from a cell lysate in a single
intact-molecule study ... The measurement is relayed there rather than made
there", "No limit of detection is stated for that peptide", "at least 39 per cent
surface CD20", and "where the record set's cleanest experiment sits".

---

## 1. A whole asserted from a metadata match, or from a part

### DEFECT — `12-proteoforms-drugs.qmd:154` "they are also one laboratory's"

```
chapter says: "Both results point the same way, and they are also one
  laboratory's. The author lists this project records for the two papers end on
  the same name and share two others, read from metadata rather than from either
  document."
```

The counting half is right. `DRG-012` to `DRG-015` record
`korchak2024isprm` with nine authors and `DRG-056` records
`miller2022longreadproteogenomics` with sixteen. Sheynkman, G. M. is last on
both; Jordan, B. T. and Jeffery, E. D. stand on both. So "end on the same name
and share two others" is exactly three shared names, which I counted off the two
`source.authors` fields — correct.

What is not licensed is "one laboratory's". No claim in
`research/12-proteoforms-drugs.yml` states any relation between these two
bylines; the three shared names are all the evidence there is, and **six of
korchak's nine names stand on neither list**. This is the same move the afternoon
audit struck at chapter 1 `:1006` ("The map and the method behind it are one
group's", for five of thirty-nine) — and it is weaker here, because there the
smaller byline was wholly contained in the larger and here neither contains the
other.

The sentence the paragraph already ends on is the publishable form and needs
nothing new: "neither is corroboration of the other from elsewhere". The
declaration "read from metadata rather than from either document" is good
practice and matches `index.qmd`'s new definition.

### DEFECT, half fixed since — `02-animals.qmd:640-641` (b980c4b), now `:661` "Everything here about titin is relayed through it"

See §3. At `b980c4b` the sentence was both an overstatement about the section and
an unlicensed statement about the source; `b250706` fixed the second half with
`ANM-110` and left the first standing, because the section's own uncited callout
is still inside it.

### LOW — `02-animals.qmd:92-96` "The confirmations are not independent of each other"

```
chapter says: "The confirmations are not independent of each other. The author
  lists this project records for the minigene test, the genome-level study and
  the timing result below all end on the same name. That is read from metadata
  rather than from a byline in a document."
```

The byline fact is **correct and I verified all three**: `DSC-009`
(`wang2012dscamlcr`, sixteen names), `DSC-010`/`DSC-011`
(`dong2022dscambalancer`, nineteen names) and `DSC-012`
(`dong2026dscamrnastructures`, eighteen names) all end on Jin, Y. The
metadata declaration is correct, and it is the right declaration: no claim in
`research/02-animals.yml` carries this relation.

Two smaller things. "not independent of each other" is an identity inference from
one shared last name across bylines of 16, 19 and 18 — the project's own
judgement, legitimately in the book's voice under `SCHEMA.md` kind 3, but it is
the strongest reading the evidence permits and the paragraph does not show its
work the way the chapter 1 paragraphs do. And "The confirmations" has to reach
backwards to a paragraph that calls the minigene work "The direct test of that
model" and forwards to a "timing result below"; naming the three would cost
nothing.

The paragraph's two other group assertions are clean. "The model they test was
proposed elsewhere" is `ANM-006` (`dscam2005dockingselector`, Graveley, B. R.,
sole author, who stands on none of the three bylines), and "the dispute that
follows comes from a third group" is `DSC-013`/`DSC-014`
(`ustaoglu2019dscamsrrm234`, seven names, disjoint from all three). Both check.

### OK, with one wording problem — `02-animals.qmd:775-777` "The two nulls are not two groups"

```
chapter says: "The two nulls are not two groups. Five of the seven names on the
  pancreas byline also stand on the colon one, read from the author lists this
  project records for the two papers rather than from either document."
```

**The count is right.** `SWI-026` (`hillis2018pkm2pdac`) has seven authors and
`SWI-025` (`lau2017pkm2colon`) eleven; Hillis, Lau, Dayton, Di Vizio and Vander
Heiden stand on both, and Devoe and Danai do not. Five of seven. This is the
best-supported group statement written today, and `SWI-026`'s own note says it
in those words ("Five of this paper's seven authors also appear on SWI-025, so
the two nulls are not independent groups").

Two notes. First, the relation lives in a **note** and in no claim, so by this
project's own rule it is not citable — which the chapter handles correctly by
carrying no citation on the sentence and declaring the metadata. Second, the
sentence calls the two lists "the pancreas byline" and "the colon one" in the
same breath as saying they were not read in either document. `index.qmd`'s new
callout makes exactly that distinction ("a match of name strings is weaker
evidence than a byline"), so the chapter is using the word the front matter
reserves for the stronger case. "author list" twice fixes it.

### GOOD — `11-transcript-to-protein.qmd:1928-1935` "The data the rule was tested against is not outside data"

This one is exemplary and should be the model for the others. `PRO-422`'s claim
states the four-name byline, the positions ("Marc Vidal third and Yu Xia
fourth"), the other side's standing ("last and next to last in the author list
this book records"), the metadata-only status of that half, and the fact that
the assessing paper's own reference entry "prints six names before stopping and
reaches neither". **Every one of those appears in the prose and nothing beyond
them does.** `PRO-422`'s note sets out what the record does not license — "the
word byline for the dataset's side" and "calling the two one laboratory" — and
the prose takes neither. The opening judgement ("not outside data") is uncited
and in the book's voice, which is what the note asks for.

### DEFECT — `11-transcript-to-protein.qmd:1408-1412` and `:1496-1499` "not two groups'"

Two new paragraphs reach "not two groups'" from a two-name overlap:

```
chapter says (:1408): "The catalogue and that peptide work are not two groups'
  either. The catalogue carries Leron Kok sixth and Eric Deutsch eighth of the
  forty-eight names on its byline..."
chapter says (:1496): "The warning and the assessment it bears on are not two
  groups'. The peptide assessment carries Anne-Ruxandra Carvunis fifteenth and
  Aaron Wacholder thirty-third of the forty-three names on its byline..."
```

Both ordinal sets check exactly against `PRO-423` and `PRO-419`. The second case
is the stronger one: the warning's **complete** two-name list signs the
assessment, so total overlap in one direction, which is the relation chapter 1
now states as "whose author lists overlap completely in one direction" rather
than as "one group's". The first case is two of forty-eight in one direction and
three of three printed names in the other.

The problem is consistency, and in the chothani case it is also placement:
`PRO-423`'s **claim** itself ends "are therefore not two groups' work", so the
chapter inherits the judgement from inside a cited claim rather than owning it.
That is the shape `SCHEMA.md` names — a kind-3 judgement sitting behind a
citation — except that here it is the record, not the writer, that put it there.
Chapter 1 was corrected this afternoon for saying less than this on better
evidence. Either both chapters say "overlap completely in one direction" and
leave the reader the inference, or chapter 1's correction was unnecessary.

### The test I applied to every "group" sentence, and how chapter 1's own three fare

Chapter 1 carries three in-scope sentences of the same kind, and consistency
requires ruling on them rather than letting them pass because their arithmetic
checks. The test I used has two parts: **what share of each byline is shared, in
each direction**, and **whether the sentence is uncited or sits behind a
citation**.

- **`:636`, "That decomposition and the transcript-ends result above are not two
  groups' work."** Three of four names on each of two four-name bylines, with
  the earlier paper's full list printed in the later one's reference entry
  (`FND-357`). That is the highest overlap any of today's sentences rests on,
  and the sentence is the paragraph's uncited opener with the citation closing
  the paragraph. **Passes**, and it is the model: the overlap is near-total in
  both directions and the paragraph shows its work name by name.
- **`:1200`, "That test was made by the group that defined the enhancers."**
  Three of four names in each direction, plus the paper's own first-person
  statement that it had previously reported the method (`FND-345`). The
  first-person statement is doing most of the work, which is what makes "the
  group" sayable here and not elsewhere. **Passes.**
- **`:1940`, "Those two readouts come from the same group."** Three of three in
  one direction, three of six in the other, both bylines read in their own
  documents (`FND-358`). The afternoon audit passed this conditionally on
  `:1006` being reworded, and `:1006` was reworded. **Passes.**

So the three chapter 1 sentences rest on 75 to 100 per cent overlap, with a
first-person statement behind one of them. The four I mark as defects rest on
three names of sixteen (`12-proteoforms-drugs.qmd:154`), two of forty-eight
(`11-transcript-to-protein.qmd:1409`), two of forty-three (`:1496`) and one
(`:909`). The line this audit draws is not arbitrary: where the smaller byline is
wholly inside the larger **and** the chapter prints the names, the group
statement is checkable by a reader; where it is two names of forty-eight, it is
not, and "overlap completely in one direction" or "share an author" says what is
known. `02-animals.qmd:92`'s one shared last name across sixteen, nineteen and
eighteen names is the weakest of all of them, and `02-animals.qmd:775`'s five of
seven is on the right side of the line.

### LOW — `11-transcript-to-protein.qmd:909` "A group bounding its own method"

Retained from before today, in a paragraph rewritten today. `PRO-418` licenses
exactly what the new sentences say — the reporter study's two-name byline, both
reference entries, "So the negative that bounds reporter-based tail work and both
positives it is set against share an author" — and that is **one** author, Mayr.
The next sentence converts one shared author into "A group bounding its own
method". Same shape, one line later, and nothing new is needed to fix it: the
licensed noun is the author, not the group.

### OK — `01-foundations.qmd:1015-1026` the map, the method, and three of the five bounds

```
chapter says: "The map did not test an outside method. ... its own reference
  entry for that method prints all five of its authors, every one of whom stands
  on the map's thirty-nine-name byline [@vannostrand2020rbpmap]. Those five are
  the method paper's entire author list."
chapter says: "Three of the five come from the map and the method behind it,
  whose author lists overlap completely in one direction."
```

`FND-356` licenses all of it, including the five names and the thirty-nine. The
afternoon audit's "one group's" is gone and "overlap completely in one
direction" is the accurate relation. **I counted the five bounds myself**: bound
1 (`:1028-1032`) is the map, bounds 3 and 4 (`:1040-1046`, `:1048-1054`) are the
method, and bounds 2 and 5 are `jangi2014rbfox2autoregulation` and
`arias2015designerexons`. Three of five. Correct.

### DEFECT, mild — `01-foundations.qmd:459` "and the third does not"

```
chapter says: "Two of the three pairs share names, and the third does not."
```

The first half is right: the 2026/2021 pair shares Parada and Hemberg, and the
2026/2014 pair shares Irimia, both read in documents. The second half asserts an
absence that `FND-359`'s claim explicitly refuses to support — its closing clause
reads "so what two documents establish is that no printed name is shared, **not
that the two author lists are disjoint in full**", because the 2014 paper carries
more names than the 2021 paper's reference entry prints. The paragraph reaches
that qualification at `:468-470`; its lead sentence does not carry it. This is
the afternoon audit's `:457` finding in a smaller form: the general case at the
top, the exception five lines down. "and the third shares no printed name" costs
two words.

---

## 2. Written from a reviewer's paraphrase rather than from a claim

### DEFECT, the worst of this pass — `12-proteoforms-drugs.qmd:74-78` the instrument

```
chapter says: "The two studies differ in more than one way. One sample was a
  complex human lysate and the other a single fibre from another species, and
  the lower ceiling is reported as a property of the instrument used rather than
  of the molecules [@mccool2022topdown]."
```

`DRG-046`, the record behind it, reads:

```
DRG-046 claim: "That survey was confined to proteoforms smaller than 30 kDa on
  the instrument used, and the authors report that most of what it identified was
  10 kDa or smaller, which they name as a main limitation of the study."
```

That gives the instrument as **the scope on which the confinement was done** —
the survey was confined to that window on that instrument — and not as the cause
of the ceiling. "Reported as a property of the instrument" is not in the claim.

Worse, the chapter already says the opposite eleven lines above, from the same
bibkey and from `DRG-047`:

```
chapter says (:66-69): "The reason offered is signal dilution rather than any
  property of the protein. A larger molecule spreads its ions across a wider
  range of charge states, so its signal-to-noise ratio falls sharply in a complex
  sample [@mccool2022topdown]."
DRG-047 claim: "The authors attribute the loss of large proteoforms to signal
  dilution: a bigger protein spreads its ions across a much wider range of charge
  states, so its signal-to-noise ratio falls sharply in a complex sample."
```

So the two paragraphs put the same source on both sides of the question, and the
new one is the side no record supports. A reader comparing them cannot tell what
the paper said. `DRG-047` makes the mechanism a joint property of molecular size
and sample complexity, which is precisely the competing explanation the new
paragraph was written to keep open.

**This one has now survived three passes.** `6ec77f7` and `5171a90`, both later
today, both reviews of this chapter, each edited the paragraph above it — the
attribution there went from "The same authors state the limitation" to "One of
those two surveys states the limitation", which is a real fix of a different
defect in the same breath — and neither touched `:77`. Two reviewers reading the
two paragraphs together did not see that they disagree. That is the strongest
argument in this report for a gate, or a convention, that makes a reviewer read
every sentence citing one bibkey together.

**On the lead.** The brief says a lead calls the question open. The lead in
`research/12-proteoforms-drugs.yml` that touches this says of an unread bioRxiv
preprint that it "would show whether the 30 kDa constraint in DRG-046 has
moved" — that is the constraint's currency, not the instrument-versus-molecules
question, and a lead is not citable either way. The chapter's own closing
sentence, "Which of those differences sets the window is not settled by anything
read for this book", is a statement about this book's corpus in the book's voice
and is legitimate under `AGENT-BRIEFS.md`. It is also sufficient: delete the
instrument clause and the paragraph is correct.

**Fix:** "One sample was a complex human lysate and the other a single fibre from
another species, and the lower ceiling was reported on an instrument the survey
confined to proteoforms below 30 kDa."

### DEFECT — `05-long-reads.qmd:508-515` the second method's author list rests on a lead

```
chapter says: "The disclosure covers two methods in this chapter, not one. The
  same name stands second on the author list of the reference-free assembler
  described above, and the three records behind that description are likewise
  that method's authors' own account of what it does [@grabherr2011trinity].
  Whether the two author lists carry the same person was not established from any
  document read here."
```

The ordinal is correct — `grabherr2011trinity`'s `source.authors` runs
"Grabherr, M. G.; Haas, B. J.; ..." — and "the three records behind that
description" is right (`LR-108`, `LR-109`, `LR-110`, cited at `:426`, `:433`,
`:437`), as is "the two records" for LRAA (`LR-119`, `LR-120`, cited at `:489`
and `:493`).

But **no claim in `research/05-long-reads.yml` holds the assembler's byline
position.** It is in a `leads` entry, which says in terms: "The reference-free
assembler recorded at LR-108 to LR-110 (PMC3571712) lists Brian J. Haas as its
second author ... **This pass did not establish the identification from any
source.**" That lead is also the origin of the whole "two methods, not one"
framing, and `AGENT-BRIEFS.md` records the same lead as having "already named the
problem in those words". A lead is not citable; the chapter cites
`[@grabherr2011trinity]` for the position.

Two consequences. The position comes from the record's `source.authors` field,
and that source block carries `metadata_source: crossref` — so it is
Crossref-resolved metadata, not a byline line read in the document. (I checked
the field rather than taking the file's own metadata note, which says the field
was left unset and is now stale: `research/05-long-reads.yml` has since been
through `resolve_metadata.py`.) This is therefore exactly the case `index.qmd`
now says "the text says so" about, and the text does not say so here, while
chapters 2, 11 and 12 all do. And the fact needs a claim of its own:
it is a kind-1 missing fact, readable on the document's byline line, so it is
promotable, and `LR-121` is the precedent for how (it anchors the LRAA byline
position on a line and names the author).

The surrounding disclosure is otherwise careful and correct: "Whether the two
author lists carry the same person was not established from any document read
here" matches the lead's own limit, and "this project's own record names the
director as an author of the long-read framework" matches `ALLOCATION.md` and
`LR-121`. The opening callout's "two methods whose author lists carry the name of
the person directing this project" is the careful construction and holds. I also
checked the cross-reference: `## A disclosure` at `:497` is a callout title
inside `:::: {.callout-important}`, not a section heading, so the disclosure does
sit inside `@sec-identification` and `:14`'s pointer resolves.

### DEFECT, mild — `05-long-reads.qmd:212` a negative about a document behind a citation

```
chapter says: "...in each of five human cell lines from one public nanopore
  direct-RNA dataset, whose kit that source does not name [@li2026genomic]."
```

`LR-056` gives the five cell lines and the per-sample rates and says nothing
about a kit; no record states that the source does not name one. An absence
inside the cited document, asserted behind the citation, is the shape this
project has twice corrected elsewhere. The book-voice form — "no kit is named in
what was read for this book" — says the same thing and is checkable.

### LOW — `12-proteoforms-drugs.qmd:120-123` a note's wording, correctly placed

```
chapter says: "...on high-resolution instruments [@elhamraoui2024indistinguishable].
  That proteome holds one representative sequence per gene, so the search space
  contains no pair of isoforms of one gene. The figure says nothing about telling
  two isoforms apart."
```

This is `DRG-054`'s **note**, almost word for word. The handling is right: the
citation closes before it and the two sentences carry none, so nothing is
smuggled behind a reference. But the content is a fact about the cited paper's
search space, not a judgement — a kind-1 missing fact under `SCHEMA.md`, and the
project's standing rule is that such a note gets its own claim. It is currently
load-bearing for a paragraph whose whole point is that the 0.32 per cent figure
answers a different question. Promote it.

---

## 3. Pushed before verification — the titin section

**Status: the first half of this finding was fixed under the pass, by `b250706`.**
At `b250706` the section runs `:639-672`, "measured none of it" is gone, and the
sentence now reads "The review calls itself a review in three places of its own.
It reports no measurement, and no section of it is headed methods or results
[@li2022rbm20titinstiffness]. Everything here about titin is relayed through it."
That commit added `ANM-110` to `ANM-114`, and `ANM-110` anchors the
self-description on three of the document's own lines, so the sentence now has a
claim behind it rather than an inference. The dose wording is also split from the
mutation wording with `ANM-113` behind it. Both of those are exactly the right
repair and I confirmed the records exist.

**What still stands at `b250706`:** the second half below. "Everything here
about titin is relayed through it" is still false for the section's own
collapsible callout, which is unchanged at `:663-673`, carries no citation, and
whose content no record holds.

The finding as written against `b980c4b` follows, because the reasoning on the
callout is unaffected.

```
chapter said (b980c4b, :636-641): "A review describes RBM20 as the main regulator of
  titin pre-mRNA, and reports that losing a single functional copy shifts
  splicing toward highly compliant isoforms and impairs the Frank-Starling
  response [@li2022rbm20titinstiffness]. On that account a splice-factor dose
  change is enough to alter cardiac mechanics. Everything this section says about
  titin is relayed from that review, which measured none of it."
```

**What is licensed.** `ANM-024`'s claim says "the review describes RBM20 as the
main regulator of titin pre-mRNA, and reports that losing one functional copy
shifts TTN splicing toward highly compliant isoforms and impairs the
Frank-Starling response". The chapter's first sentence is that claim, including
the weaker verb "impairs", which the commit message says was chosen over
"degrades". That part is a clean fix.

**What is not licensed, two things.**

1. **(Fixed since, by `b250706` and `ANM-110`.)** "which measured none of it"
   appeared in no record. `ANM-022` and `ANM-023` do
   not use the word review at all — they state the N2BA/N2B masses, the
   364-exon gene and the PEVK/immunoglobulin composition flatly — and all three
   records are `confidence: medium` on one source,
   *Frontiers in Cardiovascular Medicine* 2022. That the source is a review is
   established (its title and `ANM-024`'s wording); that it performed no
   measurement of its own is this project's inference about the document's
   content. A review can carry original analysis. The available sentence is
   "Every statement in this section is that review's account", which is what the
   records support and what `CONTRIBUTING.md`'s rule against citing a review for
   a primary finding actually turns on.

2. **(Still standing.)** "Everything this section says about titin" — now
   "Everything here about titin is relayed through it" — is **false for the
   section's own callout**. The collapsible block, `:643-652` at `b980c4b` and
   `:663-673` at `b250706`, ("Why a spliced-out segment
   changes stiffness") is inside this `##` section and carries **no citation at
   all**; a grep of `research/02-animals.yml` for sarcomere, I-band, PEVK and
   entropic reaches only `ANM-023`'s claim and one `figure_idea`, neither of
   which holds the half-sarcomere span, the load-unfolding of the
   immunoglobulin domains or the entropic-spring reading. So the section
   contains statements relayed from nothing in the records, and the sentence
   asserting a single provenance for all of them is the only thing standing
   between that callout and a reader. Either scope the sentence to the body
   prose, or give the callout a source.

**Clean in the same commit:** the `wilhelm2022dscamneurontypes` rewrite at
`:195-199` now reports `DSC-022`'s claim ("Dscam1-dependent dendrite spacing is
not general in the fly central nervous system") instead of the lead's sentence,
and "It tests where the requirement holds, not the bias claim" is consistent with
the record's note. One thing the note holds that the prose could use: the same
paper **does** find strong dendrite defects in motoneurons and in aminergic and
peptidergic efferent neurons, which is what makes "not general"
neuron-type-specific rather than a failed replication. As written, the result
reads as wholly negative.

---

## 4. Every ordinal, count and share in the new prose

### DEFECT — `12-proteoforms-drugs.qmd:9-13` "Seven sources are abstract-only"

```
chapter says: "Seven sources are abstract-only, and those carry the
  proteoform-scale estimate, the clinical frequency of CD19 escape and the
  alternative genetic account of it, the two-promoter mechanism and
  normal-tissue footprint behind one target's selectivity, one fatal trial
  result, and one of the BRAF deletion series."
```

Seven distinct cited bibkeys in `research/12-proteoforms-drugs.yml` carry an
`abstract_only` record, and the callout's six listed items map onto them one for
one (the fourth item covering two sources). So the arithmetic reconciles. **But
the seventh source is not abstract-only.** `brafinternaldeletions2018` holds four
records: `DRG-123` and `DRG-126` are `abstract_only` on corpus document
`45067721`, and `DRG-140` and `DRG-141` are `full_text` on `usr_302497547ad7`,
an uploaded PDF. `DRG-140`'s own note says it "supersedes what DRG-123 could say
from the abstract alone".

So the sentence tells the reader that the chapter's statements about one of the
BRAF deletion series are abstract-bounded when the chapter has the full text,
and it counts that source twice: it is also one of the four PDF sources the next
sentence describes. Honest form: "Six sources are abstract-only ... and one of
the BRAF deletion series is held both as a corpus abstract and as a full text
that supersedes it."

Two adjacent figures in the same callout, both outside today's diff but worth
one line each: "Four of its sources are FDA regulatory documents and one is a
trial registry record" is exactly right (four `source_type: fda`, one
`trials`); "Four of the BRAF sources reached this book as PDFs" is also right
(four `usr_` documents) but one of those four, `shi2014acquiredresistance`, is
cited nowhere in the chapter.

### DEFECT — `13-accounting.qmd:40` the ENCODE4 row drops its preprint tag

Every `reese2023encode4` record in the repository is `preprint: true` —
fourteen in `research/05-long-reads.yml` and `CAT-005` in
`research/09-catalogs.yml`, which is the record the row's figure comes from. The
row carries no tag, while rows `:31`, `:32`, `:38`, `:39` and `:65` all carry
", preprint" and `:64` and `:67` carry ", abstract only". Chapter 5's own
opening says the ENCODE4 long-read work "appear[s] in this book's corpus only as
preprints, and [is] cited as such" (`05-long-reads.qmd:94`), so the table
contradicts the chapter that owns the source.

The figure itself is right: `CAT-005` gives 73.0 per cent of protein-coding
genes with two or more different predominant transcripts over the panel, and the
new paragraph's "most protein-coding genes of its own collection" is the scope
that record allows ("a switching rate within one sample collection"). `CAT-005`
also records that the paper's own abstract gives 74 per cent where the body gives
73.0, and that the denominator is "protein-coding genes" without saying which —
neither of which the row needs to carry, but the second is why the row should not
grow a firmer denominator later.

### DEFECT — `13-accounting.qmd:38` the cattle row's assay is still half wrong

`3295a5e` moved this cell from "short read" to "long-read RNA-seq". `VAR-360`'s
note says what neither label captures:

```
VAR-360 note: "...the gene-expression phenotype was measured on short reads
  while the isoform-abundance phenotype was measured on long reads, which is the
  confound recorded in VAR-377."
```

The row's figure is "606 | genes with an isoform-abundance association and no
gene-expression association at all". That number **is** the comparison across the
two platforms, so the assay cell is where the confound has to appear; calling the
row long-read hides it exactly as calling it short-read did. "long-read isoforms
against short-read gene totals, cattle cohort" is the cell that matches the
record.

### The other six new rows and both tables: counts verified

| row | figure | checks against | verdict |
|---|---|---|---|
| `:36` | 713 of 4,270 | `VAR-212` | exact, including "found only by one of three transcript-level quantifications" weakened to "a transcript-level quantification" |
| `:37` | 1,383 | `VAR-369` | exact |
| `:38` | 606 | `VAR-360` | figure exact; assay wrong, above |
| `:39` | 684 of 936 | `PRO-108` ("936 interactions, and 684 of them, 73 per cent of gene-level interactions tested, were not shared by all isoforms of the gene"); `preprint: true` tagged | exact |
| `:40` | 73.0 per cent | `CAT-005` | figure exact; preprint tag missing, above |
| `:68` | about 30 per cent, roughly 24 per cent | `VAR-350` | exact, both figures and the "several per gene" qualifier |
| `:69` | 10 to 20 per cent, four times as many tests | `VAR-257` | exact |

**Twenty-two data rows in all**, fourteen in the first table and eight in the
second, which is the number the brief gives. I cross-checked every row's bibkey
against the `preprint` and `text_access` fields of every record in every
`research/*.yml`: row `:40` is the only mismatch in either direction.

One omission worth a sentence, not a defect: the event-level phenotype in row
`:68` is those authors' own method, which `VAR-349`, `VAR-350` and `VAR-353` all
disclose in their notes and the row does not. In a table whose second half exists
to say how a figure should be read, that belongs in the row.

### `01-foundations.qmd` — the afternoon audit's wrong count is fixed, and I re-derived it

```
chapter says (:1955-1957): "The cohort paper supplies six of the twelve bounds,
  on its own or alongside another source, the genome-wide model one and the
  single-molecule imaging work one."
```

**Six is right.** The section holds twelve bold-led bounds between `:1948` and
`:2085`. `@lindeboom2016nmdrules` is cited in bounds 1, 2, 4, 7, 8 and 10 (bound
10 alongside `colombo2017nmdtargets` and `lloyd2020polysomefractionation`, which
is what "alongside another source" covers). Its other two appearances in the
section are the closing variance paragraph at `:2069-2076` and nothing else;
bound 12 at `:2062-2067` cites only `cortazar2025stopcodonscanning`. The
genome-wide model supplies bound 3 and the imaging work bound 11, one each.
"Most of them also come from overlapping author lists" is 8 of 12.

The same paragraph fixes two other afternoon findings: "each is a measurement" is
now "each carries its own scope" (bound 3 is a model applied in silico), and the
imaging paper "states that it analysed the previously sequenced cancer cohort of
the tumour-cohort paper" instead of "the paper that set the rule". The closing
section at `:2178` fixes the matching referent. All three good.

### `01-foundations.qmd` — the opening callout's figures now hold

```
chapter says (:6-11): "two hundred and eighty-eight claim records ... Two
  hundred and sixty-eight of them were then checked by a reviewer who had not
  written them ... The twenty added last carry author lists and shared names
  rather than results, and they have not had that second read."
```

`research/01-foundations.yml` holds exactly 288 claims, the highest id is
`FND-359`, and `FND-340` to `FND-359` is twenty records, all of them byline
records added today by `d2e9cb9`. 288 − 268 = 20. The stale 268 the afternoon
audit found is gone and the review clause is now scoped. Correct.

### `01-foundations.qmd` — the rest of the new ordinals, all checked

| site | prose | checks against | verdict |
|---|---|---|---|
| `:636-640` | "whole four-name author list ... Three of those four ... Shabalina first on both, Nikolay Spiridonov third on both, Eugene Koonin last on both" | `FND-357` | exact, including the completeness claim ("the full four-name author list") and the three full names, which come from the claim and not from memory |
| `:1200-1206` | "prints all four of its authors, and three of them stand on this paper's four-name byline ... Fairbrother first on both, Burge third here and last there, Sharp last here and third there. One name on each list is on neither the other" | `FND-345` | exact on all four positions |
| `:1337-1339` | "prints a reference entry for each of the other two, nine names on one and eight on the other" | `FND-351` | exact, and it is the afternoon audit's recommended replacement for the completeness claim it flagged |
| `:1646-1653` | "fifth and sixth of six ... eighth and ninth of ten ... not one of the six methods the benchmark evaluates ... names it once, as an option for working at the local splicing level" | `FND-342` | exact, and the referent resolves: "the tool this chapter cites above for the binomial model of junction counts" is `@vaquerogarcia2023majiq` at `:1422-1426`, cited there for exactly that |
| `:1940-1946` | "Lloyd ... first on the one and third of six on the other, French ... second on the one and first on the other, Brenner ... last and asterisked on both" | `FND-358` | exact, including "each read in its own document" |
| `:1630-1637` | "Salmon was in the most difficulty"; "also a simulation"; "percentile plots from simulated mouse hippocampus and liver samples" | `FND-239` | exact; `FND-239` names Salmon, so the name is not supplied from outside the records |

### DEFECT, mild — `01-foundations.qmd:1667-1669` the referent is half fixed

```
chapter says: "Those authors state that they obtained the abundances with
  Salmon, the quantifier this chapter cites for the generative model..."
```

Naming Salmon removes the ambiguity the afternoon audit flagged, and the
ordinals ("third and last of three here and fifth and last of five there") fit
`patro2017salmon` and `FND-350`. But the description kept with the name is the
wrong one: the chapter cites `@li2011rsem` for the generative model at
`:1553-1557` ("It fits a generative model of how reads would have been produced")
and `@patro2017salmon` for the length model at `:1559-1562`. So the sentence now
names the right paper and describes it as the other one. The afternoon audit's
own suggestion — "the quantifier this chapter cites for the length model" — still
applies. (The companion fix in the same sentence is good: "not independent of the
quantifier it ran" replaces the note wording "the quantifier it analyses".)

### DEFECT — `11-transcript-to-protein.qmd:2588-2593` "the same authors", and an ambiguous "induction result above"

```
chapter says: "The short-form line sank to 50 per cent viability and stopped
  growing [@kerry2024rps24hypoxia]. The next result comes from the same authors.
  Its abstract states in the first person that its own authors had already shown
  the long transcript to rise several-fold in low-oxygen monolayer and spheroid
  cultures, in a way that depends on autophagy [@longsplicevariant2026rps24l]. So
  the induction result above and this one are offered by the later source as one
  group's successive work."
```

**"The same authors" is the defect.** Three sentences of
`@kerry2024rps24hypoxia` immediately precede it, so that is the paper a reader
resolves it to, and the two recorded bylines share two names:
`kerry2024rps24hypoxia` has eight authors and `longsplicevariant2026rps24l`
five, with Goodbrand and Uniacke on both. No record compares those two bylines.
What `PRO-421` carries is the later paper's own first-person sentence, and its
claim deliberately stops at "one group's successive work" — the phrase the
chapter's next-but-one sentence uses correctly. `PRO-421`'s note says why in
terms: "the abstract names no paper for the prior result, so identifying it with
the hypoxia work ... is this project's reading and not the document's ... the
claim deliberately says one group's successive work rather than naming the other
paper." So the chapter has the licensed sentence and a stronger one beside it;
delete "The same authors" and nothing is lost.

**"the induction result above" is ambiguous, not wrong.** I first wrote that it
was wrong and I am withdrawing that. `PRO-421`'s note ties the first-person
statement to the hypoxia strand behind `PRO-048` to `PRO-051` and `PRO-281`,
noting that `PRO-281` "carries the same induction of the long form and no other
source in this chapter reports hypoxic induction of it". But the induction result
the chapter visibly presents is at `:2553-2557`, in the previous `###`
subsection, cited to `@brumwell2020rps12splicing` — the 1.4-to-2.1-fold rise in
monolayer and the at-least-fourfold rise in spheroids, which is what the 2026
abstract's wording matches. So "above" points at a paragraph attributed to a
third bibkey, while the record points at the hypoxia strand, and `PRO-421`'s note
says the identification with any particular paper is this project's reading
either way. Naming the result rather than gesturing at it resolves it.

### DEFECT, mild — `11-transcript-to-protein.qmd:2751-2757` "The three papers" and "the tissue-proportion analysis"

The byline facts are exact against `PRO-420` — the five-name breast byline, both
four-name reference entries, "Park, Nam and Chung stand on all three lists and
Tian on two". Two referents are not.

"The three papers" has no antecedent. The paragraph above it discusses two
("The two cell-line panels"), and the paragraph above that sets
`@park2025rps24breast` against `@brumwell2020rps12splicing`, which is a third
paper on the page and shares no author with either — so the most available
reading of "the three papers" makes the sentence false. `PRO-420`'s three are
`park2025rps24breast`, `park2024rps24` and `nam2025rps24kras`, and the middle one
is nowhere near this paragraph (`:2368-2371`, `:2502-2504`).

"the tissue-proportion analysis" is `PRO-420`'s "2024 analysis of splicing as a
progression marker", and the chapter never introduces that paper under either
description. Name the bibkeys or the years.

### DEFECT — `02-animals.qmd:189-192`, three of four figures about this project's own records do not reproduce

This landed after the body of this audit, in one of the ten commits of §0, and it
is the highest-risk number in the new prose, so I audited it in full.

```
chapter says (b250706, :189-192): "Of the thirty records behind this section,
  twenty sit on sources that share one last-author name string, and over the
  subsections about isoform bias it is nine of ten. Counted by source rather than
  by record it is seven of sixteen."
```

Taking "this section" as the `## Dscam1` section (`:29` to the next `##` at
`:263`) and "the records behind it" as every record in `research/02-animals.yml`
whose bibkey the section cites, I get:

| the chapter says | the repository gives |
|---|---|
| thirty records behind this section | **38** records, on 20 cited sources (40 if records in other `research/*.yml` files on the same bibkeys are counted) |
| twenty sit on sources that share one last-author name string | **21**, all of them on the seven sources whose `source.authors` ends "Jin, Y." |
| nine of ten over the isoform-bias subsections | **nine of ten** — correct, counting `:151-206` |
| seven of sixteen by source | **seven** of **20** |

So one of the four figures reproduces exactly, one reproduces on its first number
only, and two do not. The seven is right; the denominators are not.

There may be a counting rule under which thirty and sixteen come out — records
actually used at a citation site rather than all records on a cited bibkey, say,
or a narrower reading of "this section" — and that is the point: **the sentence
does not say what it is counting.** Every other figure in these chapters is
checkable by a reader against the bibliography or against a cited paper. This one
is a statement about an artefact the book does not publish, so nothing but the
sentence's own arithmetic stands behind it, and it does not hold. The
source-level statement the paragraph already makes — seven of the sources it
cites share one last-author name string, and nine of the ten records behind the
bias subsections sit on one of them — is checkable, correct, and makes the same
point.

Related, and the reason this sentence is worth its own entry: "Of the thirty
records behind this section" puts this project's record set into body prose.
Chapter callouts do that legitimately and the reader is told what a claim record
is. In the middle of an argument about one laboratory, it reads as a measurement,
and it is the one kind of measurement in this book that no reader can check.

### DEFECT, mild — `12-proteoforms-drugs.qmd:438` "is not stated in the record"

Also from the ten commits of §0.

```
chapter says: "...too low to explain a leukaemia uniformly surface-negative by
  flow cytometry [@asnani2019intron2]. Which sample that was is not stated in the
  record, and it cannot be the series above, which is three years later."
```

"the record" is this project's internal apparatus, and a reader has no referent
for it — the same defect class as "On the next line", which `b7ab0de` removed
from chapter 1 and chapter 9 hours earlier (§6). The honest book-voice form names
what was read: "Which sample that was is not stated in what was read for this
book". The second clause, dating the series, is good and should stay.

### `02-animals.qmd:763-790` — the PKM heading and counts

```
chapter says: "### Three experiments, two directions"
chapter says: "Deleting the tumour-associated isoform in mouse has now been done
  in two tissues, and the three results do not agree on a direction."
chapter says: "Removing the isoform in vivo gives no effect twice, from one
  group, and makes tumours worse once."
```

All three check. `SWI-025` (colon, null), `SWI-026` (pancreas, null) and
`SWI-027` (colon in a colitis model, incidence and size both increased) are three
experiments in two tissues, two directions, and the sign is now the one
`SWI-027`'s claim states. The afternoon commit's own description of the defect
("has the sign backwards") is accurate and the fix is complete. `SWI-027`'s note
adds that its model is inflammation-driven rather than oncogene-driven, which the
chapter does state at `:787-789`.

---

## 5. Chapter 13's Assay column, all twenty-two rows

`check_accounting.py` reads a row's figure and its source, and nothing reads this
column, so every cell in it is unverified by construction. `3295a5e` corrected
six of the seven new cells to say what the record says. Applying that same
standard to the fifteen older rows:

| row | assay cell | what the records say | verdict |
|---|---|---|---|
| `:27` | bulk short read, Barrett's progression | `CAN-001` names the tissue and the comparison; no read type | **asserts a platform no record states** |
| `:28` | bulk short read, TCGA | `CAN-004`, `CAN-005` name the cohort; no read type | same |
| `:29` | bulk short read, twelve TCGA types | `CAN-002`, `CAN-003` name the reanalysis; no read type | same |
| `:30` | single-cell long read, brain | claim says "Single-cell long-read profiling of mouse and human brain" | correct |
| `:31` | single-cell long read, cross-tissue | claim says "cross-tissue single-cell long-read atlas" | correct |
| `:32` | single-cell long read, CD8 T cells | claim says "single-cell long-read atlas of human CD8 T cells" | correct |
| `:33` | 3'-end single cell, 474 cell types | `SCS-025` gives 474; `SCS-202`'s note says "The 474 cell types in SCS-025 is the paper's overall analysis scope, not the cohort behind this figure" | see below |
| `:34` | nanopore long read, 67 B cell lines | claim says nanopore, 67 immortalised B cell lines | correct |
| `:35` | short read, Framingham whole blood | `VAR-381` says short reads aligned by STAR, 2,622 Framingham participants | correct |
| `:62`, `:63` | bulk short read, primary tissues | `FND-033`, `FND-034`, `ANM-033` say primary tissues; no read type | **asserts a platform no record states** |
| `:64` | EST-era comparison | `ANM-009` says "a human-mouse exon comparison", abstract-only; the word EST appears nowhere in it | **asserts a method no record states** |
| `:65` | SBayesRC on blood | `VAR-014`: "Partitioning SNP heritability in blood by QTL class with SBayesRC" | correct |
| `:66` | one mouse cell line | `PRO-020`: "Measured genome-wide in one mouse cell line" | correct |
| `:67` | phase 1 dose expansion | `CAN-035`: "in the phase 1 dose-expansion cohorts of NCT02841540" | correct |

So six older cells (`:27`, `:28`, `:29`, `:62`, `:63`, `:64`) assert a platform or
a method that no record behind the row carries. TCGA and the 2013 body-map
tissues being short-read, and a 2005 human-mouse exon comparison being EST-based,
are all probably true and well known, which is exactly why they read as safe; the
commit message for `3295a5e` names that habit ("I wrote the Assay column ... out
of my head") and the rule it set should reach these six too. Each is cheap to
fix: either drop the asserted platform or anchor it, and `VAR-381` shows what
anchoring looks like.

On `:33`: the row's figure is the one-tenth, which `SCS-025` reports on the same
line as the 474, so the cell is not in conflict with its own record. But
`SCS-202` was written to stop the 474 being used as a cohort, and this cell uses
it as one. The safe cell is "3'-end single cell, cross-cell-type atlas".

One comparability point about the new paragraph under the second table
(`:71-76`): it qualifies the 85 per cent major-transcript share with the ENCODE4
73.0 per cent. The major-transcript source carries its own switching figure —
`ANM-033` records "about 35 per cent of genes switching which transcript
dominates between tissues" from the same paper — so the chapter sets a 73.0 per
cent measured across one long-read panel beside an 85 per cent measured across
primary tissues while the nearer and directly comparable figure sits in a record
it already cites. `SCHEMA.md`'s rule about putting counts from different projects
side by side applies: say whose panel each is.

---

## 6. Still-open items from the afternoon audit

Both of the two named items stood at `b980c4b` and **both were fixed under this
pass**, by `b7ab0de`, along with a third instance I had found in chapter 9 and a
fourth afternoon item:

- **`01-foundations.qmd:760` "On the next line the same document proposes a
  universal pipeline of its own"** — the corpus's own line numbering surfacing in
  book prose, where to a reader it reads as the next line of the chapter. **Fixed
  since**: `b7ab0de` makes it "The same document then proposes", which is the
  afternoon audit's own suggested wording.
- **`01-foundations.qmd:1150` "the cassette exons of the same two papers"** —
  no antecedent; the paragraph had introduced "the earlier splicing code" and
  "that code's extended set", which reads as two feature sets of one paper.
  **Fixed since**: it now reads "the cassette exons of the earlier code and its
  extended feature set", which names both and matches `FND-346`.
- **`09-catalogs.qmd:894` "The next line of the paper gives the same percentage a
  narrower scope"** — the second instance of the first device, which I found in
  this pass and reported upward. **Fixed since**, by the same commit: "The same
  paper then gives that percentage a narrower scope".
- **`01-foundations.qmd:567`, the `@sec-ends` heading** — an afternoon item
  (`FND-301`), where "Most isoform differences sit at the transcript ends" stood
  over a section concluding that the question has no answer independent of a
  counting rule. **Fixed since**: "Most alternative nucleotides sit at the
  transcript ends", which is the quantity the section's own records measure. Note
  for whoever tracks cross-references: other chapters point at `@sec-ends`, the
  anchor is unchanged, and the pointers should be re-read against the new
  heading.

Two further afternoon items that today's commits reached around but not, **both
still standing at `b250706`**:

- **`FND-278`'s catalogue caveat is still only in a note.** The claim was amended
  today (`cd688cf`) to drop the word "independent", and `:2078` correctly reads
  "One readout avoids inhibiting decay at all, and it agrees with the junction
  rule". But `FND-278`'s note still holds the fact that the transcriptome those
  transcripts were quantified against was assembled from the decay-inhibited data
  behind `FND-025`. The afternoon audit called that a promotable kind-1 fact and
  the one remaining piece of the chain. No record was written for it today —
  today's twenty stop at `FND-359`, all byline records — so the sentence at
  `:2078` still tells a reader that nothing in the measurement was
  decay-inhibited.
- **The disclosure at `:1940-1946` is still about 135 lines upstream of the
  readout it bears on** (`:2078`, and the ribosome-load readout inside bound 10
  at `:2041-2048`). A reader arriving at either is told nothing. `FND-358`
  licenses a clause at the site.

---

## 7. The front-matter definitions against the usage

`index.qmd:62-79` defines three terms. Two of the three do not match the way the
chapters use them, and in one case the definition contradicts its own next
sentence.

### DEFECT — "this book's corpus" is defined as the wrong set

```
index says: "**This book's corpus** is the set of documents the writing was done
  from. Some are full texts and some are only abstracts, and a chapter says which
  whenever the difference bounds what can be concluded. An absence stated about
  the corpus is a statement about what was searched, not about the literature."
```

The first sentence and the last sentence describe different sets. "The set of
documents the writing was done from" is the set of sources actually used; "what
was searched" is the collection they were drawn out of. Every absence statement
in the book needs the second reading, and under the first it becomes vacuous:

- `02-animals.qmd:194`, "A search of this book's corpus for independent tests
  found one primary study from another group" — a search of a set of documents
  already written from is not a search.
- `03-plants-fungi-other.qmd:749`, "No study in this book's corpus supplies one
  of those isoforms on its own"; `:455`, "the one candidate" found in it.
- `10-variants-qtl.qmd:2112`, "...is held in this book's corpus. What the corpus
  holds is the all-variant-type concordance above".
- `99-glossary.qmd:12`, "the corpus this book was built from".

And two chapters put documents they *did* write from **outside** the corpus:
`12-proteoforms-drugs.qmd:15` and `06-cancer.qmd:10` both say sources "reached
this book as PDFs rather than through the corpus". Under the index's definition
those PDFs are in the corpus by construction, since the writing was done from
them. So the definition contradicts two chapters' callouts and the usage of four
more.

The set the book means is the searchable document collection — papers,
abstracts, FDA documents, trial records, protein entries and the uploaded PDFs —
and that is what the definition should say, with the second sentence then doing
real work: a statement about the corpus says what was searched and what was
found, and a document read as an abstract bounds what can be concluded from it.
This is the term the book's negative statements rest on, so a definition that
shrinks it is worse than the status quo the afternoon audit complained about.

### LOW — "this project's metadata" carries one clause that misdescribes the common case

```
index says: "**This project's metadata** is the author, journal and year
  information held for each source, filled in from Crossref where the document
  itself does not carry it."
```

**I checked the field before writing this, and withdrew a stronger finding.**
Every source behind today's metadata disclosures carries
`metadata_source: crossref`: `grabherr2011trinity` and `yu2026lraa` in
`research/05-long-reads.yml`, `wang2012dscamlcr`,
`dong2022dscambalancer`, `dong2026dscamrnastructures`, `lau2017pkm2colon` and
`hillis2018pkm2pdac` in `research/02-animals.yml`, `korchak2024isprm` in
`research/12-proteoforms-drugs.yml` and `miller2022longreadproteogenomics` in
`research/11-transcript-to-protein.yml`. So "filled in from Crossref" is accurate
and the definition's first clause, "held for each source", covers every source.
(`research/05-long-reads.yml`'s own metadata note, which says `metadata_source`
is left unset in that file, is stale — the file has since been through
`resolve_metadata.py`.)

What is left is the conditional: **"where the document itself does not carry
it"**. Eight of those nine sources are PMC full texts that do print a byline, and
they were Crossref-resolved anyway, because that is the pipeline. So a reader who
takes the clause at face value will infer that the papers behind
`12-proteoforms-drugs.qmd:154-158`, `02-animals.qmd:92-94` and
`02-animals.qmd:775-777` carry no author information, when the real situation is
that they carry a byline nobody opened — which is the distinction those sentences
exist to draw. Dropping six words ("where the document itself does not carry it")
makes the definition true of the project as it works, and the following sentence
then carries the whole weight: what matters is not where the list came from but
whether an author line was read.

The abstract-only case is still worth a clause of its own, because it is the
weaker one and chapter 1 relies on it: `:1152-1154`, "a match of name strings in
this project's metadata. The corpus holds that work as an abstract with no byline
of its own", with `FND-355` and `FND-359` saying "Crossref-filled metadata" in
terms.

The second half of the definition — "Where a comparison of two papers' author
lists rests on that rather than on an author line read in a document, the text
says so" — is a promise the book now breaks in one place
(`05-long-reads.qmd:509`, §2) and keeps in four, and bends in one
(`02-animals.qmd:775`, which says "byline" of a metadata list, §1).

### OK — "asterisked"

```
index says: "**Asterisked** describes an author carrying a mark on the paper's
  own byline. The book reports that the mark is there and does not say what the
  paper means by it."
```

Three uses, all consistent: `01-foundations.qmd:427` and `:1943`, and
`10-variants-qtl.qmd:772` ("one of the four that byline marks with an
asterisk"). None says what the mark means. This definition matches the usage and
closes the afternoon audit's third comprehension point.

---

## 8. Confirmed fixed, from the afternoon audit and from today's own review passes

Worth recording so nobody re-reports them. Fourteen are the afternoon chapter 1
audit's own findings — the first eleven below plus the three in §6 — and six come
from today's chapter 2, 5 and 12 review passes: the bound count (seven → six, §4);
"each is a measurement" → "each carries its own scope"; the "paper that set the
rule" referent, in both places; "the quantifier it analyses" → "the quantifier it
ran"; "prints both of the other papers' author lists" → "nine names on one and
eight on the other"; "The three are not three independent definitions" → "Two of
the three pairs share names" (with the residue in §1); "The map and the method
behind it are one group's" → "The map did not test an outside method"; the stale
268 in chapter 1's callout; `FND-278`'s claim losing the word "independent";
"The sharper experiment" → "The sharper test ... also a simulation"; the three
unused records `FND-342`, `FND-345` and `FND-357` are now all cited, each from
its claim rather than from `HANDBACK`'s paraphrase of it; chapter 2's PKM sign;
chapter 2's "Two genome-level experiments" → one study reporting twice; chapter
5's parsimony tie no longer presented as a flat likelihood optimum, with
`LR-091`'s rank condition as a separate result; chapter 5's ten-base-pair
tolerance now stated as `LR-144` defines it; chapter 12's AR-V7 design judgement
withdrawn; chapter 12's "About one per cent of genes" now carrying `DRG-058`'s
denominator.

Two notes that the new prose does not carry and should, both kind-1 and both
load-bearing:

- `DRG-116`'s note on the CD20 morpholino: "A control oligomer with the reversed
  sequence raised V4 and CD20 protein non-specifically, so the authors normalised
  to it; **the writing pass should not state the morpholino effect without that
  qualifier**." `12-proteoforms-drugs.qmd:470-474` was rewritten today — the
  direction "away from V1 and V2 and toward V3 and V4" is now exactly
  `DRG-116`'s claim — and the qualifier is still absent.
- `LR-066`'s note on the 1,477 bp direct-RNA figure added at
  `05-long-reads.qmd:291-293`: it "rests on a single Kit 14 dataset, which the
  authors flag as a limitation of their own evaluation ... so it is the weakest
  of the four". The chapter states it beside three figures that do not carry that
  caveat.

---

## 9. Method and constraints

- Every chapter line cited above was opened with `grep -n`, first on the working
  file at `b980c4b` and then, for every chapter 1, 2, 9 and 12 finding, on
  `git show b250706:<path>` after the ten commits of §0 landed. Chapter 2 was
  dirty in the working tree at the end of the pass, so its re-checks were made
  against the committed text at `b250706` and not against the file on disk.
  The twelve bounds and the six `@lindeboom2016nmdrules`
  appearances, the five bounds and their three map-and-method sources, the 288
  claims and the twenty new ids, the twenty-two chapter 13 rows, the Dscam1
  section's record and source counts, and every byline
  length and shared-name count were derived from the files in this pass, not
  carried from a note, from `HANDBACK` or from the afternoon audit.
- Two verdicts in an earlier draft of this report were withdrawn after checking
  the thing they asserted: the claim that chapter 11's "induction result above"
  points at the wrong paper (`PRO-421`'s note makes it ambiguous rather than
  wrong, §4), and the claim that this project's author metadata is not generally
  Crossref-resolved (`metadata_source` says it is, §7). Both withdrawals are
  recorded where the findings sit rather than deleted.
- Each added sentence was tested against the cited record's **claim** text.
  Notes were read to find intended scope and `WHAT THIS LICENSES` clauses were
  read as limits, never as licence; where a fact is supported only by a note or
  only by a `source.authors` field, this report says which.
- Shared-name counts were made by comparing `source.authors` fields name by
  name; where a chapter declares a position as read on a document's byline line,
  the claim that anchors that line is named.
- No source-paper text is quoted. Author names and byline positions are stated
  as facts from `source.authors` and from claim sentences, not quoted from any
  reference entry or `evidence.quote`.
- No paperclip source was opened: this audit is prose against records.
