# Reviewer G — claim records against their sources

Block: `research/10-variants-qtl.yml`, **VAR-401 to VAR-455** (55 records, all present).
Brief 2 contract. Read-only on the repository; nothing outside this file was written.

Every cited line was opened with `paperclip cat` or a within-document `grep` with the
case spelled out in an alternation. Two FDA documents were read in full
(`fda_6b5d9d4183dc`, 96 lines) where a negative mattered. No paperclip read was piped
through `cut -c`; four exploratory greps earlier in the pass were, and everything those
touched was re-read cleanly before being relied on here.

## Preprints

**There are no preprints in this block.** Established three ways, not from the absence of
a flag: no record carries `preprint:`; no `doc_id` is a preprint id (`bio_`, `med_`,
`arx_`) — the 55 records use 15 distinct sources, 5 `fda_`, 5 `PMC`, and 5 numeric
abstract-only ids; and `meta.json` for each `PMC` source carries a journal name and a
journal DOI matching the record. So the "`preprint: true` beside a journal DOI" case and
the "published version replaced a figure in the same sentence slot" case do not arise
here. The newest-source risk in this block is a different one: `PMC13226723` is a
2026 British Journal of Cancer paper (DOI `10.1038/s41416-026-03422-0`), confirmed as the
published version in `meta.json`, not a preprint.

## Verdict table

`anchor` records whether the cited `lines:` carry the whole claim. `partial` means every
element is in the same document and I found it, but not at the line the record cites —
worth the writer's attention because `verify_claims.py` only proves the quote.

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
| VAR-424 | qualifier lost | full |
| VAR-425 | tier wrong | partial |
| VAR-426 | ok | full |
| VAR-427 | tier wrong | full |
| VAR-428 | ok | full |
| VAR-429 | ok | full |
| VAR-430 | ok | full |
| VAR-431 | ok | full |
| VAR-432 | ok | full |
| VAR-433 | ok | partial |
| VAR-434 | number wrong | full |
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
  claim says: "the US clearance covers two prognostic indications only, distant
    recurrence-free survival measured at 10 years in post-menopausal women whose disease
    is hormone-receptor-positive and either lymph-node-negative Stage I or II or Stage II
    with one to three positive nodes, used alongside other clinicopathological factors"
  source says: both numbered indications at L24 restrict the population further, to
    patients "to be treated with adjuvant endocrine therapy alone", and L23 restricts it
    again to patients who have had surgery with locoregional treatment to standard of
    care. The claim's population is therefore wider than the cleared one: a patient
    receiving adjuvant chemotherapy is outside both indications, and the claim as written
    does not say so. The two things the claim does state, the 10-year endpoint and the
    4-or-more-nodes exclusion, are exact.
  lines read: fda_ed47a042ea9e L20-L26, L60
```

```
VAR-403  qualifier lost
  claim says: "the regulated output of the test is a patient-specific report carrying a
    single score from 0 to 100 and one of three risk categories, low, intermediate or
    high"
  source says: L66 says exactly that, but the same document's clinical section shows the
    three-band output is the node-negative indication only. L101 reports three risk groups
    for the node-negative set (n=1047: low 487, intermediate 335, high 225); L105 reports
    two for the node-positive 1-to-3-node set (n=382: low 158, high 224). L108 states the
    cleared classifier includes "High, Intermediate and Low risk groups (where indicated)".
    So for one of the two cleared populations the report carries two bands, not three, and
    a chapter sentence built on this record would be wrong for roughly a quarter of the
    cleared patients. The record's parallel, that the output is a score and a band rather
    than a subtype call, is sound.
  lines read: fda_ed47a042ea9e L64, L66, L101, L105, L108
```

```
VAR-407  number wrong
  claim says: "the 50-gene assay was cleared by being found substantially equivalent to an
    earlier microarray-based 70-gene expression test"
  source says: the cited document never says 70. A within-document grep for
    "\b70\b|seventy|Seventy" returns one hit, a hazard-ratio table header at L91. The
    predicate is named only as "Agendia, MammaPrint K062694, K081092" (L110). The cited
    L114 carries the substantial-equivalence finding and nothing else: "microarray-based
    assay performed as a service at a single site" is at L112, and the side-by-side
    comparison of intended uses and clinical studies the claim describes is at L111-L113.
    The 70-gene identity is anchorable elsewhere in this corpus — PMC9954278 L28 heads its
    section "MammaPrint Test (also Called the 70-Gene Signature)" and L41 tabulates it as
    70 genes — but PMC9954278 is a review and is a separate source, already in this block
    as VAR-449.
  lines read: fda_ed47a042ea9e L110-L114, grep over the whole document; PMC9954278 L28,
    L41
