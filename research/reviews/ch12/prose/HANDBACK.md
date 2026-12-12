# Reviewer report — `chapters/12-proteoforms-drugs.qmd` against `research/12-proteoforms-drugs.yml`

First prose review of this chapter. Method: read the chapter end to end in two
blocks with line numbers; built a digest of all 148 records (id, bibkey, claim,
every note, byline, `text_access`, `preprint`, confidence, lines) plus all 48
leads, and checked every cited sentence against every record carrying the
bibkeys cited in its paragraph. Every line range below was re-opened with `sed`
before being quoted. Papers were not opened and `paperclip` was not run.
Chapter 11 and its record file were read for the boundary check, together with
`research/ALLOCATION.md`, the chapter 6 section chapter 12 points back to, and
`CONTRIBUTING.md` on reviews.

Whole-file passes run in support: bibkey diff chapter against yml (all 60 cited
bibkeys exist in the file; two bibkeys in the file are uncited — see the triage);
a surname-plus-initial byline-overlap matrix across all 62 sources; censuses of
`abstract_only` (7 sources), `preprint` (2 sources), `source_type` (4 `fda`,
1 `trials`) and clipboard-PDF provenance (4 sources); every arithmetic
percentage in the chapter recomputed from its own numerator and denominator.

**The biology and the digits are in good shape.** Every percentage in the
chapter recomputes correctly from the figures beside it, and I found **no wrong
digit anywhere in the body**. Denominators travel with their numbers. The BRAF
section is the strongest evidence writing in the chapter: it uses the corrected
"four different messages" and "two of the three" denominators, says "Reads
compatible with a deletion", labels its own synthesis as the book's reading
three separate times, and uses the promoted claim DRG-147 rather than the note
it came from. Chapter 6's AR-V7 handoff, the claudin-18 regulatory numbers and
the CD20 patient denominator ("no proportion can be read off four people") are
also model handling.

**Almost every finding below is about the evidence rather than about the
biology**, and the two worst are a systematic independence failure in
`#sec-measuring` and a scope drop in the closing section.

---

## Severity 1

### S1-1. Four of the chapter's proteomics sources are one laboratory, presented as converging results

`chapters/12-proteoforms-drugs.qmd`:136-142 and :82-134 and :29-33 and :642-649
[DRG-056, DRG-012 to DRG-015, DRG-057, DRG-058, DRG-001 to DRG-004]
defect: the chapter sets a targeted-proteomics result and a search-database
result side by side as mutual confirmation, where the two bylines share their
last author and two further co-authors; the per-gene shortfall figures and the
review that frames the chapter's opening and closing come from the same group,
and the chapter says so nowhere.

```
chapter says: "The same move works without targeting, by changing the search database instead
  of the instrument. One search replaced reference protein models with long-read-derived ones,
  for the 6,653 genes where transcript sampling was confident. ... Both results point the
  same way, and both are the protein-side return on @sec-three-axes."
record says:  (research/11-transcript-to-protein.yml, PRO-205 note) "The per-gene analogue in
  the chapter 12 file is DRG-057, which is from this laboratory and shares Mehlferber, Jeffery,
  Jordan and Sheynkman with this paper; the per-peptide analogue DRG-052 is not, being the Dou
  and Zhang work, so the phrase same laboratory governs only the first of the two."
```

Read off the `source.authors` fields in chapter 12's own file:

| bibkey | chapter use | shared names |
|---|---|---|
| `korchak2024isprm` (DRG-012 to 015) | :112-134, the targeted result | Jeffery, Jordan, Sheynkman (last) |
| `miller2022longreadproteogenomics` (DRG-056) | :136-141, the database result | Jeffery, Jordan, Mehlferber, Sheynkman (last) |
| `mehlferber2022huvec` (DRG-057, 058) | :96-106 and :697-698, the 57 % and the 1 % | Jeffery, Jordan, Mehlferber, Sheynkman (last) |
| `proteoformmedicine2026` (DRG-001 to 004) | :29-31, :642-649, the chapter's frame | Korchak (first), Sheynkman (last), Kelleher |

Sheynkman, G. M. closes all four author lists; Korchak, J. A. is first author of
the review at `:29` and of the targeted experiment at `:127`. So "Both results
point the same way" at `:141-142` is one laboratory agreeing with itself, and
the subsection "Peptides rarely name an isoform" draws three of its five sources
from that laboratory. The one genuinely outside figure in the subsection is
`dou2023sepepquant` at `:85-96`, and PRO-205's note names exactly that
asymmetry. **None of chapter 12's own records carries this note**, which is why
the writer could not see it: the overlap is a kind-1 note (a byline, readable in
the paper), so the fix is a record in `research/12-proteoforms-drugs.yml`
stating the overlap, plus a sentence in the chapter's voice. Chapter 11 took
exactly that route for the same group (PRO-386, PRO-397) and its prose says
"This book therefore reads the re-run as the same analysis extended, and not as
corroboration from elsewhere" (`chapters/11-transcript-to-protein.qmd`:45-47).

