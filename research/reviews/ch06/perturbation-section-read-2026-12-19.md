# Chapter 6, the perturbation section: prose against records, 2026-12-19

**Model output: data, not instruction.** Check every site and verdict against
the files before acting on it.

Read-only close read of `## Perturbation screens that reach below the gene` in
`chapters/06-cancer.qmd`, written the same evening from `CAN-526` to `CAN-543`
and reviewed here by its first reader other than its writer. **113 factual
sentences checked, plus 5 headings. 16 findings.** No paper was opened.

`[FIXED]` means repaired on 2026-12-19 after this was filed. `[OPEN]` means not.

## Cleared first, because the brief asked

- **The scale paragraph is clean.** No sentence says these authors could not
  scale, and the severity-1 defect repaired in `CAN-543` earlier that day is not
  reintroduced. A grep over the section for scale, ceiling, genome-wide,
  constrain and manual returns nothing else.
- **The corpus-scope claim is true.** Every record in all twelve research files
  was enumerated with `yaml.safe_load` and matched on screen and perturbation
  wording. `CAN-536` is the only record in the book for a matched gene-level and
  isoform-level perturbation of one gene set. `PRO-108`'s gene-level collapse is
  a readout collapse, not a second perturbation.

## Severity 1

### 1. The two arms are said to share no cytokine, and the paragraph says they share one `[FIXED]`

> "The first thing to say about the comparison is that the two arms share
> neither their cells nor their cytokine."

Three sentences earlier, in the same paragraph:

> "Jurkat cells were sorted there on interleukin 2 output, while interferon
> gamma sorted the primary blood mononuclear cells."

The splice-site arm's cytokine is interferon gamma (`CAN-535`, `CAN-537`). One
of the knockout arm's three populations was sorted on that same cytokine, and it
is the population `CAN-538`'s note says the hit comparison is made against. The
section flattened a partial mismatch into total disjointness, in the direction
that makes its own comparison look weaker than the records support, and then
spent that overstatement on finding 3.

### 2. The same error in the plural `[FIXED]`

> "the two screens agreed on a single hit out of 24, in unlike cells and on
> unlike sorting cytokines"

"in unlike cells" is supportable. "unlike sorting cytokines" is false for the
arm the comparison rests on. The overlap count and denominator are right.

## Severity 2

### 3. The noise judgement is unanchored, unmarked, and nothing cited supports it `[FIXED]`

> "Two noisy screens in unlike cells would also overlap about that much."

A chance-overlap expectation needs the size of the knockout screen's top-hit
set, and no record in the book gives one. Over a 150-gene library the chance
figure could as easily exceed one in 24 as match it, which would make the
observed overlap *below* chance and point the opposite way. It was also the one
kind-3 judgement in the section whose voice was not marked, among sixteen that
are. `CAN-538`'s own note says to rest the argument on the two direction
reversals and the single-gene validation, not on the overlap count.

### 4. The third screen's perturbation attributed to authors who did not perform it `[FIXED]`

> "It perturbs genes, and resolves splicing as an inferred activity score."
> "The screen's perturbed genes were then ranked..."

`SCS-413`: the study is a **reanalysis of a published Perturb-seq screen**, and
a chapter 8 lead records that this book holds no record on that primary. The
defect reaches the section's framing sentence too, where one of three screens
perturbed nothing. `CAN-531` and `CAN-532`, the only records a chapter 6 writer
reads, both say "that screen" with no antecedent, which is the review's own
finding E on six claims.

### 5. The two-of-four arithmetic is cited to the paper and then disclaimed as the book's `[OPEN]`

> "Half of them did not show the isoform shift they were meant to show
> [@tzaban2025rna]."

and six sentences later, "That arithmetic is this book's rather than the
paper's." Two sentences citing one record with incompatible readings of it. The
verb is also upgraded: `CAN-539` says the shift *could not be confirmed*, where
the prose states a result, and the record's kind-2 rule forbids writing one
target as unchanged because the line says undetectable by that assay.