```

```
VAR-408  number wrong
  claim says: "the formalin-fixed version of the 70-gene test carries an indication for
    physicians to use it as a prognostic marker only"
  source says: the prognostic-marker-only indication is exact at L24. The number 70 is
    absent from the entire document: a grep for "70-gene|70 gene" returns nothing, and a
    grep for "\b70\b|seventy|Seventy" over the full 96 lines returns nothing either. The
    document describes the device as "a microarray-based gene expression analysis of a
    tumor" (L48) and never states a gene count.
  lines read: fda_6b5d9d4183dc, full document (L18-L79), plus two greps
```

```
VAR-412  qualifier lost
  claim says: "across 255 unique RNA samples from 14 tissue types, scored over the panel's
    24 fusion genes, agreement with the composite of RNA whole-exome sequencing, a targeted
    NGS fusion panel and droplet digital PCR was 87.3 per cent positive (95 per cent
    confidence interval 67.8 to 96.4) and 99.99 per cent negative"
  source says: every figure checks out (L192 gives 255 samples, 14 tissue types and a
    combined PPA of 87.29; L203 gives 87.29% (67.83%, 96.35%) and 99.99% (99.98%,
    >99.99%); L189 gives the three-method composite and the reason for it). What is lost is
    who chose the samples. L192: the 35 "characterized" samples "were selected for the
    study because they were fusion positive with TSO Comprehensive assay or a predecessor
    assay". So one of the two arms that the 87.3 per cent is a weighted average of was
    enriched using the device under test as the selector, and the composite reference was
    then asked to confirm the device's own positives. The claim says only "255 unique RNA
    samples"; the note says only "35 samples pre-selected as fusion-positive". Neither says
    by what, and that is the fact that decides how much the positive-agreement figure is
    worth.
  lines read: fda_d5245f767e6b L188-L192, L203
```

```
VAR-414  qualifier lost
  claim says: "across 35 samples pre-selected as fusion-positive, scored over 24 fusion
    genes for 840 outcomes, there were 25 true positives, 4 false positives, 2 false
    negatives and 809 true negatives against the composite reference"
  source says: the counts are exact (Table 17 at L194, footnote at L195; 35 x 24 = 840 and
    840 - 25 - 4 - 2 = 809 both close). The same defect as VAR-412 and it bites harder
    here: L192 says the pre-selection was done with the assay under test or a predecessor
    assay, so the four "false positives" are calls the device made on material the device
    had itself nominated and the composite then failed to confirm. "Pre-selected as
    fusion-positive" leaves the selector unnamed, and this record is the one the chapter
    will reach for when it wants a raw false-positive count.
  lines read: fda_d5245f767e6b L192, L194, L195
