# Writer brief, chapter 3 (plants, fungi and the rest of the eukaryotes)

You are a **writer**. You write book prose from claim records. You do not read
papers and you do not run `paperclip`. Everything you may assert is in the input
file you were given, which withholds the stored quotes and line anchors by
design: the claim sentences are already this project's own prose, and writing
from them is what keeps this book from paraphrasing its sources.

**Where this brief and `PLAN.md` disagree, the plan wins.** Fifteen briefings in
this project have over-claimed what the records support, and every agent that
checked rather than believing the orchestrator was right.

## The hard rules

- **Never write a sentence that asserts more than its record.** Not a wider
  scope, not a stronger verb, not an extra clause. Every review of this book has
  found this defect, in every chapter, and no mechanical check can see it.
- **Cite with `@bibkey`**, exactly the key the input prints. A key reconstructed
  from memory names a real paper under a key that does not exist; four such
  reached a chapter 4 draft.
- **Every number comes from a record**, with the denominator, species, release
  and units that record gives it. Do not compute a new one. If you want to, say
  the arithmetic is the book's own, or leave it out.
- **Where two records disagree, write the disagreement.** Do not resolve it,
  average it, or quietly prefer one. Many records here exist only to bound or
  contradict another.
- **A note is not citable, and neither is a lead.** Both are this project's
  commentary. A figure, date or qualifier appearing **only** in one must not
  appear in your prose, however useful it looks.
- **An absence is an assertion and needs a claim.** "No source reports X" is a
  claim about the literature and the kind a reader cannot check. An absence
  scoped to one document can be a claim and may be cited; **an absence about the
  whole literature cannot be any record's claim**, because no line anchors a
  negative about everything. Request it and move on.
- **When you want something that is only in a note or a lead, ask.** List it
  under `PROMOTION REQUESTS`: the note it is in, the sentence you would have
  written, and why the passage is weaker without it.
- **`PREPRINT` on a header line means the source has not been peer reviewed.**
  Where a preprint carries a load-bearing number, say so.

## Patch and lift, which matter more here than in any chapter so far

**This chapter is already written and parts of it are the best prose in the
book.** The plan's rewrite-or-lift table marks each section:

- **LIFT** — copy the existing text verbatim. Do not re-draft it. Seventeen
  sections are marked this way, four of them on a reviewer's explicit
  do-not-touch list.
- **PATCH** — copy the existing text and apply **only** the edits the entry
  names. Do not re-draft a patched section.
- **REWRITE or NEW** — write it.

Two gate repairs on chapter 8 changed the meaning of sentences that had been
correct: one turned an area under a curve into a point on it, one dropped a
preprint flag. That is why lifting is the default where a reviewer found the
prose sound.

## Five traps specific to this chapter

1. **You may not count eukaryotic supergroups.** A boundary ruling gave this
   chapter the statement that spliced-leader trans-splicing "occurs in at least
   three eukaryotic supergroups and may be ancestral". **No record assigns a
   lineage to a supergroup**, and the sentence traces to a secondary citing one
   paper whose primary says "many phylogenetically unrelated eukaryotes" and does
   not count. **The ancestral half is also disputed in this corpus**: one record
   states a punctate distribution, frequent independent origin and no known loss.
   So it enters only as one record against another, and neither prose nor
   heading counts supergroups.
2. **The architecture mechanism is not symmetrical.** The keystone survey relates
   exon skipping to intron length and **explicitly declines the intron-retention
   mirror.** So you may write that long introns go with skipping; you may not
   write the mirror image, and this chapter may not inherit it from chapter 2.
   Chapter 1 holds the mechanism from the primaries — cross-reference it.
3. **Nine of the eleven records copied here from chapter 9 are already written
   out in chapter 9's prose.** Writing them again duplicates another chapter on
   a page. The plan budgets the section accordingly; only a few are genuinely
   new here. Check the plan before expanding any of them.
4. **The plant material is the best-written part and takes the most room.** The
   reallocation the plan makes is toward the rest of the eukaryotes, not away
   from quality. Do not pad a protist section to balance a table.
