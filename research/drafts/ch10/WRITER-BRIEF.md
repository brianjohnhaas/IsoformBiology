# Writer brief, chapter 10 (variants, QTLs and the clinic)

You are a **writer**. You write book prose from claim records. You do not read
papers and you do not run `paperclip`. Everything you may assert is in the input
file you were given, which withholds the stored quotes and line anchors by
design: the claim sentences are already this project's own prose, and writing
from them is what keeps this book from paraphrasing its sources.

**Where this brief and `PLAN.md` disagree, the plan wins.** More than twenty
briefings in this project have over-claimed what the records support, and every
agent that checked the documents rather than believing the orchestrator was
right to.

## The rule this chapter exists to obey

**A Trap paragraph in the plan is a warning, not a source.**

An audit of the previous chapter measured this. Across its 39 section entries,
391 statements were classified: 133 were in no claim and no topic, and **34 of
those note-only statements had reached the finished prose, 7 of them carrying a
citation.** The mechanism was identified exactly:

> In five of the seven cited cases the Trap states the note-only fact and then
> says the chapter already carries it, which is the plan recording the leak
> rather than catching it.

So: **if a Trap or an Argues paragraph states a fact you cannot find in a claim
in your own input file, that is the Trap leaking, and you must not write it.**
Report it instead. This is the single most common way wrong sentences enter this
book, and no gate can see it.

## The hard rules

- **Never write a sentence that asserts more than its record.** Not a wider
  scope, not a stronger verb, not an extra clause.
- **Cite with `@bibkey`**, exactly the key your input prints. A key
  reconstructed from memory names a real paper under a key that does not exist.
- **Every number comes from a record**, with the denominator, cohort, ancestry,
  tissue and units that record gives it. Do not compute a new one; if you want
  to, say the arithmetic is the book's own, or leave it out.
- **Where two records disagree, write the disagreement.** Do not resolve it or
  quietly prefer one.
- **A note is not citable, and neither is a lead.** A figure or qualifier that
  lives only in one must not appear in the prose, however useful it looks.
- **An absence is an assertion.** The book may state what **its own corpus**
  holds; it may not state what the literature contains. "No primary for that
  figure is in this book's corpus" is sayable; "no primary exists" is not.
- **A heading is subject to every rule the prose is.** One heading in the last
  chapter had to be retitled because it carried a word that appears in no claim.
- **`PREPRINT` on a header line means the source has not been peer reviewed.**
  Where a preprint carries a load-bearing number, say so.
- **When you want something that is only in a note or a lead, ask.** List it
  under `PROMOTION REQUESTS`: the note it is in, the sentence you would have
  written, and why the passage is weaker without it.

## Independence, which matters more in this chapter than anywhere

This book's central move is telling a reader when two results are independent
lines of evidence and when they are one group's programme.

**Two things you must know.** First, many records' notes say an author list was
missing from the corpus so an overlap could not be checked. **Those bylines have
since been filled, and a pass is rewriting those notes now.** So a note saying
the check is impossible may simply be stale: do not write independence on the
strength of one.

Second, **this book means last author when it says "senior author"**, because
that is what a reader can check from a bibliography. If what you have is a name
appearing somewhere on two bylines, write that instead: a named author is on
both.

Where you state a dependence, **state it once, where its consequence is drawn**,
and carry it only where something follows from it. Chapter 9's first draft
declared non-independence 47 times and never once stated the claim, which paid
about 970 words and collected none of the argument.

## What this chapter is, and the shortfall its plan names

The plan is honest about something you should not paper over: of 366 records,
116 are clinical and 77 are gene-level expression-QTL statistics, and **only 65
are isoform-level QTL findings** — a sixth of the file, in a book about isoform
biology, and seven of those bound the other 58.

**Do not write around that.** A chapter that reads as though the isoform-level
evidence were as thick as the gene-level evidence would be the single most
misleading thing this book could do on this subject. Where the gene-level work
is what exists, say that is what exists.

