# Defects in PLAN2.md, found by the writers working from it

The writers are checking the plan rather than obeying it, which is what the
brief now asks for. These are the plan's own errors, collected so they are fixed
once rather than argued twice.

## 1. The non-circularity licence is false. CORRECTED IN PLACE.

The plan said the curated-rules-against-heuristics comparison "is not circular,
because neither convenience heuristic is an input to curation". CAT-140, routed
to the same writer's block, says the curated pipeline's composite score combines
**transcript expression and CDS length** — so both heuristics' quantities are
inputs to one of the two rules under test. A second record states a further
circularity, that one rule's principal isoforms feed the other's curation.

The licence came from the orchestrator's brief before it reached the plan. Both
occurrences in `PLAN2.md` now carry the correction. **The resolution is to state
the finding plainly and unhedged and let each circularity go where a record puts
it**, which is a better reading of the original instruction: the first draft's
defect was qualifying the result, so the fix is to stop qualifying rather than to
add a sentence about the evidence that no record supports.

## 2. The plan contradicts itself on one dependence record

Its `Changes` paragraph lists the three names in a paper's own reference entries
among the byline arithmetic to **cut**. Its dependence table marks that same
record **KEEP**, with that exact consequence.

The writer kept a fourteen-word clause and gave its reason: without it, the
section's step from printed names to one party has no antecedent anywhere. That
is the right call, and the plan's two statements should be reconciled to it.

## 3. The budget arithmetic includes a cut with nothing to cut

One section's budget subtracts "60 of release-numbering bookkeeping" from the
measured length. **No such passage exists in the chapter.** So that section's
budget was 60 words short before a word was written, and the writer's overrun on
it is partly my arithmetic rather than its prose.

Two smaller cases of the same kind, both reported with the real figures: a
sentence the plan budgets at 20 words is 14, and two sentences it budgets at 45
total 36. **Where a plan budgets a cut, it should name the text being cut**, so
the writer can measure it rather than inherit an estimate.

## 4. Three absences the plan asks for but the brief forbids

The plan asks for sentences stating that a paper does not say something; the
brief's new rule is that an absence is an assertion and needs its own claim.
Where the two collide the writers have correctly left the fact out, written
nothing in its place, and requested the promotion. The plan should carry the
promotion request rather than the sentence.

Document-scoped and therefore promotable:

- That one paper's benefit sentence carries no citation and offers no evidence
  on its line. **This is half of why the narrow finding about the duplication is
  the right one**: not only is one side speaking, its statement is unsupported
  in its own paper.
- That a paper declines to say which way a capture library built from one of two
  catalogues biases the comparison between them. Without it the capture design
  sits as a bare scope fact and a reader may supply a direction.
- That no body line in either coverage source relates one project's release to
  the other's version, so the two figures cannot go on one axis. Without it a
  reader may take the non-reconciliation for this book's oversight.
- That one project reports no per-release rate of addition, revision or
  withdrawal, its numbers being in a figure only.

Not promotable, and needing an author sentence that names the search: that no
purpose statement from the second annotation project exists in anything read.
**That is what turns "only one of the two parties is speaking" from an
observation about one citation into a finding**, so it is worth writing properly.

## 5. What the writers are doing right, so it is not undone at assembly

- **Three of four sections in one block are PATCH**, so reviewed sentences are
  carried across unchanged and only the named edits touch them. Only the
  re-framed set-piece was re-drafted. Do not let an assembly pass or a copyedit
  rewrite patched text.
- A writer removed its own draft clause "and nothing in it settles which",
  because that is a new absence asserted behind a paper's citation and the
  record's note says the methods line does settle it. That is the brief working.
- A writer wrote a counting rule in the book's voice with no citation, because
  the rule is read off the contrast between two records' wording and is stated
  in neither. Correct, and the uncited clause must survive copyediting.

## 6. Lead 90 is stale: the bibliography blocker is already resolved

Two writers have now flagged that one source's placeholder DOI must be resolved
before the next bibliography build. **It was resolved earlier on 2026-12-05.**
PubMed lists that document under its archive with no DOI among its article
identifiers and a Crossref bibliographic query on its title returns no match, so
the record carries the archive url instead and its note records how that was
established. `build_bib.py --check` passes.

The plan's lead should be struck so a third writer does not spend time on it.
It also no longer reads on the build: `build_bib.py` now refuses to print a
placeholder at all, and omits an unresolved field while reporting it.

## 7. One absence in a section's `Argues` has no record behind it

A section's rationale asserts that both reference projects still annotate by
hand at a price nobody has published, and that one project's automatically
predicted models are kept under separate accessions. **No record in that
writer's file supports any of the three parts**, and the unpublished price is an
absence over the whole literature, which the brief forbids from a note and which
needs an author sentence naming the search.

The writer left all three out and pointed at the section that carries the
hand-curation thread. The same `Argues` line also calls a result "the firmest in
the subject", a superlative over the literature; the writer stated the figure
plainly and first instead. **Both are the plan writing prose rather than
specifying it**, which is the failure mode a plan has to avoid.

