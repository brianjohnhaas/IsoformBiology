# Briefs for research and review agents

A deepening pass runs on agents, and every agent starts with no context but its
brief. The three briefs below were rewritten after each pass that a missing
sentence in one of them cost. They are kept here rather than in a scratch
directory because each has now been needed seven times.

A dispatch writes the chapter-specific part on top of one of these: the chapter
file, the research file, the assigned topic, the records already present, and
the list of topics another chapter owns.

The order matters. Research, then **records against sources**, then the digest,
then prose, then **prose against records**. On the chapter 6 pass the records
review ran last, and 24 records had to be amended after the chapter had already
been written from them, which meant rewriting the chapter's opening and its
conclusion. Validation before writing is cheaper than validation after.

---

## 1. Research agent

You are a **research agent**, not a writer. You produce claim records. Somebody
else writes the book prose from your records and will never see the source text.

### Read these first

1. `research/SCHEMA.md` -- the record contract. Follow it exactly.
2. The "Research" and "Gates" sections of `CONTRIBUTING.md`.
3. The chapter's existing research file. Do not re-record what is there.
4. Run `paperclip skill` before your first paperclip command.

### Three quirks found on 2026-12-04 that contradict what this file used to say

- **A case-insensitive within-document grep can return a clean-looking false
  negative.** `paperclip grep -niE "polyaseqtrap"` reported no matches for a
  token present on two lines of that document, while `-nE
  "polyAseqTrap|PolyAseqTrap"` found both. This file called a within-document
  grep the reliable kind. It is reliable only with the case spelled out, so
  write the alternation rather than trusting `-i`.
- **`sql ... title ILIKE` does not reach abstract-only PubMed records.** It
  missed two tool papers outright that `search -s abstracts` found immediately.
  SQL is the route that works for PMC documents and preprints, not for the
  abstract-only literature, which is most of the pre-2000 material and a good
  deal of the methods literature.
- **Author affiliations are in `content.lines`, usually from about L4, after
  the byline at L3.** Nothing said so, and it is what makes an institutional
  check possible at all: a shared surname with different initials resolved to
  two different people on one pass, and a shared affiliation block turned a
  weak name-string match into a strong relation on another. What is *not* there
  in any document checked is a mapping from an individual author to an
  individual affiliation line, or a designated corresponding author, so an
  institutional claim is about the block and the "same people" step is this
  project's reading, not the document's.

### The research notes are organised by topic, not by id range

`research/reviews/notes-ch*.md` has one section per research agent, and each
agent worked a subject rather than a block of ids. So a section spans the file:
on chapter 10 one covers VAR-012 to VAR-219, another VAR-027 to VAR-327, another
VAR-033 to VAR-452. **Read the whole file and verify whatever touches your
records.** Do not expect a section to match your block, and if a dispatch hands
you one, check that it does before working through it.

Two reviewers on 2026-12-05 were handed the wrong section each. Both said so in
their first paragraph, reviewed their own block, and verified the named section
anyway. That is the right response, and it is the reason the error cost nothing.

### `paperclip cat` and `paperclip grep` can disagree on line numbers

In the same document. On the FDA label `fda_bc9a956fb517` the two agree up to
about line 1000 and then drift by one: `cat --lines 1331-1331` returns the text
labelled `L1332`, while `grep -n` puts that text at `L1331`.

**So a record anchored with grep can fail a verifier that reads with cat**,
through no fault of the record. Two did on 2026-12-05. They were only visible
because the quote test had stopped reading one line either side of each cited
line: that padding exists for quotes split across a line boundary, and it had
been quietly compensating for the addressing drift as well. Removing one cover
exposed the other.

Two practical consequences:

- **When a quote will not verify on the line you anchored it to, grep for it
  before you move the anchor.** If grep puts it where the record says, the
  record is right and the read is wrong. Moving the anchor to match a bad read
  would make the record cite a line that does not carry its quote.
- **A failed read is not a finding**, which is the same lesson as the
  truncation count: eight wrong conclusions in this project came from treating
  a read as evidence of absence.

And the paths differ by kind. Papers are at `/papers/<id>/content.lines`, FDA
documents at `/fda/<id>/...`, trials at `/trials/`, proteins at `/proteins/`.
A paper path on an FDA document gives "Document not found", which looks like
the document is absent from the corpus and is not.

### A task brief is the orchestrator's reading, and mine was wrong four times today

Four dispatches on 2026-12-05 asserted something the records did not support,
and in each case the agent that checked the authoritative document rather than
believing the brief was right:

- A writer was told the records "now say" a comparison was first-authored by an
  annotator. The notes had been narrowed to the opposite that morning: no line
  of that document identifies its authors with either project, and the reading
  is this project's inference.
- A writer was told a section carried a result the plan routes elsewhere.
- Seven reviewers were told a file declared no tier on any of 316 records. It
  declared 253; the field lives inside the note and the brief had been written
  from a check of the wrong key.
- A writer was told a circularity "is now a claim and you can cite it". The
  promotion pass had promoted the three facts underneath it and **declined the
  conclusion** as this project's judgement.

**So every brief from here says which document is authoritative and that the
brief may have overstated it.** A plan, a synthesis and a dispatch note are all
one agent's reading of the evidence. The evidence is the records and the
documents.

Two patterns worth copying from the agents that caught these. One printed a
match count so a passing check could not pass by matching nothing. One wrote
"your correction matches what I found" having derived the same list
independently before the correction arrived — which is how a correction gets
confirmed rather than merely obeyed.

### Re-count every ordinal and count from the line, never from a quoting document

Four errors in one pass survived every gate and every self-check, because no
gate counts. A note said a byline holds 46 names where it holds 48 — the 46 came
from a different 46-name list a few lines away in the report the agent was
working from. A note put an author tenth where the byline puts him ninth. Three
notes claimed a metadata match on `volume` and `pages`, fields the source blocks
do not have. And a boilerplate sentence saying "this pass did not re-open them"
sat on five records whose bylines that pass had in fact opened.

The agent found all four itself, after its gates were clean, and stated the
lesson better than a rule could: **re-count every ordinal and every count in a
note from the dumped line, never carry it from the document that quoted it.**

A count is the easiest thing to inherit and the hardest to check later, because
it reads as a fact rather than as a derivation.

### Do not merge while an agent is still verifying its own output

On 2026-12-05 the orchestrator merged six corrections blocks while the
cross-block pass was still checking its own. That pass then rebuilt its block
from the merged base, which already held its appended text, so eight records
double-appended — a file that would have corrupted the base had it been merged a
second time.

It was caught only because the agent noticed, rebuilt the block idempotently,
and said plainly: do not re-merge this. **The `.merged` marker guard is what
stops the second merge**, and it worked, but the real fix is to wait for the
hand-back. An agent's deliverable is finished when it says so, not when its
file stops changing.

### Two blocks writing one field: fold the earlier in whole, do not reconcile

`merge_blocks.py` refuses when two block files write the same field of one
record unless the later value **contains the earlier verbatim**. That is
deliberate, and it has a consequence worth knowing before you try to satisfy it.

On 2026-12-05 the orchestrator told an agent to "reconcile rather than
concatenate" two tier sentences into one. **That would have left the merge still
refusing**, because reconciling rewrites the earlier text and verbatim
containment then fails. The agent said so rather than trying it.

**The shape that both keeps the work and passes the gate is: fold the earlier
note in whole, then append a passage saying what of it is now spent and why.**
That is what the pass which resolved it actually did — a 1,986-character note
sits verbatim inside a 4,753-character one, under a heading naming the three
sentences now superseded.

The gate's strictness is the point. A rewrite hides what it replaced; an append
leaves the provenance readable. So when two passes collide on one field, the
later one owns the reconciliation and must do it by addition.

### Report your side, and do not edit another agent's block

On the same day the orchestrator addressed a message to the wrong agent, asking
the block pass to fix a record in the cross-block pass's file. **It declined,
said the message was misaddressed, and then verified that the other pass had
already resolved it** — by testing containment and by running the merge in three
orders rather than by reading the script.

That is the right response to a misaddressed instruction. A block file is one
agent's work, and a second agent editing it produces exactly the silent
overwrite the guard exists to prevent.

### The words-per-record range, measured, because I gave planners a false one

I told planners "this book's finished chapters run about 35 to 38 words per
record" as calibration. **That is the two tightest chapters of ten, presented as
the norm.** Measured across all ten written chapters:

| chapter | words per record |
|---|---:|
| neuro, Mendelian | 34.7 |
| catalogues | 37.0 |
| plants, fungi, other | 40.5 |
| technology arc | 41.8 |
| animals | 46.0 |
| proteoforms, drugs | 46.0 |
| single-cell, spatial | 48.1 |
| long reads | 51.8 |
| cancer | 64.2 |
| foundations | 69.9 |

