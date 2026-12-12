# Audit — the evidence-disclosure prose added to chapter 1 on 2026-12-12

Reviewer pass over the prose added or changed by `fde80b5`, `7840755`, `2be5932`,
`7756f7a`, `f958909` and `e37dacf` in `chapters/01-foundations.qmd`, against
`research/01-foundations.yml` (`FND-340` to `FND-359` and the records the
surrounding prose cites), `research/SCHEMA.md`, and the open findings in
`research/reviews/ch01/prose/HANDBACK.md`.

Audited against `chapters/01-foundations.qmd` as last touched by `e37dacf`.
Every `:NNN` reference below that is introduced as a chapter line was opened at
that revision; other agents were committing to other chapters during this pass,
so re-check them if chapter 1 has moved since. Line numbers quoted **from**
HANDBACK are that review's own and are marked as such — they predate four
chapter-1 commits and no longer resolve.

Nothing was edited; nothing was staged or committed.

A note on the moving target: `e37dacf` landed while this audit was running. It
is itself a correction of `2be5932`, written an hour earlier, and it fixes two of
the four defect shapes the brief asked me to look for — the "three of them"
miscount and the "one group" overstatement about a paper sharing one name of
eight. Both are reported below as fixed. `e37dacf`'s replacement text is itself
unreviewed prose, and it carries the one wrong count in this pass.

Summary: **one wrong count, one wrong referent, one ambiguous back-reference,
four overstatements of different weight, two phrases taken from record notes
rather than claims, one stale figure in the chapter's own opening callout, and
three of today's twenty new chapter-1 records with no prose yet** — each of those
three being the record written to license a HANDBACK finding that is still open.

---

## 1. Wrong counts and ordinals

Every ordinal and count in the added prose was checked against the cited
record's **claim** text and, independently, against the record's `source.authors`
field. One is wrong.

### DEFECT — `:1926-1928` the cohort paper supplies six of the twelve bounds, not seven

```
chapter says: "The cohort paper supplies seven of the twelve bounds, on its own
  or alongside another source, the genome-wide model one and the single-molecule
  imaging work one."
```

