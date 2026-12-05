# Where this is up to, and what to do next

Last worked 2026-12-04. Everything below is on disk and committed; nothing
needs to be rebuilt from a session transcript.

## State

| chapter | records | reviewed against sources | corrections applied | prose |
|---|---|---|---|---|
| 1 foundations | 268 | yes | yes | 18,729 words |
| **2 animals** | **164** | **yes + coverage pass + animal-tree research** | **yes** | **7,539 words, needs a build** |
| **3 plants, fungi, other** | **319** | **yes + coverage pass + research** | **yes** | **12,906 words, needs a build** |
| 4 technology arc | 231 | yes | yes | 9,662 words |
| 5 long reads | 128 | yes | yes | 6,634 words |
| 6 cancer | 163 | yes | yes | 10,465 words |
| 7 neuro, Mendelian | 388 | yes, 6 blocks | yes | 13,446 words |
| 8 single-cell, spatial | 282 | yes, 3 blocks + 5 prose | yes | 13,564 words |
| **9 catalogues** | **497** | **yes: 6 blocks, note audit, 3 promotions, 4 reviews, 2 gap passes** | **yes** | **18,398 words, revised** |
| **10 variants, QTL** | **366** | **yes, 7 blocks, corrected, digits closed** | **no** | **2,010 words (old)** |
| **11 transcript to protein** | **334** | **yes: 7 blocks + matrix, corrected, promoted** | **no** | **2,548 words (old)** |
| 12 proteoforms, drugs | 137 | yes, incl. BRAF block | yes | 6,300 words |
| 13 accounting | — | — | — | 837 words (old) |

Book total 124,374 words by `scripts/wordcount.py`. All seven CI gates pass,
and 2,972 claim records verify byte-exact.

## Done on 2026-12-04

### Chapter 7 is finished

1,968 to 13,446 words, twelve sections, from 312 records grown to 388. The
chapter's section order is `sec-brain-splicing`, `sec-mapt`, `sec-tdp43`,
`sec-other-lesions`, `sec-retina-splicing-factors`, `sec-sma`, `sec-dmd`,
`sec-scn1a-poison-exon`, `sec-mendelian-fraction`, `sec-rnaseq-diagnosis`,
`sec-splice-prediction`, `sec-nof1`. All 388 records verify with 0 problems.

Eight writers wrote ten sections from inputs carrying record notes. Four prose
reviewers then read the chapter. Two sections written in November, before the
notes reached writers, were rewritten rather than patched: a reviewer found 30
defects in their 115 factual sentences, about four times the rate of the
sections written from note-carrying inputs. Three therapeutics sections were
revised in place and gained the accelerated-approval contrast, which is now
anchored on an FDA dataset with one row per product.

**The lesson of the pass.** The notes had never been audited, and they are what
every writer is told to obey. Sending agents to turn notes into citable claims
found 22 note defects, overstating about as often as understating, and three
times the source supported something stronger than the note claimed. Those are
in `research/reviews/ch07/NOTE-DEFECTS.md`.

One sentence was deleted and deliberately not replaced: no record states
zorevunersen's regulatory status, and a corpus search finding no regulatory
document is not a source. The gap is in the promotion queue.

### Chapter 8's corrections are applied

150 of 226 records replaced. All 226 now carry a `note` with a `tier` string;
33 had no note at all. The three findings the reviewers called most
load-bearing were all real: a cross-species claim running the wrong way, an
inverted ten-author byline hiding a four-record laboratory overlap, and two
records stating 144 cells where the analysis used 107.

### New tools

- `scripts/writer_input.py` builds writer inputs straight from a research file,
  emitting `note` and the routed `leads` and withholding `quote`, `lines` and
  `anchor`. **Use this, not `claims_digest.py`, to dispatch a writer.** The
  digest prints `note:` only for leads, so a writer given the digest cannot see
  the caveat that decides what a claim may say. That defect had already shipped
  into chapter 7 once. The header line now also prints `PREPRINT`.
- `scripts/merge_blocks.py` merges per-agent claim blocks by id without
  reflowing, detecting the file's PyYAML dump width with difflib. The widths
  differ per file: ch08 is 100, most are 105, ch06 and ch12 are 110.
