# Chapter 3 rebuild plan

Routing is `research/drafts/ch03/routes.json`, which routes all 319 records of
`research/03-plants-fungi-other.yml` by id. 39 sections, 12 writers.

**Read this plan beside the documents it rests on, not instead of them.**
`research/reviews/ch03/coverage/REPORT.md` worked at snippet strength and says
so in its own first section; `research/reviews/ch03/gaps/TREE-REPORT.md` §2
lists nine of its pointers that changed on reading the lines whole. Where the
two disagree, the gaps report won, because it read the lines. Where either
disagrees with a record's own `note`, the note won. Every disagreement is listed
in **What this plan decided against** and in **Where I judged a document
wrong**.

**`Argues` and `Trap` are for the writer. `Changes` is editorial rationale and
is not prose to lift.** Nothing in a `Changes` paragraph belongs in the chapter.

**No line of this plan computes a quantity for a writer.** Every number below is
either a word count I measured from `chapters/03-plants-fungi-other.qmd` by line
range, or a record count from `routes.json`. Where a record carries arithmetic,
the writer does it from the record's own figures. That rule comes from
`research/drafts/ch09/PLAN2-DEFECTS.md` items 3, 10 and 16.

---

## The chapter's argument as the records support it

The book has four working assumptions about what an isoform is. Inside the
animals all four can be assumed. Outside them each one can be tested, and three
of the four fail somewhere.

**One. An isoform is made by choosing exons.** One survey measured retained
introns against cassette exons in 42 eukaryotes by one method and found the
contrast running one way without exception in the 23 fungi and protists and the
other way in the 13 animals, with the 6 plants between them. It then found a
structural predictor for it, the share of an organism's constitutive introns
over 200 base pairs, and offered recognition across the exon against
recognition across the intron as a proposal, while stating that the molecular
basis of the two modes is still unclear. Two further cases break the categories
the assumption is built from. An exitron is an intron inside an annotated
coding exon, which splicing either edits a protein or destroys a message
depending on whether its length is a multiple of three, and it was found in the
plant data first. And one well-known fungal message is cut by a kinase and
rejoined by transfer-RNA ligase, in the cytoplasm, on a stalled polysome, at
junctions of a form no other pre-messenger RNA of that yeast uses.

**Two. An isoform's 5′ end is its own promoter's output.** In trypanosomes the
splicing reaction sets transcript boundaries instead of choosing internal
content, and one gene runs as two proteins by choosing where the leader goes.
The same leader turns up in dinoflagellates, in euglenids and in a cryptomonad,
and whether that distribution means one ancient origin or many recent ones is
in dispute in print. The author who found the newest case states in his own
voice that the searches that produced the list were not taxonomically
systematic.

**Three. An isoform is a thing a locus makes.** Two ciliate groups, in two
classes, describe alternative processing of germline DNA as analogous to
alternative splicing in their own words, and one of them states the disanalogy:
the DNA is only cut and capped, not rejoined. In one diplomonad a heat-shock
gene is assembled from two open reading frames 777 kilobases apart.

**Four. More isoforms means more protein variety.** (This assumption was
stated as "more isoforms means more regulation" in the first version of this
plan. A writer found that wrong at the records: one of the two answering
records states that the re-annotation **confirmed that environmental cues
regulate it**, so that fungus is not a counterexample to regulation at all.
Both answering records refute **proteome expansion**, in their authors' own
words: "an inefficient way to vary a proteome", and "a route to transcript
turnover rather than to proteome expansion". The ciliate half does not answer
the regulation question either, because the chapter declines to pick between
the regulatory and the error readings. The assumption as now named is the one
the chapter tests and refutes, and it is the more interesting claim.) This is
the assumption the
chapter already tests best, and the answer is no twice over. The intron-richest
fungus has nearly every expressed gene alternatively spliced and its own
authors call that an inefficient way to vary a proteome; what the retained
introns do instead is set expression level. And in one ciliate, between 92 and
98 per cent of the splice variants seen at median expression were concluded to
be mistakes, by a test whose discriminating design is that the pattern held
with the decay pathway disabled.

**Under all four sits the chapter's existing frame, which is the best thing in
it and is not being touched: every prevalence number is a property of its
assay.** The new material gives that frame two things it lacked. A structural
companion, in the intron-length predictor. And an answer to why most of the tree
has no number at all, which is that annotation reaches animals and flowering
plants: the one benchmark the book could inherit a tool ranking from covers six
groups and twenty-one species, all of them animals or flowering plants, and one
public pipeline's entry conditions are a chromosome-level assembly plus RNA-seq
that already exists for the species.

**And one judgement the chapter owns in its own voice, uncited.** That outside
the animals is where these four assumptions can be tested rather than assumed
is this project's reading, not any paper's. `TREE-REPORT.md` §3 lists five such
judgements as SCHEMA kind 3 and each section entry below names the one it owns.

---

## What this revision does

**It keeps the four-assumptions organisation for the spine and the taxon order
for the evidence, and the reason is in the records.** The coverage report
recommends organising around which assumption each lineage breaks. Read against
the 319 records that mapping does not hold one to one: assumption two and
assumption three are both broken by protists, assumption one is broken from
three lineages at once (a 42-organism survey, the plants, budding yeast), and
assumption four is answered by a fungus and a ciliate together. So sections are
assumption-led, not lineage-led, and they come second in the chapter, after the
measurement frame and before the taxon evidence.

The ~200 records that are gene-level functional cases are not reorganised,
because they do not break an assumption. They are the chapter's positive
content, which is what has been shown to follow from an isoform choice outside
the animals, and for that the organism is the handle a reader scans for. Forcing
them under assumption four would be relabelling.

**Six parts.**

1. *What a number outside the animals measures* — the existing frame, plus the
   structural companion and the annotation ceiling. `sec-opening`,
   `sec-class-balance`, `sec-no-annotation`.
2. *Four assumptions that break outside the animals* — `sec-exitrons`,
   `sec-not-the-spliceosome`, `sec-sl-trans-splicing`, `sec-sl-distribution`,
   `sec-euglena-code`, `sec-dna-processing`.
3. *Plants* — `sec-plants` through `sec-stress-splicing`.
4. *Fungi* — `sec-budding-yeast` through `sec-fungal-pathogens`.
5. *Protists and parasites* — `sec-protists` through `sec-algae`.
6. *Whether any of this tracks complexity* — `sec-trend` and its two
   subsections.

**The reallocation, measured.** Blocks assigned as: *frame* =
`sec-opening`, `sec-class-balance`, `sec-no-annotation`, `sec-trend`,
`sec-one-organism`, `sec-comparisons`; *plants* includes `sec-exitrons`, which
is a plant discovery with a human comparison; *fungi* includes
`sec-not-the-spliceosome`, which is budding yeast; *rest* is everything else.

| block | records | record share | words now | share now | budget | share |
|---|---|---|---|---|---|---|
| frame | 45 | 14.1% | 1,493 | 11.8% | 2,073 | 14.4% |
| plants | 139 | 43.6% | 5,928 | 46.7% | 5,901 | 40.9% |
| fungi | 68 | 21.3% | 3,057 | 24.1% | 2,990 | 20.7% |
| rest of the eukaryotes | 67 | 21.0% | 2,212 | 17.4% | 3,466 | 24.0% |
| **total** | **319** | | **12,690** | | **14,430** | |

The plant share falls by reallocation rather than by rewriting: 619 words of
named cuts, of which 353 are plant, against 2,359 words of additions, of which
1,260 fall in the rest-of-the-eukaryotes block. The two topics the coverage
report says take a quarter of the chapter come down from 1,893 and 1,480 words
to the budgets in the table below.

**Structural repairs that are not reorganisation.**

- The `### Meiosis, and a spliceosome in short supply` heading is **inline in a
  paragraph** at line 854, so it renders as prose and 437 words of good fungal
  material have no heading. It becomes `sec-meiosis`.
- `## Protists and parasites` at line 1081 has no blank line before it.
- The draft callout is removed. See **The draft callout**.

---

## The sections

Every existing identifier survives: `sec-plants`, `sec-class-balance`,
`sec-fungi`, `sec-protists`, `sec-trend`. **`grep -rn "@sec-" chapters/` finds
no reference to any of the five from outside this chapter**, so none is
load-bearing across the book; they survive because `STYLE.md` says a retitle is
display text only. `sec-class-balance` is **moved** out of the Plants block to
the front of the chapter and keeps its id.

`sec-opening` is not a heading. It is the routing key for the unnumbered opening
between the chapter title and `## Plants`.

**Measured** is this plan's own measurement of the current chapter by line
range, citations stripped. **Budget** is derived in the section entry below.
**The record counts are not budgets**: `sec-rgenes` holds 28 records of which
three are route-only, and `sec-no-annotation` holds 12 of which nine are already
written out in chapter 9.

| # | id | heading | status | recs | measured | budget | writer |
|---|---|---|---|---|---|---|---|
| — | `sec-opening` | *(unnumbered)* | PATCH | 12 | 654 | 725 | W1 |
| 1 | `sec-class-balance` | Intron length tracks the event-class contrast | REVISED + MOVED | 11 | 171 | 465 | W1 |
| 2 | `sec-no-annotation` | Annotation reaches animals and flowering plants | NEW | 12 | 0 | 215 | W1 |
| 3 | `sec-exitrons` | An intron inside a coding exon | NEW | 5 | 0 | 215 | W2 |
| 4 | `sec-not-the-spliceosome` | A message spliced without the spliceosome | NEW | 4 | 0 | 185 | W2 |
| 5 | `sec-sl-trans-splicing` | Spliced leaders put the ends outside the gene | MOVED + PATCH | 8 | 454 | 455 | W3 |
| 6 | `sec-sl-distribution` | The leader turns up in unrelated lineages | NEW | 9 | 0 | 385 | W3 |
| 7 | `sec-euglena-code` | Introns with no conventional boundaries | NEW | 3 | 0 | 155 | W3 |
| 8 | `sec-dna-processing` | Isoforms made before transcription | NEW | 9 | 0 | 370 | W2 |
| 9 | `sec-plants` | Plants | PATCH | 11 | 322 | 410 | W4 |
| 10 | `sec-flm-dose` | Flowering time and the problem of dose | LIFT | 13 | 524 | 524 | W4 |
| 11 | `sec-flm-alleles` | Natural alleles that move the same ratio | LIFT | 4 | 225 | 225 | W4 |
| 12 | `sec-maf2` | MAF2 acquired the same trick separately | PATCH | 9 | 420 | 342 | W4 |
| 13 | `sec-coolair` | COOLAIR and the case against needing it | LIFT | 14 | 702 | 702 | W5 |
| 14 | `sec-clock` | The clock splices itself unproductively | LIFT | 9 | 353 | 353 | W5 |
| 15 | `sec-rgenes` | Three resistance genes need splicing, two do not | PATCH | 28 | 1,306 | 1,172 | W6 |
| 16 | `sec-sr-import` | An import receptor reaches two resistance genes | LIFT | 4 | 174 | 174 | W6 |
| 17 | `sec-one-isoform` | Supplying one isoform and watching a whole plant | LIFT | 15 | 625 | 625 | W7 |
| 18 | `sec-hab1` | An ABA phosphatase that works both ways | LIFT | 6 | 217 | 217 | W7 |
| 19 | `sec-crops` | Splice alleles a breeding programme would take | PATCH | 15 | 735 | 617 | W7 |
| 20 | `sec-stress-splicing` | Stress splicing is measured, not explained | LIFT | 6 | 325 | 325 | W5 |
| 21 | `sec-budding-yeast` | Budding yeast is a poor guide to splicing | LIFT | 5 | 213 | 213 | W8 |
| 22 | `sec-yeast-introns` | A yeast that keeps introns it almost never uses | PATCH | 7 | 454 | 200 | W8 |
| 23 | `sec-two-loci` | Two loci where the choice has a consequence | PATCH | 8 | 342 | 307 | W8 |
| 24 | `sec-meiosis` | The spliceosome is in short supply at meiosis | NEW id, LIFT prose | 9 | 437 | 437 | W8 |
| 25 | `sec-frq` | A fungal clock set by which start codon is used | LIFT | 6 | 276 | 276 | W8 |
| 26 | `sec-cryptococcus` | Intron richness buys no extra proteome | PATCH | 14 | 603 | 637 | W9 |
| 27 | `sec-fungal-pathogens` | Infection and symbiosis use a scalpel | PATCH | 15 | 732 | 735 | W9 |
| 28 | `sec-protists` | Protists and parasites | PATCH | 0 | 47 | 60 | W10 |
| 29 | `sec-apicomplexan-regulators` | A virulence phenotype with no named target | LIFT | 5 | 257 | 257 | W10 |
| 30 | `sec-intron-deletion` | Deleting a retained intron restores a flagellum | LIFT | 11 | 625 | 625 | W10 |
| 31 | `sec-ciliate-noise` | Regulation or error, argued over one ciliate | PATCH | 5 | 270 | 270 | W10 |
| 32 | `sec-oomycete` | An oomycete effector that keeps its intron | LIFT | 4 | 190 | 190 | W10 |
| 33 | `sec-loss-floor` | Intron loss has a floor | REVISED | 7 | 191 | 371 | W11 |
| 34 | `sec-introners` | Transposable elements manufacture introns | NEW | 3 | 0 | 150 | W11 |
| 35 | `sec-algae` | Two algal lineages with more to work with | LIFT | 3 | 178 | 178 | W11 |
| 36 | `sec-trend` | Whether any of this tracks complexity | LIFT | 8 | 345 | 345 | W12 |
| 37 | `sec-one-organism` | One organism, two numbers, one method | LIFT | 1 | 143 | 143 | W12 |
| 38 | `sec-comparisons` | The comparisons that survive | LIFT | 1 | 180 | 180 | W12 |