The section holds exactly twelve bold-led bounds. `@lindeboom2016nmdrules` is
cited in six of them — bounds 1, 2, 4, 7, 8 and 10, whose citations close at
`:1942`, `:1948`, `:1970`, `:1994`, `:2001` and `:2013`. Its seventh appearance
in the section is the closing variance paragraph at `:2041-2048` ("Put together,
the rules account for most but not all of what varies"), which is not one of the
twelve bounds and is not introduced as one. The other two counts in the sentence
hold: the genome-wide model supplies bound 3 only (`:1951-1961`) and the imaging
work bound 11 only (`:2026-2032`).

I ran the same per-bound count on `git show fde80b5~1:chapters/01-foundations.qmd`,
before any of today's commits: twelve bounds, the same six, the same single
non-bound paragraph. So seven was never right at any revision today.

One rebuttal to pre-empt: bound 7's lead reads "Long exons and distance to the
normal stop are separate bounds", which invites counting it twice. Counting it
twice makes thirteen bounds, not twelve, and the section is titled "Twelve
bounds". It is one.

HANDBACK's `:1856-1859` entry also says seven ("seven of the twelve bounds plus
the closing variance paragraph are that one paper"), so the number is inherited
rather than invented — but it is wrong there too, and this is the place to say
so, because the next writer will reach for HANDBACK.

Fix: "six of the twelve bounds, and the variance paragraph that closes the
section". Nothing new is needed — the count is of the chapter's own paragraphs.

### Verified correct

| site | prose | checks against |
|---|---|---|
| `:460-462` | Irimia "seventeenth of its twenty-two names" | FND-355 claim; `parada2026microexoncode` has 22 names, Irimia 17th |
| `:465` | "its nine-name byline" (2021 pipeline paper) | FND-359 claim; `parada2021microexonator` has 9 |
| `:464-465` | "prints six of that earlier paper's names ... none of the six stands on" | FND-359 claim |
| `:425-426` | asterisked author "stands last on the earlier paper's eleven names" | FND-344 claim (Ritchie eleventh and last of eleven; asterisked on the two-name preprint byline) |
| `:1009` | "the map's thirty-nine-name byline" | FND-356 claim; `vannostrand2020rbpmap` has 39 |
| `:1008-1009` | "all five of its authors, every one of whom stands on" | FND-356 claim; `yee2019rbpmaps` has 5, all 5 present on the 39 |
| `:1140` | Frey "fourth and last of four" | FND-346 claim; `leung2014deepsplicingcode` has 4 |
| `:1319-1320` | "Its own last-listed author stands eighth of the nine on the slow-mutant entry" | FND-351 claim; Bentley is 10th and last of 10 on `fong2014optimalrate`, 8th of the nine printed for `delamata2003altsplicing` (which has 9 authors) |
| `:1320-1321` | "the slow-mutant and exon-skipping entries have two names in common" | FND-351 claim (de la Mata, Kornblihtt) |
| `:1321-1323` | "no name on the exon-skipping entry stands on the fast-and-slow byline" | FND-351 claim; `dujardin2014exonskipping` has 8, disjoint from the 10 |
| `:1586-1587` | the competitor "shares no name with it" | FND-340 claim |
| `:1588-1590` | "two of that quantifier's five authors stand fourth and fifth on this byline" | FND-341 claim; `zhu2019swish` has 5, Patro 4th, Love 5th |
| `:1640-1641` | Kingsford "third and last of three here and fifth and last of five there" | FND-350 claim; `zheng2022nonidentifiability` 3, `patro2017salmon` 5 |
| `:1912-1914` | Lloyd "first on the one and third of six on the other", French "second ... first", Brenner "last and asterisked on both" | FND-358 claim; `lloyd2020polysomefractionation` 3, `french2020asnmdsurvey` 6 |
| `:1929-1930` | "the cohort paper's three authors ... all three stand on its own four-name byline" | FND-353 claim; `lindeboom2016nmdrules` 3, `lindeboom2019nmdetective` 4, all 3 present |
| `:1932-1933` | "One name of its eight ... and two stand on the model" | FND-352 claim; `hoek2019singlemolecule` 8 |

The brief named a "ninth and last of nine" ordinal to check. No such phrase
exists in the chapter at this revision. It is in FND-354's claim (Hemberg's
position on the 2021 pipeline paper) and was not carried into prose; the chapter
says only "with Martin Hemberg standing on both" (`:459-460`), which is correct
and weaker.

---

## 2. Referents, back-references and overstated relations

### DEFECT — `:1933-1935` "the paper that set the rule" is the wrong referent

```
chapter says: "and it states that it analysed the previously sequenced cancer
  cohort of the paper that set the rule"
```

FND-352's claim calls it "the tumour-cohort rules paper". The chapter itself
contradicts "set the rule" at `:1744-1745`: "The rule was established with
reporter constructs, not by survey [@lindeboom2016nmdrules]" — that is, the
chapter cites this very paper for the statement that the rule was established by
somebody else's reporters. So the sentence makes the cohort paper the rule's
author on a page the chapter elsewhere denies it. The sentence two lines above
already calls it "the cohort paper"; use that.

The same conflation sits in the closing section at `:2149-2150`: "The positional
rule for premature stop codons is reported by its own authors as covering a
small part of a gene's sequence." That sentence is outside today's diff, but it
reads as the rule's own authors, and the bound it refers back to is bound 2 at
`:1944-1949`, which is the cohort paper. The two sites should be fixed together.

(`e37dacf` fixed the actor at this site — FND-352 says the imaging paper analysed
the cohort, not that the cohort paper sequenced it — and introduced this
referent in the same edit.)

### AMBIGUITY — `:1638-1639` "the quantifier this chapter cites for the generative model"

```
chapter says: "Those authors state that they obtained the abundances with the
  quantifier this chapter cites for the generative model, and the two bylines
  end on the same name: Carl Kingsford stands third and last of three here and
  fifth and last of five there."
```

