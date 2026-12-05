# Reviewer G — claim records against their sources

Block: `research/10-variants-qtl.yml`, **VAR-401 to VAR-455** (55 records, all present).
Brief 2 contract. Read-only on the repository; nothing outside this file was written.

The 55 records draw on **19 distinct sources**: 5 FDA documents, 9 PMC full-text papers, 5
numeric abstract-only records. Every cited line was opened with `paperclip cat` or read by a
within-document `grep` with the case spelled out in an alternation. `fda_6b5d9d4183dc` was
read from L18 to its last line L79 because a negative mattered there.

**Two corrections to my own method, made before this report was finalised.** Four
exploratory greps were truncated with `head` and six paperclip reads were piped through
`cut -c`, which the brief forbids. All of it was re-run clean. One truncated grep had
produced a false finding — I had reported a note on VAR-434 as unsourced when the fact is
at L22 of its document — and that finding is corrected below rather than removed. Every
line this report relies on has now been read without truncation.

## Preprints

**There are no preprints in this block.** Established three ways rather than from the
absence of a flag: no record carries `preprint:`; no `doc_id` is a preprint id (`bio_`,
`med_`, `arx_`); and `meta.json` for all nine PMC sources carries a journal DOI and a
`pub_year` that matches the record's `source.year` exactly in all nine cases (2019, 2020,
2021, 2022, 2023, 2023, 2025, 2025, 2026). So the "`preprint: true` beside a journal DOI"
case and the "published version replaced a figure in the same sentence slot" case do not
arise here. The newest-source risk in this block is a different one: `PMC13226723` is a 2026
British Journal of Cancer paper, and `meta.json` confirms it as the published version.

## Verdict table

`anchor` records whether the cited `lines:` carry the whole claim. `partial` means every
element is in the same document and I found it, but not at the line the record cites — worth
the writer's attention because `verify_claims.py` only proves the quote.

| id | verdict | anchor |
|---|---|---|
| VAR-401 | qualifier lost | partial |
| VAR-402 | ok | full |
| VAR-403 | qualifier lost | partial |
| VAR-404 | ok | full |
| VAR-405 | ok | full |
| VAR-406 | ok | full |
| VAR-407 | number wrong | partial |
| VAR-408 | number wrong | full |
| VAR-409 | ok | full |
| VAR-410 | ok | full |
| VAR-411 | ok | partial |
| VAR-412 | qualifier lost | full |
| VAR-413 | ok | full |
| VAR-414 | qualifier lost | full |
| VAR-415 | qualifier lost | full |
| VAR-416 | ok | full |
| VAR-417 | source metadata wrong | full |
| VAR-418 | source metadata wrong | full |
| VAR-419 | scope too wide | partial |
| VAR-420 | ok | full |
| VAR-421 | qualifier lost | full |
| VAR-422 | qualifier lost | partial |
| VAR-423 | ok | full |
| VAR-424 | tier wrong | full |
| VAR-425 | tier wrong | partial |
| VAR-426 | ok | full |
| VAR-427 | tier wrong | full |
| VAR-428 | ok | full |
| VAR-429 | ok | full |
| VAR-430 | ok | full |
| VAR-431 | ok | full |
| VAR-432 | ok | full |
| VAR-433 | ok | partial |
| VAR-434 | number wrong | partial |
| VAR-435 | ok | full |
| VAR-436 | ok | full |
| VAR-437 | ok | full |
| VAR-438 | ok | full |
| VAR-439 | ok | full |
| VAR-440 | ok | full |
| VAR-441 | ok | partial |
| VAR-442 | ok | full |
| VAR-443 | ok | full |
| VAR-444 | ok | full |
| VAR-445 | ok | full |
| VAR-446 | ok | partial |
| VAR-447 | ok | full |
| VAR-448 | ok | full |
| VAR-449 | ok | full |
| VAR-450 | ok | full |
| VAR-451 | ok | full |
| VAR-452 | qualifier lost | partial |
| VAR-453 | ok | full |
| VAR-454 | ok | full |
| VAR-455 | ok | full |

38 `ok`, 17 not. The block is well anchored at the level the verifier checks: every quote I
re-read was where the record said it was, every arithmetic string I recomputed closed, and
not one claim reversed a direction or promoted a proposal to a finding. The defects are
almost all in the sentence about the evidence.

---

## Detail blocks

```
VAR-401  qualifier lost
  claim says: "either lymph-node-negative Stage I or II or Stage II with one to three
    positive nodes, used alongside other clinicopathological factors"
  source says: both numbered indications restrict the population further, to patients
    about to be treated with adjuvant endocrine therapy and nothing else, and the preceding
    line restricts it again to patients who have had surgery with standard locoregional
    treatment. The claim's population is therefore wider than the cleared one: a patient
    receiving adjuvant chemotherapy falls outside both indications and the claim does not
    say so. The 10-year endpoint and the 4-or-more-nodes exclusion are exact.
  lines read: fda_ed47a042ea9e L20-L26, L60
```