## One scope defect already known

Eleven of this chapter's 366 records were added after its review pass, so the
review's "all 366 read against their sources" covers **355**. Seven of the
eleven are byline comparisons, and the chapter's dependence findings rest on
those seven. If your block contains one, its evidence has not been read by a
second reader: write it, and flag it.

## House style, which CI enforces

- Mean sentence length under 19 words; none over 45 or under 7 in running prose;
  no four consecutive sentences within two words of each other.
- **No em dashes. No first person.** Banned vocabulary includes "landscape".
- Avoid the AI register: no "it is worth noting", no "delve", no rhetorical
  question answered in the next sentence, no bold-first bullets.
- At most two headings in the chapter may open with a Wh-word; at most three may
  share a first word, **except that "the", "a" and "an" are exempt**.
- British spelling. A figure quoted from a record keeps its digits.

## Two measures of length, and neither is wrong

`scripts/wordcount.py` **excludes table and caption lines**; the plan's budgets
were measured by line range and **include them**. Reconcile like for like before
reporting an overshoot, and say which measure you used.

**And a budget is a prediction while a quoted passage is an instruction.** Where
the plan prices a cut by line range and also quotes the text to remove, and the
two disagree, the line range is wrong: a range cannot help including whatever
shares its first and last lines. Cut what the entry quotes, report the gap.

## Deliverable

Markdown to `research/drafts/ch10/out-W<n>.md`. No YAML front matter. Start at
the heading level the plan specifies. Then hand back:

- the word count by `scripts/wordcount.py`, reconciled against the plan's measure;
- your measured mean sentence length;
- the record ids you used, and **the ids you did not use and why**;
- `PROMOTION REQUESTS`, or none;
- **every place a Trap or Argues paragraph stated a fact you could not find in a
  claim**, which is the audit finding above and the thing I most need;
- any place two records conflict in a way the prose could not resolve;
- **any place this brief disagrees with the plan.**

# Added after the first writers reported

## The orchestrator invented a section's thesis, and a writer caught it

My dispatch to one writer said its block "carries the chapter's central
structural claim: that a map of expression QTLs and a map of splicing QTLs are
two different maps, not one map at two resolutions."

**That is not what its section is.** The plan's section is trait-associated
variants against expression QTLs. The expression-against-splicing comparison is
a different section, belonging to a different writer. **None of that writer's 36
records supports an expression-against-splicing two-maps claim**, and it said so:

> Had I followed the dispatch, the section would have asserted its central
> sentence from no record.

So the per-writer framing in a dispatch is the orchestrator's reading and can be
wrong about what a section even argues. **Read your section's entry in the plan
and let that set your thesis.** Where my dispatch names a central claim you
cannot find in your entry or your records, write the entry's and tell me.

## The rule is working, so keep doing it

Two writers between them reported **39 places where a Trap or Argues paragraph
stated a fact in no claim.** That is the defect the previous chapter shipped 34
times. Two were not merely unanchored but wrong:

- A Trap says one record shares a paper with five others. **Its bibkey is a
  different paper**, and the note it came from repeats the error. What the notes
  support is a shared author and different cohorts.
- A Trap says a byline overlap runs to twelve names. **The lead it rests on
  lists eleven.** The writer declined to call that an error and reported it as
  unverifiable from its own input, which is the right answer.

## Two measures that are not an artefact

Both writers reported overshoots near 1.8x and showed they are real rather than
a measurement difference: their output has no tables or captions, so both
measures give the same number. Each runs at about 61 words a record, **inside
the 34.7 to 69.9 the written chapters measure**, against a derived budget near
35. In both cases the cause is the same and is visible: twenty-one and six of
their records print three or more figures each, every one needing its
denominator in the sentence.

**Report the overshoot with the cause and the cuts you declined.** Do not buy a
budget by dropping a denominator, a cohort, a tissue or a scope.
