# Corrections applied to the two held chapter 2 drafts

Corrections pass, 2026-12-12. Inputs: `research/reviews/ch02/drafts-recheck-2026-12-12.md`,
`research/02-animals.yml` as it now stands, `research/SCHEMA.md`.

Files changed, and nothing else:

- `research/drafts/ch02-animal-tree-2026-12-12.qmd`
- `research/drafts/ch02-worked-cases-2026-12-12.qmd`

No chapter was touched, no `research/*.yml` was touched, no source paper was
opened, `paperclip` was not run, and nothing was staged or committed. Every
replacement below was written from the record's `claim` field, read out of the
YAML in this pass. No `evidence.quote` was read into any sentence, and the
verbatim span removed from `ANM-062` was never looked up: the hazard was taken
from the re-check's description of it.

## Headline

| | tree draft | worked-cases draft |
|---|---|---|
| sentences rewritten | 9 | 6 |
| sentences dropped | 1 | 0 |
| sentences added | 11 | 3 |
| callout entries rewritten | 5 | 2 |
| placement comments corrected | 3 | 1 |
| mean sentence length before | 17.5 (166 sentences) | 16.5 (173) |
| mean sentence length after | **17.7 (176 sentences)** | **16.7 (176)** |

All 16 items were applied, and the re-check's substance was followed in all 16.
Four went in as it wrote them, items 1, 5, 9 and 12 below. Twelve departed from
its wording, each time for one of four reasons: the wording would have failed the
style gate, it took an antecedent or a scope from the wrong sentence, it said
more than the claim does, or it was not idiomatic English. One further item, the
one the brief told me to check rather than apply, turned out to be note-only and
was deliberately **not** applied. The departures are marked DEPARTED and the
reason is given in each entry.

---

# Part 1 - the fourteen wrong sentences

## Tree draft

### 1. `ANM-072`, tree `:64-66`. FOLLOWED

- **Old:** "The explanation is itself measured rather than only proposed."
- **New:** "The association that explanation rests on was itself measured."

The claim measures an association, and the claim's own first clause is "The
association on which the explanation for the retention-heavy picture rests was
itself measured". The re-check's instruction to stop there was taken: the
record's "no chapter sentence may present the detection argument as a measured
result" is a kind 2 rule, and SCHEMA says prose obeys a rule rather than states
it.

### 2. `ANM-071`, tree `:89-91`, the second sentence. DEPARTED (wording)

- **Old:** "That did not hold for the other animals generally, nor for
  unicellular holozoans, fungi or the other protists that also retain introns
  often."
- **New:** "The list those authors give of where it did not hold runs: most
  other animals, unicellular holozoans, fungi, and the other protists that also
  retain introns often."

Same content as the re-check's replacement. Its wording, "Where it did not hold,
those authors give as a list:", is not grammatical English, so the claim's own
construction was used instead, which also keeps the list marked as the authors'
and unresolved. The forbidden sentence is gone: nothing now says the pattern
failed in the unicellular holozoans as a whole. See the shingle note at the foot
of this file, because this is the one sentence in either draft that gained a
six-word run against source wording, and it gained it from the claim.

### 3. `ANM-040`, tree `:123`. DEPARTED (wording)

- **Old:** "It is present even in animals whose overall skipping rate is low."
- **New:** "It shows up in most animals, including ones whose overall skipping
  rate is low."

The re-check offered "the ones whose overall skipping rate is low included",
which is 15 words of awkward inversion for the same content. The claim says
"shows up in most animals, including ones whose overall skipping rate is low",
and that is what the sentence now says, at 14 words against the old 13.

### 4. `ANM-040`, tree `:131-132`. DEPARTED (length)

- **Old:** "An animal trait with one protist exception is how that evidence
  stands."
- **New:** "A bias in most animals, with one ciliate outside them showing it too,
  is how that evidence stands."

The re-check's version ran 19 words against the old 12; this one is 18 and says
the same thing. "Outside them" carries the point that the ciliate is not an
animal. The three species enriched the other way, two plants and one
ichthyosporean, are **not** folded in as exceptions, which the re-check warned
against and which the preceding sentence already handles.

### 5. `ANM-051`, tree `:263-265`. FOLLOWED

- **Old:** "From this they conclude that most protein-changing editing in
  coleoids is not adaptive, as in animals whose editing activity is far lower."