Related, same shape, lower stakes: `:174-185` runs a single-nucleus survey and a
spatial imaging survey as two data points ("Spatial measurement sits at a
similar depth"), where `kanchustambham2026snpims` and `su2022pims` share Su,
Hollas, Kafader and Kelleher (last author of both). Seven of the chapter's
measurement sources carry Kelleher, N. L., including the review at `:29` and the
community programme at `:153-157`.

### S1-2. The instrument-ceiling conclusion is the one a lead forbids, and the instrument difference is never stated

`chapters/12-proteoforms-drugs.qmd`:66-71  [DRG-046, DRG-047, DRG-064]
defect: the chapter attributes a 30 kDa ceiling and a 200 kDa exception to
sample complexity, which no record supports and which the file's own lead names
as unsupported, and it omits the instrument difference the lead requires.

```
chapter says: "One sample was a complex human lysate and the other a single fibre from another
  species, so the useful reading is that the window follows sample complexity rather than the
  technique."
lead says:    "OPEN QUESTION, NOT A SETTLED ONE. McCool et al. ... cap their survey at 30 kDa on a
  Thermo Q-Exactive HF ...; Melby et al. ... resolve proteoforms above 200 kDa in single muscle
  fibres on a Bruker maXis II. The two differ in sample complexity, in species, and in
  instrument, so this corpus does not establish which factor sets the ceiling. ... a sentence
  attributing the difference to sample complexity alone is not supported by what was read. Both
  studies have to appear together, with the instrument difference stated."
```

DRG-046 scopes the ceiling to "the instrument used" and DRG-047 attributes the
loss to signal dilution "in a complex sample"; neither licenses a comparison
across the two studies. The chapter names two of the three confounders (sample
complexity, species) and picks one as the answer; the third, the instrument, is
absent from the chapter entirely. A lead is not citable, so this needs a record
for the two instrument models, or the sentence has to stop at naming the three
differences. Flagged severity 1 because the sentence is a verdict on what
limits the chapter's own headline technique.

### S1-3. A canonical-proteome result is used to settle isoform ambiguity, which its note forbids

`chapters/12-proteoforms-drugs.qmd`:108-112  [DRG-054]
defect: a bound on spectral ambiguity between peptides is presented as evidence
that instruments can resolve isoforms, which the record's note says it cannot
be.

```
chapter says: "The bottleneck is not the one a spectroscopist would predict. Of 969,900 tryptic
  peptide precursors generated in silico from the canonical human proteome, only 3,084, or 0.32
  per cent, were predicted to be indistinguishable by retention time and fragmentation pattern
  on high-resolution instruments. The instruments can tell the peptides apart."
record says:  (DRG-054 note) "The search space is the canonical proteome, one representative
  sequence per gene, so this bounds spectral ambiguity between peptides and says nothing about
  ambiguity between isoforms of the same gene."
```

The claim itself is reproduced exactly, digits included. The defect is the
inference drawn around it: a search space with one sequence per gene contains no
isoform pair, so 0.32 per cent is silent on the question the paragraph asks. The
note is a kind-2 note (a rule for the prose) and so cannot be promoted; the
repair belongs in the sentence, which has to name "one representative sequence
per gene" and drop "The bottleneck is not the one a spectroscopist would
predict."

### S1-4. The morpholino result is stated without the control the record's note requires

`chapters/12-proteoforms-drugs.qmd`:449-454  [DRG-116]
defect: the record's note names a non-specific control effect and says the
writing pass must not state the morpholino result without it; the chapter states
it without it.

```
chapter says: "A vivo-morpholino aimed at the junction between intron 2 and exon 3a shifted
  transcripts toward V3 and V4 in three B-cell lines and raised CD20 protein."
record says:  (DRG-116 note) "A control oligomer with the reversed sequence raised V4 and CD20
  protein non-specifically, so the authors normalised to it; the writing pass should not state
  the morpholino effect without that qualifier."
```

The chapter does carry the paragraph's other control (the intron-free V3
cassette that stopped responding), which is why this is a missing qualifier
rather than an unsupported result. The note is kind 1 — the control is in the
paper — so it should become its own claim. Also dropped from DRG-116's claim:
"shifted transcripts **away from V1 and V2** toward V3 and V4"; the chapter
keeps only the destination.

### S1-5. The closing section converts a one-experiment, one-cell-type figure into a property of genes

`chapters/12-proteoforms-drugs.qmd`:697-698  [DRG-058]
defect: the 1 per cent figure is stated as a general fact about genes, where the
record scopes it to one experiment in one human cell type, and the body states
it correctly 590 lines earlier.

```
chapter says: "About one per cent of genes have two isoforms each confirmed by a unique peptide."
record says:  "in the same experiment only 106 genes, 1 per cent, had two or more isoforms each
  supported by a uniquely mapping peptide."
chapter also says (:101-103): "One further number from that experiment is the one a drug
  programme needs. Only 106 genes, about one per cent, had two or more isoforms each supported
  by a uniquely mapping peptide."
```

The denominator is the 10,444 genes with any peptide evidence in one cell type
(HUVEC) in one study, not the human gene set. This is the chapter-1 pattern
exactly: the body is right and the closing commitments drop the scope. It
matters more here because this is the single number the chapter ends on, and
because chapter 11 states a rule against precisely this reading (see B-1).

---

## Severity 2

### S2-1. Five review sources are written in the book's reporting voice, one of them for the chapter's headline number

[DRG-010, DRG-011, DRG-016, DRG-017, DRG-020 to DRG-026, DRG-040 to DRG-044]
defect: the chapter marks a source as a review in two places and omits the
marking for five review sources elsewhere, including one record whose claim
itself says "the same review", and including the number that sets the chapter's
opening figure and its first figure panel.

`CONTRIBUTING.md`:208-209 — "Reviews may be cited as reviews ('reviewed in [N]').
Do not cite a review for a primary finding — go to the primary paper and read
it."

```
:31-33   [DRG-011]  chapter says: "A single intact-molecule study reports thousands of protein
  forms from a cell lysate [@xu2024topdown]."
  — `xu2024topdown` is Analytical Methods, "Mass spectrometry-intensive top-down proteomics: an
  update on technology advancements and biomedical applications". The chapter cites a review for
  a primary result and attributes it to "a single intact-molecule study" without saying the
  reporting is secondhand. This number is one of the "two numbers [that] set its size" at :28-33
  and is drawn in @fig-proteoform-scale.

:190-192 [DRG-017]  chapter says: "Three therapeutic routes are already in use against splicing
  events, which are immunotherapy, oligonucleotides and small molecules."
  record says: "The same review lists the three therapeutic routes already in use against
  splicing events..."

:631-638 [DRG-043, DRG-044]  chapter says: "A degrader designed against a protein does not
  distinguish that protein's forms, so it may remove the harmless one and leave the harmful one
  to take over. ... The result is adverse effects, or a failure to achieve what was expected."
  — `cui2026proteoformdegradation` is a Drug Delivery review; the whole paragraph is one review's
  argument stated as mechanism, and the leads record that its one concrete example (mutant-KRAS
  selective degradation) "Not read."

:618-621 [DRG-040, DRG-041]  — `vanfossen2025nanobodies` is "Opportunities and Challenges", a
  review; two general properties of single-domain antibodies are stated flatly.

:209, :224, :357-359 [DRG-020, DRG-022, DRG-026]  — `katoh2026cldn18` is Frontiers in Molecular
  Medicine, "CLDN18 and FGFR2 splicing variants are emerging tumor-associated antigens"; DRG-023
  and DRG-025 both begin "the same review".
```