`## Plants`, `## Fungi` and `## Protists and parasites` remain the three part
headings. `## Fungi` carries no body text now and carries none under this plan.

**Nothing is CUT.** Six passages are cut *inside* sections and each is quoted in
the section entry that owns it. No identifier disappears.

### Writers

| writer | sections | records | budget |
|---|---|---|---|
| W1 | `sec-opening`, `sec-class-balance`, `sec-no-annotation` | 35 | 1,405 |
| W2 | `sec-exitrons`, `sec-not-the-spliceosome`, `sec-dna-processing` | 18 | 770 |
| W3 | `sec-sl-trans-splicing`, `sec-sl-distribution`, `sec-euglena-code` | 20 | 995 |
| W4 | `sec-plants`, `sec-flm-dose`, `sec-flm-alleles`, `sec-maf2` | 37 | 1,501 |
| W5 | `sec-coolair`, `sec-clock`, `sec-stress-splicing` | 29 | 1,380 |
| W6 | `sec-rgenes`, `sec-sr-import` | 32 | 1,346 |
| W7 | `sec-one-isoform`, `sec-hab1`, `sec-crops` | 36 | 1,459 |
| W8 | `sec-budding-yeast`, `sec-yeast-introns`, `sec-two-loci`, `sec-meiosis`, `sec-frq` | 35 | 1,433 |
| W9 | `sec-cryptococcus`, `sec-fungal-pathogens` | 29 | 1,372 |
| W10 | `sec-protists`, `sec-apicomplexan-regulators`, `sec-intron-deletion`, `sec-ciliate-noise`, `sec-oomycete` | 25 | 1,402 |
| W11 | `sec-loss-floor`, `sec-introners`, `sec-algae` | 13 | 699 |
| W12 | `sec-trend`, `sec-one-organism`, `sec-comparisons` | 10 | 668 |

W2 and W3 carry the lightest record loads on purpose: between them they hold
eight of the ten new and revised sections, on records no chapter has used, and
nine of their 38 sources are held abstract-only.

`python3 scripts/writer_input.py 03-plants-fungi-other research/drafts/ch03/routes.json <dir>`
writes twelve files, reports 319 of 319 routed, 95 leads held and 1 dropped,
and exits 0.

### Headings

Checked by calling `check_headings` from `scripts/check_style.py` on a stub
carrying all 40 headings: **no failures.** Also checked by hand, because
`check_style.py` does not enforce it: **no heading exceeds 50 characters**,
which is `STYLE.md`'s sidebar limit. The longest is 48.

- **One Wh- opener**, `sec-trend`. The cap is two, so one more is available and
  no writer should spend it without saying why.
- **Three headings open with "Intron"** (`sec-class-balance`,
  `sec-cryptococcus`, `sec-loss-floor`), which is exactly the cap. **No new
  heading may open with "Intron".** Two open with "Two", which leaves one.
- Eleven current headings exceed 50 characters and seven are retitled below.
  Two of the retitles also remove a comma-tail opening, which `STYLE.md`
  forbids and the checker cannot see: `COOLAIR, and whether…` and
  `Deleting a retained intron restores a protein, and a flagellum`.
- A retitle is display text only; **no `{#sec-…}` identifier changes.**

### The figure

`#fig-fungal-ladder` stays in `sec-cryptococcus`, unchanged. Its caption already
says that rates from different studies cannot be placed on one axis, which is
what PFO-241's note requires of any passage setting the Schizophyllum figure
beside the Grützmann ladder.

**No new figure.** **Fifty-nine of the 319 records in this file carry a
`figure_idea` and the chapter draws one figure.** That is the chapter's standing
position and this plan does not change it, but the ratio is worth recording,
because a figure pass on this chapter has 58 unspent ideas to choose from and at
least two of them would break their own records if drawn as written. A future
figure pass must read each `figure_idea` against its own record's note first:
PFO-266's asks for introns-per-gene against alternative-splicing rate
across ciliates, yeasts and the two apicomplexans on one axis, and PFO-253's
note says that putting those quantities together without stating each counting
rule would read as an error, which a two-axis scatter cannot do; and PFO-002's
asks for a stacked bar per lineage with plant, fungus and mammal event
composition reordered, which PFO-427 now bounds, because that source puts plants
between the two groups rather than with the fungi.

### The draft callout

**Remove it.** Three reasons, in order of weight.

1. It says the chapter has "not yet reviewed by a second reader", which a
   coverage review and a research pass have made false.
2. Its count is stale. It says thirty-one sources were read as abstracts. Of the
   150 distinct sources now in the file, 41 carry at least one abstract-only
   record.
3. Its apicomplexan single-laboratory caveat is already stated twice more, at
   the `sec-protists` head and at the results it affects, so removing the
   callout loses nothing load-bearing. `research/reviews/ch03/coverage/REPORT.md`
   §3.2 puts those two declarations on its do-not-touch list and they stay.

Two facts move from the callout into `sec-opening`, both in the book's own voice
and uncited, because they are statements about this book's evidence and no paper
makes them: that 41 of this chapter's 150 sources were read as abstracts rather
than as full text, and the division-of-labour sentence the boundary ruling
requires. Budget for both is in `sec-opening`.

---

## Rewrite or lift

**PATCH, do not re-draft.** On chapter 9 the writers patched rather than
re-drafted and that is why no correct sentence was lost
(`PLAN2-DEFECTS.md` §5). The same discipline here: a LIFT section is copied
verbatim and a PATCH section keeps every sentence the named edits do not touch.
An assembly pass or a copyedit must not rewrite patched text.

| id | lift or patch | the named edits |
|---|---|---|
| `sec-opening` | PATCH | compress the 400-and-400 clause while keeping "sampled rather than surveyed"; add the 877-against-694 inconsistency; add the two book-voice facts from the removed callout; add the organelle-scope sentences |
| `sec-class-balance` | REWRITE | 7 of its 11 records are new and the section's claim changes |
| `sec-no-annotation` | WRITE | new |
| `sec-exitrons` | WRITE | new |
| `sec-not-the-spliceosome` | WRITE | new |
| `sec-sl-trans-splicing` | LIFT, moved | one added sentence pointing forward to `sec-sl-distribution` |
| `sec-sl-distribution` | WRITE | new |
| `sec-euglena-code` | WRITE | new |
| `sec-dna-processing` | WRITE | new |
| `sec-plants` | PATCH | add the moss annotation; nothing existing changes |
| `sec-flm-dose` | **LIFT** | none. On the coverage report's do-not-touch list |
| `sec-flm-alleles` | **LIFT** | none |
| `sec-maf2` | PATCH | heading; cut two quoted passages; one replacement clause |
| `sec-coolair` | **LIFT** | heading only |
| `sec-clock` | **LIFT** | none |
| `sec-rgenes` | PATCH | heading; cut one quoted passage; compress one; keep the table and its caption untouched |
| `sec-sr-import` | **LIFT** | none |
| `sec-one-isoform` | **LIFT** | none |
| `sec-hab1` | **LIFT** | none |
| `sec-crops` | PATCH | heading; cut one quoted passage; compress one |
| `sec-stress-splicing` | **LIFT** | heading only |
| `sec-budding-yeast` | **LIFT** | heading only |
| `sec-yeast-introns` | PATCH | cut two quoted passages; move one; compress the 2019 pair |
| `sec-two-loci` | PATCH | cut one quoted passage; split the inline heading out |
| `sec-meiosis` | **LIFT** prose | the heading becomes a heading; the prose is unchanged |
| `sec-frq` | **LIFT** | none |
| `sec-cryptococcus` | PATCH | heading; receive the moved passage |
| `sec-fungal-pathogens` | PATCH | heading; one clause becomes a cross-reference |
| `sec-protists` | PATCH | one added sentence saying what this part now covers |
| `sec-apicomplexan-regulators` | **LIFT** | heading only. The single-lab declarations stay |
| `sec-intron-deletion` | **LIFT** | heading only |
| `sec-ciliate-noise` | PATCH | one absence sentence is scoped |
| `sec-oomycete` | **LIFT** | none |
| `sec-loss-floor` | PATCH | heading; four new records added to existing prose |
| `sec-introners` | WRITE | new |
| `sec-algae` | **LIFT** | none |
| `sec-trend` | **LIFT** | none. On the do-not-touch list |
| `sec-one-organism` | **LIFT** | none. On the do-not-touch list |
| `sec-comparisons` | **LIFT** | none. The closing sentence is on the do-not-touch list |

Seventeen sections are LIFT, carrying 5,552 words and 115 records. Twelve are
PATCH or MOVED. Nine are written from scratch and one is rewritten.

---

## Section by section

### `sec-opening` — *(unnumbered)* — PATCH

**Argues.** Two kinds of statement get made about isoforms outside the animals,
a percentage and a named gene whose isoform was changed, and the first is a
property of its assay: detected splicing scales with sampling depth, the unit of
counting moves the answer, and the one survey spanning the tree measures
annotation rather than transcripts.

**Records (12).** PFO-031, PFO-310, PFO-311, PFO-314, PFO-315, PFO-317,
PFO-033, PFO-318, PFO-319, PFO-320, PFO-321, PFO-306.

**Budget 725.** Measured 654. Minus 14 where the prokaryote-sampling clause
comes down from three clauses to one. Plus 30 for the arithmetic inconsistency
in PFO-321. Plus 25 for the two book-voice facts arriving from the removed
callout. Plus 30 for the two sentences of organelle scope the boundary ruling
calls the minimum.

**Changes.** Four, and the first is a refusal.

*The coverage report's §4.6 cut is not taken.* It asks for the 400-and-400 to go
and the 694 to stay. PFO-321's note is that the prokaryotes "contribute the zero
end of the splicing axis by construction, having been randomly sampled rather
than found to be unspliced", which is the whole reason the record exists. So the
clause is **compressed, not dropped**, and must keep both the random selection
and the consequence. The text being compressed is lines 64–67, 33 words:

> More than half the headline species count is prokaryotic and was sampled
> rather than surveyed, since annotations were available for 694 eukaryotes and
> 400 archaeal and 400 bacterial genomes were added at random

*Add PFO-321's second half*, which the chapter does not carry: the seven named
eukaryotic groups on that line sum to more than the eukaryotic total the same
paragraph states, and the paper does not reconcile them. The writer does the
addition from the record's own seven figures.

*Add the two facts from the callout*, as named in **The draft callout**.

*Add the organelle-scope sentences.* `research/reviews/BOUNDARY-ch02-ch03.md`
leaves whether plant organelles are in scope to the author and says two
sentences of stated scope are the minimum either way, and lead 92 says silence
is itself read as an answer. **This plan places the sentences and does not
decide them**; the decision is the author's and the writer must be told which
way it went before drafting. No record in this file touches plant organelle
transcript processing.

**Trap.** PFO-319 is the most load-bearing caveat in the file and it cuts
against the section's own headline source: the fungal and unicellular-eukaryote
genomes in that reference set are not annotated through the RNA-seq-driven
pipeline and the authors say plainly that the absence of annotation is not
evidence those organisms do not splice. PFO-320 carries the sentence that
licenses the plant-against-animal comparison, and it is the same sentence that
forecloses the fungal one, so the two must be quoted together. PFO-318 forbids
calling the metric a transcript measurement. PFO-317's note asks for its
Plasmodium figure to sit in the parasite section rather than stand as the
chapter's Plasmodium number; **the chapter already answers that** by naming the
denominator as well-sampled genes under one uniform index, and the figure stays
here because the unit-of-counting argument is this section's. PFO-314's two
coefficients are not one quantity measured twice, because the measure changed as
well as the normalisation. No sentence may state a species count for PFO-314
from this anchor.

### 1. `sec-class-balance` — Intron length tracks the event-class contrast — REVISED + MOVED

**Argues.** Measured by one method across 42 eukaryotes, retained introns
outnumber cassette exons in every one of the fungi and protists and the reverse
holds in the animals, with the plants in between; the share of an organism's
constitutive introns over 200 base pairs tracks its cassette-exon fraction; and
those authors offer recognition across the exon against recognition across the
intron as the most parsimonious explanation while stating that the molecular
basis is still unclear.

**Records (11).** PFO-002, PFO-003, PFO-020, PFO-303, **PFO-426, PFO-427,
PFO-428, PFO-429, PFO-430, PFO-431, PFO-432**.

**Budget 465.** Measured 171, which is the whole of the current section. Plus
294 for the seven new records.