- **New:** "From this they read their own evidence as suggesting that
  protein-changing editing in coleoids is generally not adaptive, as in species
  whose editing activity is far lower."

All three defects repaired: "conclude" out, "most" out, "animals" to "species".
"From this" was kept because the preceding sentence is the premise. The draft
names no method, so the record's warning about "maximum likelihood" bites on
nothing here.

### 6. `ANM-115`, tree `:293-295`. DEPARTED (placement, wording, length)

- **Old:** "The author list of the comparative survey held here as an abstract is
  not in this project's records at all, so no comparison with that byline is
  possible."
- **New:** a second paragraph, placed after the existing byline sentences:
  "The adaptive paper's own reference list prints the complete ten-name author
  list of the comparative survey at the centre of the dispute
  [@shoshan2021adaptiverecoding]. Three of the adaptive byline's four names stand
  in those ten [@shoshan2021adaptiverecoding]. The same paper reuses sequencing
  data for which that survey is the citation it gives
  [@shoshan2021adaptiverecoding]. Reading a repeated name string as one person is
  this book's judgement and not either paper's. On it, the adaptive side shares
  authorship with that survey as well."

Three departures, all deliberate.

1. **Placement.** The re-check put its replacement where the false sentence was,
   which is between the squid-byline sentences and the sentence closing "either
   of the other two". That would have left "the other two" pointing at a
   different pair than the one it was written for. The false sentence was
   therefore dropped where it stood and the new material follows the paragraph.
2. **"Defends".** The re-check wrote "the 2017 paper it defends" inside a cited
   sentence. "Defends" is in `ANM-115`'s `topic` and note, not in its claim, so
   the cited sentences use the claim's own "at the centre of the dispute" and the
   judgement sits in the two uncited sentences at the end.
3. **"Not independent" narrowed to "shares authorship".** That is the wording
   `ANM-115`'s note licenses in terms, and it is the weaker of the two
   statements. The re-check's "is not independent of the paper under attack" goes
   one step further than the note's own licence.

Facts 1 and 3 of the old paragraph were left exactly as they were, in the book's
own voice and with no citation, as the brief directs. `ANM-115` does not extend
either: it compares the adaptive byline with the comparative survey's reference
entry, not with the squid study, and the ten names themselves live in its note
and are not citable. With Fact 2 gone, `ANM-115`'s structural rule is satisfied:
the section no longer tells the reader the comparison cannot be made.

### 7. `ANM-054`, tree `:305-307`. DEPARTED (split into two sentences)

- **Old:** "Protein-changing edits there were over-represented, as they are in
  flies and bees, while recoding sites shared across different insect orders were
  very rare."
- **New:** "Protein-changing edits there were over-represented, while recoding
  sites shared across different insect orders were very rare
  [@duan2024hemipteraneditome]. The over-representation in flies and bees is
  something those authors take as given in framing their question, and do not
  measure there [@duan2024hemipteraneditome]."

The re-check's single-sentence replacement runs 36 words. Splitting it gives 17
and 22, which reads better and costs the mean less. The attribution is the
claim's own: a prevalence taken as given in framing the question and not measured
there.

### 8. `ANM-038`, tree `:452-455`, the restatement. DEPARTED (wording)

- **Old:** "The frame-preserving signature of the conserved minority has been
  measured across animals as well as in one nematode, in 20 of 23 animal
  species, which @sec-animal-tree sets out."
- **New:** "The frame-preserving signature of the conserved minority has been
  measured in more animals than one nematode, in 20 of the 23 animal species with
  enough events to test, which @sec-animal-tree sets out."

The re-check's scope clause was "where that survey could run the test". In this
paragraph the sentence before it is "Both surveys were read here as abstracts",
so "that survey" would resolve to one of the two 2012 organ surveys rather than
to the 65-species one. The claim's own scope, "with enough events to test", was
used instead, which is also the wording the correct figures at `:103-106` carry.
Those two figures and the sentence glossing them were not touched.

The same defect in the draft's own contradictions callout was repaired to match:
"in 20 of 23 animal species" became "in 20 of the 23 animal species with enough
events to test".

## Worked-cases draft

### 9. `ANM-093`, worked `:61-63`. FOLLOWED

- **Old:** "...roughly 60 per cent of the mite's shortened-Dscam messages arise
  by trans-splicing."