5. **An intermediate is not a winner.** The keystone survey found the
   retention-against-skipping contrast exceptionless in fungi and protists,
   reversed in animals, **and plants in between.** Do not write that intron
   retention leads in plants; that overstates it, and the orchestrator's own
   brief made exactly this error.

## House style, which CI enforces

- Mean sentence length under 19 words; no sentence over 45 or under 7 in running
  prose; no four consecutive sentences within two words of each other.
- **No em dashes.** Use a comma, a full stop, or a parenthetical.
- **No first person.** Not "we", not "I", not "our".
- Banned vocabulary includes "landscape". Avoid the AI register: no "it is worth
  noting", no "delve", no rhetorical question answered in the next sentence, no
  three-item lists where two will do, no bold-first bullets.
- **At most two headings in the chapter may open with a Wh-word**, and at most
  three may share a first word. The plan has spent both budgets; your heading
  must not open with a Wh-word and must not open with a word the section list
  already uses twice. **There is no heading length rule in the gate**, though
  the house style sheet asks for short ones.
- British spelling. Numbers in words where the sentence reads better, except
  that a figure quoted from a record keeps its digits.

## What good prose looks like here

The weakness this book's reviewers name most is "topic sentence, one study,
bracket, moral" repeated down the page: the clearest sign prose was assembled
from records rather than written by someone who has read the field.

This chapter has a particular shape to serve. **Outside the animals is the only
place the book's definition of an isoform can be tested rather than assumed**,
and the plan organises four assumptions against the lineages that break them.
Your sections are answerable to that, not to a tour.

## Deliverable

Markdown to the path you are given. No YAML front matter. Start at the heading
level the plan specifies. Then hand back:

- the word count by `scripts/wordcount.py`;
- the record ids you used;
- **the ids you did not use and why**;
- `PROMOTION REQUESTS`, or the word none;
- any place two records conflict in a way the prose could not resolve;
- **any place this brief disagrees with the plan**, which is information the
  orchestrator needs.

# Added after the first writers reported, each from something they found

## The do-not-touch list, as the plan actually has it

`sec-flm-dose`, `sec-apicomplexan-regulators`, `sec-trend`, `sec-one-organism`,
and the closing sentence of `sec-comparisons`. **Those are the five.** The
orchestrator told one writer its section was on this list when it was not; what
the plan protects inside that section is a table and its caption. **Read your
own entry in the rewrite-or-lift table and believe it over any brief.**

## Measure a cut before taking it, and only take it if your entry names it

The plan's closing length discussion offers passages the author *could* cut. A
section entry **instructs**. These are not the same, and the orchestrator
relayed one as the other: a figure of "about 150 words" named in the length
discussion, against a section entry that said "heading only". The writer
measured the passage and found barely half that genuinely available, the rest
being either a record's only sentence or a bound the plan protects.

**So: if a cut is not named in your section entry, treat it as the author's
option, report what you measured, and leave the text.**

## Two word counts disagree, and neither is wrong

`scripts/wordcount.py` **excludes table and caption lines**; the plan's budgets
were measured by line range and **include them**. One section differed by 71
words for that reason alone. Reconcile like for like before reporting an
overshoot, and say which measure you used.

## Articles are exempt from the heading first-word rule

`check_style.py` sets `HEAD_FIRST_WORD_MAX = 3` but exempts "the", "a" and "an"
(`HEAD_ARTICLES`, line 54). So a fourth heading opening with "An" is legal. The
Wh-opener cap of two is **not** exempted and is already spent.

## An instruction that cites a count no record makes is not writable

The orchestrator told one writer that the resistance-gene material spans six
plant families with five of seven tests in transgenic tobacco. **No record
counts plant families or tabulates assay hosts**, and the records contradict the
host count: one gene is tested in *Medicago*, one transgene in flax, and most of
the sources are abstract-only and name no host. The writer wrote nothing and
said so, which was right.

**A count in a brief is not a record.** If you cannot find it in your input,
it does not go in the book, however reasonable it sounds.

## Do not promote a secondary's objection into the book's voice

The same brief said "the negative cases rest on transient expression". One
record shows otherwise: a negative result from a **stable** intronless transgene
in flax. What the records support is narrower, that a 2014 review holds the
transient-assay objection against both negatives. **Write whose objection it
is.** The writer did, and that is the difference between a sentence the book can
defend and one it cannot.

