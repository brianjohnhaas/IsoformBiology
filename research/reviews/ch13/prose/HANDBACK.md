# Reviewer report — `chapters/13-accounting.qmd` against its claim records

Reviewed 2026-12-12. Read-only pass. Papers were not opened and `paperclip` was
not run: the question is whether the prose is supported by the records, not
whether the records are right.

## Method

Read the chapter whole (135 lines, 22 table rows, 47 body sentences). For every
bibkey in every row I pulled every claim recorded against it anywhere in
`research/*.yml` — claim, note, `topic`, `source.preprint`, `source.journal`,
`evidence.text_access` — and checked **all five cells** of the row, not only the
Figure cell the gate reads. For every `Home` anchor and every outgoing
cross-reference I extracted the named section's body and searched it for the
figure or the statement the chapter attributes to it.

Three method notes that bear on how far to trust this report:

1. **What `check_accounting.py` actually tested here.** It takes `cells[0]` and
   `cells[-1]` of each row and ignores the other three. Worse for this chapter:
   it matches on digits, and **six of the 22 Figure cells contain no digit** —
   `:29` "roughly a quarter", `:30` "about seven in ten", `:31` "about a third",
   `:32` "about half", `:33` "about a tenth", `:35` "a fifth". For those six rows
   its `figures` set is empty and it tested nothing at all. That is how the two
   rounded cells in S1-2 passed a green gate. Its "22 rows checked, 0 mismatches"
   means: 16 rows' digits appear somewhere in some claim for the row's bibkey.
2. **Section ranges had to be extracted twice.** A naive "next heading at this
   level or above" rule truncates a section at the first collapsed callout,
   because a callout's title is written `## `. That silently cut 21 lines off
   `@sec-how-functional`, including the callout that decides one finding below.
   Every range in this report comes from the second, fence-aware pass.
3. **Two files moved under me mid-review.** `chapters/02-animals.qmd` was
   committed at `394b352` while I was reading, shifting its line numbers by one
   (`@sec-how-functional` is now 918-996), and `chapters/01-foundations.qmd`
   carries 9 uncommitted insertions that moved `@sec-scale` to 2148-2174. Line
   numbers below are re-read against the current files. **`chapters/13-accounting.qmd`
   and every `research/*.yml` are unchanged** — `git status --short` shows
   neither — so nothing in the target or the records shifted under the findings.

Gates run (to files, then read): `check_accounting.py` → 22 rows, 0 mismatches.
`accounting_candidates.py` → 14 candidates, 24 with `--all`.