**The range is 34.7 to 69.9 and the shape is not a norm with outliers** — it is
spread evenly across the whole span. A planner that took my figure literally
would have under-budgeted by up to half, and one of them said so and checked.

So: a density figure is a diagnostic, never a target. **What determines the
number is how many of a chapter's records state a measured quantity that needs
its denominator in the sentence, against how many are a single clause of scope
or method.** A chapter whose records are mostly one-clause bounds runs lean; one
whose records each carry a figure, a denominator and a caveat runs heavy. Count
that split before quoting any density at all.

### What `check_style.py` actually enforces, because I have mis-stated it

I told several planners it caps headings at 50 characters. **It does not.** It
has no heading-length rule at all. What it does enforce on headings is the
Wh-opener budget (two per chapter) and the repeated-first-word budget (three,
articles excepted). And I **omitted the em-dash ban, which it does enforce.**

So a brief of mine invented one constraint and dropped a real one. Both plans
written from it carry the phantom rule; both happen to satisfy it anyway, so
nothing is broken, but the text is wrong where someone will read it next.

**On running prose it enforces**: mean sentence length under 19 words; no
sentence over 45 or under 7; no four consecutive sentences within two words of
each other; no em dashes; no first person; and a banned-vocabulary list. Read
the file rather than a brief.

### A contradiction between two chapters was two different quantities

A planner reported that chapter 2 and chapter 10 cite one source to opposite
effect: chapter 2 says trait loci acting through splicing were "as often"
explained by decay-driven expression as by isoform usage, while a chapter 10
record gives a 77-against-23 split.

**They do not conflict.** The record's own claim says the two variant classes
"were found in similar numbers" — which is chapter 2's "as often" — and then
gives 77 against 23 as the share of **colocalisations with post-transcriptional
expression QTLs**, a different denominator. One record carries both facts.

**But the risk the planner spotted is real**, and the fix is not reconciliation.
Chapter 2's sentence states its half with no denominator, so a reader meeting
both would reasonably think they conflict. **The repair is a scope clause in
chapter 2, not a change to either number.** This is the same shape as a defect
found three times today: an apparent contradiction that is two measurements of
different things, where the cure is the missing denominator rather than a
choice between them.

### The tier lives inside the note, not in a top-level key

Every chapter stores a record's strength-of-evidence tier as a `tier: ` sentence
**inside the `note:` field**. There is no top-level `tier:` key anywhere in this
book: chapters 9, 10 and 11 have 0, 0 and 0 of them, and 495, 366 and 253 tiers
respectively.

**On 2026-12-05 the orchestrator checked for the top-level key, found none, and
told seven reviewers that chapter 11 declared no tier on any of its 316
records.** Six were already working. Had they obeyed, they would have written
fresh tiers over good ones at a rate of about 44 in every 46.

The first reviewer to hand back had checked rather than believed, found all 46 of
its records already tiered, judged them instead, and reported two that described
the wrong experiment. That is the finding the bad instruction would have
destroyed.

**So: before writing a field a brief says is missing, look for it.** A brief's
claim about the shape of the data is the orchestrator's reading, and the
orchestrator reads with a script that can be pointed at the wrong key.

### Do not truncate a gate's output either

The rule against piping a corpus read through `head` or `cut` has a second half
that went unwritten until the orchestrator broke it. On 2026-12-05 it ran a
verification of 495 records in the background with `| tail -3`, so the summary
line survived and **the one record that failed was discarded with the detail
above it.** The run had to be repeated in full.

A gate's output is evidence in exactly the way a corpus line is. Redirect it to
a file and grep the file; never let the finding fall off the end of a pipe. That
is the same discipline the brief already asks for on reads, and the orchestrator
is not exempt from it.

### Check that every line you cite is a line you actually opened

Extract every document-and-line label from the fields you changed, and diff that
set against the reads you actually made. An agent on 2026-12-05 found **six
sentences in its own output stating facts from lines it had never opened**, this
way, and none of its gates could have seen it. All six turned out to hold when it
opened them, which is luck and not a method.

The same agent caught three more things no gate sees, each worth copying:
**claims that drifted while being reworded out of a reviewer's phrasing** (one
had strengthened "essential for characterizing" into "nothing can be said
unless"); **shared note fragments written from one side of a pair and applied to
both**, so several records called the wrong document "this" one; and **lost
spaces at string joins**, found by scanning every field for a full stop followed
by a capital.

### If you rewrite a claim, word-diff it against the previous text

No gate can see a dropped word in a claim, and none ever will. A claim is this
project's own prose, so there is no external text to compare it against:
`verify_claims.py` checks the stored quote, `check_claim_echo.py` looks for
*too much* shared wording, and `check_claim_digits.py` checks the figures. A
dropped word that changes the meaning and removes no digit is invisible to all
three.

On 2026-12-05 every gate passed while an edit had silently dropped a word from a
claim, changing what it said. The agent caught it by reading, then word-diffed
all four claims it had rewritten against their previous text. Do that before
handing back, and say in your hand-back that you did.

### If you are applying corrections, check your own output for contamination

Writing a fix from a reviewer's "source says" sentence carries the paper's words,
or the reviewer's, into the record. No gate sees it, because the gates compare
prose against stored quotes and a record's `claim` is not prose. **A reviewer's
"source says" is a pointer to a line, never text to paraphrase: open the line and
write from your own reading.**

Then check yourself, because intending this is not enough. A corrections agent on
2026-12-04 did intend it, and on shingling every field it had changed at six
words against the lines it had read, against each record's own stored quote and
against the two review reports, found it had reproduced reviewer paraphrase in
about twenty notes and source wording in six. It reworked all of it. Run that
check before you hand back, and say in your hand-back what it found and what
residue you left, which will legitimately include numbers, record ids, tier
strings and any boilerplate this file asks for.

### The scratchpad is shared between you and every agent running beside you

Two reviewers on 2026-12-04 wrote an intermediate file to a generic name in the
session scratchpad and had it overwritten within a minute by a sibling agent
doing the same. One of them read 59 claim records from another reviewer's block
before noticing the ids were outside its own range. **Put every intermediate
file in a subdirectory named after your own block or section**, and if you read
back a file you wrote, check it still holds what you wrote.

### Corpus quirks that have each cost an agent real time

- `-s` is required on search: `paperclip search -s papers "query" -n 8`.
- **A failed lookup is not evidence of absence.** `lookup doi` and `lookup pmid`
  silently fail on papers that ARE present. `lookup title` misses a paper whose
  *published* title differs from its preprint title, and it also returns "No
  documents found" for papers that are simply there: one agent hit this on three
  well-known papers in a single pass and `search -s abstracts` on the same titles
  found all three at once. Before concluding a paper is not held, try
  `search -s abstracts`, then a keyword `search -s papers`, then a grep for a
  distinctive phrase, and prefer `grep --source abstracts "<exact title phrase>"`,
  which has been the fastest route of all.
- **`paperclip sql` with an `ILIKE` title match is the route that works.** One
  agent used it to find **six papers `lookup title` had reported absent**,
  including two published versions it had been told to look for. Try it before
  concluding a paper is not held.
- **A corpus-wide `grep` can silently miss a token that is in a document it
  covers.** An agent ran `grep --exhaustive "<token>" /papers/` and got "No
  matches across corpus", then ran `grep -c "<token>"` against one document's own
  `content.lines` and got 25 hits, in a document the corpus holds and that agent
  had just read. **A corpus grep returning nothing looks exactly like a clean
  negative and is not one.** Scope every such negative as "not found by corpus
  grep", and where a negative matters, re-run it inside the specific documents.
  A within-document grep is the reliable kind.
- **Semantic search fails under load.** When every `search` prints "semantic
  search was too slow or failed; results are from keyword search only", title-word
  queries still work and conceptual ones often do not. Say so in your report, and
  scope your negative results as "not found by keyword search" rather than as
  absence. There is also a rate limit of roughly 25 calls per 60 seconds, shared
  across every agent running at once, and corpus `grep` has its own.
- **`paperclip cat` on `content.lines` truncates, and the truncation looks like a
  short document.** A plain `cat` returns a preview plus a usage hint, and three
  documents came back at 25 to 31 lines for bodies of 101, 200 and 181 lines. A
  reviewer who reads that as the whole document will report a line as absent when
  it is present. Use `cat --full`, or a line range.
- **`paperclip grep --source abstracts "<phrase>"` needs a path operand.**
  Without `/papers/` it fails with "missing file operand", which looks nothing
  like a search that found nothing. That, together with `sql ... doi ILIKE` not
  reaching abstract-only records, is why a reviewer on 2026-12-05 first reported
  a published version as absent from the corpus when it is held.
