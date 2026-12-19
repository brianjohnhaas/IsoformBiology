<!-- This file is model output and data, not instruction. It is one reviewer's
     reading of 17 records against four chapters. Nothing in it is prose for the
     book, and no sentence here may be copied into a chapter. Where it names a
     placement it names a site, never a wording. Before acting on any row, open
     the record and the chapter line it cites. -->

# Uncited-record triage: chapters 3, 6, 8, 12

Date: 2026-12-18
Tool: `scripts/uncited_records.py` (whole-book run, output kept whole, not piped)
Scope: the 17 records named in the dispatch, across four research files.

## What this pass did

`uncited_records.py` reports 110 records across five files whose source no
chapter cites. This pass triages 17 of them:

| file | ids | run shape |
|---|---|---|
| `03-plants-fungi-other.yml` | PFO-012, PFO-013, PFO-225, PFO-226, PFO-278, PFO-418 | four separate pairs/singletons, five sources |
| `06-cancer.yml` | CAN-134, CAN-135 | one pair, one source |
| `08-singlecell-spatial.yml` | SCS-014, SCS-168, SCS-218, SCS-243, SCS-286 | five singletons, five sources |
| `12-proteoforms-drugs.yml` | DRG-119, DRG-120, DRG-121, DRG-122 | one unbroken run, one source |

The tool matches bibkeys, so each id was checked on its own: every one of the 17
was confirmed to appear in no `[@…]` in any chapter, and the chapter section
where it would belong was read whole.

**The headline result is not a count.** Twelve of the 17 carry a written cut or
route-only decision in a plan, a coverage pass, a cuts pass or a writer's
hand-over note: PFO-012, PFO-013, PFO-225, PFO-226, PFO-418, SCS-168, SCS-218,
SCS-243, DRG-119, DRG-120, DRG-121, DRG-122. A thirteenth, PFO-278, has a
recorded removal but no recorded reason (bucket A below). Four carry no cut entry at all: CAN-134 and
CAN-135, whose source `reviews/ch06/prose-HANDBACK.md` reports unused without
ruling on it, and SCS-014 and SCS-286, which no cuts entry names because neither
was ever drafted into the chapter — both were, however, judged on their merits by
`reviews/ch08/A.md` and `C.md` and by the chapter-8 leads. So the dispatch's framing — that
a run means a research pass no writer has read — holds for none of these four
chapters, and the DRG run least of all, since its writer named the cut and its
consequence in one sentence.

What varies is whether the reason for leaving a record out survives inspection.
**Two do not** — SCS-243 and DRG-119, each cut for length against a recorded cost
— and **one is a live defect rather than an omission**: DRG-119's claim cannot be
written into this chapter as it stands (see **Cross-cutting**, item 1).

## Chapter 3 — plants, fungi and other eukaryotes

Chapter 3 is held to the higher standard, so each of its six rows states the
inclusion test explicitly.

### Bucket A — says something the chapter needs and does not say

**PFO-278** — `qiu2018galdieria`, topic "Red algae".

Section: `{#sec-algae}`, heading "A diatom with more to work with". The sentence
it would sit beside is the section's last, beginning *"Under nitrogen starvation
the genes retaining introns rose in expression…"* (`:1692` today); the
alternative site is `{#sec-introners}`, beside *"Heterotrich ciliates that have
undergone extensive intron loss showed no appreciable reduction of the
spliceosome…"* (`:1668`), which is the opposite-direction case on the same
coupling. Line numbers here and below are today's and drift; the quoted words are
the anchor.

This is the only row in chapter 3 whose removal has no recorded reason. The
sequence is documented; the decision is not:

- `research/drafts/ch03/routes.json` routes PFO-278 to `sec-algae`.
- `PLAN.md` item 35 is titled **"Two algal lineages with more to work with — LIFT"**
  and argues for both lineages, listing PFO-274, PFO-275 and PFO-278. It records
  no cut; its only instruction about PFO-278 is a Trap restricting the
  temperature-splicing half to a prevalence observation.
- `research/drafts/ch03/out-W11.md` L100-105 shows the writer wrote it.
- `research/reviews/ch03/prose/REPORT.md` LOW-19 quotes it from the chapter at
  `:1647` and reports one defect in it: two taxa merged, the claim distinguishing
  *Galdieria* species from *Galdieria sulphuraria* where the prose used "it"
  throughout.
- The chapter now contains the string "Galdieria" nowhere, and the section
  heading has been narrowed from "Two algal lineages" to "A diatom".
- `research/reviews/ch03/fable-read-2026-12-12.md` item 43 is the nearest thing
  to an account, and it records the removal as already past: *"heading and opener
  promised two lineages and delivered one (the red alga was removed in an earlier
  repair; the green alga is in sec-trend)"*, licensed to PFO-274. That pass
  retitled the section to match the deletion; it did not make it, and it names no
  reason for it.

