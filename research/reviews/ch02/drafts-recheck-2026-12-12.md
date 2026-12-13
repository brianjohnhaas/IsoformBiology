# Recheck of the two held chapter 2 drafts against the corrected records

Reviewer pass, 2026-12-12. Drafts checked:

- `research/drafts/ch02-animal-tree-2026-12-12.qmd` (bucket A, `ANM-036`–`ANM-074`)
- `research/drafts/ch02-worked-cases-2026-12-12.qmd` (bucket B, `ANM-075`–`ANM-105`)

against `research/02-animals.yml` as of `HEAD` = `e1660ce`, which merged the
corrections block. Nothing was edited: no draft, no chapter, no `research/*.yml`,
no `git add`, no commit.

## How this was checked

Every claim was read from the YAML, not from either hand-back. `git show
HEAD~1:research/02-animals.yml` was dumped beside the current file and the two
were diffed record by record with a script, field by field. **That diff is the
authority for this report**, because the hand-back's "now reads" text does not
always match what landed: the quoted replacements it gives for `ANM-054` and
`ANM-071` differ from the claims actually in the file, and I report the file's.

Change inventory from that diff, which matches the hand-back's own tally:

| | count | ids |
|---|---|---|
| `claim:` changed | **12** | `040 051 054 059 062 071 072 085 093 095 097 099` |
| `note:` changed | 20 | eleven of the twelve above — `ANM-040`'s note is unchanged — plus the nine below |
| `note:` only | **9** | `036 037 050 052 053 066 074 075 084` |
| `lines:` widened | 5 | `053 054 071 084 085` |
| records added | **3** | `ANM-115 ANM-116 ANM-117` |
| records touched | 21 | |
| `evidence.quote` altered | **0** | |
| any other field altered | **0** | |

No source-paper text is reproduced below beyond what a record already holds.
Quotations are of the **record** or of the **draft**.

## Headline

| | tree draft | worked-cases draft |
|---|---|---|
| prose sentences now wrong | **8** | **6** |
| prose sentences now understated | 2 | 0 |
| entries in the drafts' own callouts now wrong | 2 | 2 |
| carries the removed `ANM-062` verbatim span | **no** | **no** |

**14 draft sentences are now wrong** across the two files. None of them is wrong
about biology; every one is wrong about what the evidence does — an attribution
reported as a conclusion, a complement read off a percentage, a clause that no
line measures, a universal where the line says "most".

The unit counted is one sentence of draft prose, HTML comments and callout
entries excluded. The fourteen, by file and line, each with its minimal
replacement in the part named:

| draft:line | record | what is wrong | part |
|---|---|---|---|
| tree `:64–66` | `ANM-072` | "The explanation is itself measured" — the association was measured, not the explanation | 1 |
| tree `:88–91` | `ANM-071` | "the other animals generally, nor for unicellular holozoans" — breaks the record's kind 2 rule | 1 |
| tree `:123` | `ANM-040` | unhedged universal where the claim says "in most animals" | 1 |
| tree `:131–132` | `ANM-040` | "An animal trait with one protist exception" flattens the same hedge | 1 |
| tree `:263–265` | `ANM-051` | "they conclude" / "most" / "animals" — all three now wrong | 1 |
| tree `:293–295` | `ANM-115` | "no comparison with that byline is possible" — now false | 3 |
| tree `:305–307` | `ANM-054` | "as they are in flies and bees" presented as this study's result | 1 |
| tree `:452–455` | `ANM-038` | "across animals ... in 20 of 23" — floor scope dropped | 4 |
| worked `:61–63` | `ANM-093` | "messages" where the claim says isoforms | 1 |
| worked `:332–333` | `ANM-085` | bare 80-per-cent denominator | 1 |
| worked `:333–334` | `ANM-085` | "The remaining fifth" — a complement the claim refuses | 1 |
| worked `:450–452` | `ANM-095` | levels a majority and an all into one penetrance | 1 |
| worked `:473–476` | `ANM-097` | protein contrast that no line in that paper measures | 1 |
| worked `:495–497` | `ANM-099` | "absent from wild-type siblings" — an unchanged band, not an absence | 1 |