```
VAR-403  qualifier lost
  claim says: "one of three risk categories, low, intermediate or high"
  source says: the cited line says exactly that of the device output, but the same
    document states in words, twice, that the number of bands depends on nodal status. L89
    introduces its analysis as using "the two or three" risk groups "by nodal status", and
    L113 reports the clinical result as three risk groups for the node-negative set
    (n=1047) and two for the node-positive 1-to-3-node set (n=382). L108 writes the
    classifier as High, Intermediate and Low "where indicated". So for one of the two
    cleared indications the report carries two bands, not three. I have not tried to turn
    that into a share of patients: the 1047 and 382 are one trial's analysed sets, not the
    cleared population. The record's real point, that the output is a score and a band
    rather than a subtype call, is sound.
  lines read: fda_ed47a042ea9e L64, L66, L89, L101, L105, L108, L113
```

```
VAR-407  number wrong
  claim says: "an earlier microarray-based 70-gene expression test"
  source says: the cited document never says 70. Untruncated greps for
    "70-gene|70 gene|70-Gene|70 genes|70-GENE" return nothing, and "\b70\b" returns a
    single hit inside a Cox-regression table at L91. The predicate is named only as
    "Agendia, MammaPrint K062694, K081092" at L110. The cited L114 carries the
    substantial-equivalence finding and nothing else: the predicate's microarray-and-single-
    site description is at L112, and the side-by-side comparison of intended uses and
    clinical studies that the claim describes runs across L111-L113. The 70-gene identity is
    anchorable elsewhere in this corpus — PMC9954278 heads a section "MammaPrint Test (also
    Called the 70-Gene Signature)" at L28 and tabulates 70 genes at L41 — but that is a
    review and a separate source, already in this block as VAR-449.
  lines read: fda_ed47a042ea9e L110-L114 and two untruncated greps; PMC9954278 L28, L41
```

```
VAR-408  number wrong
  claim says: "the formalin-fixed version of the 70-gene test"
  source says: the prognostic-marker-only indication is exact at L24. The number 70 is
    absent from the whole document: an untruncated grep for
    "70-gene|70 gene|70-Gene|70 genes|\b70\b" over all of it returns nothing. The device
    description at L48 calls it a microarray-based gene expression analysis and states no
    gene count anywhere.
  lines read: fda_6b5d9d4183dc L18-L79 and one untruncated grep
```

```
VAR-412  qualifier lost
  claim says: "across 255 unique RNA samples from 14 tissue types"
  source says: every figure checks out — L192 gives the 255 samples, the 14 tissue types
    and the combined positive agreement of 87.29, L203 gives both intervals, L189 gives the
    three-method composite and the reason one method could not serve. What is lost is who
    chose the samples. L192 says the 35 enriched samples were selected because the device
    under test, or a predecessor of it, had already called them fusion-positive. So one of
    the two arms the 87.3 per cent is a weighted average of was enriched using the device as
    its own selector, and the composite reference was then asked to confirm the device's own
    positives. Neither the claim nor the note says by what the pre-selection was done, and
    that is the fact that decides what the positive-agreement figure is worth.
  lines read: fda_d5245f767e6b L188-L192, L203
```

```
VAR-414  qualifier lost
  claim says: "across 35 samples pre-selected as fusion-positive"
  source says: the counts are exact and the footnote arithmetic closes (35 x 24 = 840;
    840 - 25 - 4 - 2 = 809). The same omission as VAR-412 and it bites harder here: L192
    names the selector as the assay under test or its predecessor, so the four false
    positives are calls the device made on material the device had itself nominated and the
    composite then failed to confirm. This is the record a chapter will reach for when it
    wants a raw false-positive count.
  lines read: fda_d5245f767e6b L192, L194, L195
```

```
VAR-415  qualifier lost
  claim says: "An independent laboratory-developed RNA-plus-DNA exome assay"
  source says: the word "independent" asserts the opposite of what the document shows. The
    byline at L3 lists 32 authors and L4 gives one affiliation for all of them, BostonGene
    Corporation. The paper calls the assay its own throughout, writing of "our LDT" at L116
    and "our NGS LDT" at L119 and of assessing the performance of the laboratory-developed
    test at L71. This is a manufacturer validating its own assay with no second party
    anywhere in the authorship, which is the one thing the sentence tells the reader is not
    so. The measured figures at L177 are exact.
    Second, smaller point on the same record: the claim renders the paper's 69 "de novo"
    fusions as fusions "not previously described in those samples". In that sentence the
    paper uses de novo for calling without a predesigned probe set, which it contrasts with
    predesigned panels in the next clause, not for novelty of the fusions.
  lines read: PMC12170858 L3, L4, L71, L116, L119, L176, L177
```

```
VAR-417  source metadata wrong
  claim says: (the claim is sound; the defect is in source)
    source.title: "CANTRK"
  source says: the corpus record is genuinely degraded — `meta.json` for doc 171996773
    carries only a title and a DOI, and the title there is the bare acronym, which is what
    the note reports and why the note is right that the fields needed resolution. But the
    record now carries a Crossref-resolved author list and journal while the title was left
    as the acronym, so `references.bib` will render a work called "CANTRK". The full title
    is available inside this corpus, in the reference list of the companion paper already
    cited in this block: PMC10136625 L88 gives the full title, the journal, the DOI and
    pages 168-174.
    Scope of what that line corroborates: L88 prints ten author names before truncating, and
    nine of them are also on the consensus paper's own byline. The rest of the recorded
    author list is Crossref's and I could not check it against this corpus.
    Not a defect, for the record: source.year 2023 against the reference list's 2022 is the
    online-versus-issue gap the schema expects, and no claim in the pair states a year.
  lines read: 171996773 meta.json and L1; PMC10136625 L88
```