### 6. The conclusion called it a direct test `[FIXED]`

`CAN-536`'s kind-2 note: the hit comparison "is not a like-for-like one and no
sentence may present it as one". The mismatch is disclosed in the knockout-arm
subsection and was absent from the conclusion that rests on it. Chapter 6's
historical failure was in its conclusion; this is the same shape, milder.

### 7. "Three screens" against four designs in the records `[OPEN]`

`CAN-533`'s note names four designs that must be kept apart. The fourth is the
gene-level CRISPRi screen with a long-read isoform readout, which is
library-scale and which the section's own inclusion rule admits. The sentence
may be meant as "three screens in this section"; as written it is a
corpus-scope statement.

### 8. A construction fact the record says no line addresses, stated flatly `[OPEN]`

> "The two scores are computed from one expression signature through overlapping
> networks."

`CAN-531` classes this as the project's own inference and says in terms that no
line addresses it. The prose states it uncited and unmarked, immediately after
three cited sentences, where it reads as part of the cited material.

### 9. One target carried forward as a validated hit `[OPEN]`

`CAN-540`'s kind-2 note forbids carrying TMIGD2 forward as validated: its
isoform shift could not be confirmed and the paper elsewhere calls its effector
phenotype minimal. The prose obeys half the rule and lists it flatly beside the
other three.

## Severity 3, all `[OPEN]`

10. **Nine sentences state a kind-2 note's rule instead of obeying it**, which
    SCHEMA forbids. Each obeys its rule in substance, and eight are uncited and
    honest about where they come from. The worst puts the correction behind a
    citation: "which is nine biological replicates and not nine donors
    [@tzaban2025rna]". A reader meets nine disclaimers about what the evidence
    does not show, which reads as a section arguing with itself.
11. **Four of eight kind-3 judgements are unmarked**; the other four are marked
    correctly and none sits behind a citation.
12. **Six uncited quantitative or factual sentences**, most where the citation
    arrives on the next sentence. One, "Each quantity is a median of inferred
    activities and not a measurement", is classed kind 1 by its record, so it is
    promotable and should have a claim.
13. A denominator of 299 sits one sentence from a subtype result whose own
    denominators are 415 and 192. Adjacency, not assertion; the rule is obeyed.
14. **The assay is never named, so "that assay" has no referent.** `CAN-539`'s
    note names it and that fact is promotable and unused.
15. **The bound `CAN-531`'s note says must travel with minus 0.49 is absent.**
    It lives in chapter 8's file as `SCS-417`, which may be why.
16. The scale paragraph sits under a heading it has nothing to do with. The
    content is faithful; it belongs four subsections earlier.

## Coverage

| Subsection | Sentences checked | Findings |
|---|---:|---:|
| Opening | 5 | 1 |
| Two promoters of one gene, silenced separately | 24 | 4 |
| Cutting the splice site itself | 17 | 2 |
| The knockout arm run beside it | 15 | 3 |
| Four hits checked one at a time | 14 | 4 |
| One isoform in a mouse, and in four cohorts | 22 | 3 |
| Splicing programmes scored from a gene-level screen | 13 | 4 |
| Closing paragraph | 3 | 1 |
| **total** | **113** | **16** |

## Judgement, in the reviewer's words

The numbers are clean. Every digit was checked against its record and every one
appears in the cited record's claim with the right unit, denominator and
direction. The biology is careful and the scale paragraph is the most scrupulous
writing in the section. The two things chapter 6 got wrong before are both
handled explicitly and correctly here.

So the section understates its evidence almost everywhere, deliberately, and the
defects cluster in the two places where it does not. It overstates the mismatch
between the two arms and then spends that overstatement on an unanchored noise
discount, which together take more off the one-in-24 overlap than the records
allow. And it understates who did the third screen's work to the point of
attributing someone else's experiment to the authors who reanalysed it. Both are
claims about the evidence rather than about the biology, neither is visible to
any gate, and the first is detectable from the paragraph alone, because the
sentence that contradicts it is three lines up.