**Changes.** This is the coverage report's highest-cost finding (§2.1) and the
gaps report's item 1. The section currently rests its headline on a fungal
survey's introduction citing earlier work, and the heading and first sentence
both have to change, because **PFO-427 puts plants between the two groups and
PFO-432 is those authors' proposal that both recognition modes operate
significantly in plants.** The section moves to the front of the chapter,
keeping its id, so the taxon material that follows reads as evidence inside an
argument rather than as a tour. The mechanism is **cross-referenced, not
re-established**: chapter 1 holds it from the primaries at `@sec-kinetic`, which
carries the short-intron threshold, the proximity rule and a fly-embryo timing
result that cuts against the length rule. `research/reviews/BOUNDARY-ch02-ch03.md`
says chapter 3 carries the mechanism as the explanation of its own headline fact
and need not re-establish it.

**Trap.** Four, and the first is why this section exists.

- **PFO-428 is a correlation on the cassette-exon side only.** The boundary
  ruling's qualification is that the keystone paper relates exon skipping to
  intron length and **explicitly declines the intron-retention mirror**. So the
  chapter may not write the symmetrical form. What is available is the
  correlation (PFO-428), the authors' proposal (PFO-429) and their own statement
  that the molecular basis is unclear (PFO-430). A sentence that explains
  retention by intron length is not in these records.
- PFO-428's predictor is the share of **constitutive** introns over 200 base
  pairs, a word the coverage report and lead 77 both drop, and the R-squared is
  one fit across kingdoms, so no sentence may attach it to one kingdom.
- **PFO-431 says what was counted.** Those authors reserve "alternative
  splicing" for variation they take to be regulated and use "splice variation"
  for any difference in intron processing, and state that what is observed mixes
  programmed events and errors. Every figure taken from that paper, PFO-427's
  ratios and PFO-428's correlation included, is a figure about splice variation.
- PFO-003 and PFO-303 are the two independent reasons to distrust a single
  retention share: counting events overstates how much retained-intron RNA a
  cell holds, and which mode leads moves with tissue and growth condition.
  PFO-303 is an introduction sentence citing four earlier papers, so the
  qualifier is attributable to those authors and the measurement is not.
- The animal half of PFO-427 is hedged on its own line and unhedged on a line no
  record anchors. A writer who wants the stronger form has no record for it.

### 2. `sec-no-annotation` — Annotation reaches animals and flowering plants — NEW

**Argues.** The reason most of this chapter's lineages have no isoform count is
not that nobody spliced: the one annotation benchmark the book could inherit a
ranking from covers six taxonomic groups and twenty-one species, all of them
animals or flowering plants; the method that tops it in every vertebrate but one
performed inconsistently in the monocots; the transcript classes those reviews
say still need a human curator are, one for one, the classes this chapter is
about; and the only costed proposal for covering the rest of the tree is
explicitly a sampling design.

**Records (12).** PFO-467 to PFO-478, the eleven copied from chapter 9 plus
PFO-478, which was promoted out of a note.

**Budget 215, deliberately far under calibration.** **Nine of these twelve
records are already written out in prose in chapter 9**, in `@sec-outside-human`
and `@sec-prediction-tools`: the 1,101-of-9,651 and 169-of-1,913 counts, the two
coverage inequalities, the entry conditions, the sequencing denominator, the
twelve configurations, the coding-only classification, the presumption about
untranslated regions, and the statement that lifted annotation recovers only
splicing already in the source genome. **Writing them again here would duplicate
chapter 9.** So the budget buys five things and nothing else: two
cross-reference sentences, PFO-469's consequence for this chapter, PFO-478, and
PFO-474 and PFO-475. The other nine records are routed here so a writer can see
what the cross-reference stands on, and are **route-only**.

**Changes.** New section. The coverage report's §5 and the gaps report's §5 both
treat these eleven records as material for this chapter; neither checked chapter
9's prose. The part that is genuinely this chapter's is the complement of the
benchmark's species list, which is PFO-469's forbidden reading, and PFO-478,
which chapter 9 does not carry.

**Trap.** PFO-469's note names the forbidden reading explicitly: **the
complement of the list.** The line says nothing whatever about any clade outside
the six groups, so a sentence must name the six groups rather than say the study
spanned eukaryotes, and no sentence may say the benchmark found anything about
fungi or protists. That it covers no fungus is recorded in a chapter-9 lead
(lead 90 here) from a within-document grep on seven spellings, and a lead is not
citable: if the chapter says it, it is the author's sentence and it must name the
search. PFO-467 reports no failure rate and no sentence may state one. PFO-468's
ranking is per clade and per metric, so no sentence may call that method best
overall. PFO-477 must say *presumption*: the forbidden sentence is any claim
that those tools were shown to miss untranslated regions. PFO-475 must read as a
proposal, because the line's own verb is that one *could* devise such a
hierarchy. PFO-471's two figures are inequalities with different denominators
and may not be turned into point estimates or subtracted. PFO-473 must not carry
that paper's forecast of 1.8 million genomes. **This project's own reading, which
the chapter owns uncited:** that a coding-only annotation cannot represent a
choice of first or last exon, and that spliced-leader addition and poly(A)-site
choice are exactly such choices. PFO-477's note flags it as kind 3.

### 3. `sec-exitrons` — An intron inside a coding exon — NEW

**Argues.** An exitron is an alternatively spliced internal region of a
protein-coding exon, which carries every canonical core splicing signal and no
stop codon because it is itself coding sequence, so splicing it either removes a
stretch of protein or shifts the frame depending on whether its length is a
multiple of three; the class is over-represented in the frame-preserving lengths
against four comparators in the same genome; and the finding was in the plant
survey this chapter cites most often three years before anyone named it.

**Records (5).** PFO-451, PFO-452, PFO-453, PFO-454, PFO-455.

**Budget 215.** Five records at the book's calibration, plus a little for the
frame arithmetic, which needs all three outcomes named in one place.

**Changes.** New section, closing the coverage report's §2.5. The report's
finding here was right and sharper than it stated: the chapter's most-cited
plant source carries the precursor count, and the seven existing records from
that paper anchor L7, L11, L15, L36, L42, L44 and L58, none of which is the line
that carries it. PFO-451 anchors that line. **This is the cleanest case in the
chapter that "exon" and "intron" are annotation categories rather than physical
ones**, which is a claim the book makes elsewhere and should pay for here.

**Trap.** PFO-451 must say *potential*: it is a count of transcript evidence and
no protein was measured, and the 602 must keep its parent 1,289, because a
subset of retained introns is the only thing it is half of. The 2012 paper calls
them cryptic introns, not exitrons, and PFO-452 must attribute the naming rather
than present the category as pre-existing. PFO-452's note records a real
independence limit: three authors are on both papers, so the 2012 and 2015
records are not independent sources. PFO-453's decay-mutant result is about
transcript abundance, so no sentence may state a protein consequence from it.
PFO-454 means nothing without all its comparators; 45.8 per cent on its own is
not a finding. **PFO-455 must not be read as a like-for-like species
comparison**: the plant set came from these authors' own sequencing of two
tissues and the human set was drawn from annotated retained-intron transcripts
in a public annotation. All of PFO-451's counts inherit the assay caveats
already recorded on PFO-325, a normalised library from flowers and ten-day-old
seedlings. Lead 93 names an apicomplexan exitron paper that was not opened, so
the chapter may not say the class is confined to two kingdoms.

### 4. `sec-not-the-spliceosome` — A message spliced without the spliceosome — NEW

**Argues.** One fungal transcription-factor message is excised by a
bifunctional kinase and endoribonuclease and rejoined by transfer-RNA ligase,
following the chemistry of pre-transfer-RNA splicing, at junctions of a form no
other pre-messenger RNA of that yeast uses, in the cytoplasm, on ribosomes that
are stalled rather than translating, and three genome-scale screens indicate it
is that enzyme's only substrate.

**Records (4).** PFO-456, PFO-457, PFO-458, PFO-459.

**Budget 185.** Four records at calibration plus a little, because three of the
four are held abstract-only and each needs its scope stated in the sentence.

**Changes.** New section, closing the coverage report's §2.6. The gaps report
wrote these from the primaries rather than from the retrospective the coverage
report pointed at, and found four facts rather than three. The chapter currently
carries this in a subordinate clause inside `sec-fungal-pathogens`, "cut by the
kinase Ire1 rather than by the spliceosome", and never draws the conclusion.
That clause becomes a cross-reference to this section; see
`sec-fungal-pathogens`.

**Trap.** PFO-456's readout is splicing of that message, not the response it
controls, and it may not be written as the spliceosome being excluded in
general: the evidence is that one conditional block did not affect this
reaction. PFO-457's priority statement must be dated, because "to date" is 1999,
and its required-and-sufficient claim belongs to the stem-loops for cleavage and
not to the whole reaction. PFO-458 must stay inside its scope, one species and
what three microarray-based screens could detect; its value here is the
cleanness of the exception, not the enzyme's biology. PFO-459 must keep "stalled
rather than translating", which is the point of the observation, and must present
the resumption of translation as those authors' suggestion. **The conclusion is
the book's and is uncited:** that if an isoform means a product of spliceosomal
splicing then this product is not one, which tells a reader the definition is
about the outcome and not the machine. PFO-456's note flags it as kind 3. Lead
91 records that whether the element is conserved across fungi was not pursued,
so no sentence may generalise the arrangement beyond the species these four
records name and the two in `sec-fungal-pathogens`.

### 5. `sec-sl-trans-splicing` — Spliced leaders put the ends outside the gene — MOVED + PATCH

**Argues.** In trypanosomes genes are transcribed polycistronically and
individual messages are carved out by spliced-leader trans-splicing obligatorily
coupled to cleavage and polyadenylation, established by replacing blocks of one
intergenic region rather than by inference; choosing between acceptor sites is
the local equivalent of choosing an exon, and one gene runs as two proteins that
way; but tested across the genome the idea that it broadens the proteome fails.

**Records (8).** PFO-027, PFO-028, PFO-261, PFO-262, PFO-263, PFO-408,
PFO-264, PFO-265.

**Budget 455.** Measured 454, lifted. Plus one sentence pointing forward.

**Changes.** The section moves out of `## Protists and parasites` into part 2,
because its subject is an assumption about isoforms rather than a lineage, and
it acquires a forward pointer to `sec-sl-distribution`. **The prose is lifted
unchanged.** The heading is retitled from "Trypanosomes put the splice site
where the gene boundary is" because the section no longer stands alone; the
identifier is new, since the section never had one.

**Trap.** PFO-028 rests on a preprint whose own mechanistic proposal about the
substrate is novel and unreviewed; PFO-261 is the reviewed primary and carries
the architecture. The chapter already attributes the architecture to the
preprint and says the experiment behind it is older, which is right. PFO-408 is
the bound on PFO-262: removing the mitochondrial isoform left growth unaffected,
so what the experiment shows is a compartment-specific biochemical consequence
and not a cost to the cell. PFO-263's two figures are a time to half and not a
half-life, because the short variant's decay was biphasic, and neither may be
stated as a clean half-life. PFO-264 contradicts the generalisation and not the
case, and names the isoleucyl-tRNA work as a genuine instance. PFO-265's own
caution is that 98 per cent of genes in that organism use more than one acceptor
site, which makes "alternatively trans-spliced" close to vacuous as a category
there.

### 6. `sec-sl-distribution` — The leader turns up in unrelated lineages — NEW

**Argues.** The same mechanism was found on the messages of fifteen
dinoflagellate species representing all the major orders, on essentially every
full-length clone of a cap-selective library from one coral endosymbiont, in
euglenids alongside ordinary cis-splicing, and in a cryptomonad without the
polycistronic transcription that had been treated as part of the mechanism;
whether that distribution means one origin in the common ancestor of living
eukaryotes or frequent independent origins is a live disagreement in print; and
the author of the newest case says in his own voice that the searches were not
taxonomically systematic.

**Records (9).** PFO-433, PFO-434, PFO-435, PFO-436, PFO-437, PFO-438,
PFO-439, PFO-440, PFO-479.

**Budget 385.** Nine records at calibration plus a margin, because the two sides
of the origin disagreement each have to be attributed inside the sentence and
three of the nine sources are held abstract-only.

**Changes.** New section, the coverage report's §2.4, and the largest change the
gaps report made to the brief for it. **The generalising statement this chapter
owns under the boundary ruling is not available as a fact and is not available
in the form the ruling states.** The ruling gives this chapter the statement that
spliced-leader trans-splicing occurs in at least three eukaryotic supergroups
and may be ancestral rather than convergent. The gaps report found that sentence
in the introduction of a trypanosome molecular-biology paper, citing one source,
and that the primary behind it does not count supergroups: its phrase is "many
phylogenetically unrelated eukaryotes". A second paper states the opposite model
outright. So the statement enters as an **attributed disagreement between
PFO-433 and PFO-434 and no section may state it flat.**

