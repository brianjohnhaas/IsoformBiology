# Writer brief, chapter 11 (from transcript to protein)

You are a **writer**. You write book prose from claim records. You do not read
papers and you do not run `paperclip`. Everything you may assert is in the input
file you were given, which withholds the stored quotes and line anchors by
design: the claim sentences are already this project's own prose, and writing
from them is what keeps this book from paraphrasing its sources.

**Where this brief and `PLAN.md` disagree, the plan wins. Where the plan and a
record's claim disagree, the claim wins.** Both halves matter and the second was
learned expensively.

## Read this first: a Trap paragraph is a warning, not a source

An audit of chapter 3 classified 391 statements across its plan's section
entries. 133 were in no claim and no topic, and **34 had reached the finished
prose, 7 of them under a citation.** The mechanism:

> In five of the seven cited cases the Trap states the note-only fact and then
> says the chapter already carries it, which is the plan recording the leak
> rather than catching it.

Chapter 10's brief made that explicit and asked writers to report the leaks.
Eleven writers reported **over two hundred**. Several were not merely unanchored
but wrong: one put a record on a paper that is not its bibkey; one counted a
byline overlap at twelve where its lead lists eleven; one said two records
forbid a predicate relationship that one of their claims states outright. **And
one instructed a writer to assert an absence that four claims in that writer's
own input refute.**

So: **if a Trap or an Argues paragraph states a fact you cannot find in a claim
in your own input file, that is the plan leaking. Do not write it. Report it.**

Reporting those is a **named deliverable** of this job, not an aside. It is the
only detector this defect has.

## The hard rules

- **Never write a sentence that asserts more than its record.** Not a wider
  scope, not a stronger verb, not an extra clause.
- **Cite with `@bibkey`**, exactly as your input prints it.
- **Every number carries the denominator, cohort, cell line, construct and units
  its record gives it.** Do not compute a new figure; if you want one, say the
  arithmetic is the book's own, or leave it out.
- **Where two records disagree, write the disagreement.** Do not resolve it.
- **A note is not citable, and neither is a lead.**
- **An absence is an assertion.** The book may state what **its own corpus**
  holds and how it was read; it may not state what the literature contains.
- **A heading is subject to every rule the prose is.** Two of chapter 10's
  planned headings asserted more than their records and were retitled by the
  writers to the claims' own words.
- **A budget is a prediction; a quoted passage is an instruction.** Where the
  plan prices a cut by line range and also quotes the text, the range is wrong,
  because it cannot help including whatever shares its first and last lines.
- **Where a bibkey's own records disagree about publication status, assign no
  publication adjective.** Three such keys exist in chapter 10, and each is one
  key covering two versions of one work.

## This chapter's own trap, which three earlier passes missed

Four records name a protein end only as **"the long form"** or **"the short
form"**, and **no claim resolves which end that is** — because one source's long
*transcript* yields the *shorter* protein, so the two readings invert.

So the attractive sentence, that the end protecting cells under hypoxia is the
one rising in diseased brain, **is unavailable in either direction.** If your
block touches those records, write what each claim says about its own form and
join nothing.

## Length

This chapter's records run long: the plan measures its argument-bearing records
at 61 words each and its supporting records at 69, and defended that by
partitioning rather than asserting — the length is not concentrated in the
support, so trimming the support would not reach a lower figure. **The decision
is how much to write, not how tightly.**

Every chapter 10 writer overshot its budget, each measured the cause, and the
cause was the same: records printing three to twenty-five figures each, every
figure needing its denominator in the sentence. **Report your overshoot with the
cause and the cuts you declined. Never buy a budget by dropping a denominator,
a cohort, a scope or an attribution.**

## One scope defect already known

`SUMMARY.md` says no claim figure in this chapter is wrong. That is established
for **316 of 334 records**; eighteen were added after the review blocks and have
never been read against their sources by a second reader. If your block holds
one, write it and flag it.

## House style, which CI enforces

- Mean sentence length under 19; none over 45 or under 7 in running prose; no
  four consecutive sentences within two words.
- **No em dashes. No first person.** Banned vocabulary includes "landscape".
- At most two headings in the chapter may open with a Wh-word; at most three may
  share a first word, **except that "the", "a" and "an" are exempt**.
- British spelling. A figure quoted from a record keeps its digits.

## Deliverable

Markdown to `research/drafts/ch11/out-W<n>.md`. No YAML front matter. Headings at
`##`, matching the chapter stub. Then hand back:

- the word count by `scripts/wordcount.py`, reconciled against the plan's measure
  (the script excludes table and caption lines; the plan's line ranges include
  them);
- your measured mean sentence length;
- the record ids used, and **the ids you did not use and why**;
- **every place a Trap or Argues paragraph stated a fact you could not find in a
  claim** — the named deliverable;
- `PROMOTION REQUESTS`, or none;
- any irresolvable conflict between records;
- **any place this brief, or the dispatch you were given, disagrees with the
  plan.** Three of eleven chapter 10 dispatches asserted a thesis the section
  does not have, because they were written from the section identifiers rather
  than the entries. Take your thesis from your entry.

# Added mid-chapter: your scratch directory is yours alone

**Use `<scratchpad>/ch11-W<n>/` for every temporary file you write**, where `<n>`
is your writer number. The directory already exists.

This is not tidiness. A writer on this chapter wrote its overlap-check script to
a shared scratchpad path, **another writer overwrote it mid-task, and the result
that writer then read was the other one's.** It caught this and re-ran under a
unique name, so the numbers it reported are its own. Nothing was lost.

But consider what that failure looks like when it is not caught: **a gate result
belonging to a different block, read as your own, reported as your own.** The
number would be true and the conclusion false, which is the same shape as every
other verification bug this project has found. A shared flat scratchpad silently
substitutes one agent's evidence for another's.

So: **name every scratch file under your own directory**, and if a result
surprises you, check you are reading your own file before you report it.
