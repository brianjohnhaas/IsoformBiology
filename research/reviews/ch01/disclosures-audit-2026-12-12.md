# Audit — the evidence-disclosure prose added to chapter 1 on 2026-12-12

Reviewer pass over the prose added or changed by `fde80b5`, `7840755`, `2be5932`,
`7756f7a`, `f958909` and `e37dacf` in `chapters/01-foundations.qmd`, against
`research/01-foundations.yml` (`FND-340` to `FND-359` and the records the
surrounding prose cites), `research/SCHEMA.md`, and the open findings in
`research/reviews/ch01/prose/HANDBACK.md`.

Audited at `HEAD = e37dacf`. Line numbers are that revision's. No file was
edited and nothing was staged.

A note on the moving target: `e37dacf` landed while this audit was running. It
is itself a correction of `2be5932`, written an hour earlier, and it fixes two of
the four defect shapes the brief asked me to look for — the "three of them"
miscount and the "one group" overstatement about a paper sharing one name of
eight. Both are reported below as fixed. `e37dacf`'s replacement text is itself
unreviewed prose, and it carries the one wrong count in this pass.

Summary: **one wrong count, one wrong back-reference, five overstatements of
different weight, two sentences whose sharp form lives in a record note, and
three of today's twenty new chapter-1 records with no prose yet** — each of
those three being the record written to license a HANDBACK finding that is
still open.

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
cited in six of them — bounds 1, 2, 4, 7, 8 and 10, whose citations close at `:1942`, `:1948`,
`:1970`, `:1994`, `:2001` and `:2013`. Its seventh appearance in the section is
the closing variance paragraph at `:2041-2048` ("Put together, the rules account for
most but not all of what varies"), which is not one of the twelve bounds and is
not introduced as one. The other two counts in the sentence hold: the
genome-wide model supplies bound 3 only (`:1951-1961`) and the imaging work
bound 11 only (`:2026-2030`).

The error is inherited rather than invented. HANDBACK's own `:1856-1859` entry
says "seven of the twelve bounds plus the closing variance paragraph are that
one paper", which is seven paragraphs in the section, six of them bounds.
`e37dacf` took the number and dropped the qualifier that made it seven.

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
| `:1588-1590` | "two of that quantifier's five authors stand fourth and fifth on this byline" | FND-341 claim; `zhu2019swish` has 5, Patro 4th, Love 5th |
| `:1586-1587` | the competitor "shares no name with it" | FND-340 claim |
| `:1640-1641` | Kingsford "third and last of three here and fifth and last of five there" | FND-350 claim; `zheng2022nonidentifiability` 3, `patro2017salmon` 5 |
| `:1912-1914` | Lloyd "first on the one and third of six on the other", French "second ... first", Brenner "last and asterisked on both" | FND-358 claim; `lloyd2020polysomefractionation` 3, `french2020asnmdsurvey` 6 |
| `:1929-1930` | "the cohort paper's three authors ... all three stand on its own four-name byline" | FND-353 claim; `lindeboom2016nmdrules` 3, `lindeboom2019nmdetective` 4, all 3 present |
| `:1932-1933` | "One name of its eight ... and two stand on the model" | FND-352 claim; `hoek2019singlemolecule` 8 |

The brief named a "ninth and last of nine" ordinal to check. No such phrase
exists in the chapter at `HEAD`. It is in FND-354's claim (Hemberg's position on
the 2021 pipeline paper) and was not carried into prose; the chapter says only
"with Martin Hemberg standing on both" (`:459-460`), which is correct and
weaker.

---

## 2. Overstated or mis-pointed relations

### DEFECT — `:1638-1640` the back-reference points at the wrong paper

```
chapter says: "Those authors state that they obtained the abundances with the
  quantifier this chapter cites for the generative model, and the two bylines
  end on the same name: Carl Kingsford stands third and last of three here and
  fifth and last of five there."
```

The chapter's generative-model sentence is at `:1534-1538` — "It fits a
generative model of how reads would have been produced from a set of
transcripts" — and it cites `@li2011rsem`, a two-name byline (Li, Dewey). The
quantifier FND-350 actually names is `@patro2017salmon`, cited two sentences
later at `:1543` for the length model. So the phrase sends the reader to RSEM,
and the ordinals that follow ("fifth and last of five") cannot be read against
it. Fix by naming the paper, or by re-pointing: "the quantifier this chapter
cites for the length model [@patro2017salmon]".

### DEFECT — `:1933-1935` "the paper that set the rule" is a new and wrong referent

```
chapter says: "and it states that it analysed the previously sequenced cancer
  cohort of the paper that set the rule"
```