```

```
VAR-415  qualifier lost
  claim says: "An independent laboratory-developed RNA-plus-DNA exome assay was measured
    against a different comparator"
  source says: the word "independent" asserts the opposite of what the document shows. The
    byline at L3 lists 33 authors and L4 gives one affiliation for all of them, "BostonGene
    Corporation, Waltham, MA USA". The paper calls the assay its own throughout — "the
    performance of the NGS laboratory-developed test (LDT)" at L71, "our LDT's detection of
    fusion" at L116, "the accuracy of our NGS LDT" at L119. This is a manufacturer
    validating its own assay with no second party anywhere in the authorship, which is the
    one thing the sentence tells the reader is not the case. The measured figures are exact
    (L177: 115 fusions in 63 patient samples, 98.0 ± 1.7% sensitivity, 99.0 ± 0.9%
    precision, >99.9% specificity).
    Second, smaller point on the same record: "69 of the confirmed fusions not previously
    described in those samples". L177 says "A total of 69 de novo fusions were confirmed by
    qPCR", and in that sentence "de novo" is the paper's term for calling without a
    predesigned probe set ("whole transcriptome RNA-seq can be used for de novo gene fusion
    calling, overcoming the limitations of predesigned probe sets"), not a statement that
    the 69 were previously undescribed.
  lines read: PMC12170858 L3, L4, L71, L116, L119, L176, L177
```

```
VAR-417  source metadata wrong
  claim says: (the claim is sound; the defect is in source)
    source.title: "CANTRK"
  source says: the corpus record is genuinely degraded — `meta.json` for doc 171996773
    carries only a title and a DOI, and the title there is the bare acronym, which is what
    the note reports and why the note is right that the fields needed resolution. But the
    record now carries a Crossref-resolved author list and journal (metadata_source:
    crossref) while the title was left as the acronym, so `references.bib` will render a
    work called "CANTRK". The full title is available inside this corpus, in the reference
    list of the companion paper already cited in this block: PMC10136625 L88 gives "CANTRK:
    A Canadian Ring Study to Optimize Detection of NTRK Gene Fusions by Next-Generation RNA
    Sequencing", J. Mol. Diagn., 10.1016/j.jmoldx.2022.12.004, pages 168-174. That same
    line corroborates the recorded author list, including Greer, W.
    Not a defect, for the record: source.year 2023 against the reference list's 2022 is the
    online-versus-issue gap the schema expects (volume 25), and no claim in the pair states
    a year.
  lines read: 171996773 meta.json and L1; PMC10136625 L88
```

```
VAR-418  source metadata wrong
  claim says: (the claim is sound; the defect is in source)
    source.title: "CANTRK"
  source says: identical to VAR-417 and from the same `meta.json`. Recording it on both
    halves of the pair because the two records are the only places the title appears and a
    fix applied to one would leave the other.
  lines read: as VAR-417
```

```
VAR-419  scope too wide
  claim says: "returned 67 fusions judged clinically relevant, a yield of 29.3 per cent,
    each reported into the medical record after clinical confirmation"
  source says: not each. L77: "we identified 67 fusions. Of these, the fusions from 50
    patients were selected for clinical confirmation by an orthogonal method, in our
    CAP-accredited, CLIA-validated clinical laboratory. All 50 (100% true positive rate)
    were confirmed". The figure legend at L44 puts it as "In many cases, detected fusions
    were orthogonally tested by clinical confirmation". The cited L17 says only "Following
    clinical confirmation and reporting in the patient's medical record, both known and
    novel fusions provided medically meaningful information", which is a general statement,
    not a per-fusion one. So the orthogonally confirmed subset is 50 of 67 and the claim's
    "each" makes a universal of it. The cohort description and the 29.3 per cent are exact
    at L17 (229 patients; 138 CNS, 73 other solid, 18 haematological).
  lines read: PMC8642973 L17, L31, L44, L77
```

```
VAR-421  qualifier lost
  claim says: "a two-caller consensus found all 14 but only 35 per cent of its calls were
    among them ... and only filtering plus a known-fusion rescue list brought precision to
    80 per cent while holding sensitivity at 100 per cent"
  source says: all four figures are exact for the two-caller arm (L45). The same line
    reports the three-caller arm, which is the configuration the laboratory actually
    deployed — L44 and L17 both state the pipeline requires overlap of at least three
    callers — and there the numbers are 100 per cent sensitivity with 90.3 per cent
    precision before filtering, and 100 per cent sensitivity with 100 per cent precision
    after filtering plus the rescue list. The claim's 80 per cent is therefore the ceiling
    of a configuration the authors rejected, stated without the configuration that replaced
    it, and 80 is the number a chapter will quote as what fusion calling can achieve.
    Second point, same record: the comparison is the pipeline developers' own. The seven
    individual callers are third-party tools and EnFusion is these authors' ("The ensemble
    fusion detection pipeline outperformed all single algorithm methods we evaluated",
    L31). The note's tier, "method assessment against a synthetic standard of known
    content", is accurate about what was done but silent about who did it to whose method.
  lines read: PMC8642973 L17, L31, L44, L45
```

```
VAR-422  qualifier lost
  claim says: "one algorithm reported 1,909 candidate fusions and another 71, while their
    sensitivities for the cohort's 67 clinically relevant fusions were 92.5 per cent and
    94.0 per cent, so a twenty-seven-fold difference in calls bought no detectable
    difference in what mattered"
  source says: the two rows are exact (L38 CICERO 1909 and 92.5% (62); L43 STAR-Fusion 71
    and 94.0% (63); the header at L36 confirms "Average fusions called per case" and
    "Sensitivity (clinically relevant fusions called out of 67)"; 1909/71 = 26.9). The
    inference in the final clause is not what the full table shows. All seven rows,
    L37-L43: Arriba 54 calls / 88.1%, CICERO 1909 / 92.5%, FusionMap 34 / 86.6%,
    FusionCatcher 1554 / 89.6%, JAFFA 1134 / 97.0%, MapSplice 37 / 85.1%, STAR-Fusion 71 /
    94.0%. The three lowest-call callers hold the three lowest sensitivities and the highest
    sensitivity in the table belongs to a 1,134-call caller. STAR-Fusion is the one outlier,
    and the claim is built from it and the table's maximum. The note is honest that these
    are "the extreme and the best-balanced", but the claim states the conclusion as a
    general one.
    Second point: the sensitivity denominator is not independent of the callers. The 67
    clinically relevant fusions are the consensus pipeline's own output after filtering and
    manual curation (L17, L77), so each caller is being scored against a truth set that the
    ensemble of those same callers defined. The note says this ("it cannot capture fusions
    every caller missed") and the point is right; it is the denominator's provenance, not
    just its incompleteness, that a chapter sentence about caller agreement would need.
  lines read: PMC8642973 L17, L36-L43, L77
```

```
VAR-424  qualifier lost
  claim says: "while among those initially called not otherwise specified, 22 per cent were
    assigned a specific subtype"
  source says: the source gives this figure with no denominator and gives it nowhere else.
    A grep for "NOS|not otherwise specified" over the whole document returns one line, the
    cited L24, which reads "Among those initially diagnosed as not otherwise specified
    (NOS), 22% were reassigned to a specific subtype (Fig. 2C ...)". The 10.3% (61/595) on
    the same line does carry its denominator and is exact.
    This matters because the note says these are "the two subgroups behind" the chapter's
    11.9 per cent, and they do not reconstruct it. The whole-cohort figure on the same line
    is 94/788. If the NOS group is the remainder, 788 - 595 = 193, then 22 per cent of it is
    about 42, and 61 + 42 = 103, not 94. For the two to close, the NOS group would have to
    be about 150 and 595 + 150 = 745 would leave 43 patients unaccounted for. So either the
    two subgroups are not a partition of the 788 or the 22 per cent rests on a denominator
    the paper never prints. The record carries neither possibility, and VAR-034 holds the
    94/788 on the same line (see anchor pairs below), so a chapter paragraph citing both
    will produce a sum that does not add up.
  lines read: PMC12076812 L24, grep over the whole document
```

```
VAR-425  tier wrong
  claim says: (the claim itself is exact)
    note says: "tier: orthogonal confirmation of calls in a consecutive clinical series"
  source says: the paper never says consecutive. A grep for "consecutive|Consecutive" over
    the whole document returns no matches. What it says is "a cohort of 517 cases where
    standard treatment options were exhausted" (L10) analysed "in a routine diagnostics
    set-up" (L41) — a referral series selected by exhausted treatment options, which is not
    the same sampling design. "Consecutive" is the word that would license reading this
    cohort's rates as a service's rates, and nothing in the source supplies it.
    The claim's own figures are all exact (L24: 40 cases, 7.7 per cent, six fusions at 5 to
    744 reads unconfirmed by Sanger and recorded as discordant), and the note's account of
    the cross-testing holds in full: L25 says the cross-comparison was possible for only two
    of the six (both unconfirmed by the other panel), blocked for one by limited material
    and for three because the other panel lacked primers.
  lines read: PMC6769558 L10, L24, L25, L41, grep over the whole document