- `scripts/check_copyedit.py` compares a file before and after a copy-edit on
  citation keys, numeric tokens, heading identifiers and image paths. Citations
  are a set and numbers a multiset, because folding two sentences that cite one
  key legitimately drops a bracket. **Run `check_overlap.py` after a
  copy-editing pass too**: splitting a sentence can expose a run of source
  wording the original broke up, and one did.
- `scripts/check_review_leak.py` gained `--base`, a strict mode comparing every
  corrected field against the whole review report minus spans the record
  already had. Read every hit and expect most to be fine; it is a reading list,
  never a pass/fail count.

## The next five things, in order

### 1. Chapter 8's remaining promotion queue

Chapter 8 is written, reviewed by five readers, edited for what carried no
argument, and revised. What is left is a second promotion round, and it is
worth doing before chapter 9's prose rather than after, because the same
defect class will recur there.

`research/reviews/ch08/PROMOTIONS.md` holds the queue. The reviser left these
untouched on purpose, since fixing one by writing a note's content into prose
is the defect the whole pipeline prevents:

- Nine byline and dataset relations from the reviewers' blocking set that the
  first promotion round did not reach, including two counts from one shared
  dataset that a reader will take for an arithmetic error, a comparison refereed
  by one of its players, and a benchmark's own yardstick.
- One lead-based absence still standing in the prose, an unscoped superlative
  about a switch measured beside a flat gene total.
- Two counts from one experiment printed two sections apart with nothing
  joining them, which the source does not explain, so this one needs a ruling
  rather than a record.
- Three records the chapter presents as separate strands that one of their own
  notes says are one line of work.

**134 words of cuts are blocked behind that queue**, on sentences the editor
listed and the reviser could not touch because they carry Group A content.
Release them once the promotions land, and the two 3'-end sections lose the
proportion problem the editor named.

### 2. Chapter 9's prose, which is where the real work is

**The records are done: 407 claims, all corrected, all tiered, all verifying,
and the promotion pass is finished.** That is the thing chapter 8 proved has to
happen before the writers, and it has. 93 new records and 46 amendments turned
the independence findings into claims a writer may cite: the ratio of hidden
dependences to claims stating their own went from 31-against-1 to roughly
31-against-45.
Seven duplicates were dropped after their quotes were found to overlap, three
new records were written, and three auditors read every note before any writer
was dispatched. `research/reviews/ch09/NOTE-AUDIT-SUMMARY.md` is the file to
read first.

**All three auditors judge this chapter more exposed than chapter 8, and for a
reason that changes the order of work.** On chapter 8 the notes carried caveats
about claims. Here, for the independence class, the note *is* the result the
chapter argues from: "the winner is the authors' own tool" is not a caveat on a
figure, it is the thesis. In one range there are 31 hidden dependences against
exactly one claim that states a dependence of its own, and the chapter's three
set-piece comparisons are each a party scoring itself.

**Three claim-level rulings remain, and the writers wait on them**, because a
writer obeys the claim:

- One claim opens by saying a study "reached the opposite conclusion" to
  another. With the third study now recorded, the four records bearing on that
  question do not measure the same quantity on the same unit, and the settled
  position is that no sentence may state a count of results on it. An assertion
  of opposition is a count of two.
- Two records rest on one line of one paper and state the same two findings with
  non-overlapping quotes, which looks like an undeclared duplicate pair.
- One record's "two of the seven" does not match its lines, which give two genes
  plus six on one passage and a differently counted set of seven elsewhere, with
  nothing saying whether they are one experiment counted twice.

The thirteen claims that disagreed with their own notes are **fixed**.

Two things the audit found that no promotion pass can fix, and which
`research/SCHEMA.md` now explains: a note holding a *rule for the prose* can
never become a claim, because there is no line to anchor it to, and a note
holding this project's own judgement cannot either, because promoting it would
attribute the project's reasoning to a paper. The prose is still the old 1,944 words
and **its closing argument runs the wrong way**, which the records now say
plainly: the cost of a surplus of models is measured and small, rather than
unmeasured. See the tail of `research/reviews/notes-ch09.md`, headed "Checked
against the sources", for the thirteen research-pass findings that do not hold
and must not be inherited.