FND-352's claim calls it "the tumour-cohort rules paper". In this section "the
rule" is the 50-nucleotide rule, which the chapter's own framing at `:1921-1922`
calls "the most quoted statement in this chapter" — a rule the cohort paper
tests and bounds, not one it set. The sentence two lines above already calls it
"the cohort paper"; use that. (`e37dacf` fixed the actor here — FND-352 says the
imaging paper analysed the cohort, not that the cohort paper sequenced it — and
introduced this referent in the same edit.)

### OVERSTATEMENT — `:1930-1931` and `:1959-1960`: "its own data", "trained on"

```
chapter says: "so that bound is the same group revisiting its own data
  [@lindeboom2019nmdetective]"
chapter says: "Two models from one paper, two partitions, and not an independent
  test of the cohort they were trained on."
```

FND-353's **claim** establishes two things: that the 2019 paper says in the first
person that it used rules learnt from the matched-tumour analysis it cites, and
that all three of that analysis's authors stand on its four-name byline. The
stronger form — that the cohort's own measurement *is* the model's training data
— is in FND-353's **note** ("the model's training data is that cohort's own
measurement"), and a note is not citable. The chapter's pre-existing text at
`:1951-1952` does say "A decision-tree model trained on tumour efficiencies", so the
reading is available in the chapter; but as written, "its own data" and "trained
on" both go past the claim. Either promote the training-data fact (FND-353 cites
L17 for the first-person statement; this is a kind-1 missing fact, so it is
promotable) or write the claim's version: "used rules learnt from that cohort,
by three of the cohort's own authors".

Second, smaller point on the same two sentences: `:1930-1931` puts a kind-3
judgement ("the same group revisiting its own data") inside the sentence that
carries the citation. SCHEMA.md's kind-3 rule is that the chapter states such a
judgement in the book's own voice or does not write it; "smuggling it in behind
a citation" is the named defect. Splitting the citation off the judgement would
cost one sentence.

### OVERSTATEMENT — `:1006` "one group's" for five of thirty-nine

```
chapter says: "The map and the method behind it are one group's."
```

This is the shape `e37dacf` just corrected one section away: a subset relation
between bylines given as a statement about who did the work. It is much stronger
here than in the imaging case — the method paper's *entire* five-name list sits
inside the map's thirty-nine — and the sentence is in the book's voice, so I
rate it low severity rather than a defect. But FND-356's claim stops at the
printed names, and its note is explicit that "reading one name string as one
person, and a repeated name as one laboratory, is this project's inference and
not either document's statement". A 39-author consortium paper is not well
described as one group's work. FND-356's own licensing clause gives the
publishable form: "the two papers behind those bounds share the smaller one's
entire author list, and the larger built its maps with the smaller's method."

### OVERSTATEMENT — `:457` the lead sentence asserts of three what holds of two pairs

```
chapter says: "The three are not three independent definitions."
```

FND-359 licenses "exactly one pair has no name in common as far as the documents
print the lists", and the paragraph does reach that at `:462-467`. But the lead
sentence states the general case three sentences before the exception arrives,
and a reader who stops at the paragraph's first line takes away the wrong thing.
"Two of the three pairs are not independent choices" would be both accurate and
no longer. Note also that the paragraph is careful where it matters most: it does
not call the papers one laboratory, and it keeps FND-355's and FND-359's
distinction between a printed name and a metadata name string.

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
- `:1136-1144` (the deep network on its predecessor) — FND-346. Keeps the
  metadata-match distinction and does not say "one laboratory". Two wording
  notes in §4 below.
- `:1911-1917` (polysome and survey) — FND-358, exactly, including the refusal to
  rest the overlap on a reference entry.
- `:419-423` (the retention metric) — FND-344, exactly. The ordinal and the
  first-person attribution both hold.
- `:1315-1317` "What the three results establish together is that the direction
  of the change is not predictable from rate alone" replaces the uncited "An
  optimal rate explains that pattern; a monotonic one does not". HANDBACK's
  `:1280-1281` entry asked for exactly this sentence; it is the chapter's own
  voice and it is weaker than what it replaces. Good.
- The three-way relation at `:1317-1323` maps correctly onto FND-351's licensing
  clause once the chapter's own presentation order is used (slow-mutant first,
  exon-skipping second, fast-and-slow third). No transitive independence claim
  is made anywhere in the added prose.

### One record-level gap, not a prose defect

FND-358's `evidence` block anchors L2 of the polysome preprint only, while its
claim states positions on the survey's byline as well, and the chapter cites both
bibkeys at `:1915-1916`. The survey-side read is recorded in the note (both
bylines read whole, L2 of each document) and is sound, but the audit trail a
reader of the record follows reaches one document. Worth a second `lines` entry
or a companion record; the prose is fine as it stands.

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