The phrase is ambiguous between two papers the chapter cites four lines apart.
`:1534-1538` — "It fits a generative model of how reads would have been produced
from a set of transcripts" — cites `@li2011rsem`, a two-name byline on which no
Kingsford stands. `:1540-1543` — "The model says that, absent bias, the chance of
drawing a fragment from a transcript is proportional to..." — cites
`@patro2017salmon`, which is the quantifier FND-350 names and the only one the
ordinals fit. A reader who resolves the phrase to the nearer earlier citation
gets the wrong paper and cannot check the count. Name the paper, or re-point:
"the quantifier this chapter cites for the length model [@patro2017salmon]".

### NOTE WORDING — `:1637-1638` "the quantifier it analyses"

```
chapter says: "The analysis is also not independent of the quantifier it
  analyses."
```

FND-350's claim says that the paper "states that it obtained those abundances
with the quantifier whose own paper this chapter cites for the generative
model". It does not say the paper analyses that quantifier, and on the chapter's
own account (`:1626-1641`) what is analysed is the identifiability of abundances,
not a tool. "the quantifier it analyses" is the wording of FND-241's note, which
HANDBACK quotes. The claim's own relation — the tool being analysed with is the
tool being analysed against — is the honest and shorter one: "not independent of
the quantifier that produced its abundances".

### NOTE WORDING, judgement behind a citation — `:1930-1931`

```
chapter says: "all three stand on its own four-name byline, so that bound is the
  same group revisiting its own data [@lindeboom2019nmdetective]."
```

Two separate points, and I am **withdrawing** the stronger one I first wrote
here. The substance is licensed: FND-274's claim says "a decision-tree model
trained on tumour decay efficiencies measured without any decay inhibition", and
FND-352's claim says "The later paper that trains a model on those same tumour
efficiencies", which ties the training data to the cohort. So the chapter's "not
an independent test of the cohort they were trained on" at `:1959-1960` is
sound, and so is "revisiting its own data" as a reading of it.

What remains is placement. "the same group revisiting its own data" is the
wording of FND-274's note, as HANDBACK quotes it, and it is a kind-3 judgement —
this project's own, not either document's. SCHEMA.md's rule is that the chapter
states such a judgement in the book's own voice or does not write it, and names
"smuggling it in behind a citation" as the defect. Here it sits inside the
sentence that carries the citation. Splitting the citation off the judgement
costs one sentence and is the same move `f958909` made correctly at `:2050`.

### OVERSTATEMENT — `:1006` "one group's" for five of thirty-nine

```
chapter says: "The map and the method behind it are one group's."
```

This is the shape `e37dacf` just corrected one section away: a subset relation
between bylines given as a statement about who did the work. It is much stronger
here than in the imaging case — the method paper's *entire* five-name list sits
inside the map's thirty-nine — and the sentence is in the book's voice, so I rate
it low severity rather than a defect. But FND-356's claim stops at the printed
names, and the note attached to every record in this series says that "reading
one name string as one person, and a repeated name as one laboratory, is this
project's inference and not either document's statement". A 39-author consortium
paper is not well described as one group's work. FND-356's own licensing clause
gives the publishable form: the two papers behind those bounds share the smaller
one's entire author list, and the larger built its maps with the smaller's
method.

### OVERSTATEMENT, same shape — `:1911` "come from the same group"

```
chapter says: "Those two readouts come from the same group."
```

I first passed this as licensed and that was inconsistent of me: it is the same
device as `:1006`, so it gets the same test. It survives the test better than
`:1006` does — FND-358's claim puts all three names of one byline on the other,
which is total overlap in both directions, and the paragraph then shows its work
name by name. Noted for uniformity rather than as a defect: if `:1006` is
reworded, this one can stay.

### OVERSTATEMENT — `:457` the lead sentence asserts of three what holds of two pairs

```
chapter says: "The three are not three independent definitions."
```

FND-359 licenses "exactly one pair has no name in common as far as the documents
print the lists", and the paragraph does reach that at `:462-467`. But the lead
sentence states the general case three sentences before the exception arrives,
and a reader who stops at the paragraph's first line takes away the wrong thing.
"Two of the three pairs are not independent choices" would be both accurate and
no longer. The paragraph is careful where it matters most: it does not call the
papers one laboratory, and it keeps FND-355's and FND-359's distinction between
a printed name and a metadata name string.