Before dispatching writers, do what chapter 8 taught: **promote the
independence notes to claims first.** On chapter 8 the five prose reviewers'
highest-value findings were all qualifiers no writer was permitted to state,
which cost a full writing pass.

`research/reviews/ch09/corrections/RULINGS-OUTSTANDING.md` holds what the
corrections passes could not settle: eight pairs of records whose quotes
overlap, fourteen records owing the other half of an anchor declaration, three
facts the caption ruling left homeless, and a third study on the isoform-count
question that must become a claim before any sentence calls that question
settled.

### Every stored quote in the book verifies, and the check is now strict

All **3,069** records across twelve files pass `verify_claims.py`, including the
tightened quote test added on 2026-12-05. Before that date the test read one
line either side of every cited line, so a quote living entirely on an uncited
neighbour verified clean. It now tries the cited lines alone first.

Two records failed when the padding came off and **neither was a defect**. Both
cite an FDA label where `paperclip cat --lines N-N` and `paperclip grep -n`
disagree on line numbers past about line 1000. The records were anchored with
grep and are right; the verifier reads with cat and was a line out. A
padding-only match is now resolved by grepping for the quote rather than
reported as a defect, so a correct record is never "fixed" into citing a line
that does not carry it.

`check_claim_digits.py` took the same padded text and is strict now too, which
is why chapter 10's count jumped from a handful to 36. Those are not new
errors; they are records that were always under-specified and were invisible.

### 3. Chapter 10's corrections, then its promotion pass

**All 355 records are read against their sources**, seven blocks, 132 defects.
`research/reviews/ch10/SUMMARY.md` is the file to read first.

**The arithmetic is clean and that is the finding.** Every number in every claim
sits on a cited line with the right denominator, units, cohort and arm, with two
exceptions in 355. So the 132 defects are almost entirely sentences about the
evidence, and chapter 10 is the worst of the five chapters where that has held.

Order of work, which chapters 8 and 9 settled: corrections first, because a
claim that disagrees with its own note makes a careful writer produce a defect
by obeying it. Then the note audit and the promotion pass, before any writer.

Three things specific to this chapter:

- **Two notes deny something true**, which is the direction nobody checks. One
  says an author overlap must not be assumed where the record's own resolved
  author field shares four names including the first author. One calls its
  record the sharpest bound on every colocalisation fraction the chapter prints,
  where the cited line says the limitation is not inherent to the method.
- **Five notes across two works say no journal version was located** and both
  are in the corpus; a third record's published version gives a different count.
  Do not act on this with a blanket DOI update: one stored quote carries
  thousands separators the published version drops, so it needs re-slicing or
  verification fails.
- **The oldest block declares no tier at all**, exactly as chapter 9's did, and
  its notes are nearly absent.

### 4. The tree of life: what the two coverage passes established

**Read `research/reviews/BOUNDARY-ch02-ch03.md` first.** Two independent
coverage passes ran one per chapter, neither reading the other's work, and
**both reached for the same cross-eukaryote survey from opposite sides while each
assigned the animal interior to the other's chapter.** That is why the territory
was empty. The boundary file settles ownership and carries one later
qualification: the architecture mechanism is **not** symmetrical, because the
keystone paper declines the intron-retention mirror, so chapter 3 may not
inherit it from chapter 2.

**Chapter 2 had no animal tree, and neither did the book.** Of its original 125
records, 117 were fly, mouse, human or unlabelled mammalian cells. Words absent
from every chapter included bilaterian, sponge, cnidarian, ctenophore,
placozoan, cephalopod, RNA editing, amphioxus, lamprey, mollusc, echinoderm and
zebrafish. 39 records now address that; nine of those twenty-two words now
appear in claim or topic text and thirteen do not.