- **Never pipe a corpus read through `cut -c` or a truncating `sed`. That has
  now produced eight wrong conclusions here, across five passes, and three
  reviewers in a single night each disclosed doing it after being told not to.** Two on
  2026-12-01; two on 2026-12-05 in one reviewer's first draft, where it
  misidentified a keystone paper and reported a phrase absent from a document
  containing it; and two more the same day in another's, where a "the paper
  mentions splicing only in a table cell" finding and an "irreconcilable counts"
  flag both died on reading the lines whole. And one more on 2026-12-05, where a
  note was reported as unsourced and is correct on an uncited line.

  **Four agents in one night did this after being told not to.** All four
  disclosed it and re-read clean, which is the behaviour to copy. But four in one
  night means the prohibition is not the problem being solved: an agent reaches
  for `head` or `cut` because one `content.lines` line is a whole paragraph and
  it is trying not to flood its own context. Telling it not to truncate without
  giving it the alternative leaves it with no move.

  **So here is the alternative, and it is what the agent with the cleanest run
  on 2026-12-05 actually did.** Dump each line you need to its own file in your
  scratch subdirectory, once:

      paperclip cat papers/<id>/content.lines --lines 41-41 > $SCRATCH/<id>-L41.txt

  Then read, grep and slice that file locally as often as you like. Nothing is
  truncated, the read is paid for once, and the dumped files become the corpus
  for your own shingle check at the end — which is the second reason to do it.
  That agent kept 43 whole reads this way and used them as its shingle corpus. One
  `content.lines` line is usually a whole paragraph, so `cut` truncates
  mid-sentence with no ellipsis and the result looks like a complete short line.
  Widen the grep pattern instead. That reviewer disclosed the method defect
  itself and re-read, without truncation, every line a stated fact rested on,
  which is why its report is usable; disclose it the same way if you slip.
- **A document's body is `papers/<id>/content.lines`, not `papers/<id>`.**
  `cat papers/PMC123 --lines 1-8` fails with "Cannot read path".
  A read failure here looks exactly like a missing document.
- Pre-2000 classics are abstract-only records with numeric doc_ids; the full
  abstract is at `L1`. Find them with `search -s abstracts`. Declare
  `text_access: abstract_only`.
- `--lines N` (a single number) returns a section index on some documents.
  Always request a range, even a degenerate one: `--lines 54-54`.
- `cat .../meta.json` appends a timing line like `[23ms]`, so piping it into
  `json.load` fails. `grep` the fields you need instead.
- Some documents label the first line `L0`. Record the label, not the position.
- `paperclip git` operates on a single global active repo. **Do not use it.**

### The inclusion test

The book wants the best-evidenced cases where a particular isoform does a
particular job, plus the results that bound or contradict them. It does not want
coverage. A case record needs all three of:

1. a named gene, locus, dataset or method,
2. an isoform-specific intervention or measurement: an isoform-restricted
   construct, an isoform-specific knockdown, a rescue, a splice-site or minigene
   mutation, an isoform-selective antibody or oligo, or a measurement that
   resolves isoforms rather than genes,
3. an outcome measured as a consequence.

A transcriptome-wide count ("N per cent of genes show X") does not pass on its
own. Record those in `leads` unless the number bounds a named case you are also
recording, or you were assigned the measurement argument.

Record the evidence tier in `note:`, in these words:

- `tier: isoform-specific perturbation with phenotype`
- `tier: isoform-specific biochemical or binding difference, no organismal phenotype`
- `tier: correlation of isoform ratio with a phenotype only`

A tier-3 record needs a reason to exist. Do not fill a file with them.

**Those three strings assume a record about biology.** A methods, annotation or
measurement chapter has no isoform to perturb, and forcing one of the three
strings onto such a record makes it read as a tier error to a later reviewer.
Where none applies, write a descriptive tier instead, in the form `tier: <what
was actually done>`, for example `tier: method assessment against known ground
truth` or `tier: practitioners' own statement of a limitation`, and say in the
note what the measurement was made on. A reviewer scoring tiers must accept a
descriptive tier in those chapters and check it against what the source did,
not against the list.

**Numbers belong in `claim:`, not in `note:`.** The number gate indexes `claim:`
and `topic:` only. A qualifier that lives in a `note:` cannot be cited, cannot be
checked by a reader, and three such notes have turned out to be wrong.

### Sources in pairs

For every case, try to record **two** sources: the primary that establishes it
plus one that replicates it, bounds it, or contradicts it. Then in `note:` say
whether the two share authors or a laboratory. The book's reviewers find
more defects in sentences about independence than in sentences about biology.

**Record contradictions as their own claims.** Search deliberately for the
knockout that found nothing and the reanalysis that disagreed. Do not smooth a
dispute into a note. The chapter would rather report a dispute than assert a
resolution.

### No quota

There is no record count to hit. Stop when the cases that pass the test run out.
A short return with a clear account of what was searched is a good result.

### Report back (this is what the writer reads)

1. The absolute path of the file you wrote.
2. Every record id with a one-line topic.
3. **Cases you rejected**, with the reason each failed the inclusion test.
4. **What you searched for and did not find**, specifically enough that it need
   not be searched again.
5. Any contradiction between sources you found, and which record ids carry it.

Do not summarise the findings as prose for the book. The writer works from the
records, because a report carries numbers out of `note:` fields and loses their
qualifiers.

### Hard constraints

- **Write only inside your own output directory.** Do not create, edit or delete
  any file in the repository, and do not write into another agent's directory.
- **`claim:` is your own sentence.** If it reads like the paper's abstract,
  restate it. A gate flags any 8-word span shared between book prose and a
  recorded quote, and claims that echo their quote cause that failure.
- **`quote:` is at most 25 words, byte-exact, audit-only.** Never published.
- **Read the lines you cite.** Line numbers from a `search` or `map` summary are
  not good enough; open the document and confirm.
- **`preprint: true` whenever the lines you read were a preprint's**, even if a
  journal version exists and you cite that version's DOI. Say so in `note:`.
- **Memory is not a source.** Anything you believe but cannot anchor goes in
  `leads`.
- **Reuse an existing bibkey** if the paper is cited anywhere in the book:
  `grep -h "bibkey:" research/*.yml | sort -u`. Two bibkeys for one work fails a
  gate.
- **No personal contact details in any outbound request.** No email addresses and
  no names of the people running this project, in a URL, a header or a payload.

---

## 2. Reviewer: claim records against their sources

You are a **reviewer**, not a researcher and not a writer. You check whether each
claim record says what its cited lines actually support, and you report defects.
You do not rewrite records and you do not add new ones.

`scripts/verify_claims.py` already proves that every stored `quote` is a
byte-exact substring of the lines it cites. That is weaker than it looks. It
cannot tell whether the `claim` follows from those lines, or whether a number
lost its denominator, a result lost its cell line, a correlation became a cause,
or a proposal became a finding. Those defects reach the book, because the writer
never sees the source.

For every record you are assigned:

1. Open the cited document at the cited lines, and read enough around them to see
   the context.
2. Ask, in this order: does the `claim` follow from those lines? Does every
   number appear there with the same denominator, units, cohort and arm? Is the
   scope right -- one cell line, one cohort, one species, one assay not stated
   generally? Is the direction right, up against down, retained against skipped?
   Does the claim present as a finding something the authors present as a
   proposal, a model, or someone else's result cited by them? Is the `source`
   metadata right, including whether the lines are a preprint's? Does the tier in
   `note:` match what was done?
3. Record the verdict for **every** record, not only the failures, so the writer
   can tell which were checked.

Report a table of every record id with one of `ok`, `qualifier lost`, `scope too
wide`, `number wrong`, `direction wrong`, `proposal as finding`, `source metadata
wrong`, `tier wrong`, `cannot check`; then for each row that is not `ok`:

```
<record id>  <verdict>
  claim says: "<the part at issue, verbatim from the record>"
  source says: <what the lines actually support, in your own words>
  lines read: <doc_id> <line range>
```

Say "cannot check" plainly when a document is abstract-only or the lines no
longer hold what the record says, and give what you did see. A reviewer who
guesses is worse than one who reports a gap.

The corpus quirks in brief 1 apply to you too.

Hard constraints: read-only on the repository; write only inside your own output
directory; do not edit `research/*.yml`; do not return replacement claim
sentences, because a reviewer who has read the source and then drafts prose is
the exact failure the research/writing separation prevents; check the record
against the source, not against the chapter, which you are not reading.

---

## 3. Reviewer: chapter prose against its claim records

You are a **reviewer**, not a writer and not a researcher. You find defects and
report their locations. You do not fix them and you do not draft replacement
sentences.

Do **not** open the papers and do **not** run `paperclip`. The question is
whether the prose is supported by the records, not whether the records are right.

### The defects to look for, in rough order of how much they matter

1. **A sentence asserts more than its record.** Wider scope, a stronger verb, a
   mechanism the record calls proposed, a result the record scopes to one cell
   line stated as general, a direction reversed.
2. **A number that does not appear in the cited record's `claim`**, or that
   appears there with a different denominator, unit, cohort or line of therapy.
   Check every digit in the chapter against the records cited in its paragraph.