### OVERSTATEMENT — `:1317-1318` "prints both of the other papers' author lists"

```
chapter says: "The fast-and-slow paper prints both of the other papers' author
  lists in its own reference entries."
```

This asserts completeness. FND-351's claim says the entries "give nine names"
and "print eight names"; it is the record's note, not its claim, that confirms
nine and eight are the full lists. They do match the two papers' author counts
in the file (9 and 8), so the statement is true — but it is licensed by a note
plus arithmetic the prose does not show. "prints nine names of the one and eight
of the other" says the same thing from the claim alone, and it also makes the
following sentence's "eighth of the nine" land.

### Checked and clean

- `:1584-1590` (swish, "That benchmark is the proposing method's own") — FND-340.
  FND-341's note warns that it does **not** license calling the quantifier's
  benchmark and this one one group's work; the prose does not.
- `:486-493` (microexon aligner benchmark) — FND-343, exactly.
- `:747-752` (polyaseqtrap) — FND-348, exactly.
- `:1437-1441` (DEXSeq) — FND-349, exactly.
- `:1672-1675` (SUPPA2 "puts its own first") — FND-347, exactly.
- `:1136-1144` (the deep network on its predecessor) — FND-346 for the substance,
  including the metadata-match distinction and the refusal to say "one
  laboratory". One wording problem, in §4 below.
- `:419-426` (the retention metric) — FND-344. The ordinal and the first-person
  attribution both hold.
- `:1315-1317` "What the three results establish together is that the direction
  of the change is not predictable from rate alone" replaces the uncited "An
  optimal rate explains that pattern; a monotonic one does not". HANDBACK's
  `:1280-1281` entry (its numbering) asked for exactly this sentence; it is the
  chapter's own voice and weaker than what it replaces. Good.
- The three-way relation at `:1317-1323` maps correctly onto FND-351's licensing
  clause once the chapter's own presentation order is used (slow-mutant first,
  exon-skipping second, fast-and-slow third). No transitive independence claim is
  made anywhere in the added prose.

### A record-level gap behind three of these sentences

FND-344, FND-350 and FND-358 each state positions on **two** bylines while their
`evidence` blocks anchor lines in **one** document. In each case the note records
that both sides were read whole and names the other document's line, so the work
was done; but a reader who audits the record rather than the note reaches one
document, and FND-358's claim says in terms "each read in its own document". The
prose is fine. The records would be better with the second `lines` entry, or with
the second-document read split into a companion record.

### FND-278's own claim still carries the word that was withdrawn

Outside the diff but directly in its path: FND-278's claim opens "An independent
readout that avoids inhibiting decay at all agrees with the junction rule".
`f958909` correctly withdrew "independent" from `:2050`. Unless the claim is
amended, the next writer working from the digest will put it back. FND-358's
note is explicit that it "does not license the word independent".

---

## 3. Scope

`:421-423` — the retention-metric sentence was rewritten and lost "of the same
cell line":

```
before: "agreed better with retention computed from long reads of the same cell
  line. On their account it was also more consistent between technical replicates"
after:  "agreed better with retention computed from long reads, and on their
  account was also more consistent between technical replicates"
```

This is a **fix, half done**, not a regression. HANDBACK's `:419-423` entry (its
numbering) reports FND-190's note as saying that both "the same cell line" and
"technical replicates of it" sit on a line other than the cited L11, so both need
the anchor extended before the chapter states either. The cell line is now gone;
the technical replicates are still stated. Either extend FND-190's anchor, or
drop the replicate clause too.

`:2050-2051` — `f958909` rewrapped "One readout avoids inhibiting decay at all,
and it agrees with the junction rule. Human transcripts were sorted by how many
ribosomes they carried." FND-278's claim names HEK293. The system is still
absent from a sentence today's commit edited. (HANDBACK lists this under its
severity-4 cell-line pattern.)