**It is not yet a tree, and the research pass said so.** Twelve of its 39 new
records come from one survey whose senior author and institution are shared with
the chapter's re-wiring thesis, which the chapter must declare in the voice it
already uses for single-laboratory dependence. **The block adds no worked case:
no named gene outside a model organism with an isoform-specific intervention and
a measured outcome.** So the next pass there is a case pass rather than another
survey pass, and the painted-turtle paper an earlier pass found and discarded
for not being human is where it should start.

**Chapter 3 is a plant chapter, not a fungal one**, which is the reverse of what
the orchestrator reported: 57 per cent plant by records, 47 by words, fungi at
half that, everything else at a seventh. Its coverage report states its own
evidence standard — snippet strength from search matches, no whole-line reads —
so **nothing in it becomes a claim until its lines are read whole**, and its
research pass was told to report which characterisations did not survive that.

Its verdict is that the count was the wrong worry: the chapter is a taxon tour
with a first-rate methodological frame at each end, and that frame argues about
measurement where this material's whole point is that outside the animals is the
only place the book's definition of an isoform can be tested rather than
assumed.

### 5. Chapter 9 wants a second promotion pass, for three facts

Three promotable kind-1 facts were named by chapter 9's own promotion report as
not attempted, and the orchestrator then mistakenly put them in chapter 11's
brief, where that pass correctly found nothing matching them and sent them back.
They are in `research/09-catalogs.yml` and they are still promotable:

- **DONE as a narrower fact.** One filter is credited by name to an earlier
  publication whose four authors are **none of them on the citing paper's
  19-name byline**, computed by script. "Rather than tools entered by their
  developers" was **declined as this project's judgement**, and the paper's own
  text is why: one of its lines credits a personal communication from someone on
  no author line, so absence from a byline is not absence of involvement.
- **DECLINED, on a standing ruling of this project's own.** An earlier rulings
  pass found the relation between those passages could not be established and
  recorded on one record's note that no record may relate the two sets. A
  promotion pass does not relax another pass's ruling. The requested fact is
  also a document-scoped absence with no span to quote. A line-scoped form
  exists and would be promotable if the bar is lifted, which is the author's
  decision; it is recorded in a lead and on both notes so nobody re-derives it.
- that a novel-discovery threshold's default comes from the tool's own estimate
  of what the annotation is missing, with a withheld chromosome used to **check**
  that the rate is well calibrated. **DONE, and this entry said "calibrated by
  withholding", which is wrong**: the promotion pass read both lines and found
  the withholding is the check rather than the calibration. Three of this
  project's documents carried the wrong word and the record's own note had the
  right one.

### 5. Chapter 11's writers

**All 325 records are read against their sources and corrected**, across seven
id blocks plus a cross-block overlap matrix, and all 325 quotes verify
byte-exact. 253 records were replaced, which is 80 per cent of the file.

**No claim figure in the file was wrong.** Every reviewer checked and every
reviewer reported the same, which is the sixth chapter where that holds.

What the corrections established, and what is left:

- **The eighth pass paid for itself.** Seven reviewers on seven id blocks cannot
  see a relationship with a side in each of two blocks. The matrix found 65
  document pairs sharing an author name rebuilt byline-first, of which 53 are
  real, 36 were undeclared, and **exactly one pair in the file had been declared
  from both sides**. Chapter 13 and any future chapter get this pass by default.
- **Two illegitimate overlaps were resolved rather than declared.** One pair
  shared a byte-identical quote span and one had a quote that was a strict
  prefix of the other's, both stating the same finding, so a cross-declaration
  would have blessed a double count.
- **Promotions are the next pass.** Several agents named kind-1 facts that now
  sit in notes on documents their records do not cite, each with its lines. Two
  stand out: a tonsil-only scope for two percentages a note had read as spanning
  29 tissues, and a shared analysis pipeline behind a comparison the chapter
  treats as outside.
- **Two hand edits `merge_blocks.py` cannot do**: a `leads` entry naming the
  wrong id range for a preprint, and a second naming three records as an earlier
  preprint revision's. The tool can only append leads.

### 5. Chapter 11's older siblings

316 merged records, none reviewed. Same shape: seven blocks of reviewers, then
corrections, then the note audit, then promotion, then writing.
`check_claim_digits.py` is now trustworthy and worth running over the file
first, since it is cheap and finds the off-anchor figures a reviewer would
otherwise hunt by hand.