**Trap.** **No record in this file assigns a lineage to a supergroup**, so
neither the prose nor the heading may count supergroups, and "at least three"
has no record behind it. PFO-433 must say *favoured*, and must not report a
supergroup count. PFO-434 must attribute the punctate distribution, the
frequent-origin reading and the ratchet to those authors, and must not be cited
as the primary for the distribution, which it attributes on its own line to
three earlier papers. **PFO-439 reports presence per species from full-length
cDNA sequencing, not a per-transcript fraction**, and PFO-479 must keep
"full-length cDNAs in the cap-selective library" as its denominator. **The
6,235-of-6,501 figure the coverage report offers may not be used as a
trans-splicing prevalence**: that line reports the share of one particular
leader sequence among cDNAs that already carry a complete leader, in a different
species from that paper's own, attributed there to another paper. PFO-437's
20.9 per cent must carry "underestimate" and the author's three reasons.
PFO-438's 181 must keep its denominator of 3,601 and its conclusion must stay
scoped to that lineage. PFO-436 must say *apparent*, because the finding is an
absence in those data. PFO-440's claim about trypanosomes is a statement about
what was known in 1991, not about trypanosome biology, and its nematode figure
is an upper bound those authors report rather than measure. **PFO-435 is the
record that lets the chapter turn its own standing argument onto these lineage
lists**, and it is the section's spine rather than a caveat at the end. **The
judgement the chapter owns uncited:** that the disagreement is the citable fact
here, rather than either side of it. PFO-434's note flags it as kind 3.
Leads 87 and 88 name a rhizarian case and a pan-eukaryotic survey that were not
opened, so no sentence may present the list as complete.

### 7. `sec-euglena-code` — Introns with no conventional boundaries — NEW

**Argues.** One genome-scale study reports a lineage using introns without
conventional boundaries codominantly with conventional ones, deduced structural
rules for the unconventional class, built five fully artificial cassettes to
satisfy those rules alone and knocked them in, and found the host transcript and
its cellular product at wild-type levels; and the same paper bounds its own
rules twice over.

**Records (3).** PFO-441, PFO-442, PFO-443.

**Budget 155.** Three records, above calibration because PFO-443 carries two
percentages with different denominators and both have to be named in the
sentence.

**Changes.** New section. It sits beside `sec-sl-distribution` because it is the
same lineage, and it argues a different point: that what counts as a splice site
is itself a variable outside the animals, which the synthetic-intron result
turns from an observation into a demonstration.

**Trap.** PFO-441 must attribute the uniqueness to those authors rather than
state it as a fact about eukaryotes, because it is a claim about the whole of
eukaryotic life made from one genome's annotation. PFO-442's readout was
transcript accumulation and granule formation, **not a direct measurement of
splicing efficiency**, and must not be generalised past the one locus the
cassettes were placed in. PFO-443's two percentages have different
denominators, one of annotated unconventional introns excluded from the
derivation and one of all annotated unconventional introns, so **no sentence may
subtract or combine them**. One further hazard, named in that record's own note:
one of its percentages is also the Arabidopsis prevalence figure in PFO-001 from
an unrelated paper, and the two must never appear in one passage without their
subjects attached.

### 8. `sec-dna-processing` — Isoforms made before transcription — NEW

**Argues.** Two ciliate groups in two classes describe alternative processing of
germline DNA as analogous to alternative splicing, in their own words and with
their own disanalogy, that the DNA is cut and capped rather than rejoined; one
germline region in one of them supplies three somatic members of a gene family;
and in a diplomonad a heat-shock gene is expressed from two open reading frames
777 kilobases apart, joined into one message by trans-splicing, in an organism
where a transcriptome-wide search found exactly one further case.

**Records (9).** PFO-444, PFO-445, PFO-446, PFO-447, PFO-448, PFO-480,
PFO-481, PFO-449, PFO-450.

**Budget 370.** Nine records at calibration, with the margin spent on
denominators: three of the nine carry a count whose denominator is not the one a
reader will assume.

**Changes.** New section, the coverage report's §2.3, and the assumption the
report finds entirely absent from the chapter. The gaps report added two records
the report reported as absent, from the body of a paper whose relevant sentence
the report had read only in a caption, and these are the single largest gain
from that re-reading.

**Trap.** **Independence.** One author is on PFO-447, PFO-448, PFO-480 and
PFO-481. Only PFO-444 to PFO-446 are from a different group, on a different
species. Four records are not four independent sources and each note says so.
**Denominators.** PFO-445's about-10-per-cent is of gene-sized chromosomes and
must keep "rarely disrupts genes" beside it, or a reader takes it to mean that a
tenth of genes come in two coding versions, which that line denies; the source's
own approximation sign may not be dropped. PFO-446's 74 per cent is of
chromosomes with strongly supported sites, a different denominator again, and
the two may not be combined. PFO-481's 31 per cent is of germline loci
identified by mapped transcripts and is an **upper bound** on alternative
processing, because the line puts alternative processing inside the scrambled
category without separating it. **Counts that may not be written.** No sentence
may put a number on the beta-tubulin paralogues: PFO-447's abstract says only
"diverse", a 2019 review the coverage report cited was not opened, and the 2015
primary names two somatic genes from three germline loci. PFO-448 must stay with
the gene family measured and not be generalised to the species. PFO-449's
777-kilobase result must be attributed to the earlier paper its line cites,
**and must not be called alternative splicing**, because one product is made and
not two; PFO-450 exists so the chapter cannot state it as a general feature of
the organism, and must say the search was computational and over available
transcriptome data. PFO-444 must carry the disanalogy, because the value of the
case is that one product class is generated before transcription by cutting
alone, and a sentence saying a ciliate "alternatively splices its DNA" would
misdescribe the mechanism. PFO-480 must carry those authors' own statement that
they cannot tell which of processing and duplication drives the gene-family
expansion. **The judgement the chapter owns uncited:** that "one locus, many
isoforms" does not describe either object. PFO-444's and PFO-449's notes flag it
as kind 3. Lead 83 records that the cleanest single-locus form of this, one
germline locus giving exactly two somatic products, is caption-only and stays a
lead.

### 9. `sec-plants` — Plants — PATCH

**Argues.** The standard plant prevalence figure is one library with an unusual
construction and a narrow sampling frame, the counting rule alone moves it ten
points on the same dataset, the published series it tops climbed with transcript
coverage rather than with any revision of the biology, the most-quoted
plant-against-animal contrast has no primary in hand, and the first reference
annotation to take alternative splicing in was a moss.

**Records (11).** PFO-001, PFO-312, PFO-423, PFO-325, PFO-313, PFO-302,
PFO-322, PFO-300, PFO-301, **PFO-460, PFO-461**.

**Budget 410.** Measured 322, lifted unchanged. Plus 88 for the two moss
records.

**Changes.** One addition and nothing else. The chapter contains no
non-angiosperm plant: `Physcomitr`, `moss`, `bryophyte`, `fern` and `gymnosperm`
all return zero matches. PFO-460 and PFO-461 were promoted from a chapter-9
lead that routed them here, and they are an annotation decision taken in a
non-model organism rather than a prevalence estimate.

**Trap.** PFO-460's first-time statement is **scoped by those authors to that
genome's own released annotation**, not to annotation in general, and a sentence
saying this was the first reference annotation anywhere to carry alternative
splicing would assert a priority the line does not. Its percentage's denominator
is annotated loci in that release, **so it is not a prevalence estimate for the
organism and must not be set beside the survey-derived plant prevalences in this
same section.** PFO-461 must keep the source's own "seems to" and must attribute
the Arabidopsis side of its comparison, which comes from a different assay.
PFO-322's note holds the five plant denominators that are not interchangeable
and names which two of the five are comparable with each other and why; **that
list is the section's working constraint and no table may put two of the others
in one row set.** PFO-423 is the authors' own attribution of part of the
ten-point gap to their junction filter, so the chapter may not assign all ten
points to what the junction-blind method cannot see. PFO-302's honest position
is that the 70 per cent has no primary in hand, and lead 78 records that the one
candidate primary is not in the corpus. PFO-300 carries two internal
inconsistencies in its own paper that a writing pass must not average.

### 10. `sec-flm-dose` — Flowering time and the problem of dose — LIFT

**Argues.** Warm-temperature FLM splicing has been read three ways in a decade,
as antagonism between two isoforms, as abundance of one, and as destruction of
the repressor by decay, and the experiment that ought to settle it split in two
inside one paper: the endogenous deletion gives an ordering a dominant-negative
isoform would not produce, while the same isoform driven from a constitutive
promoter does flower early.

**Records (13).** PFO-004, PFO-005, PFO-100, PFO-101, PFO-102, PFO-103,
PFO-104, PFO-105, PFO-106, PFO-107, PFO-108, PFO-109, PFO-112.

**Budget 524.** Measured 524. **LIFT: the budget is the length of the text being
copied, not a figure derived from the records.** The coverage report puts the FLM
dose argument on its do-not-touch list, and its closing sentence, that
FLM-delta can act as an inhibitor at a dose the endogenous gene is not shown to
reach, is the resolution the records support.

**Trap, for the reviewer rather than the writer.** PFO-100 and PFO-101 are the
two halves of a dispute internal to one paper and must stay a dose dependence
rather than a side. Seven of these thirteen records are abstract-only and the
experimental detail the dispute turns on is unreadable from the abstracts, which
lead 11 records. Authorship across the two 2013 papers cannot be compared,
because neither corpus record carries an author list, so no shared-laboratory
statement may be made.

### 11. `sec-flm-alleles` — Natural alleles that move the same ratio — LIFT

**Argues.** Wild accessions supply the perturbations a laboratory would struggle
to design, and the panel of unrelated insertions in one intron is the ratio
model's hardest result to accommodate, because all four lines scored flowered
early whatever their FLM-delta level.

**Records (4).** PFO-110, PFO-111, PFO-140, PFO-113.

**Budget 225.** Measured 225. LIFT.

**Trap, for the reviewer.** PFO-110, PFO-111 and PFO-140 all carry the same tier
label and the same reason: the insertion changes elongation as well as splicing,
so a sentence calling it simply a splicing variant, or simply a low-expression
allele, would misstate it. PFO-113 is the one FLM natural allele that is a
splice-site change and nothing else. The ten natural accessions in that paper
share one element at one position and a recent common ancestor, so they are not
independent events; the four engineered insertions are.

### 12. `sec-maf2` — MAF2 acquired the same trick separately — PATCH

**Argues.** A second gene of the same clade acquired temperature-dependent
splicing independently and acts by a separate, additive route, its warm variant
is not a decay substrate despite carrying a premature stop, and two laboratories
reach opposite conclusions about what its cold-abundant variant does when
overexpressed.

**Records (9).** PFO-006, PFO-114, PFO-115, PFO-116, PFO-117, PFO-118,
PFO-144, PFO-145, PFO-402.

**Budget 342.** Measured 420. Minus 43 for the co-suppression-control sentence
at lines 255–258. Minus 60 for the primer-pair passage at lines 263–269. Plus 25
for a replacement clause naming the two differences that do not resolve the
disagreement.

**Changes.** Heading, from 62 characters to 38. And the coverage report's §4.1
cut, **partly taken.** The report asks for the construct audit to go and for the
photoperiod sentence to stay. The text being cut, 43 words at lines 255–258:

> Those authors repeated the test in an accession null for FLC and MAF2
> expression, which also fails to express MAF3 and MAF4 properly, so that
> co-suppression of relatives could not confound the result.

and 60 words at lines 263–269:

> On the second point, those authors checked expression with a primer pair at
> each end of the insert, and only a subset of lines expressed both ends
> [@rosloski2012maf2variants]. That association between proper expression and
> phenotype is the ground on which they attribute their own short-day late
> flowering to the transgenes [@rosloski2012maf2variants].

**What may not go with them.** PFO-402 exists to carry the transgene-integrity
qualifier and nothing else, so the replacement clause must keep **transgene
integrity** as one of the two named differences, which is what the report's own
replacement wording does. Cutting the qualifier outright would discard the
reason the record exists. The 27-word photoperiod sentence at lines 261–263
stays, because it rules out the obvious reconciliation.

**Trap.** PFO-114's own line reports that an earlier study saw the opposite sign
for the same construct, so **a sentence must say the result is contested rather
than assert it.** PFO-402's note closes one inference and opens another: what
that line concludes is about **short** days, and the further inference that this
weakens the long-day null is the annotator's and is not stated in the source. So
the chapter may state the uneven expression and those authors' short-day
reading, and may not state that the long-day null is thereby undermined.
PFO-115's three-decay-mutant test holds under that paper's conditions only.
PFO-117's rare third variant is the dose objection reappearing in a second gene,
which is why it is worth its words. PFO-118 is a whole-gene double knockout and
supports the architecture around the isoform claims rather than being one.

### 13. `sec-coolair` — COOLAIR and the case against needing it — LIFT

**Argues.** Single-base experiments make the antisense isoform choice causal and
one control puts the effect inside the antisense transcript rather than beside
it, yet two groups find the antisense transcripts unnecessary for vernalisation,
a third shows that every allele built to remove them makes new ones, and a
fourth supplies the reconciliation, that the Polycomb route can silence the
locus on its own.