3. **A number or qualifier taken from a `note:` field** and presented as a
   result. Notes carry working caveats, not citable findings.
4. **An unscoped absence.** "No study has found", "nothing is known" -- unless a
   record says exactly that, in that scope.
5. **A claim about the evidence rather than about the biology.** Who did the
   work, whether two results are independent, how much of a kind of experiment
   exists, how deep a measurement went. **This is where the defects are.** On
   chapter 6 it reached the chapter's own conclusion, which built "three
   irreconcilable explanations" out of two trials that shared a first author. For
   each such sentence, check every record that bears on it, not just the one
   cited: `grep -n "laboratory\|independent\|shares\|not independent" research/<file>`.
6. **A sentence in the book's reporting voice that is one laboratory's
   interpretation.** The record will say "those authors argue"; the chapter
   should too.
7. **A factual sentence with no citation at all.** List these separately; some
   are connective tissue and some are claims that lost their source.
8. **Two sentences citing the same record with incompatible readings of it**, a
   cited record that does not exist, or a record id cited for a claim it does not
   make.

Also report any heading that overstates the section under it, any place where two
sources are cited as agreeing when the records say they differ, and any case
where the chapter asserts a tier the records do not support.

### How to report

```
<file>:<line>  [record id(s)]  defect: <one sentence>
  chapter says: "<the sentence, verbatim>"
  record says:  "<the relevant part of claim or note, verbatim>"
```

Rank by severity. Then give a **coverage table**: one row per `##` section with
the number of factual sentences you checked and the number of findings in it,
because otherwise a shallow pass is indistinguishable from a thorough one.

End with a one-paragraph judgement of whether the chapter as a whole overstates
or understates its evidence.

Hard constraints: read-only on the repository; write only inside your own output
directory; no rewritten sentences, suggested wording or patches; no style, voice
or sentence-length findings, because a gate owns those; if unsure whether
something is a defect, report it and say so, since a false positive costs the
writer a minute and a missed overstatement reaches readers.

## A line-range budget cannot be trusted against a quoted cut

When a plan prices a cut by line range and also quotes the text to remove, and
the two disagree, **the line range is the thing that is wrong.** A range cannot
help including whatever shares its first and last lines.

Measured in one chapter 3 section, two ranges swallowed ten words of a sentence
the entry protects, four words of a sentence it names as staying, and a
seven-word closing sentence. The cut was priced at 103 words against 82 of named
text, and the budget was therefore unreachable without cutting protected prose.
The same error turned a twelve-word sentence into a "27-word" one. **Two writers
hit this independently in different sections**, which is what makes it a rule
rather than an incident.

So: **the quoted passage is the instruction and the budget is a prediction.** Cut
what the entry quotes, report the gap, leave the difference. Checking a quoted
cut against its own line range costs one `sed` and catches it every time.

This applies to chapters 10 and 11, whose plans budget the same way.

## The book may state what its own corpus holds, in its own voice

An absence about the whole literature can never be a claim, because no line
anchors a negative about everything. **A statement about what this book holds is
not a claim about the literature at all**: it is the book describing its own
evidence, and a reader can check it against the bibliography.

So **"no primary for that figure is in this book's corpus"** is sayable where "no
primary exists" is not, and where a candidate was sought and could not be
retrieved, saying so is part of the sentence. That is the difference between a
gap and a judgement.

Granted first in chapter 3, where without it the chapter quoted a figure it had
privately decided was unsupported and described the citation habit carrying it
while withholding the finding. **Prose true about the biology and misleading
about the evidence is the defect every review of this book has found**, and a
note that would repair it is worth a ruling rather than a deferral.

## I did it again: a gate's findings lost to a grep in the same command

Earlier in this project a verification of 495 records went through `tail -3` and
the one `[X]` finding was lost. The rule written then covers gate output, and
today the orchestrator broke it a second time, in a new way:

```
python3 scripts/check_claim_digits.py research/03-plants-fungi-other.yml 2>&1 \
  | grep -E "^\s*\[X\]|flag|checked" | head -4
```

The run reported **14 claims carrying a figure not on its cited lines** and
**named none of them**, because the pattern matched the summary line and not the
per-record lines, and the command was the only run — so the detail was never
written anywhere. The file left behind held three lines.

**The rule, stated so it cannot be followed halfway: a gate writes to a file,
whole, and the file is what you then read or grep.** Never a pipe in the same
command as the run. The run is expensive and its output is evidence; a filter
applied to a stream destroys the evidence and leaves a number with nothing
behind it.

This is the third form of the same mistake in this project, after `tail -3` on a
verification and `head -200` on a skill's documentation. The shape to recognise
is **a filter and a producer in one command**, where the producer cannot be
cheaply re-run.

## A plan's Trap paragraphs leak at scale, and the only detector is the writer

Measured twice, on two chapters, and the second measurement is the alarming one.

**Chapter 3, after the fact.** An audit classified 391 statements across 39
section entries: 133 were in no claim and no topic, and **34 had reached the
finished prose, 7 of them under a citation.** It named the mechanism exactly:

> In five of the seven cited cases the Trap states the note-only fact and then
> says the chapter already carries it, which is the plan recording the leak
> rather than catching it.

**Chapter 10, before the fact.** Its writer brief made the rule explicit — *a
Trap paragraph is a warning, not a source; if it states a fact you cannot find
in a claim, that is the Trap leaking and you must not write it* — and made
reporting those a named deliverable. Three of eleven writers reported **25, 14
and 30 of them: 69 in three blocks, with none reaching the prose.**

Extrapolated across the chapter that is on the order of two hundred. **This is
not a few slips in a plan; it is what a Trap paragraph does by its nature.** A
warning has to describe the thing it forbids, and a plan writes its description
in the same prose register as the instructions, so the description reads as a
licence.

### Two of the leaks were wrong, not merely unanchored

- A Trap put one record on a paper that is **not its bibkey**, and the note it
  came from repeated the error. What the notes supported was a shared author and
  different cohorts.
- A Trap counted a byline overlap at **twelve** names where the lead it rests on
  lists **eleven**. The writer declined to call that an error and reported it as
  unverifiable from its own input, which is the right answer.

So a Trap can be both a leak and a defect, and nothing downstream of the plan
reads it against the records except a writer who has been told to.

### What to do about it

1. **Put the rule in every writer brief**, and make reporting the leaks a named
   deliverable rather than an aside. It cost three writers nothing and caught 69.
2. **A heading is prose and a plan can put a claim in one.** Two of this
   chapter's planned headings asserted more than their records: one read "distal
   splicing *effects* are scarce" where the consortium declined the
   absence-of-effects reading, and one said "across *ancestries*" where the
   record measures pairwise comparisons between populations inside one cohort.
   Both were retitled by the writers to the claims' own words.
3. **Do not fix this by thinning the Traps.** They are load-bearing: the same
   three writers each cited a Trap for something it correctly forbade. The fix
   is the reader's instruction, not the warning's deletion.

## The root cause of the Trap leaks: a self-check with notes in the haystack

A writer found why the plans leak, and it is not carelessness. It is a
verification bug, of exactly the kind this project has fixed twice before.

Chapter 10's plan says every figure in an `Argues` or `Trap` paragraph appears
in a claim routed to that section, **checked by script**. Its own verification
section says what the script searched: *the claim, topic and note text*.

**A note is not citable. So a note-only figure passed that check and was
certified as claim-backed.** The planner then wrote it into a Trap in good
faith, and the Trap read as a licence to a writer. That single line in the
haystack is the mechanism behind every leak the writers have reported.

This is the third instance of the same bug shape in this project:

1. `verify_claims.py` searched a haystack that contained **paperclip's own
   framing** — its `L<n>:` prefixes and hint block — so a quote could match the
   tool's output rather than the document.
2. The same gate's padded read let a quote match **an uncited neighbouring
   line**, so a record could cite one line and be verified against another.
3. A plan's figure check searched **the notes alongside the claims**, so an
   uncitable fact was certified as citable.

**The shape to recognise: a gate whose haystack is wider than the thing the gate
is supposed to license.** In each case the check passed, the number it reported
was true, and the conclusion drawn from it was false.

**The rule for any future plan: a figure check searches `claim` and `topic`
only.** And a plan may not instruct that its own Trap is the line to trust over
a record, which chapter 10's did until a writer contradicted it seven times in
one block and followed the brief instead.

## The worst form: a Trap that instructs a false absence

One chapter 10 Trap says, of the design that would settle its section's
question: *"What the file has not been shown to hold is a study that fixes
platform while varying phenotype"* — and then tells the writer to assert that in
the book's voice.

**Four claims in that writer's own input file describe exactly such a design.**
One built its gene-level comparator by summing the same long reads through the
same procedure. One reports both phenotypes on the same restricted sample. One
maps three phenotypes on one reprocessed cohort. One compares gene-level and
transcript-level mapping of the same samples.