- **New:** "...roughly 60 per cent of the mite's shortened-Dscam isoforms are
  made by trans-splicing."

One noun, which is the one the record's kind 2 rule turns on. Both following
sentences were kept.

### 10 and 11. `ANM-085`, worked `:332-334`. DEPARTED (split, and wording)

- **Old:** "Depleting the other isoform halted roughly 80 per cent of larvae at
  the prepupal stage. The remaining fifth shed the larval skin and pupated with
  their wings blackened."
- **New:** "Depleting the other isoform stalled about 80 per cent of the larvae at
  the prepupal stage, and about 20 per cent instead shed the larval skin and
  pupated with blackened wings [@shen2020ethrisoforms]. Those are shares of the
  resulting larvae and of the hypomorphs [@shen2020ethrisoforms]. Where it gives
  them, that study does not say whether either takes in the fifth of larvae it
  reports dead before they reached the soil [@shen2020ethrisoforms]. The fifth
  that pupated and the fifth that died therefore cannot be assumed to be the same
  animals."

Three departures. The re-check's second sentence runs 51 words and would fail the
45-word cap on its own, so it is split in two. "A separate line reports" is
record-speak: a chapter sentence cannot refer to a line of a document. And the
silence is scoped the way the claim scopes it, to the place where those shares
are given, rather than to the paper as a whole, which is what "that study does
not say" alone would have asserted.

What the wording deliberately does not say, because the claim does not: that the
two bases **differ**, and that the two fifths are **not** the same animals. The
complement reading is gone, both shares are now given with the base the claim
names, and the sentence after, the phenotype conclusion, is unchanged.

### 12. `ANM-095`, worked `:450-452`. FOLLOWED

- **Old:** "One group curved its tail, the other had smaller eyes and no yolk
  tube, and both swam badly in different ways."
- **New:** "The tail curved in most of one group, while every embryo in the other
  had smaller eyes and no yolk tube, and both swam badly in different ways."

The majority and the all are kept apart, which is what the record forbids
levelling. The sentence before, "The two sets of embryos then differed from each
other", is in the claim and was kept.

### 13. `ANM-097`, worked `:473-476`. DEPARTED (wording)

- **Old:** "That changes which isoform is present rather than how much protein
  there is, so it is not a knockdown of the gene."
- **New:** "That shifts which form of the transcript is made rather than knocking
  the gene down."

The protein contrast is gone, which is the repair. The re-check's replacement
opened "The gene is not knocked down, so what these embryos have is the wrong
form at the wrong time", and I did not use it: "the gene is not knocked down" is
an assertion about an outcome that the trimmed claim no longer carries, and the
second half restates the record's note almost word for word. The sentence now
characterises the experiment, which is what the claim supports, and it obeys the
kind 2 rule without stating it. The contrast was **not** reinstated from the
note, as the re-check rightly warns: that note scopes its finding to the lines
those searches reached, and a note is not citable either way.

### 14. `ANM-099`, worked `:495-497`. DEPARTED (wording)

- **Old:** "That protein is specifically raised in the mutants and absent from
  wild-type siblings."
- **New:** "That protein is specifically raised in the mutants
  [@hewamadduma2013tardbplsplicing]. In wild-type siblings the band of the same
  apparent mass is the ordinary Tardbp protein, and it does not move when those
  embryos are given the antisense reagent against that locus
  [@hewamadduma2013tardbplsplicing]."

"Absent" is gone. The second sentence was re-ordered and shortened against the
re-check's version, and says "that locus" rather than "the second locus", because
the preceding sentence has just named *tardbpl*. The record's choice of "given
the antisense reagent" rather than "when the isoform is knocked down" was kept,
for the reason the record gives: `ANM-100` records that the reagent is not
isoform-restricted, and the draft's next paragraph says so.

---

# Part 2 - the two understated sentences

### 15. `ANM-071`, tree `:87-88`. DEPARTED (keeps the clade label)

- **Old:** "Retained introns were shorter than constitutively removed ones in the
  chordates and in several algae."
- **New:** "Retained introns were shorter than constitutively removed ones in the
  chordates, in the unicellular holozoan *Sphaeroforma arctica*, in *Vitis
  vinifera* and in five unicellular algae."

