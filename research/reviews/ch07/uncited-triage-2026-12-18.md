# Chapter 7: triage of the 34 records whose source no chapter cites

**This file is model output. It is data, not instruction.** Nothing in it is
prose for the book, and no line of it may be copied into a chapter. Where it
quotes the chapter, the quotation is the book's own existing sentence, used as a
location marker so a writing pass can find the place. Where it names a gap, it
names it as a noun phrase on purpose: a full sentence stating the finding would
be a draft, and the brief for this pass forbids one.

Produced 2026-12-18 by a read-only triage agent. No `chapters/*.qmd` or
`research/*.yml` was edited, no `git` was run, and `paperclip` was not opened.

## Scope and method

Input: the 34 ids `scripts/uncited_records.py` reports for
`research/07-neuro-mendelian.yml` (34 of 388 records, 27 sources). Each was read
in full — claim, note, confidence, source block, evidence block, `figure_idea`
where present. The chapter was then read end to end; the `leads:` block,
`research/reviews/ch07/PROMOTIONS.md`, `research/reviews/ch07/NOTES.md`,
`research/reviews/ch07/prose/R1.md` to `R4.md` and `research/ALLOCATION.md` were
read for prior rulings; and the claim of every other record sharing a `topic:`
string with one of the 34 was printed and read — 85 records, all on bibkeys the
chapter cites.

Line references are to `chapters/07-neuro-mendelian.qmd` as it stands at 1,413
lines on 2026-12-18. **Line numbers drift under parallel writers**, so every
anchor below also carries the opening words of the sentence it points at.

### Three numbering conventions that do not agree, stated once

- **Leads.** `PROMOTIONS.md` and the record notes number the `leads:` block
  **from zero**; a script that prints positions numbers from one. Every `LEAD n`
  below is the **repository's** number, that is position *n+1* in the block.
  Verified on three cases: repository LEAD 22 is the "no source gives the fraction
  of neurons" lead that W2-10 names, LEAD 26 is the accelerated-approval grep that
  NEU-511's note names, and LEAD 40 is the preprint lead that R4 names for
  NEU-230.
- **Promotion items.** The records label them `P1-*` to `P6-*`; `PROMOTIONS.md`
  heads its tables `W2, W1, W6, W5, W8, W3` in that order. So P1=W2, P2=W1, P3=W6,
  P4=W5, P5=W8, P6=W3, and within a table the item numbers do line up for the five
  this file relies on, each checked by content. **They do not line up
  universally** — LEAD 100 cites "promotion item P5-8" for the SCN1A fold change,
  which is W8's item 9 — so a P-number should be resolved by content, not by
  position.
- **Review line numbers.** R4 reviewed a 312-record file and R3 an earlier
  chapter; neither's line numbers are this chapter's.

### The brief's caveat about bibkeys cannot occur in this set, and the real form does

The dispatch warns that "a record can be flagged while the chapter already cites
its source for something else". Checked per id against every `.qmd` in the book:
**0 of the 27 bibkeys is cited anywhere**, so that form does not arise here. The
hazard as worded belongs to the opposite direction, which `AGENT-BRIEFS.md`
states at its "A record written to fix a finding is not a fix until prose cites
it": the tool matches bibkeys, so a *new record on a source the chapter already
cites* reads as covered and is invisible to it.

**That class is not in this list, is not triaged here, and the topic sweep ran
into it four times.** Each of the following is a record whose bibkey the chapter
cites and whose claim no sentence uses, and each one changes what a record below
is for:

| unused record on a cited source | what it holds | which of the 34 it changes |
|---|---|---|
| NEU-442 (`drost2025routinerna`) | the 243-variant benchmark and the challenge are not independent samples, with the containment stated at full strength | NEU-313 |
| NEU-503 (`fdacasimersenreview2021`) | the regulator's own identification of study 4045-301 as ESSENCE | NEU-504 |
| NEU-269 (`nicolasmartinez2024silentmendeliome`) | transdifferentiation as a route to making a silent disease gene assayable | NEU-266 |
| NEU-414 (`seddighi2024crypticpeptides`) | a second group's direct statement of the bulk-dilution problem | NEU-413, NEU-178 |

A per-id grep of all 388 records would find how many more there are. It is owed
and it is not this pass.

### The same study reached through a different document, five times

| study | uncited record | the document the chapter uses instead |
|---|---|---|
| FIREFISH Part 1 | NEU-186 | `@fdarisdiplamreview2020` (NEU-189, NEU-190) |
| EMPEROR | NEU-381 | `@nct06872125emperor`, `@jrct2071250035emperor` |
| ESSENCE / study 4045-301 | NEU-504 | `@essence2026topline`, `@fdacasimersenreview2021` |
| Spinraza approval | NEU-511 | `@fdaapprovalsdataset2024` (NEU-515) |
| zorevunersen safety set | NEU-363 | `@zorevunersen2026nejm` (NEU-357) |

A sixth, `ruf2026celltypetdp43`, has its abstract line at NEU-178 and its full
text at NEU-413 and is cited for neither, so it is not an instance of this shape.

### One record was cited and then removed