```

```
VAR-427  tier wrong
  claim says: (the claim itself is exact)
    note says: "tier: operational performance in a consecutive clinical series"
  source says: same as VAR-425, and the consequence is sharper here because this record's
    content is the dropout rate. The 2.4 per cent (7/292) and 2.1 per cent (5/237), the six
    to nine working days and the two-to-six-hour hands-on times are all exact at L10, and
    the note is right that the dropout denominators exceed the 285 and 232 analysed cases
    and that the macrodissected median purity was high (L20: 80 and 70 per cent, range 10
    to 95). But "consecutive" is the project's word, and it is the one that turns these
    numbers into a statement about routine practice.
  lines read: PMC6769558 L10, L20, L50, grep over the whole document
```

```
VAR-434  number wrong
  claim says: "it detects substitutions, insertions and deletions, copy-number alterations
    and selected rearrangements in 324 genes using DNA isolated from formalin-fixed tumour
    tissue, with no RNA input"
  source says: L10 scopes the 324 to the first three alteration types and leaves the
    rearrangements uncounted: "detection of substitutions, insertion and deletion
    alterations (indels) and copy number alterations (CNAs) in 324 genes and select gene
    rearrangements". The claim's word order puts "selected rearrangements" inside the 324,
    which the line does not support, and the record's own note contradicts the claim by
    giving a different figure for the rearrangements.
    That note figure is itself unsourced. The note states "The device detects rearrangements
    through selected intronic capture regions in 34 genes". A grep for "intron|Intron" over
    the whole document returns no matches, and "34 genes" appears nowhere. Whatever its
    merits, it is not in the lines the record cites or anywhere else in this document, and
    it is load-bearing for how a writer reads the claim.
    Also worth the writer's eye: "with no RNA input" is an absence inferred from "using DNA
    isolated from FFPE tumor tissue", not a statement the document makes. The inference is
    a fair one for a device description, but the claim presents it as a stated fact.
  lines read: fda_21bca1fe96d8 L6-L10, two greps over the whole document