Headline: the figures are clean. **Every one of the 22 Figure cells matches a
claim recorded against that row's own bibkey, and every one is stated in full in
the section its Home cell names** — all 22 confirmed individually, which is what
`ALLOCATION.md:104-106` asks for ("If a number in that chapter disagrees with its
home chapter, the home chapter is right and the table is the bug"). All 22
publication tags are correct against the records. Every defect below is in a
sentence **about** the evidence, and the two worst are in the chapter's own
closing disclosure.

---

## Severity 1

### S1-1. `:131-134` — the chapter tells the reader a list is complete; that list says it is not

```
chapters/13-accounting.qmd:131-134  [provenance disclosure; research/ALLOCATION.md]
  defect: the chapter asserts ALLOCATION.md lists every weakly-provenanced
          source. ALLOCATION.md says of its own list that it is not the whole
          list, and two of this chapter's eight tagged rows are named in it
          nowhere.
  chapter says: "The table marks each one, and `research/ALLOCATION.md` lists
          every source in the book whose provenance is weaker than its DOI
          suggests."
  ALLOCATION.md:180-181 says: "The names below are the original seventeen and
          are no longer the whole list."
```

Evidence, from re-running that file's own two census snippets over
`research/*.yml`:

- **The two `, abstract only` rows are not in `ALLOCATION.md` at all.**
  `conservedas2005humanmouseexons` (`:64`) and `h3b8800phase1lrmds2025` (`:67`)
  appear nowhere in the file; `grep` returns no hit for either. That file counts
  abstract-only sources per research file ("A hundred and twenty sources are
  abstract-only", then `02-animals 38`, `06-cancer 20`) and names none of them.
  A reader sent to the file to check either row finds nothing.
- **The generated 58-source list is one source stale.** 58 bibkeys now satisfy
  that file's own snippet (`preprint: true` with a non-server journal name, which
  is exactly "provenance weaker than its DOI suggests"); 57 are named and
  `mitchell2025dungbeetlesexcascade` is not.
- **The preprint-only list covers 12 of 78.** 78 bibkeys carry `preprint: true`
  with a preprint-server journal; 12 of those names occur in the file and
  **66 do not**. One of the 66 is `zheng2026cattle`, the source of this chapter's
  row at `:38`, which the table tags ", preprint". For this class the bibliography
  emits `@misc` and `zheng2026cattle`'s DOI does not oversell it, so it falls
  outside the narrowest reading of the chapter's sentence — but it is a row the
  chapter has just tagged and sent the reader to that file to check.

ALLOCATION.md itself records why a completeness claim here is the dangerous kind
(`:245-246`): "A hand list of fifteen against a real 58 is worse than no list,
because it implies the other 43 are clean."

### S1-2. `:21-23` — "exactly as its source states it" is a promise two rows break

```
chapters/13-accounting.qmd:21-23  [SCS-017; SCS-005]
  defect: two Figure cells convert a precise percentage that the source states,
          and that the Home section prints, into a verbal fraction.
  chapter says: "Each row gives a figure exactly as its source states it, what
          that figure counts, and the section where the result is stated in
          full, and nothing in it is averaged or pooled."
  SCS-017 says: "about 71.9 per cent of genes carried isoforms whose variation
          along at least one of the authors' three axes, developmental age,
          brain region and cell subtype, did not track variation in the gene's
          own expression"
          → row :30 prints "about seven in ten"; @sec-isoform-only prints 71.9
            (chapters/08-singlecell-spatial.qmd:143)
  SCS-005 says: "28,469 - 34.7 per cent - showed no differential expression of
          the gene"
          → row :31 prints "about a third"; @sec-isoform-only prints 34.7
            (chapters/08-singlecell-spatial.qmd:134)
```

The governing spec is weaker and accurate — `ALLOCATION.md:96-98`: "Every row
restates a figure its home chapter states in full, in the unit the source used."
The chapter has promoted "restates" to "exactly" and then cannot honour it. Both
rows also sit among the six whose Figure cell has no digit, so the gate could not
have caught either. This puts the callout's "no number that is not already stated
in full somewhere earlier in the book" under the same mild strain: 71.9 and 34.7
are stated in full earlier; "seven in ten" and "a third" are not the forms the
book states.

The other four verbal cells are the source's own words and are fine: `:29`
"roughly a quarter" (CAN-002, "roughly a quarter"), `:32` "about half" (LR-035,
"only about half"), `:33` "about a tenth" (SCS-025, "only about a tenth"), `:35`
"a fifth" (VAR-019, "a fifth of those associations").

---

## Severity 2

### S2-1. `:131-134` — what the provenance tags are said to mean is wrong for three of eight tagged rows

```
chapters/13-accounting.qmd:131-134  [PRO-105; CAN-035; ANM-009]
  defect: the paragraph lumps abstracts with preprints and then glosses the
          category as work unchecked outside the group that produced it. Both
          abstract rows are peer-reviewed journal papers whose full text this
          project could not read, and one preprint row's record states the
          published version exists and carries the same figures.
  chapter says: "Several of the strongest figures above are preprints or
          abstracts. The table marks each one ... A number from a preprint is
          not wrong, and it is not yet checked by anyone outside the group that
          produced it."
  PRO-105 note says: "the corpus holds the version of record at doc 112965468
          as an abstract, whose meta.json gives pub_year 2025 and the same DOI,
          with pmid 40147441 and pmcid PMC12121496, and whose abstract carries
          the headline figures without drift"
```

Eight rows carry a tag: six `, preprint` (`:31`, `:32`, `:38`, `:39`, `:40`,
`:65`) and two `, abstract only` (`:64`, `:67`).

- The final sentence is specifically about preprints, and it is **wrong for one
  of the six**: `:39` `lambourne2025tfisoforms` carries `source.journal: Molecular
  Cell` with `preprint: true` because the *lines read* were the bioRxiv version,
  and PRO-105 states the version of record is in the corpus with the same
  headline figures. That number has been checked outside the group.
- The lumping of "abstracts" with preprints misleads for **both** abstract rows.
  `:67` `h3b8800phase1lrmds2025` is *Leukemia Research* 2025 (CAN-035's note
  records resolving its byline from the Crossref record for the journal DOI);
  `:64` `conservedas2005humanmouseexons` is *PNAS* 2005. In this project
  `abstract_only` means the corpus holds only the abstract; to a reader,
  ", abstract only" set beside ", preprint" under a sentence about unreviewed
  work reads as a conference abstract.

ALLOCATION.md:198-200 states the general correction: "preprint-only in this
corpus did not mean unpublished, and in these two cases it did not even mean the
published version was missing." The tags themselves are all correct (census
below); the defect is the one paragraph that tells a reader how to weigh them.

### S2-2. `:48-53` — the two variant counts are printed without the gene counts their record was corrected to carry

```
chapters/13-accounting.qmd:49-51  [VAR-017]
  defect: the record puts the isoform and gene denominators inside the claim so
          the variant counts are not read as transcriptome-wide; the chapter
          prints the variant counts alone, in the paragraph whose point is how
          narrow the configuration is.
  chapter says: "In the B cell data, 1,135 variants had significantly different
          effect sizes on different isoforms of one gene and 153 pushed two
          isoforms in opposite directions [@nagura2025longread]."
  VAR-017 note says: "The isoform and gene counts are now in the claim because
          without them the variant counts read as touching a far wider part of
          the transcriptome than they do."
```

VAR-017's claim gives 1,135 variants across **661 isoforms in 254 genes** and 153
variants across **75 isoforms in 22 genes**. The Home section prints all four
(`chapters/10-variants-qtl.qmd:1156-1162`). The chapter's own preceding sentence
is "The configuration that makes a gene total actively misleading is narrower
than any of these rows", so 22 genes is the measure of exactly the claim being
made, and the reader is asked to take it on trust.

### S2-3. `:65` — a deflationary row whose own bibkey carries three records against reading it that way

```
chapters/13-accounting.qmd:65  [VAR-014; VAR-233; VAR-234; VAR-235]
  defect: the What-it-counts cell drops the two annotation sizes that make the
          comparison interpretable, while three further records on the same
          bibkey reverse the order per variant, state that the three classes
          cannot be compared as discovered, and report them contributing
          comparably once that is corrected.
  row says: "| 13.9 against 2.8 per cent | heritability explained by the
          expression-QTL and splicing-QTL annotations | SBayesRC on blood |
          @sec-how-much | [@liu2025transcriptional], preprint |"
  VAR-014 says: "the roughly 1.0 per cent of SNPs annotated as expression QTLs
          explained 13.9 per cent of heritability on average across traits,
          while the much smaller splicing-QTL annotation - 0.1 per cent of SNPs
          - explained 2.8 per cent"
  VAR-014 note says: "One reading trap: taken per annotated variant it is the
          splicing annotation that carries the higher share of the two"
  VAR-233 says: "splicing QTLs were the most enriched at 27.2-fold, protein QTLs
          next at 25.5-fold and expression QTLs least at 13.6-fold"
  VAR-234 says: "restricted all three to 1,457 genes shared across the datasets,
          down-sampled expression and protein data to the splicing data's sample
          size, and then found the three classes contributed comparably to
          heritability and to prediction, with splicing and protein QTLs
          slightly ahead of expression"
  VAR-235 says: "The authors state plainly what makes the three blood QTL
          datasets incommensurable"
```