All four groups the claim names are now carried. The re-check's replacement
dropped "the unicellular holozoan" from *S. arctica*; the claim carries it, the
record says in terms that the clade label is a fact on a cited line, and it is
the label that lets a reader see that the authors' exclusion list is unresolved
rather than simply contradicted. The prose does not say the pattern failed in
that group.

### 16. `ANM-059`, tree `:350-352`. DEPARTED (length)

- **Old:** nothing; the authors' own lean was missing.
- **New sentence, inserted after "They cannot rule out independent origins in the
  two clades":** "They rate that convergence the weaker of the two
  possibilities, since each lineage would then also have had to evolve the
  motif's coupling to the polyadenylation machinery [@wenzel2020sl2conserved]."

The re-check's version ran 27 words; this is 26 and attributes the same two
things the claim attributes, the ranking and the reason for it. "Poly(A)" is
spelled out as polyadenylation for prose.

---

# Part 3 - the items the brief named separately

## The floor scope, and the figures that keep it

Done under item 8 above, in the prose and in the callout. The two figures at
`:103-106` and the sentence glossing them were left exactly as they are, which is
what the re-check concluded and what the records support.

A third instance the re-check did not name was repaired at the same time, in the
draft's contradictions callout: "`ANM-038` makes frame preservation broad across
animals" is now "broad across the animals it could test".

## The "most useful promotion" entry, tree `:536-540`. DEPARTED (wording)

The entry asked for a promotion that cannot happen. It now reads:

> `ANM-037` and `ANM-038`, **not promotable, and this entry replaces the request
> it used to make**: no record holds an animal subtotal of the 65 species, the
> review that went looking found no animal count in that document other than the
> 23, and the corrections pass states that it did not re-run that search. So the
> chapter may not write that the figure is unstated either, because that is an
> absence this project has not established to its own standard. It may only
> decline to give a number, which is what the draft does. What is owed is that
> search re-run and a body-text anchor for the floor behind the 23. No sentence
> may count the animals out of the 65, and none may restrict the all-but-one
> retention result to animals.

The departure is one phrase. The re-check's suggested rewrite says the figure
"does not exist in the source", which is the very absence the brief says has not
been established, since it rests on a grep the corrections pass did not re-run.
The entry says instead who looked, what they found and that the search was not
re-run, and names the re-run as owed.

The entry immediately after it was corrected in the same pass, because it
contradicted the one above it. It had the legend-only floor filed as "kind 1",
which is promotable, and SCHEMA bars a legend as a sole anchor. It now says the
floor is legend-only and therefore not promotable, and that the claim's own
"with enough events to test" comes from the same legend.

## The three byline sentences

Done under item 6. One sentence replaced, two left in the book's own voice, and
the comment above the section now records what `ANM-115` does and does not
license.

## `ANM-117`, placed in all three places the re-check names

**1. Tree `:62-64`, after the detection-explanation sentences.** Added: "The
first of the three studies they cite for that is a cross-kingdom
expressed-sequence survey [@graubove2018exonskipping], which @sec-class-balance
is written from." The citation sits on the paper's own fact and the
cross-reference after it, which is the construction the draft already uses at
`:452-455`.

**2. Tree `:165-168`, the sponge comparator.** "Sits awkwardly" is gone:

> It sits beside the 65-species survey, where retention was the commoner event in
> all but one species [@graubove2018exonskipping]. That survey counts its own
> events from junction reads, and it cites the expressed-sequence work behind
> @sec-class-balance as an instance of the evidence type its detection argument is
> about [@graubove2018exonskipping]. So the two orderings, that survey's and the
> one at @sec-class-balance, are not two independent measurements of one quantity.

Three decisions inside that. The last sentence is `ANM-117`'s kind 3 reading, so
it carries no citation and the book owns it, and it names the two orderings it is
about rather than leaving "the two" to pick up the sponge paper's comparator from
the sentence before. The scope clause names chapter 2's evidence type from
`ANM-116`'s claim, because no claim on that paper says "RNA-seq": that label
lives only in the `tier:` lines of `ANM-036` and `ANM-037`, and a note is not
citable. It says "its own events from junction reads" rather than lumping the two
together, because `ANM-116`'s point is that the two frequencies come off
different read classes, and the retention reads span an intron's ends rather than
a splice junction. Chapter 3's side is named from `ANM-117`'s own claim, "the
expressed-sequence work behind @sec-class-balance", and chapter 3's result is
**not** restated, because `PFO-427`'s claim is hedged to "sometimes" and this
chapter has no business tightening it.