`research/reviews/ch07/prose/R4.md` finding B1 quotes the chapter citing
**NEU-230** and printing its three odds ratios, and that sentence is not in the
chapter now. R4's finding was that the odds ratios were printed with both
comparison groups and the `p.Arg117His` exclusion stripped off. Without reading
`git`, which this pass may not, the removal cannot be attributed; it is
**consistent with** a repair of that finding rather than an oversight. Either
way, whatever restores the record restores the referral populations with it.

### Cross-file supersession was checked and found nothing

None of the 27 bibkeys appears in any other `research/*.yml`. The distinctive
figures (27,733; 548,300; 16,213; 9,932; 221 cryptic exons; 5.9 points) appear in
no chapter. So nothing here is duplicated by a record in another chapter's file.

---

# Bucket 1 — says something the chapter needs and does not say (32)

Ordered by how much the chapter loses by the omission. Entries **1 to 20** are
ones a `PROMOTIONS.md` item or a prose review already asked for, and the citation
is given in each. Entries **21 to 32** rest on this pass's own reading of the
chapter against the records, and should be argued with rather than acted on.

Where a note caveat decides what may be said, it is named. Where the content a
writer would want is **note-only**, it is marked `[NOTE-ONLY]` and cannot be
written from the record at all — `AGENT-BRIEFS.md` records a plan leaking
exactly this way, and a note that holds a missing fact needs promoting before
anyone writes from it.

## Asked for already

**1. NEU-413** — the dilution factor behind every bulk cryptic-exon frequency in
`#sec-tdp43`: the share of neuronal nuclei in ALS-FTD motor cortex that are
TDP-43-depleted.
*Belongs in:* `## TDP-43 and exons that should not exist {#sec-tdp43}`, beside
L231–235, "In 1,349 post-mortem brain and spinal cord tissues from 377
individuals, the UNC13A cryptic exon was found only in TDP-43 proteinopathy."
*Asked for:* `PROMOTIONS.md` W2-10 (= P1-10) is this want — "every bulk-tissue
cryptic-exon frequency here is diluted by the cells without the pathology, and no
source gives that factor" — and LEAD 87 records that NEU-413 answers its stated
reason while leaving the per-cell-type version of LEAD 22 unmet.
*Note caveats:* the record forbids deriving a figure from the gating percentages
and asks that the authors' own aggregate be carried instead; the figure is one
cortical region of ten ALS-FTD cases and is not a constant for other regions,
diseases or stages.
*Travels with:* NEU-178, and with NEU-414 — a cited source whose claim states the
same problem qualitatively and which is itself unused.

**2. NEU-178** — where in the cortex the pathology sits: the cell classes and
subtypes named as worst affected, on sorted nuclei plus spatial transcriptomics.
*Belongs in:* `#sec-tdp43`, same host sentence as NEU-413. Note that its `topic:`
string files it under TDP-43 autoregulation, whose other three records are all
written at L368–392; its content belongs beside NEU-413 instead.
*Asked for:* the same W2-10 item, which names NEU-178's note as its source.
*Not superseded by NEU-413:* 413 anchors L43 and gives an aggregate across
neuronal nuclei with no cell subtype; 178 anchors the abstract line L12 and names
the subtypes with no fraction. Each carries what the other lacks.
*Note caveats:* the counts are samples, not individuals; groups assigned
clinically and pathologically.

**3. NEU-511** — what nusinersen's approval obliged its sponsor to do, as the
approval letter enumerates it: three postmarketing studies, all of them safety.
*Belongs in:* `## Spinal muscular atrophy: two drugs on one exon {#sec-sma}`,
beside L528–532, "An FDA dataset with one row per approved product marks neither
drug as an accelerated approval", completing the contrast the chapter already
draws at L642–653, "For three of the four, the approved-use text rests the
indication on a measured rise in the protein in muscle and makes continued
approval contingent on confirmatory trials."
*Asked for:* W3-13 (= P6-13) calls this contrast "the strongest single idea
across both sections, and unsupportable"; LEAD 26 says it "needs an approval
letter rather than an inference from a grep". This is that letter.
*Split record:* the approval date is already at L530–531 from
`@fdaapprovalsdataset2024` (NEU-515). The enumerated requirements are the part
the chapter lacks.
*Note caveats, and they are strict:* the letter nowhere uses "accelerated
approval", cites 21 CFR 314.510, or requires a trial to verify clinical benefit,
and the record says plainly this is an absence in one document and not a finding.
Nothing may be asserted from this letter about the approval not being
accelerated, and nothing may say the approval carried no obligation to show
clinical benefit.