### 5. Chapters 2 and 3, the author's own priority

The largest remaining piece of work, and the one the author chose on 2026-12-04.
Not started. A research pass then a writing pass on both, to the depth the
subject asks for rather than to a word count.

### 6. Superseded: finish chapter 8's prose

Inputs are built and committed in `research/drafts/ch08/`: `routes.json`,
`SECTION-MAP.md` with all seventeen sections and their fixed headings,
`WRITER-BRIEF.md`, and `W1.md` to `W10.md` (there is no W6; W5 and W6 were
merged). Nine writers were dispatched on 2026-12-04 and write to
`out-W*.md` in the same directory.

Five section identifiers are linked from other chapters and must survive
verbatim: `sec-sc-structure` (chapters 11 and 13), `sec-isoform-only`
(chapters 5 and 13), `sec-brain-atlas` (chapter 5), `sec-sc-methods`
(chapter 5) and `sec-sc-apa` (chapters 11 and 13). The `#fig-within-cell`
block must survive byte-identically, and it is banked at
`research/drafts/ch08/fig-within-cell.block`.

Two records come from other chapters' files, because a second bibkey for one
work fails a gate: `LR-035` (appended to W1) and `FND-259` (appended to W10).

Then write the chapter's opening passage, assemble, run a copy editor with
`check_copyedit.py` as its guard, run `check_overlap.py` again, and run the
gates. Budget about 10,500 words.

### 2. Review chapters 9, 10 and 11, then write them

989 merged records, none reviewed. Five chapter 9 reviewers were dispatched in
November and stopped at a pause, having produced nothing; re-dispatch from
scratch. Use five or six at a time: the corpus rate limit is about 25 search
starts a minute shared across every agent running, while `grep` and `cat` are
not limited.

Suggested blocks: chapter 9 as CAT-001..053 plus 101..150, 161..219, 221..279,
281..337, 341..390. Chapters 10 and 11 split similarly.

`research/reviews/notes-ch{09,10,11}.md` hold the research pass's own findings,
including several that overturn live chapter text. Do not take them on trust;
each needs checking against the documents. The ones to check first:

- Chapter 9's closing argument may have its direction wrong. `CAT-047` turns
  "may instead hinder" into "degrades"; `CAT-351` has 50 per cent surplus
  models costing about 1 per cent of correlation against 10 per cent for
  omission; three studies find the larger annotation *more* accurate; and no
  measurement in the corpus varies catalogue size and shows an isoform-level
  cost.
- Chapter 10's reclassification figure points the wrong way: the chapter
  carries a projection where every observed series runs opposite, on
  denominators that must not be lined up.
- Chapter 10 calls a cleared assay an "intrinsic-subtype" test. That phrase is
  in neither clearance, and the labelling explicitly excludes therapy
  selection. "CE marked" has nothing behind it and cannot get it from this
  corpus.
- Chapter 11's "two independent directions" cites a statement whose two named
  authors are both authors of the citing paper.

**Before starting chapter 9, put the proportions question to the user.** It is
the first item under "Two things the user should decide" below, and the answer
decides whether 9 to 11 exhaust their records or select from them.

### 3. The records passes that chapter 7 and 8 left open

- `research/reviews/ch07/PROMOTIONS.md` holds the round-two promotion queue: 13
  requests from the n-of-1 rewrite, 9 from the fraction rewrite, 7 from a
  therapeutics revision. Highest value: zorevunersen's own regulatory status,
  the fourth FIREFISH death and its March 2020 cut-off, Voskobiynyk's
  non-independence from the discovery paper, and the chemistry class of the
  other three Duchenne drugs.
- Record defects routed to a records pass. `NEU-187`'s claim equates a
  regulatory study code with a published trial while its own note forbids it,
  and NEU-502/504 now link both pairs so it is resolvable. One sentence is
  attributed to two different papers under two bibkeys (`NEU-244` against
  `NEU-253`). `NEU-227`'s per-genotype counts contradict its own summary. Five
  chapter 8 anchors disagree with their own `lines` in untouched blocks.
  `research/ALLOCATION.md` needs an entry for `bio_654e1f147131` and, per
  chapter 8's LEAD 11, four more.