```
VAR-418  source metadata wrong
  claim says: (the claim is sound; the defect is in source)
    source.title: "CANTRK"
  source says: identical to VAR-417 and from the same `meta.json`. Recorded on both halves
    of the pair because these two records are the only places the title appears, so a fix
    applied to one would leave the other.
  lines read: as VAR-417
```

```
VAR-419  scope too wide
  claim says: "each reported into the medical record after clinical confirmation"
  source says: not each. L77 states that the fusions from 50 of the 229 patients were
    selected for orthogonal confirmation in the laboratory, and that all 50 of those were
    confirmed. The figure legend at L44 puts it as "In many cases". The cited L17 says only
    that, following clinical confirmation and reporting, the fusions proved medically
    meaningful — a general statement, not a per-fusion one. So a subset was confirmed and
    the claim makes a universal of it. Note the unit shift the source itself makes: the 67
    are fusions and the 50 are patients, so 50-of-67 is not a ratio the document supports
    either. The cohort description and the 29.3 per cent are exact at L17.
  lines read: PMC8642973 L17, L31, L44, L77
```

```
VAR-421  qualifier lost
  claim says: "only filtering plus a known-fusion rescue list brought precision to 80 per
    cent while holding sensitivity at 100 per cent"
  source says: exact for the two-caller arm. The same line reports the three-caller arm,
    which is the configuration the laboratory actually deployed — both L17 and L44 state the
    pipeline requires overlap of at least three callers — and there precision is 90.3 per
    cent before filtering and 100 per cent after filtering plus the rescue list, at 100 per
    cent sensitivity throughout. So the claim's 80 per cent is the ceiling of a
    configuration the authors rejected, stated without the one that replaced it, and 80 is
    the figure a chapter will quote as what fusion calling can reach.
    Second point, same record: the comparison is the pipeline developers' own. The seven
    individual callers are third-party tools and the ensemble is these authors', whose own
    summary at L31 is that it outperformed every single-algorithm method they evaluated. The
    tier is accurate about what was done and silent about who did it to whose method.
  lines read: PMC8642973 L17, L31, L44, L45
```

```
VAR-422  qualifier lost
  claim says: "so a twenty-seven-fold difference in calls bought no detectable difference
    in what mattered"
  source says: the two cited rows are exact (L38, L43), the header at L36 confirms the
    units as average fusions called per case and sensitivity out of 67, and 1909/71 = 26.9.
    The inference in the final clause is not what the full table shows. All seven rows,
    L37-L43: 54 calls / 88.1 per cent, 1909 / 92.5, 34 / 86.6, 1554 / 89.6, 1134 / 97.0,
    37 / 85.1, 71 / 94.0. The three lowest-call callers hold the three lowest sensitivities,
    and the table's highest sensitivity belongs to a caller making 1,134 calls per case. One
    row, the 71-call one, is the outlier, and the claim is built from it and the table's
    maximum. The note is honest that these are the extreme and the best-balanced; the claim
    states the conclusion generally.
    Second point: the sensitivity denominator is not independent of the callers. The 67
    clinically relevant fusions are the consensus pipeline's own filtered and curated output
    (L17, L77), so each caller is scored against a truth set that the ensemble of those same
    callers defined. The note says the denominator cannot capture fusions every caller
    missed, which is right; it is the denominator's provenance, not only its incompleteness,
    that a sentence about caller agreement would need.
  lines read: PMC8642973 L17, L36-L43, L77
```

```
VAR-424  tier wrong
  claim says: (the claim matches its line)
    note says: "tier: clinical cohort reclassification with the denominator for each
    starting category"
  source says: one of the two categories has no denominator. The source gives the 22 per
    cent once and with no denominator anywhere — an untruncated grep for
    "NOS|not otherwise specified" over the whole document returns the cited line only. The
    10.3 per cent on that same line does carry 61/595 and is exact, so the tier is half
    true.
    Why this is worth the writer's time: the note says these are the two subgroups behind
    the whole-cohort 11.9 per cent, and they cannot be shown to be. The same line gives
    94/788 overall. If the remaining patients are the NOS group, 788 - 595 = 193 and 22 per
    cent of that is about 42, so 61 + 42 is about 103, not 94. For the figures to close the
    NOS group would have to be about 150, leaving 43 patients in neither category. A third
    reading is open too, that some NOS reassignments fall in the 105 patients the same line
    says had diagnoses "confirmed or refined" rather than altered. The source does not
    settle which, and the record carries none of the three.
  lines read: PMC12076812 L24 and one untruncated grep over the whole document
```