The same scope clause was also placed at the section's **first** statement of the
ordering, at tree `:70`, which is where the re-check says the chapter needs it
most, because that is the sentence chapter 3 appears to contradict: "Each of its
two frequencies is counted from the reads on that event's own junctions
[@graubove2018exonskipping]." `ANM-116` is now in that block's record tag.
`ANM-116`'s between-species caveat itself is **not** written, and is still owed;
see "What I did not reach".

The sponge paper's comparator was **not** tied to that survey. That link would be
this project's reading of a note, and `ANM-048`'s note says only that the
comparator is attributed to earlier work, without naming it.

**3. The tree draft's final callout item.** Rewritten from an open request to a
pointer at `ANM-117`, naming the kind 2 rule, where in the prose each side's
evidence type is named, and the
expressed-sequence half that is still owed to
`research/03-plants-fungi-other.yml` with a reciprocal note on `PFO-427`.
"Opposite headline orderings" is gone from it, for the same reason chapter 3's
result is not restated in the prose. `ANM-048`'s comparator half is still flagged
as owed a record of its own.

## `ANM-053`'s note change. NOT APPLIED, and this is a departure from the re-check

The re-check says of tree `:284-287` that "the paragraph may carry it, cited:
*the same paper allows elsewhere that the nonadaptive mechanism could account for
its own results*". I read `ANM-053`'s claim and it does not carry that fact. The
claim has three clauses, the method adoption, the reproduction of the finding and
the rejection of the conclusion, and the allowance is in the note only, where it
appears as the reason the refusal has to be read from L6 rather than from L28.

A note is not citable. So the passage was left exactly as it stands, which is
what the brief instructed if the fact turned out to be note-only, and the comment
above the section now records why. **This is the fact to promote first if anyone
wants that paragraph to land on evidence instead of on reticence**: it is a kind
1 fact on a line the record already cites, so it is promotable, and it would let
"The dispute is recorded here and not resolved" rest on something.

---

# Part 4 - comments corrected, because a stale comment misleads the merge

- Tree, the `ANM-037`/`ANM-072` tag: `ANM-117` added, with a note on which half
  of that sentence is citable.
- Tree, the sponge block tag: `ANM-116` and `ANM-117` added, with which sentence
  each carries and why one of them has no citation.
- Tree, the dispute-section tag: `ANM-115` added, with what it licenses, what it
  does not extend, and the `ANM-053` decision above.
- Worked, the `ANM-084`/`ANM-085` tag: it said the fifth dead before burrowing
  was note-only, which the corrected `ANM-085` claim falsifies. It now says what
  is written, what is still note-only, and that no figure for the shared-region
  reagent may be given.
- Both drafts' header blocks now record this pass, its date, what it changed and
  where the full list is.

# Part 5 - the two worked-cases callout entries

- **`ANM-084`** was rewritten rather than crossed off: the number is citable now
  through `ANM-085`'s claim and the prose gives it, while the either-reagent
  scope is still note-only on both records.
- **`ANM-085`** was rewritten to say that the qualitative half stands and the per
  cent may not be given at all, because the two lines carrying it put it over
  different bases and one of them is a figure legend.

---

# Shingle result

Script: `/tmp/claude-4108/-home-unix-bhaas-projects-GITHUB-MDL-IsoformBiology/4f6be56d-8db6-4eb1-8900-d1eca34f3bc6/scratchpad/ch02-draftfix/shingle.py`,
plus `scripts/check_overlap.py` pointed at both drafts.

- **`check_overlap.py --n 8`: OK, no overlap between either draft and any of the
  3,428 recorded quotes.** At `--n 6` it reports the same two spans the re-check
  reported and nothing else: the five-family protein list against `ANM-070` in
  the tree draft, and an order-of-magnitude phrase against `ANM-076` in the
  worked-cases draft. Neither is mine and neither is avoidable.
- A stricter pass of my own, over **only the text this pass added** and with
  nothing stripped, so quoted strings, HTML comments and callout bodies are all
  included: **zero hits at eight words and zero at seven**, against all 3,428
  quotes. Whole corrected files with nothing stripped: **zero at eight words.**