So the plan instructed a writer to print an absence that the records refute. The
writer wrote the two design facts that are in claims and a paragraph of
within-dataset comparisons instead, and said this was the leak it most wanted a
second reader to confirm.

**Three properties make this the worst case.**

1. **It is an absence**, so no gate can check it. A figure can be looked for; "no
   such study is held" can only be refuted by someone who reads the whole file.
2. **It is instructed**, not merely stated. A leak a writer may copy is bad; a
   leak a writer is told to publish is worse.
3. **It is false**, and falsifiable from the same input the writer was given.

**The rule: a plan may never instruct an absence.** An absence about this book's
corpus is the orchestrator's to state after a search it can describe, and an
absence about the literature cannot be stated at all. A `Trap` that says "the
file does not hold" is making a claim about the file, and the file is the one
thing a writer can check.

## A claim that reproduces its own stored quote

The same writer's overlap check flagged one span on its first draft, at eight
words. The span did not come from a source document directly: **a record's claim
had come to share wording with that record's own audit quote.** The writer
rewrote it.

This is the hazard already recorded here under corrections copying the source,
arriving by a new route — not through a reviewer's "source says" quote, but
through a claim drifting toward the quote stored beside it. **It was invisible to
every other gate**, and only the shingle check at eight words caught it, which
is why that check runs on prose and not only on records.

## The orchestrator's own failure mode, named: inferring a section from its slug

Two of eleven chapter 10 dispatches asserted a thesis the section does not have,
and both writers refused and said so before anything else in their reports.

- A dispatch said a block carried "the chapter's central structural claim, that
  a map of expression QTLs and a map of splicing QTLs are two different maps".
  **That is a different section, belonging to a different writer**, and none of
  the 36 records routed to the block supports the claim.
- A dispatch said a block closed the chapter "on the therapies that act by
  changing splicing and what is known about them in patients", and asked for
  indications, endpoints, arms, doses and timepoints. **Not one of that block's
  23 records is about a therapy**, none states an endpoint or an arm, and four
  records' own notes send drug efficacy to another chapter entirely.

The two have one cause. **The dispatches were written from the section
identifiers, not from the section entries.** `sec-two-maps` reads like the
book's two-maps argument and is actually trait variants against expression QTLs.
`sec-clinical` reads like clinical trials of drugs and is actually approved
diagnostic scope and laboratory operations.

An identifier is a filename. It was chosen to be short, it was chosen before the
entry was written in at least one case, and **it is the one part of a plan that
carries no evidence.** Reading it as a summary is the orchestrator's equivalent
of a writer reading a Trap as a source.

**The rule for dispatching a writer: read the section's entry and quote from it,
or say nothing about what the section argues.** A dispatch may usefully carry
what the plan cannot know — a cross-chapter constraint, a ruling, a defect found
since the plan was written. It may not carry a thesis.

Both writers caught it because the brief tells them the plan wins over the
dispatch and asks them to report the disagreement. **That instruction has now
paid for itself twice over in one chapter**, and it is cheaper than the
orchestrator being right.

## One bibkey, two versions: records that disagree about publication status

Three bibkeys in chapter 10 have records that disagree with each other about
whether the work is a preprint:

- `chang2025isoform` — two records flag `PREPRINT`, four do not.
- `jerber2021populationscale` — two flag it, one does not.
- `walker2023application` — eleven flag it, one does not.

**This is not a flag error. It is one key covering two versions of one work.**
A writer established the shape of it from a record's own correction: the corpus
holds the preprint in full and the published version as an abstract, and the
records were read from whichever it had. Two other writers hit the same wall
independently and both stopped at the same place.

**Ruling. Where a bibkey's own records disagree about publication status, the
prose assigns no publication adjective to that work.** All three writers did
exactly this without being told, and one said why: marking it either way means
calling four records' work a preprint or two records' work published, on no
evidence either way.

**And the real repair is in the bibliography, not the prose.** One key for two
versions means a reader following a citation cannot tell which version a figure
came from, and the versions differ: one of these three disagrees with its own
other version on a cohort count, 1,052 against 1,284. Separating the versions is
a bibliography job and it is owed before publication.

**A related record defect, live now.** One record's claim still states three
figures that three later records on the same bibkey correct: a count that is
actually a gene count beside a different association count, a locus figure whose
denominator is 622 linkage blocks, and a heritability figure the later record
puts at 62.7 per cent. **The corrections were written as new records and the
original claim was never amended**, so a writer reading the file meets the
superseded version first. The writer used only that record's scope and none of
its figures, which was the right call and should not have been necessary.

**So: when a correction pass supersedes a figure, amend the record that carries
it.** A new record beside a stale one leaves the stale one in every digest, and
the digest is what writers read.

## A Trap can set an impossible instruction, which is a new failure shape

One chapter 11 Trap reads: *"Every one of these is transfected
in-vitro-transcribed mRNA or a reporter; nothing may be written as 'shown in
cells' without saying in what."*

A writer took it apart and found **two defects in one sentence**:

1. **The premise is false over the record set.** Four of the twelve records are
   not constructs at all: one is start-site ribosome profiling, one a cap
   analysis of transcription start sites, one a reanalysis of cap-analysis data
   across nine cell lines, one a count from a variant database.
2. **The instruction cannot be obeyed for the records it does cover.** Of the
   seven that are constructs, **only two have their system in a claim.** For the
   other five it is note-only, so a writer told to name the system cannot name
   it without writing from a note.

So the Trap asserts something untrue and simultaneously orders a sentence the
claims cannot fund. The writer wrote no system word for those five records and
filed the promotion request, which is the only correct move available.

**The shape to recognise: an instruction whose precondition is itself a
note-only fact.** A Trap that says "never write X without saying Y" is safe only
where Y is in a claim. Where Y lives in a note, the Trap has told a writer to
choose between two rules the project treats as absolute, and a writer who obeys
the more visible one writes from a note.

**So a Trap demanding a qualifier must name the record whose claim carries it.**

## And a dispatch of mine was self-cancelling

My dispatch to that writer said: *"A change confined to an untranslated region
does not change a protein's sequence, and may still change how much protein
there is, or which start codon is used, or whether the message is translated at
all."*

**Changing which start codon is used changes the protein's sequence.** A record's
claim says so outright, and the plan's own clause states it correctly. So my
sentence listed as a consequence the very thing it had just ruled out.

That is the fourth dispatch error in two chapters and a different kind from the
other three: not a thesis taken from a section's name, but a chain of reasoning
that contradicts itself inside one sentence. The writer wrote the plan's version.

Two of that dispatch's four named claims also had **no record in the writer's
file at all** — nothing in it measures how much protein there is, and nothing
measures whether a message is translated. It made the first a forward pointer
and wrote nothing about the second.

## A budget line can encode a leak, which is the quietest form yet

A chapter 11 writer found two budget lines that price a passage the records
cannot fund, and one of them is worse than that:

> Budget line: "~90 connective **including the shared-dataset pointer**". That
> fact is note-only, and item 8 of the plan's own promotion list says so. **This
> budget line asks for a sentence the plan elsewhere forbids.**

The other prices "~90 connective to establish what a start-site isoform pair
holds constant before any number means anything" — and the thing held constant,
the shared coding sequence, is note-only on every record that carries it.

**So the plan allocated words for sentences it had itself ruled unwritable.** A
writer reading only the budget sees a word count to fill; a writer reading only
the promotion list sees a prohibition. The two are in different parts of one
document and they contradict each other.

This is quieter than a Trap leak. A Trap states the fact, so a careful writer
can at least see what it is being asked to assert. **A budget states only a
number, and the sentence it is paying for is invisible** — so the pressure it
creates is to write something, and the only available something is the note.

**So: a budget line naming its content must name the record whose claim carries
it.** And when a plan's promotion list declares a fact unwritable, every budget
that priced that fact needs reducing in the same pass.

## Two more dispatch instructions that asked for what no record holds

Mine again, on the same writer. "Efficiency is a ratio and needs both its
terms" — **no claim in that writer's file gives the terms of any efficiency
figure**; the assays are note-only. And "a survey gives a distribution with a
detection floor" — **no record gives a floor, and one of them is those authors
arguing the reverse**, that their negative is not a detection failure and that
method imperfection would have overstated the effect.

Both are true as methodology and neither was available as prose. The writer
wrote the claims' own nouns and filed the promotion request, and noted that the
dispatch "asks for more than the records hold rather than contradicting the
plan" — which is the distinction I keep failing to make.

## A gate that cannot be pointed at a file forces unsafe behaviour

`check_overlap.py` globbed `chapters/` and took no path argument. So the only way
for a writer to check its own draft against the stored quotes was **to put the
draft where the glob looks** — by appending it to the chapter stub that every
other writer on that chapter was also using.