The claim carries both annotation sizes and the cell drops them, so the row reads
as a like-for-like comparison of two annotations' power. The Home section does it
correctly (`chapters/10-variants-qtl.qmd:906-912` prints the annotation sizes,
then the reversal at 27.2-fold), so by ALLOCATION.md's tie-breaker the home
chapter is right and the row is the bug. This is also the one place where
SCHEMA's conflict rule bites: printing the figure that points one way and not the
same authors' correction pointing the other is picking a winner.

### S2-4. `:71-76` — the qualification paragraph credits ENCODE4 with a qualification the qualified row's own source published

The two quantities are **exactly what the paragraph says they are**, which is the
part of this check that passes:

- "The major-transcript share is a figure about how much" → ANM-033, "roughly 85
  per cent of protein-coding mRNA in primary tissues came from each gene's major
  transcript". Correct.
- "The ENCODE4 panel asked which transcript that is, and found it changes between
  samples for most protein-coding genes of its own collection" → CAT-005, "73.0
  per cent of the protein-coding genes counted there had two or more different
  predominant transcripts over the panel". Correct, and "of its own collection"
  is the right hedge, because CAT-005 states the denominator is given "only as
  protein-coding genes, without saying whether that is every annotated one or
  only the genes where the panel resolved a predominant transcript at all".

The scope is what fails.

```
chapters/13-accounting.qmd:71-74  [ANM-033; CAT-005]
  defect: the paragraph presents the which-transcript question as ENCODE4's
          contribution; the record behind the qualified row reports the same
          qualification from the same 2013 study, and the Home section states it
          two sentences after the 85 per cent.
  chapter says: "The major-transcript share is a figure about how much. The
          ENCODE4 panel asked which transcript that is, and found it changes
          between samples for most protein-coding genes of its own collection."
  ANM-033 says: "yet the same study found about 35 per cent of genes switching
          which transcript dominates between tissues, and its authors declined
          to conclude that minor transcripts are functionless"
  @sec-how-functional says (chapters/02-animals.qmd:946-947): "About 35 per cent
          of genes switch which transcript dominates between tissues, and those
          authors declined to call minor transcripts functionless"
```

Two consequences. (a) The chapter withholds a figure its own Home section states,
in the one paragraph whose job is to state it. (b) 35 per cent and 73.0 per cent
are two projects' counts of a near-neighbour quantity on different panels under
different inclusion rules, which is the case SCHEMA names: "Any table in the book
that puts counts from different projects side by side must state each project's
inclusion rule or it will read as an error." The chapter states ENCODE4's rule and
never mentions the 2013 count.

---

## Severity 3 — row cells that do not match their record

All five cells of all 22 rows were checked against every claim recorded for that
row's own bibkey. Rows not listed had all five cells supported.