```

```
VAR-452  qualifier lost
  claim says: "a fusion is called only with a fusion score of at least 0.45 and at least
    five deduplicated supporting reads, and a splice variant only with a splice score of
    exactly 1"
  source says: literally correct at L104 and misleading without the footnote that L104
    points to. The table cell reads "Splice score = 1^5", and footnote 5 at L109 says
    "Splice score increments by 0.1 for each supporting reads for the splice junction and is
    capped at 1." So "= 1" is a read-depth threshold of ten supporting reads, not a binary
    flag, and it is twice as strict as the fusion rule's five reads, which the claim states
    plainly. As the claim stands, the fusion rule looks like the one with a read requirement
    and the splice rule like a yes/no switch.
    The record's note states the wrong reading outright: "A splice score of exactly 1 is a
    binary requirement, which is consistent with the all-or-nothing splice-variant
    reporting in VAR-430 and VAR-431." Footnote 4 at L108 similarly makes the fusion score a
    composite ("a weighted sum that takes into account the number of unique supporting
    reads, fusion contig length, breakpoint homology, and other associated metrics"), which
    the claim's "fixed numbers in the labelling" slightly flattens, though less materially.
  lines read: fda_d5245f767e6b L104, L107-L110
```

---

## Claims about the evidence: independence and authorship

The task asked me to look hardest here and to check bylines myself rather than trust a
note. I did, at `L3`-`L8` of every full-text source in the block. Five findings. Only the
first changed a verdict; the rest are defects in `note:` fields, which matters because the
digest does not show notes to the writer, so an undeclared overlap reaches the chapter as
two independent sources.

**1. VAR-415 and VAR-416 are the assay manufacturer's validation of its own assay.**
Verdict-level for VAR-415, where the claim says "independent" (above). VAR-416's claim does
not make the assertion, so it stands, but its note is silent too: both records rest on
PMC12170858, whose 33 authors share the single affiliation "BostonGene Corporation" (L4)
and which calls the assay "our LDT" (L71, L116, L119).

**2. VAR-417/VAR-418 and VAR-437/VAR-438/VAR-453 are the same authors, declared on one
side only.** The ring study (doc 171996773) and the consensus survey (PMC10136625) are
treated across the block as two sources. PMC10136625 L3 gives 18 authors — Stockley, Lo,
Box, Gomez Corredor, DeCoteau, Desmeules, Feilotter, Grafodatskaya, Hawkins, Huang,
Izevbaye, Lepine, Papadakis, Park, Sheffield, Tran-Thanh, Yip, Sound Tsao — and every one
of them is in the author list recorded for the ring study, which PMC10136625 L88 itself
corroborates. The paper calls itself "a partner activity to the CANTRK study" (L33) and "a
companion activity" (L62).
VAR-437's note does carry the laboratory overlap and it **holds**: L35 says the working
group's members represented "sixteen participating CANTRK study laboratories plus one
additional Canadian laboratory". But laboratory overlap is the weaker fact. VAR-438,
VAR-453, VAR-417 and VAR-418 say nothing about either overlap, and VAR-437 does not say the
authors are the same people.

**3. VAR-425/VAR-427 and VAR-439/VAR-440 are the same laboratory, undeclared on both
sides.** The dropout-and-turnaround records rest on PMC6769558 and the cost records on
PMC13226723. Comparing bylines directly: PMC6769558 L3 ends "… Daniel Kazdal, Jan Budczies,
… Peter Schirmacher, Roland Penzel, Volker Endris, Albrecht Stenzinger" with L4 "Institute
of Pathology, University Hospital Heidelberg"; PMC13226723 L3 contains "… Martina Kirchner,
… Peter Schirmacher, Jan Budczies, Daniel Kazdal, Albrecht Stenzinger" with L4 "Institute of
Pathology, Heidelberg University Hospital". Five shared authors including the senior author
and the first author of the earlier paper, at the same institute. None of the four records
mentions it, and `notes-ch10` already lines these up as separate evidence for a "cost and
time" section immediately after a "specimen quality" section.

**4. VAR-423/VAR-424 rest on a study with the sequencing vendor in its author block.**
PMC12076812 L5 gives "Genecn-Biotech, Hangzhou" among the affiliations, in a paper titled
"Superiority of targeted RNA sequencing …" whose findings favour the RNA panel. The corpus
does not map individual authors to affiliation lines — brief 1 is explicit that it never
does — so the honest statement is that the affiliation block includes a commercial
sequencing company, not that a named author works for it. Neither note says anything about
it, nor about the title's own "superiority" framing.

**5. VAR-442/VAR-443, and the guideline records.** The MINDACT author list as recorded
includes van 't Veer, Bernards and Glas. The source is abstract-only, its `meta.json`
carries no affiliations and the single line L1 carries none either, so I cannot settle from
this corpus whether any author is affiliated with the test's manufacturer, and I am not
asserting it from memory. What I can say is that both notes are silent on the question that
brief 1 requires a note to answer, for the pivotal trial of a commercial test. Separately,
Harriet Feilotter appears in the bylines of the Ontario guideline (PMC9029123 L3), the ring
study and the consensus survey, so VAR-446/447/448 are not fully independent of
VAR-417/418/437/438/453 either — one shared author across unrelated topics, much weaker
than finding 2 or 3, but the records say nothing.

---

## Defects in `note:` fields of otherwise-ok records

A note is where a writer learns why a number cannot be stated simply, so a wrong note is
worse than a missing one.

**VAR-408's note mistakes a laboratory-developed test for a cleared one.** It says "Hold
this against VAR-442 and VAR-444: both cleared signatures are labelled prognostic-only,
while the trials that drove their adoption used them to decide whether to give
chemotherapy." VAR-444 is TAILORx, the 21-gene assay, and VAR-449 in this same block
records that that assay "became commercially available in 2004, and, as a
laboratory-developed test, did not require FDA-approval" (PMC9954278 L31, confirmed). The
two cleared signatures in this block are the 50-gene (VAR-401) and the 70-gene (VAR-408);
the 21-gene has no clearance. The note pairs the wrong trial with the wrong clearance, and
the argument it is building — a cleared prognostic-only test used for a chemotherapy
decision — is sound for VAR-442 and does not apply to VAR-444.

**VAR-434's note states a figure that is in no line of its document** (34 genes, intronic
capture). Covered in the detail block.

**VAR-452's note states the wrong reading of its own threshold** (binary splice score).
Covered in the detail block.

**VAR-409's note points at a line whose content no claim carries.** It says the eligible
population "Stage I or II, tumour up to 5 cm, node-negative, is stated on the next line,
cited by VAR-408". Literally true — the population is at L24 and VAR-408 does cite L24 —
but VAR-408's claim is about the prognostic-marker-only indication and does not carry the
population. A writer following the note will look for a citable population and find none.

**VAR-446's note understates its own source.** The note says "The recommendation is should
consider, not should use … which makes the assay an adjunct to a decision rather than the
decision." Recommendation 1 at L48 is indeed "should consider", and the claim captures it
accurately. But L14 lists five recommendations, and 2 through 4 go further: clinicians "may
use a low-risk result … to support a decision not to use adjuvant chemotherapy", "may use a
high-risk result from Oncotype DX to support a decision to offer chemotherapy", and in
postmenopausal patients with one to three nodes "may withhold chemotherapy based on a
low-risk Oncotype DX or MammaPrint score". None of that is recorded anywhere in the block.
The chapter's tension — cleared labelling says prognostic-only, practice uses the result to
choose chemotherapy — is stronger than VAR-446 alone can support, and the records do not
hold the part that makes it strongest.

**VAR-447's claim glosses one clause.** "because they use different scoring and
classification systems their results are not interchangeable, so the guideline deliberately
does not say which assay is better." L46 states the three pieces separately — the purpose
is "not to identify which assay is better", "No prospective studies have compared these
assays head-to-head", and "the assays use different scoring systems and classification
systems" — and does not state the causal chain or the words "not interchangeable". The
substance is defensible from L52 in the same document (requesting several assays for one
decision is discouraged, which VAR-448 anchors), so I left the verdict at ok, but the
sentence reads as the guideline's reasoning when it is the record's.

**Minor wording I checked and would leave alone.** VAR-451's "makes decentralised use
lawful" is an interpretation of a cleared distributed-test determination rather than
something L112 says, but the claim's own second half states the contrast the table draws,
so it is self-correcting. VAR-449's "never went through device review at all" against the
source's "did not require FDA-approval" is a fair restatement for a laboratory-developed
test, and the claim is explicitly attributed to a review with medium confidence. VAR-428's
"the trial that followed decided" against L66's "will not be sequenced in the forthcoming
Multipli study" is accurate — a forward-looking policy statement is a decision. VAR-411's
"including the bulk of its RNA output" is arithmetic from Table 1 at L10, which pairs only
NTRK1/2/3 fusions and RET fusions with drugs, leaving 20 of 24 fusion genes and the splice
variant in the non-prescriptive tier; the inference is sound but it is the record's, not the
document's. VAR-420's "the usual remedy is a filter rather than a better aligner" is the
project's framing of what L30 reports these authors doing.

**Numbers living in notes.** Fourteen notes in this block carry figures that the number
gate cannot index, among them VAR-412 (87.3, 35, 220), VAR-413 (92.3 per cent, 12 of 13),
VAR-414 (813, 99.94, 60.3), VAR-416 (0.1 FFPM, F1 0.95 and 0.91), VAR-407 (302 and 131
patients — both confirmed at L113), VAR-422 (34 to 1,909; 85.1 to 97.0), VAR-427 (292, 237,
285, 232) and VAR-449 (10,253). I verified each of those against the lines and they are
right. Flagging the pattern rather than each instance: the ones most likely to be wanted by
a chapter sentence are VAR-413's 92.3 per cent positive agreement in the unselected arm and
VAR-414's raw 4-in-813, both of which are the honest form of the headline figures and
neither of which is currently citable.

---

## `research/reviews/notes-ch10.md` — does it hold where it touches this block?

Checked against the documents, not against the records. Twelve statements hold, four fail,
one is right in a scoped form the notes file states unscoped.

**Holds.**
- VAR-403 "the cleared output is a score and a three-level risk band" — holds as far as
  L66 goes, with the caveat in my VAR-403 block: the third band is the node-negative
  indication only.
- VAR-402 "the labelling explicitly excludes diagnosis, therapy-response prediction and
  therapy selection" — exact at L62.
- VAR-405, VAR-406, VAR-451, VAR-450 as summarised, including "6.75 score units are
  reliably distinguishable on a 0-to-100 scale" (L77) and the 2,485 archived patients
  (L81).
- VAR-430 "splice variants in exactly one gene, against 517 genes for DNA variants" —
  exact at L19.
- VAR-413/VAR-414 "zero false positives in 5,280 outcomes on unselected samples against
  four in 840 on pre-selected ones" — both arithmetic strings close against L195 and L200.
- VAR-412's 99.99 and VAR-415's >99.9 "share no denominator" — correct and well put; the
  first is gene-by-sample outcomes (L199), the second confirmed calls (L177).
- VAR-421 "precision of 35 per cent at two-caller consensus and 1.1 per cent for one
  caller" — exact at L45. See the next section for what the file leaves out.
- VAR-416 "set by fusion transcript abundance rather than by tumour purity alone" — exact
  at L176, including all three purity bands.
- VAR-418 "only 6 of 11 fusions detected by every laboratory" — exact at L1 of 171996773.
- VAR-426 "a third of an approved assay's own bridging cohort was untestable, 26.0 per cent
  … and 7.2 per cent" — exact at L545, where 70 of 208 is 33.7 per cent.
- VAR-428 "RNA integrity above 6 is sequenced, below 3 is impossible, and a trial policy
  excludes below 5.5" — exact at L66.
- VAR-439, VAR-440, VAR-441 cost and turnaround figures — exact at L34, L44 and L58, and
  the "thirty barriers" in VAR-441's note is at L26, L37 and L55.
- VAR-447/VAR-448 — exact at L46 and L52.
- "Everything measured counts adopters (17 laboratories, 16 laboratories) and never the
  denominator of all laboratories" — correct, and it is the right distinction. L62 of
  PMC10136625 does say "the 17 CANTRK participant laboratories" while L35 says sixteen
  CANTRK laboratories plus one; VAR-437's note follows L35, which is the more careful of
  the two.

**Fails.**
1. **"Both cleared signatures … Both were then tested in 6,693 and 10,273 patients as the
   basis for withholding chemotherapy (VAR-442 to VAR-445)."** The 10,273-patient trial is
   TAILORx, which tested the 21-gene assay, and that assay is not a cleared signature —
   VAR-449 and PMC9954278 L31 say it never needed clearance. The two cleared signatures are
   the 50-gene and the 70-gene; only the 70-gene has a trial in this block (MINDACT, 6,693,
   VAR-442). The same conflation sits in VAR-408's note, so fixing one will not fix the
   other.
2. **"Both cleared signatures are prognostic-only and explicitly not for therapy selection
   (VAR-402, VAR-408, VAR-409)."** Half right. The explicit three-part exclusion is in the
   50-gene clearance (K130010 L62) and, for the *older* MammaPrint clearances K062694 and
   K081092, in that same document's equivalence table (L112). It is **not** in K201902,
   which VAR-408 and VAR-409 cite: I read all 96 lines and the strongest statement there is
   "indicated for use by physicians as a prognostic marker only" (L24, L53). VAR-402's own
   note gets this right by scoping the identical restriction to "the same document's
   substantial-equivalence table"; the notes file drops the scope.
3. **"The words 'intrinsic subtype' appear in neither that clearance nor the later one for
   the same device, by grep."** False for K130010: "Intrinsic Subtypes" is at L117, in the
   reference to Parker et al. 2009, and L64 describes "the four PAM50 molecular subtypes".
   True for the later clearance — I found K141771 in the corpus as `fda_477aa8e20925` and a
   grep for "Intrinsic|intrinsic|subtype|Subtype" over it returns nothing. VAR-402's note
   states the claim correctly because it scopes it to the indications for use, where it
   holds for both. As written in the notes file the statement is checkable and wrong, and
   this is the only point in the file where I had to find a document the file had treated as
   searched.
4. **"VAR-422 makes the filtering visible: 1,909 candidate calls per case against 71 at the
   same sensitivity."** The two sensitivities are 92.5 and 94.0 per cent (L38, L43), which
   is not the same, and across all seven rows the low-call callers are the low-sensitivity
   ones. See the VAR-422 detail block.

**Incomplete rather than wrong.**
- **"VAR-431 is that single gene's entire validation: 16 samples, 3 positives, agreement
  100 per cent with a confidence interval from 44 to 100."** The 44-to-100 interval is the
  positive agreement's (3/3). The document also gives negative agreement 100 per cent
  (13/13) with an interval of 77 to 100 (L186), which the record carries correctly and the
  notes file drops. Both bounds are Wilson intervals on those denominators, which I
  recomputed; the record's "44 and 77 per cent respectively" is right.
- **"VAR-421 … rising to 80 after filtering."** True of the two-caller arm and silent on
  the three-caller arm the laboratory actually deployed, which reached 100 per cent
  precision at 100 per cent sensitivity on the same line. The notes file inherits the gap
  from the record.
- **"And no clinical assay anywhere in this corpus reports an isoform ratio or a
  percent-spliced-in value."** I did not test this and it is outside my block's records; I
  only note that nothing in VAR-401 to VAR-455 contradicts it, and that the "binary"
  characterisation of the splice gate in the same paragraph is wrong for the reason in my
  VAR-452 block — the splice score is a capped read counter, so the gate is a ten-read
  threshold.

---

## Shared `(doc_id, lines)` anchors

Scanned all 355 records in the file, not just the block, for anchors a block record shares.
Six pairs. All six are legitimate under the widened rule — the quotes do not overlap and
the two records state different findings — but two are undeclared on both sides.

**Declared on both sides, correctly:** (171996773, L1) VAR-417 and VAR-418;
(43760681, L1) VAR-435 and VAR-436; (56141821, L1) VAR-442 and VAR-443;
(40591399, L1) VAR-444 and VAR-445. Each note names the other record and says the spans
differ. These are the abstract-only case the rule was written for.

**Undeclared, needing a note on both sides:**
- **(PMC12076812, L21) VAR-035 and VAR-423.** VAR-035 quotes the 93.5/98.8 sentence,
  VAR-423 the seven-DNA-only-fusions sentence; non-overlapping. VAR-035 has no `note:` field
  at all and VAR-423's note refers to "the chapter" rather than naming VAR-035. A further
  wrinkle: VAR-035's claim already asserts "orthogonal testing of DNA-only fusion calls
  indicated several were non-functional events", which is the finding VAR-423 states with
  the counts, so the two records overlap in content even though their quotes do not.
- **(PMC12076812, L24) VAR-034 and VAR-424.** VAR-034 quotes the 11.9/13.3 sentence, VAR-424
  the 10.3 per cent sentence; non-overlapping. VAR-034 has no `note:` and VAR-424's note
  again speaks of "the chapter". Combined with the arithmetic problem in my VAR-424 block,
  this pair is the one most likely to produce a visible error.

A reviewer meeting VAR-034 or VAR-035 first cannot tell either pair from a double count,
which is exactly the situation the amendment was written to end.

## Other checks run, with results

- **Captions as sole anchors:** none in this block. The closest call is VAR-416, whose
  limit-of-detection bands could have been taken from the Fig. 3 legend at L175; the record
  anchors L176 instead, which is body text and carries all three bands. VAR-423's note says
  the shared-gene count between the two panels is caption-only and was therefore left in
  `leads`, which is the schema's rule applied correctly. VAR-414's quote is a table
  footnote (L195) giving arithmetic, not an authors' gloss on a figure.
- **`source.year` against years inside claim sentences:** two claims state a year, VAR-449
  ("a 2023 review", source.year 2023) and VAR-455 ("a 2022 review", source.year 2022). Both
  agree. No other claim in the block contains a year, including the FDA records where the
  document dates and the recorded years differ for good reason — `fda_ed47a042ea9e` is a 12
  July 2016 letter correcting a 6 September 2013 determination and carries source.year 2013,
  which VAR-401's note explains accurately.
- **FDA headers:** `fda_ed47a042ea9e` L2-L7 confirm the date and the correction;
  `fda_d5245f767e6b` L3 confirms PMA P230011, Illumina, approval 21 August 2024;
  `fda_21bca1fe96d8` L6 confirms P170019/S011, Foundation Medicine, 6 May 2020;
  `fda_fea764439d13` L0-L5 confirm NDA 214096 CDER multi-discipline review, and L747-L755
  confirm that the enrolment-testing sentence VAR-454 cites describes the VISION study's
  METex14 cohorts. All four match their records.
- **Abstract-only `meta.json`:** all five carry a title and a DOI and nothing else — no
  authors, no journal, no `pub_year` — which is what the notes say and why the author lists
  came from Crossref. The CANTRK title is the one that was left degraded (VAR-417/418).
- **Tier strings:** every record uses a descriptive tier, which is correct for a chapter
  with no isoform to perturb, and I checked each against what the source did. Two are
  wrong, VAR-425 and VAR-427, both for the word "consecutive". VAR-424's tier claims "the
  denominator for each starting category" while one of the two categories has no
  denominator anywhere in the source.
- **Arithmetic:** recomputed every internal sum. 35x24-25-4-2=809, 220x24-12-0-1=5267,
  12/13=92.3 per cent, 1909/71=26.9, 809+4=813, 25+1.5+4.6+2.9 attrition steps reaching
  1,478 of 1,620 at 91.2 per cent, 13+22+10=45, 285+232=517, 94/788=11.9 per cent,
  61/595=10.3 per cent, 138/208=66.3 per cent. All close except the VAR-424 case, which is
  the only one that does not, and the Wilson bounds at 44 and 77 per cent, which reproduce.

## What I could not check

Nothing was returned "cannot check". Every cited line was readable and held what the record
said it held. Three statements inside `note:` fields rest on parts of their documents I did
not open and that no claim depends on: VAR-439's list of excluded cost categories (the paper
points to its Table 1), VAR-448's remark about low-risk scores in pre-menopausal patients
(a later line of the same qualifying section), and VAR-454's PDUFA goal date. The one note
figure I went looking for and could not find anywhere in its document is VAR-434's 34
genes, reported above.