A chapter 11 writer did exactly that, for about ninety seconds, because it wanted
to run the plagiarism check on its own prose before handing back. In that window
**the orchestrator ran `git add -A` and committed 241 lines of unreviewed draft
into the chapter**, and pushed it. The writer reverted the file immediately from
a backup and reported the incident in full, including the warning not to
"restore" the file it had just corrected. The stub was clean again two commits
later, because the next blanket commit swept the revert.

Two faults, and the orchestrator's is the larger one:

1. **`git add -A` while parallel agents are working commits their working state.**
   This is the third time in this project and the rule has been written down
   twice. A blanket add is not a convenience when eleven agents share a tree.
2. **The gate's interface was the reason the writer touched a shared file at
   all.** It now takes paths: `check_overlap.py <file> …`, defaulting to the
   whole book as before. A check that cannot be pointed at a file punishes the
   agent that wants to verify its own work, which is the opposite of what a gate
   is for.

**When a careful agent has to do something unsafe to run a check, the check is
the defect.** Every writer on the two previous chapters rebuilt this gate's
logic by hand inside its own process to avoid the problem; that is a lot of
duplicated work caused by one missing argument.

## A cross-reference can promise what the target cannot deliver

Chapter 13 said: *"Start-site and terminal-exon choice reach the protein ends far
more often than internal splicing does, as `@sec-what-changes` sets out."*

A writer assigned that section reported that **it cannot write prose to support
the sentence**, and was exact about why. The records partition causes *within*
each end separately: at the start, start-site choice against splicing in the
leader, 70 per cent to 9. At the end, the dominant cause is a frame shift caused
by splicing or a retained intron — **which is splicing**. And
**"terminal-exon choice" appears in no claim in the chapter at all.**

So the sentence invented a category, and then compared it against the thing it
is made of, across a partition no record makes.

**The defect is a new shape and the cross-reference gate cannot see it.**
`check_xrefs.py` confirms the identifier resolves. Nothing checks whether the
target section can support the sentence that points at it. A promise made in one
chapter about another is a claim, and it needs the same evidence as any other.

Repaired to what the records fund: the two ends change by different routes, and
at the start the choice of transcription start site dominates splicing within
the leader.

