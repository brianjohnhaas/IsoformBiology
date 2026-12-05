# Chapter 9 revision plan

Supersedes `research/drafts/ch09/PLAN.md`. Routing is
`research/drafts/ch09/routes2.json`, which routes all 495 records of
`research/09-catalogs.yml` by id.

**Read this plan beside the report it rests on, not instead of it.**
`research/reviews/ch09/coverage/SYNTHESIS.md` carries two sets of corrections
admitting that its own first half overstated the four reviews fourteen times.
Where this plan cites a review it cites the primary report. Where the synthesis
and a report disagree, the report won, and the disagreements are listed in
**What this plan decided against**.

**Nothing in `coverage/R2.md` may be copied.** That file holds verbatim
quotation from papers and from a device approval, on purpose. Every `Argues`
and `Trap` line below was written from the claim records, and the finished plan
was shingled at six words against all five review files. **No six-word span of
this plan appears inside any source quotation in `R2.md`.** What remains is
overlap with the reviewers' own analytic prose, with the chapter's existing
sentences and with the records — most of it in the `Changes` paragraphs.

**So: `Argues` and `Trap` are for the writer. `Changes` is editorial rationale
and is not prose to lift.** A `Changes` paragraph says what to do and which
review asked for it; its wording is the reviewer's as often as it is this
plan's, and none of it belongs in the chapter.

---

## The chapter's argument as it now stands

A transcript catalogue is an editorial product. The same coding loci have been
published as carrying 38,157 alternative transcripts and as carrying 140,066;
one project assembled thirty million transcripts from GTEx and shipped a
reference holding a few hundred thousand; one project's own successive releases
moved from about thirteen isoforms per protein-coding gene to about five with no
new data. None of those differences is a measurement. They are inclusion rules,
and the rules are written down.

**Four consequences follow, and the fourth is new in this revision.**

**One. A count is the output of a policy**, so two catalogues' numbers are not a
disagreement about biology until each rule is stated. `sec-per-gene-counts`,
`sec-what-counts-as-noise`, `sec-admission-rules`, `sec-biotypes`,
`sec-annotation-growth` and `sec-churn` carry it; `sec-gencode-refseq`,
`sec-three-catalogues` and `sec-readthrough` are the case where the rules of two
projects, and then of three, are set beside each other on one genome.

**Two. Novel is a relation, not a property** — between a transcript and the one
reference it was scored against, and partly between a transcript and the
instrument that found it. `sec-what-novel-means` is the measurement and now
arrives before its illustrations rather than eight sections after them.

**Three. The policy is inherited downstream**, in what a variant is called, what
a quantifier returns and how a benchmark ranks, and it is inherited through
defaults nobody records. `sec-variant-annotation`, `sec-reads-astray`,
`sec-which-annotation`, `sec-surplus-models` and `sec-quant-vs-id` carry it, and
the clinical case for one transcript per gene runs through `sec-lab-practice`,
`sec-mane`, `sec-conventions`, `sec-appris` and `sec-clinical-coverage`.

**Four, and new: the policy is frozen where it is used.** Underneath every
annotation is a genome build whose next version has been postponed
indefinitely, and the joint clinical transcript set exists on the newer build
alone. A tumour panel holding premarket approval dated 21 August 2024 maps both
its DNA and its RNA reads to hg19, and splits its annotation into a copy that
cannot be updated, which is the copy its companion diagnostic calling uses, and
a copy that can be, which serves the output carrying the weaker claim. A
professional body tells accredited laboratories that completing the move may
mean carrying GRCh38 and GRCh37 together, potentially indefinitely. And across
all respondents to the one survey that asked, fewer than one in ten put any
priority on a transcript sequence never changing. `sec-which-assembly`, `sec-build-transition`,
`sec-frozen-device` and `sec-lab-practice` carry this, and it is the chapter's
own thesis met in regulated practice rather than in the literature.

**And one argument stated once, at the close.** Most of the comparisons this
chapter rests on are not independent of the things compared: a group scoring its
own product, a benchmark whose winning annotation ships inside the
benchmarkers' own software, a cohort most of whose donors sit in the reference
genome and variant panels, a recount reporting that one of the three catalogues
agrees with the other two at 99.5 per cent that was made by a group
contributing to it. The consequence is that no body of
any kind arbitrates between them, which is why the closing choice between a
reference per use and one maximally labelled set cannot be settled on the
evidence this chapter read. That claim is made once, in `sec-what-a-reference-is-for`, and is
instantiated only where a consequence follows.

**What the chapter now says about the duplication, and what it will not say.**
One side of the two-annotation arrangement describes it in a review as doing
research a service, because each annotation gives the other something to check
against. The usable finding is not that the duplication is deliberate: that
sentence states a function and not a decision, carries no citation in its own
paper, comes from three authors at one of the two institutions, and sits in a
paragraph that prices the same duplication as a cost twice over. The finding is
that **one side describes the duplication as useful while both sides have spent
twenty years building machinery to reduce it** — a reconciliation product, a
nomenclature committee paid to absorb the confusion, three successive
reconciliation projects from 2005 on, and a measured convergence. That is
`sec-gencode-refseq` plus `sec-readthrough`, and it needs nothing a source does
not state.

---

## What this revision does

In order of how much it changes.

1. **The byline auditing is cut to where a consequence follows, and the
   independence claim is stated once.** All four reviews asked for this, and it
   is the chapter's main excess: about 47 sentences and 970 words of byline,
   affiliation, reference-entry and competing-interests arithmetic across 23 of
   38 content sections, with the general claim nowhere (`prose/A.md` A11,
   `coverage/R2.md` §4.3 and §5.1, `coverage/R1.md` §3.8). Twelve dependence
   records become **route-only**: they stay in the writer's file as context and
   no sentence states them. The survivors are compressed to one clause each
   carrying the consequence. See **The dependence records, one by one**.
2. **`sec-what-novel-means` moves from section 31 to section 27**, before the
   novel-fraction census rather than after it, and gains the measurement half of
   its own argument (`prose/A.md` E and C1).
3. **Three settled findings are allowed to stand before their qualifications**:
   the curated-rules-against-convenience-heuristics comparison in `sec-appris`
   (**but see the CORRECTION below: the non-circularity licence is false and no
   writer may assert it**); what the EGASP shortfall bought, before the
   circularity of the exercise; and the convergence beside the disagreement
   (`coverage/R2.md` §4.5, `coverage/R1.md` §2.2).
4. **Eight new sections carry 89 new records** on four subjects the chapter had
   nothing on: the genome build under the annotation, a frozen annotation inside
   an approved device, what laboratories report using, and what a catalogue is
   for outside human. Plus a three-way rather than two-way account of how much
   the human coding-gene catalogues disagree, and by how much they have closed.
5. **Four sections are cut by merging**: `sec-mane-growth` into `sec-mane`,
   `sec-isoform-count` into `sec-which-annotation`, `sec-curating-an-atlas` into
   `sec-second-platform`, `sec-benchmark-truth` into `sec-lrgasp`.
6. **Nine prose defects are fixed where a claim now exists for them**, and five
   are left unfixed because the fact still lives only in a note (see
   **Outstanding promotions**).

### The words, derived last

No number was chosen for this chapter. Each section's budget below is either
its **measured** length in the current chapter plus or minus the named edits, or,
for a new section, the sum of its records at the project's own rate: 38 words
for a record carrying a number with its denominator and its caveat, 20 for a
provenance, bound or scope record that is one clause in prose.