**Records (14).** PFO-007, PFO-119, PFO-120, PFO-121, PFO-122, PFO-141,
PFO-146, PFO-123, PFO-124, PFO-142, PFO-143, PFO-125, PFO-126, PFO-127.

**Budget 702.** Measured 702. LIFT. The heading changes and no sentence does.

**Changes.** Heading only: 61 characters to 38, and the comma-tail opening
`STYLE.md` forbids goes with it.

**Trap, for the reviewer.** The chapter already states the asymmetry the
citations hide, that five of the eight sources share a senior author and the two
negative results come from two other groups, and that is the passage most at
risk from a copyedit. PFO-126's scope is the alleles that paper examined, **not
every negative result in the literature**, and the chapter already scopes it
that way in two places. PFO-142 is the direct rebuttal to PFO-126 and the two
measure the same transcripts in overlapping genotypes, so the chapter reports
both rather than quoting one. PFO-122's terminator-exchange control is the same
class of construct PFO-126 indicts, which the chapter already says.

### 14. `sec-clock` — The clock splices itself unproductively — LIFT

**Argues.** Unproductive splicing is widespread among the clock genes and one
event is conserved across plant phyla; one variant has been tested as an isoform
and moves both period and a freezing phenotype; and a later study bounds that
case on dose, because the variant protein could be detected at normal growth
temperature only after enrichment.

**Records (9).** PFO-008, PFO-009, PFO-128, PFO-129, PFO-130, PFO-131,
PFO-132, PFO-133, PFO-134.

**Budget 353.** Measured 353. LIFT.

**Trap, for the reviewer.** PFO-132 to PFO-134 all carry the same label and the
same reason: the insertion sits in the cold-switched alternative exon, the cited
line states only that the cold induction of the fully spliced transcript is
absent, and those authors call the line a loss of function. The chapter already
describes it as an insertion allele in the splicing switch rather than a knockout
of one isoform, which is the correct form. PFO-130 is the dose objection reaching
the clock case, and the chapter already carries the two together. Three of these
records were read as a preprint and the chapter already says so.

### 15. `sec-rgenes` — Three resistance genes need splicing, two do not — PATCH

**Argues.** Five resistance genes have been tested by removing the relevant
introns, three say splicing is required and two say it is not, a sixth gives an
answer of a different kind, the one disagreement is between two assays of one
gene, and neither negative case is as clean as it first reads.

**Records (28).** PFO-150, PFO-151, PFO-405, PFO-152, PFO-154, PFO-153,
PFO-184, PFO-403, PFO-404, PFO-155, PFO-156, PFO-185, PFO-186, PFO-187,
PFO-157, PFO-158, PFO-159, PFO-160, PFO-161, PFO-188, PFO-189, PFO-419,
PFO-417, PFO-424, plus PFO-415, PFO-416 and PFO-418 **route-only**, and PFO-425.

**Budget 1,172.** Measured 1,306 for lines 386–521. Minus 99 for the quoted
passage below and the stunted-line clause. Minus 35 where the standing objection
comes down from three sentences to two.

**Changes.** Heading, from 59 characters to 47. And the coverage report's §4.2
cut, **partly taken, because three of the six records in that passage were
written to anchor it.** The text being cut, 77 words at lines 496–502:

> A 2014 review raises the objection that the flax M locus is itself
> alternatively spliced and could substitute in trans for splicing at L6. It
> reasons from a potato case where a related protein complemented a truncated
> one [@yang2014plantimmunity]. The same review then rebuts its own objection,
> on the ground that transient co-expression of the intronless transgene with
> its matching effector still gave an apparent hypersensitive response
> [@yang2014plantimmunity].

plus the clause about the one stunted line and its aberrant truncated transcript,
inside lines 509–514.

**That cut honours PFO-415, PFO-416 and PFO-418 rather than discarding them.**
Those three records were written because PFO-158's note and lead 30 treated the
M-locus substitution as an open caveat the chapter had to carry, and what the
gaps pass found is that the review raising it rebuts it in the next sentence, on
a transient assay the same paragraph then argues is not a way to test what
splicing does. So the purpose of the three records is to **remove** a caveat from
the chapter, not to add one, and the chapter carrying neither side is the
outcome they argue for. They stay routed here so that purpose is visible, and
they are route-only.

**What may not go with them.** The 80-word standing objection at lines 502–509
is PFO-417 and **stays**, compressed to two sentences: it is the published
objection to the assay, it applies to both negative cases, and the coverage
report's own keep-sentence is this record. **PFO-424's promoter half also
stays**, which the report's cut would have taken: no tobacco transformant
expressed the intronless gene from its own promoter, so no firm conclusion
follows. That is a different objection from the transient-assay one and it is the
one that reaches the stable-transgenic experiment, which the transient objection
does not.

**Trap.** The table `#tbl-rgene-introns` and its caption are the best piece of
evidence-weighing in the chapter on the coverage report's reading and **are not
touched**. PFO-150's rescuing construct carried genomic sequence as well as the
intron, so it differs from the cDNA transgene in more than the alternative exon
and PFO-405 records it; no sentence may assign the restored resistance to the
alternative transcript alone. PFO-184 is a within-species contradiction of
PFO-150 and must be reported as a dispute, not resolved: PFO-403 and PFO-404
name the three differences that stop the two being a head-to-head, and PFO-404's
note closes one of them against the chapter, because **the 2000 abstract never
states which promoter its stable transgenics used**, so a sentence saying the
2021 experiment changed the promoter relative to the 2000 one is not supported.
PFO-155's "expression was not affected" is the abstract's own statement with no
numbers, so the book may not quantify it. PFO-185 to PFO-187 are the same
laboratory as PFO-155 and PFO-156, so they are a follow-up and not an
independent replication; PFO-157's note establishes that the three positive
cases do come from three different groups. PFO-186 is cell death in a
heterologous species after transient expression, which is an activity and not
the resistance phenotype. **PFO-187 is the record that keeps the section
honest**: those authors found inducible splicing changes outside the
gene-for-gene pairing, so an induced isoform shift is not by itself evidence
that the shift is doing the resisting. PFO-189's polymorphism is a candidate
cause and not a demonstrated one. PFO-419's last sentence is its honest limit:
the abstract does not say which delivery route was used for the intron-deprived
derivative, and PFO-425 is the published statement that supplies it. Nineteen of
the 28 records here are abstract-only; leads 28 and 29 record that half this
topic's primaries are reachable only through abstracts.

### 16. `sec-sr-import` — An import receptor reaches two resistance genes — LIFT

**Argues.** Losing the receptor that imports SR proteins into the nucleus shifts
the transcript mixture of two named resistance genes and costs the plant
resistance, and the same paper shows why that is not a clean target list.

**Records (4).** PFO-167, PFO-168, PFO-169, PFO-422.

**Budget 174.** Measured 174 for lines 523–538. LIFT. This is split out of
`sec-rgenes` as its own section because its subject is a regulator rather than a
gene test, and `sec-rgenes` is the longest section in the chapter either way.

**Trap, for the reviewer.** PFO-167's perturbation is of the import receptor and
not of an isoform, and the paper says so itself: the levels of both
resistance-gene transcripts fell as well as shifting in proportion, so the
suppression cannot be attributed to the ratio alone. PFO-422 is the authors' own
specificity sentence and reads as partial specificity rather than a defined
target list, which the chapter already states. PFO-168's cDNA transgene carries
the same confound as the tobacco case.

### 17. `sec-one-isoform` — Supplying one isoform and watching a whole plant — LIFT

**Argues.** Three plant cases use a tighter design than the intron deletions,
supplying one isoform and then scoring a whole plant, two of the three from the
gene's own promoter; and one result in the same body of work keeps the family
honest, because across one gene family with one shared splicing mechanism only
some of the variants repressed signalling.

**Records (15).** PFO-179, PFO-180, PFO-181, PFO-190, PFO-191, PFO-406,
PFO-176, PFO-177, PFO-178, PFO-414, PFO-193, PFO-194, PFO-195, PFO-196,
PFO-197.

**Budget 625.** Measured 625. LIFT.

**Trap, for the reviewer.** PFO-180 is the strongest isoform-specific plant
immunity experiment in the file and the chapter already carries its sign
correctly: the normal isoform is a negative regulator, so restoring it makes
plants less resistant. PFO-181 says reduced functionality rather than loss, so
the short protein may not be described as dead, and the chapter already says it
functions poorly rather than not at all. PFO-406 is why the chapter already
names the overexpressed fusion proteins as the exception to the design it
describes. PFO-178's two targets move in opposite directions and must not be
presented as one mechanism; its truncated form could not be tested at all, and
PFO-414 records that this paper's viable overexpressors contradict an earlier
report, which the chapter should not quietly drop. **PFO-195 is the most useful
negative qualifier in the whole file** and the chapter's closing sentence here
rests on it.

### 18. `sec-hab1` — An ABA phosphatase that works both ways — LIFT

**Argues.** One phosphatase gene makes two products with opposite sign in
hormone signalling, by keeping the binding and losing the catalysis, and three
unrelated lesions in the splicing machinery converge on that one splice choice
and are all relieved by supplying the same isoform.

**Records (6).** PFO-162, PFO-163, PFO-164, PFO-165, PFO-166, PFO-192.

**Budget 217.** Measured 217. LIFT.

**Trap, for the reviewer.** PFO-162 and PFO-192 carry consecutive DOIs in one
journal and year, so they were published together and are not an independent
replication of each other. PFO-163's partner is the kinase named on its line;
**SWI3B appears nowhere in it** and lead 33 records that writing SWI3B into this
passage would cite a mechanism none of the recorded sources supports. PFO-166 and
PFO-191 both touch the same splicing regulator and neither names the same site,
so the chapter must not join them.

### 19. `sec-crops` — Splice alleles a breeding programme would take — PATCH

**Argues.** Crop splice alleles carry single-digit effect sizes, one broken
splice site can make two products rather than a knockout, and the oldest of
these traits rests on one letter at a donor site with the control that makes the
splicing interpretation stick, because deleting the intron moved the trait only
in the lines carrying the poorly spliced allele.

**Records (15).** PFO-014, PFO-170, PFO-171, PFO-174, PFO-175, PFO-172,
PFO-173, PFO-135, PFO-136, PFO-137, PFO-183, PFO-138, PFO-139, plus PFO-012 and
PFO-013 **route-only**.

**Budget 617.** Measured 735. Minus 87 for the rice locus at lines 636–643.
Minus 31 where the wheat gamma-subunit case comes down to one sentence.

**Changes.** Heading, from 51 characters to 45. And the coverage report's §4.5
cut, **taken for one of the two loci.** The text being cut, 87 words at lines
636–643, opening:

> In tropical japonica rice, six SNPs at the OsLG3b locus change how the
> OsMADS1 transcript is spliced, and that splice variation was associated with
> grain length in a candidate-region analysis [@yu2018oslg3b].

The chapter's own hedge is the reason: an association in a candidate-region
analysis, inside a section that opens by saying the effect sizes are not large.
**The second locus the report would cut is kept at one sentence**, because it is
the only case here of two variants of one gene pulling in opposite directions,
which is the section's own point and is stronger than the rice locus. The text
being compressed is lines 645–649, 61 words.

**Trap.** PFO-170 is a splicing-efficiency case and not a two-protein case, so
the chapter must present it as isoform usage altering abundance rather than as
two proteins doing different jobs, which it already does. PFO-171's two figures
are that paper's figures for two lines and not a general effect size for the
allele. PFO-174's allele is **induced from a mutagenised population, not a
natural variant**, and the gene is a negative regulator, so this is a
mis-splicing loss of function that increases the trait rather than a second
isoform doing a job. PFO-175's nine-to-three split is a clone count from one
tissue and not a quantified isoform share. PFO-173 is the argument against
reading every expression change in a splicing mutant as a splicing effect, and
PFO-172's "specifically" is that paper's own word against one comparator allele,
not a genome-wide survey, so the chapter may not say the regulator has one
target. PFO-138 must be described as a transcript-level allele rather than a
demonstrated splicing change, because no altered splice product was shown, and
the chapter already says so. PFO-183's activity difference is a yeast reporter
assay and no fruit phenotype was measured against the cross-species splice-site
difference. Lead 37 records four crop loci examined and rejected because the
causal variant is not a splicing change, so the chapter may not add one from
memory.

### 20. `sec-stress-splicing` — Stress splicing is measured, not explained — LIFT

**Argues.** Stress changes plant splicing and the literature on it is
overwhelmingly descriptive: the nearest case to a named gene whose isoform ratio
was perturbed on purpose stops at biochemistry, and that gap is worth stating
because a reader scanning review articles would not guess it.

**Records (6).** PFO-010, PFO-326, PFO-327, PFO-035, PFO-011, PFO-182.

**Budget 325.** Measured 325. LIFT. Heading only, from 58 characters to 41.