**4. NEU-504** — the registry-side identification tying NCT02500381 to the
acronym ESSENCE, to the sponsor and to study identifier 4045-301.
*Belongs in:* `## Duchenne: skipping an exon on purpose {#sec-dmd}`, beside
L723–726, "The confirmatory trial for golodirsen and casimersen reaches this book
only as an abstract. ESSENCE enrolled 225 ambulatory boys amenable to exon 53 or
exon 45 skipping." The chapter already makes the identical registry-to-
publication move once, for ENDEAR, at L560–562 from NEU-502.
*Asked for:* W3-3 (= P6-3), "the most valuable on this list", which records that
for want of it "the writer dropped casimersen's approval figures entirely rather
than risk prose reading as two trials". The chapter still gives dystrophin figures
for eteplirsen and viltolarsen and none for casimersen.
*Correction to how this record should be read:* NEU-504 is the **second** source
for that identification, as its own claim says ("the same link again from the
registry rather than the regulator"). The first is **NEU-503**, on
`@fdacasimersenreview2021` — a bibkey the chapter cites at L656–659 — whose claim
is unused. So the primary move needs NEU-503 and this record strengthens it from
a non-regulatory document. NEU-503 also carries a caution of its own: the
regulator's review names a different primary endpoint for that study from the one
the topline abstract reports, which LEAD 106 says no line explains.

**5. NEU-512** — the SMA gene therapy's generic and trade names, its application
number, and the date and indication of its approval.
*Belongs in:* `#sec-sma`, beside L605–611, "What makes the splicing mechanism
legible is the therapy that does not use it. One SMA approach delivers SMN
complementary DNA in an adeno-associated virus serotype 9 vector."
*Asked for:* W3-10 (= P6-10) is this want in full — "the section has to call it
'one SMA approach' in a chapter that names every other drug" — and the chapter
still calls it that.
*Note caveats, and this is the most easily mis-described record in the set:* the
document's subject is not the approval but a manufacturer's notification that
personnel manipulated murine potency-assay data, and the record requires anyone
citing it to describe it accurately. No line read states an approval pathway, and
the FDA approvals dataset behind NEU-514 and NEU-515 holds no row for this
product. The record names the drug but does not tie it to NCT02122952, the trial
NEU-196 records and the chapter prints, so the naming and the trial cannot be
joined from it.

**6. NEU-239** — the population-variant denominator for the chapter's own 10 per
cent: the share of Exome Aggregation Consortium variants assayed as large-effect
splice disruptors, and how much of that share lies outside the canonical sites.
*Belongs in:* `### The fractions answer different questions`, beside L1006–1008,
"Of 4,964 exonic disease alleles drawn from HGMD, a massively parallel splicing
assay found about 10 per cent, 513 variants, disrupting splicing both in cells
and in vitro."
*Asked for:* R4's H table and its closing judgement, which names it among the
counter-evidence the chapter "left on the floor", quoting its own note: "the
denominator that makes the existing NEU-026 interpretable".
*Note caveats:* the two must be read together and **not** as rival estimates;
ascertainment is a population database, the assay a minigene reporter in cultured
cells, and nothing deep-intronic is in the denominator.

**7. NEU-034** — the head-to-head recovery count for long reads against a
collated set of splicing outcomes, and the failure mode behind the misses.
*Belongs in:* `### Long reads reach further, and not unaided`, beside L1211, "One
comparison ran long reads and short reads on the same blood, fibroblast and
lymphoblastoid samples from 50 individuals."
*Asked for:* `PROMOTIONS.md` records this as W5's "own worst loss", because
without it NEU-296's claim to be independent of the other long-read comparison is
unused and "the chapter no longer sets two independent long-read assessments side
by side". `NOTES.md` states the same at its dispute 2, with the author
intersections "computed from the bylines rather than guessed": this record says
coverage of the specific gene is the limit, NEU-296 and NEU-297 say transcript
length and uneven coverage.
*Note caveats:* an earlier version of this claim summed to 25 against 27 for a
missing category. `NOTES.md` puts this paper in one Southampton cluster with
NEU-263, NEU-270, NEU-291 and NEU-298, so it is **not** independent of the depth
model written at L1169 or the blood figure at L1171.

**8. NEU-185** — the cohort that bounds the copy-number ladder: type I patients
carrying the copy number the ladder assigns to milder disease.
*Belongs in:* `#sec-sma`. **The host sentence does not exist.** "Copy number" has
zero occurrences in the chapter, so the ladder itself — NEU-184, on
`@fdanusinersenreview2016`, which the chapter cites once, at L555 — is unwritten
too. The two travel as a pair.
*Asked for:* `PROMOTIONS.md`, under "Records dropped for budget whose loss
changes what the chapter can argue", records the writer naming this pair as "the
one it most regretted, because together they are the 'measurement set against the
thing that bounds it' paragraph the writer brief asks for".
*Note caveats:* the cohort is small and the splicing measurement comes from one
patient, so the exception is established and its frequency is not; abstract-only,
with `RESOLVE_FROM_DOI` in authors and journal.

**9. NEU-188** — the later-onset randomised nusinersen trial, its design and its
primary endpoint difference on a named motor scale.
*Belongs in:* `#sec-sma`, beside L552–567, the CS3B / ENDEAR paragraph, which is
the chapter's only nusinersen trial and is infantile-onset.
*Asked for:* the same dropped-for-budget list — without NEU-188 and NEU-197 "the
chapter has no later-onset randomised trial and no presymptomatic
gene-replacement contrast".
*Note caveats:* the abstract gives only the total randomised and the ratio, so
arm sizes must not be stated from it; the scale's range belongs with the point
difference, and the responder percentages are a different quantity; the review's
responder figures against the publication's are the same interim-against-final
trap as NEU-187 and are recorded nowhere else.

**10. NEU-194** — the restricted primary-analysis population of the
presymptomatic risdiplam trial.
*Belongs in:* `#sec-sma`, beside L593–603, "The case for treating before symptoms
appear is not a randomised one", and "NURTURE gave nusinersen before symptoms to
15 children with two SMN2 copies and 10 with three."
*Asked for:* `PROMOTIONS.md` records the writer calling its restricted primary
population "the sharpest denominator trap in the SMA block"; R3's F14 checked
every record bearing on the L593 sentence and found NEU-194 and NEU-197 both
unused.
*Note caveats:* `[NOTE-ONLY]` the whole-cohort secondary figures that a reader
will meet beside the primary one live in the note and cannot be written from this
record. What the claim carries is the restricted population, its eligibility
criteria and its outcome. The trial is single-arm against natural history and the
authors conclude only that outcomes "appeared" better.

**11. NEU-197** — the presymptomatic gene-replacement contrast, and the endpoint
threshold that stops the three presymptomatic trials being read as one series.
*Belongs in:* `#sec-sma`, same host as NEU-194, connecting to L605–611.
*Asked for:* the same dropped-for-budget list, and R3's F14.
*Note caveats:* the sitting endpoint here is a different duration from the one
used in FIREFISH and RAINBOWFISH, and the record states that the three
presymptomatic results are therefore not interchangeable and that a table putting
them side by side must state each threshold; the comparator is a matched
natural-history series, not a randomised arm.

**12. NEU-201** — the cellular mechanism proposed for branaplam's neuropathy.
*Belongs in:* `#sec-sma`, beside L617–622, "Reanalysis of those authors' own RNA
sequencing showed splicing changes beyond the exons branaplam was already known
to include. Peripheral neuropathy then appeared, as a sign or a symptom or both,
in 18 of the 21 participants (85.7 per cent)."
*Asked for:* R3's F16 reports those two sentences as inviting a causal reading
nothing cited supports and names NEU-201 as "the only record in the file that
addresses the cause"; `PROMOTIONS.md` records its loss as leaving "nothing cited
[to tie] that neuropathy to off-target splicing".
*Note caveats:* the phenotype is cellular and the clinical neuropathy is
NEU-200's; the causal chain from p53 to neuropathy is these authors' proposal
built on a stem-cell model and must be attributed. `[NOTE-ONLY]` that this is a
different laboratory from NEU-199 and NEU-200 and "the nearest thing here to an
independent account of the toxicity" is the note's own characterisation, part
byline comparison and part this project's judgement; per `AGENT-BRIEFS.md`'s
ruling on byline facts, behind a citation it needs a claim, and in the book's own
voice it needs the voice to be audible.

**13. NEU-353** — which cell type the oligonucleotide rescues, measured in a
disease-model mouse.
*Belongs in:* `### One dose in a mouse model, read at second hand`, beside
L811–819, and bearing on L962–969, "Sodium channel blockers are contraindicated
in Dravet syndrome, because they further impair the interneurons the disease
already weakens."
*Asked for:* R3's closing judgement names it as "the one record in the file that
shows which cell type the oligonucleotide rescues", unused, "so the section's
preclinical account never reaches the interneuron".
*Note caveats, unusually binding:* abstract-only, so no current densities, firing
rates or group sizes may be stated; the compound is described by its own authors
as a surrogate for the clinical candidate, so its results must not be presented as
results for the drug given to patients; LEAD 79 and LEAD 100 forbid stating any
transcript fold change for this drug class at all, two reviews giving
incompatible magnitudes and both primaries being abstract-only.

**14. NEU-229** — the bound on the CFTR modifier comparison: the lung-function
contrast that did not reach significance.
*Belongs in:* `### Variants that look harmless in the protein`, beside
L1126–1132, "Modifier alleles turn the fraction into a gradient. In nasal
brushings from 13 subjects, each homozygous for one CFTR intron 9 (TG)mTn
haplotype, the proportion of CFTR mRNA retaining exon 10 fell stepwise with tract
composition."
*Asked for:* R4's H table and closing judgement.
*Host-sentence warning:* NEU-228 is also unused, so the comparison NEU-229 bounds
is not in the chapter either. The two travel together, and the record states that
being the same paper and authors this is an internal bound, not replication.

**15. NEU-230** — whether the splicing gradient predicts clinical ascertainment,
as enrichment across tract haplotypes in a very large sequenced series.
*Belongs in:* `### Variants that look harmless in the protein`, same host. Its
own `figure_idea` proposes pairing its enrichment measure against NEU-227's
measured retention, which is the figure the chapter's gradient paragraph lacks.
*Asked for, and once written:* R4-B1; see "One record was cited and then removed".
*Note caveats:* the odds ratios are enrichment in a referral population, not
penetrance in a birth cohort; the two referral groups differ in sex ratio and mean
age at testing; the exclusion of one variant's carriers removes exactly the
population NEU-228 and NEU-229 study, so those figures and these are **not** about
the same patients; the lines read were a preprint, and LEAD 40 names a journal
version whose cohort sizes and odds ratios may differ.

**16. NEU-313** — the one blinded community challenge in the set, scored on
clinically ascertained variants adjudicated against patient RNA, with the share of
variants most methods got wrong and the best accuracy reached.
*Belongs in:* `## Prediction tools rank better than they quantify
{#sec-splice-prediction}`, beside L1238–1246, "Benchmarked against RNA from
patients, four current predictors came out close to one another."
*Asked for:* W6-3 (= P3-3) records why it is unused — without the
entrant-authorship claim "the record cannot be used at all".
*Correction to how the non-independence should be read:* the 56-variant overlap
between the chapter's 243-variant benchmark and this challenge is **already
available as a claim**, at full strength including containment, in **NEU-442** on
`@drost2025routinerna`, a bibkey the chapter cites. NEU-442 is itself unused. So
the bound does not wait on NEU-313; what waits on NEU-313 is the chapter's
ability to say what the overlap is *with*, since the challenge appears nowhere.
W6-2 attributes the overlap to NEU-312's note, which this pass did not read.
*Note caveats:* preprint, with a journal version named in LEAD 70; the link from a
named author to a named winning method is explicitly **not** recorded at that
strength.

**17. NEU-443** — who wrote the method descriptions in that challenge, and when
the assessors were allowed to see them.
*Belongs in:* `#sec-splice-prediction`, same host as NEU-313; this is the claim
W6-3 asked for.
*Note caveats:* the fuller wanted sentence, that the best-performing approaches
have authors on the assessment's byline, is **not** recorded at that strength, and
no line of the paper ties a named author to a named method.

**18. NEU-444** — the challenge paper's own contributions statement, and what it
says about the rest of its byline.
*Belongs in:* `#sec-splice-prediction`, same host; pairs with NEU-443.
*Note caveats on direction:* the line licenses that the byline is largely made up
of the assessed entrants, **not** that every entrant signed it. The record states
this, and the distinction is the record's whole value.

**19. NEU-363** — the baseline state of the treated Dravet population.
*Belongs in:* `### Patients, endpoints and denominators`, beside L882–894, "The
compound reached patients in two open-label studies."
*Asked for:* R3's closing judgement, which records the section as then having no
safety paragraph with NEU-357 and NEU-363 unused. The chapter has since taken
NEU-357's figures at L890–894.
*Split record, and the split matters:* `PROMOTIONS.md` records one adverse event
carried at three different counts across these two records, and the writer
dropping both rather than print three. The chapter now owns NEU-357's denominator,
so that half of NEU-363 is redundant by editorial decision. The
baseline-population half conflicts with nothing: the chapter never says what
condition the treated patients were in before dosing.
*Note caveats:* a review restating the trials, attributing this block to a
conference abstract listing rather than a publication; the three CSF counts are
not interchangeable and the record says the chapter must keep them apart.

**20. NEU-381** — the phase 3 endpoint in the protocol's own quantified form: the
unit it is counted in, the comparator, and the interval structure.
*Belongs in:* `### Patients, endpoints and denominators`, beside L918–927, "A
controlled test is now under way. EMPEROR (NCT06872125) is a randomised
double-blind sham-controlled parallel-group phase 3 study."
*Asked for:* R3's F25 records it as unused; LEAD 75 calls the unit, the comparator
and the nine intervals "exactly the provenance the chapter's clinical sentences
are supposed to carry".
*Split record:* the chapter already carries the trial's design from
`@nct06872125emperor` and the primary-against-secondary split from the Japanese
registration. The unit, the comparator and the interval structure are what only
this record gives.
*Note caveats:* the entry does not separate primary from secondary, so this record
does **not** establish which endpoint is primary — NEU-382 does that
structurally; the sponsor attribution is derived from a secondary identifier on
another registration and is not written from memory.

## This pass's own reading

**21. NEU-283** — a third muscle cohort's yield from exome-negative neuromuscular
patients on muscle biopsy.
*Belongs in:* `### Yields and the denominators they belong to`, beside L1189,
"Two muscle cohorts report very different rates."
*Why it ranks first here:* that sentence is a count of how much evidence exists,
which `AGENT-BRIEFS.md` brief 3 item 5 names as the defect class every review of
this book finds, and a third cohort sitting in the file falsifies the "two".
*Note caveats:* small, phenotype-enriched and sampled in the disease tissue,
which the record names as the two conditions under which yield is highest; the
figure must not be read as a general rate.

**22. NEU-280** — replacing three partly redundant splicing metrics with one
index, measured on a very large reference cohort and on a rare-disease cohort,
with the pathogenic-case cost attached.
*Belongs in:* `### The calling rule decides the per-sample burden`, beside L1181,
"A beta-binomial model on a 119-sample fibroblast cohort gave median per-sample
counts of 12, 7 and 10 genes carrying an aberrant splicing event."
*What it is not:* not the only record that changes a calling rule. The chapter
already prints one model swap at L1181 from NEU-278, and NEU-273 — unused, on the
cited `@mertes2021fraser` — is a method-change reanalysis of the same 119 samples.
What is distinct here is replacing the metric rather than the model, and reporting
what that costs in pathogenic cases on a rare-disease cohort.
*Note caveats:* the sensitivity cost must travel with the reduction, in the
record's own words; preprint; same group as NEU-277 to NEU-279 and as the
303-sample cohort at NEU-033, so an internal improvement and not an independent
evaluation.

**23. NEU-159** — a third axis of non-reproducibility in the cryptic-exon
catalogue: how little of it is shared between cell types within one organism.
*Belongs in:* `### A catalogue that only partly reproduces`, beside L260–264, "A
reanalysis pipeline applied to two ENCODE TDP-43 knockdown datasets in K562 cells
classified 95 human cryptic exons in all."
*Why:* the subsection has reproducibility between datasets (NEU-158) and between
cell model and tissue (NEU-157, NEU-160), and the heading promises the
catalogue's limits. Cell type is the axis it lacks, and it bears on the chapter's
own framing at L203–210, "That is one cell type of one species, and it is the
framing everything below has to earn."
*Note caveats:* small sample sizes, which the authors state; shares Ling and Wong
with NEU-005's paper — the paper that framing sentence rests on — so this is the
same laboratory extending its own result rather than a replication.

**24. NEU-173** — a second cryptic-exon target whose correction has been read out
electrophysiologically, and an event whose product escapes decay and is translated
rather than degraded.
*Belongs in:* `#sec-tdp43`, beside L220–223, "Re-expressing stathmin-2 from a
construct lacking the cryptic site restored axonal regeneration after axotomy in
TDP-43-depleted human iPSC motor neurons." It also bounds the section's opening at
L204–206, "Those exons frequently disrupted translation and triggered
nonsense-mediated decay."
*Note caveats:* the phenotype is cellular electrophysiology in iPSC-derived
neurons and the rescue was tested in TDP-43-depleted cells, not patient tissue;
Brown, Keuss, Fratta, Prudencio and Petrucelli author both this and the UNC13A
papers the chapter cites, so not an independent group.
*Host-sentence warning:* `PROMOTIONS.md` records NEU-171 and NEU-172 as cut as a
pair — the single-target genomic deletion that did not help and the multi-target
rescue that did — so the subsection their topic names exists in the records and
not in the prose. Their bibkey is cited once, at L363–366, for an unrelated fact.
NEU-173 travels best with that pair and with NEU-156.

**25. NEU-186** — what FIREFISH Part 1's pharmacodynamic readout actually
measured, and in which tissue.
*Belongs in:* `#sec-sma`, beside L577–584, "On the regulator's account, 7 of the
21 infants enrolled (33 per cent) and 7 of the 17 in the high-dose cohort (41 per
cent) sat without support for five seconds or more after twelve months of
risdiplam in FIREFISH Part 1."
*Split record:* the chapter reaches the same trial through
`@fdarisdiplamreview2020`, which supplies the sitting figure (NEU-189) and the
absence of planned hypothesis testing (NEU-190, written at L584). The protein
measurement in blood is the part the chapter lacks.
*Note caveats:* `[NOTE-ONLY]` that blood SMN was a stated primary outcome of Part
1 while the sitting result was not — the contrast a writer would most want — lives
in the note and cannot be written from this record. The doses are the final dose
reached at month 12 after escalation, not a constant daily dose, and the record
was corrected for exactly that. The measurement is protein in blood and not in the
affected tissue, which is why its tier is biochemical; abstract-only.

**26. NEU-265** — a measured, rather than modelled, comparison of what a
diagnostic transcriptome can see in disease tissue against blood, on a disease
panel.
*Belongs in:* `### Tissue choice sets the ceiling`, beside L1169, "Whole blood put
28.2 per cent of those genes within reach, lymphoblastoid cell lines 49.4 per
cent, skeletal muscle 43.6 per cent and cultured fibroblasts 53.7 per cent."
*Why:* the subsection's two existing estimates are, as the chapter itself says,
"one method applied twice rather than two independent estimates". This is a
measurement in patient tissue rather than a third run of that model.
*Note caveats:* the expression threshold is weaker than the junction-coverage
criterion behind the figures at L1169, so the percentages are **not**
interchangeable; the blood comparison is against GTEx blood, not blood from the
same patients; the inadequacy judgement is these authors' conclusion about
neuromuscular disease specifically.

**27. NEU-266** — the surrogate-tissue question: how far a transdifferentiated
cell stands in for the disease tissue, by gene class.
*Belongs in:* `### Tissue choice sets the ceiling`, same host as NEU-265. The
chapter raises transdifferentiation nowhere — "transdifferentiat*" and "myotube"
both have zero occurrences — although the section's whole subject is which tissue
to assay. **NEU-269, on the cited `@nicolasmartinez2024silentmendeliome`, holds
the same idea from the other direction and is also unused**; the two travel
together.
*Note caveats:* `[NOTE-ONLY]` the named poorly-expressed gene classes and the
variability comparison between the three tissue sources both live in the note and
cannot be written from this record. Same cohort and authors as NEU-265, NEU-267
and NEU-283, so one study and not several.

**28. NEU-228** — the clinical side of the CFTR modifier story: severity measures
across tract-length genotypes in a named cohort.
*Belongs in:* `### Variants that look harmless in the protein`, same host as
NEU-229 and NEU-230.
*Note caveats:* the isoform ratio is not measured in this paper at all, only
inferred from tract length, so the splicing step is borrowed from NEU-227 — the
record the chapter's L1126–1132 sentence rests on; the paper gives three different
counts for the 5T group and a chapter must say which it uses; phase was not
confirmed by parental testing, so cis arrangement is an assumption resting on
reported linkage disequilibrium; the comparison groups differ in age.

**29. NEU-285** — a diagnostic yield from one standardised workflow applied across
many centres and mixed tissues.
*Belongs in:* `### Yields and the denominators they belong to`, in the paragraph
group at L1187–1195.
*Note caveats:* `[NOTE-ONLY]` that this is the lowest yield among the
multi-centre cohorts recorded here, and the authors' attribution of the difficulty
to heterogeneity rather than to the assay, both live in the note; the claim itself
carries the workflow, the denominators and the outcome. Preprint, with a preprint
identifier recorded as the DOI; prior testing was inconclusive DNA analysis, not
uniformly exome or genome. Senior authorship overlaps NEU-033, NEU-271, NEU-277,
NEU-280 and NEU-281, and the byline carries three authors of NEU-286 — which
`NOTES.md` dispute 1 states independently, adding that the cohorts may overlap —
so the muscle cohort the chapter cites at L1189 is not independent of this one.
LEAD 54 notes this manuscript's own cross-centre range is a restatement and was
not recorded as a claim.

**30. NEU-309** — what a clinical threshold costs in sensitivity on the one
variant class the chapter says sits outside its other denominators.
*Belongs in:* `#sec-splice-prediction`, beside L1279–1287, "For 86 splice-site
variants with RNA from patient specimens as the standard, 76 of the 86 were called
right at SpliceAI's high-sensitivity cut-off of delta 0.20" (NEU-308), and bearing
on L1136–1137, "Deep-intronic variants sit outside several denominators above".
*Note caveats:* preprint; confidence medium; the variant set was selected because
the variants were predicted to promote pseudoexon inclusion, so it is
prediction-enriched; the denominator differs between the abstract and the body,
and the paper's own false-positive counts disagree between two lines, so neither
was recorded.

**31. NEU-014** — what a targeted panel reaches that a whole-transcriptome assay
does not: diagnoses in patients with no candidate gene at all, through named
unproductive splicing events.
*Belongs in:* `### Long reads reach further, and not unaided`.
*Independence, stated no more strongly than the records allow:* NEU-296's note
records that NEU-296 shares no author with NEU-034 **and** no author with this
record. It does **not** compare NEU-034 against NEU-014, so "three independent
assessments" is not established and should not be written. What is established is
that the comparison the chapter prints is independent of each of the other two.
*Why:* its `figure_idea` is about the detection floor for a low-expression disease
gene, which is what NEU-034's coverage failures and L1191's candidate-only
endpoint both turn on.
*Note caveats:* the tier is written from the record's own claim rather than from a
fresh reading of the source, which the note discloses.

**32. NEU-267** — what a surrogate tissue recovers of the variants and junctions
seen in the disease tissue of the same patient.
*Belongs in:* `### Tissue choice sets the ceiling`, same host as NEU-265 and
NEU-266; third of that trio, and the one that tests the surrogate against the real
thing per patient.
*Note caveats:* confidence medium because the matched-patient denominator is not
on the lines read, so the recovery of all causative mutations has no denominator;
the authors attribute the shortfall to lower expression and to splice changes
accompanying maturation.

---

# Bucket 2 — already said, from another source (0)

Empty, and deliberately. Five records reach a study the chapter reaches through a
different document, and four of those — NEU-186, NEU-363, NEU-381, NEU-511 — are
split cases where part of the content is already in the prose. A split record is
bucketed by the part the chapter **lacks**, so all four sit in bucket 1 with the
overlap named in place. No record in the set is wholly duplicated by a sentence
the chapter already carries.

# Bucket 3 — out of the chapter's scope, or belongs to a different chapter (2)

**NEU-124** and **NEU-125**, the tau-directed oligonucleotide that has reached a
phase 2 efficacy trial and the phase 1b study before it.

The compound lowers tau rather than redirecting its splicing. Both records say so
in their own notes and both decline a tier for that reason — "the drug is not
isoform-selective" — which is the project's inclusion test failing. NEU-124's note
goes further and forbids grouping it with nusinersen and risdiplam as a
splice-switching drug.

There is no sentence in chapter 7 that needs them. `#sec-mapt` is about a ratio
and these records are about an amount. The chapter's opening at L10–15 looked
like a hook — "Splicing-directed drugs hold approval in two diseases, a third
programme has reached a controlled trial" — and is not one: the two diseases are
spinal muscular atrophy and Duchenne dystrophy and the third programme is
zorevunersen in Dravet syndrome, all three written and all three cited. Nothing
there is waiting on a tau drug.

No other chapter claims them either. `research/ALLOCATION.md` gives chapter 12
"Emerging proteoform-selective modalities" with chapter 7 secondary, and this
compound is not proteoform-selective. **So they belong nowhere in the book as it
is planned, and that is the finding.** If a later pass wants a clinical anchor for
the tau section, this pair is the only material in the file that offers one, and
it offers a negative: the one tau oligonucleotide in controlled trials is not
doing what the section describes. Writing that is a scope judgement the book would
have to own in its own voice; neither record states it.

Three further scope judgements, recorded because each is the closest the other 32
come to this bucket:

- **NEU-230** measures clinical ascertainment rather than splicing, and chapter 10
  owns "turning RNA evidence into a clinical variant classification". It stays in
  chapter 7 because chapter 7 owns the CFTR tract-length paragraph the record
  pairs with, and because the chapter cited it once already. Chapter 10's own CFTR
  sentence concerns a functional threshold in carriers and does not use these
  figures.
- **NEU-512**'s subject document is about manipulated potency-assay data, which is
  out of this book's scope entirely. Only the naming and approval half is triaged
  into bucket 1, under the record's own instruction on how the document must be
  described.
- **NEU-511** is a regulatory primary in a chapter that cites regulatory reviews,
  approval datasets and trial registrations throughout; `ALLOCATION.md` puts
  approved splice-switching drugs in `#sec-sma` and `#sec-dmd` with chapter 12
  secondary, so it is chapter 7's.

# Bucket 4 — superseded by a later record on the same point (0)

Empty. What was actually done, stated so the claim can be audited: every record
sharing a `topic:` string with one of the 34 was listed and its **claim** read —
85 records — and all 27 bibkeys were checked against every other research file by
key, by DOI and by distinctive figure. Notes were read in full for the 34 and for
six related records only, so a supersession hiding in an unread note would not
have been seen.

On that evidence the three candidate pairs all fail the test that a later record
must carry everything the earlier claim states:

- **NEU-178 against NEU-413.** 413 gives the aggregate fraction from the full text
  and names no cell subtype; 178 names the subtypes from the abstract line and
  gives no fraction. 413's own note says so, and LEAD 87 says the standing lead
  "needs narrowing, not striking". Promotion is not supersession.
- **NEU-313 against NEU-443 and NEU-444.** The two later records promote a
  qualifier in 313's note; neither carries 313's figures.
- **NEU-363 against NEU-357.** Not a later record on the same point: the two count
  differently-attributed versions of one adverse event, which both records and
  `PROMOTIONS.md` say must be kept apart. The chapter's choice of NEU-357's
  denominator makes NEU-363's CSF half redundant by editorial decision, not
  superseded.

**NEU-186 against NEU-189** is the nearest miss and also not supersession: the
record states that NEU-189 takes the sitting figure from the regulator's review
while this record carries the protein measurement, a different quantity.

---

# Counts

| bucket | count |
|---|---|
| 1. Says something the chapter needs and does not say | **32** |
| 2. Already said, from another source | **0** |
| 3. Out of the chapter's scope, or belongs to a different chapter | **2** |
| 4. Superseded by a later record on the same point | **0** |
| **total** | **34** |

**Twenty of the 32 in bucket 1 were already asked for in writing** — NEU-034,
178, 185, 188, 194, 197, 201, 229, 230, 239, 313, 353, 363, 381, 413, 443, 444,
504, 511, 512 — by a `PROMOTIONS.md` item, by its dropped-for-budget list, or by
R3's or R4's closing judgement. For those twenty the triage is not a new finding;
it is a queue that has not been worked. The remaining twelve rest on this pass's
own reading and are listed separately above so they can be rejected cheaply.

# Reading log

- **34 records read in full** — claim, note, confidence, source block, evidence
  block and `figure_idea` where present: NEU-014, 034, 124, 125, 159, 173, 178,
  185, 186, 188, 194, 197, 201, 228, 229, 230, 239, 265, 266, 267, 280, 283, 285,
  309, 313, 353, 363, 381, 413, 443, 444, 504, 511, 512.
- **85 related records: claim read in full**, being every record in the file that
  shares a `topic:` string with one of the 34. All 85 sit on bibkeys the chapter
  cites. Four of them hold a claim no sentence uses and are named in the table
  above: NEU-269, NEU-414, NEU-442, NEU-503.
- **Notes beyond the 34 were read for six records and no more.** In full:
  NEU-296. Truncated at 700 characters: NEU-273, NEU-312, NEU-441, NEU-442,
  NEU-503. For every other record in the file, including NEU-171, NEU-172,
  NEU-184, NEU-357 and NEU-414, only the claim was read. So where this file says
  what another record's note holds, it is reporting `PROMOTIONS.md` or a prose
  review rather than a reading of the note; W6-2's attribution of the 56-variant
  overlap to NEU-312's note is the one such case that bears on a verdict above.
- **Leads:** all 107 entries were machine-filtered for the 34 ids (no hits — no
  lead names any of them) and then by topic term; 24 matched and were read in
  full. In the repository's own numbering those are LEAD 0, 3, 9, 16, 22, 25, 26,
  30, 31, 38, 40, 53, 54, 57, 70, 74, 75, 79, 84, 85, 87, 94, 100 and 106, of
  which 0, 3, 22, 25, 26, 40, 54, 70, 75, 79, 87, 100 and 106 bear on records in
  this set. The remaining 83 leads were not read and may hold more.
- **Also read:** the whole chapter (1,413 lines); `research/SCHEMA.md`;
  `research/AGENT-BRIEFS.md` in full; `research/ALLOCATION.md`;
  `research/reviews/ch07/PROMOTIONS.md` in full; `research/reviews/ch07/NOTES.md`
  (the disputes and cluster sections in full, the rest filtered);
  `research/reviews/ch07/prose/R3.md` and `R4.md` (the sections bearing on these
  ids, plus R4's header, coverage table and judgement); `R1.md` and `R2.md`
  filtered for these ids, no hits.
- Sources were **not** opened and `paperclip` was **not** run, per the hard rules
  for this pass.
