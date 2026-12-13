# Close read of chapter 7, 2026-12-12

One agent, one file: `chapters/07-neuro-mendelian.qmd`. Nothing under
`research/` was touched; no commit was made.

Method. The chapter was read end to end against
`research/07-neuro-mendelian.yml` (388 records). The four prose reviews in
`research/reviews/ch07/prose/` predate the 2026-12-04 rewrite commits
(`7257666`, `e736c0b`, `d763e9f`, `e254f5f`), so they were read for defect
*shapes* rather than for line numbers, and every finding below was re-derived
against the current file. Two mechanical checks were run over the whole
chapter before editing:

- every digit token in each paragraph against the `claim:` fields of the
  records sharing that paragraph's bibkeys. This found one paragraph of
  clinical-genetics percentages carrying no citation at all (finding 13).
- every cited source's `evidence.text_access` and `preprint:` flag against
  what the prose declares. 21 abstract-only and 16 preprint bibkeys are cited;
  the chapter declares the status in five places.

Gates run after editing: `check_style.py`, `check_overlap.py`,
`check_citations.py`, `check_xrefs.py`.

---

## Changes made, with the record behind each

### A. Sentences that said more than their record

**1. "has been measured twice" and a reanalysis called a measurement.**
`#sec-brain-splicing`. The opening counted how much evidence exists for the
brain's rank, and then called the second of the two a long-read measurement.
**NEU-431** says in its own claim that no new sequencing underlies it: the
nanopore reads are the earlier GTEx long-read study's, re-processed through a
second group's pipeline. Now scoped to "two measurements in this book's
corpus" (and "analyses" rather than "measurements", since the EST work was
itself a database analysis), and the provenance is stated. NEU-431's note goes further than the
chapter now does ("a chapter sentence that calls this an independent long-read
measurement would be wrong"), which the new text avoids claiming either way.

**2. The 40 per cent had no denominator.** Same paragraph. **NEU-429** exists
precisely for this, and its note says any chapter sentence giving the figure
needs the denominator beside it. Added: a gene entered a tissue's tally only
with twenty tissue-specific ESTs available, twenty then drawn at random.
NEU-429 was cited nowhere before.

**3. A mouse circuit written as brain splicing in general.** **NEU-427**. The
neurexin paragraph never said mouse, and did not say the rescues were of one
form of the protein. Added "mouse", plus the granule-cell-to-mitral-cell
synapse and the alpha-form dependence.

**4. Two screen hits presented as a discovery.** **NEU-433**. RSRC1 and RBM11
came out of a correlation screen over three human brain datasets, narrowed to
fourteen factors, before the pull-down. Added.

**5. A compound result read as a correction of the repeat ratio.**
**NEU-424**. The P301L line used for PTC-700 and PTC-775 does not itself carry
a shifted 3R:4R ratio; the line that did was a separate S305N line in the same
study. Added, with the eight-week differentiation window. Also added one
sentence saying the compound work began in a dish, because the paragraph's
topic sentence promises a living animal and its first experiment is iPSC
neurons.

**6. A cell-free biochemistry experiment written as what alpha-synuclein's
variants do.** **NEU-434**, cited nowhere before. Every aggregation, seeding
and co-mixing comparison was run between purified recombinant proteins
expressed in E. coli. Added. This is the dispatch's named defect shape for
this chapter and it was the clearest instance of it.

**7. "another laboratory" is the study this chapter already cites.**
**NEU-403**, cited nowhere before. The fluid-assay paper's pointer to a
mass-spectrometry detection of the HDGFL2 cryptic protein resolves, through
its own reference list, to the cryptic-peptide study cited earlier in the
chapter. The prose called it another laboratory and a pointer "rather than a
second measurement", which still left a reader counting two groups. Now says
the two are one piece of work.

**8. An absence that a record from the same paper contradicts.** **NEU-407**,
**NEU-408**, both cited nowhere before. The FUS paragraph said "Both of those
are depletion experiments rather than patient tissue". The same paper reports
FUS intron 6 and 7 retention in primary fibroblasts from a single carrier of
an ALS-causing FUS frameshift (p = 0.001 and p = 0.08). Replaced with that
measurement, with the one-patient denominator, plus NEU-408's licensed
statement that the FUS null and the FUS positive are one group's work by that
group's own account.

**9. "the only study" shape, in the Duchenne-adjacent lesion list.** "four
more lesions in these diseases are far enough along to name" is an assertion
about the state of the literature. Now "worth naming here".

**10. Operating points read as accuracy.** **NEU-445**, cited nowhere before.
The 88-per-cent and 73-per-cent figures at SpliceAI delta 0.20 and 0.50 come
from a set assembled retrospectively from RNA-confirmed splice-disrupting
variants, with no negatives in it. Added: both figures are sensitivities.

**11. A predictor benchmark on a prediction-selected sample.** **NEU-441**,
cited nowhere before. For 176 of the laboratory's own 202 variants, 87 per
cent, a specialist had already judged the variant potentially spliceogenic on
four bundled algorithms before the assay was requested. Added.

**12. A byline fact with no claim behind it, in three places.** The chapter
asserted author-list overlaps that live only in record `note:` fields
(NEU-160's, NEU-233's, NEU-235's, NEU-237's, NEU-036's). Per `SCHEMA.md`'s
third kind of note this is the project's own reading, so the chapter may own
it in its own voice but may not state the byline as a fact. Rewritten in all
three:
- the seddighi/vanzuiden pair: "The two bylines also share names, so this is
  not two independent readings" to "They cannot be counted as two independent
  readings of one question."
- the retina paragraph: the byline sentence is gone, replaced by a licensed
  methods contrast (**NEU-446**, **NEU-447**, both cited nowhere before: the
  2011 study read its mice by electroretinography with light and electron
  microscopy and set out to examine ultrastructure, while the 2009 negative is
  a fundus finding whose abstract presents morphology without saying what it
  showed). The non-independence is now stated once, in the book's voice, after
  all three reports have been named.
- SpliceAI2: "its byline shares name strings with SpliceAI's" to "the newer
  model's own figures rather than an outside benchmark of it".

**13. A paragraph of clinical-genetics percentages with no citation at all.**
`#sec-mendelian-fraction`, the matched-position comparison: 83.5, 16.5, 17.5,
27, the 18-to-39 interval and the 35-to-40 under-ascertainment all stood with
no `[@...]` anywhere in the paragraph. They are **NEU-250**, **NEU-251**,
**NEU-252** of `lord2019splicesites`. Four citations added. `check_citations.py`
cannot see this, because it only checks that keys which are present resolve.

**14. Two yields from overlapping cohorts set side by side.** **NEU-463**,
cited nowhere before. The 303-individual fibroblast study calls itself an
extension of the 48-patient one and recruited 70 of its individuals from it,
and seven of its 32 solved cases were already published. The prose said only
"The denominators differ and the approach does not". Now says the cohorts
overlap.

**15. One model run twice, called "the same style of calculation".**
**NEU-465**, cited nowhere before. The silent-Mendeliome count was produced by
running the published minimum-required-sequencing-depth model at its default
settings. Now stated, with a sentence saying the two counts are one method
applied twice.

**16. A cohort figure written as a trajectory.** **NEU-487**, **NEU-489**,
cited nowhere before. "One group's series across human cortex" is eight
samples, one per developmental stage. Added.

**17. Three regulator and publication result sets that a reader would count as
three.** **NEU-501**, **NEU-502**, cited nowhere before. The chapter gave the
regulator's CS3B interim (51 and 27 subjects, 41 per cent against 0) and then
"a published phase 3 sham-controlled trial" at final analysis, without saying
they are one trial. NEU-502 ties ENDEAR, NCT02193074 and ISIS 396443-CS3B
together; NEU-501 gives the publication's own interim as 21 of 51 against 0 of
27 and says it prompted early termination. Both added, with a sentence saying
the two interim figures are one analysis.

### B. Things simply wrong

**18. A sentence that contradicted its own numbers.** `#sec-splice-prediction`:
SpliceAI at 0.972 was "ahead of all seven other tools compared except
SpliceRover at 0.924", which reads as SpliceRover being ahead of it. **NEU-035**
carries the same construction, so the defect is inherited rather than
introduced. Rewritten as "led the seven other tools compared, though its margin
over SpliceRover, at 0.924, was not statistically significant", which keeps both
halves of the record and drops the contradiction.

**19. A missing blank line before `## RNA sequencing as a diagnostic`,** which
pandoc would have folded into the COL6A1 paragraph, destroying
`#sec-rnaseq-diagnosis`. Reported by the coordinator mid-pass; fixed, and
`scripts/check_headings.py` now reports 0 across 433 headings in 17 files.

**20. A cross-paragraph number with no citation.** The 89 per cent in the
`voskobiynyk2021poisonexon` paragraph belongs to `lim2020tango`; the citation
is now on that sentence.

**21. Tense and referent.** "those that do not bind it" to "those that did
not" (neurexin); "forces production of e1 alone and raised" to "forced"
(MECP2).

### C. Additions that bound a result rather than qualify a sentence

**22. The progranulin failure's controls.** **NEU-425**, cited nowhere before.
A Malat1 oligonucleotide lowered its target in cortex and thalamus in the same
experiments, and deleting the decay factor did raise Tra2b. The chapter calls
this failure the most useful of four lesions, so what failed being the strategy
rather than the delivery is load-bearing for that judgement.

**23. The viltolarsen dose decision.** **NEU-208**: the reviewer supported
approval of the higher dose on the marginally higher mass-spectrometry value,
1.9 against 1.7 per cent. Added to the paragraph that already carries both
assays.

**24. The reporter-versus-locus gap, stated.** **NEU-244**: a plasmid-borne
assay cannot register an effect arising from transcription elongation rate or
nucleosome positioning. The paragraph's topic sentence promised the gap and
then delivered only an exclusion of deep-intronic variants.

**25. The MECP2 switch's mechanism.** **NEU-435**, cited nowhere before. The
two transcripts differ by one exon and start at different codons, giving the
same functional domains. The paragraph's closing sentence, that changing which
transcript is made rather than the protein it encodes is what raised the dose,
previously carried no citation at all; NEU-435 licenses it and is now cited on
it.

**26. Abstract-only status, where a figure is load-bearing.** Declared for the
AAV9 single-dose trial (NEU-196, which carries the 8 per cent historical
survival), for the ENDEAR publication (NEU-501) and for the two retinal mouse
reports (NEU-233, NEU-235, NEU-446). `evidence.text_access` is a record field
rather than a note, and the chapter already declares it in five other places.

**27. Two post-mortem UNC13A analyses read as two cohorts.** **NEU-401**,
**NEU-402**, cited nowhere before. These two records exist for exactly this,
and NEU-401's note says in terms that a chapter must *build* the
non-independence from the two records rather than cite it, because no line of
either paper states it. Added as three cited provenance facts (1,349 samples
from 377 patients in the New York Genome Center dataset; 1,151 of 1,658
quality-controlled samples pulled from four GEO accessions) and one sentence of
the book's own reading.

**28. A catalogue that does not reproduce within one cell line.** **NEU-158**,
**NEU-411**, cited nowhere before. Two ENCODE TDP-43 knockdown datasets in
K562 cells gave 95 cryptic exons of which only 11 appeared in both, and 12 of
the 26 the 2015 report had named. Added at the head of "A catalogue that only
partly reproduces", which until now compared only across systems.

**29. The eteplirsen confirmatory trial.** **NEU-215**, cited nowhere before.
Almost three years after the 2016 accelerated approval the required two-year
randomised trial had not been started. The section's whole argument is that
four approvals rest on a biomarker, so this belongs in it.

**30. The milasen lesion.** **NEU-322**, cited nowhere before. The chapter
called milasen "a splice-modulating oligonucleotide" and never said what it
was aimed at: a novel two-kilobase insertion in MFSD8 intron 6 and the cryptic
splice site it created. Added.

**31. The zorevunersen safety record.** **NEU-357**, cited nowhere before.
Post-lumbar-puncture syndrome in 25 per cent, raised cerebrospinal fluid
protein in 45 per cent in the extensions, two deaths from sudden unexpected
death in epilepsy and one from malnutrition. The chapter described this
programme at length across eight paragraphs with no adverse event in it, which
for a drug whose case rests on open-label extensions is the wrong silence.

**32. The NURTURE milestones.** **NEU-193**. The chapter gave only "all were
alive" from a record that also carries 15 of 15 sitting and 13 of 15 walking
alone. Added, since the paragraph's point is that a large uncontrolled effect
is still uncontrolled.

**33. Two unlicensed claims about how the field works, cut.** "The dish is
where nearly every such design is tested first" and "One hit in two candidates
is the ordinary yield of such a screen" are assertions about general practice
that no record supports. The first is replaced by NEU-425's own conclusion
(the approach failed rather than the delivery or the reagents), the second by
the scope that is licensed (one hit in two, read out in HEK293T cells rather
than neurons, NEU-375). "It is also where the field disagrees most sharply" in
the chapter's opening is now scoped to this book's sources.

**34. Precision on one absence.** "Neither the Vineland-3 nor any cognitive
measure appears in that registered set" now says "among that registration's
primary or secondary measures", which is what **NEU-389** enumerates. As
written it could be read as the primary set alone, and the contrast being
drawn is with a Japanese registration that puts Vineland-3 in its secondary
section.

**35. Readability.** "Three variants is the number this book needs when it
calls splice correction tractable for few patients" to "So splice correction
was the tractable route for three of those 25 variants". "Two tools that are
routinely compared" to "SpliceAI and Pangolin", which names the tools where an
abstraction stood. "Nothing in these records chooses between the three" to
"Nothing read for this book", matching the house phrasing in chapters 11 and
12.

---

## Found and deliberately not changed

**The three remaining non-independence sentences are the book's own voice and
stay that way.** "These two reports cannot be counted as independent of each
other" (tau microtubule pair), "Neither half of that asymmetry can be counted
as independent of the other" (Pick against corticobasal degeneration) and the
new retinal and seddighi/vanzuiden sentences all assert a judgement with no
reason given, because the reason is a byline comparison that lives only in a
note. That is uncomfortable but it is what `SCHEMA.md` prescribes, and the
alternative (deleting them) would leave a reader counting independent
corroboration that the project believes is not there. **What is owed is
records:** a promotion pass that can anchor each overlap the way NEU-401 and
NEU-402 anchor the UNC13A one, from the papers' own lines rather than from
`source.authors`. Four of the notes carrying these relations record that an
earlier version of the same note had the relation backwards, which is the
argument for anchoring them.

**"That group has no connection to the sponsor"** (NEU-346) is left alone. The
claim itself carries that clause, scoped to the sponsor. NEU-346's note adds
that the same group is *not* independent of the 2018 report the chapter cites
four paragraphs earlier, sharing four name strings with it. That is note-only,
and the chapter does not claim independence from that report, so nothing was
written.

**NEU-035's own construction was not corrected in the record.** The record
says SpliceAI was "ahead of all seven other tools compared except SpliceRover
at 0.924", which contradicts the two AUCs it also carries. The prose now reads
the record's evident meaning. The record is not mine to edit and the
construction should be fixed there.

**The abstract-only and preprint declarations are still uneven.** 21
abstract-only bibkeys and 16 preprint bibkeys are cited; the chapter now
declares status in eight places. Declaring all 37 would cost more than it buys
and would read as throat-clearing, so the rule applied was: declare where a
clinical number or an effect size is doing work in the sentence. Undeclared
cases a later pass may want: `bmd2008framerule` and `dmd2006leidendatabase`
(the 91 per cent frame-rule figures), `microtubuledynamics2004taulivingcells`
and `dynamicinstability2005tausubpopulations` (the threefold potency gap and
the tau-to-tubulin ratios), `cummings2016musclernaseq` (the 35 per cent muscle
diagnosis rate).

**The chapter grew by about 8 per cent** in running prose (730 sentences to
786, mean 18.3 to 18.4), which is more than the dispatch wanted. Roughly two
thirds of that is qualifier sentences attached to figures the chapter already
carried, and the trims in finding 33 and 35 went the other way. If this is too
much, the four most cuttable additions are findings 28, 32, 24 and 23, in that
order; findings 6, 7, 8, 10, 27 and 31 should not be cut, because without them
a sentence overstates.

## Records that are owed

1. **The byline overlaps, anchored.** Five relations are asserted in notes and
   nowhere else: NEU-160 against NEU-157 (three name strings), NEU-233 against
   NEU-235 and NEU-237 (Bujakowska and Bhattacharya), NEU-236 against the other
   three (no shared author), NEU-036 and NEU-305 against NEU-028 (four name
   strings, including first and last author), NEU-116 against NEU-117 (three
   name strings, both abstract-only). The UNC13A pair shows the route: anchor
   the dependence inside the documents, as NEU-405 and NEU-408 do, rather than
   from `source.authors`.
2. **NEU-488**, the length bias in the SCN1A long-read method, which the
   authors say makes their inclusion percentages estimates rather than absolute
   values. It bears on the 20N trajectory the chapter now carries with its
   denominator, and it is a claim already, so this is a writing-pass item
   rather than a research one. Not added only because of the growth budget.
3. **NEU-374**, the intron 1 poison exon measured in a patient's own neurons
   (under 1 per cent in three control lines against 3 to 6 per cent, a
   sixteen-fold rise, with an allele-specific oligonucleotide). The chapter
   currently leaves the two new poison exons resting on a HEK293T minigene,
   which understates the evidence. Also a writing-pass item.
4. **NEU-413 and NEU-414**, the dilution problem: about 1 per cent of neuronal
   nuclei in ten ALS-FTD motor cortex samples fell in the TDP-43-depleted
   fraction, and a second group names the same obstacle. Every bulk-tissue
   percentage in `#sec-tdp43` is read against this, and the chapter says
   nothing about it. This is the largest piece of licensed material left
   unused, and it needs a paragraph rather than a clause, which is why it was
   not written here.
5. **NEU-421 against the long-read N-terminal figures.** The tau review
   apportions 54 per cent of adult brain tau to the two-insert class where the
   chapter's long-read record puts the 2N isoforms under 3 per cent. NEU-001's
   note says the review's figures look transposed. `SCHEMA.md` says to record
   the conflict rather than pick a winner; the chapter states only one side.
   Settling which is right is a records question, not a prose one.
6. **NEU-347**, the mouse developmental trajectory of exon 20N (70 per cent at
   embryonic day 14.5 to under 10 per cent by postnatal day 30), the
   counterpart of the human series the chapter carries.

## Gates

| gate | result |
|---|---|
| `check_style.py` | ok, 786 sentences, mean 18.4 |
| `check_overlap.py` | OK, no 8+ word overlap with any recorded quote |
| `check_citations.py` | ok |
| `check_xrefs.py` | 0 cross-reference issues |
| `check_headings.py` | 433 headings, 0 that pandoc would not render |

No file outside `chapters/07-neuro-mendelian.qmd` and this report was touched.
Nothing was staged or committed.