**Trap, for the reviewer.** The closing sentence here, that no study in this
book's corpus supplies one of those isoforms on its own and scores a plant for
cold tolerance, is a corpus-scoped absence in the book's own voice. Lead 39
records the searches behind it and says the chapter should state it plainly.
**Keep the narrow scope term**, which is what the chapter has: `PLAN2-DEFECTS.md`
§20 is the ruling that the narrow form is not merely safer but closer to true.
PFO-326's missing control means the 49.4 per cent cannot be compared with the
61.2 per cent in `sec-plants` in either direction; the chapter already says so.
PFO-010's own paper is internally inconsistent about its tenth, and the chapter
must follow one line and not average. PFO-327 means the depth in that abstract
describes the sequencing and not the splicing analysis.

### 21. `sec-budding-yeast` — Budding yeast is a poor guide to splicing — LIFT

**Argues.** Splicing is required in about 4 per cent of this yeast's
protein-coding genes and its introns are structurally plain, yet alternative
splice site use inside that small set is not rare; and some of the simplicity
was acquired, since one widely conserved alternatively spliced gene was replaced
by a duplicated intronless pair at whole-genome doubling.

**Records (5).** PFO-015, PFO-219, PFO-412, PFO-016, PFO-215.

**Budget 213.** Measured 213. LIFT. Heading only, from 59 characters to 40.

**Trap, for the reviewer.** PFO-412 is the constructed denominator and the
chapter already states it: those are predicted introns surviving that paper's
own filters out of a candidate set, not a count of introns in the genome, which
the same paper puts lower. PFO-215 and PFO-016 share a senior author, so they
are one laboratory and not an independent replication.

### 22. `sec-yeast-introns` — A yeast that keeps introns it almost never uses — PATCH

**Argues.** Two papers published back to back located the function of an intron
in two different places, the intron's presence in the genome and the excised RNA
itself, and six years later one of those groups narrowed its own claim to the
set of introns that are spliced better under starvation.

**Records (7).** PFO-220, PFO-221, PFO-222, PFO-223, PFO-224, plus PFO-225 and
PFO-226 **route-only**.

**Budget 200.** Measured 454. Minus 58 for the structure-inside-one-intron
passage at lines 806–810. Minus 53 for the bimodal-population passage at lines
810–815. Minus 34 where the self-regulating gene moves to `sec-cryptococcus`.
Minus 109 where the 2019 pair comes down from 336 words.

**Changes.** The coverage report's §4.3, **partly taken, and its stated reason
rejected.** The report says of the three passages that "none is an isoform — in
all three cases there is one product". The records disagree, and they are this
project's own tiering: PFO-227's note states plainly that "the two isoforms here
are the spliced message and the retained-intron message", and PFO-225 and
PFO-226 both carry the top tier. So the cuts are taken on a different ground,
which is subject rather than category, and one of the three is kept.

The text being cut, 58 words at lines 806–810:

> Two further yeast introns matter for reasons of their own. Deleting a
> predicted RNA structure from inside the GLC7 intron, while leaving the intron
> in place, removed the cell's ability to respond to salt stress. The structure
> acted only when present on the same molecule [@hooks2016intronicrna].

This goes because PFO-225's own note says the functional unit is a structure
inside the intron and not the intron's presence or its excised body, which is a
third subject the section does not need. And 53 words at lines 810–815:

> An intron in the untranslated leader of the small ribosomal subunit gene
> RPS22B splits a clonal population in two under osmotic stress, making protein
> levels bimodal [@lukacisin2022intronheterogeneity]. The two subpopulations
> then trade against each other. Low-protein cells outlast sustained
> starvation, while high-protein cells recover faster from a brief one
> [@lukacisin2022intronheterogeneity].

This goes because the quantity is a protein level across cells rather than an
isoform choice. **No cross-reference replaces it**: chapter 8's
`@sec-bimodality` is about which isoform a cell uses, which is a different
quantity, and asserting the parallel is not something any record here does.

**The third passage is kept and moved.** The 34 words at lines 815–818 on the
self-regulating gene go to `sec-cryptococcus`, where PFO-227's own note asks for
them: the orthologue's intron-retaining message is also the one that rises when
the decay pathway is removed, and that section is where retention setting
expression level is the argument.

The 2019 pair at lines 770–804 comes down from 336 words. What must survive:
PFO-222's structural finding, that a short branch-point-to-3′-splice-site
distance is both necessary and sufficient for an excised intron to persist, and
PFO-224's bound.

**Trap.** PFO-224 **bounds PFO-220 rather than replicating it**: it says the
relevant set of introns is smaller than most and names the discriminating
property, and nutrient depletion raises splicing of one set and lowers it for
another, so a sentence saying splicing improves under starvation is too simple.
The chapter already carries both. PFO-220 and PFO-222 are from different groups
and appeared back to back in one issue, which the chapter already says; PFO-224
shares a first author with PFO-220, so it is a deepening and not an independent
replication. Both 2019 records are abstract-only.

### 23. `sec-two-loci` — Two loci where the choice has a consequence — PATCH

**Argues.** As of 2013 one budding yeast gene was known to make two functional
messages by splicing and the other case had only its longer isoform shown to do
anything; the second has since been worked out in detail, the choice between two
splice sites four nucleotides apart being read out by the spliceosome's own RNAs
during an assembly transition, and the short isoform has a job visible once a
second pathway is broken.

**Records (8).** PFO-217, PFO-216, PFO-218, PFO-212, PFO-213, PFO-420,
PFO-214, PFO-421.

**Budget 307.** Measured 342 for lines 820–854. Minus 35 for the membrane
topology detail at lines 838–843, keeping the orientation difference itself.

**Changes.** Two. **The inline heading is split out**, which is the structural
defect: `### Meiosis, and a spliceosome in short supply` sits inside the final
paragraph at line 854 and renders as prose. It becomes `sec-meiosis`. And the
coverage report's §4.4 cut, taken as it asks: keep that the two isoforms sit in
the inner nuclear membrane in different orientations, which is the isoform fact,
and cut the protease method and the topology detail. The text being cut, 35
words inside lines 838–843:

> An inducible protease tested which tagged terminus could be reached from the
> nucleoplasm. The long product crosses the membrane twice with both ends facing
> the nucleoplasm, while the short product crosses once and leaves a short tail
> in the perinuclear space [@grund2008src1].

The orientation sentence at lines 836–838 stays and keeps its citation.

**Trap.** PFO-420 is routed here because the trap depends on it: **the topology
is not a result of the 2025 splicing paper.** It sits in that paper's
introduction citing four earlier studies, nothing in its results tests membrane
arrangement, and a grep of the whole document for the relevant terms returns
that one line. The chapter already cites the 2008 paper, PFO-421, which measured
it, and that must not be repointed. PFO-214 **directly contradicts PFO-217**,
which records the 2013 position that only the longer isoform had been shown to
be functional; the contradiction is a resolution in time rather than a dispute
between contemporaries and the chapter should say so, which it does. PFO-214's
phenotype is synthetic, appearing on a mutant background, and that must not be
dropped; it was read as a preprint. PFO-218 is the bound on PFO-216 and the
reason the localisation story's functional evidence is weak: removing either
isoform produces no phenotype a laboratory can easily see. The primary for that
dual localisation is not in the corpus, so PFO-216 rests on the citing paper's
own statement and its own predictions.

### 24. `sec-meiosis` — The spliceosome is in short supply at meiosis — NEW id, LIFT prose

**Argues.** What regulated splicing budding yeast retains is concentrated in
meiosis, and the reason those genes are the ones that benefit is supply: their
introns are poor substrates, the spliceosome is limiting, and global splicing
efficiency rises when the genes that consume most of it are switched off.

**Records (9).** PFO-017, PFO-230, PFO-231, PFO-411, PFO-228, PFO-229,
PFO-018, PFO-232, PFO-233.

**Budget 437.** Measured 437 for lines 854–901. **The prose is lifted
unchanged.** The only change is that its heading becomes a heading, on its own
line, with an identifier. The heading is retitled from "Meiosis, and a
spliceosome in short supply" because `STYLE.md` forbids opening a heading with a
comma-tail.

**Trap, for the reviewer.** PFO-232 **bounds PFO-018 rather than confirming
it**: a second group with no shared authors locates the mechanism in nuclear
sequestration from the translation machinery and does not rest on splicing at
all, so a sentence saying that regulator works by inhibiting splicing rests on
one group's reading of one 2011 paper. The chapter already attributes rather
than adopts. PFO-233 shares two authors with PFO-018, so it is partly the same
laboratory and not independent support, which the chapter already says. PFO-230
is that paper's introduction summarising the competition result it builds on, so
the primary for the competition is PFO-228 and PFO-229, both abstract-only.
PFO-411 carries the second, opposite-signed role of the same remodelling ATPase
and the chapter keeps both signs.

### 25. `sec-frq` — A fungal clock set by which start codon is used — LIFT

**Argues.** The best functional isoform pair in the fungi is a clock gene whose
temperature-sensitive splicing choice decides which initiation codon is used,
and the experiment that made single-isoform strains argues against the function
the pair was assumed to serve, because each strain is already
temperature-compensated.

**Records (6).** PFO-200, PFO-201, PFO-202, PFO-203, PFO-204, PFO-205.

**Budget 276.** Measured 276. LIFT.

**Trap, for the reviewer.** PFO-202 is the bound and the chapter already states
it: calling the pair a temperature-compensation device is contradicted by its
own primary. **PFO-203's note forbids writing the phosphorylation direction from
that paper**, because its abstract and its own figure title and two body lines
disagree in sign; the chapter states only stability and binding, which is
correct. PFO-204's deletion strains are necessary-region evidence and are not
isoform substitutes. PFO-205 is a preprint and the chapter says so.

### 26. `sec-cryptococcus` — Intron richness buys no extra proteome — PATCH

**Argues.** Across one comparative study the per-gene splicing rate rises with
how multicellular the group is, and the intron-richest fungus has nearly every
expressed gene alternatively spliced and its own authors call that an
inefficient way to vary a proteome; what the retained introns do instead is set
expression level, by a route that does not run through nonsense-mediated decay.

**Records (14).** PFO-019, PFO-021, PFO-241, PFO-242, PFO-022, PFO-236,
PFO-234, PFO-235, PFO-307, PFO-237, PFO-238, PFO-239, PFO-240, **PFO-227**.

**Budget 637.** Measured 603. Plus 34 for the self-regulating-gene passage
arriving from `sec-yeast-introns`.

**Changes.** Two. Heading, from 80 characters to 37. And PFO-227 arrives, with
its 34 words, because its own note asks for it to sit beside the observation
that the orthologue's intron-retaining message is the one that rises when the
decay pathway is removed. That is the same autoregulatory logic in a genome
where almost every gene has introns, and this is the section where retention
setting expression level is the argument rather than an aside.

**Trap.** PFO-238's nuclear-retention step is those authors' inference and must
be marked as a model; the decay-independence is measured. PFO-241 is in tension
with PFO-021, roughly double the per-gene rate for the same group by a different
method, and **the two figures may not go on one axis without naming the method
for each**; the figure caption already says so and the prose must too. PFO-242's
functional consequences are computational domain and targeting annotation with
no protein measured and no mutant made, and the chapter already reads the figure
that way. PFO-234 and PFO-236 disagree on the same quantity in the same species
by four points, which is almost certainly an annotation version and not a
dispute, and **the chapter must quote one figure with its source rather than
averaging or writing "roughly half" as if both agreed**; it currently quotes the
primary and names the compilation, which is right. PFO-236 is that paper's
introduction citing three other sources, so it must be attributed as a
compilation. PFO-234's figure and the earlier band are not comparable and any
table setting them side by side must state both inclusion rules. PFO-240's
identifier is inconsistent between two lines of its own paper and **must not be
printed**; its anchor is a figure caption and the matching discussion sentence
is what PFO-238 uses. PFO-307 is a citing statement and must be used as one; the
primary behind the band is named in lead 76 and was not opened for a number.
PFO-237's senior author is on both that paper and PFO-022, so this is a
laboratory revising its own emphasis rather than an outside challenge, which the
chapter already says and which makes it more reportable rather than less.

### 27. `sec-fungal-pathogens` — Infection and symbiosis use a scalpel — PATCH

**Argues.** Pathogens remodel their isoform repertoire as they invade and two
loci have been taken as far as isoform-specific complementation, but in both
human pathogens that run the same stress-response arrangement the kinase has
substantial functions that do not run through the spliced transcription factor;
across seven pathogens no gene with a condition-dependent isoform shift had a
counterpart doing the same thing in every other species; and one symbiont's
effector shifts the splicing of a small number of host genes against the number
that host is predicted to splice at all.

**Records (15).** PFO-023, PFO-209, PFO-210, PFO-211, PFO-206, PFO-207,
PFO-208, PFO-401, PFO-247, PFO-248, PFO-245, PFO-243, PFO-244, PFO-246,
PFO-249.

**Budget 735.** Measured 732. Plus 3 where one clause becomes a cross-reference.

**Changes.** Two. Heading, from 58 characters to 37. And the clause at lines
1025–1027, "that is cut by the kinase Ire1 rather than by the spliceosome",
becomes a pointer to `@sec-not-the-spliceosome`, which is where the four facts
behind it now live. Nothing else changes.