```
VAR-425  tier wrong
  claim says: (the claim is exact)
    note says: "tier: orthogonal confirmation of calls in a consecutive clinical series"
  source says: the paper never says consecutive. An untruncated grep for
    "consecutive|Consecutive" over the whole document returns no matches. What it describes
    is a cohort of 517 cases whose standard treatment options were exhausted (L10), analysed
    in a routine diagnostics set-up (L41) — a referral series selected by exhausted
    treatment options, which is a different sampling design. "Consecutive" is the word that
    would license reading this cohort's rates as a service's rates.
    The claim's own figures are exact at L24, and the note's account of the cross-testing
    holds in full: L25 says the cross-comparison was possible for only two of the six, both
    unconfirmed by the other panel, blocked for one by limited material and for three
    because the other panel lacked primers.
  lines read: PMC6769558 L10, L24, L25, L41 and one untruncated grep
```

```
VAR-427  tier wrong
  claim says: (the claim is exact)
    note says: "tier: operational performance in a consecutive clinical series"
  source says: same absence as VAR-425, and it matters more here because this record's
    content is the dropout rate itself. The rates, the six-to-nine working days and the
    two-to-six-hour hands-on times are exact at L10; the note is right that the dropout
    denominators exceed the analysed cases and that median macrodissected purity was high
    (L20 gives 80 and 70 per cent, range 10 to 95). L20 also gives the two causes of
    dropout, poor RNA quality and tumour cellularity under 10 per cent, which is useful
    beyond this record and is in no claim. But "consecutive" is the project's word, and it
    is what turns these numbers into a statement about routine practice.
  lines read: PMC6769558 L10, L20, L50 and one untruncated grep
```

```
VAR-434  number wrong
  claim says: "copy-number alterations and selected rearrangements in 324 genes"
  source says: the claim's word order puts the rearrangements inside the 324, and both the
    indications-for-use line and the device description contradict it. L10 scopes the 324 to
    substitutions, indels and copy-number alterations, then adds select gene rearrangements
    without a count. L22 gives the composition: coding exons from 309 genes, one promoter,
    one non-coding RNA, and select intronic regions from 34 commonly rearranged genes, of
    which 21 also have their coding exons covered, summing to 324 genes in total. So
    rearrangement detection rests on 34 genes, not 324.
    **Correction to my own earlier finding.** I first reported the record's note — intronic
    capture regions in 34 genes — as present nowhere in the document. That was wrong and came
    from a truncated grep. The note is correct and well sourced, at L22, which the record
    does not cite. The defect is therefore that the claim contradicts its own note, and that
    the line settling it is uncited.
    "With no RNA input" remains an inference rather than a statement, but a well-founded one:
    L21 and L22 describe a single DNA extraction method and a DNA-only workflow.
  lines read: fda_21bca1fe96d8 L10, L21, L22, L23 and three untruncated greps
```

```
VAR-452  qualifier lost
  claim says: "a splice variant only with a splice score of exactly 1"
  source says: literally correct at L104 and misleading without the footnote that the cell
    itself points to. Footnote 5 at L109 says the splice score rises by 0.1 for each
    supporting read at the junction and is capped at 1. So requiring a score of 1 is a
    threshold of ten supporting reads, not a binary flag, and it is twice as strict as the
    fusion rule's five reads, which the claim states plainly. As written, the fusion rule
    looks like the one with a read requirement and the splice rule like a yes/no switch.
    The note states the wrong reading outright, calling the score "a binary requirement" and
    reading that as consistent with all-or-nothing splice reporting. Footnote 4 at L108 also
    makes the fusion score a weighted composite of read count, contig length, breakpoint
    homology and other metrics, which the claim's "fixed numbers in the labelling" flattens,
    though less materially.
  lines read: fda_d5245f767e6b L104, L107-L110
```

---

## Claims about the evidence: independence and authorship

The task asked me to look hardest here and to check bylines myself rather than trust a note.
I read `L3`-`L8` of every full-text source in the block. Five findings. Only the first
changed a verdict; the rest are defects in `note:` fields, which matters because the digest
does not show notes to the writer, so an undeclared overlap reaches the chapter as two
independent sources.

**1. VAR-415 and VAR-416 are the assay manufacturer's validation of its own assay.**
Verdict-level for VAR-415, where the claim says "independent" (above). VAR-416's claim makes
no such assertion so it stands, but its note is silent too: both records rest on
PMC12170858, whose 32 authors share the single affiliation BostonGene Corporation at L4 and
which calls the assay "our LDT".

**2. VAR-417/VAR-418 and VAR-437/VAR-438/VAR-453 are the same authors, declared on one side
only.** The ring study (doc 171996773) and the consensus survey (PMC10136625) are treated
across the block as two sources. PMC10136625 L3 gives 18 authors — Stockley, Lo, Box, Gomez
Corredor, DeCoteau, Desmeules, Feilotter, Grafodatskaya, Hawkins, Huang, Izevbaye, Lepine,
Papadakis, Park, Sheffield, Tran-Thanh, Yip, Sound Tsao — and the paper calls itself "a
partner activity to the CANTRK study" at L33 and "a companion activity" at L62. Nine of
those names are printed in the CANTRK citation at L88 before it truncates; the remaining
overlap rests on the Crossref-filled author field of the abstract-only record, which this
corpus cannot confirm. Even on the nine names I can read, this is one group reporting twice.
VAR-437's note does carry the laboratory overlap and it **holds**: L35 says the working
group represented sixteen participating CANTRK laboratories plus one additional one. But
laboratory overlap is the weaker fact. VAR-438, VAR-453, VAR-417 and VAR-418 mention neither
overlap, and VAR-437 does not say the authors are the same people.