| | |
|---|---|
| section bodies now, measured | 15,121 |
| named cuts (reviews' own list) | about −1,500 |
| new records written | about +2,890 |
| the book's own voice, added | about +400 |
| **section bodies after** | **16,910** |
| opening passage, headings, caption | about +420 |
| **chapter after** | **about 17,330** |

**So the chapter gets longer, by about 1,900 words, and denser per record.** It
holds 22 per cent more records and grows 12 per cent, from 38 words a record to
35, which is the density the finished chapters of this book reached. What earns
the growth is four subjects the chapter had none of; what pays for part of it is
about 1,500 words the reviews named.

**If the author wants it shorter, the lever is routing, not trimming.** The two
blocks that would come out cleanly are `sec-three-catalogues` plus
`sec-readthrough` (520 words, and the three-catalogue recount would sit as well
in chapter 11, which owns the protein side) and `sec-outside-human` plus
`sec-prediction-tools` (505 words, whose better home may be chapters 2 and 3
anyway). The block I would defend hardest is `sec-which-assembly` through
`sec-frozen-device` (895 words): it is the only regulated-practice material in
the chapter and it is the chapter's thesis with both halves anchored.

---

## The sections

42 sections, 10 writers, each writer a contiguous block. All six existing
identifiers survive: `sec-mane` (linked from `chapters/99-glossary.qmd:115`),
`sec-gencode`, `sec-encode4`, `sec-what-novel-means`, `sec-lrgasp`,
`sec-per-gene-counts`.

| # | id | heading | status | recs | words | writer |
|---|---|---|---|---|---|---|
| — | *opening* | *(unnumbered)* | REVISED | — | 170 | orch |
| 1 | `sec-per-gene-counts` | Catalogue size is a policy choice | REVISED | 8 | 275 | W1 |
| 2 | `sec-what-counts-as-noise` | CHESS discards most of what it assembled | REVISED | 11 | 400 | W1 |
| 3 | `sec-admission-rules` | What a transcript must show to get in | REVISED | 13 | 455 | W1 |
| 4 | `sec-biotypes` | A biotype is a decision about the evidence | UNCHANGED | 7 | 275 | W1 |
| 5 | `sec-translation-evidence` | Ribo-seq ORFs stayed out of the reference | REVISED | 11 | 400 | W1 |
| 6 | `sec-gencode` | GENCODE grows by revision as well as addition | REVISED | 8 | 300 | W2 |
| 7 | `sec-annotation-growth` | Annotation growth is a net figure | REVISED | 15 | 495 | W2 |
| 8 | `sec-churn` | Deletion and reassignment between releases | REVISED | 14 | 445 | W2 |
| 9 | `sec-gencode-refseq` | GENCODE against RefSeq: two policies | REVISED | 17 | 430 | W2 |
| 10 | `sec-three-catalogues` | A third catalogue changes the disagreement | NEW | 6 | 195 | W3 |
| 11 | `sec-readthrough` | Readthrough genes carry a quarter of the gap | NEW | 10 | 325 | W3 |
| 12 | `sec-variant-annotation` | Variant calls depend on the transcript set | REVISED | 16 | 630 | W3 |
| 13 | `sec-lab-practice` | Clinical reporting runs on RefSeq | NEW | 11 | 365 | W3 |
| 14 | `sec-mane` | MANE names one transcript per gene | REVISED | 22 | 515 | W4 |
| 15 | `sec-conventions` | CCDS and Ensembl Canonical beside MANE | REVISED | 10 | 370 | W4 |
| 16 | `sec-appris` | APPRIS scored against proteomics | REVISED | 13 | 445 | W4 |
| 17 | `sec-clinical-coverage` | ClinVar falls inside the principal transcript | REVISED | 15 | 490 | W4 |
| 18 | `sec-which-assembly` | MANE is tied to GRCh38 by design | NEW | 9 | 305 | W5 |
| 19 | `sec-build-transition` | A laboratory may have to carry both builds | NEW | 7 | 250 | W5 |
| 20 | `sec-frozen-device` | An approved device freezes its annotation | NEW | 11 | 340 | W5 |
| 21 | `sec-egasp` | EGASP: the first measured shortfall | REVISED | 11 | 430 | W5 |
| 22 | `sec-curation-audit` | Hand curation does not scale | REVISED | 17 | 590 | W6 |
| 23 | `sec-reads-astray` | Reads lost and reads spread thin | REVISED | 13 | 435 | W6 |
| 24 | `sec-which-annotation` | Annotation size and quantification accuracy | REVISED | 17 | 545 | W6 |
| 25 | `sec-surplus-models` | Unannotated transcription does not go missing | REVISED | 8 | 320 | W6 |
| 26 | `sec-quant-vs-id` | Discovery and quantification pull apart | REVISED | 9 | 410 | W7 |
| 27 | `sec-what-novel-means` | Novel means absent from one chosen reference | MOVED | 9 | 400 | W7 |
| 28 | `sec-encode4` | The ENCODE4 long-read collection | UNCHANGED | 10 | 385 | W7 |
| 29 | `sec-gtex-long-read` | Two counts for one GTEx survey | UNCHANGED | 10 | 345 | W7 |
| 30 | `sec-novel-fraction` | Novel fractions across the catalogues | REVISED | 12 | 380 | W8 |
| 31 | `sec-reporting-choices` | A novel count is a reporting choice | UNCHANGED | 13 | 400 | W8 |
| 32 | `sec-second-platform` | Second platforms and second donors | REVISED | 23 | 520 | W8 |
| 33 | `sec-ancestry` | The annotation records who was sequenced | REVISED | 13 | 515 | W8 |
| 34 | `sec-nonhuman` | Catalogues outside human | REVISED | 12 | 370 | W9 |
| 35 | `sec-outside-human` | Most of the tree has no catalogue | NEW | 6 | 235 | W9 |
| 36 | `sec-prediction-tools` | Lifted annotation cannot hold new splicing | NEW | 8 | 270 | W9 |
| 37 | `sec-lrgasp` | LRGASP: length for structure, depth for abundance | REVISED | 16 | 520 | W9 |
| 38 | `sec-outside-benchmarks` | Four answers to the absence of truth | REVISED | 10 | 420 | W9 |
| 39 | `sec-tool-disagreement` | Pipelines report different novel isoforms | REVISED | 12 | 430 | W10 |
| 40 | `sec-filtering` | SQANTI filters as an inclusion rule | REVISED | 15 | 515 | W10 |
| 41 | `sec-validation` | Novel isoforms taken to PCR | REVISED | 8 | 290 | W10 |
| 42 | `sec-what-a-reference-is-for` | What a reference annotation is for | REVISED | 7 | 480 | W10 |
| — | `sec-mane-growth` | *(was: Reading MANE's coverage figures)* | CUT | — | 0 | — |
| — | `sec-isoform-count` | *(was: Sibling isoforms as the suspected cause)* | CUT | — | 0 | — |
| — | `sec-curating-an-atlas` | *(was: One cardiac atlas prices its curation rule)* | CUT | — | 0 | — |
| — | `sec-benchmark-truth` | *(was: Four reference sets stood in for truth)* | CUT | — | 0 | — |

**The four CUT sections keep their records**, absorbed into `sec-mane`,
`sec-which-annotation`, `sec-second-platform` and `sec-lrgasp` respectively, and
each absorbing section's entry says what survives the cut and what does not. No
other chapter references any of the four identifiers; only `sec-mane` is
referenced from outside this chapter.

**The record counts in that table are not budgets.** `sec-mane` holds 22
records because it absorbed ten whose prose residue is two sentences;
`sec-second-platform` holds 23 because it absorbed nine and most of both sets is
cut. Budget from the section entry below, not from the count.

### Writers

| writer | sections | records | words |
|---|---|---|---|
| W1 | 1–5 | 50 | 1,805 |
| W2 | 6–9 | 54 | 1,670 |
| W3 | 10–13 | 43 | 1,515 |
| W4 | 14–17 | 60 | 1,820 |
| W5 | 18–21 | 38 | 1,325 |
| W6 | 22–25 | 55 | 1,890 |
| W7 | 26–29 | 38 | 1,540 |
| W8 | 30–33 | 61 | 1,815 |
| W9 | 34–38 | 52 | 1,815 |
| W10 | 39–42 | 42 | 1,715 |
| OUT | `sec-routed-elsewhere` | 2 | 0 |

`OUT` is **not a writer.** It is a hand-off file holding the two records this
chapter routes to chapters 2 and 3, so that `writer_input.py` reaches full id
coverage without any record being written twice. Nobody is dispatched on it.

W5 carries the lightest load on purpose: three of its four sections are new, on
documents no chapter has used, and one of them is a regulatory submission.

### Headings

Checked against `scripts/check_style.py`'s own `check_headings` on a stub
carrying all 42: **no failures.** Two Wh- openers (`sec-admission-rules`,
`sec-what-a-reference-is-for`), which is the cap, so no new heading and no
`###` subheading may open with What, Which, Whether, Why, How, Where, When,
Does or Who. Three headings open with Novel, which is also the cap, so none may
be added. Longest heading 49 characters, which is `STYLE.md`'s sidebar limit.

### The figure

`#fig-representative` stays in `sec-appris`. Two changes. **Cut the caption's
second sentence**, on which heuristics people reach for when no curated set is
to hand: `promotions2/REQUESTS.md` records that it rests on no record. **Add one
clause** saying the group behind the top-scoring rule ran the scoring, from
CAT-402 and CAT-512 — `prose/A.md` A1 calls a four-way scoreboard travelling
without that the worst defect in the chapter, because a caption is the one piece
of prose a reader meets out of order.

### The draft callout

Remove it. It says the chapter has not been read by a second reader, which four
reviews and two research passes have made false.

---

## Section by section

### 1. `sec-per-gene-counts` — Catalogue size is a policy choice — REVISED

**Argues.** The same coding loci have been published as carrying 38,157
alternative transcripts and as carrying 140,066, and one project's own successive
releases moved from about thirteen isoforms per protein-coding gene to about
five with no new data, so a catalogue's size is an editorial output and every
number in this chapter arrives with its rule attached.

**Records (8).** CAT-041, CAT-042, CAT-120, CAT-210, CAT-211, CAT-377, CAT-453,
**CAT-514**.

**Budget 275.** Measured 248, plus 38 for CAT-514, less 10 where the CHESS
assembly total stops being stated twice.

**Changes.** CAT-514 is new and closes writer request 36: the releases behind
two of these counts are on a body line, not caption-only as a records audit had
listed, and the chapter's own trap forbids a count with no release. **Second
mention of the CHESS assembly total becomes a back-reference** (`prose/A.md`
D5): the figure is stated here and restated twenty-five lines later as though
new.

**Trap.** CAT-514 states the region for one project's figures and not for the
other's, so the two sets of counts are not on one footing and no sentence may
compare them across. CAT-514 also does not say these are the releases behind
CAT-211's comparison; that tie is this project's reading and sits in CAT-514's
note. The CHESS version is on CAT-042's line, not CAT-514's, so a sentence
naming all three releases needs both records. CAT-453 is load-bearing and stays:
two of the three catalogues take one of them as pipeline input, so the 89 per
cent three-way agreement on coding sequences is not corroboration.

### 2. `sec-what-counts-as-noise` — CHESS discards most of what it assembled — REVISED

**Argues.** One catalogue assembled 30,467,424 transcripts and kept a small
fraction, by a stack of thresholds and a domain screen rather than by any assay,
and its methods state what each threshold is defined against.

**Records (11).** CAT-371 to CAT-376, CAT-380, CAT-381, CAT-390, CAT-488,
**CAT-513**.

**Budget 400.** Measured 368, plus 38 for CAT-513, less 5 on the two scope
fixes.

**Changes.** CAT-513 is new and closes writer request 34, the strongest thing in
the section and previously only implied: the alternative to the ten-sample rule
admits a transcript whose expression reaches the level of outliers among already
known transcripts, the pre-mRNA step works from two other projects' intron
annotations, and the pseudogene step is defined by identity to an already known
transcript. **Two prose fixes from `prose/B.md`**: finding 4, the 194,780
structures are for proteins under 1,000 amino acids and the prose names the
whole superset; finding 9, the criticism of other catalogues is that they
*sometimes* carry such models without a warning tag, and the prose dropped the
qualifier.

**Trap.** CAT-513's conclusion — that the filter is therefore partly circular
with respect to the catalogues it extends — was **declined** as this project's
judgement and sits in CAT-371's note marked as such. The chapter may draw it in
the book's voice or not at all; it may not put it behind the citation. CAT-513
leaves ambiguous whose length the 90 per cent belongs to, and the line does not
say. Noise here is a share of assembled models, never of expression; the
quarter-of-transcription figure belongs to `sec-surplus-models`. The pointer in
this section to `sec-surplus-models` survives, because that section survives.

### 3. `sec-admission-rules` — What a transcript must show to get in — REVISED

**Argues.** Read side by side, the published admission rules of four projects
are tests of evidence and of completeness rather than of biology, and they
differ enough to make different catalogues out of the same data.

**Records (13).** CAT-161, CAT-164 to CAT-174, CAT-455.

**Budget 455.** Measured 477, less 20 for one sentence cut.

**Changes.** **Cut the sentence stating that no denominator is given for how
many candidate regions were reviewed** (`prose/B.md` finding 6). It is CAT-171's
note written into the book's voice behind that paper's citation, with a token
overlap of 1.00 against the note. It is a fact about the paper and therefore
promotable, and writer request 38 asked for it; the promotion pass did not
reach it. Until it does, the yield of 64 genes stands with no scale and the
chapter says nothing about that.

**Trap.** CAT-161's level counts belong to release 7 and are not current.
CAT-169 and CAT-170 count opposite things, support present at one end and
support absent at the other, and may not be chained; the 65 per cent is a rate
of missing CAGE support and not of wrong annotation. CAT-455 is the scope of
CAT-164's curated shares and is why the 92.5 per cent does not contradict the 45
per cent model share of `sec-gencode-refseq`.

### 4. `sec-biotypes` — A biotype is a decision about the evidence — UNCHANGED

**Argues.** A transcript's biotype usually records what its evidence could not
settle, the label is attached last and least confidently, and a gene's class is
inherited from the labels on its transcripts.

**Records (7).** CAT-175, CAT-176, CAT-178, CAT-181 to CAT-183, CAT-452.

**Budget 275.** Measured 274. **Lift the section verbatim.** No review found a
defect in it, it holds no new record, it contains no pointer to a cut section
and no forward wording about `sec-what-novel-means`.

**Trap.** Writer request 35, that this is the clearest published case of a
biotype label changing with no new evidence about the molecule, was **declined
as this project's judgement** and should not be sent at again: it is a
superlative over the literature plus an absence, and the cited line carries
neither. Request 40, the release for CAT-181's counts, and request 41, the
gene-biotype against transcript-biotype distinction, were not reached.

### 5. `sec-translation-evidence` — Ribo-seq ORFs stayed out of the reference — REVISED

**Argues.** The one case where the field wrote its standard of proof down: a
consortium made recurrence across datasets the admission test for translated
open reading frames, 3,085 of 7,264 collapsed frames passed it, and the number
one project then annotated as protein-coding is counted in tens.

**Records (11).** CAT-191 to CAT-198, CAT-393, CAT-454, CAT-474.

**Budget 400.** Measured 435, less 35.

**Changes.** **Fix the denominator** (`prose/B.md` finding 10): the 424 frames
with a reported unique peptide are 424 *replicated* frames, so they sit on the
3,085 and not on the 7,264 the paragraph has been counting in for two
sentences. **Cut the six-rates warning from the prose** (`coverage/R2.md` §5.9):
the two extreme class rates carry the point that replication depends on frame
class, and the sentence explaining that six rates on six sets are not a
partition of one belongs in the record, where it is, and not on the page.

**Also.** This section carries twenty-one numbers across three paragraphs with
no `[@key]` in any of them, inheriting the key from the paragraph above
(`prose/B.md`, uncounted). Every figure is supported by a record of the key the
section is using, so the fix is to attach the citation per paragraph. The same
holds for one paragraph each in `sec-per-gene-counts`,
`sec-what-counts-as-noise` and `sec-novel-fraction`.

**Trap.** Every class pass rate has its own denominator, so no sentence may add
them. Failure to replicate is not falsity and the consortium says so. CAT-196
supports a denominator for ten of its two figures and not for the other
fifteen. Read as a preprint and say so.

### 6. `sec-gencode` — GENCODE grows by revision as well as addition — REVISED

**Argues.** One project's own account of itself: hand curation first, then a
supervised long-read workflow, a non-coding surge in one release per species, a
deliberately permissive coding-isoform policy, and a filtered view rather than a
smaller catalogue.

**Records (8).** CAT-007 to CAT-012, CAT-051, CAT-111.

**Budget 300.** Measured 322, less 20.

**Changes.** **Cut or scope the absence** (`prose/B.md` finding 12): "No
agreement rate against manual curation was found in the literature read here"
is two leads written as the book's voice, and the leads bound their own
negatives to one keyword pass. An absence is an assertion and needs a claim or a
named search. Cut it.

**Trap.** Every record is the project describing its own work and the prose has
to say so in the book's voice. CAT-009's new models are the difference between
two named releases, not a rate. CAT-111 orders two events the opposite way from
the obvious reading, so the chapter must not say the transcript increase caused
the switch of browser default.

### 7. `sec-annotation-growth` — Annotation growth is a net figure — REVISED

**Argues.** Counted the same way across releases, annotation rises, falls and
loses models, and the figures that look like one growth curve are three series
on three counting rules.

**Records (15).** CAT-053, CAT-113 to CAT-119, CAT-141, CAT-142, CAT-146,
CAT-179, CAT-180, CAT-421, **CAT-505**.

**Budget 495.** Measured 472, plus 38 for CAT-505, less 15 on the absence.

**Changes.** CAT-505 is new and is writer request 1, the chapter's biggest
trap's only quantitative material: the five largest transcript-biotype
categories at one release, with their counts. **Narrow the absence** (`prose/B.md`
finding 11): the lead says about a dozen release-labelled points do exist across
four sources, several undated and not all on one counting rule, so what cannot
be had is a joinable curve. "Cannot be drawn from the literature at all" is the
lead's own `why` line and overstates it.

**Trap.** **The figure of about 82,000, which the worklist and lead 7 both
carried, does not exist in that paper and must not be written.** Three of
CAT-505's five counts sum to 81,892, which is *larger* than the gap it was
offered as most of, and the two sides of that subtraction are two different
projects' releases, so the subtraction was never licensed. CAT-505's line also
never says these transcripts sit at protein-coding genes, which is the step the
explanation needs. State the five counts and nothing derived from them. The
release tables count every transcript at a protein-coding gene whatever its own
biotype; the other series counts transcripts whose own biotype is
protein-coding; the two may never be set side by side without both rules stated.

### 8. `sec-churn` — Deletion and reassignment between releases — REVISED

**Argues.** Models are deleted, relabelled and relabelled back, the vocabulary
of biotypes itself moved, and the churn reaches genes clinicians use and
isoforms carrying most of a gene's expression.

**Records (14).** CAT-014, CAT-137 to CAT-139, CAT-145, CAT-184 to CAT-190,
CAT-422, CAT-428.

**Budget 445.** Measured 492, less 35 and 10.

**Changes.** **Cut the closing count of things that did not change**
(`coverage/R2.md` §5.7): a section about deletion and reassignment ends on
14,007 genes whose identifiers did not move, taken from a third party's database
paper, with nothing to divide it by and nothing in it about how fast the
annotation turns over. **Make the second statement of
87,852 a back-reference** (`prose/A.md` D7). **State the two counting rules
behind 149 and 89 absent gene bodies** (`prose/A.md` D6) in the chapter's house
style: one counts all gene bodies and the other only the protein-coding ones,
and no source relates them. **Cut the absence** (`prose/B.md` finding 13): "No
comparable per-release deletion rate for RefSeq or Ensembl was found in the
literature read here" is a lead written as the book's voice, and the lead bounds
its own negative to one keyword pass.

**Trap.** **Do not write "89 of those 149."** Neither record states a subset
relation and it need not hold, because a biotype reassignment can take a gene
body out of the protein-coding count without removing it from the annotation,
which is the mechanism CAT-137 itself describes. The non-coding class in that
audit is a pooled bucket of 23 sub-biotypes, so a move into it is a move out of
protein-coding and not a move to a long non-coding RNA. CAT-422 is the
dependence and stays: the expression half of this work is a re-reading of the
long-read GTEx data of `sec-gtex-long-read`.

### 9. `sec-gencode-refseq` — GENCODE against RefSeq: two policies — REVISED

**Argues.** Two reference annotations describe one genome, and the arrangement
is not an accident: one side describes the duplication as doing research a
service because each set gives the other something to check against, the
comparison between them is published as a product, and a nomenclature committee
is paid to absorb the confusion two reference annotations create. Against that
structure, a small number of written rules is what makes one three times the
size of the other at coding loci — and the comparison everyone cites was made by
one of the two projects.

**Records (17).** CAT-107, CAT-108, CAT-135, CAT-162, CAT-163, CAT-177,
CAT-208, CAT-368, CAT-407, CAT-409, CAT-411, CAT-472, CAT-498, **CAT-555**,
**CAT-556**, **CAT-557**, **CAT-558**.

**Budget 430.** Measured 482, plus 152 for four new records, less 90 of byline
arithmetic, less 60 of release-numbering bookkeeping, less 40 on the
ratio-chaining passage, less 15 where one paragraph contradicts itself.

**Changes.** **Open on the arrangement** (CAT-555 to CAT-558). `coverage/R2.md`
§3.4 is right that without it the section's own first sentence sets up an audit
of something that went wrong, where what the sources describe is an arrangement
with parts; it is the single most consequential addition to this section. **Cut the byline arithmetic**
(`coverage/R1.md` §3.8, `coverage/R2.md` §5.1): eleven names over four
addresses, the competing-interests declaration, the three names in the paper's
own reference entries, the first author's presence on the framing review. The
load-bearing fact is that the best available measurement of these two policies
is one of the two projects scoring itself, and one sentence carries it. **Cut
the release-numbering passage** and the forty words establishing that two ratios
cannot be chained, down to a clause. **Fix the self-contradiction** (`prose/B.md`
finding 7): the paragraph says the paper's own data pull one way about the
capture bias and then says five lines later that no direction is stated, which
is CAT-472's note. Keep the second and drop the first. **Stop saying that
`sec-ancestry` prices the European ancestry of both cohorts** (`prose/A.md` C3):
that section prices ancestry for catalogue content and says of its own central
result that it is a direction of enrichment with no effect size attached, so the
pointer promises a price the target cannot pay. Write "which `@sec-ancestry`
returns to". Anything stronger, such as that a European-only cohort is the
condition under which two annotations look most alike, is an inference no record
carries and would need its own claim first.

**Trap.** On the duplication, four limits, all of them in `gaps/TREE-REPORT.md`
and all verified at the documents. CAT-555 states a **function** and not a
decision: nothing licenses "designed redundancy" or "deliberate". The sentence
carries no citation in its own paper. **Only one of the two parties is
speaking**, all three authors share one institute's affiliation line, and the
same paper places one of the two annotation groups there; no purpose statement
from the other side exists in anything read, established by a within-document
search with the terms spelled out. And the same paragraph prices the duplication
as a cost twice. So write the narrow finding and not the wide one. CAT-409 kills
the obvious misreading that the wider RefSeq set here is the curated catalogue.
CAT-208's model share and the curated share of `sec-admission-rules` are neither
in conflict nor comparable. The variant results from this paper are
`sec-variant-annotation`'s.

### 10. `sec-three-catalogues` — A third catalogue changes the disagreement — NEW

**Argues.** Counted across three references rather than two, 21,871 human coding
genes resolve into 19,268 that all three call coding and 2,603 that at least one
does not, and part of the disagreement is not about evidence at all: one of the
three is built on proteins rather than genes, so one gene can carry several of
its entries and one of its entries can stand for several genes, and a sixth of
the dispute is one technicality about immunoglobulin and T-cell receptor gene
fragments that two of the three cannot annotate. There is therefore no single
number for how many coding genes the human genome has.

**Records (6).** CAT-560, CAT-563, CAT-564, CAT-565, CAT-575, CAT-576.

**Budget 195.** CAT-560, CAT-563, CAT-564, CAT-575 at 38; CAT-565 and CAT-576
at 20, each being a scope statement about how the comparison was built.

**Trap.** **On the full merge the three-way agreement fell**, by 178 genes
against the same group's earlier merge, and the paper's own abstract plays the
comparison down; CAT-560 carries that direction and must be written beside any
convergence sentence, which is `sec-readthrough`'s. The two comparison points
are not built from the same inputs, and CAT-565 says how they differ, so the
fall is partly a changed inclusion rule. **"Protein-based rather than
coordinate-based" is not what the source says** — the contrast it draws is
proteins against genes, and "coordinate-based" is nowhere on the cited lines.
The nine-category anatomy is `sec-readthrough`'s and the paper presents it as
its most common explanations and not as a partition, so the categories may not
be summed to 2,603. Large figures in this paper are printed with a space instead
of a comma, which is why `check_claim_digits.py` queries three of these records;
the spelling was byte-checked.

### 11. `sec-readthrough` — Readthrough genes carry a quarter of the gap — NEW

**Argues.** The disagreement is concentrated rather than spread: readthrough
genes are a quarter of it and genes carrying a pseudogene annotation elsewhere
almost a fifth, three quarters of what one catalogue holds alone is readthrough,
and the curators of that catalogue mean to reclassify the whole class. Measured
with readthrough genes and immunoglobulin fragments held out of both ends, the
three sets agree on 249 more genes than in 2018 and 717 fewer fall outside the
intersection. **And the recount putting 99.5 per cent of one catalogue's coding
genes in agreement with both of the others was made by a group that contributes
to that catalogue.**

**Records (10).** CAT-561, CAT-562, CAT-566 to CAT-571, CAT-573, CAT-574.

**Budget 325.** CAT-561, CAT-562, CAT-566, CAT-568, CAT-569, CAT-570 and
CAT-573 at 38; CAT-567, CAT-571 and CAT-574 at 20, as a restatement of an end
state and two provenance clauses.

**Trap.** **The convergence figures exist only inside a comparison that
deliberately held two of the three largest disputed categories out of both
ends**, and the condition is inside CAT-566 and CAT-567 rather than beside them.
Reported without it, the convergence is a different claim from the one the paper
makes, and `sec-three-catalogues`'s CAT-560 runs the other way on the full
merge. **The 99.5 per cent is printed with neither a denominator nor a
condition** and cannot be reproduced from the 20,444 and 19,268 the paper prints
elsewhere; CAT-568 records the figure and the gap, and the arithmetic objection
is this project's. CAT-573 is the independence case that earns its keep and it
was found by an agent disbelieving its own earlier record: an affiliation line
cannot show that a group sits outside a consortium, and here the other project's
own status paper places that unit inside it, evaluating mass-spectrometry
support for annotated and proposed proteins, and carries two of the recount's
three authors. **Write it where the convergence is attributed**, because the
attribution of the convergence to the two reconciliation projects is that
group's. Whether the recount's named funder is also that consortium's award is
not settled by anything read (lead 85) and no sentence may assume it.

### 12. `sec-variant-annotation` — Variant calls depend on the transcript set — REVISED

**Argues.** Holding the software fixed and swapping only the transcript set
changes the annotation of hundreds of thousands of variants, worst for the
classes a clinical report acts on, and the two published swaps agree about the
shape.

**Records (16).** CAT-112, CAT-131 to CAT-134, CAT-214 to CAT-216, CAT-363,
CAT-364, CAT-366, CAT-408, CAT-410, CAT-420, CAT-427, CAT-500.

**Budget 630.** Measured 632, less 25 on the rounding clause, less 15 on the
rewritten qualifier, plus 25 on the harmonisation scope, plus a few on the
factor.

**Changes.** **Cut the one-point rounding difference inside one paper**
(`coverage/R1.md` §3.3): 65 per cent in the results against 64 in the
discussion, sitting immediately before the sentence that carries the section's
verdict. **Rewrite the error-rate qualifier** (`prose/B.md` finding 5): the
sentence announcing that 44 per cent is no error rate for either set is
CAT-131's note, and the note's instruction was that no sentence may *read* it as
an error rate, which is obeyed by naming the unit inside the sentence rather
than by announcing the prohibition. This is the one place content from a dropped
record reached the page. **Say which pair the factor of two is of**
(`prose/B.md` finding 16): placed after the used counts it reads as their ratio,
which is 2.79, and the record's ratio is of the two totals. **Add the
harmonisation scope**: the two projects began a coding-sequence reconciliation
in 2005 and a clinical-sequence project in 2008, which is CAT-426 and CAT-106 in
`sec-conventions`, so twenty years of deliberate reconciliation at the coding
layer partly explains the high coding-sequence agreement this section reports
unqualified (`coverage/R1.md` verdict and §1.9). Cross-reference, do not restate.
**State this comparison's standing positively, from CAT-420** (`prose/A.md` A9):
the section currently reports its single-institution byline in the register of a
disclosure, with a disclaimer attached to stop it reading as an accusation, and
leaves the reader feeling something has been conceded. Of the chapter's
head-to-head comparisons of two reference annotations, this is the one whose
address block names neither project, and `sec-what-a-reference-is-for` is where
that standing is set against the comparison one project made of itself.

**Trap.** **Scope the harmonisation point to the coding and
representative-transcript layer only.** The two catalogues share a fifth to a
third of their transcripts by this chapter's own figures, so the two are nowhere
near converged at transcript level. And since reconciliation pushes two sets
toward each other, it can only explain an agreement, never a measured
*disagreement*. The 44 per cent is
agreement between transcript sets and the roughly 30 per cent is conflict; one
source quotes the other as though they were one series, and they are not. Write
115,901 and not 115,091: only the first is byte-exact in its record's quote,
though the chapter also rests on the other record for a finding of its own.
CAT-133's four variant classes are not subtractable.

### 13. `sec-lab-practice` — Clinical reporting runs on RefSeq — NEW

**Argues.** What laboratories use has been measured, once, by one of the
annotation projects. Its clinical respondents, 285 of 788 by the one question
that sorts them, answered 73 per cent for RefSeq against 24 per cent for the
other project, with 27 per cent using frozen locus reference sequences as well,
against 4 per cent of the non-clinical respondents. Asked what a single transcript should be, the two groups wanted
different things: clinical respondents the one spanning the most clinically
relevant variants, non-clinical respondents the most abundant. And 77 per cent of
all respondents preferred not to interpret against just one transcript unless it
were the only one known. **And the survey's own stated
assumption was the opposite of what it found**: its authors wrote down that
accredited laboratories would need results to stay consistent, and fewer than
one respondent in ten put any priority on a transcript sequence never changing.

**Records (11).** CAT-622 to CAT-632.

**Budget 365.** CAT-622, CAT-625 to CAT-629, CAT-631, CAT-632 at 38; CAT-623,
CAT-624, CAT-630 at 20, as sampling and definition clauses.

**Trap.** **Three scope rulings, and the section fails without them.**
*First*, the stability figure is **not a clinical figure**: CAT-627 is across all
respondents, pooled over two questions, and about a transcript *sequence*, and
no body line splits it by group; the 6 per cent of CAT-628 is also all
respondents and a different question. The survey's stated assumption was about
clinical laboratories, so the contrast is imperfect and CAT-629 says why. Write
the contrast with both scopes on the page or do not write it. *Second*, **the
build figure is given twice in one paper and the two disagree**: the results
text puts clinical respondents at 71 per cent for the older build and the legend
of the figure meant to show it puts them at 45. **Ruling: print the body figure,
say in the same sentence that the paper's own figure legend gives another, and
rest nothing else on either.** A caption may not be a sole anchor, and the
non-clinical figures agree between the two, which is a reason to suspect the
legend and not a finding. **The build juxtaposition of `sec-frozen-device` must
not lean on this number**; it rests on CAT-613 beside CAT-600, CAT-607 and
CAT-636. *Third*, no per-question denominator exists anywhere, because questions
were optional, and the multiple-select wording that explains why the clinical
percentages exceed 100 lives only in a figure legend (lead 91), so it cannot be
cited. The survey was fielded in 2018; one keyword search found no later
measurement and located one unopened candidate, so the chapter may date the
finding but not call it the latest (lead 95).

### 14. `sec-mane` — MANE names one transcript per gene — REVISED

**Argues.** Clinical reporting had no agreed default transcript, the two
annotation groups had independently picked the same one for 14 per cent of
genes, and the joint set is the negotiated fix, with a designed exception for
the loci one transcript cannot cover. Its coverage now exceeds 99 per cent of
protein-coding genes, and the set has quietly stopped being protein-coding only.

**Records (22).** CAT-015 to CAT-019, CAT-052, CAT-102, CAT-110, CAT-127,
CAT-130, CAT-140, CAT-143, CAT-147, CAT-149, CAT-412 to CAT-419.

**Budget 515.** Measured 502, plus 45 for the two-sentence residue of
`sec-mane-growth`, plus 30 for the non-coding extension, less 60 of trim; this
section was the chapter's fourth-largest overrun.

**Changes.** **`sec-mane-growth` is cut and folded in as two sentences**, which
is what `coverage/R1.md` §3.1 and `coverage/R2.md` §5.2 both asked for. Its 290
words reconciled five published coverage figures to establish that they cannot
be made into a series. The residue: the joint set covers over 99 per cent of
protein-coding genes, and the published figures are counted against different
counters and in different units — genes, file records and transcripts — so they
are not growth. The nineteen-point gap between two documents a month apart is an
artefact of that non-reconciliation and not a fact about annotation. **The
non-coding extension moves here** and is a real finding. **Do not carry the cut
section's closing absence across** (`prose/B.md` finding 14): "none of the
sources read here measures it", on how often a representative transcript is
replaced, is a lead written as the book's voice. The trap below states the same
thing as a bound on what the chapter reports. Keep the identifier: the glossary
links it.

**Trap.** The 14 per cent is one measurement on the transcripts available in May
2018 and not a standing rate. The paper is by the collaboration that owns the
set, and its authors pre-empt the misreading that a gene's biology reduces to one
transcript. CAT-418's 50 non-coding genes are genes of that kind inside the set
and not a count of non-coding representative transcripts; CAT-417 counts
something else again and no source gives the selection rule. The per-release
coverage curve exists only as an extended-data figure and cannot be cited. No
measured rate at which a representative transcript is replaced between releases
exists, so report the policy and not the behaviour.

### 15. `sec-conventions` — CCDS and Ensembl Canonical beside MANE — REVISED

**Argues.** Six published conventions name a default transcript or coding region
by six different rules. The sevenfold difference in size is not between those
rules, which come out the same size as each other, but between taking any of
them and taking the comprehensive set. Which is exactly why it matters that two
defensible rules, both picking one transcript, pick a different one at a seventh
of genes.

**Records (10).** CAT-101, CAT-103 to CAT-106, CAT-109, CAT-129, CAT-136,
CAT-150, CAT-426.

**Budget 370.** Measured 372.

**Changes.** **Restate the topic sentence as what the numbers show**
(`prose/A.md` C2). The paragraph currently opens by saying that size separates
the two conventions most sharply, and then shows them to be the same size and
both a seventh of the comprehensive set. The real claim is the opposite of the
printed one and is the better claim for a chapter about policy. **Give the
20,000 added transcripts a baseline**, which the prose does not state. **Restore
the clause that the clinical-nomenclature standard now recommends the joint
set**, which CAT-106 carries and the section dropped (`coverage/R1.md` §1.9);
no file in `chapters/` contains that standard's name.

**Trap.** Ensembl Canonical coincides with MANE Select by construction at any
human protein-coding locus, so their agreement is not corroboration and the
section says so. CAT-109 counts unique start sites while stating its figures in
transcripts, and the exact per-set sizes are in an UpSet plot. No source gives a
transcript total or a per-gene average for the Basic set. CAT-426 and CAT-106 are
the verdict on the two earlier reconciliation projects delivered in the first
person by the people who built them, and they are also what
`sec-variant-annotation` cross-references for the harmonisation scope.

### 16. `sec-appris` — APPRIS scored against proteomics — REVISED

**Argues.** Scored against the isoform proteomics finds dominant, the two
curated rules reach about 96.1 and 94.6 per cent against 86.4 for the longest
isoform and 70.1 for the most expressed. **CORRECTED 2026-12-05: do not write
that the comparison is not circular.** That licence came from the
orchestrator's brief, this plan repeated it, and CAT-140 — routed to `sec-mane`
in this same writer's block — contradicts it: the Ensembl side of the curated
pipeline combines transcript expression and CDS length into its composite score,
so **both** convenience heuristics' quantities are inputs to one of the two
curated rules under test.

The writer of this block found that, wrote no non-circularity assertion, and
gave the better reading of the instruction: the first draft's defect was
qualifying the result, so the fix is to stop qualifying rather than to add a
sentence about the evidence that no record supports. **State the finding plainly
and unhedged, and let each circularity go where a record puts it.** It is still
the chapter's strongest settled finding. What is circular is the agreement between
the two curated rules themselves, since the principal isoforms are an input to
the other's selection — and the benchmark was written by the authors of one of
the four rules, whose byline shares three names with the report of the catalogue
it scores.

**Records (13).** CAT-020 to CAT-023, CAT-121, CAT-128, CAT-144, CAT-148,
CAT-402, CAT-403, CAT-423, CAT-429, **CAT-512**.

**Budget 445.** Measured 406, plus 38 for CAT-512, less 15 for the deleted
hedge, plus 15 for the caption clause.

**Changes.** **State the settled finding cleanly before any qualification**
(`coverage/R2.md` §4.5): a circularity or an authorship clause follows almost
every paragraph of this section and the next. Each one is fair on its own, and
together they leave a reader unable to tell that the chapter thinks the result
holds.
**Delete "a correspondence this book notes"** and state the relation as a fact
in the book's voice (`prose/A.md` A1): the records license it, the chapter shows
elsewhere how to own such a step, and a hedge that sets two address blocks side
by side without saying what they mean is insinuation. **CAT-512 is new** and
closes writer request 30: three of the five names on this byline are printed
identically on the other project's own report, read two sections away, which is
the chapter's clearest case of its fourth argument and lived only in a note.
**Add the caption clause** named under **The figure**.

**Trap.** **The three shared names belong to CAT-403's paper only, not to
CAT-404's**: the clinical mapping's byline shares one name identically, and its
other candidate differs by a point after the initial. No sentence may extend the
three names to that paper. CAT-402's note is explicit that no document read
establishes that the benchmark's authors are the same people as the authors of
the earlier result; the only anchored link is the byline overlap. **Do not write
the first-person sentence about having built the database into this section**:
that statement is in the clinical-mapping paper, which is why
`sec-clinical-coverage` can use it and this section cannot. The four agreement
rates are computed over four different gene subsets and one tier was excluded
because the yardstick would have decided it in advance, so no sentence may line
the four up as one comparison. CAT-144 and CAT-429 run in opposite directions
between two releases differing in tissues, depth and platform; their counts may
not be added.

### 17. `sec-clinical-coverage` — ClinVar falls inside the principal transcript — REVISED

**Argues.** Mapped against the archive, the coding exons of a principal or
representative transcript contain about 99 per cent of pathogenic variants, and
99.9 per cent where both curated rules name one transcript. The gap against the
longest coding sequence was tested rather than merely reported, and it is
significant; the longest coding sequence misses 535 pathogenic variants across
the archive as a whole. The misses are mostly not what a laboratory would report.

**Records (15).** CAT-122 to CAT-126, CAT-369, CAT-370, CAT-401, CAT-404 to
CAT-406, CAT-424, CAT-425, CAT-504, **CAT-516**.

**Budget 490.** Measured 455, plus 38 for CAT-516.

**Changes.** CAT-516 is new and closes writer request 31: the three-fold gap is
significant on a two-tailed Fisher exact test at p below 0.00001, on the same
line as the result, and the prose currently reads as a bare ratio. **Let the
99.9 per cent stand before its qualification** (`coverage/R2.md` §4.5). **Fix
the pointer to the cut section**: this section references `sec-mane-growth`,
which no longer exists; the target is `sec-mane`.

**Trap.** **The ascertainment circularity cannot be written yet.** CAT-123's
note records that the archive's variants were reported against reference
transcripts chosen by submitting laboratories, so the benign-to-pathogenic
gradient is not independent of the convention under test — which `prose/A.md` A7
calls the thing that actually threatens the result. The promotion pass declined
it: the note marks it as this project's reading, which makes it kind 3, and it
needs a differently sourced claim rather than a promotion. **Leave it out and
say nothing in its place.** CAT-516's own comparison is one rule against two,
not two rules against each other. The two arms have different denominators and
nothing licenses one figure for both. The archive carries no pathogenicity label
of its own and these authors reclassified nothing. The analysis is by the group
that built one of the two sets, says so in its own introduction, and closes by
recommending it. The often-quoted 96 per cent beside the epilepsy result is a
secondhand description of another study and is not citable. Chapter 10 owns
classification: cross-reference.

### 18. `sec-which-assembly` — MANE is tied to GRCh38 by design — NEW

**Argues.** Underneath every count in this chapter is a genome build, and the
build is a policy choice made by a third body. The joint clinical transcript set
is tied to GRCh38 on purpose and its owners intend to keep it there; the larger
annotation project updates human annotation on GRCh38 alone and ships a
computational lift-over of each release for the older build. The two builds
differ in their coordinates, in which genes are present at all, in the symbols
genes carry and in the exon-intron structures of many of them, and even for a
gene unchanged between the two there is no standard way to move a coordinate
across without introducing artefacts. GRCh38 was issued in
December 2013, its major version has not changed in more than twelve years,
fourteen patches have been issued against it without changing coordinates, and
the next build is postponed indefinitely — while two other consortia have each
published a further version of the human genome.

**Records (9).** CAT-600 to CAT-607, CAT-609.

**Budget 305.** CAT-600 to CAT-603, CAT-605 to CAT-607 at 38; CAT-604 and
CAT-609 at 20, each corroborating a statement already made by the record before
it.

**Trap.** **"A laboratory on the older build cannot see the newer reference set
at all" is the synthesis's sentence and is wrong.** CAT-601 is the narrower
bound and is the one to write: a GRCh37 annotation refreshed in March 2022 flags
the corresponding representative transcripts, including ones carried across from
an early version of the joint set, and a published comparison against the other
project's GRCh37 annotation exists. What a GRCh37 laboratory does not get is a
set *generated* on its build, and transcripts carried across can differ in
sequence, which that passage puts at about 5 per cent of genes.
**`sec-build-transition`'s CAT-634 corroborates the same bound from the
accrediting side and is the better anchor, because it is the accrediting
community speaking to laboratories rather than the projects speaking about their
own product.** One further caution: CAT-604's statement that the two newer
assemblies demonstrably affect exome variation studies cites a reference that
was not read, so the record carries the assertion and not the effect (lead 94).
**Bibliography blocker: CAT-606's source is held only as a preprint copy with a
null DOI**, and `build_bib.py` copies any non-empty doi straight through, so the
placeholder must be resolved from PMID 36994150 before the next bibliography
build (lead 90).

### 19. `sec-build-transition` — A laboratory may have to carry both builds — NEW

**Argues.** A professional body has told accredited laboratories what moving
build involves, and the answer is not a migration but a standing cost: some or
all of a laboratory's information systems may need to carry both builds together,
potentially indefinitely, with familial testing, reanalysis and revised reports
all having to work across the change. The newer build is not simply the better
one — a transitioning laboratory is told to mask false gene duplications GRCh38
introduced, in three named medically relevant genes — and the move is not a
single event, because the consortium keeps updating the build. What coordinate
conversion costs has been measured: standard harmonisation could repair most but
not all discordant allele pairs, and a few hundred pairs in each direction fall
in an exon on one build and an intron on the other with the allele call itself
unchanged. The one precedent for a coordinate-changing update is mouse, where it
forced a community resource to remap its annotation and everything hanging off
it.

**Records (7).** CAT-608, CAT-610, CAT-611, CAT-634 to CAT-637.

**Budget 250.** CAT-608, CAT-610, CAT-611, CAT-634 to CAT-636 at 38; CAT-637 at
20.

**Trap.** CAT-611 is the annotation-level half of that experiment and the more
useful one here; CAT-610's repair percentages are about variant calling and
belong in one clause, not a paragraph. **The chapter still names no gene where
the build choice is visible.** The bulletin's table names three loci whose
lift-over is affected by correcting the older assembly, but that is a table row
and this project does not build a claim on one; the equivalent body statement
was not found in what was read (lead 96). CAT-635's three genes are in the body
and are citable. A 2026 case report of a build-and-transcript consequence in a
named gene was located and not opened (lead 97), which is the one read that
would turn this section from policy into outcome.

### 20. `sec-frozen-device` — An approved device freezes its annotation — NEW

**Argues.** In regulated practice the annotation stops moving on purpose. A
517-gene tumour panel holds premarket approval under one application, with the
approval notice dated 21 August 2024, and it maps both its DNA and its RNA reads
to hg19. Inside it the annotation is split in two, and which copy a variant
meets depends on what its result will be used for: the tumour mutational burden
calculation and the downstream companion diagnostic calling run against
annotation databases specified as static and not updatable, while the tumour
profiling output runs against a copy that may be updated — on the manufacturer's
schedule, from the manufacturer's portal, installed by a service representative.
The fusion output is named against a static transcript database the document
identifies by release. **What this prices is not an annotation being wrong. It is
an annotation held still on purpose, and the holding still written down in a
submission to a regulator.**

**Records (11).** CAT-612 to CAT-621, CAT-633.

**Budget 340.** CAT-612 to CAT-618, CAT-620 and CAT-621 at 38; CAT-619 and
CAT-633 at 20. **Budget the section from the four records that carry the finding
— the build, the split, the fusion release and the splice-variant split — with
the subtraction and the scope bound as clauses**, not as a paragraph each.

**Trap, and this section has the heaviest one in the chapter.**

**The anchored, unarguable sentence is that a device approved in August 2024 is
annotated on the build the two reference projects have said they will not
maintain their joint clinical set on.** Both halves are anchored, in CAT-613 and
in CAT-600 with CAT-607; the juxtaposition is the book's own and is marked as
such on CAT-613. Write that.

**What may not be written.** *First*, **it is a premarket approval and not a
clearance**; the synthesis called it cleared. *Second*, **"an updatable copy only
for output that carries no claim" is wrong**: tumour profiling *is* a claim, the
regulator calls it one and assesses it as a probable benefit, and the lower
levels carry a weaker claim stated as neither prescriptive nor conclusive, not
none. *Third*, **"junctions matching the frozen annotation are filtered out" is
a compression.** The document says junctions matching a database of transcripts
already known are discarded and never names that database; a within-document
search with the case spelled out finds no other mention, so it cannot be
identified with either release the document does name (lead 89). *Fourth*, **the
step from a transcript the frozen release does not hold to a splice variant the
device goes on to report is this project's own, and four things stand between the
two, all of them on lines that were read**: the annotation is only one of two
subtrahends, because a
junction seen in non-tumour material is removed whether or not it is annotated; a
junction credited with oncological function survives either filter; a survivor is
kept only on sufficient read support; and **the device's entire splice output is
one targeted variant in one gene**, which the regulator's own benefit assessment
places among the tumour profiling claims rather than the companion diagnostic
ones — and CAT-621 sharpens that bound, because **both of the device's companion
diagnostic indications are fusions**, with no splice variant and no small DNA
variant in the table as printed. So the annotation copy that cannot be updated
governs a splice call that is not itself one of the claims it was frozen for.
Write CAT-621 beside CAT-616. **The chapter may argue the inference in the book's
voice. It may not cite the document for it.** *Fifth*, the release the fusion database is identified as
is nowhere dated in the document, so the chapter can say the release is frozen
and not how far behind it is (lead 88) — the review's date for it was the
reviewer's and not the source's. *Sixth*, the read-support threshold is
quantified on two lines this pass did not open, which chapter 10's records cite
(lead 98), so no sentence may give it a number.

**Declared overlap.** This document is already cited by eleven records in
`research/10-variants-qtl.yml`, read there for measured performance rather than
for annotation, and two anchors are shared across the two files and declared on
both sides. The duplication is deliberate, because chapter 9 is the chapter whose
thesis it is.

### 21. `sec-egasp` — EGASP: the first measured shortfall — REVISED

**Argues.** The first community attempt to measure automatic annotation against
manual curation found no method reproducing more than 45 per cent of curated
coding transcripts exactly. **That is the firmest result in the subject, and the
chapter should say what it is before it says what is wrong with it.** Both
reference projects still annotate by hand, at a price nobody has published, and
the automatically predicted models of one of them are kept under accessions of
their own. The organisers then named the circularity
in their own design, because the methods that best matched the curators were
built from the evidence the curators used.

**Records (11).** CAT-199 to CAT-204, CAT-446, CAT-448 to CAT-450, CAT-475.

**Budget 430.** Measured 414, plus 30 on the two scope repairs, less 15 of byline.

**Changes.** **Say what the result bought before giving the space to its
qualifications** (`coverage/R2.md` §4.5): the section currently spends more space
on the circularity, on the regions not being a random sample, and on four names
shared with another paper, than on the result itself. **Restore the dropped selection step** (`prose/B.md` finding 2): the
221 exon pairs tested by RT-PCR were derived from the top 200 predictions ranked
by the programs' own exon-level specificity, not drawn from the 8,634, so the 3.2
per cent is a rate on a set chosen to succeed, and the chapter's framing invites
exactly the reading the dropped step forbids. **Separate the two denominators**
(`prose/B.md` finding 3): the 2,471 transcripts at 434 loci are over all 44 pilot
regions and the 45 per cent is over the evaluated test regions, 31 of them
covering 21.6 of 30 megabases; "those coding transcripts" puts the second figure
on the first denominator, and printing the region scope thirty lines later does
not repair the sentence. **Cut the four shared author names**
(`coverage/R1.md` §3.8).

**Trap.** Every figure is measured on hand-picked and stratified regions and the
organisers warn against carrying the results to the genome. The 71.6 per cent is
a within-category figure and not the gene-level ceiling. CAT-450 runs against the
obvious reading and must be written as it stands: the denser-evidence mechanism
is the organisers' own candidate explanation, and the comparison they report
found no overall accuracy difference between the hand-placed and the randomly
drawn regions. The exercise that ran between this one and the long-read one is
absent from the chapter, and the corpus holds its primary paper without anyone
having read it (`coverage/R2.md` §3.10). With it the chapter would have three
measured assessments spanning twenty years instead of two. A research request,
not a revision item.

### 22. `sec-curation-audit` — Hand curation does not scale — REVISED

**Argues.** What curation is, what it catches when it audits itself by RT-PCR,
what a dedicated pipeline buys on one gene family, and the project's own
statement that a single flow cell now outruns the method. The one figure the
corpus holds for what hand annotation cost is about 13 years of wall-clock time
for one group's first pass across the human reference genome.

**Records (17).** CAT-205 to CAT-207, CAT-209, CAT-212, CAT-213, CAT-291 to
CAT-293, CAT-382 to CAT-384, CAT-441, CAT-442, CAT-451, CAT-479, **CAT-559**.

**Budget 590.** Measured 555, plus 38 for CAT-559, less 15 of byline, plus 10 to
narrow the absence.

**Changes.** CAT-559 is new. **Narrow the absence rather than dropping it**: the
section closes on no person-year or cost-per-locus figure for curation turning up
anywhere in this book's corpus, which stays literally true, because 13 years is
a duration with no headcount, no cost and no per-locus rate on the line and
cannot be converted into either quantity. Name what the corpus does hold, and
place it beside the existing point that hand-annotating further genomes is now
called neither practical nor necessary, which it explains. **Also scope the
absence**: the lead behind it records that one directly relevant review is held
abstract-only and another is not held at all, so "anywhere in this book's
corpus" claims a completeness the search did not have (`prose/B.md` finding 15).
**Cut "eleven names on its author line"** and keep the dependence beside it
(`coverage/R1.md` §3.8), which is CAT-441: the standard those verdicts were
scored against was built by the judged project's own staff from the consortium's
data. **Name the exercise here, at its first definite use, and cross-reference
`@sec-lrgasp`** (`prose/A.md` D3). This section is where "the consortium" first
appears definitely, 460 lines before `sec-lrgasp` names the exercise, and by then
a different consortium has been introduced in `sec-translation-evidence` and a
third collection is named in `sec-encode4`. One clause fixes it, and it is the
reason `sec-lrgasp` does not move. **Add the missing pointer** (`prose/A.md` D4):
"the release paper this chapter cites for that project's own totals" has no
target here, while two other sections make the same reference with one. Write
`@sec-gencode`.

**Trap.** CAT-451 gives the 82 per cent two scopes in two consecutive lines of
one paper; state one, and not as a validation rate for the annotation as a whole,
because the junctions assayed were selected for being low-confidence. The 18 per
cent of loci holding unannotated exons is those authors' extrapolation and not a
measurement. The manually curated standard was drawn at random inside
substantial constraints and covers 50 loci per species, a ceiling set by the
method. Lead 77's selenoprotein byline, where one of four names is on both
release papers this chapter cites, is ready for promotion and was not reached, so
the audit is presented as an outside check on three databases and the chapter
may not say otherwise yet.

### 23. `sec-reads-astray` — Reads lost and reads spread thin — REVISED

**Argues.** A larger annotation costs unique assignability, leaves more
fragments unassigned, loads one biotype with the ambiguity, and makes a filtered
view easier to assign reads to, which is the mechanism behind the benchmark
results. The benchmark that found it ran in the toolkit whose default annotation
won — and swapping the aligner for another left the winner in place, which bounds
how much of the result the pipeline can be charged with.

**Records (13).** CAT-217 to CAT-219, CAT-355, CAT-356, CAT-358, CAT-360,
CAT-361, CAT-392, CAT-471, CAT-487, **CAT-506**, **CAT-507**.

**Budget 435.** Measured 396, plus 38 each for CAT-506 and CAT-507, less 10 on
the deleted accusation, less 25 on the mappability pair.

**Changes.** CAT-506 is new and closes writer request 7, which was
LOAD-BEARING: the section currently ends on the dependence with no counterweight
and **overstates the case against that benchmark**. **The mitigation is narrower
than CAT-487's note claimed, and the narrow form is the one to write**: the line
says only that the winner held under the other aligner and makes no comparison
between the other two, and it calls that aligner nothing, because the name
appears on that line and nowhere else in the document's corpus text. **Drop "The
release that won is the house annotation"** (`prose/A.md` A5a): six words doing
the work of an accusation, in the section's most loaded position. State the
dependence and the control in the same sentence instead. **Cut either the
mappability pair or its caveat, not both** (`coverage/R2.md` §5.6 and
`prose/B.md` finding 8, which adds that the negative and the "quoted here
incomplete" judgement are the record's note and the lead's rather than a claim's,
although the prose scopes both correctly): mappability is read-length dependent,
no body line of that paper gives a read length, so printing the pair and then
withdrawing it spends a sentence on nothing. CAT-507 is
new and closes writer request 8, also LOAD-BEARING.

**Trap.** CAT-507's consequence is that this section and
`sec-which-annotation` are not two independent lines of evidence: two of the four
names on the isoform-count simulation are the entire byline of the
read-assignment evaluation this section uses, printed in the other order, and
both address blocks name one company's site. **That a repeated name string is one
person is this project's step** and sits in the note; one pairing was rejected by
hand as a surname match with a different forename. CAT-217's 2,038 genes are a
subset of its 28.1 per cent and not a second group beside it. CAT-356's doubling
of transcript counts is the authors' suspected cause and not a measured one, and
the two releases' relative size is unanchored, so no sentence may rest on it —
the records disagree about whether that fact is available at all, and the writer
who met them dropped the adjective, which was right.

### 24. `sec-which-annotation` — Annotation size and quantification accuracy — REVISED

**Argues.** Head to head against RT-PCR and against known mixtures, the bigger
annotation won in one plant benchmark and lost in another and in the human
gene-level one, so size is not the variable the field hoped it was. The obvious
suspect, a gene carrying many annotated isoforms, has been tested in designs
whose units do not convert into one another — one bins transcripts by their
gene's isoform count and finds accuracy falling, another bins genes by their own
count and finds its loss at the bottom of the range — **so the two do not cancel
out. They contradict each other, and they do it on axes that are not the same
axis**, at the one point where both have anything to say: the gene with a single
annotated isoform.

**Records (17).** CAT-346 to CAT-350, CAT-352 to CAT-354, CAT-388, CAT-389,
CAT-391, CAT-481, CAT-482, CAT-493, CAT-494, CAT-503, **CAT-518**.

**Budget 545.** Measured 294 plus the 244 of the absorbed section, plus 38 for
CAT-518, less 30 where the single-gene anecdote is replaced.

**Changes.** **`sec-isoform-count` is cut and folded in**, which gives its
governing claim the evidence it was announcing without (`prose/A.md` B2 and E):
244 words naming four benchmarks in one unbroken paragraph to conclude the
question has no score. **Name each design's unit as the result is reported**,
which is what makes the verdict earned rather than announced. CAT-518 is new and
closes writer request 10: those authors frame the single-read result as an
example they isolated in real data, call it an edge case, and say their own
comparison carries an extreme amount of differential expression next to a
typical experiment. **That replaces "an isolated case by those authors' own
account"**, which was CAT-348's note put into the paper's mouth behind its
citation and which `prose/B.md` finding 1 ranks as the worst of its eighteen
defects, the failure mode this project has recorded as producing a false
citation on this book. `coverage/R1.md` §3.6 would cut the sentence instead; with CAT-518 it can
be written properly, which is better.

**Trap.** **No sentence may state a count of results on the sibling-isoform
question or set them out as sides of one score**, and no two of these designs may
be pooled. The direction of the size effect is not consistent and this section
must not resolve it. Both edited arms of the plant benchmark are the reporting
authors' own edits to their own transcript set, and the splicing benchmark
introduces one of the methods it compares as its own contribution. The two arms
of CAT-352 were not scored on identical event sets. The controlled removal
experiment's simulator is credited to two names on its own byline and one
compared method is distributed under that simulator's name. Several effect sizes
exist only in figures, so direction is quotable and magnitude often is not. The
section's pointer to `sec-reads-astray` survives; its own pointer from
`sec-isoform-count` goes with that section.

### 25. `sec-surplus-models` — Unannotated transcription does not go missing — REVISED

**Argues.** Simulated alongside real transcripts, transcription a catalogue does
not contain pulled every tested quantifier's estimates down by about a fifth and
raised false positives, and the kind that overlaps known loci did almost all of
it. Set against the one designed over-annotation test, where an index carrying
half again as many transcripts as the truth cost about one per cent of a
correlation against about ten per cent the other way, **the catalogue's absences
cost about ten times what its excesses did, in the only two designs this chapter
holds for either** — and both designs are self-assessed, so the asymmetry is
not a measurement of the inclusion choice as such.

**Records (8).** CAT-341 to CAT-345, CAT-351, CAT-483, CAT-489.

**Budget 320.** Measured 283, plus 35 for the sentence that totals the
asymmetry.

**Changes.** **Paragraph it.** One paragraph of fourteen sentences carrying two
papers, five numbers with their denominators, a dependence declaration and a
cross-reference, with no internal joint, is `prose/A.md` B1's plainest case.
**Total the asymmetry the section measures twice and never adds**
(`coverage/R2.md` §4.4, which is the narrower finding surviving that reviewer's
own withdrawal), with the self-assessment caveat in the same sentence.

**Trap.** The 20 per cent is relative to noise-free simulations of the same
design and not to truth, and the authors call their own estimate a lower bound
because their filters had already removed about a third of the assembled
molecules. **CAT-341's note sets the bar and the chapter must not cross it**: this
measures what transcription outside an annotation does to quantification against
it, **not what a larger annotation costs**, and a chapter citing it for the
latter would be overreading it. One of the three tools compared is credited to
the reporting authors, and the over-annotation result is a tool's assessment of
itself with no comparator in the text. Do not call any tool the winner: the
comparative is a withdrawn error recorded in two notes.

### 26. `sec-quant-vs-id` — Discovery and quantification pull apart — REVISED

**Argues.** Allowing discovery buys back the isoforms a supplied annotation
lacks at the price of false ones, which is the trade every pipeline is actually
making. Quantification accuracy also rose with the completeness of the supplied
annotation in one assessment — **on reads simulated for a nematode genome by a
program those benchmarkers built themselves, completeness being one of five
settings they varied, and scoring isoform detection rather than
quantification.**

**Records (9).** **CAT-299**, CAT-303, CAT-320, CAT-331, CAT-332, CAT-357,
CAT-491, CAT-496, **CAT-509**.

**Budget 410.** Measured 321, plus 30 for the scope clause, plus 20 for CAT-509,
plus 40 for CAT-299, which this revision re-homes here from
`sec-outside-benchmarks`.

**Changes.** **CAT-299 is re-homed to this section**, which is the routing half
of the fix below: all four facts the section needs sit inside that one claim, and
in the old routing it was in another writer's file. **Name the design in the same
sentence as the result** (`prose/A.md` A2). The section's governing claim
currently rests on an assessment whose organism, simulator, ownership and scored
quantity are disclosed 500 lines later in another writer's section, and both
writers obeyed the old plan. **Say that what improved was detection precision and
sensitivity**, not quantification, which is a second defect in the same sentence
and independent of the first. CAT-509 is new and closes writer request 20, which
was LOAD-BEARING: the smaller of the two references in the attribution-switch
comparison was built by the reporting authors with their own tool, and the
section previously stated a comparison whose dependence lived only in another
writer's section. **Call that set the filtered set of `sec-filtering`**
(`prose/A.md` D1): one object introduced twice as new, 585 lines apart, with no
cross-reference either way. **Name the assessment once, in the earliest section
that uses it, and refer back** (`prose/A.md` D2): it appears under four indefinite
descriptions across three sections, and the dependence travels with the second of
the four, which is what makes the first defect possible.

**Trap.** **The inference that the comparison therefore favours a catalogue of
its own making was declined** as this project's judgement and stays in CAT-332's
note; the chapter owns it in its own voice or leaves it unwritten. The 2.74 and
3.27 multipliers have no stated perturbation behind them, so they are a direction
and not a measured penalty. CAT-357's experiment struck entries from a spike-in
annotation on purpose, so it prices filling a deliberate gap and not holding
models the sample lacks, and its two arms measure different things. CAT-332
carries a count and no share, so its 470 genes may not be called a majority.
CAT-496 is route-only. **The second definite "the consortium" in the chapter is
in this section** ("given an annotation the consortium calls inaccurate"), still
before the exercise is named, so it takes the same repair as `sec-curation-audit`
(`prose/A.md` D3). Chapter 5 owns apportioning.

### 27. `sec-what-novel-means` — Novel means absent from one chosen reference — MOVED

**Argues.** Novel is not a property of a transcript but a relation between a
transcript and the one reference it was scored against: one individual's
assemblies, unchanged, score 26.7 per cent novel against one release and 42.86
against another, and rescoring against a thousand long-read transcriptomes
instead of a reference release cuts the apparent fraction by an order of
magnitude. **And the catalogue is partly a property of the instrument too**:
three platforms on one person's RNA gave 33,920, 25,061 and 31,426 transcripts
and only 8,010 that all three of them found, so no platform contributed as much
as a third of its own output to the shared set, and the largest contributed less
than a quarter.

**CORRECTED 2026-12-05.** This line said "two of the three contributed less than
a quarter", which is false, and it contradicted this entry's own `Changes` line,
which had it right. The three shares are 23.6, 32.0 and 25.5 per cent, so one is
under a quarter and all three are under a third. A writer computed all three from
the record's four numbers and wrote the `Changes`-consistent version, marked as
the book's own division. **The arithmetic in an `Argues` line is not evidence;
the record's numbers are.**

**Records (9).** CAT-031 to CAT-033, CAT-273 to CAT-276, CAT-468, **CAT-515**.

**Budget 400.** Measured 330, plus 60 for the measurement half, plus 38 for
CAT-515, less 30 where four of six fractions go.

**Changes.** **This is the move all four reviews asked for and it is the single
best change in the revision.** The section was 31 of 38, arriving after about
3,700 words and eight sections each reporting a novel fraction against a
reference the reader had not been told was arbitrary, and the chapter noticed:
`sec-novel-fraction` closed by pointing *forward* to it, which is the sentence a
section writes when its claim has been put after it. Nothing in this section
depends on those eight: it is one preprint rescoring one individual's assemblies.
Moved to 27, before `sec-encode4`, those eight become instances of a stated claim
rather than a tour of catalogues, and the forward pointer becomes a
back-reference. It costs no words. **Add the measurement half** (`prose/A.md` C1),
with the arithmetic computed from the chapter's own four numbers — CAT-274's note
says "under a quarter of any one platform's output", which is false for two of
the three. **Lead with the 26.7 against 42.86 pair and let the other four
fractions go** (`coverage/R1.md` §3.9): six figures to two decimals where two
carry the whole argument. CAT-515 is new and closes the second half of writer
request 29.

**Trap.** **The duplicated 45.54 per cent is settled and is not a transcription
error.** Two reviews flagged it and the synthesis called it unresolved; the
source line was read whole twice, by a coverage reviewer and again by the
promotion pass, and it does give the same figure to two decimals for two of the
three platforms. The record matches the line. The chapter may call the
coincidence a likely error in that preprint **in its own voice**, stated as its
own judgement, or say nothing; it may not tidy it and it may not reproduce it
silently. **The caveat must travel with the trimmed pair as much as with the
six**: all the fractions were measured on assemblies guided by one of those two
references, so the comparison is not reference-free, and the source confirms it.
CAT-515 records that both published forms of the novel-fraction spread, 20 to 70
and up to 26 to 70 per cent, are that work's survey of other groups' figures and
not a measurement of its own; quote one with its line and do not average. No
study rescored one catalogue against a series of releases of one annotation,
which would be the cleanest version of this and does not exist. Read as a
preprint.

### 28. `sec-encode4` — The ENCODE4 long-read collection — UNCHANGED

**Argues.** The consortium collection that put a number on unannotated splice
chains across a tissue panel, and named the single-representative-transcript
assumption it was testing before it tested it.

**Records (10).** CAT-001 to CAT-003, CAT-005, CAT-006, CAT-224 to CAT-226,
CAT-465, CAT-466.

**Budget 385.** Measured 383. **Lift the section verbatim.** `prose/B.md` names
it among the places where a writer could most easily have widened a scope and
did not: it reproduces one record's double caveat on its panel denominator and
another's "those authors state them as less than 1.0 per cent" instead of doing
the division itself. `coverage/R2.md` §4.1 would cut it as a per-study novel
fraction that feeds no rule; `coverage/R1.md` does not, and I side with R1 — see
**What this plan decided against**.

**Trap.** Read as a preprint, and no journal version was found by a named
search, which the chapter may state only as a scoped negative with the search
named, because the absence is lead-only (writer request 21, and the conflict was
the old plan's). The panel figure differs between body and abstract in one paper;
the record follows the body and so must the prose. The end-correction step
created transcripts by splitting one exon-junction chain across several start and
end sites.

### 29. `sec-gtex-long-read` — Two counts for one GTEx survey — UNCHANGED

**Argues.** One long-read survey of GTEx material reports about 70,000
unannotated transcripts in its published abstract and 98,372 in its preprint,
which is the chapter's cleanest case of a count moving with the version cited.

**Records (10).** CAT-038, CAT-039, CAT-221 to CAT-223, CAT-227 to CAT-229,
CAT-278, CAT-478.

**Budget 345.** Measured 346. **Lift the section verbatim.** No review found a
defect, no new record lands here, no pointer to a cut section.

**Trap.** Name the version on every figure taken from this survey: the
preprint's figure must not appear under the journal DOI. The published abstract
states neither a detection threshold nor the annotation release the comparison
was made against. Nothing in either source gives the reciprocal of the one-way
recovery figure. The draft callout's claim that both long-read collections here
are preprints is wrong for this one, and the callout is being removed anyway.

### 30. `sec-novel-fraction` — Novel fractions across the catalogues — REVISED

**Argues.** Across a 30-tissue survey, a renal carcinoma assembly, a breast
cancer resource and a brain platform the novel share runs from a sixth to nearly
three fifths, and what moves it is depth, threshold, classifier and the release
each was scored against — which `sec-what-novel-means` has now measured.

**Records (12).** CAT-230, CAT-231, CAT-241, CAT-242, CAT-261, CAT-262,
CAT-279, CAT-444, CAT-463, CAT-469, CAT-477, CAT-480.

**Budget 380.** Measured 419, less 40.

**Changes.** **The closing forward pointer becomes a back-reference**, now that
the section it pointed at arrives first. **Trim one of the four per-study
fractions to a clause**: `coverage/R2.md` §4.1 is right that four studies are a
lot of apparatus for the conclusion that per-study numbers are not comparable,
and with the thesis now stated in front of them the census needs fewer
instances. **CAT-444 becomes route-only** (`coverage/R1.md` §3.8): an overlap
of five names between author lines of thirty-four and of seven is what a field
this size produces by itself, and it changes nothing about how either number
should be read.

**Trap.** No fraction may be stated without its release, its depth and its
threshold, and some sources supply none. CAT-242 is the sharpest result here, an
eight-point move from the classifier alone; compare the shares and do not give
their difference a figure, because that arithmetic is the paper's to do and it
did not. CAT-480 records that the brain platform's ten donors are all of one
ancestry.

### 31. `sec-reporting-choices` — A novel count is a reporting choice — UNCHANGED

**Argues.** One cortex survey observed 1,534 unannotated isoforms and reported
428, says it expects many of the rest to be real, and names the reference
release, the discovery tool and the depth as the reasons it reports so many fewer
than its predecessors.

**Records (13).** CAT-244 to CAT-252, CAT-456 to CAT-458, CAT-464.

**Budget 400.** Measured 398. **Lift the section verbatim.** No review found a
defect in it and no new record lands here.

**Trap.** CAT-456 is the section's spine and must not be softened into a
judgement that the discarded models were artefacts. The catalogue cannot contain
end-only novelty at all, because the tool was chosen for precision and cannot
report it, so its totals are not comparable with collections that can. CAT-248's
33.8 per cent is a rise in overlap and not an overlap. Writer requests 13, 15 and
16 — the discovery tool's name, which two catalogues the 69.4 per cent was
checked against, and the other factors on CAT-248's line — are promotable, cheap
and were not reached, so three facts a reader wants stay unavailable.

### 32. `sec-second-platform` — Second platforms and second donors — REVISED

**Argues.** ****CORRECTED 2026-12-05: this line opened "Nothing in this literature has been replicated", which this entry's own Trap forbids as a sentence the records can carry.** It is an absence over the whole literature and no line anchors it. The writer wrote the scoped version, that every reproduction figure here is a second look rather than a repeat of the work, and requested the wider one. Every reproduction figure in this section is a second look and not a repeat. What it has are
second looks at the same material**: another donor, another protocol run on the
same RNA, another platform over the same samples, or a bigger short-read cohort.
Where a study reports by structural class the rate falls as the structure gets
further from the annotation, which two resources show — one reporting 89, 62 and
41 per cent across three classes of one experiment at one cut-off, the other
publishing what its own curation rule cost by class. And one atlas readmitted
1,405 novel isoforms partly for appearing in two of six donors, which is the
same criterion as the reproducibility it then reports.

**Records (23).** CAT-035, CAT-036, CAT-232 to CAT-240, CAT-243, CAT-253 to
CAT-255, CAT-263, CAT-264, CAT-459, CAT-460, CAT-462, CAT-470, CAT-476,
**CAT-508**.

**Budget 520.** Measured 475 plus the absorbed 365, less 360 of cuts, plus 38
for CAT-508.

**Changes.** **`sec-curating-an-atlas` is cut and folded in**, which supplies the
by-class evidence this section's governing sentence was announcing without
(`prose/A.md` B3 and E). **Cut most of both sets of reproduction rates**
(`coverage/R1.md` §3.7, the clearest place in the chapter where a section prints
everything routed to it): between them the two sections report rates for five further
catalogues, and the generalisable result is one sentence this section already
states in its own opening. Keep the two cleanest number sets — the three rates
that share one experiment and one cut-off, and the by-class retention series,
because the atlas publishes what its own rule cost by class. **Two items inside
the absorbed section must survive the cut**: the flagged circularity above, and
the intron-chain recount, where 48,232 isoforms become 32,703 entries if the unit
is the intron chain, which is a genuine policy-over-measurement point about the
counting unit and should be promoted rather than cut. **Cut the
differential-expression result** (`coverage/R2.md` §5.8): how well disease fold
changes hold up from one cohort to another is a different question from what a
curation rule costs by structural class. **Cut the sentence naming a comparison
that paper was unable to run** (`coverage/R2.md` §5.3). CAT-508 is new and closes writer request 12, which was
LOAD-BEARING: the writer left a novel share out entirely rather than print it
without its release, so the largest single-donor atlas in the block appeared with
no novel share at all.

**Trap.** None of these is a second laboratory reproducing a catalogue; the
search for one found nothing, and the absence belongs to the book with the search
named rather than to a record. A second protocol on the same RNA must not be
described as independent replication. CAT-508's 78 per cent is over the whole
isoform set and not over the smaller subset a second donor's reads validated, and
the structural-category shares on its line are over the subset, so a chapter
meeting both could mix the denominators. The two platforms in the renal three-way
test differ on exactly the property the test turns on, and the direct-RNA
datasets were much shallower, so the under-40 per cent figure is a floor and not
a disagreement about what is real. Junction-level support is a much weaker event
than a whole transcript model reappearing. The size of the merged reference
behind the 366-sample quantification is caption-only and cannot be stated.

### 33. `sec-ancestry` — The annotation records who was sequenced — REVISED

**Argues.** In a cohort of 43 lymphoblastoid lines from eight populations,
transcripts found only in non-European samples were enriched for novel
structures, and mapping to personalised genomes recovered junctions the
reference had hidden behind alleles.

**Records (13).** CAT-043, CAT-044, CAT-265 to CAT-272, CAT-445, CAT-467,
**CAT-517**.

**Budget 515.** Measured 539, plus 38 for CAT-517, less 60 of trim; this was the
chapter's single largest overrun.

**Changes.** CAT-517 is new and closes writer request 17: those authors qualify
their own population-specific label on the line that defines it, because a
transcript counted as specific to one population may be present in the others at
levels too low for discovery to find. Without it the label reads as a statement
about populations rather than about detection. **CAT-445 becomes route-only.**
**Keep CAT-467**, which is a real dependence: 30 of the 43 donors come from one
reference project and six appear in the pangenome. **Fix the cross-reference
promise made from `sec-gencode-refseq`** (`prose/A.md` C3): that section says
this one prices European ancestry, and this one prices ancestry for catalogue
content and says of its central result that it is a direction of enrichment with
no effect size attached. The honest minimum is that the other section stops
saying "prices".

**Trap.** The reading that the label records the reach of the discovery step
rather than where a transcript exists is this project's and sits in CAT-517's
note. The robustness checks are in supplementary figures, so the claim is that
they were run and not what they returned, and that record's caption-only status
was never re-checked. CAT-271's third figure does not share a unit with the two
before it and is not a rise in them. CAT-267's spike-in floor, 5.5 per cent novel
splicing from sequencing error alone, belongs in any sentence that reads a small
novel fraction as biology. On CAT-467 the writer who met it found the novelty is
scored against one release and three catalogues while the panels in question are
genome and variant panels, and wrote the record's own narrower inference; that
was right and the narrow form is what to write.

### 34. `sec-nonhuman` — Catalogues outside human — REVISED

**Argues.** Cattle, chicken and manatee catalogues show the same shape at lower
depth, and the nearly tenfold difference in novelty between two of them is one
laboratory's two species with four candidate explanations and no measurement.
About a fifth of the loci in one reference went undetected across nineteen
tissues, which counts the annotation's unsupported half rather than the
transcriptome's new half, and is the firmest non-human figure the chapter holds.

**Records (12).** CAT-049, CAT-256 to CAT-260, CAT-335, CAT-336, CAT-447,
CAT-461, CAT-473, **CAT-510**.

**Budget 370.** Measured 401, less 80 for the cut paragraph, plus 38 for
CAT-510, plus 10 for the cross-reference.

**Changes.** **Cut the third paragraph to one fact** (`prose/A.md` B4): six
sentences, five unrelated facts, no claim holding them, and a sentence saying
"the two also run in opposite directions" whose nearest candidate antecedents are
two high percentages pointing the same way. Keep the one fact that bears on the
section's claim. CAT-510 is new and closes half of writer request 24, which was
LOAD-BEARING: **the long-read side of the manatee comparison is the reporting
authors' own annotation**, set in the first person against a public release
produced from short reads by the archive's own pipeline, so the comparison in
this section previously carried no dependence at all. **The other half was
already a claim**, CAT-495, which this plan routes to `sec-filtering` — **W10's
block, not this writer's**, so it is not in this writer's file. Cross-reference
`@sec-filtering` and restate nothing. The two facts it carries, that the long
reads benchmarked on were the consortium's and that five of eight authors are on
the consortium's line, belong to that section's subject and are stated there.

**Trap.** CAT-447 must be written and is one of the byline records that keeps its
place: five of the six names on the cattle catalogue are on the chicken one, so
this is not two independent results, and the authors' own four reasons for the
gap, including the possibility that one reference is simply the better one, are
offered as candidates. Matches counted completely or in part are not recovered
transcripts, and one of the two comparisons could not be made at all. CAT-335 and
CAT-336 are a reciprocal comparison in which the loci agree and the transcripts
do not, **and no record read here says why**, so the chapter may report the two
rates and must not supply a mechanism. Two records disagree about which study is PacBio and
the writer wrote neither platform, which was right.

### 35. `sec-outside-human` — Most of the tree has no catalogue — NEW

**Argues.** **Of the human catalogue this chapter asks who assembled it and by
which rules. Of every other species' catalogue it has been asking how much of an
assembly turned out to be new. The two are not the same question.** As of one
archive's own dataset pages in
December 2024, 1,101 of 9,651 metazoan and 169 of 1,913 flowering-plant
reference genomes carried an annotation, under half of the eukaryotic reference
genomes that archive hosts and under a fifth of all it holds. Getting into the
public pipeline has entry conditions — an assembly at chromosome level, and
RNA-seq already existing for the species — which bounds which groups can use the
resource at all; and the two centralised pipelines can reach only a small share
of what is already assembled, with their own authors not expecting one of them to
keep pace. The scale is set elsewhere: of roughly two million known species about
ten thousand eukaryotic genomes had been sequenced by the end of 2022, and the
programmes launched to sequence every one of them will be annotated on a small
share of the money and effort human annotation received.

**Records (6).** CAT-540 to CAT-543, CAT-551, CAT-552.

**Budget 235.** CAT-540, CAT-542, CAT-543, CAT-551 at 38; CAT-541 and CAT-552 at
20, each a bound stated as an inequality. Plus 40 for the book's own sentence.

**This section carries the one claim no record supports.** That the annotation
question changes shape outside human is **this project's judgement**, recorded as
lead 82, which is the third kind of note in SCHEMA's taxonomy and can never
become a claim. The facts on both sides are anchored: the human side is the first
half of this chapter, and the non-human side is this section and the next.
**Write it here, in the book's own voice, uncited, at the head of the section**,
and let `sec-what-a-reference-is-for` refer back to it rather than restate it.
It goes here and not in the close because the two halves of the contrast have to
be visible on the same page, and because the close already carries one
book's-voice judgement and a second there would compete with it. Writing it
behind any of these citations would attribute this project's reasoning to a
paper, which is the defect that has already produced a false citation on this
book.

**Trap.** **The entry conditions are one archive's requirement as these authors
report it**, not a policy document read here, and the data condition is that
RNA-seq *exist* for the species rather than that the submitter provide it. The
coverage counts were read off that archive's own pages on a stated date and are
not a published measurement. CAT-541's two figures are written as inequalities
and must stay that way. The programme's own targets and annotation policy were
not read; CAT-551 takes the goal from a third party's review, and that review's
forecast of future genome counts was deliberately not recorded (lead 86).

### 36. `sec-prediction-tools` — Lifted annotation cannot hold new splicing — NEW

**Argues.** Outside human the instrument bounds the catalogue. Of twelve
annotation configurations one benchmark assessed, seven returned protein-coding
gene annotations only, four returned transcripts without annotating coding
sequence, and one returned both; six of the twelve have the predictions of one
program at their core. For one of its six clades there was nothing to grade
against at all, because the available annotations were either unavailable or had
been produced by a tool under test, and elsewhere the benchmark used another
automatic annotation as an explicitly putative standard. **And the method that
recovered conserved orthologues best in every vertebrate but one recovers only
the splicing already present in the genome it copies from, so its own authors
call it the wrong instrument for anyone studying how splicing evolves.** That is
the chapter's thesis outside human: the rule that admits a transcript is the tool
that could see it.

**Records (8).** CAT-544 to CAT-550, CAT-572.

**Budget 270.** CAT-544, CAT-546 to CAT-549, CAT-572 at 38; CAT-545 and CAT-550
at 20.

**Trap.** **"Seven of twelve commonly used tools" is wrong and the reviews
carried it twice.** The twelve are method-and-evidence configurations, not twelve
programs: one pipeline appears three times, two others twice each for two
aligners. Seven of twelve is right about the configurations and wrong about the
software, and CAT-544 says configurations. **"No non-coding RNA and no
untranslated regions" is the authors' presumption from tool design**, stated as
one, and no measurement of missing non-coding RNA or untranslated regions appears
anywhere; CAT-546 records it as a presumption and the prose must too. CAT-572's
ranking is on one proteome-completeness measure in vertebrates and nothing
wider, so the superlative in the section's claim is scoped to that. The benchmark
covers six groups and twenty-one species, all animals or flowering plants: **no
fungus, protist or non-vascular plant is among them**, established by a
within-document search with the case spelled out (lead 84), so nothing here may
be carried to chapter 3's clades.

### 37. `sec-lrgasp` — LRGASP: length for structure, depth for abundance — REVISED

**Argues.** A pre-registered community exercise with scoring by non-submitters
found that read length and accuracy drive correct structures while depth drives
abundance, that pipeline-specific novelty dominates, and that the irreproducible
calls are frequently real. Where there was no truth it built four stand-ins — a
spike-in panel, an annotation, a hand-curated subset and simulated reads — each
with a limit the consortium states itself, and quantification tools disagreed by
a factor of five about how much of a *known* panel was present.

**Records (16).** CAT-024, CAT-025, CAT-027 to CAT-030, CAT-281 to CAT-289,
CAT-337.

**Budget 520.** Measured 376 plus the absorbed 293, less 120 of cuts, less 30 on
the detection rates.

**Changes.** **`sec-benchmark-truth` is cut and folded in** (`prose/A.md` B5 and
E): its argument is complete at the end of its first paragraph, its second
paragraph opens on a pronoun whose nearest plural antecedent is five sentences
back across a paragraph break, and after the cut it is about 200 words, at which
point it is this section's closing paragraphs rather than a section. **Keep the
one fact in it that argues** — the factor-of-five disagreement about a known
panel — and cut the rest. **Cut the control-panel detection rates**
(`coverage/R1.md` §3.5 and `coverage/R2.md` §5.3): the consortium accounts for
that rate by how little of the panel was there to begin with, so it says nothing
about whether a synthetic panel can stand in for a transcriptome, which is what
the passage is for. **Name the
exercise at its first use** (`prose/A.md` D3): "the consortium" is used
definitely 460 lines before this section names it, a different consortium has
already been introduced, and a third is named elsewhere. Fixing it costs one
clause in `sec-curation-audit`; see **What this plan decided against** for why
the section does not move instead.

**Trap.** The 100, 90 and 50 per cent validation rates have no group sizes
anywhere in the body text and must not be read as applying to all novel isoforms
reported, because validation rate tracked abundance; the whole target experiment
is `sec-validation`'s. The study design was published in advance but the
registered report is held abstract-only under the same title and cannot be cited
as a second work, so the pre-registration is stated from the results paper
itself. The spike-in annotation was known to the submitters whose tools were
scored on it, the consortium says the panel may be biased and cannot evaluate new
transcript predictions, and the long unspliced members measure end-site
variability rather than structure, so their precision is not comparable with the
spliced ones. CAT-337 is the dependence that stays, because the software
supplying the structural categories by which submissions were scored is the
exercise's own evaluation engine and shares five names with it. No second round
and no outside re-analysis exists; that absence cannot be anchored and belongs in
the book's voice with the search named.

### 38. `sec-outside-benchmarks` — Four answers to the absence of truth — REVISED

**Argues.** Four benchmarks answered the absence of truth differently, by hiding
isoforms from an annotation, by writing a simulator, by internal consistency
across mixtures and by proxy metrics — and **three of the four had a stake in the
comparison, two in what they ranked and one in the truth it was ranked against.**
Two of the twelve names on one of them are printed identically on the consortium
exercise's byline, so a benchmark offered beside that exercise is not independent
of it.

**Records (10).** CAT-294 to CAT-298, CAT-300, CAT-333, CAT-334, CAT-499,
**CAT-511**.

**Budget 420.** Measured 453, plus 38 for CAT-511, less 50 of byline, plus 20
for the counterweight, less 40 where CAT-299's design sentence moves to
`sec-quant-vs-id`.

**Changes.** **Fix the count the records contradict three times**
(`prose/A.md` A4). The section asserts that three of the four had a stake in what
they ranked; for one of the three, three records say none of the compared tools
is the authors' own, and its stake is in the *truth set*, which the section's own
next paragraph states correctly. Owning the truth a comparison is scored against
is the sharper dependence, so the corrected sentence says more. **Retitle the
section**: "Benchmarks outside the consortium" asserts an independence CAT-511
now denies for one of the four, and the heading was a claim no record supported.
CAT-511 is new and closes writer request 25, which was LOAD-BEARING and which
that writer called the sharpest version of the section's point. **State both
halves of the platform comparison's dependence or neither** (`prose/A.md` A5b):
the record's note instructs it, the mitigation is still note-only, and the
cheapest honest fix keeps the affiliation sentence and adds that the higher
correlation went to the other platform, which the chapter already has in claim
form two sentences earlier and never connects. **Unjoin the stake from the
competing-interests declaration** (`prose/A.md` A6): putting "names those two
among the best" and "declares no competing interests" in one sentence joined by
"and" is the only place in the chapter where a dependence is delivered by
implication, and implication is worse than silence. The same fact is not
insinuation in `sec-gencode-refseq`, where it sits in a list of byline facts and
the paragraph then states what the chapter concludes and whose step that is.
**Attach the stake to the arm the chapter reports**: the stake as written
qualifies a differential-expression ranking the chapter never reports, while
CAT-298's claim carries a stake bearing on the detection arm it does report.
**CAT-299 moves to `sec-quant-vs-id`, and with it the sentence introducing the
simulator.** That is the routing half of `prose/A.md` D2: the paper appears under
four indefinite descriptions across three sections, and naming it once at its
first use means naming it in the earlier section. This section keeps CAT-300 for
that paper's experimental arm, where the truth is not known, and CAT-302 for the
browser re-inspection, and **refers back to `@sec-quant-vs-id` for the simulator
rather than introducing it again.** The corrected count sentence then points
there for the one stake that is in a truth set rather than in a ranked tool.

**Trap.** **Do not write that the winner is not an author's tool**: that is
note-only, and it also names the wrong arm, because the chapter reports recovery
of the removed isoforms, where two other tools led. **A third name pairing on
CAT-511's byline was checked and rejected** as a surname match only, which the
request's count did not mention; the note records the rejection so nobody
re-derives it, and the asterisk convention on that line is not explained, so the
claim says only that the name is marked. CAT-297 and CAT-334 are both statements
that no endogenous truth was available and what each put in its place differs, so
do not merge them. One of these papers was only partly read; one was read as a
preprint and should be re-checked against the journal version.

### 39. `sec-tool-disagreement` — Pipelines report different novel isoforms — REVISED

**Argues.** On identical data, tools differ by up to two orders of magnitude in
how many isoforms they report, the most frequent intron chain is the one a single
pipeline found, and the disagreement sits at whole intron chains rather than at
genes or junctions.

**Records (12).** CAT-301, CAT-302, CAT-304 to CAT-308, CAT-329, CAT-330,
CAT-490, CAT-497, CAT-502.

**Budget 430.** Measured 406, plus 25 for two cross-references.

**Changes.** **Cross-reference `sec-filtering` for what became of the middle
output** (`prose/A.md` D1 and A3), and **refer back to the named assessment**
rather than introducing it a third time under a third indefinite description
(`prose/A.md` D2).

**Trap.** **The dependence `prose/A.md` A3 asks for cannot be written.** CAT-308's
note says the group reporting the three-way spread took the middle of the three
outputs as the starting point for its own filter, so the comparison is not an
independent one — and that fact is note-only. The old plan routed CAT-308 as an
antecedent for three records in `sec-filtering` and no record qualifies CAT-308
itself. It was not promoted. **Leave it out.** The cross-reference above is the
most the chapter may say, and whether the roughly 16,000-transcript output here
and `sec-filtering`'s 16,104-transcript transcriptome are one object is an
inference from that same note and must be asked of research rather than written.
A pipeline in the consortium's counting is a submission, a pairing of library
preparation with platform, and not a tool, so a structure reported by one of 47
pipelines may have been reported by that same tool on other data. CAT-490 keeps
its place: the exercise invited the tool developers, and the developers of seven
cited tools are on its own author line. CAT-497 keeps its place: that platform
benchmark shares its first and last authors with the tool paper for one of the
quantifiers it tests. CAT-330's orthogonal assay sided with the long reads on 13
shortlisted genes, which is a selected set. Chapter 5 owns how isoforms are
identified.

### 40. `sec-filtering` — SQANTI filters as an inclusion rule — REVISED

**Argues.** A transcript-level filter is an inclusion policy with published
costs: it removes a quarter of a transcriptome, shifts its structural
composition, excludes whole genes, and is trained on labels taken from the
annotation it was built to extend.

**Records (15).** CAT-309 to CAT-319, CAT-484 to CAT-486, CAT-495.

**Budget 515.** Measured 500, plus 15.

**Changes.** **CAT-495 stays here and is stated here**, not in `sec-nonhuman`,
which also needs it: this is where the study that reuses the consortium's data is
already the subject, and its own dependence for the manatee comparison is now
CAT-510. **The two sections are in different writers' blocks**, W10 and W9, so
`sec-nonhuman` cross-references this section and neither writer restates the
other. **W10's writer must therefore state CAT-495 in full**, because W9's
pointer resolves to nothing otherwise. **CAT-486 becomes route-only** (`coverage/R1.md` §3.8): three shared names
between a tool paper and the consortium do work that CAT-484 and CAT-485 already
do better, and the old plan's own traps separated them cleanly.

**Trap.** CAT-310 is the circularity and it is the section's point: full splice
matches were the positive set and non-canonical novel transcripts the negative,
and the authors call that both a best guess and their ground truth on one line.
The 99.54 and 82.41 per cent are a held-out label set and a PCR set, not two
readings of one accuracy. No source says how many PCR-confirmed transcripts a
standard filter discards, so the section can price what a filter removes and what
it buys, not what it loses. CAT-315's protein-match rule may not be attributed to
a named database. Five promotable sub-items from writer request 19 were not
reached: one annotation release, a calibration by withholding one chromosome, a
"not entered by their developers" clause, a no-distinguishable-region bound, and
a two-author tie between a filter and a classifier group. Chapter 5 owns artefact
biology and internal priming.

### 41. `sec-validation` — Novel isoforms taken to PCR — REVISED

**Argues.** The validation experiments behind this chapter's novel-isoform rates
chose their targets deliberately rather than at random, and the rates fall with
structural novelty and rise with abundance. **A set assembled partly because the
pipelines already agreed is a weak place to read a rate.**

**Records (8).** CAT-321, CAT-322, CAT-324 to CAT-328, CAT-501.

**Budget 290.** Measured 307, less 40 of apparatus, plus 25 to flag two
inconsistencies.

**Changes.** **Cut the apparatus and keep the finding**
(`coverage/R2.md` §5.10): the counts of primers and of predictions, and the two
steps it takes to work out how that gene set was put together, are scaffolding
under a closing sentence that is the section's finding and a good one. **Flag the two
record-level inconsistencies the section currently prints and lets stand**
(`prose/B.md` findings 17 and 18): four class counts that sum to 68 beside a
stated total of 67, inherited from one record; and seven genes picked by eye in
one record beside two plus six with a reason for each in another, which is eight.
Both records say what the chapter says and they disagree with each other. The
chapter's house move is to name the discrepancy, not to pick.

**Trap.** No validation rate here is a population rate: targets were binned by
detection frequency and prioritised for abundance and for distinguishable
sequence, the second set was stratified to span structural categories so its
class proportions bear no relation to the transcriptome's, and one gene set was
picked partly because a single isoform had been called consistently. The
fifteen-of-thirty figure is this book's own arithmetic and the record says so; do
not attribute it. CAT-326's two gene sets are described in opposite terms and
must not be merged, and that conflict is genuinely unresolved in the source.

### 42. `sec-what-a-reference-is-for` — What a reference annotation is for — REVISED

**Argues.** The question the counts leave behind: the uses conflict, so the
field's own answer is either a reference per use or one maximally inclusive set
that is maximally labelled, and this chapter has to say which of those its
evidence supports. **It cannot, and the reason is the chapter's fourth
argument.** Most of the comparisons this literature rests on are not independent
of the things compared — a group scoring its own product, a benchmark whose
winning annotation ships inside the benchmarkers' own software, a cohort drawn
most of whose donors sit in the reference genome and variant panels, a
classifier trained on labels taken from the annotation it extends, a recount
putting one of three catalogues in agreement with the other two at 99.5 per cent
that was made by a group contributing to it. Of the chapter's
head-to-head comparisons of two reference annotations, one has an address block
naming neither project. **So nothing in this field arbitrates**, which is why the
closing choice cannot be settled on the evidence read here.

**Records (7).** CAT-046, CAT-047, CAT-277, CAT-386, CAT-387, CAT-443, CAT-492.

**Budget 480.** Measured 315, plus 130 for the general claim, plus 20 for the
disclosure, plus 15 for the pointer repair.

**Changes.** **This is where the chapter's fourth argument is finally stated, and
it is stated here only** (`prose/A.md` A11). About 47 sentences and 970 words of
careful, anchored, correctly scoped provenance work currently read as a nervous
habit rather than as evidence, because no sentence anywhere says what the 47
amount to; the old plan called that "not optional" and it did not happen. The new
paragraph states the pattern, names the shapes, names the comparison that stood
apart, and draws the consequence — and that last step is what the close currently
asserts without support. **Disclose the framing review's dependence here, and
make this the first place the chapter meets it** (`prose/A.md` A10 and D8): the
opening currently cites it for the chapter's framing with no qualification and
repeats its load-bearing clause verbatim 1,480 lines before that qualification
arrives. A bookend should return changed. **Name the arm each pointer answers**
(`prose/A.md` A8): the summation sends the reader to a section whose first and
larger half prices the opposite error, with nothing telling them which arm
answers the question, and in the sentence that tells a reader what the chapter
measured that is where a misrouted pointer does the most damage. **State the
standing of the one disinterested comparison** (`prose/A.md` A9), in
`sec-variant-annotation` and referenced here: the chapter has one head-to-head
annotation comparison whose address block names neither project, and it reports
it in the register of a disclosure with a disclaimer attached. If every
comparison is compromised the argument is a mood; it becomes an argument only if
the chapter can point to one that is not.

**Trap.** **Write the narrow version of that last claim.** "The only comparison
in the chapter" is not checkable: another comparison of three gene models has no
stake recorded, and one record's note bars ranking records by freedom from stake.
The claim the records carry is that of the chapter's head-to-head comparisons of
*two reference annotations*, this is the one whose authors built neither.
CAT-047's claim that a comprehensive set degrades isoform-level quantification is
a hedged sentence in a Perspective with no measurement behind it; the
measurements do not line up as one score, so no sentence here may tally them.
**The closing judgement is the book's own and must be written as the book's**,
not smuggled in behind a citation. Refer back to `sec-outside-human` for the
non-human half rather than restating it.

### The opening — REVISED

**Budget 170**, from 52 measured. **Three changes, all from `prose/A.md` D9.**
The current two sentences do not state the chapter's thesis, do not mention the
chapter's fourth argument, and hand the framing straight to a cited source whose
dependence is disclosed 1,480 lines later. Of everything in that review this is
the cheapest fix with the largest effect, because the chapter's four consequences
are all in the plan in publishable form and none of them is in the chapter's
opening.

Write about 170 words on a catalogue as an editorial product, stating the four
consequences at the head of this plan in the book's own voice. **Do not cite the
framing review here**: let the opening pose the question in the book's voice and
let `sec-what-a-reference-is-for` be where that Perspective is first met, with
its dependence attached. **Do not state the independence claim here either** —
see **What this plan decided against**. Do not write an introduction.

---

## The dependence records, one by one

Every record below states a shared author line, a single laboratory, shared
input data, or a group defining, recommending or evaluating its own product.
**KEEP** means the prose states it, in one clause, with its consequence named.
**ROUTE-ONLY** means the record stays in the writer's file as context and **no
sentence states it**; it is there so a writer can see what was weighed.

The rule, from `coverage/R1.md` §3.8 and `coverage/R2.md` §4.3, in four parts.
Keep a group defining, recommending or evaluating its own product. Keep a shared
input or a shared tool **wherever the input or the tool is the thing being
measured**. Keep a cohort or a benchmark that is not independent of the panel it
is scored against. And keep a byline overlap **only where the two papers stand
in a measuring relation** — one scores the other's product, or the chapter uses
the two as separate lines of evidence — and drop it where they are two papers
neither of which measures the other, however many names they share. Two groups do the annotation for
human and the same handful of laboratories sit on most of the author lines that
matter, so an overlap between any two of them is close to the base rate, and the
base rate tells a reader nothing about the number printed beside it.

| record | section | | consequence named in the prose |
|---|---|---|---|
| CAT-337 | `sec-lrgasp` | KEEP | the exercise's own evaluation engine supplied the categories the submissions were scored by |
| CAT-401 | `sec-clinical-coverage` | KEEP | the paper says in its own introduction that these authors built one of the two rules it compares |
| CAT-402 | `sec-appris` | KEEP | the benchmark's introduction recalls its authors' own earlier result putting the winning rule first |
| CAT-403 | `sec-appris` | ROUTE-ONLY | byline and addresses; CAT-512 carries the consequence |
| CAT-404 | `sec-clinical-coverage` | ROUTE-ONLY | byline and addresses; CAT-401 and CAT-425 carry the consequence |
| CAT-407 | `sec-gencode-refseq` | ROUTE-ONLY | eleven names, four addresses, no competing interests; CAT-411 and CAT-498 carry the consequence |
| CAT-408 | `sec-variant-annotation` | KEEP | the comparison recommends in the first person which of the compared sets to use for what |
| CAT-411 | `sec-gencode-refseq` | KEEP | the set under test is what comes out of merging the evaluating project's own curation and pipeline |
| CAT-412 | `sec-mane` | ROUTE-ONLY | byline of that project's own report |
| CAT-413 | `sec-mane` | KEEP | the paper defining the set and reporting its coverage is by the two bodies that own it |
| CAT-414 | `sec-mane` | ROUTE-ONLY | fifteen names, one address; CAT-415 carries the consequence |
| CAT-415 | `sec-mane` | KEEP | the document supplying the lower coverage figure also passes on the recommendation to use the set |
| CAT-420 | `sec-variant-annotation` | KEEP | **stated positively**: of the chapter's head-to-head comparisons of two reference annotations, this is the one whose address block names neither project |
| CAT-421 | `sec-annotation-growth` | ROUTE-ONLY | single-university byline, no consequence stated; the "built none of what they counted" reading is note-only |
| CAT-422 | `sec-churn` | KEEP | the expression half is a re-reading of another group's long-read data, not an independent dataset |
| CAT-425 | `sec-clinical-coverage` | KEEP | closes by recommending the two sets it tested, one of them its authors' own, and says neither was built apart from the annotation |
| CAT-426 | `sec-conventions` | KEEP | the verdict on two reconciliation projects is delivered in the first person by the people who built them |
| CAT-441 | `sec-curation-audit` | KEEP | the standard the curators' verdicts were scored against was built by the judged project's own staff |
| CAT-442 | `sec-curation-audit` | ROUTE-ONLY | eleven shared names; CAT-441 is the part to keep |
| CAT-443 | `sec-what-a-reference-is-for` | KEEP | the chapter's framing review is not written by outside observers |
| CAT-444 | `sec-novel-fraction` | ROUTE-ONLY | five shared names between author lines of thirty-four and seven |
| CAT-445 | `sec-ancestry` | ROUTE-ONLY | five of ten names |
| CAT-446 | `sec-egasp` | ROUTE-ONLY | four shared names |
| CAT-447 | `sec-nonhuman` | KEEP | the tenfold novelty difference is between one laboratory's two species, so it is not two independent results |
| CAT-453 | `sec-per-gene-counts` | KEEP | two of the three catalogues take the third's cDNA as pipeline input, so the three-way agreement is not corroboration |
| CAT-467 | `sec-ancestry` | KEEP | 30 of 43 donors come from one reference project and six from the pangenome |
| CAT-471 | `sec-reads-astray` | KEEP | the winning annotation ships as the default of the toolkit the benchmark ran in |
| CAT-472 | `sec-gencode-refseq` | KEEP | the exome arm was captured with a kit designed against one of the two sets under test |
| CAT-481 | `sec-which-annotation` | KEEP | the simulator defining the experiment's truth is credited to two names on its own byline, and one compared method ships under that simulator's name |
| CAT-483 | `sec-surplus-models` | KEEP | the over-annotation result is a tool's assessment of itself with no comparator in the text |
| CAT-484 | `sec-filtering` | KEEP | the comparison sets the evaluating group's own trained model against rules from the prior literature |
| CAT-485 | `sec-filtering` | KEEP | both read types come from one preparation, and the pipeline whose artefacts the filter removes produced the long reads |
| CAT-486 | `sec-filtering` | ROUTE-ONLY | three shared names; CAT-484 and CAT-485 do the work |
| CAT-487 | `sec-reads-astray` | KEEP | the aligner, the counter and the winning annotation all trace to two of three names — **bounded by CAT-506** |
| CAT-488 | `sec-what-counts-as-noise` | KEEP | the justification for the exclusion rule opens by citing the same authors' own noise measurement |
| CAT-489 | `sec-surplus-models` | KEEP | one of the three tools compared is credited to the reporting authors |
| CAT-490 | `sec-tool-disagreement` | KEEP | the exercise invited the tool developers, and seven cited tools have an author on its own line |
| CAT-491 | `sec-quant-vs-id` | KEEP | one multiplier crosses the line between submitted work and the organisers' own control and the other does not |
| CAT-493 | `sec-which-annotation` | KEEP | both edited arms are the reporting authors' own edits to their own transcript set |
| CAT-494 | `sec-which-annotation` | KEEP | the paper introduces one of the methods it compares as its own contribution |
| CAT-495 | `sec-filtering` | KEEP | the long reads it benchmarks on were generated by the consortium whose byline holds five of its eight authors |
| CAT-496 | `sec-quant-vs-id` | ROUTE-ONLY | four shared names; CAT-509 carries the consequence for that section |
| CAT-497 | `sec-tool-disagreement` | KEEP | the benchmark shares its first and last authors with the tool paper for one of the quantifiers it tests |
| CAT-498 | `sec-gencode-refseq` | KEEP | the framing review shares an author with the evidence, and the evidence cites the catalogue it assesses to its own authors' work |
| CAT-499 | `sec-outside-benchmarks` | KEEP | the affiliation block includes the manufacturer of one compared platform — **and the higher correlation went to the other platform** |
| CAT-507 | `sec-reads-astray` | KEEP | two of four names are the entire byline of the evaluation this section's other half rests on, so the two results are not independent lines of evidence |
| CAT-509 | `sec-quant-vs-id` | KEEP | the smaller of the two references in the comparison was built by the reporting authors with their own tool |
| CAT-510 | `sec-nonhuman` | KEEP | the long-read side of the comparison is the reporting authors' own annotation |
| CAT-511 | `sec-outside-benchmarks` | KEEP | two of twelve names are on the consortium exercise's byline, so a benchmark offered beside it is not independent of it |
| CAT-512 | `sec-appris` | KEEP | three of five names are printed identically on the byline of the catalogue's own report, read two sections away |
| CAT-571 | `sec-readthrough` | KEEP | names the group and its funder, as the premise CAT-573 corrects |
| CAT-573 | `sec-readthrough` | KEEP | the recount reporting that one catalogue agrees with the other two at 99.5 per cent was made by a group the other project's own status paper places inside it |
| CAT-574 | `sec-readthrough` | KEEP | the recount scores through a resource that the same line says feeds the reconciliation it is measuring |

**53 records, 12 route-only and 41 kept.** Each kept one becomes a single
clause. On the reviews' own census of 47 sentences and about 970 words, dropping
the twelve removes roughly 250, and compressing the eight or so survivors that
currently run to two or three sentences removes roughly 200 more, so the
provenance material lands near 520 words plus the 130-word paragraph in the
close. **Those are estimates, not measurements**: the 47 and the 970 are a
regex count checked by eye, which `prose/A.md` says to treat as approximate. **Every byline inference is marked kind 3 inside its own
record's note**: the claim states the printed strings, and that a repeated name
string is one person is this project's step, which the chapter takes in its own
voice and never behind a citation.

---

## Rewrite or lift

Unchanged prose should not be rewritten and risk new defects. Three values.

- **LIFT** — copy the section across verbatim. Checked: no pointer to a cut
  identifier, no forward wording about `sec-what-novel-means`, no indefinite
  "the consortium" before the exercise is named, no new record routed to it, no
  review defect against it.
- **PATCH** — copy the section across and apply only the edits its entry names.
  **Do not re-draft a patched section.** The reviews read all 420 sentences
  against the records and the sentences they did not name held up.
- **REWRITE** — draft from the records. Either the section is new, or it absorbs
  another, or its argument changes.

| section | | why |
|---|---|---|
| `sec-biotypes` | LIFT | no defect, no new record |
| `sec-encode4` | LIFT | praised by `prose/B.md`; no defect, no new record |
| `sec-gtex-long-read` | LIFT | no defect, no new record |
| `sec-reporting-choices` | LIFT | no defect, no new record |
| `sec-per-gene-counts` | PATCH | one new record, one back-reference |
| `sec-what-counts-as-noise` | PATCH | one new record, two scope fixes |
| `sec-admission-rules` | PATCH | one sentence cut |
| `sec-translation-evidence` | PATCH | one denominator, one cut |
| `sec-gencode` | PATCH | one absence cut |
| `sec-annotation-growth` | PATCH | one new record, one absence narrowed |
| `sec-churn` | PATCH | two cuts, two joins |
| `sec-variant-annotation` | PATCH | one cut, two sentence repairs, one scope added |
| `sec-conventions` | PATCH | one topic sentence, one baseline, one clause restored |
| `sec-appris` | PATCH | one new record, one hedge deleted, settled finding moved forward |
| `sec-clinical-coverage` | PATCH | one new record, one pointer repair |
| `sec-egasp` | PATCH | two scope repairs, one reorder, one cut |
| `sec-curation-audit` | PATCH | one new record, absence narrowed, one cut |
| `sec-reads-astray` | PATCH | two new records, two cuts |
| `sec-surplus-models` | PATCH | paragraphing and one new sentence |
| `sec-quant-vs-id` | PATCH | one new record, one scope clause, two cross-references |
| `sec-what-novel-means` | PATCH | moved whole; one addition, one trim |
| `sec-novel-fraction` | PATCH | pointer reversed, one fraction trimmed |
| `sec-ancestry` | PATCH | one new record, one trim |
| `sec-nonhuman` | PATCH | one paragraph cut, one new record |
| `sec-outside-benchmarks` | PATCH | one new record, one count fixed, two sentences unjoined |
| `sec-tool-disagreement` | PATCH | two cross-references |
| `sec-filtering` | PATCH | one record gains a second consumer |
| `sec-validation` | PATCH | one cut, two flags |
| `sec-gencode-refseq` | REWRITE | new opening on the arrangement; three passages cut |
| `sec-mane` | REWRITE | absorbs a cut section as two sentences |
| `sec-which-annotation` | REWRITE | absorbs a cut section; the argument changes |
| `sec-second-platform` | REWRITE | absorbs a cut section and most of both is cut |
| `sec-lrgasp` | REWRITE | absorbs a cut section after cuts |
| `sec-what-a-reference-is-for` | REWRITE | the chapter's fourth argument lands here |
| the opening | REWRITE | triples in length and changes job |
| the eight NEW sections | REWRITE | no prose exists |

**One check every patched or rewritten section needs**, because four sections are
cut, one moves four places and three absorb a neighbour: grep the section's body
for `above`, `below`, `earlier`, `later`, `previous` and `next`, and for every
`@sec-` pointer, and confirm each still resolves. A sweep of the current chapter
finds most uses are thresholds ("above 1 TPM") or ordinary adjectives
("already-annotated") and are safe, and three are positional and are not:
`sec-nonhuman`'s "different thing from the 61 per cent above", whose antecedent
sits in the paragraph `prose/A.md` B4 cuts; and one sentence each in
`sec-isoform-count` and `sec-which-annotation`, which the merge puts in a new
neighbourhood.

**Of 42 sections, 14 are rewritten, 24 patched and 4 lifted** — and 8 of the 14
are new, so only 6 existing sections are re-drafted. **About 11,400 words of the
current 15,121 sit in sections that are patched or lifted**, and a patched
section's named edits touch a few sentences each. That is the point of the
table: the reviews read all 420 sentences, and most of them held.

---

## Records routed out of chapter 9

**Two records leave: CAT-553 and CAT-554.** They are routed to
`sec-routed-elsewhere`, which is in the `OUT` group of `routes2.json` so that
`writer_input.py` reaches full id coverage and emits them in a hand-off file
rather than in any writer's. **No writer is dispatched on them and no chapter 9
sentence may use them.** The routing itself is lead 83, which `routes2.json`
attaches to that section and to `sec-prediction-tools`.

- **CAT-553** — the transcript classes a perspective names as still needing a
  human curator: short, intronless, antisense, chimeric, poorly conserved,
  pseudogenes, and its argument that community curation stops errors in
  automatic predictions propagating across genomes.
- **CAT-554** — that perspective's explicit sampling proposal, four tiers from
  about 300 eukaryotic classes down to about 200,000 genera.

Both are about **how to annotate the rest of the tree**, which is chapters 2 and
3's subject, not about a catalogue as an editorial product. Neither chapter's
research file holds a record from any of the four documents read for this block,
and neither mentions any of the four annotation tools or the large-scale
sequencing programme by name. CAT-553 is the one I would reclaim if
`sec-outside-human` reads thin.

**Six more should be copied to chapters 2 and 3 as well as staying here**, which
is declared duplication and not a move: **CAT-549** and **CAT-572** (lead 83
calls CAT-549 the most valuable record in its block, because it is the
mechanical reason a non-human isoform catalogue built by annotation transfer
cannot hold a lineage-specific isoform), and **CAT-540** to **CAT-543**,
**CAT-551**, **CAT-552**, which serve all three chapters. CAT-549 and CAT-572
stay here because CAT-572's claim is anaphoric on CAT-549 and because together
they are the chapter's own thesis stated about a tool: the rule that admits a
transcript is the instrument that could see it. Lead 84 travels with them, since
the benchmark they come from scored no fungus, protist or non-vascular plant.

---

## What this plan decided against

1. **Stating the independence claim twice.** `prose/A.md` A11 asks for it in the
   opening and again in the close. The author's instruction is to state it once.
   It is stated once, in `sec-what-a-reference-is-for`, where the consequence is
   drawn, and the opening states the chapter's four consequences without it. The
   surviving dependence clauses each carry their own consequence locally, so
   they do not need an advance frame; what made them read as a tic was the
   absence of the general claim anywhere, not its absence from the opening.
2. **Merging the five downstream sections into two.** `prose/A.md` B1 and E ask
   for two, split at what the annotation costs against why none of it settles.
   The seam is right and the plan uses it; the count is not. Those sections now
   hold 46 records, so two sections would run near 780 words each, above anything
   in the chapter, and the merge's purpose was readability. The plan cuts one
   heading, not three: `sec-isoform-count` folds into `sec-which-annotation`,
   which is where its announced claim finally gets its evidence
   (`prose/A.md` B2), and the two one-paragraph sections are paragraphed and
   given arguments they can develop. Three of the four identifiers are
   cross-referenced from elsewhere in the chapter, which is a second reason not
   to dissolve them.
3. **Moving `sec-lrgasp` earlier.** `prose/A.md` E suggests it, on the ground
   that an arbitration arriving at section 32 cannot arbitrate the
   thirty-one sections before it. It would separate the exercise from the four
   benchmark sections that read it and from `sec-filtering` and `sec-validation`,
   which hold its filter and its target experiment. The defect it would fix —
   "the consortium" used definitely 460 lines before the exercise is named, with
   a different consortium already introduced — is fixed by naming the exercise at
   first use, which costs one clause.
4. **Cutting `sec-encode4`, `sec-gtex-long-read` and `sec-benchmark-truth` as
   per-study material that feeds no rule.** `coverage/R2.md` §4.1 lists twelve
   sections as answering a different question from the chapter's.
   `coverage/R1.md` keeps two of the three and praises the first; `prose/B.md`
   names `sec-encode4` among the places a writer could most easily have widened a
   scope and did not. Where the two coverage reviews disagree about a section's
   value I kept it. `sec-benchmark-truth` is folded rather than cut, which is
   `prose/A.md`'s version of the same judgement.
5. **The "designed redundancy" reading of why two annotations exist.** The
   synthesis calls it the single most consequential thing in any of the four
   reviews. `gaps/TREE-REPORT.md` verified the sentence and found it narrower on
   four counts, all of them in `sec-gencode-refseq`'s trap. The plan writes the
   narrower finding.
6. **The inference that a transcript missing from a frozen release becomes a
   reported somatic variant, cited to the device approval.** Four intervening
   steps, all on lines that were read, and the device's entire splice output is
   one variant in one gene. The chapter may argue it in its own voice; the plan
   forbids attributing it to that document.
7. **Expression-aware annotation, and a worked single locus.** These are
   `coverage/R1.md`'s top two priorities: the proportion-expressed metric, which
   checks the annotation against how much of a gene's output a variant would
   actually touch, and answers the question `sec-clinical-coverage` raises and
   then leaves open; and one gene
   where three catalogues' policies are visible side by side without any
   statistics. **Neither has a single claim record.** The locus figures sit in a
   lead, unverified, and are one catalogue's recount of two others. They are
   research requests for a further gap pass, not revision items, and the chapter
   still names no gene anywhere — which is the largest thing this revision does
   not fix.
8. **The published counter-verdict on transcriptional noise.** `coverage/R1.md`
   §1.7 is right that the chapter presents one group's noise filter as the
   field's only position, and that the other side sits in a paper the chapter
   cites 21 times. No record carries it. A research request.
9. **Applying the byline rule to CAT-507, CAT-511 and CAT-512 as well.** All
   three are byline overlaps of exactly the shape this plan drops in CAT-444,
   CAT-446 and CAT-486, and all three were load-bearing writer requests that the
   promotion pass answered. They are kept and the other three are not, on the
   fourth part of the rule above: each of the three kept ones puts a paper beside
   a paper it measures, or beside a result the chapter uses as separate evidence,
   and names the figure the overlap bears on. The three dropped ones put two
   papers side by side where neither measures the other, and the own-work
   relation that matters in each case is already carried by a stronger record —
   CAT-202 for the assessment, CAT-337 for the scoring engine, CAT-273 for the
   two long-read catalogues. **Where `coverage/R1.md` §3.8 and a writer's
   load-bearing request disagreed about a byline record, the request won**,
   because the request names the number the overlap bears on and R1 was counting
   sentences.
10. **Promoting the two remaining note-only dependences by writing them from the
   reviewers' quotes.** `prose/A.md` A3 and A7 both name a fix that cannot be
   written: this project has already recorded that a fix drafted from a
   reviewer's quotation of a source puts that source's wording into the record,
   where nothing downstream is looking for it. Both stay unwritten. See below.

---

## Antecedents in another writer's file

`writer_input.py` groups a file by topic and shows no section boundaries, so a
writer cannot see which record an anaphor points at, and a record can live in
only one section. Where this revision makes one section depend on a record in
another writer's file, the pairing is named here. **Write a cross-reference, not
a restatement**, and if the pointer cannot be made to resolve, say so in the
hand-back rather than inventing the fact.

| the section | needs | which is in | owned by |
|---|---|---|---|
| `sec-nonhuman` (W9) | CAT-495, the authorship half of the manatee comparison | `sec-filtering` | W10 |
| `sec-outside-benchmarks` (W9) | CAT-299, the simulator design | `sec-quant-vs-id` | W7 |
| `sec-variant-annotation` (W3) | CAT-106, CAT-426, the twenty-year reconciliation lineage | `sec-conventions` | W4 |
| `sec-what-a-reference-is-for` (W10) | CAT-420's positive standing | `sec-variant-annotation` | W3 |
| `sec-what-a-reference-is-for` (W10) | the book's-voice tree-of-life sentence | `sec-outside-human` | W9 |
| `sec-churn` (W2) | CAT-038, CAT-039, the long-read data CAT-422 re-reads | `sec-gtex-long-read` | W7 |
| `sec-curation-audit` (W6) | CAT-321, CAT-324, the target-selection experiment | `sec-validation` | W10 |
| `sec-tool-disagreement` (W10) | CAT-309 to CAT-312, what became of the middle output | `sec-filtering` | W10, same writer |
| `sec-admission-rules` (W1) | CAT-208, the model share | `sec-gencode-refseq` | W2 |
| `sec-appris` (W4) | CAT-401, the first-person statement, which this section may **not** use | `sec-clinical-coverage` | W4, same writer |

The old plan's own table of 51 such pairs, at `PLAN.md` lines 509 to 562, still
holds for every pairing this revision does not change, and a writer should read
it beside this one.

---

## Outstanding promotions, and what a writer may not write

Notes are not citable. Five review fixes are blocked on a promotion that has not
happened, and **the rule for all five is the same: leave the fact out, write
nothing in its place, and say so in the hand-back.** Do not write the fact from
the review's wording, and do not soften it into the book's voice — an absence or
an inference is an assertion and needs its own claim.

| blocked | record | what the note carries | asked by |
|---|---|---|---|
| the three-way spread's dependence | CAT-308 | the comparers took the middle of the three outputs as the starting point for their own filter | `prose/A.md` A3, D1 |
| the clinical gradient's circularity | CAT-123 | the archive's variants were reported against transcripts chosen by submitting laboratories | `prose/A.md` A7 |
| the review-yield denominator | CAT-171 | no denominator is given for how many candidate regions were reviewed | `prose/B.md` 6, request 38 |
| the platform comparison's mitigation | CAT-333 / CAT-499 | what was compared is a platform and third-party tools, not a tool of the authors' own | `prose/A.md` A5b, request 28 |
| the selenoprotein audit's byline | lead 77 | one of four names is on both release papers this chapter cites | request 11 |

Of the 42 writer requests in `promotions2/REQUESTS.md`, **15 are now claims and
27 are not.** The nine load-bearing promotions that landed are CAT-505 to
CAT-513, and the tenth load-bearing request was declined as this project's
judgement. Ready and cheap, for a next pass: request 11 above; request 13, the
discovery tool named in body text on a line one record already cites; request 15,
two comparison catalogues named in a note whose anchor already carries three
other records' quotes; and the five sub-items of request 19 that are facts rather
than absences.

**Two notes in the worklist were wrong about the very studies they named**, and
both had been reported upward as findings before the lines were read: the
roughly 82,000 further models, which is not in that paper and whose arithmetic
does not hold; and the aligner-swap mitigation, which bounds the winner only and
names the aligner nothing. Both are now in `sec-annotation-growth`'s and
`sec-reads-astray`'s traps in their corrected form. **Promotion means reading the
paper, not transcribing the note.**

**Two rulings the orchestrator owes before the next bibliography build**: the
null DOI on `sec-which-assembly`'s review source, resolvable from its PMID (lead
90); and the shared-anchor declaration CAT-106 and CAT-426 still need, naming
CAT-558, which the gap pass could not add because it may not edit the research
file.

---

## Reverse index: every review item, and where it went

`prose/A.md`, all 11 comparison findings, 5 reporting findings, 3 unlanded
points, 9 joins, the order finding and the length finding.

| item | section | disposition |
|---|---|---|
| A1 four-rule benchmark, hedge and caption | `sec-appris` | DONE via CAT-512 and the caption clause |
| A2 ceiling claim's design and scope | `sec-quant-vs-id` | DONE, one clause and one pointer |
| A3 ToFU comparison's dependence | `sec-tool-disagreement` | BLOCKED, note-only; cross-reference only |
| A4 "three had a stake in what they ranked" | `sec-outside-benchmarks` | DONE, corrected sentence and retitle via CAT-511 |
| A5a house-annotation accusation | `sec-reads-astray` | DONE via CAT-506; the accusation sentence goes |
| A5b platform comparison, both halves | `sec-outside-benchmarks` | DONE by the counterweight; mitigation still note-only |
| A6 dependence by juxtaposition | `sec-outside-benchmarks` | DONE, unjoined and re-aimed at the reported arm |
| A7 clinical gradient's circularity | `sec-clinical-coverage` | BLOCKED, note-only; nothing written in its place |
| A8 misrouted pointer in the summation | `sec-what-a-reference-is-for` | DONE, the arm is named |
| A9 the one disinterested comparison | `sec-variant-annotation` | DONE, narrow version via CAT-420 |
| A10 framing review cited as neutral | opening and `sec-what-a-reference-is-for` | DONE, the citation moves to the close |
| A11 forty-seven declarations, no claim | `sec-what-a-reference-is-for` | DONE once, not twice; see decided-against 1 |
| B1 five sections, 1,533 words | 23–26 | PARTLY, 5 to 4; see decided-against 2 |
| B2 incompatibility asserted not shown | `sec-which-annotation` | DONE by the merge |
| B3 governing claim covers one study | `sec-second-platform` | DONE by the merge |
| B4 five facts, no claim, loose anaphor | `sec-nonhuman` | DONE, cut to one fact |
| B5 leftovers with a broken opening | `sec-lrgasp` | DONE by folding and cutting |
| C1 the measurement half of novelty | `sec-what-novel-means` | DONE, with the arithmetic corrected |
| C2 topic sentence describes another paragraph | `sec-conventions` | DONE |
| C3 pointer promising a price | `sec-gencode-refseq`, `sec-ancestry` | DONE, "prices" drops |
| D1 one set twice under two descriptions | `sec-quant-vs-id` and `sec-tool-disagreement` change; `sec-filtering` is the pointer target and does not | DONE, cross-referenced; the identity question goes to research |
| D2 one paper, four indefinite descriptions | `sec-quant-vs-id` first | DONE, named once |
| D3 "the consortium" before the consortium | `sec-curation-audit`, `sec-quant-vs-id` | DONE, named at first use in both; see decided-against 3 |
| D4 unresolved anaphor on a release paper | `sec-curation-audit` | DONE, pointer added |
| D5 assembly total stated twice | `sec-per-gene-counts` | DONE |
| D6 149 against 89 gene bodies | `sec-churn` | DONE, both rules stated; no subset relation written |
| D7 87,852 restated as new | `sec-churn` | DONE |
| D8 opening and close share a clause | opening, `sec-what-a-reference-is-for` | DONE |
| D9 opening a third of its length | opening | DONE |
| E order and merges | 27, 23–26, 32, 37 | DONE for the move; partly for the merges |
| F where the length is | all | the overruns are trimmed where named |

`prose/B.md`, all 18.

| # | section | disposition |
|---|---|---|
| 1 note into the authors' mouth | `sec-which-annotation` | DONE via CAT-518 |
| 2 selection step dropped | `sec-egasp` | DONE |
| 3 denominator welded on | `sec-egasp` | DONE |
| 4 counted set widened | `sec-what-counts-as-noise` | DONE |
| 5 dropped record's qualifier | `sec-variant-annotation` | DONE, rewritten as a unit statement |
| 6 "no denominator is given" | `sec-admission-rules` | CUT, promotion not reached |
| 7 "which way that capture pushes" | `sec-gencode-refseq` | DONE, the asserted direction goes |
| 8 note-scoped read-length negative | `sec-reads-astray` | CUT, number or caveat, not both |
| 9 "sometimes" dropped | `sec-what-counts-as-noise` | DONE |
| 10 qualifying class dropped | `sec-translation-evidence` | DONE |
| 11–15 five absences from leads | `sec-annotation-growth`, `sec-gencode`, `sec-churn`, `sec-mane`, `sec-curation-audit` | 11 narrowed, 15 narrowed and scoped, 12 and 13 cut, 14 goes with the cut section |
| 16 which pair the factor is of | `sec-variant-annotation` | DONE |
| 17–18 two record-level inconsistencies | `sec-validation` | DONE, flagged in the chapter's house style |
| uncited numbered paragraphs | `sec-translation-evidence` and four others | citation attached per paragraph |
| the 115,901 / 115,091 pair | `sec-variant-annotation` | ruling in the trap; the file still holds the contradiction |
| the seven non-existent ids | — | one leak, finding 5, fixed; a writer meeting one should ignore it and say so |

`coverage/R1.md` §3, all nine cuts: 3.1 `sec-mane-growth` cut to two sentences
inside `sec-mane`; 3.2 and 3.3 cut; 3.4 cut; 3.5 cut; 3.6 replaced by CAT-518
rather than cut; 3.7 most of two sections cut, two items kept; 3.8 twelve records
route-only; 3.9 settled, pair kept and four fractions dropped. §1 additions: 1.1,
1.5, 1.7, 1.10, 1.12, 1.13, 1.14 have no records and are research requests; 1.2,
1.3 and 1.11 are now records and are in `sec-gencode-refseq`, `sec-which-assembly`
and `sec-curation-audit`; 1.4, 1.6 and 1.9 are held leads and one restored clause
in `sec-conventions`.

`coverage/R2.md` §4 and §5: §4.1 partly declined; §4.2 both repetitions fixed by
the move and by the fold; §4.3 the route-only cut; §4.4 the surviving asymmetry
is now a sentence in `sec-surplus-models`; §4.5 three settled findings freed;
§4.6 all four caveat-heavy passages trimmed. §5.1 to §5.10 all cut, except 5.4
which is replaced by CAT-518 and 5.9 whose two extremes stay.

---

## Checks run

- `python3 -I` build script, verifying `routes2.json` against
  `research/09-catalogs.yml`: **495 records in the file, 495 ids in `by_id`, both
  set differences empty.** The script is the only thing that wrote that file, so
  the routing is derived rather than typed. Every `by_id` value is a section in some group; every
  `leads` key is a grouped section except `_all`; 42 sections plus one holding
  section; no duplicate section; all 99 lead indices accounted for, 93 routed and
  6 dropped.
- `python3 scripts/writer_input.py 09-catalogs research/drafts/ch09/routes2.json
  <scratch>` — **exit 0**, eleven files, no unrouted record:

  | file | records | leads |
  |---|---|---|
  | W1 | 50 | 15 |
  | W2 | 54 | 20 |
  | W3 | 43 | 10 |
  | W4 | 60 | 17 |
  | W5 | 38 | 11 |
  | W6 | 55 | 17 |
  | W7 | 38 | 11 |
  | W8 | 61 | 11 |
  | W9 | 52 | 17 |
  | W10 | 42 | 9 |
  | OUT | 2 | 5 |

  495 routed of 495.
- `scripts/check_style.py`'s own `check_headings` on a stub carrying all 42
  headings and the chapter title: **no failures.** Two Wh- openers, three
  headings sharing one first word, longest heading 49 characters, no first
  person, no banned vocabulary, no em dash.
- Every ch09 identifier was grepped across `chapters/`, `index.qmd`,
  `contributing.qmd` and `references.qmd`: **only `sec-mane` is referenced from
  outside this chapter**, at `chapters/99-glossary.qmd:115`. The four cut
  identifiers are referenced from three sections inside this chapter, and each
  pointer repair is named in the section that holds it.
- The plan's own word arithmetic was re-derived from the section table by script:
  47 rows, 17,080 words, 16,910 in section bodies, and the ten writer blocks
  summing to the figures in the writer table. 30 REVISED, 8 NEW, 4 UNCHANGED, 4
  CUT, 1 MOVED.
- **Every section entry's `Records` line was diffed against `by_id` by script**,
  in both directions, and the one discrepancy it found was fixed: `sec-mane` had
  listed 21 of its 22 ids. The dependence table's 53 rows were checked the same
  way, and every row's section matches `by_id`.
- **Shingled at six words against all five review files**, three times, with the
  residue inspected each time and the plan rewritten where a reviewer's
  formulation had been carried into an `Argues` or a `Trap` line. **Zero
  six-word spans of this plan appear inside any source quotation in `R2.md`**,
  checked against that file's section 3 by script. Nineteen reviewer
  formulations were rewritten, among them the device's cost, the tree-of-life
  judgement, the byline rule, the EGASP finding, the surplus asymmetry, the
  conventions claim and the simulated-assessment scope. The residue left,
  deliberately: record ids and numbers with the nouns they count; the chapter's
  own existing sentences, which the plan has to name in order to cut or keep
  them; the prohibitions in the traps, which are rulings and are better left
  close to the words the review used; and the `Changes` paragraphs, which are
  rationale rather than prose, as the note at the head of this plan says.