**Trap.** PFO-401 narrows PFO-206's "every": the pre-spliced allele left that
strain still not fully restored for growth at high temperature, and the strain
deleted for the target was more heat-sensitive than the one deleted for the
kinase, so the splicing event does not account for the whole phenotype. The
chapter already carries the narrowing. PFO-207 is the limit: neither allele
restores the capsule, so one branch of the pathway runs without the splicing
event. **PFO-248 is the second instance of that shape in a second species from a
second group**, which is a stronger thing to say than either alone, and the
chapter should be careful with the term "unconventional splicing" in that
organism, because it is doing real work in one response and much less in the
other. PFO-247's perturbation is in the enzyme and not the message, so no
sentence may say the spliced isoform was shown to do a job there. PFO-245's
perturbation is a core-subunit deletion, so it implicates splicing in general
rather than any isoform, which the chapter already says; its note also records a
negative that bears on `sec-meiosis`, that the treatment which rescues
spliceosome mutants in budding yeast did not restore the switch here. PFO-243
shares a senior author with PFO-019 to PFO-021, so it is the same group
extending its own survey, which the chapter already says; a sentence should say
seven species and **not enumerate them**, because that paper names its list in a
figure. PFO-210's isoform-to-kinase assignments are docking predictions and its
virulence reduction is not quantified in the span read; it is a preprint, and
PFO-211 is the protein-level evidence it assumes, from the same institute.
PFO-249 is the record to cite and **PFO-034 is retired**: lead 0 records that the
retired record's wording reached the chapter, the journal version states the
potato result differently from the preprint, and the number the chapter should
use is the body figure, which is a scalpel and is that paper's own point. A
sentence saying the effector shifts the host splicing programme overstates it.

### 28. `sec-protists` — Protists and parasites — PATCH

**Argues.** Most of what follows is architecture and prevalence rather than
function, two cases are the exception, and much of the apicomplexan work in this
chapter comes from one laboratory, which limits how independent the agreement
between those records is.

**Records (0).** This is a part heading with a short body.

**Budget 60.** Measured 47. Plus 13 for one sentence saying what this part now
covers, since the trans-splicing and DNA-processing material has moved into part
2.

**Changes.** One added sentence. **The single-laboratory declaration at lines
1084–1086 stays verbatim**: the coverage report puts it on its do-not-touch list
and it is the host for a caveat the removed callout also carried.

**Trap.** The added sentence is a scope statement in the book's own voice and
must not imply that the lineages moved to part 2 are absent from the chapter.

### 29. `sec-apicomplexan-regulators` — A virulence phenotype with no named target — LIFT

**Argues.** Deleting a splicing factor cut a parasite's brain cyst burden and
complementation restored it, and that is as far as the evidence goes, because the
defect does not reproduce in culture and no transcript has been identified as the
intermediary; the kinases above those factors do not share a regulon with their
presumed substrates; and in another parasite losing a splicing factor's domain
raised virulence instead.

**Records (5).** PFO-026, PFO-250, PFO-251, PFO-252, PFO-271.

**Budget 257.** Measured 257. LIFT. Heading only, from 59 characters to 42.

**Trap, for the reviewer.** PFO-250 deliberately bounds PFO-026 and the chapter
already carries the bound: there is no sequencing, no splicing assay and no
candidate target, and those authors attribute the virulence loss to dysregulated
splicing as a hypothesis. **Any sentence implying that factor works through a
known mis-spliced transcript is unsupported.** PFO-271's perturbation removes a
protein domain and not an isoform, so it is not evidence about isoform choice;
its value is the direction contrast, that the sign of these effects is not a
property of splicing regulators in parasites, which the chapter already says.
PFO-251 and PFO-252 are preprints with no journal version in the corpus and the
chapter says so. PFO-251's note records that the naming in this literature is
not stable, so no sentence should lean on a gene name from it.

### 30. `sec-intron-deletion` — Deleting a retained intron restores a flagellum — LIFT

**Argues.** The strongest functional result in the parasites deletes an intron
from the genome and recovers the protein and part of the structure, falling far
short of wild type, which is what one would expect if the programme has other
members; and how much splicing these parasites do at all depends on what is
counted.

**Records (11).** PFO-024, PFO-025, PFO-253, PFO-254, PFO-407, PFO-255,
PFO-256, PFO-257, PFO-258, PFO-259, PFO-260.

**Budget 625.** Measured 625. LIFT. Heading only, from 62 characters to 46, and
the comma-tail opening goes with it.

**Trap, for the reviewer.** PFO-253's three qualifiers are all in the chapter
already and must stay: the denominator is expressed genes in that experiment and
not the annotated gene set, the counts behind it are small, and the figure is
intron retention only and is not the same quantity as the junction-level
estimate in PFO-025 or the junction increase in PFO-024, so **putting the three
in one table without stating each counting rule would read as an error.**
PFO-407 is the short-read comparison and its note closes one thing against the
chapter: **those authors nowhere call their figure a floor**, so a sentence may
say the short-read data found retained introns the nanopore data did not and may
not put the word floor in their mouths. PFO-256 and PFO-257 are the same
laboratory, so the pair is internal corroboration; PFO-258 and PFO-259 are a
third. PFO-259's perturbation is of a regulator with complementation and is not
isoform-specific. PFO-260 is an illustration and not evidence. PFO-025's work is
the same laboratory as PFO-251 to PFO-255, which the chapter already says at the
end of the passage.

**If the chapter has to lose words, this is where they are.** This section is the
highest word-per-record LIFT section of any size in the chapter, and the coverage
report's §3.2 names the apicomplexan proportion as a problem distinct from the
independence problem. The report protects the single-laboratory declarations and
not the whole section. A ~150-word trim is available in the two paragraphs of
per-species retention figures at lines 1148–1180 without touching a declaration.
**This plan does not take it**, because no record forces it and the passage is
where PFO-253's qualifiers live; it is named so the author can.

### 31. `sec-ciliate-noise` — Regulation or error, argued over one ciliate — PATCH

**Argues.** Ciliates run splicing close to its physical minimum, and what the
retention means is disputed in the same organism: on one reading the introns are
under selection to put a stop codon in frame and the decay pathway removes a
substantial part of the unspliced fraction, and on the other, between 92 and 98
per cent of the variants seen at median expression are mistakes, by a test whose
pattern held with decay disabled.

**Records (5).** PFO-029, PFO-266, PFO-267, PFO-268, PFO-269.

**Budget 270.** Measured 270, with one sentence rewritten at the same length.

**Changes.** One. The closing sentence, "No functional isoform case has been
established in any ciliate in this corpus, which is itself worth recording", is
now ambiguous, because `sec-dna-processing` reports a ciliate case in which
products differ as proteins. **It must be scoped to splicing**: no case in which
one ciliate splice isoform has been given a function. Lead 67 records the
searches behind it and reaches the same answer, and PFO-447 assigns no function
to any product, so the narrowed sentence stands. The scope term "in this corpus"
stays as it is, per `PLAN2-DEFECTS.md` §20.

**Trap.** PFO-268's figure is **conditional on median expression** and must not
be quoted without that condition; it is not a claim that almost all splicing
anywhere is error, and those authors report the same pattern in human
transcriptomes, so it is not a ciliate peculiarity. PFO-267 is the contradiction
or at least the sharper reading, and the chapter does not pick between them.
PFO-269's rate was called the highest then reported for any unicellular
eukaryote and also a likely underestimate by the same authors; **reading it next
to PFO-268 is the point**, because the same quantity can be presented either
way and the difference is in what the measurement is asked to mean. PFO-266's
per-genus figures are a review's summary of five primaries and the ancestral
state is a citation to other work.

### 32. `sec-oomycete` — An oomycete effector that keeps its intron — LIFT

**Argues.** An oomycete turns a transporter gene into a secreted effector by
leaving an intron in, and the two isoforms differ in what they do to a plant,
with two qualifications that matter: the assay is heterologous expression in a
surrogate host, and the infection-induced expression reported for the gene was
measured by a method that could not tell the two isoforms apart.

**Records (4).** PFO-276, PFO-277, PFO-409, PFO-410.

**Budget 190.** Measured 190. LIFT.

**Trap, for the reviewer.** PFO-276's note names why this case is interesting:
it is an intron-retention event that creates a **shorter functional** protein,
the opposite of the unproductive-retention story elsewhere in the chapter.
PFO-277's third qualifier, that cell death in that host can mean recognition as
easily as toxicity, **is not stated anywhere in that paper** and PFO-410's note
says so explicitly, so it must be sourced elsewhere or dropped; the chapter does
not currently assert it and must not acquire it.

### 33. `sec-loss-floor` — Intron loss has a floor — REVISED

**Argues.** Several lineages have almost nothing left to splice and the honest
account of them is a count of introns that keeps moving; where the minor
spliceosome is missing so are its introns; one nucleomorph genome has no introns
and no genes for splicing RNAs at all; and one study measured two nucleomorphs
and found them splicing in opposite directions, which its authors call
surprising in the one case and consistent with the reduction hypothesis in the
other.

**Records (7).** PFO-272, PFO-273, PFO-270, **PFO-462, PFO-465, PFO-482,
PFO-483**.

**Budget 371.** Measured 191, which is lines 1283–1305, the section head and the
Amoebozoa, *Giardia* and *Trichomonas* passages. Plus 180 for the four new
records.

**Changes.** Heading, from 38 characters to 23, because the section no longer
has nothing to report. The four new records close the coverage report's §2.8 and
§2.9, the floor the report says the section needs. The existing prose is
unchanged.

**Trap.** **PFO-482 and PFO-483 are a pair within one paper that cuts both ways
and neither may be generalised to nucleomorphs**; each note points at the other.
PFO-482's readout is the fraction of junction-mapped reads that are spliced,
which is an abundance ratio and not a rate, and must be named as such. PFO-483
must say *consistent with* rather than demonstrates, since no reduction was
performed and the comparison is across two published datasets. **PFO-465 says
splicing RNAs and not spliceosomal proteins**: the coverage report described
that case as a nucleomorph that lost both, and the abstract says RNAs, so the
protein half may not be stated. PFO-462 must name its evidence type, which is
prediction from sequence rather than measurement of splicing, **must not state a
direction of causation**, because the line reports that two absences coincide
and not which came first, and its named examples are examples rather than a
complete list. PFO-272 carries a second, portable lesson the chapter should keep:
most of the junctions one method called failed validation in a genome where the
true answer is known to be small. PFO-273's moving count is a cleaner
illustration of assembly dependence than any prevalence percentage, and that
paper's own closing suggestion of alternative splicing machinery in that species
rests on annotation and duplication differences rather than observed isoforms
and **must not be carried as an isoform claim**. PFO-270's reverse-transcription
explanation is those authors' model from three correlations and not a
demonstration. Lead 94 records that the microsporidian floor was not pursued
beyond the comparison figures inside PFO-463, so no sentence may present the
floor as fully established.

### 34. `sec-introners` — Transposable elements manufacture introns — NEW

**Argues.** Introns are gained as well as lost, and by large numbers between
close relatives: one search across available eukaryotic genomes found tens of
thousands derived from transposable elements, and among three species of one
green alga one had none detectable while another had thousands, with no sequence
similarity between the two sets; and one ciliate group that lost introns
extensively shows no appreciable reduction of the spliceosome, though its own
authors bound that exception on their own figures.

**Records (3).** PFO-466, PFO-463, PFO-464.

**Budget 150.** Three records, and above calibration because PFO-466's
denominator and PFO-463's bound each have to be named inside the sentence.

**Changes.** New section, closing the coverage report's §2.10. The report says
`grep introner` returns nothing anywhere in the project; **that was true when it
was written and is no longer, because PFO-466 added the word to this research
file.** It still returns nothing in any chapter. Without the section the
chapter's intron-loss material reads as a one-way ratchet. It sits beside
`sec-loss-floor` for that reason.

**Trap.** PFO-466's note names the hazard: the number of genomes is **the number
found to contain such introns, not the number searched**, so a reader invited to
compute a per-genome average would be computing over a denominator that is not on
the line. The three-species comparison must keep the no-similarity clause, which
is what makes it independent gain rather than shared inheritance. **PFO-463 must
carry its density comparison**, because without it the exception overstates the
case those authors make: on their own figures that group has not lost introns to
the degree the organisms with reduced spliceosomes have, and the counts are
reciprocal-best-hit homologues of human proteins, so they measure detectable
conservation and not a functioning spliceosome. Those authors also caution that
three lower counts are probably assembly and annotation quality rather than
biology. PFO-464's percentages are of that genome's introns and not of any wider
set, and its conserved motif belongs to one length class and not to short
introns generally. **The judgement the chapter owns uncited:** that introners are
what stop intron number reading as a ratchet. PFO-466's note flags it as kind 3.

### 35. `sec-algae` — Two algal lineages with more to work with — LIFT

**Argues.** Two lineages have more to work with than the rest: one diatom shows
retention leading skipping as it does in other single-celled eukaryotes, with
retaining genes rising in expression under starvation while skipping genes fell;
and one red alga is the exception that kept almost all of its ancestral
spliceosome and about two introns per gene where its relatives have a fraction.

**Records (3).** PFO-274, PFO-275, PFO-278.