This is a **fix, half done**, not a regression. HANDBACK's `:419-423` entry
reports FND-190's note as saying that both "the same cell line" and "technical
replicates of it" sit on a line other than the cited L11, so both need the
anchor extended before the chapter states either. The cell line is now gone; the
technical replicates are still stated. Either extend FND-190's anchor, or drop
the replicate clause too.

`:2050-2051` — `f958909` rewrapped "One readout avoids inhibiting decay at all,
and it agrees with the junction rule. Human transcripts were sorted by how many
ribosomes they carried." FND-278's claim names HEK293. The system is still
absent from a sentence today's commit edited. (HANDBACK lists this under its
severity-4 cell-line pattern.)

---

## 4. Reader comprehension — "this project's metadata" and "the corpus"

```
chapter says (:1141-1144): "That the earlier code's byline also ends on Frey is a
  match of name strings in this project's metadata. The corpus holds that work as
  an abstract with no byline of its own, so one side of the comparison was never
  read in a document."
```

**"this project's metadata" is never introduced anywhere in the book.** It is
used once, here, and the reader has no way to know the book's records carry
bibliographic metadata, where it comes from, or why a name in it is weaker
evidence than a name in a document. FND-346's claim says "this project's
Crossref-filled metadata"; the prose dropped the one word that would have told
the reader what it is.

**"The corpus" is introduced only inside a collapsed callout.** `:12` says
"Several of this chapter's sources are abstract-only in this project's corpus",
inside the `::: {.callout-note collapse="true"}` block at `:3-14`. That is the
only definition in the chapter, it is closed by default, and it defines the
corpus only as the thing some sources are abstract-only in — not as a body of
documents this book reads sources from. A reader meets "The corpus" cold at
`:1142`, 1,130 lines later.

Where this belongs: the opening callout, which already carries the sentence
about abstract-only sources and is the right place for it. One sentence would
cover both terms and would also license the distinction the new prose leans on
four separate times (`:462-467`, `:1141-1144`, and implicitly at `:1917` and
`:1930`) — something to the effect that each record holds the byline as the
document prints it, that where a work is held only as an abstract the author list
comes from Crossref rather than from the document, and that the book says which
of the two it has. Then `:1141` can read "a match of name strings in the Crossref
metadata behind this book's records".

Two smaller comprehension points in the same class:

- `:750-751` "On the next line the same document proposes a universal pipeline of
  its own" — "the next line" is this project's line numbering of a source
  document. It means nothing to a reader and sounds like the next line of the
  chapter. "The same document then proposes" loses nothing.
- `:425` and `:1914` use "asterisked" of a byline name without telling the reader
  that the asterisk marks the corresponding author. It is doing real work in both
  sentences, so it is worth four words.

---

## 5. HANDBACK independence findings — what today's commits did and did not reach

**Addressed, and correctly licensed:** `:1533-1540` FND-251 (FND-340/341);
`:470-476` FND-199 (FND-343); `:419-423` FND-190, independence half (FND-344);
`:1087-1107` FND-154/155/156 (FND-346); `:1614-1618` FND-258 (FND-347);
`:725-733` FND-337 (FND-348); `:1392-1397` FND-226 (FND-349); `:1578-1595`
FND-241/242 (FND-350); `:1255-1281` FND-131/132/133 (FND-351); `:1875-1884`
FND-274 and `:1949-1955` FND-262 (FND-352/353); `:447-492` FND-195/197/200/201
(FND-354/355/359). The closing commitment at `:2158-2162` is now substantially
earned: the body says "shares no name with it" at `:1586` and "no printed name is
shared" at `:466`, which is the sentence form that commitment promises and that
HANDBACK found nowhere.

### NOT addressed — `:1568-1574` and `:1560-1566` (FND-239, FND-240)

The chapter still reads "That same benchmark disagrees with the method papers"
(`:1618`) with no disclosure, and still calls the dominant-form deletion "The
sharper experiment" (`:1610`) where FND-239's claim says simulation.

**FND-342 was written today for this site and is unused.** Important for whoever
fixes it: FND-342's note says in terms that it does **not** license HANDBACK's
wording, "the benchmark is not independent of the tools in it". What it licenses
is narrower and partly runs the other way — that the benchmark's two senior
authors (Lahens fifth and Grant sixth of six) also stand eighth and ninth of ten
on the byline of the splicing-index tool the chapter cites elsewhere
(`@vaquerogarcia2023majiq`, FND-222/223); that the benchmark treats that tool as a
different level of analysis rather than as one of the methods it ranks; and that
it shares no author with the quantifier it reports in the most difficulty. The
"experiment"/simulation half needs no new record — FND-239's claim already says
simulation.

### NOT addressed — `:574-578` and `:603-614` (FND-022, FND-303)

`:620` still reads "A different decomposition, on mammalian transcripts sorted by
domain", presenting the 2010 domain decomposition as a separate analysis from the
2014 ends result at `:591-595`.