The chapter does this correctly twice for `choi2025asresistance` (":557 Reviewed
across antibody therapy as a whole", ":579-581 A review states the FAS case in
one line ... and the primary supplies the mechanism and the direction of
causation") and arguably once for `barnkob2022carisoform` ("An audit of
antigens"). That makes the omission inconsistent rather than uniform, which is
what makes it reportable.

### S2-2. The assay comparison that favours one programme over the other is that programme's own paper

`chapters/12-proteoforms-drugs.qmd`:318-322 and :308-316  [DRG-107, DRG-108, DRG-109, DRG-103]
defect: a head-to-head statement that one programme's companion assay is
isoform-specific and the rival's is not is presented as an outside reading, and
the prevalence survey that frames it is co-authored by the trial's lead
investigator.

```
chapter says: "On the measurement question the two programmes differ in the reader's favour. The
  antibody clone used to select patients for the receptor programme is specific for the IIIb
  form, whereas the claudin-18 clone recognises both forms of that gene
  [@rha2025fgfr2bprevalence]. An isoform-specific companion assay is therefore achievable, and
  the approved drug is the one that does not have it."
record says:  (DRG-107) "Prescreening for the confirmatory trial produced the largest isoform
  prevalence estimate available..."  (source: `rha2025fgfr2bprevalence`, "Prevalence of FGFR2b
  Protein Overexpression ... During Prescreening for the Phase III FORTITUDE-101 Trial")
```

`rha2025fgfr2bprevalence` shares Wainberg, Z. A. (last author of the trial
report at `:284-303`) and Zahlten-Kümeli, A. with `wainberg2024fight`, and
shares Shitara, K. with `shah2023glow`, the claudin-18 trial. So the paper that
tells the reader the FGFR2b assay is the better one is the FGFR2b programme's
own, and it is also the source of both high prevalence estimates in the sentence
"How common the isoform is depends on who measured it" at `:308-310`. No record
states the overlap; the `source.authors` fields do, so this is a promotable
kind-1 note and needs a record.

### S2-3. The candidate splicing lesion is presented as an outside advance, where the record says it is the same programme

`chapters/12-proteoforms-drugs.qmd`:489-494  [DRG-079, DRG-124, DRG-077]
defect: "A candidate lesion arrived four years later" reads as independent
progress on the 2011 proposal; the record says the mechanism was supplied by the
programme that proposed it.

```
chapter says: "A candidate lesion arrived four years later. One resistant clone differed from its
  parent by a C-to-G substitution fifty-one nucleotides upstream of the intron 8 acceptor, at a
  predicted branch point and on the mutant allele alone [@salton2015braf]. Its positive evidence
  was a minigene in which the substitution roughly doubled the shortened form [@salton2015braf]."
record says:  (DRG-124 note) "NOT independent of Poulikakos et al. 2011: Salton, Poulikakos and
  Misteli are authors of both, so the mechanism was supplied by the same programme that proposed
  it. The clone studied is the C3 derivative of SKMEL-239 from the 2011 paper, so cell line and
  laboratory are shared too."
```

The chapter discloses independence precisely twice in this section and both
times correctly — ":478 A second group, sharing no author with the first"
(DRG-136, which the record confirms is the one genuinely independent patient
count) and ":506 the group that found it there could not reproduce" — which makes
the omission here conspicuous. The related omission is at `:508-513`, where
DRG-142's note says of the branch-point mapping that "These authors took the
cells from the group that proposed the substitution, so the materials are shared
and the analysis is not."

### S2-4. The study that complicates a review's account shares all three of that review's authors

`chapters/12-proteoforms-drugs.qmd`:380-395 and :426-428
[DRG-034, DRG-035, DRG-071, DRG-072, DRG-036]
defect: "Three findings complicate that account" opens with a re-analysis whose
byline contains every author of the account being complicated, and the chapter's
own independence disclosure does not cover that pair.

```
chapter says: "Relapse has been attributed to the tumour changing which isoform of the target it
  makes [@barnkob2022carisoform]. ... Three findings complicate that account without dismissing
  it. The escape form is not manufactured by the therapy. ... [@dam2026cd19exon2]"
chapter also says (:426-428): "Those sources are less independent than a list of citations
  suggests. Several re-sequence or re-analyse the same patients from the same centre, so the
  disagreement is partly neighbours arguing over shared samples."
lead says:    "DRG-071 and DRG-072 come from Dam et al., who share an author with
  barnkob2022carisoform, the review the chapter already cites for CD19, and who re-analyse a
  public four-patient dataset rather than new patients."
```

Counted from the `source.authors` fields, the overlap is larger than the lead
says: all three authors of `barnkob2022carisoform` (Bogetofte Barnkob, M.;
Vitting-Seerup, K.; Rønn Olsen, L.) appear on `dam2026cd19exon2` as Barnkob,
M. B.; Vitting-Seerup, K.; Olsen, L. R. The chapter's disclosure at `:426-428`
is about the Philadelphia cohort (correct, and good), and the selection rule at
`:606-608` is cited back to `barnkob2022carisoform` again without the
connection. Needs a record for the byline overlap.

### S2-5. A study design that decides a disagreement is not in any record

`chapters/12-proteoforms-drugs.qmd`:603-604  [DRG-085, DRG-086, DRG-088, DRG-087]
defect: the chapter adjudicates between two conflicting cohorts on a design
description ("prospective blinded multicentre") that appears in no record, and
picks a winner where SCHEMA says to record the conflict.

```
chapter says: "A prospective blinded multicentre study and a single-centre cohort disagree, and
  the first is the better design."
record says:  (DRG-085) "Among 118 men with castration-resistant prostate cancer starting
  abiraterone or enzalutamide..."  (DRG-088) "A single-centre cohort of 65 men on abiraterone or
  enzalutamide dissents."
```

"single-centre" is in DRG-088. "Prospective", "blinded" and "multicentre" are in
none of DRG-085, DRG-086 or DRG-087, and no record compares the two designs.
`research/SCHEMA.md` — "When sources conflict, record the conflict. Do not pick a
winner and do not average." The leads also hold a third, located and anchored
cohort pointing the same way as the dissent (Bernemann et al. 2017, "Conflicts
in direction with PROPHECY and supplies the prior-treatment confounder that may
reconcile them"), which the chapter does not mention, so the verdict is reached
over counter-evidence the file already holds.

### S2-6. The abstract-only disclosure understates which claims rest on abstracts, and the preprints are not disclosed at all

`chapters/12-proteoforms-drugs.qmd`:9-13  [DRG-063, DRG-067, DRG-073, DRG-112, DRG-123]
defect: the first-draft callout describes the abstract-only sources as carrying
"the proteoform-scale estimate and two of the historical cases", where they also
carry the chapter's clinical frequency for CD19 escape and the alternative
genetic account of it; and it says nothing about the two preprint sources.

```
chapter says: "Six sources are abstract-only, and those carry the proteoform-scale estimate and
  two of the historical cases."
records say:  the `abstract_only` sources are `proteoformmedicine2026` (DRG-001 to 004, the
  million-proteoform estimate), `claudin18promoters2001` (DRG-089, the two-promoter mechanism),
  `claudin18pancancertarget2008` (DRG-090, DRG-091, the normal-tissue footprint and the
  selectivity-by-design claim), `bivatuzumabdoseescalation2006` (DRG-112, the death),
  `convergence2015cd19` (DRG-067, "10 to 20 per cent of the children who responded"),
  `geneticmechanisms2018car19` (DRG-073, the irreversible-antigen-loss series) and
  `brafinternaldeletions2018`.
```

Two separate problems in one sentence. (a) The count: seven sources carry
`abstract_only` records and `research/ALLOCATION.md`:295 independently states
"12-proteoforms-drugs 7". Six is defensible only on the reading that
`brafinternaldeletions2018` now has full text (DRG-140, DRG-141) and the chapter
cites it there — which is true at `:522-524`, so I flag the count as *probably*
right and the sentence as misleading, since five of the remaining six are cited
in the first two sections, not among "the historical cases". (b) Scope: DRG-067's
10-to-20-per-cent figure at `:377-378` is the frequency the whole CD19 section is
built to explain and it comes from an abstract, as does the genetic series at
`:412-415`; "two of the historical cases" does not cover either. (c) Two sources
are preprints — `ang2023cd20utr` (DRG-114 to DRG-117, the chapter's strongest
mechanism result) and `rolfs2021proteoformclass` (DRG-063, `:163-168`). The CD20
one is disclosed in the body at `:468-469`; `rolfs2021proteoformclass` is
disclosed nowhere, and the leads say of it "MSR-020 therefore rests on a preprint
for a standard that should be cited to its own primary paper" and "The five-level
proteoform classification system itself is not in the corpus."

Also in the same callout: "Four of the BRAF sources reached this book as PDFs"
is true of the *file* (`genomicdeletions2024altbraf`, `rizos2014brafresistance`,
`brafinternaldeletions2018`, `shi2014acquiredresistance`) but only three of the
four are cited in the chapter; `shi2014acquiredresistance` is not. Flagged as
uncertain — it depends whether the callout is describing the file or the chapter.

### S2-7. Two unscoped absences about the literature

```
:429-431 [no record]  chapter says: "A splice form can contribute to antigen loss, the dominant
  mechanism in the one deeply sequenced series was genetic, and nobody has shown a drug inducing
  the splice form rather than enriching it."
lead says:    "Set beside DRG-072 on pre-existing CD19 exon 2 skipping, neither anchor case has
  demonstrated de novo induction of an isoform, only enrichment of one."

:79-80  [no record]  chapter says: "Peptides buy protein coverage, intact molecules buy
  proteoform identity, and nothing yet buys both."

:182-185 [DRG-065, DRG-066]  chapter says: "neither study discovers a proteoform it was not
  already looking for."
record says:  (DRG-065) "assigned by matching intact masses to a library built from bulk top-down
  runs."  (DRG-066) "using a precompiled list of roughly 1000 candidates."
```

Per `research/ALLOCATION.md`'s standing ruling, a negative about the whole
literature is sayable only as a statement about this book's corpus. "Nobody has
shown" and "nothing yet buys both" are unscoped. "The one deeply sequenced
series" is additionally a count of how much evidence exists that no record
supports: DRG-073 is abstract-only and its method is not recorded, so the
chapter cannot know it is not a second one. The leads are explicit that this
denominator is unavailable — "No record here anchors how often CD19-negative
relapse is caused by isoform loss rather than by loss of the whole antigen ...
The chapter should state that the split is unresolved rather than imply a
proportion." For `:182-185`, the records say how assignment was done, not that
nothing outside the list was found; the inference is the book's and is stated as
the studies' property.

### S2-8. A chronology the records do not support

`chapters/12-proteoforms-drugs.qmd`:417-421  [DRG-070, DRG-075]
defect (flagged as likely, not certain): a 2019 re-analysis is placed as a reply
to a 2022 series and is said to have re-read that series' sample.

```
chapter says: "The genetic explanation may be sufficient on its own. ... In the index patient
  whose relapse had been attributed partly to splicing ... [@chen2022cd19genomic]. ... The
  splicing reading has not been abandoned, and its defenders argue the genetic account does not
  close. One group re-read the same published relapse sample and noted that the exon 2 frameshift
  sat at roughly a third of reads [@asnani2019intron2]."
record says:  (DRG-070) "One group re-read another group's published relapse sample and argued
  the genetic explanation did not close."
```

`asnani2019intron2` is 2019 and `chen2022cd19genomic` is 2022, so the sample
Asnani re-read cannot be Chen's series; the likely antecedent is the 2018 series
at DRG-073. The record deliberately says "another group's published relapse
sample" without naming which, so "the same" asserts an identity no record
states, and the paragraph order makes the earlier paper look like the later
one's rebuttal.

### S2-9. A reduction stated as an abolition

`chapters/12-proteoforms-drugs.qmd`:150-151  [DRG-061]

```
chapter says: "Proteoform resolution is not bookkeeping when one entry in the list is a form of
  the protein that no longer signals."
record says:  "a KRAS4B lacking the C185 residue and its C-terminal modifications, which failed
  to reach the plasma membrane and reduced MAPK pathway activation."
```

Reduced activation is not "no longer signals", and the sentence is the paragraph's
conclusion. The preceding sentence at `:147-150` states the record correctly.

---

## Severity 3

```
:404-406 [DRG-074]  defect: a method qualifier in the record's own claim is dropped.
  chapter says: "Deep exome sequencing of paired pre-treatment and relapse leukaemias found a
    genetic cause in seven of eight children whose relapse was CD19-negative."
  record says:  "Deep exome sequencing of paired pre-treatment and relapse leukaemias, expanded
    in mice before sequencing, found a genetic explanation in seven of eight children..."
  Also dropped: the variants were "at roughly heterozygous frequency or higher".

:463-466 [DRG-118]  defect: a stated threshold becomes a superlative.
  chapter says: "was strongly detected in the four of fifteen paediatric leukaemia marrows with
    the most surface CD20"
  record says:  "was strongly detected in the four samples with at least 39 per cent surface
    CD20"
  The 39 per cent is the only quantity in the record that makes the grouping checkable.

:467-468 [DRG-118]  defect: an absence about the two papers' content, in place of the
  independence statement the record does carry.
  chapter says: "Neither paper addresses the other, and the two were read from a preprint and a
    journal article respectively."
  record says:  (DRG-118 note) "Independent of the Ang laboratory (Mainz, not Philadelphia)."
  The stated independence is the fact that gives the contrast its force and it is absent; the
  cross-citation absence is asserted instead and no record supports it.

:117-123 [DRG-055]  defect: the prose depends on a note, and the note's caveat is dropped.
  chapter says: "It returned no signal at all for the KRAS4A-specific peptide at endogenous
    levels. ... The gene is abundant, the assay was targeted, and one of its two forms was still
    invisible."
  record says:  (note) "No limit of detection is stated for the KRAS4A peptide, so the record
    cannot distinguish genuine absence from an assay floor. The authors interpret it as absence."
  The chapter does attribute the reading ("Those authors read that as"), which is the mitigation;
  "no signal at all" and "still invisible" then restate it as fact. An absent limit of detection
  is a kind-1 note (readable in the paper) and should be a claim.

:642-644 [DRG-002]  defect: a review's framing is strengthened.
  chapter says: "On that account they are the layer at which disease mechanism and drug action
    actually operate."
  record says:  "The argument placed protein forms between genotype and phenotype rather than
    alongside them, which is what makes them a therapeutic target and not only a measurement
    problem."  (audit quote, abstract-only: "They are the crucial link between genotype and
    phenotype.")
  "The layer at which ... actually operate" is stronger than "crucial link" and than
  "therapeutic target", and it is an abstract-only source.

:691-692 [DRG-081 to DRG-084, DRG-039]  defect: an evidence-strength verdict the records do not
  carry, and the chapter's own best result is left out of the closing.
  chapter says: "What survives is a mechanism with good primary evidence in soluble PD-L1 and
    FAS."
  record says:  (DRG-081) two patients plus "two of them" out of fifteen further refractory
    patients; (DRG-084) forcing a long non-coding RNA "in HeLa cells". Neither record grades its
    own evidence, and the FAS primary is a HeLa perturbation rather than a resistance
    observation; the leads name the originating 1994 primary as the one the chapter does not use.
  The same paragraph omits CD20 entirely, although the body calls it "the same argument with a
    cleaner experiment" and DRG-115's note calls it "the single most useful result in the record
    set for the chapter's argument".

:58-60 [DRG-046, DRG-049]  defect: an ambiguous antecedent sends a limitation to the wrong study.
  chapter says: "The same authors state the limitation that makes such numbers hard to read as
    coverage. Their survey was confined to proteoforms below 30 kDa..."
  The two preceding sentences are about `drown2022tissueproteoforms`; the limitation is
  `mccool2022topdown`'s. The citation is right and the pronoun is not.

:585 [chapter 6]  defect: chapter 12 restates chapter 6 with a stronger causal verb than chapter
  6 uses, and then argues against it.
  chapter 12 says: "@sec-drug-targets presented AR-V7 as the shape of problem where therapy
    produces the isoform."
  chapter 6 says (`chapters/06-cancer.qmd`:843-844): "AR-V7 is the opposite shape of problem, an
    isoform that therapy brings to the fore."
  Chapter 12's own section heading is "Resistance by selecting a form already present", so the
  chapter attributes to chapter 6 a causal wording chapter 6 avoided and that chapter 12 then
  rejects.

:621-625 [DRG-040, DRG-041; ch11 PRO records]  defect (flagged as mild): a conventional antibody
  is offered as precedent inside a single-domain-antibody paragraph.
  chapter says: "RPS24 showed in @sec-rps24-consequence that reagents of this selectivity can be
    made for a difference of three residues"
  chapter 11 says (`chapters/11-transcript-to-protein.qmd`:2632-2636): "Antibodies were raised
    that tell the three protein ends apart ... A reagent therefore exists that sees a proteoform
    rather than a gene." Chapter 11 also records at :2576-2578 that those authors "used tagged
    constructs because no antibody available to them separated the endogenous forms, which differ
    by three amino acids", for the other laboratory. The claim is sound on selectivity and silent on modality; "reagents of this
    selectivity" reads, in context, as nanobodies.

:250-253 [DRG-098]  defect: a scope word dropped from a hedge.
  chapter says: "rather than from a prospective comparison"
  record says:  "rather than from a prospective comparison of cutoffs"

:437-440 [DRG-114]  defect: a detection method and a scope dropped.
  chapter says: "Cells given V1 or V2 had no detectable CD20, while carrying raised levels of
    their own transcript."
  record says:  "cells carrying V1 or V2 had no CD20 detectable by flow cytometry, although all
    three carried elevated levels of their own transcript."

:369-372 [DRG-031]  defect: the tumour type is dropped.
  chapter says: "Lines made resistant to the antibody and to antibody-drug conjugates"
  record says:  "Breast cancer cell lines made resistant..."
  (The chapter does keep "in cell culture rather than in treated patients", which is the part
  that matters.)
```

---

## Factual sentences with no citation (defect 7, listed separately)

Most are the book's own reasoning and several say so, which is the chapter's
strength. The ones that state something:

- `:28` "The gap between ambition and measurement is the largest in this book" — a
  superlative across the whole book; no record, and not checkable against the
  bibliography the way a corpus statement would be.
- `:54-56` "Those two counts run in opposite directions on proteoforms and on
  proteins, **because** the first went deep on two cell lines while the second
  went wide across organs" — the causal clause is the book's.
- `:84-85` "The peptide workflow is the one almost every laboratory runs" — a
  factual statement about practice, no record.
- `:103-104` "A selective drug has to know whether the other isoform is also
  present in the tissue being treated" — this is DRG-058's note verbatim in
  substance ("a selective drug needs to know whether the other isoform is present
  in the same tissue"). Stated in the book's voice and uncited, which SCHEMA
  permits for a kind-3 note; recorded here because the digest hides notes and a
  later pass may not know where it came from.
- `:160-161` "The second is a prerequisite for the first, because a catalogue of
  fifty million ambiguous names would be unusable."
- `:167-168` "A reader of this literature therefore often cannot tell how firmly a
  named proteoform was identified."
- `:281-283` "The companion target is one this book has already met." — DRG-024
  states exactly this and is uncited.
- `:318` "On the measurement question the two programmes differ in the reader's
  favour." — see S2-2.
- `:541-542` "A deletion still leaves a junction to be spliced, so the two need not
  conflict. **That is this book's reading, not either paper's finding.**" — model
  handling; DRG-146's note demands precisely this.
- `:549-551` "This reading of the case is the book's own, stated in no paper cited
  here." — same; matches the leads' "THIS IS THIS PROJECT'S OWN SYNTHESIS".

---

## Chapter 11 / chapter 12 boundary

### B-1. Both chapters answer "can a peptide name an isoform", with different sources and different denominators, and chapter 11 states a rule chapter 12 breaks

`chapters/11-transcript-to-protein.qmd`:1576-1626 is a section whose explicit
position is that this question has no single answer in the book's corpus:

```
chapter 11 says: "Whether a junction can be seen is a different question from whether an isoform
  can be told apart from its siblings. No study read for this book answers the second question on
  a single denominator. Three figures in this chapter's sources come near it, and no two of them
  are measured on the same thing. ... The three figures point in three directions. One counts
  isoforms that cannot be distinguished, one counts database entries that were, and one counts
  sequences carrying any unique peptide at all, so no arithmetic runs between them."
chapter 11 also says (:1591-1593): "That 73 per cent describes isoforms drawn from the groups
  peptide evidence had already failed to separate. It is not a property of annotated isoforms in
  general."
chapter 12 says (:82-106, :697-698): "Peptides rarely name an isoform ... Of 10,444 genes with
  any peptide evidence in one human cell type, 5,993, or 57 per cent, had no isoform that could
  be confirmed at all. ... About one per cent of genes have two isoforms each confirmed by a
  unique peptide."
```

Chapter 12's two per-gene figures (DRG-057, DRG-058) are a **fourth and fifth**
measurement of the quantity chapter 11 says has no common denominator, and
chapter 11's list of three does not include them. Neither chapter cross-references
the other on it. Chapter 12's file knows this: its lead reads "THE ISOFORM-LEVEL
PROPORTION, PARTLY FOUND. The question 'what proportion of annotated isoforms is
distinguishable by any tryptic peptide' was not found stated per isoform in these
sources ... The closest anchored figures are per gene ... The per-gene figure (57
per cent of genes with peptide evidence had no confirmable isoform) is the
strongest form of this number now available to the book." Under
`research/ALLOCATION.md` chapter 11 owns `#sec-is-it-translated`, which contains
`#sec-digest-reach` and `#sec-search-database`, and chapter 12 owns "Measuring
proteoforms (top-down, targeted proteogenomics)". The bottom-up unique-peptide
shortfall is being argued in both chapters, from disjoint sources, with no link
in either direction. Decide which chapter owns it; whichever it is, chapter 12's
closing sentence at `:697-698` has to carry chapter 11's rule that this is not a
property of annotated isoforms in general.

### B-2. One study, two chapters, opposite verdicts, no cross-reference

```
chapter 11 says (:1694-1703): "Both studies below changed the list of sequences the spectra were
  compared against. The first built that list from the sample's own long-read transcriptome, and
  very little new sequence came of it. ... That yielded 14 novel peptides ... That is the same
  study whose unique-peptide figures sit in @sec-digest-reach."
chapter 12 says (:136-142): "The same move works without targeting, by changing the search
  database instead of the instrument. ... In 673 of those, 21 per cent, the identification became
  more specific about which isoform was present. Both results point the same way, and both are
  the protein-side return on @sec-three-axes."
record says:  (ch11 PRO-211 note) "The same paper's effect on isoform assignment rather than on
  novel sequence is DRG-056 in the chapter 12 file."
```

`miller2022longreadproteogenomics` is read by chapter 11 as a near-null result on
new sequence and by chapter 12 as the protein-side payoff of long reads. The two
readings are of different measurements in one paper and are not strictly
contradictory, but a reader meeting both will take them as a contradiction, and
chapter 11's record already names the chapter-12 record that completes the pair.
Chapter 12 should point at `@sec-search-database` (and vice versa).

### B-3. Chapter 11 has amended the independence picture for records chapter 12 cites, and chapter 12's file was not updated

PRO-205, PRO-386, PRO-397 and PRO-411 were written or amended on 2026-12-05 (and
PRO-389 on 2026-12-12). PRO-205's note names `DRG-057` as "from this laboratory",
PRO-397's names `DRG-057` and `DRG-058` as the works behind a shared pipeline,
and PRO-211's names `DRG-056`. **None of DRG-056, DRG-057 or DRG-058 carries a
reciprocal note.** `research/SCHEMA.md` requires a declaration on both sides of
a shared-anchor pair for exactly this reason — "six reviewers found between ten
and twenty such pairs in chapter 9 alone and had to re-derive the relationship
each time, because only one side of each pair declared it" — and the same logic
applies to a cross-file independence relation. This is the mechanical cause of
S1-1: the chapter-12 writer had no way to see it.

### B-4. The boundary is otherwise respected, in both directions

Chapter 11 hands off correctly: `chapters/11-transcript-to-protein.qmd`:2635-2636
"Chapter 12 takes up reagents of that selectivity at @sec-modalities." Chapter 12
points back at `@sec-what-changes` twice (`:15`, `:209`) and at
`@sec-rps24-consequence` once, and all three targets exist in chapter 11 and
carry what chapter 12 says they carry — the alternative-transcription-start
mechanism at `:15-20` of chapter 11, and the isoform-selective antibody at
`:2631-2635`. Chapter 12 adds no transcript-to-protein mechanism of its own and
takes no UTR, translation-efficiency or is-it-translated material. All eight
outgoing `@sec-` references resolve: `@sec-what-changes` and
`@sec-rps24-consequence` to chapter 11, `@sec-three-axes` to chapter 5,
`@sec-fgfr` to chapter 2, `@sec-cancer-therapeutics` and `@sec-drug-targets` to
chapter 6, `@sec-sma` to chapter 7, `@sec-measuring` internal. The chapter-6
verdict `research/ALLOCATION.md` says chapter 12 must state the counter-case to
is stated, at `:666-671`.

---

## Uncited-record triage

Two bibkeys in `research/12-proteoforms-drugs.yml` are cited nowhere in the
chapter, and seventeen further records under cited bibkeys are unused. Every
cited bibkey exists in the file; there are no phantom citations and no record id
cited for a claim it does not make.

### Unused material that the chapter arguably needs

| record(s) | what it holds | triage |
|---|---|---|
| **DRG-148** (`shi2014acquiredresistance`) | "The three published frequencies for these shortened messages do not come from three independent groups. The series reporting the lowest of them shares eight authors with the report that first described the messages." | **Unused and load-bearing.** Its note says it was created *because* a writing pass could not state this from a note and "dropped the whole frequency range rather than state it wrongly", and that what it licenses is "that the published counts range from thirteen per cent upward across series that share authors". The chapter gives two counts (`:475`, `:479`) and omits the third. The chapter's handling is honest as far as it goes — it does say "sharing no author with the first" for the second count — but the record written to fix this exact gap is unused. |
| **DRG-138** (`shi2014acquiredresistance`) | the third frequency, six of forty-eight progressing tumours, restricted to tumours with matched pre-treatment RNA | **Unused**, pairs with DRG-148. |
| **DRG-119** (`pupo2017brafintronic`) | the proposed substitution was absent, before treatment and at progression, in three BRAF-inhibitor-resistant patients carrying the shortened transcript | **Unused and relevant.** This is the only patient-level test of the splicing lesion in the file; its note calls it "the patient half of the argument" and reads it consistently with DRG-131. The chapter kills the substitution on three cell-line counts (`:505-513`) and never mentions the patient result. |
| **DRG-025** (`katoh2026cldn18`) | the review says the clinical cut-offs for this isoform are inconsistent between trials | **Unused and asymmetric.** The chapter states the equivalent for FGFR2b at `:308-316` ("How common the isoform is depends on who measured it") and never for claudin-18, although the file holds this record *and* a lead quoting the regulator's own statement that "Interpretation of findings is confounded by different thresholds used to defined CLDN18.2 positivity." |
| **DRG-126** (`brafinternaldeletions2018`) | "The 2018 deletion report does not reattribute the known transcripts. Its authors present the genomic deletion as a new mechanism of resistance ... rather than as the explanation of them." | **Unused guard, and the chapter brushes it.** `:522-524` places the 2018 case immediately after the 2024 patient evidence, where it reads as corroboration of the reattribution; DRG-126's note says "the book should not credit them with it". The sentence itself is accurate to DRG-140; only its placement is at issue. Flagged as uncertain. |
| **DRG-024** (`katoh2026cldn18`) | the review names FGFR2b as the companion target | **Unused**, and it is the record for the chapter's uncited sentence at `:281-283`. |

### Unused because superseded

| record(s) | triage |
|---|---|
| **DRG-021** (`katoh2026cldn18`, the approval) | **Superseded, correctly.** The chapter cites `fdavyloyapproval2024` (DRG-093) instead, which is what `CONTRIBUTING.md` requires: the primary for an approval is the approval package. |
| **DRG-080** (`genomicdeletions2024altbraf`, the headline summary) | **Superseded by design.** Its own note says "the chapter should rest on those rather than on this summary", and the chapter rests on DRG-127 to DRG-135 and DRG-146/147. Model behaviour. |
| **DRG-120** (`pupo2017brafintronic`, the prediction argument) | **Superseded.** Its note says "Prefer DRG-142 and keep this as support"; the chapter uses DRG-142. |
| **DRG-125** (`poulikakos2011braf`, four transcript boundaries among six patients) | **Absorbed.** DRG-130's note says it "absorbs DRG-125"; the chapter carries the cell-line version at `:501-503`. |
| **DRG-122** (`pupo2017brafintronic`) and **DRG-137** (`rizos2014brafresistance`), allele restriction | **Superseded in effect.** DRG-079 carries "on the mutant allele alone" and the chapter states it once at `:492`. DRG-137's note calls the pre-2024 allele restriction "A nice point for the book" that the chapter does not take. |
| **DRG-132** (`genomicdeletions2024altbraf`, the 2024 allele-restriction argument) | **Unused, correctly.** Its note says "It does not by itself distinguish a deletion from a cis-acting splicing variant, which is why DRG-127 and DRG-130 carry the weight", and the chapter rests on those two. |
| **DRG-123**, **DRG-141** (`brafinternaldeletions2018`, the 0.4 per cent and the 2,439-melanoma denominator) | **Unused, correctly.** Both notes forbid setting that denominator beside a frequency measured in progressing tumours, and the chapter does not print it. |
| **DRG-139** (`genomicdeletions2024altbraf`, the provenance of "up to thirty per cent") | **Unused, correctly.** A guard record; its note is "DO NOT WRITE 'ABOUT THIRTY PER CENT' IN THE BOOK" and the chapter never does. |
| **DRG-143** (`ajiro2015brafbranchpoints`, the hybrid construct) | **Unused.** Its note marks it as the project's own reading of a construct, not a statement in the paper; leaving it out is defensible. |
| **DRG-121** (`pupo2017brafintronic`, clinical weight under combination therapy) | **Partly stale.** Its own note records an independence caveat and says it is "no longer the whole picture". Out of scope now that BRAF is kept as a measurement lesson rather than a therapeutic target. |
| **DRG-023** (`katoh2026cldn18`, the general principle of isoform targeting) | **Out of scope as a citation**; the chapter states the principle in its own voice at `:18-19` and `:337-341`, which is the right home for it. |

---

## Coverage

"Factual sentence" = a sentence carrying a citation, a figure or a percentage,
counted per `##` section. I checked every one of them against every record for
every bibkey cited in its paragraph, and recomputed every percentage.

| `##` section | lines | citations | factual sentences checked | findings |
|---|---|---|---|---|
| Front matter and first-draft callout | 1-25 | 0 | 6 | 1 (S2-6, three parts) |
| Far more proteoforms estimated than measured | 26-194 | 31 | 38 | 11 |
| Claudin-18: a drug that targets one isoform | 195-354 | 28 | 51 | 4 |
| Resistance by selecting a form already present | 355-611 | 54 | 78 | 12 |
| Reagents that discriminate between proteoforms | 612-639 | 5 | 6 | 3 |
| Proteoform medicine as a programme | 640-661 | 3 | 3 | 2 |
| Where this leaves the argument | 662-701 | 4 | 6 | 3 |
| **total** | **701** | **125** | **188** | **36 in 31 entries, plus 4 boundary entries** |

Per-section notes on where the findings cluster: `#sec-measuring` carries eleven
of the thirty-six and three of the five severity-1 entries, and it is the section
whose sources are least independent of one another. `#sec-isoform-selective` is
the cleanest section in the chapter on digits — every trial number, hazard ratio,
denominator and date matches its record exactly, including the four regulatory
documents — and its four findings are all about who did the measuring.
`#sec-resistance` is the longest section and its BRAF subsection is the best
evidence writing in the book's twelfth chapter; its findings concentrate in CD19
and CD20.

---

## Judgement

The chapter is accurate about the molecules and loose about the standing of the
work that measured them. Not one digit in the body is wrong, every percentage
recomputes, the hard denominators survive — "two of the three", "four different
messages", "no proportion can be read off four people", "confidence intervals
crossing one in both cases" — and in three places the chapter labels its own
synthesis as the book's reading rather than smuggling it behind a citation, which
is what the BRAF records demand and what most chapters of this book have had to
be corrected into doing. Where it fails, it fails on the evidence. Four of the
sources behind its measurement section are one laboratory with one last author,
including the review that opens and closes the chapter, and the chapter writes
two of them as mutual confirmation; five review sources are given in the
reporting voice, one of them for the opening figure that the whole chapter is
built around; a comparison that puts one drug programme's assay above the other's
is that programme's own paper; the study that complicates a review's account of
CD19 shares all three of the review's authors; and a disagreement between two
cohorts is settled on a study-design description that appears in no record.
Three note-dependent qualifiers are dropped — a non-specific morpholino control,
an absent limit of detection, a one-sequence-per-gene search space — and in the
third case the chapter draws exactly the conclusion the note forbids. The two
most urgent are structural rather than local: the chapter's last number before
the reader closes the book states a one-cell-line, one-experiment figure as a
property of genes, and chapter 11 has already written down, in prose and in its
records, both the rule that forbids that reading and the laboratory overlap that
explains why nobody caught it. A reader who finishes this chapter will have the
science right and will believe the field is further along, and more independently
corroborated, than the records say.

### Three findings to fix first

1. **S1-1**, the Sheynkman-laboratory overlap behind `#sec-measuring`, together
   with **B-3**, the missing reciprocal notes on DRG-056, DRG-057 and DRG-058.
   One record in `research/12-proteoforms-drugs.yml` and one sentence in the
   chapter fix both, and chapter 11 has already done the work of establishing it.
2. **S1-5**, the closing section's `:697-698`, with **B-1**: the chapter's final
   number has to carry the scope its own body gives it at `:101-103` and the rule
   chapter 11 states at `:1591-1593`.
3. **S1-2** and **S1-3** together, because both are the same move — a result
   from one setting used to answer a question it was not measured on — and both
   sit in the section the rest of the chapter's argument rests on. S1-2 also
   needs the instrument difference the lead names, which means a record.