---

## 4. Reader comprehension

```
chapter says (:1141-1144): "That the earlier code's byline also ends on Frey is a
  match of name strings in this project's metadata. The corpus holds that work as
  an abstract with no byline of its own, so one side of the comparison was never
  read in a document."
```

**"this project's metadata" is used once and defined nowhere.** A grep of
`index.qmd`, `contributing.qmd` and every chapter for `metadata|crossref` returns
this line, one line of chapter 11 that uses the same device ("in metadata, read
in no document", `chapters/11-transcript-to-protein.qmd:1932`), and two
unrelated uses in chapter 9. So two chapters now lean on a distinction between a
name read in a document and a name present only in metadata, and the book never
tells the reader that its records carry metadata at all, where it comes from, or
why one is weaker evidence than the other. FND-346's claim says "this project's
Crossref-filled metadata"; the prose dropped the one word that would have told
the reader what it is.

**"The corpus" is near-undefined.** It appears at `index.qmd:69` ("no source
found in this book's corpus"), at chapter 1 `:12` ("abstract-only in this
project's corpus"), and at `:1142`. `index.qmd` does precede chapter 1 in the
reading order set in `_quarto.yml`, so the term is not unheralded — but neither
site says what the corpus is, and chapter 1's is inside a
`::: {.callout-note collapse="true"}` block (`:3-14`) that is closed by default.

Where this belongs: the front matter, not chapter 1's callout, since chapter 11
needs it too. One or two sentences would cover both terms and would license the
distinction the new prose leans on four times (`:462-467`, `:1141-1144`, and
implicitly at `:1917` and `:1930`) — something to the effect that each record
holds a source's byline as the document prints it, that where a work is held only
as an abstract the author list comes from Crossref rather than from the document,
and that the book says which of the two it has. Then `:1141` can read "a match of
name strings in the Crossref metadata behind this book's records".

Three smaller points in the same class:

- **`:1138-1139` "the cassette exons of the same two papers" has no antecedent.**
  The paragraph has introduced one paper ("the earlier splicing code") and "that
  code's extended set", which reads as a second feature set of the same paper.
  FND-346's claim does mean two papers. Name the second, or write "of those two
  papers' exon sets" after making the second one visible.
- **`:750-751` "On the next line the same document proposes"** — "the next line"
  is this project's line numbering of a source document. It means nothing to a
  reader and sounds like the next line of the chapter. "The same document then
  proposes" loses nothing.
- **`:425` and `:1914` use "asterisked"** of a byline name, in both cases doing
  real work in the sentence, and the reader is never told what the asterisk
  marks. No claim in the file states what it marks either, so the chapter cannot
  simply assert "corresponding author" — either the fact is read and recorded, or
  the sentence stops at the name's position.

## 4b. The opening callout is now stale

Outside today's diff, but it is a statement about this chapter's evidence and
today's commits changed the thing it counts:

```
chapter says (:6-8): "This chapter is written from two hundred and sixty-eight
  claim records, each read against the lines of its source and then checked by a
  reviewer who had not written it."
```

`research/01-foundations.yml` now holds **288** claims. HANDBACK verified 268 as
exact at its revision; today's twenty byline records took it to 288. The second
half of the sentence does not hold for those twenty either: they were written
today and this pass reviewed the prose written from them, not the records
themselves. Either update the number and qualify the review clause, or have the
twenty records reviewed.

---

## 5. HANDBACK independence findings — what today's commits did and did not reach

Site labels in this section are **HANDBACK's own line numbers**, which predate
four chapter-1 commits. Current line numbers are given separately where I quote
the chapter.

**Addressed in substance:** `:1533-1540` FND-251 (now FND-340/341); `:470-476`
FND-199 (FND-343); `:419-423` FND-190, independence half (FND-344); `:1087-1107`
FND-154/155/156 (FND-346); `:1614-1618` FND-258 (FND-347); `:725-733` FND-337
(FND-348); `:1392-1397` FND-226 (FND-349); `:1578-1595` FND-241/242 (FND-350);
`:1255-1281` FND-131/132/133 (FND-351); `:1875-1884` FND-274 and `:1949-1955`
FND-262 (FND-352/353); `:447-492` FND-195/197/200/201 (FND-354/355/359).

"In substance" is the right qualifier: five of those sites carry a wording
problem reported in §1 or §2 above — the bound count at `:1926-1928`, the
referent at `:1933-1935`, the note wording at `:1637-1638` and `:1930-1931`, the
lead sentence at `:457`, and the completeness claim at `:1317-1318`. None of
them is the omission HANDBACK reported; all are in the new prose that fixed it.

The closing commitment at `:2158-2162` is now substantially earned: the body says
"shares no name with it" at `:1586` and "no printed name is shared" at `:466`,
which is the sentence form that commitment promises and that HANDBACK found
nowhere in the chapter.

### NOT addressed — HANDBACK `:1568-1574` and `:1560-1566` (FND-239, FND-240)

The chapter still reads "That same benchmark disagrees with the method papers"
(now `:1618`) with no disclosure, and still calls the dominant-form deletion "The
sharper experiment" (now `:1610`) where FND-239's claim says simulation.

**FND-342 was written today for this site and is unused.** Important for whoever
fixes it: FND-342's note says in terms that it does **not** license HANDBACK's
wording, "the benchmark is not independent of the tools in it". From FND-342's
claim, what is available is narrower and partly runs the other way:

- the benchmark's byline ends on Nicholas F. Lahens and Gregory R. Grant, fifth
  and sixth of six with Grant last, and the same two names stand eighth and ninth
  of ten on the byline of the heterogeneous-dataset splicing analysis paper —
  which is `@vaquerogarcia2023majiq`, cited at `:1407` and `:1420`, whose
  `source.authors` field has ten names with Lahens eighth and Grant ninth,
  matching the claim;
- the benchmark evaluates six isoform quantification methods plus a naive
  read-proportioning scheme, and that tool is not among them — it is named once,
  as an option for working at the local splicing level instead;
- no name on the benchmark's byline stands on the byline of the quantifier it
  reports in the most difficulty.

The "experiment"/simulation half needs no new record — FND-239's claim already
says simulation.

### NOT addressed — HANDBACK `:574-578` and `:603-614` (FND-022, FND-303)

Now `:620` still reads "A different decomposition, on mammalian transcripts
sorted by domain", presenting the 2010 domain decomposition as a separate
analysis from the 2014 ends result at `:591-595`.

**FND-357 was written today for this site and is unused.** From its claim: the
2014 paper prints the 2010 paper's full four-name author list in its own
reference list, and three of those four stand on its own four-name byline —
Shabalina first on both, Spiridonov N. A. third on both, Koonin fourth and last
on both — the earlier list carrying a second Spiridonov with the initials
reversed who is not on the later byline.

Related and now fine: HANDBACK's `:616-618` "three published attempts" is gone;
`:633-635` reads "The attempts above assign the weight differently, and not every
one of them states the rule it used."

### PARTIALLY addressed — HANDBACK `:986-994` and `:1002-1022` (FND-147 to FND-151)

The new paragraph at `:1006-1011` states the overlap, but it is attached to the
map result and sits **above** the `### Five bounds on the positional rule` heading
at `:1013`. The sentence that carries the problem — "The rule is real and it is
weaker than it looks, in five separate ways" (`:1015`) — is untouched, and the
five bounds still read as five mutually independent ones. They are not: bound 1
(`:1017-1021`, FND-151) is the map paper, bounds 3 and 4 (`:1029-1035` and
`:1037-1043`, FND-149/150) are the method paper, and the rule being bounded
(`:996-1005`, FND-147/148) is the map paper again. So three of the five bounds
and the rule come from the two papers whose byline relation the chapter has just
stated, one heading earlier.

FND-356 licenses the fix — its clause reads "the two papers behind those bounds"
— and the economical form is a clause on `:1015` rather than a new paragraph.

### NOT addressed — HANDBACK `:549` (FND-301)

The heading "Most isoform differences sit at the transcript ends {#sec-ends}"
(now `:567`) is unchanged, and the section still concludes at `:633-634` that
"the question which process matters most has no answer independent of a counting
rule". No new record was written and none is needed: FND-301's note is a kind-2
rule for the prose plus a kind-3 judgement, so by SCHEMA.md it can never become a
claim. The fix is the heading's own wording, in the book's voice — and it matters
because other chapters point at `@sec-ends`.

Incidental, same site: `:566-567` has no blank line between "taken up in
@sec-as-nmd." and the `##` heading.

### PARTIALLY addressed — the FND-278 / FND-025 / FND-295 chain

FND-025 and FND-295 are both `french2020asnmdsurvey`, so the chain is the
polysome readout against the decay survey. Two of three parts are done:

- The bare word "independent" is withdrawn at `:2050` (`f958909`). Good.
- The byline overlap is now stated in full at `:1911-1917` from FND-358, with
  both bibkeys cited at `:1914-1915`.

Still open:

1. **The catalogue caveat.** `:2050` still says the readout "avoids inhibiting
   decay at all", which HANDBACK notes is true of the measurement but not of the
   transcriptome it was quantified against — FND-278's note says that
   transcriptome was assembled from the decay-inhibited data behind FND-025. That
   fact lives only in a note. FND-358's note explicitly sets it aside as "a
   separate matter". It is a kind-1 missing fact, readable in the document, so it
   is promotable: **a new record is needed**, and it is the one remaining piece of
   this chain.
2. **Placement.** The disclosure at `:1911-1917` is about 135 lines upstream of
   `:2050`, in a different `##` section. A reader arriving at `:2050` — or at the
   ribosome-load readout inside bound 10 at `:2013-2016`, which is the same paper
   — is told nothing. A clause at `:2050` pointing back, or a second short
   disclosure, would close it. FND-358 licenses either.
3. **The claim itself**, per §2 above: FND-278's claim still opens "An independent
   readout".

### Also still open, from HANDBACK's wider list

- **HANDBACK `:1145-1151` (FND-159 / FND-161).** Now `:1181` still presents
  "Predicted enhancers do behave like sequences under selection in living
  populations" as confirmation of the prediction work the chapter cites at
  `:924-927`, with no sign that it is the same group testing its own motifs.
  **FND-345 was written today for this site and is unused.** From its claim: the
  2004 paper states in the first person that it previously reported the method
  that predicted the enhancers, and its own reference entry for that earlier work
  prints all four of its authors, three of whom stand on its own four-name byline
  — Fairbrother first on both, Sharp fourth and last here and third there, Burge
  third here and fourth and last there — with one name on each list absent from
  the other.
- **HANDBACK `:1856-1859` (FND-274), "each is a measurement".** The framing
  paragraph of the twelve bounds was edited today (`2be5932`, then `e37dacf`
  appended to it) and this survived: `:1923` still says "each is a measurement",
  where bound 3 (`:1951-1961`) is a model applied in silico to 120 million
  predicted stop codons. FND-274's claim itself says "applied in silico", and its
  note is explicit that these are predictions, not measurements.

So the three unused records — FND-342, FND-345, FND-357 — are exactly the three
HANDBACK independence sites still carrying no disclosure. For FND-342 the
record's licence is demonstrably narrower than HANDBACK's description of the fix;
for FND-345 and FND-357 the two agree. Either way the prose should be written
from the claim, not from HANDBACK.

---

## 6. Method and constraints

- Every chapter line cited above was opened. The count of twelve bounds, the
  count of `@lindeboom2016nmdrules` appearances (at this revision and at
  `fde80b5~1`), the claim total of 288, and each byline length were derived from
  the files rather than carried from any note or from HANDBACK.
- Each added sentence was tested against the cited record's **claim** text only.
  `WHAT THIS LICENSES` clauses live in notes and were used to find intended
  scope, never as licence.
- No source-paper text is quoted here. Quotations are of the chapter and of
  record claim sentences, which are the project's own prose. Author names and
  byline positions are stated as facts from `source.authors` and from claim
  sentences, not quoted from any reference entry or `evidence.quote`.