**3. VAR-425/VAR-427 and VAR-439/VAR-440 are the same laboratory, undeclared on both
sides.** The dropout-and-turnaround records rest on PMC6769558 and the cost records on
PMC13226723. Comparing the bylines directly: PMC6769558 L3 ends with Kazdal, Budczies,
Schirmacher, Penzel, Endris and Stenzinger, affiliated at L4 to the Institute of Pathology,
University Hospital Heidelberg; PMC13226723 L3 contains Kirchner, Schirmacher, Budczies,
Kazdal and Stenzinger, affiliated at L4 to the Institute of Pathology, Heidelberg University
Hospital. Five shared authors including the senior author of both and the first author of
the earlier paper, at the same institute. None of the four records mentions it, and
`notes-ch10` already lines these up as separate evidence, a "cost and time" section
following a "specimen quality" section.

**4. VAR-423/VAR-424 rest on a study with a sequencing company in its author block.**
PMC12076812 L5 gives "Genecn-Biotech, Hangzhou" among the affiliations, in a paper titled
"Superiority of targeted RNA sequencing …" whose findings favour the RNA panel. This corpus
does not map individual authors to affiliation lines — brief 1 is explicit that it never
does — so the honest statement is that the affiliation block includes a commercial
sequencing company, not that a named author works for it. Neither note mentions it, nor the
title's own "superiority" framing.

**5. VAR-442/VAR-443, and the guideline records.** The MINDACT author list as recorded
includes van 't Veer, Bernards and Glas. The source is abstract-only, its `meta.json`
carries no affiliations and the single line L1 carries none, so I cannot settle from this
corpus whether any author is affiliated with the test's manufacturer, and I will not assert
it from memory. What I can say is that both notes are silent on the question brief 1
requires a note to answer, for the pivotal trial of a commercial test. Separately, Harriet
Feilotter appears in the bylines of the Ontario guideline (PMC9029123 L3), the ring study
and the consensus survey, so VAR-446/447/448 are not fully independent of
VAR-417/418/437/438/453 either — one shared author across unrelated topics, much weaker than
findings 2 and 3, but the records say nothing.

---

## Defects in `note:` fields of otherwise-ok records

A note is where a writer learns why a number cannot be stated simply, so a wrong note is
worse than a missing one.

**VAR-408's note mistakes a laboratory-developed test for a cleared one, and conflates two
device generations.** It says to hold the record against VAR-442 and VAR-444, because "both
cleared signatures are labelled prognostic-only, while the trials that drove their adoption
used them to decide whether to give chemotherapy". VAR-444 is TAILORx, the 21-gene assay,
and VAR-449 in this same block records that that assay never required FDA approval because
it is a laboratory-developed test (PMC9954278 L31, confirmed). The two cleared signatures
here are the 50-gene (VAR-401) and the 70-gene (VAR-408); the 21-gene has no clearance, so
the note pairs the wrong trial with the wrong clearance. The argument it is building is
sound for VAR-442 and does not apply to VAR-444.
The same note adds that "the 70-gene test is the predicate for the 50-gene one (VAR-407)".
True of the product line and false of the documents cited: K130010's predicate is MammaPrint
K062694 and K081092 (L110), the earlier fresh-tissue microarray clearances, whereas VAR-408
and VAR-409 anchor MammaPrint FFPE K201902, a 2020 device whose own predicate is MammaPrint
FFPE K141142 (L46) and which postdates the 2013 Prosigna clearance by seven years. A later
device cannot be the predicate for an earlier one.

**VAR-452's note states the wrong reading of its own threshold** (binary splice score), and
**VAR-434's claim contradicts its own note** about the 34 rearrangement genes. Both covered
in the detail blocks.

**VAR-409's note points at a line whose content no claim carries.** It says the eligible
population "is stated on the next line, cited by VAR-408". Literally true — the population
is at L24 and VAR-408 does cite L24 — but VAR-408's claim is about the prognostic-marker-only
indication and does not carry the population. A writer following the note will look for a
citable population and find none.

**VAR-409's and VAR-408's records omit what kind of submission they are reading.** Reading
K201902 in full shows it is a scanner-modification 510(k): the device is substantially
equivalent to MammaPrint FFPE K141142 with "identical indications for use", the only change
being permission to use a different Agilent scanner model (L55), and its only clinical
evidence is a 345-patient RASTER analysis carried over from that earlier submission
(L70-L76). The indications the two records quote are exact, but nothing in either record
tells a writer that this document is not a fresh clinical clearance.

**VAR-446's note understates its own source.** The note says the recommendation is "should
consider, not should use", which makes the assay "an adjunct to a decision rather than the
decision". Recommendation 1 at L48 is indeed "should consider" and the claim captures it
accurately. But L14 lists five recommendations, and 2 through 4 go further: a low-risk result
may be used to support a decision not to give adjuvant chemotherapy, a high-risk Oncotype DX
result to support offering it, and in postmenopausal patients with one to three nodes
chemotherapy may be withheld on a low-risk Oncotype DX or MammaPrint score. None of that is
recorded anywhere in the block. The chapter's tension — cleared labelling says
prognostic-only, practice uses the result to choose chemotherapy — is stronger than VAR-446
alone can support, and the records do not hold the part that makes it strongest.