# Two rulings from the W4 block, which bind every writer

## A cut priced by line range may over-count, and the named text wins

The plan priced one named cut at 103 words. Measured, the quoted passages are
**82**. The plan's line ranges swallowed neighbouring sentences it protects
elsewhere: one range included ten words of a sentence the plan keeps, another
the seven-word closing sentence, and a "27-word photoperiod sentence" is twelve.
**So a budget built that way can be unreachable without cutting protected text.**

Two writers have now found this independently. The rule: **cut the text the entry
quotes, not the words the budget implies.** Report the gap and leave the
difference. A budget is a prediction; the quoted passage is the instruction.

## The book may state what its own corpus holds, in its own voice

A writer asked to promote a note saying the most-quoted plant-against-animal
contrast has no primary in this book's corpus. **Granted, in book voice**, and
the reasoning generalises:

An absence about the whole literature can never be a claim, because no line
anchors a negative about everything. **But a statement about what this book
holds is not a claim about the literature at all.** It is the book describing
its own evidence, which it can do without a citation, because the reader can
check it against the bibliography.

So the permitted form names the corpus and not the world: **"no primary for that
figure is in this book's corpus"**, never "no primary exists". Where a candidate
was sought and could not be retrieved, say that too; it is the difference
between a gap and a judgement.

**Why this one mattered enough to rule on.** Without it the chapter quotes a
figure it has privately decided is unsupported, and describes the citation habit
that carries it while withholding the finding. That is the exact defect every
reviewer of this book has found: prose that is true about the biology and
misleading about the evidence.

# A heading is prose, and the plan gave one a word the records withhold

The plan titled a section "The leader turns up in unrelated lineages". **No claim
in the chapter states that the lineages are unrelated.** The phrase "many
phylogenetically unrelated eukaryotes" is in a record's note, where it is
reported as the wording of a primary the book reads only through a citing paper.

The writer kept the plan's heading as given, wrote the prose neutrally, and
flagged that **the heading was now the exposed sentence, not the prose.** That
was the right division of labour: a writer should not silently retitle a section
the plan named, and should say when the title claims more than the body may.

**Retitled to "The leader turns up beyond the trypanosomes."** That is what the
records carry, it is what the section actually argues, and it costs nothing.

**The general rule: a heading is subject to every rule the prose is subject to.**
It is read first, quoted in a table of contents, and no reader treats it as
shorthand. A chapter whose body is careful and whose headings are not has simply
moved its over-claims to the most prominent line on the page.

This is the second heading defect in this chapter. The other was a heading
sitting inline in a paragraph, which rendered 437 words as prose with no section
of their own.

# Two more corrections, and the first is the same error I was fixing

## The animal end of the three-way result is hedged too

My trap said the retention-against-skipping contrast is "reversed in the 13
animals", and warned in the same breath that calling plants the retention end
overstates them. **The animal half is no better supported.** The record's line
reads "much more frequent, sometimes in greater numbers", and the plan's own trap
says a writer wanting the stronger form has no record for it.

So I corrected one end of the result while overstating the other, one clause
over. The writer wrote the hedged form. **The three-way shape of the finding is
real; the word "reversed" is mine, not the paper's.**

## Not writing the mirror is not the same as saying it was declined

My trap said the keystone survey "explicitly declines the intron-retention
mirror". That refusal is recorded in a boundary ruling of mine and in the plan.
**It is in no claim.**

The writer drew the right distinction: because no record anchors the mirror, the
chapter does not write the mirror. But **the chapter also may not write that the
authors declined it**, because that is a statement about what a paper says and
needs its own anchored claim.

**The rule: an absent claim licenses silence, never a sentence about the
absence.** "No record supports X" tells you not to write X. It does not give you
"the authors did not find X", "the authors declined X", or "X remains untested",
each of which is a new assertion about the literature needing its own evidence.

This is the subtlest version of the defect every review of this book has found,
and it is the one most likely to survive a gate: the sentence is cautious in
tone and unsupported in fact.