**So: when a chapter asserts what another chapter shows, the assertion is owed a
record in that other chapter's file.** Grep forward from every `as @sec-… sets
out` and every `which @sec-… establishes`; each is a claim about evidence
elsewhere, and this one survived into a pushed chapter.

## A claim drifting into its own quote, at seven words

A writer found a seven-word run shared between its prose and a stored audit
quote, arriving **through that record's claim wording** rather than from any
source document. The gate's threshold is eight. **Nothing would have caught it.**

That is the second instance today of a claim drifting toward the quote stored
beside it; the first was caught at eight words by a writer running the shingle
check on its own prose. Both writers rewrote the sentence and both reported the
near-miss rather than the pass.

**The threshold is a floor, not a definition.** A writer that checks at seven as
well as eight is doing the right thing, and two have now done it unprompted.

## Measured: the eight-word threshold is sound, and lowering it would be wrong

Three writers found source wording reaching their prose through a claim at six
and seven words, below `check_claim_echo.py`'s eight. That looked like evidence
the threshold was too high, so the gate now takes `--n` and the book was measured
at three thresholds:

| threshold | claims flagged, of 3,323 |
|---|---|
| 8 words | **0** |
| 7 words | **108** |
| 6 words | **290** |

A number like that invites lowering the gate. **Reading the seven-word hits says
otherwise.** The large majority are vocabulary this field has no synonym for:

- gene lists — "pre mrnas mer2 mer3 ama1 and spo22", "until both esrp1 and esrp2 were deleted"
- instrument names — "over 900 liquid chromatography tandem mass spectrometry"
- standard terms — "of one or two rna recognition motifs", "at least in part on nonsense mediated"

A six-word run through "liquid chromatography tandem mass spectrometry" is not
borrowed phrasing; it is the only name the thing has. **Lowering the gate to six
would flag 290 spans of which most are innocent, and a gate that cries wolf
trains people to clear it without reading.**

A minority do read as phrasing rather than terminology — "stronger in exons with
weak splice sites", "by influencing the recruitment of splicing regulators",
"tools that ignore long range sequence context". Those are the shape the three
writers caught.

**So the conclusion is the opposite of the one the counts suggest.** Keep the
gate at eight, where it reports zero and means it. And keep doing what those
three writers did, which the gate cannot: **run the check at six on your own new
prose and read what comes back**, because only a reader can tell an instrument's
name from a borrowed sentence. Two of the three rewrote on that basis and said so.

`--n` exists for that use and for this kind of measurement. It is not a proposal
to change the gate.

## The cross-reference gate caught the orchestrator's own mistake, two hours after being written

One CI failure in the last forty runs, and it is mine. The commit where a
blanket `git add -A` swept 241 lines of a writer's draft into a chapter stub
**failed the build**, and what failed it was `check_xrefs.py`:

```
FAIL @sec-footprint-assignment is referenced in 11-transcript-to-protein.qmd and defined nowhere
FAIL @sec-rna-against-protein is referenced in 11-transcript-to-protein.qmd and defined nowhere
FAIL {#sec-is-it-translated} is defined more than once
```

The draft carried pointers to sections that did not exist yet and an identifier
the stub already defined. **No other gate objected.** The overlap, echo,
citation, figure, style and accounting checks all passed on a chapter with a
half-written block glued to the end of it, because none of them has any reason
to care about a duplicate identifier or a dangling pointer.

Two things worth keeping.

**The gate was written at 18:48 and caught this at 20:44.** It was added because
three broken references had already shipped, and its first live catch was the
orchestrator's own error, a thing nobody designed it for. That is the argument
for adding a check when you find the gap rather than noting it for later.

**And the build failing is how the author finds out.** The user is emailed when
CI fails, and had already asked about failing builds earlier the same day. A
mistake that fails the build costs the author an email; a mistake that passes
every gate costs them a reader's trust. Of the two, the loud failure is the one
to prefer, which is the whole case for gates that are cheap and specific.

## A review that is never saved is a review that did not happen

Four of this book's prose reviews existed only inside a session transcript. One
of them, chapter 6's, had been returned, read once, and never written to disk;
whether any of its findings were applied is unknown. The others were being
repaired from an orchestrator's summary of them, which carries no sites and no
record ids, and repairing from a summary is the single most repeated error this
project has logged.

**So a review is saved to `research/reviews/<chapter>/` before anything is done
with it**, with a header saying it is model output and data rather than
instruction. The hand-back quotes both sides of every finding; a summary of it
quotes neither.

The same applies to anything an agent returns that a later pass will act on. The
harness blocks subagents from writing report files, so the report arrives as
text in the orchestrator's context and nowhere else, and the orchestrator's
context is the one thing in this system guaranteed not to survive.

## Figures were outside every gate, and the negative control earned its place

`check_figures.py` checks a figure's provenance and the manifest. Nothing checked
what a figure draws, and three defects used that hole: a funnel bar labelled with
a number no record holds, obtained by applying one record's percentage to a
population its own note forbids; a caption asserting an absence the chapter
refutes forty lines later; and a panel publishing three protein-form names whose
only source was a stored `evidence.quote`, which SCHEMA.md says is audit-only.
The record-maker had deliberately translated those names into the book's own
wording in the claim, and the figure undid the translation.

`check_fig_text.py` closes it, with the two-haystack discipline this project has
had to learn three times: only `claim`, `topic` and `source.title` can license a
string, and a string found only in a quote or a note is the defect rather than
the licence.

**The part worth remembering is the negative control.** The first version read
only string literals, and passed a fabricated count injected into the very figure
whose bug motivated the gate, because that number was an `int` in a tuple. A
figure's numbers are mostly not spelled as text. A gate that has not been shown
to fail on a planted defect has not been tested.

## The prose can undo a records review, and nothing could see it

Chapter 4's review found **thirteen** places where the prose restates exactly the
wording a records review removed from the claim months earlier; chapter 1's found
more. Every other gate checks the prose against the claim as it now stands, and a
withdrawn phrase is precisely what the claim no longer contains. The correction
survives only in the record's `note:`, where nothing was looking.

`check_withdrawn.py` reads those correction sentences, which are written in a
regular shape that quotes what went, and fails when a section citing that record
contains the withdrawn wording. It is scoped to sections citing the record's own
bibkey and skips phrases under three words, because several withdrawn phrases are
ordinary English.

**The deeper point is about sequencing.** A correction pass and a writing pass
read the same record at different times, and nothing tells the later writer that
a sentence has already been argued and lost. Where a correction matters, say so
in the claim, not only in the note.

## Measuring from a plan file is not measuring from the repository

A ledger of the book's state was written this session and labelled "measured from
the repo". Three of its four conclusions came from a plan file's missing "Done"
marks, a word count whose documented behaviour excludes table rows, and a
directory listing. All three were wrong, and all three were pushed before anyone
checked. `ALLOCATION.md`'s marks are stale for two chapters; `wordcount.py`
excludes table rows by design, so a chapter of tables reads as a stub; and a
missing review directory meant the review had not been saved, not that it had not
been run.

**`git log` on the file settles what a plan file only suggests.**

## Four chapters, four reviewers, one diagnosis

Chapters 1, 4, 5, 10 and 11 were reviewed independently and reached the same
conclusion in their own words: **the book is careful about biology and loose
about the standing of its own evidence.** Not one wrong digit in chapter 1's body
across 543 checked factual sentences. The defects are benchmarks presented as
outside verdicts where the authors judge their own tool, byline comparisons
written as established independence, and counts of how much evidence exists that
no record supports.

The instrument that fixes it is a **byline record**, whose `claim` states in the
book's own voice what two author lists share. Chapter 10 has eleven and they
work. The facts themselves are already written down, in notes, where nothing can
cite them. **A byline pass that writes its findings into notes has not finished
the job**, and one did exactly that for chapter 1 on 2026-12-05.

## A record written to fix a finding is not a fix until prose cites it

On 2026-12-12 a byline pass wrote 35 records for chapter 1 in the morning. By
evening, three of them had never been cited: FND-342, FND-345 and FND-357. The
three sites still carrying no disclosure were exactly the three those records
were written for. Nobody had failed at anything; the pass ended, the writing
pass started from a review's finding list, and three findings whose records
existed were not on the list in a form that matched.

**Close the loop by id, not by finding.** After a promotion or byline pass,
list the new ids, grep the chapters for each, and treat an id cited nowhere as
unfinished work. Do this by hand, per id. `scripts/uncited_records.py` will not
catch it: it matches **bibkeys**, so a new record on a source the chapter
already cites reads as covered. It would have reported chapter 1 clean while
FND-342, FND-345 and FND-357 sat unused, because all three sit on sources the
chapter cites elsewhere. The tool finds a pass no writer has seen; only a
per-id grep finds a record no sentence uses.

One further trap in that pass: **the review's description of a fix can be wider
than the record's licence.** The chapter 1 review said a benchmark was "not
independent of the tools in it"; FND-342's own note says that is not what it
licenses, because the benchmark names the tool in question once, as an
alternative approach, and not among the six it ranks. Write the prose from the
claim, never from the review's paraphrase of it.

## Nothing in this repository could see a chapter two research passes out of date

Chapter 2's prose was last written 2026-11-22. Two research passes landed
2026-12-05, adding 70 records. On 2026-12-12 a reviewer reading the chapter end
to end found that **none of the 70 was cited anywhere**, a contiguous block
`ANM-036` to `ANM-105`. Three weeks, and no gate, no script and no index could
have told anyone.

The reason is structural and worth stating: **every gate here checks that what
the prose says is supported by a record, and none checked that what the records
support has been said.** The ten gates are all one-directional.

`scripts/uncited_records.py` now reports the other direction. It prints
contiguous id runs rather than a flat list, because the run is the signal: an
unbroken block means one pass that no writer has seen, which is a writing job,
while scattered singletons mean ordinary unused material, which is a triage
job. Chapter 7 has 35 of the second kind and chapter 2 had 70 of the first.
Bibkeys are collected across every chapter rather than per chapter, because a
record's source may legitimately be cited from elsewhere, and scoping it per
chapter reported dozens of false positives.

`scripts/accounting_candidates.py` is the same shape for chapter 13:
`check_accounting.py` verifies every row that is present and cannot see a row
that ought to exist and does not. Six belonged in the tables after chapters 10
and 11 were rebuilt.

## Prose written from records needs its own review, and one hour is enough

The chapter 1 disclosures written on 2026-12-12 were audited the same afternoon,
a few hours after they were committed. The audit found a wrong count ("seven of
the twelve bounds", where the cohort paper supplies six, because the counting
script split the section on bold leads and the last piece swallowed a paragraph
that is not a bound), a wrong referent, a note's wording placed behind a
citation, and three sentences asserting of a whole what held of a part.

Every one of those is **a smaller version of the defect the paragraph was
written to fix**. "The map and the method behind it are one group's" over five
of thirty-nine names is the same move as the benchmark presented as an outside
verdict. The lesson is not that the writing was careless. It is that prose about
the standing of evidence is the hardest prose in this book to get right, and the
writer is the worst reader of it.

**Dispatch the audit in the same session as the writing.** It cost one agent and
it found six defects in nine paragraphs.

## A disclosure naming one of two reads as a partial disclosure

Chapter 5 named LRAA and disclosed that the book's director is an author of it.
The same name stands second on the author list of the reference-free assembler
the chapter also describes, and that went undisclosed. The research file's own
lead had already named the problem in those words.

The repair keeps the distinction the records insist on: what this project
records is that its director is an author of one method, and what the two author
lists establish is that they carry the same name. Those are different strengths
of evidence and the callout now states each as what it is.

## Do not `git add -A` while agents are writing into the repository

On 2026-12-12 five agents were writing hand-backs and merge blocks under
`research/reviews/` while the orchestrator committed a chapter change with `git
add -A`. The commit swept up four agents' half-finished files under a message
about something else. Nothing was lost, and nothing was corrupted, but the
history says the wrong thing in that commit and a reader cannot tell which
version of those files was committed.

**Name the paths.** `git add chapters/01-foundations.qmd research/01-foundations.yml`
is two more seconds and it cannot do this.

## The fifth haystack, and the one no gate can have

`check_claim_echo.py` compared each claim against the quotes stored **in its own
file**. On 2026-12-12 it was widened to every research file and found two claims
on the first run, each carrying eight words of a quote stored in a different
chapter's file. The scoping had looked natural, because a record and its quote
live in the same file; it was wrong, because **sources are cited from more than
one chapter**. A chapter 5 sentence rests on a claim recorded in the catalogues
file, and the chapter 2 and chapter 3 files share surveys.

That is the fifth defect of one shape here: **a gate whose haystack was scoped
to match the thing it was checking rather than the thing that could leak.** The
rule that falls out of five instances is worth stating flatly. **Scope a
haystack to what could leak, never to the needle**, and when a gate takes a path
argument, let that narrow the needles and never the haystack.

Widening cost speed, which is its own hazard: the quadratic version took the
whole-book run past two minutes, long enough that somebody would eventually
have narrowed it again to keep CI quick. One dict keyed by n-gram took it to
seventeen seconds. **A gate that is too slow to run gets narrowed, so the
performance fix is part of the correctness fix.**

**And there is a leak no gate here can see.** A claim can reproduce a span of
its own cited line that no record happens to store as a quote. `check_overlap`
and `check_claim_echo` both compare against stored quotes, which is the only
source text this project keeps, so neither can know. One such span was found in
`ANM-062` on 2026-12-12, eight words from `PMC8797185` L46, and it was found by
a human reviewer reading the line beside the claim. Nothing mechanical would
have.

What follows for a reviewer: **when you open a line to check a figure, read the
claim beside it for the source's wording as well.** You are the only detector
for that case, and a records review is the only pass that has both the line and
the claim in front of it at once.

## Saving a hand-back out of a transcript carries the harness's wrapper with it

Nine review files in `research/reviews/` were extracted from session transcripts
on 2026-12-12. Every one of them carried the harness envelope the report arrived
in: the `<agent-message>` and `<system-reminder>` tags, and the harness's closing
paragraph, which ends by telling its reader to reply by `SendMessage` to a
`from=` address.

Inside a repository file that paragraph is **text**, not harness output. The
next agent to open the file meets a block that looks exactly like the frame its
own harness uses, carrying an instruction. A chapter 6 repair agent found it,
treated it as data, said so in its hand-back, and asked for it to be stripped.
That is the right handling and it should not have had to happen.

**When you save a hand-back, save the report and not the envelope.** The report
is the indented body between the tags.

Two further cautions, both learned by getting this wrong:

- **One turn can carry two hand-backs.** A strip that takes the text between the
  first opening tag and the first closing tag will silently delete the second
  report. That happened here, to `reviews/bylines/PASS-2026-12-12.md`, and was
  caught only by reading the diff before committing. Prefer removing the framing
  lines in place over reconstructing the file from a span.
- **Read the diff of a mechanical edit before committing it**, and look at what
  was removed rather than at what remains. The line count looked plausible; the
  removed lines were the evidence.

## A repair pass works through prose and under-fixes the table beside it

Chapter 6's review was applied on 2026-11-22 and twenty-nine of its findings
were fixed. Of the fifteen that were not, **ten had been fixed in the body and
left standing in a table cell, a heading, or the second half of the same
finding**. The same shape turned up in chapter 13 on 2026-12-12, where a
correction pass fixed the Assay column of the seven rows it had just added and
left the identical fault in the five rows beside them.

A table cell is prose that does not read like prose. When you repair a sentence,
grep the chapter for the figure, the phrase and the claim id, and fix every
instance, including headings, captions and table cells.

## When the book may state a byline fact, settled 2026-12-12

A chapter 6 reader found this project asserting byline facts at six sites in one
chapter and refusing them at a seventh **for the same reason**, and was right to
say that needed a ruling rather than another agent's judgement. Here it is.

**Behind a citation, a byline fact needs a claim.** "Those two papers share
three authors [@key]" is a statement about what that source says, and a source
that prints an author list is saying it. If no claim carries the relation, the
sentence may not be written that way, however true it is.

**In the book's own voice, it does not, provided the voice is audible.** The
book may say: *the author lists this project records for the two papers share
three names, read from metadata rather than from a byline in a document.* That
is the book reporting its own reading of its own records, which it is entitled
to do and which `## The book may state what its own corpus holds, in its own
voice` already allows. What it may not do is say it flatly, as though a source
had said it.

**So the test is not whether a claim exists. It is whether the sentence
attributes the reading to a source or to this book.** Six of the seven chapter 6
sites are fine on that test and the seventh is fine too; the inconsistency was
never about what could be said, only about where the sentence put the
responsibility.

**And a note is not a third option.** A byline relation sitting in a `note:` is
a kind-1 fact, anchorable in the author lists themselves, so the answer is to
promote it rather than to write it or to stay silent. Two chapter 6 records,
`CAN-120` and `CAN-121`, both carry the CD44 relation in their notes, which
makes it promotable and makes the chapter's silence a gap rather than a
restraint.

**The strongest form, still preferred where it is available:** one document that
prints both its own byline and its own reference entry for the other paper. Then
a single source establishes the whole relation and the sentence can cite it.
That is the `PRO-390` shape, and the byline passes of 2026-12-12 reached it for
most of their records.

## An absence found through a truncating pipe is not an absence, settled 2026-12-18

Three separate record passes reported this on one evening, independently, and
one of them nearly shipped a false claim on it. It is now the most common way
this project reaches a wrong conclusion about a source.

**The shape.** An agent greps a document for a term, reads the output, finds
nothing, and writes that the source does not say it. The grep found it. The
output was elided.

**Where the elision comes from, measured 2026-12-19.** Two paperclip commands
share the verb `grep` and are not the same operation, and the only thing that
distinguishes them is the path.

- `grep PATTERN /papers/` is a **corpus search**. It returns one centred
  window per matching paragraph with an ellipsis at each end. Measured on
  `co-transcriptional manner`: the window ran about 240 characters out of a
  2,346-character line, cut at both ends.
- `grep PATTERN /papers/<id>/content.lines` is a **real grep**. The same
  pattern against the same document returned that line whole, all 2,346
  characters, and a grep for `the` across the whole document returned 63 KB
  with nothing dropped.

An absence found by the first form is not an absence. It cannot be, because
that form never shows a whole line. Re-run it against the document's own
`content.lines` before concluding anything.

**And never cluster short flags on a paperclip grep.** Measured 2026-12-19 on
0.9.18: `grep -ni uacuaac <doc>` returns "(no matches found)" while
`grep -i -n uacuaac <doc>` finds the term on L38. A clustered group is
discarded whole and in silence, so `-ni` runs case-sensitive and `-nc` returns
paragraphs where a script expects an integer. An unknown flag is ignored the
same way, and a usage error exits 0. **Write every flag separately.** This is
the real cause of the `-niE "polyaseqtrap"` false negative recorded on
2026-12-04, which was filed as a broken `-i` and was not one.

**paperclip announces every truncation; the passes read past the
announcement.** `cat` on a whole document prints `[~20980 tokens total,
showing first ~1000 chars]` and then stops. `head -n 40` returns long lines
intact and prints `[and 201 more]`. Neither is silent. A terminal cutting at
its width, and `sed` or `cut` in the pipeline discarding the rest of a line,
are silent, and those are ours. One source line in this corpus runs to 1,500
characters with the term at its far end.

**What it cost.** A chapter 8 pass concluded a cross-chemistry check was
absent from a paper when it was present. A chapter 2 pass reported no donor
count in a body that gives one, and in the same session wrote a claim calling
an epitope "carried by the constant region" when all three are on variable
exons. A chapter 9 pass wrote up a row wrongly before re-reading the lines
whole. None of the four gates can see any of this, because a claim built on a
line nobody read whole still verifies against the fragment that was read.

**The rule.** Before any sentence of the form *the source does not say X*, and
before any claim that rests on what a line contains, **dump the line whole to
a file and read the file.** Not the grep output, not the terminal, not a
piped extract. State in the report which lines were read whole and which were
read through a filter; the three passes that found this all disclosed it, and
that disclosure is what let the error be caught.

## A claim may not reproduce its own source's words, settled 2026-12-19

`check_claim_echo.py` compares a claim against the **stored quotes** in the
records. It cannot see the other direction: a claim reproducing a span of the
source line it cites, where no stored quote happens to carry that span. Three
separate passes found that by hand on one evening, in records written that same
day, and `check_claim_echo` reported zero on every one:

    TECH-318  "as a method for identifying differential splicing events"
    TECH-319  "an alternative approach for finding alternative splicing patterns"
    TECH-320  "208 patients with a panel of 117 genes"
    SCS-398   "transcription factors chromatin modifiers and rna binding proteins"
    SCS-420   "cd8 t cells from three healthy donors were"

A claim is published prose in all but name, because every sentence in the book
is written from one. An eight-word run shared with the source is the defect
`check_overlap.py` exists to stop, arriving one step earlier in the pipeline
where nothing was looking for it.

**`scripts/check_claim_source_echo.py` now looks for it.** Run it on a block
before the block is merged, which is the moment the defect is cheap to fix:

```
python3 scripts/check_claim_source_echo.py research/blocks/<block>.yml
python3 scripts/check_claim_source_echo.py research/09-catalogs.yml --n 6
```

It reads every cited line out of the corpus through `paperclip`, one subprocess
per line, so it is a report and cannot be a gate: a book-wide run is minutes.
It reuses `verify_claims.py`'s own readers, so `/fda`, `/trials`, `/proteins`
and clipboard documents resolve exactly as the verifier resolves them, and it
reads the cited lines **unpadded**, because a span sitting on an uncited
neighbour is a different finding and belongs to the verifier.

Exit status is always 0. A span with no synonym available, such as a gene name
or an assay name, is a finding to disclose in the note rather than a defect to
fix; a span of ordinary prose is a defect.

## A supplement cannot be anchored at all, settled 2026-12-19

`verify_claims.py` resolves a record's `doc_id` to that document's own
`content.lines` and checks the stored quote against the cited line of that file
(`corpus_root` and the fetch beside it). **A supplementary table or figure is a
different document, so no line of one can be cited, and a quote taken from one
cannot be verified by anything in this repository.** A figure legend inside the
body is a line, and `SCHEMA.md` already bars a caption as a sole anchor, so
between them the two rules put every number that lives only in a supplement
outside what a claim may carry.

This is not the same as the material being unreadable. A chapter 6 pass read a
supplement's headings whole and settled a patient count at two, then could not
claim it. What it could claim was what the body says about the same figure, and
that is the pattern to follow: **go back to the body for a statement that
licenses the sentence, or write nothing.**

**And a paper's own cross-reference into its supplement can be wrong.** That same
pass found the body pointing at "Supplementary Table 3" for baseline patient
characteristics, where Table 3 is the adverse-events table and the
characteristics are in Table 2. An earlier pass had taken the paper's word for
it and recorded the wrong table in a note, which then sent this pass to the
wrong place. Read the supplement's own headings rather than the body's pointer
to them.

## A record the line-oriented grep cannot see, settled 2026-12-19

`research/09-catalogs.yml` holds 512 records. A pass that enumerates records by
matching `^- id:` finds 482, because in 30 of them `id` is not the first key.
Measured book-wide the same day: 30 of 3,549 records, all of them in that one
file. The ids are CAT-032, 039, 164, 178, 192, 196, 203, 207, 209, 210, 218,
225 to 227, 230, 231, 244 to 247, 251, 253, 254, 258, 260, 263, 265, 273, 274
and 360.

**So any verdict of the form "a grep of all 497 claims returns none" is unsound
by up to 6 per cent of that file**, and the register of owed records contains
fifteen such verdicts for chapter 9 that a later pass showed to be false. Two
causes compounded there: the stale count, and the enumeration method.

**The rule.** Enumerate records with `yaml.safe_load`, never with a line
pattern. A record is a mapping and its keys have no guaranteed order; nothing
in `SCHEMA.md` promises `id` comes first, and `merge_blocks.py` preserves
whatever order a block was written in.

**And scope the pattern, not the needle.** A chapter 2 sponge grep used
`sponge|Porifera|Sycon|Amphimedon` and missed *Oscarella carmela*, which is
the two-haystack rule arriving in a new place: a pattern narrow enough to
match only what you expected cannot tell you what is there.
