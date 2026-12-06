# Chapter 3: note-only facts stated as writable in the plan's Trap and Argues paragraphs

**Saved by the orchestrator.** The harness blocks subagents from writing report
files, so this was handed back as text. Nothing in the chapter, the plan or the
research file was edited by the audit.

## The headline numbers

- **39 of 39** section entries checked; **391 statements** classified.
- In a claim or topic: **220**. **Note-only: 133** (82 missing facts, 30 rules
  for the prose, 21 of this project's own judgements). In neither: 38.
- **34 note-only statements are in the chapter**: **7 carrying a citation**, 27
  in the book's uncited voice.
- 40 more are stated as writable in a Trap or Argues and stayed out of the prose.

## The mechanism, which is the part worth keeping

> In five of the seven cited cases the Trap states the note-only fact and then
> says the chapter already carries it, which is the plan recording the leak
> rather than catching it.

A Trap paragraph is written to warn a writer off. When it states the note-only
fact in full writable prose and adds that the chapter already has it, it reads
as a licence instead. **The warning and the leak are the same sentence.**

## What the writers caught by hand

Unevenly, and a good deal. Four writers between them kept out seventeen writable
note-only facts, including every number among them. One did the most valuable
single thing: its section's Argues paragraph asked for an unscoped priority claim
and the same entry's Trap forbade it four lines later, and the prose follows the
Trap.

## Where the full lists are

The audit's three detailed lists run to several hundred rows and were handed
back as text rather than as a file. **The authoritative copy is the agent's
hand-back in the session transcript** at
`.claude/projects/-home-unix-bhaas-projects-GITHUB-MDL-IsoformBiology/4f6be56d-8db6-4eb1-8900-d1eca34f3bc6.jsonl`.
Extracting it mechanically failed because the text is split across streaming
chunks, and transcribing it by hand is the thing this project has learned not to
do: a scope qualifier was once dropped while transcribing a report about dropped
qualifiers. What follows is the actionable set, copied item by item.

## The seven note-only facts in the prose with a citation attached

1. **PFO-466** — "the 175 genomes in which the search found any". The claim says
   only "27,563 introns derived from transposable elements in 175 genomes". That
   the 175 is genomes found to *contain* such introns rather than genomes
   *searched* is in the note alone, and the Trap states it in writable prose.
   **Promotable from the record's own anchor.**
2. **PFO-316** — the two strain figures resting on the same EST data.
   **Promoted** by the names pass as `PFO-484`, anchored at L54, with a caveat
   that L54 is a Table 1 footnote and the schema bars a caption as sole anchor.
   Two data rows carrying an identical read count corroborate it.
3. **PFO-316** — "among the better-covered species in that survey". **Declined
   and rewritten**, because the paper's own L72 warns that very high coverage
   can lead to overestimation of splicing propensity. The sentence defended a
   high figure by pointing at the thing the paper says can inflate one. The
   record the sentence needs already existed: `PFO-314`.
4. **PFO-224** — a second set of introns whose splicing *falls* under nutrient
   depletion. **Fixed**: the sentence now states the claim's own scope.
5. **PFO-442** — "rather than splicing efficiency", a rule for the prose written
   out and cited.
6. **PFO-475** — the source's modal verb, that somebody *could* devise such a
   hierarchy. Direction is safe.
7. **PFO-206/401** — the comparison with what the paper's abstract claims. Only
   the framing is unanchored; the incomplete suppression is already `PFO-401`.

## The four uncited ones that no route covers

A judgement may be in the book's voice and the book may state what its own
corpus holds. **These four are factual assertions and neither route covers them:**

- **PFO-222** — the two 2019 papers "appeared back to back in one issue of the
  same journal". Bibliographic fact, not judgement. The page numbers behind it
  exist only in the note, which took them **from a third paper's reference
  list**, and no `source:` block or bibliography entry in this book carries
  volume or pages. So a reader cannot check it anywhere in the book. Either open
  the two papers or drop the sentence. The adjacent "came from different groups"
  is sound: both bylines are filled and disjoint.
- **PFO-275** — the diatom's intron-retaining genes being the more highly
  expressed, with a cross-paper comparison. **Fixed**: removed, pending a claim.
- **PFO-236** — the fortyfold span being a compilation from three other sources.
  Promotable from the record's anchor.
- **PFO-327** — "two cautions attach to that figure, and neither is in the
  abstract". Promotable; the note names the line.

## A ruling the audit asks for, and it is right to ask

**"Senior author" is used in two incompatible senses, and the two give different
counts.** One sentence says five of eight sources share a senior author, which
holds under a strict last-author reading and re-derives exactly. Another needs
the loose byline-presence reading to be true at all. **One of the two sentences
is wrong on whichever convention is picked.** Neither is a false citation, since
both are uncited.

**Ruling: the book means last author.** It is the convention a reader can check
from a bibliography without knowing a field's habits, and it is the one that
makes the stronger of the two sentences exact. The sentence that needs
byline-presence must say what it means instead: that a named author appears on
both, not that the work shares a senior author.

## Two defects in the records themselves

- **PFO-407's note mis-states PFO-253's claim**, saying it already carries two
  expressed-gene denominators. It does not. A promotion pass that believes the
  note will skip a promotable fact that is in the prose now.
- **`sec-dna-processing`'s Trap says "each note says so"** of an authorship
  overlap across four records. **Only one note says it.** A reviewer meeting any
  of the other three is not told, which is the asymmetry the schema asks both
  sides of a shared relationship to declare.

## One convention mismatch worth fixing before it misleads

Lead references in the plan are **one lower** than the lead's position in the
file, in all nine cases checked. Several Traps use a lead pointer to say "this
is not citable", so a reader who follows the pointer reads the wrong lead.