**Now understated rather than wrong:** tree `:87–88` (`ANM-071`, drops two of the
four groups where the relation held) and tree `:350–352` (`ANM-059`, drops the
authors' own lean). Both in Part 1.

**Three places a reader might expect a defect and there is none.** Tree
`:383–386` (`ANM-062`) is still correct: the old claim already attributed the
ranking and the draft already left the attribution out, so the corrections
changed nothing under it. Tree `:103–108`, the two animal-subset figures and the
sentence glossing them, is still correct and may stand as written — Part 4 says
why, and what may not be built on it. And neither draft carries the removed
verbatim span.

---

# Part 1 — the twelve claim-level changes

## Tree draft (seven of the twelve)

### `ANM-040` — "across animals" became "in most animals"

**Draft, :122–125 and :131–132**

> Those authors read frame preservation as a trait of animals specifically
> [@graubove2018exonskipping]. It is present even in animals whose overall skipping
> rate is low [@graubove2018exonskipping]. It is present in lineages such as
> *Caenorhabditis elegans* and *Drosophila melanogaster* whose intron-exon
> architecture has been secondarily simplified [@graubove2018exonskipping].

> An animal trait with one protist exception is how that evidence stands.

**Claim as it now reads**

> The authors read the result as a trait of animals specifically: the selective
> pressure to leave the reading frame intact when an exon is skipped shows up **in
> most animals**, including ones whose overall skipping rate is low and lineages
> such as Caenorhabditis elegans and Drosophila melanogaster whose intron-exon
> architecture has been secondarily simplified.

**Verdict: now wrong, twice — but not where a string comparison would look.**
The draft never wrote "across animals", so the deleted phrase is not in it. The
change bites on the two sentences that quantify without a quantifier.

- `:123`, "It is present even in animals whose overall skipping rate is low", is
  an unhedged universal over that subset. The claim no longer supports one.
  **Minimal replacement:** *It shows up in most animals, the ones whose overall
  skipping rate is low included.*
- `:131–132`, "An animal trait with one protist exception is how that evidence
  stands", is the book's own summary and it flattens "most animals" into "an
  animal trait". **Minimal replacement:** *A bias in most animals, with one
  ciliate outside them showing it as well, is how that evidence stands.*
  Note what the replacement must not do: the three species the sentence before it
  names as enriched the other way are **non-animals** (one ichthyosporean and two
  plants, draft `:129–131`), so they are not exceptions to the animal pattern and
  must not be folded in as though they were.

`:122`, "read frame preservation as a trait of animals specifically", is still
correct: that is the authors' reading and the claim still attributes it.

### `ANM-051` — "conclude" came down to what the line does

**Draft, :263–265**

> From this they conclude that most protein-changing editing in coleoids is not
> adaptive, as in animals whose editing activity is far lower
> [@jiang2019coleoidnonadaptive].

**Claim as it now reads**

> ...and from this **the authors read their own evidence as suggesting** that
> protein-changing editing in coleoids is **generally** not adaptive, as in
> **species** whose editing activity is far lower.

**Verdict: now wrong, on all three words that changed.** "Conclude" out-runs a
line that hedges twice; "most" is a quantifier the claim no longer carries; and
the comparison group is species, where the draft says animals. The claim's own
note records that the wider word is the line's.

**Minimal replacement:** *They read their own evidence as suggesting that
protein-changing editing in coleoids is generally not adaptive, as it is in
species whose editing activity is far lower.*

The record's note adds that the method is the `codeml` program of PAML4 under
joint reconstruction of interior nodes, and that calling it maximum likelihood is
**this project's** description and not the line's. The draft names no method, so
nothing there needs changing — but the writer who later wants one may not write
"maximum likelihood" behind the citation.

### `ANM-054` — the fly and bee comparison is now attributed

**Draft, :305–307**

> Protein-changing edits there were over-represented,
> as they are in flies and bees, while recoding sites shared across different
> insect orders were very rare [@duan2024hemipteraneditome].

**Claim as it now reads**

> In the true bug Coridius chinensis, the first editome reported from the
> hemipteran order, protein-changing edits were over-represented, **a prevalence
> those authors take as given for flies and bees in framing their question and do
> not measure here**, while recoding sites shared across different insect orders
> were very rare.

**Verdict: now wrong.** "as they are in flies and bees" reads as this study's
comparative result. It is background to the question, in that paper's
introduction, and nothing is measured there.

**Minimal replacement:** *Protein-changing edits there were over-represented, a
prevalence those authors take as given for flies and bees in setting up their
question rather than measuring it, while recoding sites shared across different
insect orders were very rare.*

`lines:` widened to `L8,L10,L25`, so the whole sentence now sits on cited lines.
The downstream sentences at `:307–310` (the gained-more-than-once reading, the
rejected alternative, the book's own "one species cannot establish independent
origins") are untouched and still correct.

### `ANM-059` — the authors' own lean was restored

**Draft, :350–352**

> They cannot rule out independent origins in the two
> clades [@wenzel2020sl2conserved].

**Claim as it now reads**

> ...but they cannot rule out independent origins in the two clades, **a
> possibility they themselves rate as the weaker of the two because convergence
> would have required each lineage to evolve the motif's coupling to the poly(A)
> machinery as well**, and they name the question as open...

**Verdict: now understated.** Nothing in the draft is false. The record used to
say less than its line did, the draft inherited that, and the draft now says less
than it may. The paragraph reads as even-handed between the two origins where the
authors are not.

**Available addition, attributed:** *They rate convergence the weaker of the two
possibilities, because each lineage would then have had to evolve the motif's
coupling to the polyadenylation machinery independently as well.*

### `ANM-062` — see Part 2. The claim's attribution clause is new

**Draft, :383–386**

> In *Drosophila* the eMIC domain of Srrm234 is a
> principal regulator of neural splicing rather than a marginal one
> [@torresmendez2022parallelsplicing]. Of the 303 neural-enriched exons that
> carried enough reads to score, 92 depended on it, about a third
> [@torresmendez2022parallelsplicing]. A further 36 were sensitive to it
> [@torresmendez2022parallelsplicing].

**Claim as it now reads**

> The eMIC domain of Srrm234 is a principal regulator of neural splicing in
> Drosophila rather than a marginal one: of the 303 neural-enriched exons that
> carried enough reads to score, 92 depended on it, about a third, and a further
> 36 were sensitive to it, **and those authors reach the same ranking for it on
> that line.**

**Verdict: still correct.** The draft writer saw the hazard and wrote around it:
the placement comment at `:379–382` says so, and the prose gives the counts and
no phrase. The attribution is not a new gap either — the old claim carried it as
the quotation, and the draft dropped both together — so nothing the corrections
did makes this draft sentence worse than it was.

One improvement is now available that was not before. As the draft stands, "is a
principal regulator ... rather than a marginal one" is the book's own
characterisation with a citation on the end of it, which reads as though the
words were the paper's. The claim's new closing clause licenses a clean
separation. **Optional addition, attributed:** *Those authors rank the domain the
same way.*

The record also gained a second anchor fact: the wider denominator at the
record's other cited line must not be used to widen the 303. The draft uses the
narrower one and is clean.

### `ANM-071` — two sentences, two verdicts, and a rule the draft breaks

**Draft, :87–91**

> Retained introns were shorter than constitutively removed ones in the chordates
> and in several algae [@graubove2018exonskipping]. That did not hold for the other
> animals generally, nor for unicellular holozoans, fungi or the other protists
> that also retain introns often [@graubove2018exonskipping].

**Claim as it now reads**

> Retained introns were shorter than constitutively removed ones in the chordates,
> **in the unicellular holozoan Sphaeroforma arctica, in Vitis vinifera** and in
> **five** unicellular algae, while **the list those authors give** of where it did
> not hold **runs: most other animals, unicellular holozoans, fungi, and the other
> protists** that also retain introns often.

**Verdict on the first sentence: now understated.** Nothing in it is false —
"several algae" is a fair reading of five — but the claim names four groups where
the relation held and the draft carries two. The two it drops are the ones that
matter, because one of them is a unicellular holozoan, and dropping it is what
hides the problem in the sentence that follows.

**Verdict on the second sentence: now wrong, and it breaks a kind 2 rule.** Two
defects:

1. "the other animals generally" reports the authors' "most other animals" as a
   general failure.
2. "nor for unicellular holozoans" says the pattern failed in that group as a
   whole. The record's new note forbids exactly that sentence: *"no chapter
   sentence may say the pattern failed in the unicellular holozoans as a whole."*
   The reason is recorded as kind 3 and is not available to the prose: whether
   the authors' "most" governs only the animals or the whole list is a parse the
   record refuses to settle, and on one reading the list takes in the clade that
   holds a species where the relation did hold.

**Minimal replacement for both sentences:**

> Retained introns were shorter than constitutively removed ones in the
> chordates, in *Sphaeroforma arctica*, in *Vitis vinifera* and in five
> unicellular algae. Where it did not hold, those authors give as a list: most
> other animals, unicellular holozoans, fungi, and the other protists that also
> retain introns often.

Two constraints on anyone rewriting this. The list must be presented as **the
authors' list**, unresolved — the corrections pass refused to insert a repairing
word into it on the ground that doing so speaks this project's parse in the
authors' voice, and prose that tidies it commits the same error one layer up. And
*S. arctica* may be called a unicellular holozoan, which is now a fact on a cited
line (`lines:` widened to `L32,L68`), but the prose must not then say the pattern
failed in that group.

The two sentences after it, at `:91–96`, are untouched and still correct.

### `ANM-072` — the association was measured, not the explanation

**Draft, :64–68**

> The
> explanation is
> itself measured rather than only proposed. Within the introns that were retained,
> higher retention went with lower transcript expression in 28 of the 37 species
> where the correlation reached significance [@graubove2018exonskipping].

**Claim as it now reads**

> **The association on which the explanation for the retention-heavy picture rests
> was itself measured:** within the introns that were retained, higher retention
> went with lower transcript expression in 28 of the 37 species where the
> correlation reached significance.

**Verdict: now wrong.** This is the sharpest of the twelve, because the draft
sentence is the forbidden reading stated flatly and in the book's own voice with
no citation to disown it. The measured thing is the association between a
species' retention rates and the expression of the transcripts carrying the
retained introns. The reason those authors give for the disagreement with the
older picture sits on a separate line, and the record's note places it as
something read off the association rather than something tested against it. The
record's new note states the rule:
*"No chapter sentence may present the detection argument as a measured
result."*

**Minimal replacement:** *The association that explanation rests on was itself
measured.* Stop there. The temptation is to add "which is not the same as the
explanation having been tested", and that is the record's kind 2 rule, which
SCHEMA says prose obeys rather than states — the shorter sentence already closes
the reading off.

The figures in the following sentence are untouched and still correct.

## Worked-cases draft (five of the twelve)

### `ANM-085` — both denominators are now refused

**Draft, :332–334**

> Depleting the other isoform halted roughly 80 per cent of larvae at the prepupal
> stage [@shen2020ethrisoforms]. The remaining fifth shed the larval skin and
> pupated with their wings blackened [@shen2020ethrisoforms].

**Claim as it now reads**

> Depleting the other ecdysis-triggering-hormone-receptor isoform of the same
> beetle stalled about 80 per cent of the larvae at the prepupal stage; around 20
> per cent instead shed the larval skin and pupated with their wings blackened.
> **The results line gives those as shares of the resulting larvae and of the
> hypomorphs, without saying whether either base takes in the fifth of larvae that
> a separate line reports dead before they reached the soil, so the fifth that
> pupated and the fifth that died cannot be assumed to be the same animals.** On
> the phenotypes themselves, the two isoform-specific knockdowns arrest the same
> transition but leave different secondary defects behind.

**Verdict: now wrong, both sentences.** "The remaining fifth" is a complement
computed off 80 per cent, and the claim now carries a second fifth — the larvae
dead before they reached the soil — which the draft's arithmetic treats as though
it were the same animals. That second figure is in this claim now, and the
sibling record `ANM-084` cites the same line for it. The first sentence's
"roughly 80 per cent of larvae" gives a bare denominator where the claim now
names which larvae it is a share of.

**Minimal replacement:**

> Depleting the other isoform stalled about 80 per cent of the larvae at the
> prepupal stage, and about 20 per cent instead shed the larval skin and pupated
> with blackened wings. Those are shares of the resulting larvae and of the
> hypomorphs, and neither is said to take in the fifth of larvae that a separate
> line reports dead before they reached the soil, so the fifth that pupated and
> the fifth that died cannot be assumed to be the same animals.

Two things that wording deliberately does not say, because the claim does not:
that the two bases **differ**, and that the two fifths are **not** the same
animals. The claim names both bases and withholds both inferences, and prose that
supplies either goes past it.

The sentence after, at `:334–335`, is the phenotype conclusion and is still
correct; the claim now gives it its own sentence for the same reason.

**A residual inconsistency inside the record, reported because the next pass will
meet it.** `ANM-085`'s claim says the results line gives both figures over named
bases. The same record's **note** still says that line *"attaches neither of its
two percentages to a stated base"*, and introduces itself as *"the reason this
claim now asserts no denominator"* when the claim asserts two. The corrections
hand-back states that it corrected that sentence; the correction reached the
claim and not the note. **The claim governs.** The note needs the stale sentence
dropped.

### `ANM-093` — "messages" became "isoforms"

**Draft, :60–63**

> From exon junctions in their RNA-seq
> data those authors estimated that roughly 60 per cent of the mite's
> shortened-Dscam messages arise by trans-splicing [@hou2022sdscamtranssplicing].

**Claim as it now reads**

> ...about 60 per cent of the mite's shortened-Dscam **isoforms** are made by
> trans-splicing...

**Verdict: now wrong, by one word, and it is the word the record's own kind 2
rule had always forbidden.** A share of the distinct isoform species at a locus
is not a share of the transcript molecules. The draft's two following sentences
("The estimate counts inferred junctions in one dataset rather than molecules. So
the proportion is an inference about the data and not a measurement of the
transcript pool.") were written to close that reading off and they are good, but
they cannot rescue the noun: the sentence they qualify still says messages.

**Minimal replacement:** *...roughly 60 per cent of the mite's shortened-Dscam
isoforms are made by trans-splicing.* Keep both following sentences.

### `ANM-095` — a majority and an all, kept apart

**Draft, :449–452**

> The two sets of embryos then differed from each other
> [@jardin2018spastinisoforms]. One group curved its tail, the other had
> smaller eyes and no yolk tube, and both swam badly in different ways
> [@jardin2018spastinisoforms].

**Claim as it now reads**

> ...after which the two sets of embryos differed from each other: **the tail
> curved in most of one group, while every embryo in the other** had smaller eyes
> and no yolk tube, and both swam badly in different ways.

**Verdict: now wrong.** The draft levels a majority and an all into one
penetrance, which is what the record now forbids: *"the two phenotypes must not
be levelled into one penetrance."*

**Minimal replacement:** *The tail curved in most of one group, while every
embryo in the other had smaller eyes and no yolk tube, and both swam badly in
different ways.*

### `ANM-097` — the protein clause was dropped outright

**Draft, :473–476**

> That changes which
> isoform is present rather than how much protein there is, so it is not a
> knockdown of the gene.

**Claim as it now reads**

> A morpholino against one splice-acceptor junction of the zebrafish
> neurofilament light gene kept intron 3 in, so the embryonic form of the
> transcript went on being made past 24 hours, when only the later form is
> normally detectable.

That is the whole claim. The clause "which changes which isoform is present
rather than how much protein there is" is gone.

**Verdict: now wrong.** Both cited lines report RT-PCR; protein quantity is not
measured on either, and the corrections pass went looking: the record's note
names the four lines its searches reached and reports that the paper's only
antibodies are raised against two other proteins. So there is no line in that
paper to put behind the clause. The draft sentence carries no
citation, so it is the book asserting it in its own voice — which is worse here,
not better, because the claim it restates no longer exists.

**Minimal replacement:** *The gene is not knocked down, so what these embryos
have is the wrong form at the wrong time.* The second half of the draft's
sentence ("so it is not a knockdown of the gene") is the record's surviving kind
2 rule and should be kept; only the protein contrast goes.

Do not reinstate the contrast from the record's note. The note scopes its finding
as *not found by those reads and those searches*, not as an absence over the
paper, and a note is not citable either way.

### `ANM-099` — an unchanged band, not an absence

**Draft, :495–497**

> That protein is specifically raised in the
> mutants and absent from wild-type siblings [@hewamadduma2013tardbplsplicing].

**Claim as it now reads**

> ...makes a full-length protein that is specifically raised in the mutants,
> **while the band of the same apparent mass in wild-type siblings is the ordinary
> Tardbp protein and does not move when those embryos are given the antisense
> reagent against that second locus**, so a splice isoform of a second gene masks
> what should have been a null.

**Verdict: now wrong, and it is the hazardous reading.** "Absent from wild-type
siblings" is not on the line. A blot that shows nothing at a given mass and a
blot that shows a second protein at that mass look the same, which is the
record's reason for refusing the word, and its new note forbids the sentence: *"no chapter sentence may say the full-length form is
missing from wild types."*

**Minimal replacement:** *That protein is specifically raised in the mutants. The
band of the same apparent mass in wild-type siblings is the ordinary Tardbp
protein, and it does not move when those embryos are given the antisense reagent
against the second locus.*

Note the wording the record chose and why: "given the antisense reagent" rather
than "when the novel isoform is knocked down", because `ANM-100` records that the
reagent is not isoform-restricted. The draft's own next paragraph says that, so
the two will agree once the sentence is fixed.

---

# Part 2 — the removed verbatim span: neither draft carries it

**Result: clean. Neither draft reproduces the span, and neither does the chapter.**

What was removed: an eight-word run of the cited line of `ANM-062`'s source —
the phrase in which those authors rank the eMIC domain — stood inside that
record's `claim:` field as a marked, attributed quotation until `e1660ce`. It is
not reproduced in this report, because no record holds it any more and this file
is not a place to reintroduce it. The claim now reports the ranking and
attributes it without the phrase.

Why no gate can see it: `check_claim_echo.py` compares a claim against the stored
`evidence.quote`, and this record's stored quote is a **different span of the
same line**. The removed run was never inside the quote, so the gate had nothing
to match it against. It reports 0 reusing claims and will keep reporting 0.

What I ran, on the raw draft files:

1. **Newline-collapsed, case-insensitive search** for the two distinctive words
   of the span across each whole file with line breaks removed, since both drafts
   are hard-wrapped and a line-based `grep` would miss a span broken across two
   lines. **Zero occurrences of either word in either draft, and none in
   `chapters/02-animals.qmd`.**
2. **Shingle of the removed span against each draft** at 3, 4, 5, 6, 7 and 8
   words, after stripping HTML comments and citation keys and normalising case
   and punctuation. Tree draft: longest shared run **3 words**, a generic
   preposition-joined fragment inside its own "principal regulator of neural
   splicing rather than a marginal one". Worked-cases draft: longest shared run
   **0 words**.

Three words is below this project's measured eight-word threshold and below six.
The drafts are clean on this and so is the chapter.

**Why they are clean, which is worth recording.** This was not luck. The tree
draft's placement comment at `:379–382` says in terms: *"`ANM-062`'s claim embeds
its paper's own eight-word summary phrase; the prose gives the counts instead and
does not reproduce the phrase."* The writer saw the hazard in the record it was
handed and wrote around it. That is the only reason the span did not reach book
prose, since no gate would have stopped it.

**One standing consequence.** The record's note now forbids reintroducing the
phrase, and that note is where the prohibition lives — which means a writer who
reads only the digest will not see it. The replacement sentence a future pass
should use is the claim's own attribution clause, given under `ANM-062` in Part 1
above.

---

# Part 3 — the three new records

## `ANM-115` — the cephalopod independence relation

This record carries, on cited lines of one document, the 2021 adaptive paper's
own four-name byline and the complete ten-name author list that the **same
paper's own reference list** prints for the 2017 trade-off paper at the centre of
the dispute, with three of the four byline name strings standing in those ten; and
that the same paper's data section gives that 2017 study as the citation for
sequencing data it reuses.

What is citable from it is **the printed names and their printed positions**. The
step from a name string printed in two places to one person, and therefore the
non-independence itself, is marked SCHEMA kind 3 — this project's inference, which
the chapter owns in its own voice or does not write.

### The tree draft's three byline sentences, at :290–296

> The adaptive side and the prevalence survey are not two separate parties. Two of
> the four names on the adaptive paper's byline also stand on the squid prevalence
> study. That is read from the author lists this project records rather than from
> either document. The author list of the comparative survey held here as an
> abstract is not in this project's records at all, so no comparison with that
> byline is possible. The nonadaptive side's byline shares no name string with
> either of the other two.

**Fact 1 — "Two of the four names ... also stand on the squid prevalence study."**
**`ANM-115` does not license this.** It compares the 2021 byline with the **2017**
paper, not with the 2015 squid paper. The sentence is still correct — I checked
the two `source.authors` fields and the overlap is two name strings — and it
stays what it is: the book's own voice, computed from this project's own records,
not citable. Leave it as it is.

**Fact 2 — "The author list of the comparative survey ... is not in this project's
records at all, so no comparison with that byline is possible."** **Now wrong,
and `ANM-115` is what falsifies it.** The `source.authors` field of that
abstract-only record is still the literal `RESOLVE_FROM_DOI`, so the first half of
the sentence is true of *that field*. But the ten-name list is now inside a
claim, read off the 2021 paper's own reference entry, and the abstract-only
record's note now says so too. The comparison is not merely possible; it is the
strongest non-independence in the dispute and it is citable.

**This is the one sentence `ANM-115` licenses as citable prose.** Minimal
replacement, with the kind 3 step owned in the book's voice as the record
requires:

> The 2021 paper's own reference list prints the full ten-name author list of the
> 2017 paper it defends, and three of the 2021 paper's four byline names stand in
> those ten [@shoshan2021adaptiverecoding]. It also reuses sequencing data for
> which that 2017 study is the citation it gives
> [@shoshan2021adaptiverecoding]. Reading a repeated name string as one person is
> this book's judgement and not either paper's, and on it the defence of the
> trade-off reading is not independent of the paper under attack.

**Fact 3 — "The nonadaptive side's byline shares no name string with either of the
other two."** Still correct, and it stays the book's own voice. **`ANM-115` does
not extend it.** Its claim says only that the reference entry prints a complete
ten-name list and names three of those ten with their positions; the ten names
themselves are enumerated in the record's **note**, and a note is not citable. So
"no name string in common with the 2017 list either" is checkable by a reviewer
and not writable behind a citation. Leave the sentence at "either of the other
two".

**One structural requirement the record imposes on this section.** `ANM-115`'s
note forbids *"presenting `ANM-050`, `ANM-074` and `ANM-052` as three independent
positions."* The draft does not call them independent, but it does present the
three in turn as separate voices while telling the reader that the authorship
comparison cannot be made. Once Fact 2 is replaced, the section satisfies
the rule. Without that replacement it does not, because the sentence it carries
instead asserts the opposite.

## `ANM-116` — the methodological caveat

A claim of its own, on four Methods lines of the 65-species survey: that the
survey's two frequency measurements are not equally comparable between species,
because the two are counted off different read classes and only the retention
estimate is expected to shift appreciably with the efficiency of poly(A)
selection; plus the depth equalisation, which is in the claim and not only the
note.

**Neither draft carries any part of this, because no record held it when they
were written.** It is not a correction to a draft sentence; it is a scope clause
now available.

Where it belongs: beside the tree draft's `:58–61` sentence, "That survey also
found intron retention the commoner event in every species but one", and beside
the `:86–96` retention-architecture paragraph. The chapter needs it most at the
first, because that ordering is the sentence chapter 3 appears to contradict.

**The limit on using it, which both `ANM-116` and `ANM-037` now state in the same
words.** The caveat is scoped by its line to comparisons *between* species among
the retention frequencies. The draft's sentence is a *within*-species ordering
repeated across species, and carrying the caveat onto it is a further step. That
step is marked kind 3 on `ANM-037`: **the chapter may carry the caveat in the
book's own voice and may not attribute the bridge to either paper.** So:

- the caveat itself, cited to `ANM-116`: *Those authors warn that setting their
  retention frequencies against each other across species carries more
  variability out of the way the libraries were made than doing the same with
  their skipping frequencies, since only the retention estimate is expected to
  shift appreciably with how efficiently poly(A) selection ran.* That follows the
  claim's wording, not the stored quote's; the quote's own phrase for the source
  of the variability is a different one and the prose should not reach for it.
- the bridge, in the book's own voice and with no citation: *The ordering in each
  species sets the more fragile of the two estimators against the sturdier one.*

`ANM-116` also carries a kind 2 rule that no chapter sentence may set the two
frequency classes side by side as equally comparable between species without the
caveat. Neither draft does that today, so this is a constraint on the merge rather
than a defect in either.

## `ANM-117` — chapter 2 against chapter 3 on class balance

The claim: the survey behind chapter 2's class ordering cites, as an instance of
the evidence type its own explanation is about, the survey that chapter 3's
class-balance records rest on. Its authors explain the disagreement with the older
picture by saying retained introns sit in weakly expressed transcripts and escape
detection, particularly in expressed-sequence-tag work, for which they cite three
studies; their own reference list resolves the first of the three to a
cross-kingdom expressed-sequence survey.

I confirmed the other end of that identification independently: chapter 3's
`#sec-class-balance` at `chapters/03-plants-fungi-other.qmd:84` is written from
`PFO-426` and `PFO-427`, both on `PMC2397502` under the bibkey
`mcguire2008crosskingdom`, which is the document `ANM-117` names.

### Where `ANM-117` should be used

**1. At tree draft `:62–64`, immediately after the detection-explanation
sentences.** The draft already says *"They place that effect particularly in the
earlier studies built on expressed sequence tags"* and stops there. `ANM-117`
licenses the next sentence, which is the one that disarms the cross-chapter
conflict:

> The first of the studies they cite for that is the cross-kingdom
> expressed-sequence survey that @sec-class-balance is written from
> [@graubove2018exonskipping].

**2. At tree draft `:164–168`**, the sponge comparator, which is where the draft
already notices the tension and has nothing to resolve it with:

> The comparator half of that reading is that skipping leads the mix in
> bilaterians. It sits awkwardly beside the 65-species survey, where retention was
> the commoner event in all but one species [@graubove2018exonskipping].

"Sits awkwardly" is the book shrugging. `ANM-117` is what lets that paragraph say
what the relation actually is. The kind 2 rule it carries requires **a scope
clause naming each chapter's own evidence type** here and wherever
`@sec-animal-tree` states the ordering: chapter 2's is from RNA-seq, chapter 3's
from expressed-sequence and cDNA alignments. Neither chapter may say the other is
wrong and neither may average them. That is the standing ruling in
`research/AGENT-BRIEFS.md` for an apparent contradiction that turns out to be two
different quantities.

**3. It resolves the tree draft's final callout item, `:706–717`.** That item
reports the conflict, says *"Neither chapter acknowledges the other"*, and closes
*"This needs a ruling, and probably a record stating that the two surveys'
inclusion rules differ."* **The record now exists** for the half that is
anchorable inside chapter 2's own document, and the ruling it asks for is in the
record's note. That callout item should be rewritten from an open request to a
pointer at `ANM-117`, with a cross-reference to `@sec-class-balance` added to the
prose.

**What `ANM-117` does not say, and no chapter sentence may make it say.** It does
not say which difference between the two surveys reverses the ordering, and no
line in that paper does. Everything on the expressed-sequence side — element
eligibility, the unspliced-EST inclusion choice, what counts as an event,
per-organism depth — is unwritten, belongs in
`research/03-plants-fungi-other.yml`, and needs a reciprocal note on `PFO-427`.
It also does not say the two surveys contradict each other; the kind 3 reading it
carries is the weaker and more useful one, that the two are **not two independent
measurements of one quantity**, because one cites the other as the evidence type
whose detection limits it is explaining.

---

# Part 4 — the two animal-subset figures

**The two figures are both in the tree draft, at `:103–106`.** The worked-cases
draft carries no animal-subset figure; the corrections hand-back's sentence
naming both files is loose on this point.

> In that survey the share of such exons was greater
> among skipped exons than among unskipped ones in 20 of the 23 animal species with
> enough events to test [@graubove2018exonskipping]. Skipped exons were at least
> half frame-preserving in 15 of those 23 [@graubove2018exonskipping].

**Verdict on the two figures themselves: still correct, and they may stay exactly
as written.** Both are in `ANM-038`'s claim, both re-counted from its cited line,
and both carry the claim's own scope, "with enough events to test". The review's
own finding is that the record scopes them correctly.

**And the sentence glossing them, `:106–108`, is also still correct:**

> That
> denominator is the animal species with enough events to test, not the survey's
> whole animal sample.

**Still correct, and it should be left alone.** I expected to condemn this one
and it holds up. It restates `ANM-038`'s note almost exactly — that note says the
23 are *not every animal in the 65-species survey* — it carries no citation, so
it is not putting a legend-anchored fact behind one, and nothing the corrections
pass did touches `ANM-037` or `ANM-038`. There is a reading on which "not the
survey's whole animal sample" implies a known whole animal sample, but the
record's own note uses the same construction, and a replacement would have to go
further than any record does.

**What the chapter may not say, and this is the part that matters.** Nothing
anywhere supports counting the animals out of the 65, or restricting the
all-but-one retention result to animals. Three reasons, and the third is why no
prose may assert the absence either:

- the floor restriction behind the 23 is in a figure legend and nowhere in the
  body, so SCHEMA bars it from becoming a claim at all — review remark R2 says so
  in terms, and adds that the claim's own qualifier "with enough events to test"
  comes from the same legend, which makes this the mildest instance of that
  pattern rather than a clean anchor;
- the Methods give only the 65-eukaryote total and send the reader to a
  supplementary figure this corpus does not hold;
- that 23 is the **only** animal count anywhere in that document is the
  **review's** grep, and the corrections pass states plainly that it did not
  re-run it. So the chapter may not write "how many animals the survey covers is
  not stated", because that is an absence this project has not established to its
  own standard. It may only decline to give a number, which is what the draft
  does.

**The one sentence here that is now wrong is the restatement at `:452–455`.**

> The
> frame-preserving signature of the conserved minority has been measured across
> animals as well as in one nematode, in 20 of 23 animal species
> [@graubove2018exonskipping], which @sec-animal-tree sets out.

**Now wrong.** This restates the figure with the floor scope dropped entirely and
adds "across animals", so a reader meeting it here is told the survey measured 23
animals and that this is an animal-wide result. **Minimal replacement:**

> The frame-preserving signature of the conserved minority has been measured in
> more animals than one nematode: in 20 of the 23 animal species where that
> survey could run the test [@graubove2018exonskipping], which @sec-animal-tree
> sets out.

The same defect sits in the draft's own callout at `:703` and needs the same fix.

**And the draft's "most useful promotion" entry, `:536–540`, is now wrong.** It
reads:

> `ANM-037` and `ANM-038`, kind 1: how many of the 65 species are animals is in
> no claim. The draft says "the survey's whole animal sample" and gives no
> number. **This is the most useful promotion in the block**, because two
> denominators in this section are animal subsets of an unstated total.

Both the review and the corrections pass settle this in the negative: **the animal
subtotal is not in the paper and cannot be promoted.** The entry should be
rewritten to say that the figure does not exist in the source, that 23 is the
floor-restricted set and not a subtotal, and that no sentence may count the
animals out of the 65 or restrict the all-but-one retention result to animals. `ANM-037` and `ANM-038` are right as they stand and
the corrections pass deliberately changed neither.

---

# Part 5 — note-level changes that bear on a draft sentence

Nine records changed at the note and nowhere else, and four of the twelve
claim-level records also gained rules in their notes. A note tells a writer what a
claim may not be made to say, and the drafts never saw these. Listed only where a
draft sentence or a draft callout entry is affected; the shared-anchor
declarations on `ANM-036`, `ANM-052` and `ANM-053` change nothing in either draft.

### `ANM-071`, kind 2 — the rule the tree draft breaks

*"No chapter sentence may say the pattern failed in the unicellular holozoans as
a whole."* Tree draft `:89–90` says exactly that. Already counted under Part 1;
repeated here because it is the only case where a note alone would have condemned
a sentence the claim diff also condemns.

### `ANM-072`, kind 1 — the rule behind the Part 1 verdict

*"No chapter sentence may present the detection argument as a measured result."*
Tree draft `:64–66`. Already counted.

### `ANM-085`, kind 1 — a figure the chapter may no longer give at all

The note now states that the two lines carrying the shared-region reagent's
figure put it over **different denominators**, one of them a figure legend, and
concludes: *"SCHEMA bars a legend as a sole anchor, so no chapter sentence may
give a figure for the shared-region reagent at all."*

**This falsifies a worked-cases callout entry.** Its "Records needed" list says:

> **ANM-085**: dsRNA against the region common to both isoforms arrested more
> than 80 per cent of larvae as prepupae too, so the isoform-specific phenotypes
> are not milder versions of a shared one. This strengthens the case and could
> not be written.

The *qualitative* half survives and is now in the note in a form the chapter can
use — that the shared-region reagent also left most treated animals stuck as
prepupae, so the isoform-specific phenotypes are not milder versions of a shared
one. The *figure* is now forbidden outright, so the entry must stop presenting it
as a promotable kind 1 fact. Rewrite it as: the qualitative point stands and the
per cent does not, because the two lines disagree on its base and one of them is a
legend.

### `ANM-084`, kind 1 and `ANM-085`'s claim — a number that is now citable

`ANM-084` now cites the line its own survivor hedge rests on, and the fifth of
larvae that died before burrowing is **now inside `ANM-085`'s claim**. The
worked-cases "Records needed" entry

> **ANM-084**: about a fifth of larvae fed either isoform-specific dsRNA died
> before burrowing, so the prepupal counts are over survivors. The claim's own
> "that survived to burrow" carries the hedge but not the number.

is **partly** answered. The number is citable now, via `ANM-085`'s claim — but
that claim gives it only as the fifth dead before reaching the soil, with no
statement that the figure covers **either** reagent. The either-reagent scope is
still note-only, on both `ANM-084` and `ANM-085`. So the entry should be
rewritten rather than crossed off: the number is writable for this experiment,
and a sentence that applies it to both isoform-specific reagents still is not.
The draft's prose at `:328–330` keeps the claim's hedge and is still correct.

### `ANM-075`, kind 1 — a statement about this file that was false twice

The old note said the turtle records are chapter 2's only records from a
vertebrate that is not a mammal. The corrected note says they are chapter 2's only
records from a **reptile**, names seven zebrafish records and a survey covering
four mammal species **and a bird**, and adds: *"No chapter sentence may call the
turtle chapter 2's only non-mammalian vertebrate."*

**Neither draft says that, so nothing is wrong.** One sentence sits close to the
line and should be tightened before it drifts — worked-cases `:429–431`:

> The experimental vertebrate in this chapter has been the mouse. Three zebrafish
> studies add isoform-resolved cases from a second vertebrate.

"A second vertebrate" is defensible as *second experimental* vertebrate, since the
turtle is explicitly a measurement and the bird sits inside a survey. It is
defensible only on that reading, and the merged chapter will hold mouse, human,
zebrafish, turtle and a bird. **Suggested tightening:** *Three zebrafish studies
add isoform-resolved cases from a second experimental vertebrate.*

### `ANM-053`, kind 1 — a fact that qualifies how the draft frames the rejection

Not only an anchor declaration. The note adds that the claim's third clause — the
later paper turning down the conclusion rather than the finding — sits on a line
the record had not cited, which is why `lines:` is widened; **and** that the line
the record *did* cite ends by allowing that the nonadaptive mechanism could
account for the very results it has just reported.

**Bearing on tree draft `:284–287`:**

> It states that its own extended analysis
> reproduces the finding that restorative sites are both commoner and more heavily
> edited [@shoshan2021adaptiverecoding]. What it rejects is the conclusion drawn
> from that finding rather than the finding itself [@shoshan2021adaptiverecoding].

**Still correct, and now properly anchored** — the claim did not change, and the
sentence is what the newly cited line says. But the paper's position is more
hedged than the flat "What it rejects is" conveys, and the hedge is now a kind 1
fact in the record. The paragraph may carry it, cited: *the same paper allows
elsewhere that the nonadaptive mechanism could account for its own results.* That
would make the draft's "The dispute is recorded here and not resolved" land on
evidence instead of on reticence.

### `ANM-050` and `ANM-074` — the dispute's two rewritten notes

`ANM-050` gained the misfiled trade-off sentence, with its kind 2 rule: *no
chapter sentence may state the trade-off as established*. The tree draft already
obeys this — `:242–246` attributes the trade-off to those authors and `:265–269`
contests it — so nothing changes. It also gained the `ANM-115` cross-reference,
which is Part 3's business.

`ANM-074`'s note had asserted that no reply by the trade-off paper's authors can
be read from this corpus. That was false and is replaced. The replacement records
two things a chapter might want and **neither is citable**, because both sit in a
note:

- that the adaptive reply **grants** the slower-mutation observation this record
  disputes the reading of, and controls for it by taking its mutation rates from
  adenosines well away from any detected protein-changing site;
- that a search of that reply found no occurrence of the ascertainment-bias
  argument being taken up — scoped in the note as a limit on those reads and that
  search, **never as an absence**.

The tree draft's dispute section does not claim either, so no sentence is wrong.
Both are kind 1 facts about a paper, so both are promotable, and the first is the
more valuable: it would let `:265–269` say what the reply did with the critique
rather than leaving the critique hanging. **Add both to the chapter's
"Records needed" list.** Until a record exists, the chapter must not write the
negative half in any form, and must not convert "not found by this search" into
"the reply ignores it".

### `ANM-066`, deletion — nothing to repair

The misfiled trade-off sentence was deleted from this record's note and moved to
`ANM-050`. Neither draft had used it: the tree draft's vertebrate-organ paragraph
at `:439–452` carries no trade-off sentence. Confirmed by reading the paragraph.

### `ANM-037`, kind 1 and kind 3 — the caveat and its bridge

Covered under `ANM-116` in Part 3. The kind 1 half is promoted and citable; the
kind 3 bridge is the book's own and must not be attributed.

### `ANM-062`, `ANM-093`, `ANM-095`, `ANM-097`, `ANM-099`

Each gained a note stating what its line does and does not say, and in four cases
a rule forbidding the sentence the draft wrote. All four are counted in Part 1.
`ANM-097`'s note additionally names the four lines its protein search reached, so
that no later pass goes looking — useful, and not citable.

---

# Part 6 — the three merge decisions

## Decision 1 — the chapter's opening inclusion test

**The brief's premise is wrong on the records, and the answer changes because of
it.** The brief says not one of the seventy records ties an isoform difference to
a phenotype. I tallied the `tier:` field of all 70:

- **For bucket A (`ANM-036`–`ANM-074`, the tree draft's 39) the premise holds
  exactly.** Not one of those 39 is a perturbation with a phenotype. They are
  prevalence surveys, frame-divisibility tests, editome censuses, byline
  comparisons, a method benchmark and the authors' own interpretations of them.
- **For the 70 it is false.** Eight of bucket B's 31 carry a
  perturbation-with-phenotype tier, and **seven of those eight tie an isoform
  difference to a phenotype**: six tiered *isoform-specific perturbation with
  phenotype* (`ANM-082`, `ANM-084`, `ANM-085`, `ANM-095`, `ANM-096`, `ANM-101`)
  and one *isoform-ratio perturbation with phenotype* (`ANM-098`). The eighth,
  `ANM-105`, is tiered *gene-level* perturbation with phenotype, which is exactly
  why the worked-cases draft writes it defensively. `ANM-096` is the reciprocal
  cross-rescue that draft rightly calls the strongest isoform-specificity design
  in the chapter's records.
- The remaining 23 of bucket B do not meet the test, in several different ways:
  the six turtle records are a measurement with no phenotype and no perturbation,
  two records are perturbations with **no** detected phenotype (`ANM-083`,
  `ANM-087`), one is an adhesion difference in a cell line with no organismal
  phenotype (`ANM-094`), one is a correlation with a phenotype and no perturbation
  (`ANM-102`), one is a reporter in cultured cells (`ANM-104`), and the rest are
  inventories, censuses, regulator perturbations read out as splicing, and the
  authors' own statements about their reagents and sample sizes.

So the opening's test is not stranded. It survives, satisfied by the chapter's
existing cases and by seven of the new worked cases. What fails is its claim to be
the chapter's **inclusion rule**: all 39 of bucket A fail it and 23 of bucket B's
31 fail it, so 62 of the 70 records arriving in the chapter are there for a
different reason than the opening gives.

**What the opening should say instead.** Keep the test and add the other two kinds
of evidence the chapter now holds. Replacing the third sentence of the opening
(`chapters/02-animals.qmd:17–19`):

> The cases this chapter works through are ones where someone tied an isoform
> difference to a phenotype, because those are the cases that carry weight. Set
> beside them are two other kinds of evidence: surveys that measure how much of
> this biology exists across the animal tree, and measurements that stop short of
> the tie and are here for what they bound.

**And the paired sentence must be narrowed. Both drafts give its line as `:889`;
it is now `chapters/02-animals.qmd:961`** — the drafts' line references are stale
by roughly seventy lines because the chapter has grown since the handback was
written. It reads "Every case earlier in this chapter comes from the second
group", the second group being the switch-like, frame-preserving and conserved
minority. **Narrowing it to "the worked cases" is still too strong**, for the
reason both drafts' own contradiction lists give: `ANM-083` is an
isoform-restricted knockdown with no detected phenotype, the turtle is correlative
and its own authors call it a hypothesis needing functional testing, and the
thermosensitive-intron case is a natural correlation with no perturbation.
Minimal repair:

> Most of the cases this chapter works through were chosen from the second group.
> The surveys and the correlative measurements in it were not, and two of the
> perturbation cases test how well the grouping holds.

Both drafts also report, independently and correctly, that frame preservation and
conservation are not the same axis, and that three records cut across the
"conserved" half of that sentence. That is a separate repair to the same
paragraph and is the chapter owner's call.

## Decision 2 — the closing-paragraph collision

**The worked-cases draft's landing order is right and the phrase it names is the
right phrase. I confirm it, with one correction and one addition.**

What it proposes, at its "Merge collisions" callout: its three sentences close the
chapter's existing closing paragraph; the tree draft's paragraph then follows as
its own paragraph; and the tree draft's opening phrase becomes "The
mix-versus-amount distinction has an evolutionary counterpart".

Confirmed, and here is why the phrase change is not optional. The chapter's
closing paragraph names the mix-versus-amount distinction and ends *"whether the
mix changing is what did the work"* (`chapters/02-animals.qmd:965–974`, not
`:893–902` as the tree draft says). The worked-cases sentences then introduce a
**second** distinction, between isoform count and functional repertoire. The tree
draft's "That distinction" would then take the nearer antecedent and point at the
wrong one. Naming it closes that off.

**Correction: keep the tree draft's second clause.** Its opening sentence is
"That distinction has an evolutionary counterpart, and the 65-species survey
closes on it." The replacement is to the first clause only; the second clause
carries the attribution and must stay.

**Why this order and not the other.** Landing the tree paragraph first would let
"That distinction" stand unchanged — but it would strand the worked-cases
opener, "A nearer question has an answer in this chapter", which only works
immediately after the question sentence. So each order costs exactly one phrase
change. The tie is broken by what ends the chapter: under the proposed order the
last words are the tree paragraph's provenance disclosure about reconstruction
nodes; under the reverse they are *"Isoform number is therefore not a measure of
functional repertoire, at one locus and one property"*, which is the sharper
close and answers the question the paragraph asks. **On balance I still confirm
the worked-cases order**, because its sentences were written to sit inside the
existing paragraph and moving them breaks the "nearer question" link, and because
the tree paragraph's deep-time material reads better as a separate paragraph than
as the chapter's final clause. The weak ending is worth one more sentence from
whoever lands it.

**Addition: there is a third collision and the worked-cases note does not name
it.** Both drafts target the same gap in `#sec-sexdet-fly`:

- the worked-cases draft replaces a sentence under `### The memory sits elsewhere
  in other insects` (`chapters/02-animals.qmd:366`) and then inserts **four new
  `###` sections** after that subsection and before `## Sex determination in
  humans` (`:389`) — the two beetle sections, the termite section and the
  horn-primary section. Its own comments say "three" in one placement note and
  "last of the four" in another; four is right;
- the tree draft inserts a new **`##`** section, "An ancient programme acting on
  new targets", in the same gap.

If the tree draft's `##` lands first, the worked-cases' four `###` sections fall
underneath it and become subsections of the ancient-programme section instead of
the sex-determination cascade. **The worked-cases `###` sections must land
first.** Both drafts' line references for this gap are stale as well: the
subsection runs `:366–388`, not `:366–368`.

The drafts' other destinations do not collide. Checked each: the tree draft's
"Isoform identity without splice-site choice" lands at `:917/:918`, the
worked-cases' turtle section before `:899`, its receptor section in `:853–877`,
and its *period* section in `:889–899`.

## Decision 3 — the first-draft callout's abstract-only count

**`NN` is forty-two, of 114 cited sources.** It opens the sentence, so spell it
out.

Counted from the `@keys` in each draft's prose with HTML comments stripped, unioned
with the chapter's own citation keys, then resolved against `research/02-animals.yml`
— not from the record id range, since a bucket may cite a source the chapter
already holds:

| | sources | abstract-only |
|---|---|---|
| `chapters/02-animals.qmd` today | 89 | **38** |
| tree draft adds | +13, 13 new | **+3** |
| worked-cases draft adds | +13, 12 new | **+1** |
| **merged** | **114** | **42** |

The chapter's current "Thirty-eight" is exact. The handback's "38 of the 87
sources" undercounts the denominator; the chapter cites 89 today. The three
abstract-only sources the tree draft adds are the comparative coleoid editing
survey and the two 2012 comparative organ-transcriptome surveys; the one the
worked-cases draft adds is the beetle-horn paper it cites defensively. No bibkey
in the file carries both `abstract_only` and `full_text` records, so there is no
double count.

A detail worth having: **after the merge, all 42 of the file's abstract-only
sources are cited**, and so are all five of its preprints. The callout's figure
and the file's figure converge for the first time.

**Preprints: five sources, and the callout's sentence about them needs rewriting
on two counts, not one.**

- Already in the chapter: three — two Dscam1 papers and one clustered-protocadherin
  paper. So the existing wording, "Several Dscam1 records are anchored on the
  authors' own preprints", already mis-describes one of the three.
- The tree draft adds the long-read benchmark, a whole source read as a preprint,
  which its revision already names.
- The worked-cases draft adds the dung-beetle paper, and this one is a different
  shape: the bibkey is shared by three records and **only one of them carries
  `preprint: true`**. The journal version is the cited work; what is reachable
  only in the preprint is the supplementary table holding that study's sample
  sizes. The draft describes this correctly in its prose and in its contradiction
  6.

**Suggested callout sentence:** *Five of its sources were read as preprints
because no full text of the journal version exists in this book's corpus, among
them two of the Dscam1 papers, the clustered-protocadherin work and the long-read
benchmark in @sec-animal-tree; and one dung-beetle sample-size table is reachable
only in the preprint of a paper cited here in its journal version.*

That last clause also wants the `research/ALLOCATION.md` row the worked-cases
draft reports missing, and the one-bibkey-two-versions bibliography repair the
corrections hand-back lists as owed.

---

# Part 7 — other things the merge should carry

Not asked for, found while checking, and each is a sentence or an entry rather
than a record.

1. **The corrections hand-back miscounts its own new ids.** Its closing section
   says "The two new ids sit above the file's current maximum, `ANM-114` ...
   `ANM-115` and `ANM-116` are allocated on top of it". Three were written. The
   file is correct — `ANM-115`, `ANM-116` and `ANM-117` all exist and none
   collides — so this is a defect in the hand-back's prose only. Flagged so
   nobody reconciles the file down to two.
2. **`ANM-085`'s note contradicts `ANM-085`'s claim**, as set out in Part 1. The
   claim governs; the note's stale sentence should be dropped by whoever next
   touches that record.
3. **Both drafts' line references into `chapters/02-animals.qmd` are stale** by
   roughly seventy lines at the closing paragraph and twenty at the subsection
   boundaries. Whoever lands them should re-derive every `GOES:` target rather
   than trusting a number. Current values for the three contested points are in
   Part 6.
4. **Neither draft reuses a stored quote, and nor does this report.** Shingled
   both drafts' prose and every blockquoted or italicised replacement wording in
   this file against all 3,428 `evidence.quote` fields in `research/*.yml`, at six
   and at eight words. **At eight words: zero overlaps, everywhere.** At six, the
   drafts have one apiece and both are unavoidable — a five-family protein list in
   the tree draft against `ANM-070`'s quote, and a generic order-of-magnitude
   phrase in the worked-cases draft against `ANM-076`'s. This confirms the
   worked-cases draft's own self-report at its `:18–21`, which claimed zero at
   eight words. My own replacement wordings return zero at both lengths.
5. **The tree draft's `ANM-049` "Records needed" entry survives unchanged.** It
   says the data-reuse half of that byline finding "is not writable without a
   record". `ANM-115`'s data-reuse clause is about the **2017** study's data, not
   the squid study's, so the entry is still owed a record and should not be
   crossed off against `ANM-115`.
6. **Four records the corrections pass did not reach already carry draft
   sentences, and two of those matter.** The pass listed eleven note-level
   amendments it stopped short of; I checked the four it flagged as the sharpest
   against what the drafts already wrote.
   - **`ANM-047` is the one to take first.** The tree draft at `:144–147` gives
     three figures from it — 513 events over 500 transcripts, 1.8 per cent of
     events, 1.0 per cent of transcripts — and the review calls this the sharpest
     of the five untouched line widenings, because the record cites one bare table
     row and both denominators are in the table header on a different line. Those
     three draft figures are therefore resting on an anchor that does not carry
     their denominators, and the widening is still owed.
   - **`ANM-043`.** The tree draft's own "Records needed" entry calls that
     record's classifier training figures "kind 1 and promotable". The review
     found the paper gives its training set as 24 species in the body and 22 in a
     figure legend, and the corrections pass did not fix the note. So a later pass
     that promotes "24 eukaryotes" lands a number the source itself contradicts.
     The entry should say so before anyone acts on it.
   - **`ANM-058` and `ANM-070`** are the two kind misfilings — both file this
     project's own judgement as kind 1 — and neither draft writes the misfiled
     material, so nothing is wrong today. The corrections pass is right that a
     promotion pass sent at either will come back empty.

---

# What a next pass is owed

In the order that matters for the merge.

1. The **fourteen sentence repairs**: twelve in Part 1, one in Part 3
   (`ANM-115`) and one in Part 4 (the dropped floor scope, which recurs in the
   draft's own callout). Each has its minimal replacement wording given, in the
   book's voice, written from the claim and not from either hand-back. None
   requires reading a source. The two understated sentences in Part 1 are
   optional and come next.
2. The **one licensed addition** from `ANM-115` (Part 3) and the **three
   placements** of `ANM-117` (Part 3), which together close the
   chapter-2-against-chapter-3 callout item.
3. The **scope clause** from `ANM-116` beside the retention-ordering sentence,
   with the bridge in the book's own voice and not attributed.
4. The **three merge decisions** in Part 6, in that order: opening clause,
   `###`-before-`##` landing, then the closing paragraph.
5. **Records still owed**, added to the drafts' own lists: the adaptive reply's
   handling of the slower-mutation observation (`ANM-074`'s note, kind 1,
   promotable and load-bearing); the expressed-sequence side of the class-balance
   comparison, which belongs in `research/03-plants-fungi-other.yml` with a
   reciprocal note on `PFO-427`; and the eleven note-level amendments and five
   line widenings the corrections pass reported it did not reach.