- **One six-word hit, and it needs reporting.** The same pass, run at six words
  and extended to the one source span that lives in a record `note:` rather than
  in a quote, hits `ANM-071`'s parse list: "most other animals unicellular
  holozoans fungi". That run is inside `ANM-071`'s **claim**, which reproduces
  the authors' exclusion list unresolved on purpose, and item 2 above carries the
  claim's list into the prose. It is six words of taxon names, below this
  project's measured eight-word threshold, and no gate can see it because the
  span is in a note and not in a stored quote. The alternatives were to reorder
  the list, which dodges a shingle by cosmetic means, or to repair it, which the
  corrections pass refused on the ground that it speaks this project's parse in
  the authors' voice. **The decision belongs to whoever owns `ANM-071`**: either
  the claim's list stands and the chapter inherits those six words, or the record
  finds another way to present it.

# Mean sentence length, before and after

Measured with `python3 scripts/check_style.py`, which strips comments, callouts
and citations, so these are prose-only figures.

| | before | after |
|---|---|---|
| `ch02-animal-tree-2026-12-12.qmd` | 166 sentences, mean **17.5** | 176 sentences, mean **17.7** |
| `ch02-worked-cases-2026-12-12.qmd` | 173 sentences, mean **16.5** | 176 sentences, mean **16.7** |

Both are inside the 19.0 cap with room. No sentence is over 45 words or under 7,
there is no run of four sentences within two words of each other, no em dash and
no first person was introduced. `check_style.py` reports the same single issue it
reported before this pass, the heading "Records I could not place" in the
worked-cases draft, which the brief for that draft named and which does not enter
the chapter. It was left alone.

`check_citations.py` and `check_xrefs.py` report the same counts on both drafts
before and after, and their reports are artefacts of running them on one file
outside `chapters/`: the numbers they flag are all inside callout blocks, and the
unresolved cross-references, `@sec-class-balance` among them, are all defined in
`chapters/`. `@sec-class-balance` is at `chapters/03-plants-fungi-other.qmd:84`.

# What I did not reach

Deliberately, because the brief scoped this pass to the 16 items and the five
tasks it named:

1. **The `ANM-116` caveat sentence** beside the retention-ordering sentence at
   tree `:58-61`. Only `ANM-116`'s junction-read rule was used, inside the
   `ANM-117` scope clause. The caveat itself is still owed, and note that the
   re-check's suggested wording for it runs 48 words and would fail the sentence
   cap as written. Its bridge must stay in the book's own voice, per `ANM-037`'s
   kind 3 note.
2. **The optional `ANM-062` addition**, "Those authors rank the domain the same
   way". It is seven words, which sits exactly on the minimum-length rule, and
   the draft passage is already correct.
3. **The `ANM-075` tightening** at worked `:429-431`, "a second vertebrate" to "a
   second experimental vertebrate". The re-check calls the sentence defensible as
   written and neither draft breaks `ANM-075`'s new rule, so this is the chapter
   owner's call at merge.
4. **The three merge decisions in the re-check's Part 6**, including the
   abstract-only count of forty-two that would replace the tree draft's `NN`
   placeholder. Those are decisions about `chapters/02-animals.qmd` and about the
   landing order, and the brief put the chapter out of bounds.
5. **The records the re-check lists as owed**: the adaptive reply's handling of
   the slower-mutation observation from `ANM-074`'s note, the expressed-sequence
   side of the class-balance comparison, `ANM-047`'s line widening, `ANM-043`'s
   contradictory training-set figure, and the stale sentence in `ANM-085`'s own
   note. Writing any of those is `research/*.yml` work, which this pass may not
   touch.
6. **Two further edits the re-check asks for in the tree draft's own "Records
   needed" callout**, which are not among the 16 items and were therefore left
   alone: adding the two `ANM-074` note facts to that list, the grant of the
   slower-mutation observation being the valuable one, and warning the `ANM-043`
   entry that the paper gives its classifier's training set as 24 species in the
   body and 22 in a figure legend, so "24 eukaryotes" is not safe to promote. The
   second matters most, because that entry currently calls those figures "kind 1
   and promotable" without the warning.
7. **Both drafts' stale line references into `chapters/02-animals.qmd`.** They
   are stale by roughly seventy lines at the closing paragraph and twenty at the
   subsection boundaries. Whoever lands these should re-derive every `GOES:`
   target. Current values for the contested points are in the re-check's Part 6.