**FND-357 was written today for this site and is unused.** It licenses: the 2014
paper prints the 2010 paper's full four-name author list in its own reference
list, and three of those four stand on its own four-name byline — Shabalina first
on both, Spiridonov N. A. third on both, Koonin fourth and last on both — the
earlier list carrying a second Spiridonov with the initials reversed who is not
on the later byline. Its licensing clause: "the same four-name group minus one
and plus one, first and last author unchanged."

Related and now fine: HANDBACK's `:616-618` "three published attempts" is gone;
`:633-635` reads "The attempts above assign the weight differently, and not every
one of them states the rule it used."

### PARTIALLY addressed — `:986-994` and `:1002-1022` (FND-147 to FND-151)

The new paragraph at `:1006-1011` states the overlap, but it is attached to the
map result and sits **above** the `### Five bounds on the positional rule`
heading at `:1013`. The sentence that carries the problem — "The rule is real and
it is weaker than it looks, in five separate ways" (`:1015`) — is untouched, and
the five bounds still read as five mutually independent ones. They are not:
bound 1 (`:1017-1021`, FND-151) is the map paper, bounds 3 and 4 (`:1029-1035`
and `:1037-1043`, FND-149/150) are the method paper, and the rule being bounded
(`:996-1005`, FND-147/148) is the map paper again. So three of the five bounds and the rule
come from the two papers whose byline relation the chapter has just stated, one
heading earlier.

FND-356 licenses the fix — its clause reads "the two papers behind those bounds"
— and the economical form is a clause on `:1015` rather than a new paragraph.

### NOT addressed — `:549` (FND-301)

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

Both of those record ids are `french2020asnmdsurvey`, so the chain is the
polysome readout against the decay survey. Two of three parts are done:

- The bare word "independent" is withdrawn at `:2050` (`f958909`). Good.
- The byline overlap is now stated in full at `:1911-1917` from FND-358.

Still open:

1. **The catalogue caveat.** `:2050` still says the readout "avoids inhibiting
   decay at all", which HANDBACK notes is true of the measurement but not of the
   transcriptome it was quantified against — FND-278's note says that
   transcriptome was assembled from the decay-inhibited data behind FND-025. That
   fact lives only in a note. FND-358's note explicitly sets it aside as "a
   separate matter". It is a kind-1 missing fact, readable in the document, so it
   is promotable: **a new record is needed**, and it is the one remaining piece of
   this chain.
2. **Placement.** The disclosure is 125 lines upstream of the sentence that
   needed it, in a different `##` section. A reader arriving at `:2050` — or at
   the ribosome-load readout inside bound 10 at `:2013-2016`, which is the same
   paper — is told nothing. A clause at `:2050` pointing back, or a second short
   disclosure, would close it. FND-358 licenses either.

### Also still open, from HANDBACK's wider list

- **`:1145-1151` (FND-159 / FND-161).** `:1181` still presents "Predicted
  enhancers do behave like sequences under selection in living populations" as
  confirmation of the prediction work the chapter cites at `:924-927`, with no
  sign that it is the same group testing its own motifs. **FND-345 was written
  today for this site and is unused.** It licenses: the 2004 paper states in the
  first person that it previously reported the method that predicted the
  enhancers, and its own reference entry for that earlier work prints all four of
  its authors, three of whom stand on its own four-name byline — Fairbrother
  first on both, Sharp fourth and last here and third there, Burge third here and
  fourth and last there, with one name on each list absent from the other.
- **`:1856-1859` (FND-274), "each is a measurement".** The framing paragraph of
  the twelve bounds was edited today (`2be5932`, `e37dacf` appended to it) and
  this survived: `:1923` still says "each is a measurement", where bound 3
  (`:1951-1961`) is a model applied in silico to 120 million predicted stop
  codons. FND-274's note is explicit that these are predictions, not
  measurements.

So the three unused records — FND-342, FND-345, FND-357 — are exactly the three
HANDBACK independence sites still carrying no disclosure, and in two of the three
the record's licensing clause is narrower than HANDBACK's own description of the
fix. Whoever writes that prose should work from the claim, not from HANDBACK.

---

## 6. Method and constraints

- Every line cited above was opened. Counts of twelve bounds, of
  `@lindeboom2016nmdrules` appearances, and of each byline were derived from the
  file rather than carried from any note.
- Each added sentence was tested against the cited record's **claim** text only.
  `WHAT THIS LICENSES` clauses live in notes and were used to find intended
  scope, not as licence.
- No source-paper text is quoted here. Quotations are of the chapter and of
  record claim sentences, which are the project's own prose. Author names and
  byline positions are stated as facts, not quoted from any reference entry or
  `evidence.quote`.
- Nothing was edited; nothing was staged or committed.