```
chapters/13-accounting.qmd:30  [SCS-017 vs LR-019]
  defect: Assay cell omits the species, and the figure's species scope is the
          subject of a correction on one of the two records behind it.
  row says: "| about seven in ten | ... | single-cell long read, brain | ..."
  SCS-017 says: "Single-cell long-read data from 204,725 mouse cells ... about
          71.9 per cent of genes ... The study's human material was a separate
          set of six adult hippocampi and enters neither figure."
  SCS-017 note says: "Before this pass the record read as a two-species result;
          both figures come from the 204,725 mouse cells described at L63"
  LR-019, same bibkey, uncorrected, still says: "Single-cell long-read profiling
          of mouse and human brain found that for 72 per cent of genes ..."
```
The Home section has it right (`chapters/08-singlecell-spatial.qmd:141`, "A mouse
brain atlas of 204,725 cells"). In a table whose other rows are human except the
one that says "cattle", a bare "brain" reads as human brain. This is the same
family as the two "short read" cells corrected on 2026-12-12 and is the one Assay
cell I would still call wrong. Note also that two records on one bibkey disagree
about species and figure (72 against 71.9) and the row inherits the looser one.

```
chapters/13-accounting.qmd:39  [PRO-108; PRO-107; PRO-112]
  defect: What-it-counts omits the selection rule that defines the denominator,
          and the records call every proportion from this screen a statement
          about an assay panel.
  row says: "| 684 of 936 | gene-level protein interactions not shared by all
          isoforms of the gene | isoform-resolved binding screen, transcription
          factors | ... |"
  PRO-108 note says: "The denominator is gene-level interactions among the 87
          genes of PRO-107 that had at least one isoform binding the partner,
          not all interactions of those genes and not isoform pairs. A missing
          interaction in yeast two-hybrid is an assay negative."
  PRO-112 note says: "This is the record that makes every proportion from
          PRO-105 to PRO-124 a statement about an assay panel rather than about
          proteins in a cell."
```
Read as printed, the row says 73 per cent of a gene's interactions are
isoform-specific. The denominator is interactions the screen itself constructed,
within 87 of the 246 cloned genes, and "not shared" includes assay negatives;
PRO-112 records that those authors call their own figure a floor. The Assay cell
asserts no platform the records deny, so it is not the 2026-12-12 defect.

```
chapters/13-accounting.qmd:37  [VAR-369; VAR-342; VAR-343]
  defect: the same shape as S2-3 and not carried — the count is one test's among
          several on the same data, and records on this bibkey give the spread and
          an error-control result.
  row says: "| 1,383 | multi-isoform genes found by an isoform-aware test and
          missed by summing isoform abundances into a gene total | GEUVADIS,
          isoform-aware test | @sec-isoform-qtl | ... |"
  VAR-342 says: "procedures compared returned between 1,294 and 9,364 genes with
          a cis association, the authors judging the 9,364 and the next-highest
          4,500 to reflect inflated false discovery rather than extra signal,
          while summing the same isoform abundances to a gene total gave 1,552"
  VAR-343 says: "the one that calls a gene associated whenever any single isoform
          of it passes an isoform-level permutation threshold carried an
          empirical false discovery rate of about 20 per cent in simulation"
```
Weaker than S2-3, because the Home section does print this row's own companion
criteria (1,221 of 1,383, and 663 of 1,383 on the stricter test, at
`chapters/10-variants-qtl.qmd:1165-1171`). But the 1,294–9,364 spread is stated in
the book at `chapters/10-variants-qtl.qmd:1288-1289`, which is **outside** the
section the row's Home cell names, so a reader following the Home cell never
meets it. Reported for symmetry with `:65`.

```
chapters/13-accounting.qmd:33  [SCS-025; SCS-202; SCS-203]
  defect: the Assay cell states a chemistry no record behind the row states, and
          attaches a cohort size that one record says is the wrong scope for a
          figure from this paper.
  row says: "| about a tenth | ... | 3'-end single cell, 474 cell types | ..."
  SCS-202 note says: "The 474 cell types in SCS-025 is the paper's overall
          analysis scope, not the cohort behind this figure, which is 234 human
          plus 82 mouse."
```
Two flags, both **uncertain — reported because unsure**. (a) No record behind the
row says "3'-end"; SCS-203 says the cleavage sites came from Microwell-seq data
and that "typical 10x reads rarely" span a cleavage site, which implies the
chemistry without stating it. Under the standard applied on 2026-12-12 — a cell
asserting a platform no record behind the row states — this is in scope. (b)
SCS-202 is correcting the *60 per cent* figure rather than the tenth, and SCS-025
does state "Analysing 474 human and mouse cell types" before giving the tenth, as
does the Home section (`08:378`). Flagged because the same number has already
been shown once to be the wrong scope for a figure from this paper.

```
chapters/13-accounting.qmd:68  [VAR-349]
  defect: Assay cell says "macrophages"; the records say iPSC-derived macrophages
          across six stimulus conditions.
  VAR-349 says: "in up to 84 donors of induced-pluripotent-stem-cell derived
          macrophages, over six conditions"
```
An omission rather than a wrong platform. Listed because Assay is the exposed
column.

```
chapters/13-accounting.qmd:69  [VAR-257; VAR-264]
  defect: Assay cell scopes the figure to neuropsychiatric traits; the claim
          behind the figure does not, and the estimate is a heuristic.
  row says: "| 10 to 20 per cent | ... | isoform-level association testing,
          neuropsychiatric traits | ..."
  VAR-257 note says: "The estimate comes from a heuristic on the chi-squared
          statistics, described in the same paper's methods, not from a
          resampling experiment."
```
The scope is in the paper's title and in VAR-264 ("applied it to 15
neuropsychiatric traits"), which is also how it passes the gate. **Uncertain —
reported because unsure.**

```
chapters/13-accounting.qmd:62  [FND-034]
  defect: a ratio of two totals restated as a per-gene average, in a table whose
          subject is units.
  row says: "| 1.12 | expressed transcripts per gene, averaged | ... |"
  FND-034 says: "Expressed transcripts outnumbered genes by an average factor of
          1.12 in primary tissues"
```
Low; the Home section uses the record's wording
(`chapters/01-foundations.qmd:2166`).

```
chapters/13-accounting.qmd:37  [VAR-369]
  Low: the Assay cell names the cohort but not that it is 87 donors of one
  ancestry on short reads, which is the basis of the record's independence
  argument.
  VAR-369 note says: "a different cohort of 87 Yoruban GEUVADIS donors, short
          reads quantified by kallisto, and no byline name in common with the
          B-cell long-read study the chapter cites"
```

```
chapters/13-accounting.qmd:28, :29  [CAN-005; CAN-003]
  Qualifications on the same bibkey that the table does not carry.
  CAN-005 says: "an initial 2,110 inversely correlated isoform pairs collapsed to
          470 once RNA integrity number was modelled as a covariate"
  CAN-003 says: "in about half of the switches that were not usage-and-expression
          concordant, one partner transcript did not change expression at all,
          which the authors say makes the event better described as a
          single-transcript expression change"
```
Both bear on whether those rows are "isoform effects" in the sense the `##`
heading asserts. CAN-003 is about switches and the row counts transcripts, so they
are not the same denominator. **Uncertain — reported because unsure.**

---

## Low findings on sentences about the evidence

```
chapters/13-accounting.qmd:118-119  [SCS-005 note; VAR-016 note]
  defect: the unit list omits three units the table carries, and "in different
          tissues" describes rows that are not tissue measurements.
  chapter says: "They count genes, isoform pairs, transcripts, events, QTLs and
          associations, measured on different assays in different tissues."
  not in the list: colocalizations (:36), protein interactions (:39), and
          gene-by-cell-class pairs (:31), of which SCS-005's note says
          "Gene-by-cell-class resolution, not per cell."
  VAR-016 note says: "these are immortalised cell lines from healthy donors of
          one ancestry, so nothing here is a measurement made in tissue."
```
The paragraph's argument is that the rows cannot be combined, so understating the
variety of units understates its own case. Four rows are not tissue measurements
at all: `:34` immortalised B cell lines, `:37` GEUVADIS cell lines, `:39`
exogenously expressed clones in yeast and HEK293T, `:66` one mouse fibroblast
line.

```
chapters/13-accounting.qmd:21-23  [VAR-212]
  defect, uncertain: the framing says nothing in the table is pooled, and one
  row's figure is a count taken across 95 datasets and 14 traits.
  VAR-212 says: "Across 95 reprocessed RNA-seq datasets and 14 complex traits,
          713 of 4,270 colocalizations in independent linkage blocks, 16.7 per
          cent, were found only by one of three transcript-level quantifications"
```
Reported separately from S1-2 and marked uncertain, because the pooling is the
source's own and the row discloses it in its Assay cell; the sentence is most
naturally read as "the chapter does not pool across rows", which is true.
"Averaged" is true of no row.

```
chapters/13-accounting.qmd:10-12  [@sec-how-functional; @fig-prevalence]
  defect, uncertain: the cross-reference resolves and the paraphrase of the charge
  is loose.
  chapter says: "Every chapter so far has argued the same proposition one study
          at a time, and none of them has added the figures up. That is the fault
          this book charges the prevalence figure with in @sec-how-functional"
  @sec-how-functional does charge it, in a collapsed callout inside the section
          (chapters/02-animals.qmd:977-996, "The 95 per cent figure and its
          denominators"): "the number now circulates stripped of all of them ...
          Quoted without them, '95 per cent' is uninterpretable rather than
          wrong."
```
The anchor is right. The charge there is that a figure circulates without its
denominator, threshold and detection method — not that nobody added the figures
up — and chapter 4 makes the sharper version at `@fig-prevalence`
(`chapters/04-technology-arc.qmd:888-894`, "reading the column as a rising trend
reads nine questions as one"). Since the chapter's own remedy is to print each
figure beside its unit, the paraphrase points at the right fault by the wrong
name. Flagged, not pressed.

```
chapters/13-accounting.qmd:102-106  [FND-034; ANM-033; ANM-009]
  defect: the chapter assigns all three closing statements to @sec-how-functional;
          its own table puts the first one's figure in @sec-scale, and
          @sec-how-functional does not contain it.
  chapter says: "Most genes express about one transcript, one transcript carries
          most of the output, and most annotated splicing is unconserved and
          probably inconsequential. Those three statements are the subject of
          @sec-how-functional"
  row :62 Home cell says: "@sec-scale"
  @sec-how-functional (918-996, callouts included): "1.12" and "transcripts per
          gene" are both absent. The figure is at
          chapters/01-foundations.qmd:2166, inside @sec-scale.
```
Statements two and three are both in `@sec-how-functional`, so this is one of
three. Also low: "probably inconsequential" is chapter 2's own synthesis sentence
(`02:959`), not a source's, and chapter 13 passes it on without saying so.

```
chapters/13-accounting.qmd:81-83  [SCS-007]
  Low: an omitted author qualifier.
  SCS-007 note says: "the same line says the result does not preclude new
          subpopulations in settings where splicing is known to matter, such as
          developmental transitions or disease."
```
The claim is otherwise carried exactly, including "in those authors' hands", and
the count claim is supported by the home section in its own voice
(`chapters/08-singlecell-spatial.qmd:54-56`, "Four analyses report it, one
published result did not find it, and the count is not what settles it").

```
chapters/13-accounting.qmd:125-127  [PRO-036; PRO-035]
  Low: the favourable restricted result is given as the measure of how far the
  protein layer reaches, and the unrestricted figure is the thinness the paragraph
  is about.
  PRO-036 says: "Restricted to the proteins the proteomics covered best, which the
          paper picks out as those whose genes reach a transcript-level log2 RPKM
          of 7 or more, detection of frame-preserving splicing events rose to
          about 64 per cent, and alternative junctions were then found about as
          often as constitutive ones."
  PRO-035 says: "only about 20 per cent of the exon-exon junctions created by
          frame-preserving alternative splicing [were seen in protein], a
          denominator that counts the skipped forms as well as the included ones"
```
The chapter's "in a well-covered gene" keeps PRO-036's restriction and stays on
the right side of that note's warning against "expressed highly enough to be read
end to end".

---

## Publication status: both directions, all 22 rows

No defects. Per bibkey I took the union of `source.preprint` and
`evidence.text_access` over every record in the corpus; none is mixed, so no row
sits on an ambiguous bibkey.

| rows | bibkey | preprint | text_access | tag in table | verdict |
|---|---|---|---|---|---|
| 27 | zhang2022esophageal | — | full_text | none | correct |
| 28 | zhao2016switching | — | full_text | none | correct |
| 29 | dolgalev2023switching | — | full_text | none | correct |
| 30 | joglekar2024singlecell | — | full_text | none | correct |
| 31 | mantri2026splice | true | full_text | ", preprint" | correct |
| 32 | tzaban2025rna | true | full_text | ", preprint" | correct |
| 33 | fansler2024quantifying | — | full_text | none | correct |
| 34 | nagura2025longread | — | full_text | none | correct |
| 35 | liu2025integrating | — | full_text | none | correct |
| 36 | kerimov2021compendium | — | full_text | none | correct |
| 37 | lapierre2024isoformaware | — | full_text | none | correct |
| 38 | zheng2026cattle | true | full_text | ", preprint" | correct (see S1-1) |
| 39 | lambourne2025tfisoforms | true | full_text | ", preprint" | correct (see S2-1) |
| 40 | reese2023encode4 | true | full_text | ", preprint" | correct |
| 62, 63 | gonzalezporta2013dominanttranscript | — | full_text | none | correct |
| 64 | conservedas2005humanmouseexons | — | abstract_only | ", abstract only" | correct (see S1-1, S2-1) |
| 65 | liu2025transcriptional | true | full_text | ", preprint" | correct |
| 66 | spies2013utrisoform | — | full_text | none | correct |
| 67 | h3b8800phase1lrmds2025 | — | abstract_only | ", abstract only" | correct (see S1-1, S2-1) |
| 68 | alasoo2019promoter | — | full_text | none | correct |
| 69 | bhattacharya2023isotwas | — | full_text | none | correct |

`ALLOCATION.md:102-104` requires exactly this ("A row carries the provenance of
its source, so a preprint or an abstract-only figure says so in the table
itself") and the table complies in all 22 cases, with no missing tag and no tag
that should not be there. The defects are in the two sentences at `:131-134` that
tell a reader what a tag means and where to check it.

---

## Home column

15 distinct anchors appear in Home cells; a further 6 appear only in prose
(`@sec-what-changes`, `@sec-mapt`, `@sec-dtu`, `@sec-is-it-translated`,
`@sec-measuring`, `@sec-sc-structure`). All 21 resolve to a real section, and
**all 22 row figures are stated in full in the section named**, verified on
fence-aware section bodies with wrapped lines joined:

`:27` 42–46 → 06:29 · `:28` 49/229 → 06:41 · `:29` quarter → 06:34 ·
`:30` 71.9 → 08:143 · `:31` 34.7 → 08:134 · `:32` about half → 08:152 ·
`:33` tenth → 08:393 · `:34` 70.6 → 05:829 · `:35` a fifth → 10:1202 ·
`:36` 713/4,270 → 10:528 · `:37` 1,383 → 10:1165 · `:38` 606 → 10:1172 ·
`:39` 684/936 → 11:1764 · `:40` 73.0 → 09:1044 · `:62` 1.12 → 01:2166 ·
`:63` 85 → 02:944 · `:64` 2,000 → 02:931 · `:65` 13.9/2.8 → 10:906 ·
`:66` 32/4 → 11:631 · `:67` "Of 7 and of 36 patients, two in each cohort" →
06:1053 · `:68` 30/24 → 10:1497 · `:69` 10–20 → 10:1429.

The one Home defect is the prose/Home inconsistency at `:102-106`, above.

---

## The closing section's rules (`:85-111`), traced

| rule | traces to | verdict |
|---|---|---|
| wrong unit when two isoforms move in opposite directions, "the sum is unchanged by construction" | VAR-017, VAR-341, VAR-369, VAR-360; "cannot be recovered downstream" is the book's own | supported |
| "at the start of the protein the choice of transcription start site dominates splicing within the leader, as @sec-what-changes sets out" | PRO-001: "attributed 70 per cent of the differences at the start of the protein to the choice of transcription start site, and only 9 per cent to splicing within the 5' UTR" | **carries what the chapter says it carries**; stated at `11:16-19` as "the gene starting transcription somewhere else". Chapter 11 also discloses there that the proportions "describe what has been annotated" and that it is one analysis by one group, which chapter 13 does not repeat |
| "the three-prime UTR case of @sec-utr-only" | PRO-021 and `11:631` | supported |
| "as @sec-mapt shows for tau" | `@sec-mapt` is headed "Tau and a ratio the cell has to hold" | supported |
| the three ordinary-case statements | FND-034; ANM-033; ANM-009, plus chapter 2's own synthesis sentence | supported, but mis-homed: see `:102-106` |
| "@sec-dtu separates total output, isoform composition and individual transcript abundance into three different questions" | `@sec-dtu`, `01:1479-1486` | supported |
| "they have not been overturned by anything in the chapters since" | nothing; a claim about the book's own corpus | the book's own voice and checkable by a reader, so legitimate — but it is the sentence most exposed to the candidates below, since VAR-205 and VAR-234 both qualify two of the three without overturning them |
| `:127-129` "@sec-measuring explains why confirming a particular proteoform in a particular tissue remains a targeted experiment" | `@sec-measuring` (`12:31-226`) carries the targeted-assay case, the 3.6-fold detectability gain over the untargeted approach, 54 isoforms confirmed, and tissue-unique proteoform counts | supported |

---

## The two opposite-pointing rows (`:42-46`)

**The explanation is right and no other row needs it.** I classified all 14 rows
of the first table by whether the printed figure measures the gene-invisible
quantity or its complement. Twelve measure it directly. Exactly two print the
complement, and they are the two the chapter names:

- `:33` Fansler — SCS-025: "only about a tenth of differential 3-prime UTR events
  coincide with a change in that gene's expression". The gloss "it is the small
  number that makes the point" is correct.
- `:32` Tzaban — LR-035: "only about half of the isoforms differentially expressed
  within a cluster arose from genes showing differential expression at the gene
  level as well". Correct.

One consequence for the heading: `## Isoform effects with no gene-level signal` is
false of those two rows read alone, and is repaired three lines below the table.
Low, and I would not change the heading.

---

## Rows that ought to exist

`accounting_candidates.py` returned 14; `--all` returned 24. The ten extra under
`--all` are the records already behind existing rows (VAR-016, VAR-017, VAR-212,
VAR-360, PRO-108, ANM-033, CAT-005, VAR-257, VAR-350) plus FND-033, which is
behind no row and is listed below. **Of the 14 the tool proposes, none belongs in
a table**, and the tool's misses are where the candidates are.

### Triage of the tool's 14

Rejected, matched on "opposite directions" in a sense the tables do not use (two
isoform products with opposing activities, or two variants with opposing effects
— a mechanism, not a gene-against-isoform count, and most carry no figure of the
right kind): FND-283, ANM-019, CEL-004, CEL-029, PFO-162, TECH-238, NEU-003,
CAT-473, PRO-351. Rejected as unrelated quantities: CAT-170 (CAGE support for
annotated TSSs), NEU-241 (minigene against patient RNA), NEU-142 (a dose
threshold), CAN-506 (drug exposure in patients against cell lines — deflationary
in spirit, but with no figure for a Figure cell). NEU-169 (cryptic-exon
conservation indistinguishable from random intronic sequence) is a real
deflationary result of the same family as the `:64` conserved-exon row and also
carries no number; if added it would have to be prose, like the Benegas paragraph.

Two are worth keeping for `@sec-the-rule` rather than for a table: PFO-162 (two
HAB1 splice variants with opposing roles in *Arabidopsis*) and NEU-003 (two MAPT
mutations pushing exon 10 inclusion in opposite directions) are named instances of
the first rule at `:91`, which currently rests only on the table above it.

### The four candidates the tool misses, in the order I would add them

1. **VAR-205 (`fair2024unproductivesplicing`)**, deflationary, no number — the
   strongest omission. "One group argues that the near-independence of expression
   and splicing QTLs at the same gene is partly an artefact of comparing lead
   variants: a gene's top splicing QTL is often one that switches between
   productive isoforms and so does not change expression, while the splicing QTLs
   that do change expression may not be the gene's lead expression QTL." That is
   an authored argument that part of the first table's thesis is a methodological
   artefact, and it bears on five rows (`:34`–`:38`). It is already in the book,
   in the book's own words, at `chapters/10-variants-qtl.qmd:482-487`
   (`@sec-qtl-position`). The chapter has a precedent for a no-number entry at
   `:78`, "One result belongs here and carries no number."
2. **VAR-353 (`alasoo2019promoter`)**, tally table — "only 11 to 25 per cent of
   the lead variants found on gene read counts were in linkage disequilibrium
   above an r-squared of 0.8 with a lead variant found at transcript level,
   whichever transcript-level method was used". Stated in full at
   `chapters/10-variants-qtl.qmd:1257-1260`, inside `@sec-isoform-qtl`. A
   gene-level and a transcript-level map of the same samples barely sharing their
   leads is the tally table's proposition measured another way. That source
   already has a row in the second table, which is a feature: it would show one
   study on both sides, as `gonzalezporta2013dominanttranscript` already does.
3. **FND-033 (`gonzalezporta2013dominanttranscript`)**, deflationary — "the major
   transcript being at least twice as abundant as the next, which held for almost
   80 per cent of expressed genes in primary tissues". Stated in full at
   `chapters/01-foundations.qmd:1536`, inside `@sec-dtu`. This is the dominance
   figure proper, as distinct from the 85-per-cent share of output already in the
   table, and it is the only `--all` candidate on an already-cited bibkey that no
   row covers.
4. **VAR-361 (`zheng2026cattle`)**, tally table — "only 27 per cent of
   isoform-abundance associations shared a causal variant with the gene-expression
   association for the same gene at a posterior above 0.8". Stated at
   `chapters/10-variants-qtl.qmd:1250-1253`. Same shape as VAR-353 in a second
   species. Lower priority: a second row from a source that already has one, and
   VAR-361's note warns its 0.8 posterior is not interchangeable with the lung
   study's 0.7.

Considered and rejected: PRO-256 ("roughly 15 per cent of tandem-tail genes with
significantly different stabilities", stated in the book at `@sec-utr-only`) and
PRO-254 ("the median half-life of near isoforms exceeded that of far isoforms by
only 7.5 per cent") are each a *better* deflationary figure than the `:66` row's
32-against-4, which is the largest effect in that paper rather than its
deflationary summary — but replacing a row is a writer's call, and the `:66` row's
What-it-counts cell carries the inference caveat faithfully. VAR-372 (37.5 per
cent of lead variant-isoform pairs confined to one cell type) is about cell-type
specificity, not about the unit.

### Superseded figures

Every row checked for a later record on the same bibkey that moves it. Three hits,
one of which is a non-finding:

- `:30` — SCS-017 supersedes LR-019 on species and figure (71.9 against 72). See
  the row-cell finding.
- `:65` — VAR-233/234/235 qualify VAR-014. See S2-3.
- `:40` — CAT-005 records that "the same quantity appears in that paper's own
  abstract as 74 per cent; this record follows the body". The row prints 73.0, the
  body figure, matching the Home section, which prints the 74 as well. **Correct
  as it stands**; noted so the next reviewer does not re-flag it. All 14
  `reese2023encode4` records and all 28 `lambourne2025tfisoforms` records were
  scanned for a figure superseding their rows; CAT-005 and PRO-108 are the only
  ones stating those quantities, and PRO-112 bounds PRO-108 as reported above.

---

## Factual sentences with no citation

Most unattached sentences here are the chapter's own reasoning about units, which
is what the chapter is for and what ALLOCATION.md asks of it. Those that state
something checkable:

- `:16-17` "The rows do not share a denominator, so there is no axis they can all
  sit on." — the book's own; true of the rows as printed.
- `:51-53` "Summing isoform counts into a gene total cancels that second group
  exactly, and no amount of depth recovers it." — the first half is VAR-017's own
  wording; "no amount of depth recovers it" carries no record. Defensible as
  arithmetic; listed for completeness.
- `:74-76` "One gene may express the same dominant form in every sample of a
  panel, while another expresses a different one in each. A gene total cannot tell
  those two apart." — the book's own illustration of CAT-005. Fine.
- `:105-106` "they have not been overturned by anything in the chapters since." —
  the book's own claim about its own corpus; see the rule table.
- `:120-121` "The leads behind @sec-isoform-qtl record explicitly that they must
  not be averaged." **Supported and sanctioned.** Lead 4 of
  `research/10-variants-qtl.yml` says: "The 'gene-level-invisible fraction' also
  differs by design and must not be averaged: 70.6 per cent of isoform-abundance
  QTLs in 67 long-read B-cell samples (VAR-016) against 20 per cent of
  isoform-ratio QTLs in 2,622 short-read blood samples (VAR-019)", and
  `ALLOCATION.md:99-103` instructs the chapter to say this. Low scope note: the
  leads prohibit averaging *those* fractions, and the sentence sits in a paragraph
  generalising over all 22 rows; the generalisation is the chapter's own and is
  sound, but the attribution to the leads is wider than the leads. Worth recording
  that lead 4 also demands those two rows stay distinguishable, and the table does
  distinguish them in both the Assay and the What-it-counts cells — the chapter
  working as designed.
- `:131` "Several of the strongest figures above are preprints or abstracts." — 8
  of 22 rows are tagged, so "several" holds; "the strongest" is a judgement.

## Callout (`:3-8`)

- "Assembled from the claim records the earlier chapters were written from" —
  true; every figure traces to a record and every row to its home section.
- "It introduces no source" — **verified exactly**: all 22 bibkeys cited here are
  cited elsewhere in the book, at counts from 1 to 65 occurrences.
- "and no number that is not already stated in full somewhere earlier in the
  book" — true of all 22 figures and of 1,135 and 153, strained only by the two
  rounded renderings in S1-2.
- "not yet reviewed by a second reader" — true until this pass.

---

## The three findings I would fix first

1. **S1-1** (`:131-134`), because it is the sentence telling a reader how to audit
   the chapter, and following it fails: both abstract-only rows are named nowhere
   in `ALLOCATION.md`, that file's preprint-only list names 12 of 78, and the file
   says of its own list that it is no longer whole.
2. **S2-1** (`:131-134`), because the same paragraph then tells the reader the
   wrong thing about what the tags mean, for three of the eight tagged rows —
   including two papers in *PNAS* and *Leukemia Research*.
3. **S2-3** (`:65`), because it is the one row where the records on the row's own
   bibkey point the other way, and the Home section already handles it correctly,
   so ALLOCATION.md's own tie-breaker makes the row the bug.

Runner-up, and the cheapest of all to fix: **S1-2**, one word.

---

## Coverage

"Factual sentences" counted per `##` section: any sentence carrying a citation, a
figure, a cross-reference, or an assertion about the evidence. Table rows counted
separately, five cells each.

| `##` section | lines | rows | factual sentences checked | findings |
|---|---|---|---|---|
| title + callout | 1-8 | — | 4 | 1 (S1-2 partial) |
| opening (untitled) | 10-17 | — | 5 | 1 low (`:10-12`) |
| Isoform effects with no gene-level signal | 19-53 | 14 | 8 | 8 (S1-2, S2-2, rows :30 :33 :37 :39, pooled-uncertain, heading) |
| The deflationary results | 55-83 | 8 | 10 | 6 (S2-3, S2-4, rows :62 :68 :69, SCS-007 omission) |
| Choosing the unit for an analysis | 85-111 | — | 11 | 2 (`:102-106`, and the "probably inconsequential" voice note) |
| Limits on reading the two tables | 113-135 | — | 9 | 4 (S1-1, S2-1, `:118-119`, `:125-127`) |
| **total** | **135** | **22 rows / 110 cells** | **47** | **22 entries** |

Whole-corpus passes run in support: bibkey census of the chapter against every
other chapter (22/22 cited elsewhere); per-bibkey union of `preprint` and
`text_access` over all records for the 22 bibkeys (0 tag defects, no mixed
bibkey); fence-aware section extraction and figure search for all 15 Home anchors
and all 6 prose-only cross-references; regeneration of both ALLOCATION.md
preprint censuses (78 and 58, against 12 and 57 named); full record sweeps of the
two largest bibkeys behind rows (28 `lambourne2025tfisoforms`, 14
`reese2023encode4`) for superseding figures; `accounting_candidates.py` with and
without `--all`; direction classification of all 14 tally rows.

---

## Judgement

The chapter **understates nothing about the biology and overstates its own
bookkeeping**, which for a chapter whose entire content is bookkeeping is the
defect that matters. On the numbers it is the cleanest chapter I have reviewed in
this book: 22 of 22 figures match a claim on the row's own bibkey, 22 of 22 are
stated in full in the section the row names, 22 of 22 publication tags are right
in both directions with no missing tag and none that should not be there, the two
rows printing a complement are flagged and no third row needs flagging, the
qualification paragraph names the right two quantities and hedges ENCODE4's
denominator exactly as its record demands, and every closing rule traces to a
record or is plainly the book's own reasoning. The 2026-12-12 Assay corrections
hold: no cell now asserts a platform its records contradict, and the one Assay
cell I would still call wrong is an omission — "brain" where the record says
204,725 mouse cells and says in a correction note that the human material enters
neither figure. What the chapter gets wrong is the sentences in which it describes
the standing of its own evidence, and they are concentrated in its last
paragraph. It tells the reader that `ALLOCATION.md` lists every weakly-provenanced
source, when that file names 12 of 78 preprint-only sources, omits both of this
chapter's abstract-only rows entirely, and says in terms that its list is no
longer whole; and it glosses its eight provenance tags as work unchecked outside
the group that produced it, when three of the eight are papers in *Molecular
Cell*, *PNAS* and *Leukemia Research* whose full text this project could not read.
Alongside those, the first table promises figures given "exactly as its source
states it" and then rounds 71.9 to seven in ten and 34.7 to a third — a promise
the gate could not test, because six of the 22 Figure cells carry no digit for it
to read. Two omissions push the same way: the B-cell paragraph prints 1,135 and
153 variants without the 254 and 22 genes they touch, in the sentence claiming the
configuration is narrow, and one deflationary row stands at 13.9 against 2.8 while
three records on its own bibkey reverse the order per variant and report the three
classes comparable once the authors correct for sample size. A reader who trusts
`:21-23` and `:131-134` will credit these tables with a discipline the records do
not support, while the tables themselves very nearly have it. The chapter is three
sentences and two cells away from being exactly as careful as it says it is.