**VAR-447's claim glosses one clause.** "because they use different scoring and
classification systems their results are not interchangeable, so the guideline deliberately
does not say which assay is better." L46 states three things separately and connects none of
them: that the purpose is not to identify which assay is better, that no prospective study
has compared them head to head, and that the assays use different scoring and classification
systems. "Not interchangeable" is the record's phrase. The substance is defensible from L52
in the same document, which VAR-448 anchors, so I left the verdict at ok; the sentence reads
as the guideline's reasoning when it is the record's.

**VAR-444's opening pointer invites the error VAR-408's note made.** The claim opens "The
larger trial of the other signature". The claim then names the 21-gene recurrence score, so
it is resolvable on the page, but in a digest "the other signature" reads naturally as the
other *cleared* signature, which is what VAR-408's note took it for. Flagging the wording,
not the content.

**VAR-442's framing clause cannot be checked against its line, and I am leaving it at ok.**
The claim opens "The evidence that moved one expression signature into practice was a
randomised trial of the decision rather than of the test". The abstract says the trial sought
to provide prospective evidence of clinical utility; it says nothing about what moved the
test into practice. The clause is also worth watching against this block's own chronology:
the 70-gene test's US clearances are dated 2007 and 2008 (K062694 and K081092, named at
K130010 L110) and this trial published in 2016, so the trial cannot be what made the test
available, though it could be what made it used. I considered `scope too wide` and did not
use it, because every checkable element of the claim is exact and nothing I read contradicts
the clause — but a writer cannot verify it, and the second half of the sentence, that the
design tested the decision rather than the test, is well supported by the abstract's own
description of the randomisation.

**Numbers living in notes.** Fourteen notes in this block carry figures the number gate
cannot index, among them VAR-412 (87.3, 35, 220), VAR-413 (92.3 per cent, 12 of 13), VAR-414
(813, 99.94, 60.3), VAR-416 (0.1 FFPM, F1 0.95 and 0.91), VAR-407 (302 and 131 patients,
both confirmed at L113), VAR-422 (34 to 1,909; 85.1 to 97.0), VAR-427 (292, 237, 285, 232)
and VAR-449 (10,253). I checked each against the lines and they are right. Flagging the
pattern rather than each instance: the two most likely to be wanted by a chapter sentence are
VAR-413's 92.3 per cent positive agreement in the unselected arm and VAR-414's raw four in
813, both of which are the honest form of the headline figures and neither of which is
currently citable.

---

## `research/reviews/notes-ch10.md` — does it hold where it touches this block?

Checked against the documents, not against the records. Nineteen statements hold, four fail,
three are incomplete, one holds only in a narrower sense than it is written.

**Holds (19).**
- VAR-403 "the cleared output is a score and a three-level risk band" — holds as far as the
  cited line goes, with the nodal-status caveat in my VAR-403 block.
- VAR-402 "the labelling explicitly excludes diagnosis, therapy-response prediction and
  therapy selection" — exact at L62.
- VAR-405's two retrospective studies over 2,485 archived patients — exact at L81.
- VAR-406's attrition — exact at L83, and the three subtractions close:
  1620 - 25 = 1595, 1595 - 73 = 1522, 1522 - 44 = 1478, and 1478/1620 = 91.2 per cent.
- VAR-451's distributed-test clearance against a single-site predecessor — exact at L112.
- VAR-450's "6.75 score units are reliably distinguishable on a 0-to-100 scale" — exact at
  L77.
- VAR-430 "splice variants in exactly one gene, against 517 genes for DNA variants" — exact
  at L19.
- VAR-413 and VAR-414 "zero false positives in 5,280 outcomes on unselected samples against
  four in 840 on pre-selected ones" — both footnote arithmetic strings close at L195 and
  L200.
- "VAR-412's 99.99 per cent and VAR-415's above 99.9 share no denominator" — correct and well
  put; gene-by-sample outcomes at L199 against confirmed calls at L177.
- VAR-421's "precision of 35 per cent at two-caller consensus and 1.1 per cent for one
  caller" — exact at L45. See the incomplete list for what is left out.
- VAR-416 "set by fusion transcript abundance rather than by tumour purity alone" — exact at
  L176, all three purity bands.
- VAR-417 "the partner gene was not in the panel design" in 10 of 16 laboratories — exact at
  L1 of 171996773.
- VAR-418 "only 6 of 11 fusions detected by every laboratory" — exact, same line.
- VAR-420 "names read-through transcripts as a false-positive source" — exact at L30, where
  it is one of two named sources.
- VAR-425 "6 of 40 positive calls in a 517-case series were unconfirmable by Sanger
  sequencing" — holds at L24; the paper's own word is that they could not be confirmed and it
  draws no conclusion that they were artefacts, which the record's note carries.