## 8. One equation the thesis leans on is in no claim

The chapter's sharpest juxtaposition is that a device approved in August 2024
maps to the older genome build while an accrediting body tells laboratories they
may carry both builds indefinitely. **No claim states that the device's named
assembly and the older build are the same thing.** The writer bridged it with
"the older build", licensed by two records, which is honest but leaves the
identity implicit.

It is a one-line promotion and the juxtaposition is worth making explicit.

## 9. A plagiarism check that could not be run, and what covers it

One writer shingled its prose at seven words against every review file and found
zero hits in the file that holds verbatim quotation from the papers and the
device approval, which is the result that matters. **But the accrediting body's
bulletin came from a later research pass, so that file does not quote it**, and
three of the writer's sentences follow their records' wording closely.

That gap is covered at assembly rather than left open: `check_overlap.py`
compares every chapter against all 3,069 stored quotes, including that
document's. It must be run and seen to pass before the chapter is committed.

## 10. An `Argues` line's arithmetic was wrong, and its own `Changes` line knew

Section 27's rationale said two of three platforms contributed less than a
quarter of their output to the shared set. **The shares are 23.6, 32.0 and 25.5
per cent**: one is under a quarter, all three are under a third. The same
entry's `Changes` line had it right and said so explicitly, so the plan
contradicted itself on the page.

A writer computed all three quotients from the record's four numbers rather
than taking either line on trust, wrote the `Changes`-consistent version marked
as the book's own division, and asked for the plan to be fixed before another
writer read it. It is fixed.

**The lesson for a plan: arithmetic in an `Argues` line is not evidence.** The
record's numbers are, and a plan that computes on them is doing the writer's job
in a place the writer cannot check without redoing it.

## 11. Two more places a record bounds the plan

- The plan told a writer to say that detection precision and sensitivity
  improved. **The record's note says its line reports an improvement without
  naming which metrics improved.** The writer kept the record's own verb, took
  the scored quantities from a second record that does state them, and drew the
  distinction in the book's voice. The record bounds the plan.
- One section's budget does not subtract the cut its own trap orders, which
  accounts exactly for that writer's shortfall against it. Same shape as defect
  3: a budget that charges for text it does not identify.

## 12. An absence that no promotion can produce, and which is worth an author sentence

A writer wanted to close the section on what would settle its argument: one
catalogue's novel fraction recomputed against a series of successive releases of
one annotation, which nobody appears to have published. **The plan's own trap
states exactly that**, but it is an absence over the whole literature, so no
line anchors it and no promotion pass can produce it.

The writer left it out and said what the passage loses: the section establishes
that the denominator moves and cannot say that the direct demonstration is
missing. **If the book says it, the sentence must name the search and belongs to
the author.** That is now the third such absence in this chapter, and they are
the clearest case for a short author's-voice passage rather than more records.

## 13. The cross-writer pointer resolves, checked rather than assumed

One writer wrote "Two reconciliation projects, which `@sec-conventions` dates"
and printed no date itself, because those records belong to another writer and
it could not verify the pointer would land. **It lands**: that section states
the first began in 2005 and names the lineage. No repair needed at assembly.

That writer was right to hedge rather than print a date it could not source, and
right to flag it. This is the second time today a writer has declined to assert
something true because the evidence sat in another agent's block, which is the
correct failure direction and costs one check to resolve.

## 14. Literature-scoped absences: now three, and they belong to the author

Collected because three separate writers have independently hit the same wall:

- No study rescored one catalogue against a series of successive releases of one
  annotation, which would be the cleanest demonstration that the denominator
  moves.
- No second-laboratory reproduction of a catalogue was found.
- No second round of one benchmark and no outside re-analysis of its submissions
  exists.

**None can become a claim.** A record's claim is anchored to a line, and no line
anchors a negative about the whole literature. The brief's rule sends each to
`PROMOTION REQUESTS`, and the promotion pass correctly cannot act on them.

So each is either written in the book's own voice **with the search named**, or
not written. Three writers have each said what their passage loses without it,
and in every case the loss is the same shape: the section can establish that a
quantity moves and cannot say that the direct demonstration is missing.

**This is the clearest remaining case for a short passage in the author's own
voice**, and it is a decision rather than a task.

## 15. A section's `Argues` asserts what its own `Trap` forbids

The entry for `sec-second-platform` opened its rationale with "Nothing in this
literature has been replicated". **The same entry's `Trap` forbids exactly that
sentence**, because it is an absence over the whole literature and no line
anchors it.

The writer wrote the scoped version — every reproduction figure in the section
is a second look rather than a repeat of the work, which is a statement about
the figures the section prints — and requested the wider one. Corrected in
place.

This is the third self-contradiction found inside one plan entry or between two
of its lines: a dependence marked cut in one place and keep in another, an
`Argues` whose arithmetic its own `Changes` line corrects, and now an `Argues`
its own `Trap` forbids. **A plan with a rationale line and a trap line can
disagree with itself, and the trap is the one to trust**, because it was written
from the record's own limits.