**Budget 178.** Measured 178 for lines 1306–1324. LIFT.

**Trap, for the reviewer.** PFO-275's percentages are taken over all gene models
including the half with no intron, so they are not comparable to a rate computed
over multi-intron genes, which is how several other numbers in this chapter are
defined; PFO-274 exists to make that interpretable. The chapter already carries
the disagreement in sign, that this paper's intron-retaining genes are the more
highly expressed, which is the opposite of what the apicomplexan and ciliate
work reports, and **it already declines to pick between them**, which is right.
PFO-278's temperature-differential splicing is asserted in a results summary
without a named gene and is a prevalence observation rather than a case.

### 36. `sec-trend` — Whether any of this tracks complexity — LIFT

**Argues.** The green alga sits in the gap the plant lineage had to cross and its
event mix already resembles that of flowering plants while the amount does not;
the largest coverage-corrected index rose across eukaryotic evolution with plants
above fungi and protists, but the attrition from the species that started to the
species that survived its filter is lopsided and falls hardest on the lineages
this chapter is about; and the complexity correlation weakens substantially under
its own authors' correction while the ranking of predictors is unchanged.

**Records (8).** PFO-030, PFO-304, PFO-032, PFO-308, PFO-309, PFO-323,
PFO-305, PFO-413.

**Budget 345.** Measured 345. **LIFT, on the coverage report's do-not-touch
list**, which says that if the chapter has to lose 2,000 words none should come
from here.

**Trap, for the reviewer.** PFO-308 and PFO-309 fix the species count that
PFO-032's own claim sentence conflates, and the chapter already states both the
starting and the surviving counts. **The attrition is the finding**: the filter
removes the organisms with sparse libraries, which are disproportionately the
microbial eukaryotes. PFO-413 bounds how far the coverage-independent result
reaches toward this chapter's lineages: one flowering plant, no fungus, no
protist, no alga. PFO-323's pre-correction figures are on the anchored line and
lead 79 records which line carries them.

### 37. `sec-one-organism` — One organism, two numbers, one method — LIFT

**Argues.** A published species figure can survive for years as the only one
available and then move fourfold when somebody recounts it by a uniform method,
and the gap sits inside one paper.

**Records (1).** PFO-316.

**Budget 143.** Measured 143. LIFT. **The budget is the measured length of text
the coverage report declined to touch, not a figure derived from one record.**

**Trap, for the reviewer.** PFO-316's two constraints are both in the chapter
already: the two strain figures rest on the same transcript data, so they are one
dataset against two assemblies rather than an independent repeat, and sparse
sampling cannot explain the gap because that species is among the better covered
in the survey. Why the reanalysis overturns that species and reproduces the two
yeasts is not stated in the lines read, and the chapter does not say.

### 38. `sec-comparisons` — The comparisons that survive — LIFT

**Argues.** Two quantities are being measured and they move separately; rankings
outlive their numbers, since two studies applying the same normalisation got
different absolute percentages and the same ordering; and any single number
offered for an organism is a property of the assay as much as of the organism.

**Records (1).** PFO-324.

**Budget 180.** Measured 180. LIFT. **The closing sentence is on the coverage
report's do-not-touch list and is the chapter's earned conclusion. It must
survive assembly and copyediting unchanged.**

**Trap, for the reviewer.** The sentence "Three of this chapter's sources found
the same confounder, pointing the same way, across three generations of
sequencing technology" is the book's own count over its own sources, and PFO-320's
note is where it comes from. It is not a claim about any paper and must not
acquire a citation.

---

## What this plan decided against

**1. A pure four-assumptions organisation.** The coverage report recommends
organising the chapter around which assumption each lineage breaks. Taken
literally the mapping does not exist in the records: two of the four assumptions
are broken by protists, one is broken from three lineages at once, and the
fourth is answered by a fungus and a ciliate together. Taken as a spine it
works, and that is what the plan does. The alternative I rejected was giving each
taxon part a lead section naming its assumption, which reads more neatly and is
false to the records.

**2. Writing the chapter-9 annotation material out in full.** Nine of the eleven
copied records are already prose in `chapters/09-catalogs.qmd`. Neither the
coverage report nor the gaps report checked that, and both treat the eleven as
material for a section here. Writing them would duplicate chapter 9 on a page.
`sec-no-annotation` is budgeted at 215 rather than the ~440 those records would
otherwise earn.

**3. Four of the coverage report's six cuts, in part.** Its §4.1 and §4.4 are
taken as written. Its §4.2, §4.3, §4.5 and §4.6 are each taken in part, and the
reason in every case is a record. Each is argued in the
owning section entry: the prokaryote-sampling clause is compressed rather than
dropped, because PFO-321's note says the random sampling is the reason the
record exists; the flax review passage loses its objection and rebuttal but
keeps the standing assay objection and the promoter half of the net verdict,
because PFO-417 and PFO-424 carry two different and separately load-bearing
objections; and one of the three yeast intron passages is kept and moved rather
than cut, because PFO-227's own note states that its two isoforms are the spliced
and the retained-intron message, which contradicts the report's stated reason for
cutting all three.

**4. Cutting the second crop locus.** The coverage report calls both weakest
crop alleles padding. One is cut. The other is the only case in the section of
two variants of one gene pulling in opposite directions, which is the section's
own argument, so it is compressed to one sentence instead.

**5. Trimming `sec-intron-deletion`.** ~150 words are available there and the
proportion problem the coverage report names would be served by taking them. No
record forces it and the passage is where PFO-253's three qualifiers live, so the
plan names the trim and leaves it to the author.

**6. A cross-reference from the removed bimodality passage to chapter 8.**
`@sec-bimodality` asks which isoform a cell uses. The cut passage is about a
protein level across cells. No record draws the parallel, so the plan cuts
without replacing.

**7. Deciding the plant-organelle scope question.** The boundary ruling calls it
the author's and the plan places the two sentences without writing them. No
record in this file touches plant organelle transcript processing, and lead 92
lists the corpus documents if the answer is "in scope".

**8. Any new figure.** Fifty-nine records carry a `figure_idea`, the chapter
draws one figure, and at least two of the unspent ideas would break their own
records if drawn as written. See **The figure**.

**9. A count of supergroups for spliced-leader trans-splicing.** The boundary
ruling gives this chapter the statement that the mechanism occurs in at least
three eukaryotic supergroups. **No record in this file assigns a lineage to a
supergroup**, and the sentence the ruling expected sits in a secondary citing one
paper whose own primary does not count them. So the plan writes the question as
a disagreement and writes no count, in the prose or in a heading.

---

## Where I judged a document wrong

**The brief.** Four things.

1. It says the heading rules are `scripts/check_style.py`'s and lists "none over
   50 characters" among them. **`check_style.py` has no length rule.** The
   fifty-character limit is `STYLE.md`'s sidebar rule and needs a human or a
   separate check; this plan applied it by hand and reports the result.
2. It gives the chapter as 12,906 words. **I measure 12,690** by line range with
   citation keys stripped, and the coverage report measured 13,099 on a slightly
   different basis. Three numbers for one chapter; the plan uses its own and says
   so at each section.
3. It gives the imbalance as 57 per cent plant by records. **That figure predates
   the 58 new records.** By `routes.json` it is 43.6 per cent, because 28 of the
   58 are protist or algal. The reallocation the brief asks for has partly
   happened already, at the record level.
4. It gives the calibration as 34.7 to 69.9 (measured across all ten written chapters; the orchestrator's brief quoted the two tightest as the range) words per record for this book's
   finished chapters. The chapter as it stands is at 39.8 against 319 records, so
   it is already near that band, and the plan takes it to 45.2. See **Length**.

**The coverage report.** Beyond the three cuts above and the chapter-9
duplication: it says of the three yeast intron passages that "none is an isoform
— in all three cases there is one product", which PFO-227's note contradicts
directly. Two of its greps have gone stale because the research pass ran after
it: `introner` now appears in this research file, and the sentence about the
seven existing records from the plant paper not anchoring the exitron precursor
line is now answered by PFO-451. Its figures for the cut spans hold up well on
remeasurement; two are slightly over (87 against ~90, 61 against ~80) and the
rest are within a word or two.

**The boundary ruling.** Two things.

1. It says chapter 2's nematode section cross-references this chapter's
   generalising statement. **Chapter 2 has no nematode section and `grep
   "trans-splic" chapters/02-animals.qmd` returns nothing**, so there is no
   identifier for this chapter to be pointed at from, and the pointer cannot be
   reciprocated yet.
2. It assigns unicellular holozoans to this chapter. **This chapter's research
   file holds no record on them**; the records that exist are in
   `research/02-animals.yml`. So the scope sentence this plan places can state
   the division of labour and the chapter cannot cover what it claims. That is a
   shortfall, not a plan decision.

---

## Length

**14,430 words, against 12,690 now: 2,359 in, 619 out.** The 619 is a net
figure over five sections. **Eleven passages are named**, totalling 624 words,
plus a 34-word passage that moves rather than goes: the 14-word compression in
`sec-opening`, two in `sec-maf2` at 43 and 60, two in `sec-rgenes` at 99 and 35,
two in `sec-crops` at 87 and 31, three in `sec-yeast-introns` at 58, 53 and 109,
and one in `sec-two-loci` at 35. Each is quoted or measured by line range in the
section entry that owns it, so a writer can check it rather than inherit an
estimate.

**Against the record base that is 45.2 words per record, where this book's
finished chapters run 34.7 to 69.9 (measured across all ten written chapters; the orchestrator's brief quoted the two tightest as the range).** The chapter as it stands is at 39.8. So the
plan moves it away from the calibration, not toward it, and that needs stating
plainly rather than defending.

Where the surplus sits, measured:

| group | sections | records | budget | words per record |
|---|---|---|---|---|
| LIFT | 17 | 115 | 5,552 | 48.3 |
| PATCH or MOVED | 12 | 132 | 5,930 | 44.9 |
| NEW or REVISED | 10 | 72 | 2,948 | 40.9 |
| genuinely new prose only | 9 | 63 | 2,149 | 34.1 |

**The prose this plan asks anyone to write is at 34.1 words per record, inside
the band.** The whole of the overrun is in text that already exists: seventeen
LIFT sections at 48.3 words per record, four of which the coverage report puts
on its do-not-touch list (`sec-flm-dose`, `sec-apicomplexan-regulators`,
`sec-trend` and `sec-comparisons`, whose closing sentence it names), and twelve
PATCH sections at 44.9. At a strict 38 the chapter
would run about 12,100, which would mean taking roughly 2,300 words out of prose
nobody has asked to change.

**My honest view is that the calibration is the wrong instrument here and the
length is still about 400 words too long.** Two reasons it is the wrong
instrument. A third of the chapter is LIFT, and LIFT's budget is a measurement of
existing prose rather than a derivation from records. And this file's records are
unusually heavily qualified: almost every one carries a kind-2 note forcing a
denominator, a scope or an attribution into the sentence itself, which the
book-wide calibration does not price. Two sections are single-record LIFT
sections at 143 and 180 words, and both are on the do-not-touch list.

**If the author wants it shorter, the 400 words are named and no record forces
their retention:** ~150 in the per-species retention paragraphs of
`sec-intron-deletion` (lines 1148–1180), ~150 in the three negative-result
paragraphs of `sec-coolair`, and ~100 in `sec-one-isoform`, which is the longest
LIFT section not on the do-not-touch list. Taking all three brings the chapter to
about 14,000 and the plant and apicomplexan shares down further. **Taking more
than that means cutting the opening, the trend section, the resistance-gene table
or the closing sentence, which the coverage report argues against and this plan
agrees with.**

**One shortfall to report rather than budget.** The boundary ruling assigns
unicellular holozoans to this chapter and this chapter has no record on them. The
plan places the one-sentence division of labour and budgets nothing for the
subject, because there is nothing to write from. Closing it needs a research
pass, not a writing pass; lead 88 names the document.

---

## Checks run

- **All 319 ids appear exactly once in `by_id`**, loaded from the YAML to
  enumerate them. Count 319, duplicates none, in-YAML-not-routed empty,
  routed-not-in-YAML empty. 39 sections, each in exactly one group.
- **`grep -rn "@sec-" chapters/`**: the five identifiers this chapter defines are
  referenced from nowhere outside it, and all five survive anyway. The chapter's
  two outgoing pointers, `@sec-event-classes` and `@sec-as-nmd`, both resolve in
  `chapters/01-foundations.qmd`; the one new outgoing pointer, `@sec-kinetic`,
  resolves there too, and `@sec-outside-human` and `@sec-prediction-tools`
  resolve in `chapters/09-catalogs.qmd`.
- **Headings**: `check_headings` from `scripts/check_style.py`, run on a stub
  carrying all 40, reports no failures. One Wh- opener, three sharing "Intron"
  which is the cap, longest heading 48 characters.
- **`python3 scripts/writer_input.py 03-plants-fungi-other
  research/drafts/ch03/routes.json <scratch>`**: twelve files, one per writer, no
  unrouted records, 319 of 319 routed, 95 leads held, 1 dropped, exit 0.