- VAR-426 "a third … untestable, 26.0 per cent … and 7.2 per cent" — exact at L545, where 70
  of 208 is 33.7 per cent.
- VAR-428 "above 6 is sequenced, below 3 is impossible, and a trial policy excludes below
  5.5" — exact at L66.
- VAR-439, VAR-440 and VAR-441's cost and turnaround figures — exact at L34, L44 and L58, and
  VAR-441's note on thirty barriers is at L26, L37 and L55.
- VAR-447 and VAR-448 — exact at L46 and L52. And the file's own observation that every
  measurement in the block counts adopters and never all laboratories is correct and is the
  right distinction; PMC10136625 is internally inconsistent here, saying 17 CANTRK
  laboratories at L62 and sixteen plus one at L35, and VAR-437's note follows the more
  careful line.

**Fails (4).**
1. **"Both cleared signatures … Both were then tested in 6,693 and 10,273 patients as the
   basis for withholding chemotherapy (VAR-442 to VAR-445)."** The 10,273-patient trial is
   TAILORx, which tested the 21-gene assay, and that assay is not a cleared signature —
   VAR-449 and PMC9954278 L31 say it never needed clearance. The two cleared signatures are
   the 50-gene and the 70-gene, and only the 70-gene has a trial in this block. The same
   conflation sits in VAR-408's note, so fixing one will not fix the other.
2. **"Both cleared signatures are prognostic-only and explicitly not for therapy selection
   (VAR-402, VAR-408, VAR-409)."** Half right. The explicit three-part exclusion is in the
   50-gene clearance at L62, and for the *older* MammaPrint clearances in that same
   document's equivalence table at L112. It is **not** in K201902, which VAR-408 and VAR-409
   cite: I read that document to its end and the strongest statement in it is
   prognostic-marker-only, at L24 and again at L53. VAR-402's own note gets this right by
   scoping the identical restriction to the equivalence table; the notes file drops the
   scope.
3. **"The words 'intrinsic subtype' appear in neither that clearance nor the later one for
   the same device, by grep."** False for K130010: "Intrinsic Subtypes" is at L117, in the
   reference to Parker et al. 2009, and L64 describes the four PAM50 molecular subtypes.
   True for the later clearance — I found K141771 in the corpus as `fda_477aa8e20925` and a
   grep for "Intrinsic|intrinsic|subtype|Subtype" over it returns nothing at all. VAR-402's
   note states the claim correctly because it scopes it to the indications for use, where it
   holds for both documents. As written in the notes file the statement is checkable and
   wrong, and this is the only place where the file treats as searched a document I had to
   go and find.
4. **"VAR-422 makes the filtering visible: 1,909 candidate calls per case against 71 at the
   same sensitivity."** The two sensitivities are 92.5 and 94.0 per cent, which is not the
   same, and across all seven rows the low-call callers are the low-sensitivity ones. See the
   VAR-422 detail block.

**Incomplete rather than wrong (3).**
- **"VAR-431 is that single gene's entire validation: 16 samples, 3 positives, agreement 100
  per cent with a confidence interval from 44 to 100."** The 44-to-100 interval is the
  positive agreement's, on 3 of 3. The document at L186 also gives negative agreement of 100
  per cent on 13 of 13 with an interval of 77 to 100, which the record carries correctly and
  the notes file drops. Both record figures reproduce as Wilson intervals on those
  denominators, which is my own computation, not the document's statement — the document
  names Wilson for a different table, at L201, and names bootstrap for the fusion tables.
- **"VAR-421 … rising to 80 after filtering."** True of the two-caller arm and silent on the
  three-caller arm the laboratory deployed, which reached 100 per cent precision at 100 per
  cent sensitivity on the same line. The file inherits the gap from the record.
- **"And no clinical assay anywhere in this corpus reports an isoform ratio or a
  percent-spliced-in value."** Outside my block's records and not tested; nothing in VAR-401
  to VAR-455 contradicts it. I note only that the "binary" characterisation of the splice
  gate in the same paragraph is wrong, for the reason in my VAR-452 block.

**Holds only in a narrower sense than written (1).**
- **"Routine dropout in a working service is far lower, 2.4 and 2.1 per cent."** True, but
  only against the right comparator. L20 of PMC6769558 gives the causes of those dropouts as
  poor RNA quality and tumour cellularity under 10 per cent, so they are failures on material
  that reached the laboratory and the comparable figure in VAR-426 is the 7.2 per cent
  sequencing failure, not the 33.7 per cent total — 26.0 points of which are specimens that
  never arrived. Set against 33.7 the sentence compares two different things.

---

## Shared `(doc_id, lines)` anchors

Scanned all 355 records in the file, not only the block, for anchors a block record shares.
Six pairs. All six are legitimate under the widened rule — the quotes do not overlap and the
two records state different findings — but two are undeclared on both sides.

**Declared on both sides, correctly:** (171996773, L1) VAR-417 and VAR-418; (43760681, L1)
VAR-435 and VAR-436; (56141821, L1) VAR-442 and VAR-443; (40591399, L1) VAR-444 and VAR-445.
Each note names the other record and says the spans differ. These are the abstract-only case
the rule was written for.