- **Read the milasen primary**, so chapter 7's n-of-1 section can say what the
  drug blocks. Four corpus documents give three answers and the primary is
  abstract-only in the public corpus, so this needs the clipboard route.

### 4. Chapter 13 last

It restates the home chapters' figures, adds no new source and computes no
totals, so it cannot be written until 7 to 11 are final. Its accounting table
already takes three rows from chapter 8's `sec-isoform-only` and `sec-sc-apa`,
and chapter 8's LEAD 19 says the five numbers in this project for "isoform
change without gene change" measure four different things. The table must carry
the axis, unit, denominator and thresholds per row or it will read as one
spread.

### 5. The fable review, last of all

`Agent` with `model: "fable"` and a fresh subagent type, **not** `fork`, which
ignores the model override. Read-only. Give it the chapters and the record
files, not a list of findings, and ask for cross-chapter contradictions where
one quantity carries two values, chapter 13 against its home chapters, and
claims about the evidence. Have it write to a file. One agent over 120,000
words will thin out, so consider one per part. Verify every finding against the
records before applying anything.

## The two decisions the user made, 2026-12-04

Both were put to the user and both were answered, so neither is open any longer.

- **Chapters 2 and 3 are to be deepened**, rather than holding chapters 9 to 11
  down to make the proportions work. "Across the tree of life" is the book's
  centre by the user's own instruction, and chapter 2 at 7,539 words is
  currently its shortest deepened chapter. This is a research pass and then a
  writing pass on both, and it is the largest remaining piece of work in the
  book. It is not yet started and it is not blocking anything else.
- **The word-count target is raised to 145,000 to 160,000**, rather than
  selecting records to stay near 115,000. `CONTRIBUTING.md` now carries the
  arithmetic.

**And one instruction that qualifies the second.** Text must be meaningful and
purposeful; the raised target is not permission to add words. The failure it
names is a record written up because it exists rather than because something in
the chapter depends on it. Chapter 8 was edited on exactly that test after it
was written, by an editor whose only job was to find what carried no argument.
Every chapter from here gets the same pass.

## Superseded: what the user was asked

- **Chapter 2 is the book's centre by the user's own instruction, and it is its
  shortest deepened chapter at 7,539 words.** Chapter 1 at 18,729 nearly equals
  chapters 2 and 3 combined, and chapter 7 at 13,446 is nearly double chapter 2.
  Nothing in those chapters is wrong, but the proportions now cut against "the
  tree of life section deserves much more content and attention than other
  parts of the book". Either chapters 2 and 3 grow, or 9 to 11 select rather
  than exhaust.
- **The word-count target will be overshot.** Chapter 7 came in at 35 words of
  prose per record and chapter 1 at 41. At those rates chapters 9, 10 and 11
  land near 12,000 each and the book near 140,000, against the 105,000 to
  115,000 in `CONTRIBUTING.md`. Either select records rather than exhausting
  them, or raise the target.

## Three longstanding items

- Three glossary terms rest on no source and await the user's sign-off.
- Four chapter 1 figures are specified but not drawn, in `ch01/FIGURES-TODO.md`
  in a session scratchpad, each needing a light and a dark variant and a
  manifest entry.
- `scripts/check_claim_digits.py` is fixed and can be trusted, 2026-12-04.
  Matching is now on digit boundaries, so "27" no longer passes on "127",
  "1,270" or "0.27"; there is a twelve-case test of the matcher in the session
  log. A failed read is told apart from a finding, and **the test is the
  `L<n>:` label, not the return code**: on a document that does not exist
  `paperclip cat` exits zero and prints only a timing line, which is why
  checking the return code alone catches nothing. Lines are cached per
  document, and the clipboard documents are readable at last, because `fetch`
  went down the `cat --lines` path that answers "Document not found" on them.
  That last one mattered: the four PDFs behind the BRAF case live there, so
  chapter 12 was the one chapter this check could not look at. A claim naming
  its own source's year is no longer flagged, which is the one year SCHEMA
  allows inside a claim.