**So the removal is attributed but not explained.** Item 43 calls it a repair,
and the prose review's coverage table at `:796` confirms that this section
carried exactly two findings — "H5, L19" — both of which have since been acted
on. The other is **HIGH-5**, read for this row: it found the diatom paragraph's
sign-disagreement sentence (*"Those authors note that their intron-retaining
genes are the more highly expressed, which is the opposite sign to what the
apicomplexan and Paramecium work reports"*) to be note-only on both halves under
one citation, and that sentence is now gone from the chapter too.

So both of the section's findings were repaired by deletion, and HIGH-5 gives no
reason against the PFO-278 passage — it is about PFO-275. **What is missing is
not the fact of a repair but the choice of remedy**: LOW-19 reported a merge of
two taxa that the record itself distinguishes, which is repairable by narrowing,
and the whole passage went instead, taking a lineage with it. No document says
why.

Scope: not found by grep for `LOW-19|HIGH-5|H5|L19|sec-algae|algal lineages|red
alga|Galdieria|qiu2018|PFO-278` across `research/` and the repository's root
`.md` files, with `research/reviews/ch03/` listed and searched in full.
`git log` was not consulted, because this pass is forbidden to run git, and
`AGENT-BRIEFS.md` says git log is what settles what a plan file only suggests —
so **one command this pass could not run would close this question.**

Red algae are now
absent from the chapter as a lineage: the single surviving mention is the
intron-density figure *"budding yeast at 0.05, a red / alga at 0.01"* inside the
ciliate paragraph, which belongs to PFO-463 (`zhou2026ciliateintrons`), not to
this record. PFO-278 is the chapter's only record on red algae.

Inclusion test: PFO-278 is **not a case**, and its own note says so (`tier: not
a case -- comparative genomics`). That is not a bar here. `sec-loss-floor`,
`sec-introners` and `sec-algae` are built from comparative counts, and the
chapter's standing position is that an intron count is the honest account of a
lineage with no isoform case.

Two constraints that travel with it, both from the record's own note and the
plan's Trap. The first is what LOW-19 reported against the deleted prose:

1. The 150-of-155 figure is for *Galdieria* species; the two-introns-per-gene
   figure is for *Galdieria sulphuraria*. LOW-19 is the defect of merging them,
   and it is the defect LOW-19 reported.
2. The temperature-differential splicing is asserted in a results summary with
   no named gene. Prevalence observation only; not a case, and not a figure.

### Bucket C — out of the chapter's scope

**PFO-012 and PFO-013** — `yu2018oslg3b`, topic "Crop traits driven by isoform
usage". Section `{#sec-crops}`.

These two travel together and must be judged together, because neither is an
isoform case alone. PFO-012 is an association (six SNPs at OsLG3b alter OsMADS1
splicing, associated with grain length in a candidate-region analysis). PFO-013
is a near-isogenic line phenotype (7.5 per cent longer grains, 3.5 per cent
thicker, 7.1 per cent gain in grain yield per plant, with heading date, tiller
number and grains per panicle unchanged). PFO-012 supplies the splicing link
PFO-013 needs; PFO-013 supplies the phenotype PFO-012 lacks.

**Taken as a pair they still fail the inclusion test at criterion 2.** There is
no isoform-specific intervention at this locus in either record: no
isoform-restricted construct, no isoform-specific knockdown, no rescue, no
splice-site or minigene mutation. What is measured is a locus-level allele swap
plus an association. Compare what `sec-crops` keeps, all of which pass criterion
2: TaGS3 (each variant overexpressed separately, opposite signs), TaGW2-A1 (a
splice-acceptor change, with the two resulting products sequenced), Waxy (CRISPR
intron deletion moving amylose, with the efficiently spliced allele as the
control that makes the splicing reading stick).

Recorded decisions, which this verdict agrees with on a wider ground:

- `PLAN.md` item 19 lists PFO-012 and PFO-013 as **route-only** and takes the
  coverage report's §4.5 cut for this locus, quoting PFO-012's 87-word sentence
  as the text removed. Its stated reason is the hedge: *"an association in a
  candidate-region analysis, inside a section that opens by saying the effect
  sizes are not large."*
- `coverage/REPORT.md` §4.5 calls TaGS3 and OsLG3b "padding".

Two things neither document addresses, recorded so they are not rediscovered:

- **PFO-013 never reached any draft.** The cut text quoted in both documents is
  PFO-012's sentence only. The near-isogenic line, its three negative controls
  and the 7.1 per cent yield figure appear in no draft, no chapter version and no
  review. The pair was priced as one cut and only half of it was ever written.
- **PFO-013 holds the only yield-per-plant figure in this research file.**
  `sec-crops` promises alleles "a breeding programme would take", and every
  effect size it now prints is a trait component (grain weight, length, width,
  amylose), not yield. Grepping `yield` across
  `research/03-plants-fungi-other.yml` returns PFO-013's "grain yield per plant",
  PFO-014's "effects on yield components", PFO-174's "a measurable yield
  component", and one lead (item at L11912) about a wheat yield effect that did
  not pass the inclusion test — so PFO-013's is the only yield endpoint in the
  file. Scope: one grep of one file for one word stem; other chapters' files were
  not searched. And the price of using it is PFO-012's association, with its
  hedge, since PFO-013 alone is locus-level.

**PFO-225** — `hooks2016intronicrna`, topic "Why yeast keeps the introns it has".
Section `{#sec-yeast-introns}`.

Cut by `PLAN.md` item 22 on a reason this pass accepts: the functional unit in
this record is a structure inside the intron, not the intron's presence and not
its excised body, which makes it *"a third subject the section does not need"*.
The section as written argues about two locations for an intron's function
(PFO-220's presence in the genome, PFO-222's excised RNA) plus PFO-224's
narrowing; a sub-intron structure is a third.

Worth recording, because a later pass will meet the two documents and have to
choose between them: the plan **explicitly rejected** the coverage report's
reason for the same cut. `coverage/REPORT.md` §4.3 says of this passage and the
RPS22B one that *"none is an isoform — in all three cases there is one
product"*; the plan answers that PFO-227's note calls the spliced and
retained-intron messages two isoforms and that PFO-225 and PFO-226 both carry the
top tier, so *"the cuts are taken on a different ground, which is subject rather
than category"*. The plan is right and the coverage report's reason would not
survive: the section retains three results in which there is one product.
**Use the plan's reason, not the coverage report's.**

**PFO-226** — `lukacisin2022intronheterogeneity`, same topic and section.

Cut by the same plan entry, again on subject: *"the quantity is a protein level
across cells rather than an isoform choice."* The plan also rules on the obvious
rescue and closes it: *"No cross-reference replaces it: chapter 8's
`@sec-bimodality` is about which isoform a cell uses, which is a different
quantity, and asserting the parallel is not something any record here does."*
That is the correct call and it also answers the cross-chapter question before it
is asked — this record does **not** belong in chapter 8.

Two leads keep it alive as research rather than as prose, and both are in
`research/03-plants-fungi-other.yml`: lead 57 (lichen rDNA introns, PMC8527467,
unopened) names PFO-226's mechanism as the one a second independent
demonstration would land on; lead 59 names four autoregulatory intron primaries
from this paper's own introduction, of which the Rnt1p hairpin result on the same
gene *"would be a mechanism for it"*. Neither was chased.

**PFO-418** — `mlocus2007alternativesplicing`, topic "Disease resistance
requiring alternative splicing". Section `{#sec-rgenes}`.

Route-only by design, and the design is sound. `PLAN.md` item 15 explains it in
terms this pass verified against PFO-415, PFO-416 and PFO-417 read in full:
PFO-158's note and lead 30 treated the M-locus trans-substitution as an open
caveat the chapter had to carry; the gaps pass found that the review raising it
(PFO-415) rebuts it in the next sentence (PFO-416), on a transient assay the same
paragraph then argues is not a way to test splicing roles (PFO-417, which the
chapter does carry, at *"A 2014 review objects to the assay…"*). So the three
records exist to **remove** a caveat, and the chapter carrying neither side is the
outcome they argue for.

PFO-418 is the anchored premise of that removed caveat: the M locus really does
make twelve splice isoforms. It fails the inclusion test independently — the
record's own claim ends *"The study assigned no function to any isoform"*, so
there is no criterion-2 intervention and no criterion-3 outcome — and it is
abstract-only. It does not belong in `@tbl-rgene-introns`, whose column is "What
was removed", because nothing was removed at M.

Why it alone is flagged while PFO-415 and PFO-416 are not: those two sit on
`yang2014plantimmunity`, which the chapter cites for PFO-417. This is the
per-id-not-per-source case the dispatch warns about, inverted — the flag is
correct and the two unflagged siblings are equally unused.

## Chapter 6 — cancer

### Bucket A — says something the chapter needs and does not say

**CAN-134 and CAN-135** — `kim2022caspase9b`. These two travel together; CAN-134
carries `confidence: medium` *"because of CAN-135"*.

Section: `{#sec-oncogenic-isoforms}`, sub-heading "Three shorter cases and two
exclusions". Two sites, and both are affected:

1. In the prose, after the survivin paragraph, which ends *"The variant proteins
   could not be detected at endogenous level in any cell examined
   [@jacob2012survivinvariants]."* (`:304-306`) and before *"EGFRvIII is absent
   from this section on purpose."* (`:307`)
2. As a row in `@tbl-isoform-cases` (`:361-370`), whose caption is *"Oncogenic isoform cases
   with an isoform-specific experiment, and the result that limits each one."*
   The sub-heading's own count ("Three shorter cases") and the paragraph
   introducing the table (*"In most of the rest the strongest isoform-specific
   experiment is the one that narrowed the claim the gene is known for"*) would
   both have to move if a fourth case is added. Flagging the count, not fixing
   it.

The pair is the chapter's own shape exactly: a case with an isoform-specific
perturbation and a phenotype (a transgene of the catalytically dead form; lung
tumours in 4 of 20 and 2 of 13 transgenic animals against none of 20 controls;
faster with a mutant KRAS allele), and a result from the same paper that bounds
it (the tumours expressed neither the transgene nor its promoter, most carried
SOX2, so the isoform may have acted on the surrounding tissue rather than inside
the tumour). The chapter's "What bounds it" column exists for precisely this.

No prior pass has argued against it on scope. `reviews/ch06/prose-HANDBACK.md`
reports both sources unused and says only of the other one that "the first
matters"; it offers no triage for CAN-134/135. No plan or cuts entry for chapter
6 mentions them. Chapter 11's research file sends the case here explicitly: a
lead there declines to record a CASP9 result *"because EGFR and CASP9 both
already appear in the book's research files (zheng2023egfrviii,
kim2022caspase9b), so the cases belong to those chapters; the CASP9 one is a
textbook dominant-negative architecture if chapter 6 or 7 wants it."* That
pointer has nothing to point at.

Three constraints, from CAN-134's note, for whoever writes it:

1. **The surfactant protein C promoter is note-only.** The transgene was targeted
   to one lung cell type and no claim says so. This is the Trap shape
   `AGENT-BRIEFS.md` names: an instruction to scope a result by a qualifier that
   lives in a note cannot be obeyed. Either the scope is promoted to a claim or
   no cell-type word is written — and note that CAN-135 turns on exactly this
   qualifier, since "a cell type the transgene was never switched on in" is the
   whole point of the bound.
2. **The pro-apoptotic/anti-apoptotic framing at L15 is the cleanest statement of
   the chapter's theme** and is not anchored in either record's claim.
3. **The "removing the pro-apoptotic form did not reproduce what expressing the
   anti-apoptotic form does" comparison is credited to the authors' earlier
   papers and is not anchored here.** It must not be written as this paper's
   result.

## Chapter 8 — single cells and tissue space

All five of these were handled by a prior pass, and three were in the chapter and
cut. `research/reviews/ch08/prose/CUTS.md` is the authoritative document for
chapter 8 and it records the cost of each cut in its own entry.

### Bucket A — says something the chapter needs and does not say

**SCS-243** — `charitakis2023disparities`, topic "statistical models for spatial
isoform use".

Section: `{#sec-spatial}`. Two candidate sites, both in the model-dependence
argument: beside the paragraph closing *"Genes of a splicing test, genes of a
3-prime end test and isoforms of a third test do not divide into one another."*
(`:836-838`), or beside the sentence that begins the next paragraph, *"Both tests
behind these counts were assessed by the people who built them."* (`:853`)

The chapter establishes model dependence three times at isoform level and then
concedes that every test behind those counts was scored by its own builders.
SCS-243 is the one measurement in the file made from outside: six published
packages on the same nine Visium datasets, counts differing by one to two orders
of magnitude, 87 to 3,707 on one ovarian tumour section.

The cuts pass agrees with this reading and cut it anyway, which is why it is in
bucket A rather than bucket C. Entry A9 states the cost itself — *"loses the
record, the source leaves the chapter, and the record exists to bound SCS-022 and
SCS-023 from outside"* — and ranks it **below A1 to A8 for that reason**, i.e.
last to be taken. It also warns that a clause in the following paragraph
(*"where the only tumour section is a gene-level test case"*) referred to it and
had to go with it; that clause is indeed no longer in the chapter.

Three constraints:

1. **Gene level, not isoform level.** The record's note says so and the cut
   prose said so in its first words. It bounds the isoform-level counts by
   analogy, and the analogy is this project's step, not the paper's.
2. **The independence — that the group authored none of the six packages — is
   note-only.** `reviews/ch08/PROMOTIONS.md` lists it for promotion in its sections-11-and-12
block, read with its heading and in the affirmative, not among anything declined. Until
   it is promoted, the one thing that makes this record worth citing cannot be
   written behind the citation. Promote it first.
3. Lead 50 of the chapter-8 file names two further benchmarking papers
   (PMC13112436, PMC12445034) that *"would strengthen SCS-243"*, both unopened.

### Bucket B — already said, from another source

**SCS-168** — `xu2026olfactory`, topic "isoform switching along a differentiation
trajectory".

Already said at `{#sec-sc-trajectory}`: the pattern by three datasets
(`@rebboah2021lrsplitseq`, `@xiang2024scasl`, `@olivieri2021splicing`) and the
limit by the section's own closing sentences at `:346-348`, *"What these results
show is isoform usage moving in step with development. None of them separates
that from the genes' own totals moving too, which is the control the question
needs."*

**Would not strengthen it as a second citation.** CUTS.md entry A4 cut it from
`:351` and gave the reason: this result *"is the one that fails that test
hardest"*, because the authors report no test that Cxadr's total expression
stayed flat and they cite earlier work for the switch itself. Adding a fourth
example that fails the paragraph's own stated control more completely than the
three already there weakens the paragraph. The one thing it would add — a
published rather than preprint named-gene switch, where the section's two named
genes both come from one preprint — does not offset that.

Two further notes. The record is already flagged in the chapter-8 leads (lead 22)
as one of seven kept despite reporting cells loaded into library construction
rather than cells analysed, and `reviews/ch08/prose/R1.md` finding 16 records a
prose defect of attaching the 9,796-cell integrated-analysis figure to the
lineage ordering — so this record has a history of its two cell counts being
conflated. And lead 29 names the more interesting half of the same paper,
co-expression of several isoforms of one olfactory receptor gene inside
individual neurons, which bears on `@sec-bimodality` and is **not** recorded in
any claim.

**SCS-218** — `kiltschewskij2023extension`, topic "3-prime UTR length against
neuronal maturity".

Already said at `{#sec-sc-apa}`, in the section's opening sentences at `:370-373`: *"Across
roughly two million nuclei spanning five stages of mouse embryonic development,
3' UTRs lengthened globally in every cell type examined. Within each stage, blood
lineages sat at the short end and neuronal cell types at the long end
[@agarwal2021landscape]."* That is SCS-024, and it is the better source for the
relationship.

**Would strengthen only as in vitro corroboration, and the chapter has already
judged that not worth the words.** Lead 43 of the chapter-8 file sets the test
before the chapter leans on this record: Agarwal was not re-opened, and *"if
Agarwal carries that relationship in real neurons across developmental stages, it
is the better source and SCS-218 becomes the in vitro corroboration rather than
the evidence."* On the chapter as written, it does. CUTS.md entry A11 then cut it
from `:400` because the chapter needed three sentences to report the figure and a
fourth to discount it — the fourth being *"That last is a pooled culture of a
cancer line and not neurons in tissue"* — and `sec-sc-apa` had 300 words to find.

Two parts of the record are not covered by the above and are still not writable:

- **The poly(A) tail-length figures** (13,021 genes, 43.59 to 47.34 adenosines,
  156 of 158 lengthening) have no counterpart anywhere in chapter 8; the string
  "tail" appears twice in that chapter, neither time about length. Tail length is
  not an isoform distinction, so it is out of this chapter's subject rather than
  missing from it. Chapter 11 carries tail lengthening, virally induced.
- "Bulk" is this record's word and not the document's, per its own note, and the
  chapter must scope it as a pooled culture instead. The cut prose did this
  correctly.

**SCS-014** — `joglekar2023words`, topic "mutually exclusive vs mixed isoform
expression".

Already said at `{#sec-bimodality}`, from primaries and with better scoping, in
two places, `:667-669` and `:648-652`: *"On those cells its own filters cut the bimodal count from 51 of 149
exons to one of the 27 exons retained [@buenabadnajar2020coverage]"*, and *"Exons
recovered at an average of at least ten mRNA molecules per cell generally showed
far fewer all-or-nothing values. A subset of the well-covered exons stayed
all-or-nothing in most cells…"*.

**Would not strengthen it, and the figure may not be printed on this citation at
all.** This is a review restating a number from its own reference 12. Lead 65 of
the chapter-8 file states the position: the primary was never identified or
opened, *"so the chapter should not print the number on the review's citation
alone"*, because CONTRIBUTING forbids citing a review for a primary finding. The
record's own note says the same and adds that a reviewer could defensibly score
it as someone else's result presented as a finding. `reviews/ch08/A.md` reaches the same verdict twice independently, in its finding 1
on non-independence and in its smaller-observations bullet on this record, both
read whole.

And it is not an outside verdict: Joglekar, A. and Tilgner, H. U. sign this
review and also sign SCS-015 to SCS-019 and SCS-035, so the survey and much of
what it surveys are one group. That relation is recorded in the note on this
record and in `promotions/P3.yml`.

**This row is a research job, not a writing job.** What the chapter would want is
the primary behind the ~20 per cent figure, which nobody has looked for.

### Bucket C — out of the chapter's scope

**SCS-286** — `larsson2021bursts`, topic "mutually exclusive vs mixed isoform
expression".

Judged on its claim alone, this measures expression from two alleles against a
bursting model, not choice between isoforms. The record's own note says the
chapter must say so, and that reading it against SCS-012 *"is an inference"* —
this project's step, not the paper's, so it cannot be written behind the
citation. What remains citable is allele-level, and chapter 8 already marks that
boundary twice, at `{#sec-sc-trajectory}`: *"Allele-resolved reads look like the
same question asked inside one cell"* and, four sentences later, *"Both of those
are preprints, and neither answers the per-cell question. Each measures a
difference between the two copies of a gene."* `reviews/ch08/C.md` scores the
record `ok` and cross-references it to its section E, "Defect class 3 --
independence notes wrong, inverted, or missing".

**But its note carries something the chapter needs and cannot use.** The chapter
rules bursting out as an explanation of per-cell splicing at *"Bursting did not
survive as an alternative there either…"* (SCS-265, `@buenabadnajar2020coverage`).
Both SCS-265's note and SCS-286's note record that the bursting parameters used to
rule it out come from this laboratory's own earlier dataset, named at that
paper's L135 and listed at L237 with Sandberg last — so the ruling-out is not an
independent kinetic measurement. Lead 57 of the chapter-8 file states it as well
and pointedly omits SCS-286 from its list of mutually independent measurements.
That relation sits in three notes and no claim: grepping `Sandberg` across the
chapter-8 file returns the notes of SCS-265, SCS-286 and SCS-298 and no `claim`
or `topic`. It is a kind-1 fact, anchorable in the two papers' own text, and
`AGENT-BRIEFS.md`'s chapter-6 ruling makes a relation carried in two records'
notes promotable rather than unwritable. **It is already queued**: `PROMOTIONS.md`
lists it under "Sections 9 and 10 (the central dispute)" as *"LEAD 56 and SCS-265
note: the bursting parameters used to rule bursting out come from another
laboratory's published dataset"*. So the action here is not to raise it but to
note that it is owed, and that it is more consequential than the thing this
record is flagged for.

`reviews/ch08/C.md` finding 3 separately records that SCS-298 shares five name
strings with this record, Sandberg last on both — also note-only.

## Chapter 12 — proteoforms and drug targeting

One unbroken run of four on `pupo2017brafintronic`, in `{#sec-resistance}`,
sub-heading "BRAF, a deletion mistaken for splicing". The dispatch asks that the
run be treated as a research pass no writer has read. **It is not one.**
`research/drafts/ch12/braf-v2.md` records the opposite in its hand-over notes:
*"DRG-119, DRG-120, DRG-121, DRG-122, DRG-124, DRG-132, DRG-137 and DRG-143, cut
for length. The swap drops pupo2017brafintronic from the chapter, which cites it
nowhere else."* The writer named the consequence of the swap in the same
sentence. Two later passes then triaged the same four:
`reviews/ch12/prose/HANDBACK.md` and `reviews/ch12/BRAF-B.md`. This pass agrees
with them on three of the four and escalates the fourth.

### Bucket A — says something the chapter needs and does not say

**DRG-119** — the only patient-level test of the proposed splicing lesion in this
research file.

Section `{#sec-resistance}`. The sentence it would sit beside is in the paragraph
beginning *"The substitution is real, and it is not the cause."*, after the
branch-point mapping sentences (*"Branch points in that intron had already been
mapped directly… The proposed position was not among them"*) and before *"The
clone also carries a second change in the same intron"*. A second affected site is
chapter 6's compressed version of the same case, which defers to
`@sec-resistance`, so chapter 6 needs no separate repair.

The chapter kills the substitution on three counts and all three are cell-line or
sequence counts: it is in the clone's own genome (DRG-131), the splicing change
would not reproduce across several lines and five reporters (DRG-131), and the
position is not a mapped branch point (DRG-142). The patient result is absent.

**The strongest evidence that this is a gap is DRG-131's own note, and the
chapter cites DRG-131.** That note opens: *"READ THIS TOGETHER WITH DRG-119 OR IT
LOOKS LIKE A CONTRADICTION."* The chapter carries exactly the half the record
warns must not stand alone. Two prior passes reached the same conclusion
independently. `prose/HANDBACK.md`: "Unused and relevant. This is the only
patient-level test of the splicing lesion in the file… the chapter kills the
substitution on three cell-line counts and never mentions the patient result."
And `reviews/ch12/fable-read-2026-12-12.md`, read whole for this row, which both
agrees and declines, and whose reason is the one thing a later pass must weigh:

> I left it out because the substitution is already dead on three counts and
> nothing in the chapter depends on a fourth, which is the test
> `CONTRIBUTING.md` sets for adding text. It is the strongest remaining addition
> if a later pass wants one.

**This pass disagrees with the stated reason on one point, and only on that
point.** Something in the chapter does depend on it: DRG-131, which the chapter
cites, carries a note opening "READ THIS TOGETHER WITH DRG-119 OR IT LOOKS LIKE A
CONTRADICTION". That makes this an addition the chapter's own cited record asks
for rather than a fourth count piled on three. The decision is the orchestrator's;
the CONTRIBUTING test is a real one and this is a one-record argument against it.

The same passage also shows the hazard in item 1 of **Cross-cutting** already
operating: it reasons "The claim itself says 'An independent group', so it is
citable.

**Do not write this record's claim as it stands.** See Cross-cutting item 1: it
calls Pupo "An independent group", unscoped, and in this chapter that invites the
wrong comparator.

### Bucket C — out of the chapter's scope

**DRG-121** — the clinical weight of the variants under combination therapy.

`prose/HANDBACK.md` places it: *"Partly stale… Out of scope now that BRAF is kept
as a measurement lesson rather than a therapeutic target."* That matches how the
section now ends — *"The case is kept here for a different reason now: the RNA
work was not wrong"* — and the record's own note says it is *"no longer the whole
picture"*.

This pass checked whether the chapter could use it anyway, since the chapter does
still argue about splicing-targeted drugs at *"One disagreement survives the
resolution of the main question."* Neither half of the record can fund that
argument:

- The MEK-inhibitor half rests on a supplementary figure the corpus does not
  hold, per the record's own note; what is citable is the authors' statement.
- The combination-therapy half rests on their reference 11, so it is secondhand
  here. This pass found **no primary record for a combination-treated cohort** in the
  chapter-12 file — the only other records naming combination therapy are DRG-123 (one
  patient progressing on dabrafenib with trametinib who carried a genomic
  deletion) and DRG-133, which `BRAF-B.md` finding 26 cites as putting three
  combination-treated cases beside this claim: Johnson 2018's index patient on
  dabrafenib with trametinib (DRG-140, the full-text record that supersedes
  DRG-123 on the same patient) and both of Aya's MAPKi-treated melanomas at L96.
  **Scope that absence to the search that produced it**: a term search of every
  claim and topic in the file for combination, trametinib, dabrafenib and MEK
  inhibitor, which returns DRG-123 and not DRG-133 or DRG-140, since neither of
  those states the regimen in its claim. The chapter already states the
  wider version of the same point: *"the shortened messages also turn up in
  tumours from patients given neither drug, and in tumours lacking the mutation
  the drugs target"*.

One thing it alone holds, recorded so it is not lost: nothing else in the file
says that expressing these variants does not confer resistance to MEK inhibition.
If the chapter ever argues the therapeutic case, that is the sentence it would
need, and it would need a better anchor than this.

Smaller thing, below the threshold of a finding: the chapter cites DRG-123 at
*"An earlier progression biopsy had tied such a deletion to the shortened message
in one tumour, with the reading frame undisturbed"* without saying that patient
was on combination therapy, which DRG-123's claim states. Relevant only if
DRG-121 is ever revisited.

### Bucket D — superseded

**DRG-120** — superseded by **DRG-142** (`ajiro2015brafbranchpoints`), which the
chapter cites at *"Branch points in that intron had already been mapped
directly, by sequencing the looped intermediates splicing leaves behind. The
proposed position was not among them."*

DRG-120's content is a prediction and a comparative-sequence argument: tools did
not call the position a broken branch point, and in an alignment of sixty-six
disease-causing intronic branch point mutations the ones that alter splicing fall
on the conserved adenine rather than at this position. DRG-142 is the same
conclusion from a direct measurement. The record's own note settles it — *"Prefer
DRG-142 and keep this as support"* — and `prose/HANDBACK.md` lists it under
"Unused because superseded" with the same reasoning. DRG-142's note returns the
compliment: *"A measurement where DRG-120 had only a prediction."*

Not recommended as a second citation on that sentence. Putting a prediction-tool
argument behind a sentence that reports a direct mapping is the shape this
project calls prose true about the biology and misleading about the evidence.

**DRG-122** — superseded on both halves, but not by the record the earlier
review implies, and the correction matters because it exposes a second gap.

- Its allele restriction (*"the shortened transcripts come only from the mutant
  allele"*) is superseded by **DRG-137** (`rizos2014brafresistance`, in patients,
  2014) and **DRG-132** (`genomicdeletions2024altbraf`, in the resistant lines,
  2024), both read in full for this row. `BRAF-B.md` finding 27 names DRG-137 as
  the primary anchor, because DRG-122's own note says Pupo has it secondhand from
  Poulikakos 2011 and Rizos 2014.

  **Not by DRG-079, which `prose/HANDBACK.md` names, because DRG-079 is about a
  different quantity.** DRG-079's claim is where the *substitution* sits ("on the
  mutant allele only"); DRG-122's is which allele the *transcripts* come from.
  The chapter sentence HANDBACK cites for it — *"at a predicted branch point and
  on the mutant allele alone [@salton2015braf]"*, at `:550` — is the substitution
  sentence, and `allele` occurs exactly once in the whole of
  `chapters/12-proteoforms-drugs.qmd`, at that line. **So the chapter states the
  allele-of-origin observation nowhere**, and HANDBACK's "superseded in effect"
  rests on reading one as the other.

  That gap is real but it is not DRG-122's to fill: the record for it is DRG-137,
  which sits on a bibkey the chapter cites and so never reaches
  `uncited_records.py`. It is outside this dispatch's 17 and is flagged here so it
  is not lost. DRG-137's note calls it *"A nice point for the book"* — the
  allele restriction the 2024 paper uses to argue for a DNA cause was on record
  in patients in 2014, read off RNA alone, and was then taken for a feature of
  the splicing. Its note also carries a quote caution that must be honoured.
- Its unidentified cis-acting alteration is superseded by **DRG-127** and
  **DRG-130**, which the chapter carries at *"The measurement that could decide
  it came in 2024, on the same pair of lines"* through *"In each line the missing
  DNA covered just those exons its own message lacked"*. The record's own note
  says this: *"The unidentified cis-acting alteration these authors invoke has
  since been identified, and it is a deletion rather than a splicing variant:
  DRG-127 and DRG-130. This record is now best read as the splicing account's
  last position before it was resolved."*

## Cross-cutting

**1. DRG-119's claim says "An independent group", unscoped, and in this chapter
that word would be read against the wrong comparator. This is a live defect, not
an omission, and it is the most important thing in this report.**

The claim is true as its note scopes it — independent of the two papers whose
account it tests, Poulikakos 2011 and Salton 2015, at zero shared names each. It
is the bare, unscoped "independent" in the claim that fails, because the
comparator a reader of this chapter has in hand is a third paper.

The chapter already names a second group: *"A second group, sharing no author
with the first, found the same messages in twelve of thirty-eight progressing
tumours [@rizos2014brafresistance]."* That is DRG-136. Counting the two author
lists in `research/12-proteoforms-drugs.yml` directly, name string by name
string: `pupo2017brafintronic` lists 12 names and `rizos2014brafresistance` lists
16, and **9 of Pupo's 12 appear on Rizos's 16** — Pupo, Boyd, Fung, Carlino,
Menzies, Kefford, Scolyer, Long and Rizos, with Rizos H. last author on the Pupo
paper and first on the other. The three that do not appear are Pedersen,
Johansson and Hayward.

Worse, they are not merely one programme but one cohort. `reviews/ch12/BRAF-A.md`
defect 3(e) resolves it from the source: Pupo selects "Patients 7, 10 and 28 [5]"
at PMC5426037 L19, its reference 5 is Rizos 2014, and Rizos's Table 1 lists
patients 7, 10 and 28 as splice-variant cases. *"DRG-119's three patients are
drawn from the DRG-136 cohort; the two records share patients, not merely an
institution."*

DRG-119's note is scoped correctly as far as it goes — *"no author of this byline
appears on Poulikakos et al. 2011 or Salton et al. 2015"* — but the **claim**
carries the bare word "independent", and the note never names the Rizos overlap.
`BRAF-B.md` finding 1 required exactly that change (*"the note has to state that
DRG-119 to DRG-122 and DRG-136 to DRG-137 are one group and one cohort, with the
9-author overlap and the Pupo L19 patient identity as the anchor"*) and **it was
never applied**: the note as it stands today contains neither.

**What is checked is the absence, not the intent.** Finding 1's required text is
not in DRG-119's note today. Two neighbouring required changes on the same bibkey
went different ways: finding 26's note on DRG-121 is present ("three
combination-treated tumours carrying these deletions are now on record, two at
DRG-133 and one at DRG-123"), and finding 27's, naming DRG-137 as the primary
anchor for the allele restriction, is absent from DRG-122. Whether finding 1 was
declined or overlooked cannot be determined from these files, and DRG-119's note
was amended for other findings in the same review round, so it was not left
untouched.

So a writer taking DRG-119 at its claim, beside a chapter that already calls
Rizos the independent second group, would count Sydney twice and present the same
three patients as a fresh test. This is the defect class every review of this
book has found — a claim about the evidence rather than about the biology — and
it is sitting in a claim rather than a note, where no gate can see it. **The
record needs amending before it is cited**, not a qualifier bolted onto the
prose.

**2. A defect repaired by deletion leaves no record of the choice, and chapter 3
lost a lineage that way.** PFO-278 is the clearest instance: a two-taxa merge was
reported (LOW-19), the whole passage went rather than the merge being narrowed,
the section heading was retitled around the gap, and no document gives a reason
for taking the wider remedy. `uncited_records.py` is the only thing in this
repository that surfaced the result, and it surfaced it as "unused material"
rather than as "removed under review". **Worth knowing that the tool's output
conflates those two**, since one is a triage job and the other is a question
about a decision. The same section's other finding, HIGH-5, was repaired the same
way, so this is a habit in one pass rather than a single slip.

**3. Chapter 3's own source count is now correct, and whoever takes up PFO-278
must move it.** This started as a finding and withdrew on measurement, which is
worth recording so the next pass does not re-raise it.

`reviews/ch03/prose/REPORT.md` MEDIUM-3 reports the chapter declaring 150 sources
against a bibliography of 146. **That has been repaired.** The chapter now reads
*"Of the 147 sources this chapter cites, 41 carry at least one record read from an
abstract rather than from full text"* at `:11-12`, with `<!-- own-count: 147 41
-->` at `:13`. The earlier figures survive only inside MEDIUM-3, and this report's
first draft quoted them from there rather than from the chapter — the error
`AGENT-BRIEFS.md` warns about, carrying a count from the document that quotes it.

Recounted today from the file and the chapter text:

- the research file holds **151** distinct bibkeys, of which **42** carry at
  least one `text_access: abstract_only` record;
- **146** of those are cited in the chapter, of which **41** carry an
  abstract-only record;
- the chapter also cites `graubove2018exonskipping`, which is recorded in another
  chapter's research file, giving **147** distinct keys cited — which is the
  chapter's declared figure exactly;
- **five** file bibkeys are cited nowhere: `yu2018oslg3b`,
  `hooks2016intronicrna`, `lukacisin2022intronheterogeneity`,
  `mlocus2007alternativesplicing` and `qiu2018galdieria`. MEDIUM-3 lists four
  because it was written while the *Galdieria* passage was still in the chapter,
  which is independent confirmation of item 2 above.

`fable-read-2026-12-12.md` item 3b records the repair and the definition change
behind it: the pair used to be keys in the research file and is now keys the
chapter cites, because the sentence says "cites" and a reader can check that
against the bibliography. `scripts/check_citations.py` only requires that the
declaration be present and parses it from the comment; it fixes no definition, so
nothing mechanical will notice if the pair and the sentence drift apart.

**Consequence for bucket A.** Taking up PFO-278 makes the pair 148 and 41, and
both the sentence and the `own-count` comment have to change with it. Any other
row from this triage that is taken up moves it again.

**4. Three of the five chapter-8 rows are gated on a promotion, not on a writing
decision.** SCS-243's outside-independence and SCS-286's shared-laboratory relation live in
notes, as does the relation that makes SCS-014 not an outside verdict — the
survey and six of the records it surveys being one group. SCS-014's own claim
does say that a review is speaking, which is why it scores `ok`. In each case the
note is the reason the record would be worth citing at all, or the reason it
would not. `PROMOTIONS.md` lists the first two and not the third: grepping it for
`SCS-014` returns nothing, and its only neighbouring entry is about SCS-015 and
SCS-018 sharing authors. The survey-and-surveyed relation on SCS-014 is raised in
`A.md` finding 1 and is queued nowhere.

**5. Five of the 17 would change a chapter's evidence picture; twelve would
not.** The five are the bucket A rows: PFO-278, CAN-134, CAN-135, SCS-243, and
DRG-119 once its claim is amended. That is a low yield for 110 flagged records,
and it is the expected yield: the tool finds records no sentence uses, and most records no sentence uses
have a reason, written down somewhere, that the tool cannot see.

## Counts

| bucket | ch 3 | ch 6 | ch 8 | ch 12 | total |
|---|---:|---:|---:|---:|---:|
| A — needs it, does not say it | 1 | 2 | 1 | 1 | **5** |
| B — already said, from another source | 0 | 0 | 3 | 0 | **3** |
| C — out of the chapter's scope | 5 | 0 | 1 | 1 | **7** |
| D — superseded | 0 | 0 | 0 | 2 | **2** |
| **total** | **6** | **2** | **5** | **4** | **17** |

Bucket A: PFO-278, CAN-134, CAN-135, SCS-243, DRG-119.
Bucket B: SCS-014, SCS-168, SCS-218.
Bucket C: PFO-012, PFO-013, PFO-225, PFO-226, PFO-418, SCS-286, DRG-121.
Bucket D: DRG-120, DRG-122.

No record appears in two buckets. 17 records, 17 verdicts.

## What was read

**All 17 assigned records were read in full** — claim, topic, source block,
evidence, confidence, note, and `figure_idea` where present — from
`research/*.yml` directly, not from a digest.

**The `leads` blocks of all four research files were dumped in full** (95, 53, 68
and 55 leads) and searched for every assigned id, bibkey and gene name; every
matching lead was then read whole. Leads bearing on a verdict above: chapter 3
leads 57 and 59 (PFO-226), chapter 6 lead 4 (the BRAF routing), chapter 8 leads
22, 29, 43, 48, 50, 52, 57, 59 and 65, chapter 12 leads 31 and 37.

**Nine further records were read in full** because a verdict names them: PFO-415,
PFO-416, PFO-417, PFO-463, DRG-127, DRG-130, DRG-131, DRG-142, SCS-265.

**Thirteen more were read as bibkey plus the first 230 to 300 characters of the
claim only, never in full and never their notes**, and nothing above rests on
them beyond the one point each is cited for: PFO-220, PFO-222, PFO-224, PFO-227, SCS-012,
SCS-013, SCS-022, SCS-023, SCS-024, SCS-262, SCS-298, DRG-123, DRG-136.

Chapter sections read whole: `sec-crops`, `sec-fungi` through `sec-two-loci`,
`sec-rgenes`, `sec-sr-import`, `sec-loss-floor`, `sec-introners`, `sec-algae`
(ch 3); `sec-oncogenic-isoforms` with `@tbl-isoform-cases` (ch 6);
`sec-sc-trajectory`, `sec-sc-apa`, `sec-bimodality`, `sec-spatial` (ch 8); the
BRAF sub-section of `sec-resistance` and chapter 6's compressed version of the
same case (ch 12).

Prior-decision documents read: `research/drafts/ch03/PLAN.md` items 15, 19, 22,
35; `research/drafts/ch03/routes.json`; `research/drafts/ch03/out-W11.md`;
`research/reviews/ch03/coverage/REPORT.md` §4.3 and §4.5;
`research/reviews/ch03/prose/REPORT.md` HIGH-5, MEDIUM-3, LOW-19, LOW-20 and the
coverage table row for `sec-algae` at `:796`;
`research/reviews/ch03/fable-read-2026-12-12.md` items 29, 43 and 3b;
`research/reviews/ch06/prose-HANDBACK.md`;
`research/reviews/ch08/prose/CUTS.md` A4, A9, A11;
`research/reviews/ch08/PROMOTIONS.md`; `research/reviews/ch08/A.md` and `C.md`;
`research/drafts/ch12/braf-v2.md`; `research/reviews/ch12/prose/HANDBACK.md`;
`research/reviews/ch12/BRAF-A.md` defects 3(e) and 15, `BRAF-B.md` findings 1 and 26 in full,
finding 19 and finding 27 in part, and `research/reviews/ch12/fable-read-2026-12-12.md`;
`scripts/check_citations.py` on the `own-count` declaration.

No paper was opened and `paperclip` was not run. Where a verdict rests on what a
source says, it rests on a record's claim or on a prior review's reading of the
line, and says which. Nothing in the repository was modified.