**Undeclared, needing a note on both sides:**
- **(PMC12076812, L21) VAR-035 and VAR-423.** VAR-035 quotes the sensitivity-and-specificity
  sentence, VAR-423 the seven-DNA-only-fusions sentence; non-overlapping. VAR-035 has no
  `note:` field at all, and VAR-423's note refers to "the chapter" rather than naming
  VAR-035. A further wrinkle: VAR-035's claim already asserts that orthogonal testing showed
  several DNA-only calls to be non-functional, which is the finding VAR-423 states with the
  counts, so the two overlap in content even though their quotes do not.
- **(PMC12076812, L24) VAR-034 and VAR-424.** VAR-034 quotes the whole-cohort sentence,
  VAR-424 the defined-subtype sentence; non-overlapping. VAR-034 has no `note:` and VAR-424's
  note again speaks of "the chapter". Combined with the arithmetic problem in my VAR-424
  block, this is the pair most likely to produce a visible error.

**A same-fact pair that is not an anchor collision but behaves like one.** VAR-410 (L6) and
VAR-430 (L19) state the same three figures — splice variants in one gene, fusions in 24
genes, small DNA variants in 517 genes — from two lines of one document that say it twice.
Different lines, so the anchor rule is satisfied and the duplication is the document's. But
only VAR-430's note declares it, saying the document states it here and in the indications
for use; VAR-410's note does not point back. A chapter citing both would cite one fact twice,
and the schema's reason for requiring the declaration on both sides applies unchanged.

## Other checks run, with results

- **Captions as sole anchors:** none in this block. The closest call is VAR-416, whose
  limit-of-detection bands could have been taken from the figure legend at L175; the record
  anchors L176 instead, which is body text and carries all three bands. VAR-423's note says
  the shared-gene count between the two panels is caption-only and was therefore left in
  `leads`, which is the rule applied correctly. VAR-414's quote is a table footnote giving
  arithmetic, not an authors' gloss on a figure.
- **`source.year` against years inside claim sentences:** two claims state a year, VAR-449
  ("a 2023 review", source.year 2023) and VAR-455 ("a 2022 review", source.year 2022). Both
  agree. No other claim in the block contains a year, including the FDA records where
  document date and recorded year differ for good reason — `fda_ed47a042ea9e` is a letter of
  12 July 2016 correcting a determination of 6 September 2013 (L2, L7) and carries
  source.year 2013, which VAR-401's note explains accurately.
- **FDA headers:** `fda_ed47a042ea9e` L2-L7 confirm the date and the correction;
  `fda_d5245f767e6b` L3 confirms PMA P230011, Illumina, approval 21 August 2024;
  `fda_21bca1fe96d8` L6 confirms P170019/S011, Foundation Medicine, 6 May 2020;
  `fda_fea764439d13` L0-L5 confirm NDA 214096 as a CDER multi-discipline review, and
  L747-L755 confirm that the enrolment-testing sentence VAR-454 cites describes the VISION
  study's METex14 cohorts. All four match their records. Two of these documents label their
  first line L0, so a `--lines N` request returns the label one behind; the records use
  labels throughout, which is what the schema requires.
- **Abstract-only `meta.json`:** all five carry a title and a DOI and nothing else. The
  CANTRK title is the one left degraded (VAR-417/418).
- **Tier strings:** every record uses a descriptive tier, correct for a chapter with no
  isoform to perturb, and I checked each against what the source did. Three are wrong:
  VAR-425 and VAR-427 for "consecutive", VAR-424 for claiming a denominator in each category.
- **Arithmetic:** recomputed every internal sum. 35 x 24 - 25 - 4 - 2 = 809;
  220 x 24 - 12 - 0 - 1 = 5267; 12/13 = 92.3 per cent; 1909/71 = 26.9; 809 + 4 = 813; the
  three ABCSG-8 attrition subtractions as set out above; 13 + 22 + 10 = 45; 285 + 232 = 517;
  94/788 = 11.9 per cent; 61/595 = 10.3 per cent; 138/208 = 66.3 per cent. All close except
  the VAR-424 case, which is the only one that does not.

## What I could not check

Nothing was returned `cannot check`: every cited line was readable and held what its record
said. Four things are genuinely outside what this corpus can settle, and a later pass should
not spend time on them:

- **Authors, journal and year for the five abstract-only sources.** `meta.json` carries a
  title and a DOI only. Those fields in the records are Crossref's, so this review could not
  verify them, with one partial exception: nine of the CANTRK names, its journal, DOI and
  pages are printed in the reference list of PMC10136625 at L88 and match.
- **Whether any MINDACT author is affiliated with the test's manufacturer** (finding 5 above).
- **Three statements inside `note:` fields** that rest on parts of their documents I did not
  open and that no claim depends on: VAR-439's list of excluded cost categories, which the
  paper puts in its Table 1; VAR-448's remark about low-risk scores in pre-menopausal
  patients, a later line of the same qualifying section; and VAR-454's PDUFA goal date.
- **Whether K201902's "prognostic marker only" was ever accompanied by a therapy-selection
  exclusion in the device's own labelling.** The exclusion exists for the earlier MammaPrint
  clearances, in K130010's equivalence table. K201902 itself does not carry one, and a package
  insert is not in this corpus.