## 16. I relayed a reviewer's estimate as a measurement

My brief told a writer the pair of sections it was merging was "about 740 words
of per-study rates serving a one-sentence conclusion". That 740 is a reviewer's
estimate. **The plan measures the pair at 840 and budgets the merge at 520.**
The writer budgeted from the plan, which was right.

Small in itself, and the same failure as the others: a figure that passed
through a summary came out of it looking like a measurement. The writer had no
way to tell which it was except by checking.

## 17. A cut in one place removed a qualification in another, and a writer noticed

One record's note had become a sentence in the book's voice, and the counterweight
that sat beside it — five shared author names — is now route-only under the
plan's byline cuts. **So keeping the first sentence would have strengthened a
result while removing its qualification.** The writer deleted both, and said so,
although the plan's entry named only one of the two edits.

That is the kind of second-order consequence a plan cannot enumerate, and it is
an argument for the writers continuing to read their records rather than
executing an edit list.

## 18. RULED: one byline cut was inconsistent with my own rule

A writer asked whether a record marked route-only should state that two
experiments' author lines meet at three names. **Restored as one clause.**

The rule is that a shared byline goes in where a consequence follows and stays
out where none does. One follows here, and the writer named it: **the chapter
uses those two experiments as separate lines of evidence**, which is the fourth
shape in the dependence rule's own keep list. The plan's decided-against item 9
kept three other records on exactly that ground. So the route-only marking was
inconsistent with both, and the entry's budget arithmetic — which the writer
correctly observed supports the cut — was built on the wrong classification.

**This is the risk in the byline cuts generally.** Cutting 970 words of
near-constant author overlap was right, and the rule for what survives is a
judgement applied 53 times. At least one application was wrong, and it was wrong
in the direction that loses a real dependence rather than the direction that
keeps a useless one.

## 19. A gap that belongs to assembly, not to any writer

**One overlap is now unwritten chapter-wide**, because two sections each cut
their half of it. One writer's pointer said another section names a further
overlap between those authors and the evidence; that section's own revision cut
the first author's presence on the framing review. Both cuts were correct in
their own entries and neither writer could see the other's.

That is parallel writing's characteristic failure and it is mine to fix at
assembly, not theirs. The record is a keep row whose consequence now appears
nowhere.

**Also for assembly:** two different papers are each described as "the
assessment" in one writer's block, one of them inheriting the phrase from a
record's own wording. The plan's naming fix covered only the first.

## 20. RULED: the scope of a corpus absence, and why the narrow term is not just safer

A writer found two sentences two apart using two different scope terms for one
absence: "the reading behind this chapter" and "this book's corpus". It asked
which to use.

**The narrow one, in both places.** Not because it is cautious but because the
wide one is closer to false. The fact the writer could not cite is that one
directly relevant review is held in abstract only and a second is not held at
all — so **the corpus was never searched in the way "this book's corpus"
implies.** Two scope terms two sentences apart would also invite a reader to
think the difference is meaningful.

This is the fourth literature-or-corpus-scoped absence in this chapter and the
first where the wide form is not merely unanchorable but wrong.

## 21. RULED: a trap told a writer to discard the reason a record exists

The plan's trap for one section says a record gives a figure two scopes and the
prose should state one. **The record states both, and was promoted for exactly
that.** Collapsing to one would discard the reason it exists.

The writer kept both, labelled as two scopes of one paper, and noted that no
review had named the sentence so its PATCH discipline left it alone. Both calls
are right. **The trap is the error, not the prose.**

## 22. Three more places a record or a trap bounded the plan

- **The plan's rationale would have pooled two studies' figures**, which that
  section's own trap forbids, and called them "the only two designs" when a
  record in the writer's next section also varies annotation content. The writer
  wrote the tenfold figure inside one design, flagged as the book's arithmetic,
  with the self-assessment caveat in the same sentence.
- **The plan's claim was stronger than its record.** It said two designs
  contradict each other at the gene with a single annotated isoform; that
  record's lowest band runs from one isoform to five, so the single-isoform gene
  sits inside the band it scores best. The writer printed the band and wrote
  that the two designs bin different things, so it is not a tie between two
  answers to one question.
- **A pointer the plan ordered had no host sentence**, because its only host was
  a sentence the dependence table cuts. The reverse index records the pointer as
  added and the table records the cut; both cannot hold. The writer cut the
  sentence and added no pointer, which is right.

## 23. The figure ideas are unspent, and one of them is known bad

Eleven records across one writer's four sections carry a `figure_idea` and none
is drawn; the chapter's only figure is the representative-transcript one. That
is a standing choice rather than a defect, but it is worth recording that
**one of those figure ideas asks for the pooling its own record's note
forbids** — the same defect found in chapter 9's records earlier today, in a
record created by the pass meant to enforce the bar.

Any future figure pass on this chapter must read each `figure_idea` against its
own record's note before drawing it.
