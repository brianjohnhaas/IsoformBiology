# Chapter 10 records review — block C (VAR-161 to VAR-219)

Reviewer: records against sources (brief 2). 59 records, 12 source documents, all
cited lines opened and read with `paperclip cat` at the cited line plus context.
Every byline read from `content.lines` L2 or L3 rather than from the record's
`authors` field.

Read-only pass. No `research/*.yml` file touched. No replacement claim sentences.

---

## 1. Verdict table

| id | verdict |
|---|---|
| VAR-161 | source metadata wrong |
| VAR-162 | qualifier lost |
| VAR-163 | ok |
| VAR-164 | ok |
| VAR-165 | scope too wide |
| VAR-166 | source metadata wrong |
| VAR-167 | direction wrong |
| VAR-168 | ok |
| VAR-169 | number wrong |
| VAR-170 | ok |
| VAR-171 | qualifier lost |
| VAR-172 | ok |
| VAR-173 | number wrong |
| VAR-174 | ok |
| VAR-175 | qualifier lost |
| VAR-176 | ok |
| VAR-177 | ok |
| VAR-178 | ok |
| VAR-179 | ok |
| VAR-180 | ok |
| VAR-181 | ok |
| VAR-182 | ok |
| VAR-183 | ok |
| VAR-184 | source metadata wrong |
| VAR-185 | source metadata wrong |
| VAR-186 | ok |
| VAR-187 | ok |
| VAR-188 | ok |
| VAR-189 | scope too wide |
| VAR-190 | ok |
| VAR-191 | source metadata wrong |
| VAR-192 | source metadata wrong |
| VAR-193 | ok |
| VAR-194 | source metadata wrong |
| VAR-195 | source metadata wrong |
| VAR-196 | ok |
| VAR-197 | source metadata wrong |
| VAR-198 | source metadata wrong |
| VAR-199 | source metadata wrong |
| VAR-200 | qualifier lost |
| VAR-201 | ok |
| VAR-202 | ok |
| VAR-203 | ok |
| VAR-204 | qualifier lost |
| VAR-205 | ok |
| VAR-206 | ok |
| VAR-207 | ok |
| VAR-208 | ok |
| VAR-209 | ok |
| VAR-210 | ok |
| VAR-211 | ok |
| VAR-212 | ok |
| VAR-213 | ok |
| VAR-214 | scope too wide |
| VAR-215 | ok |
| VAR-216 | number wrong |
| VAR-217 | qualifier lost |
| VAR-218 | ok |
| VAR-219 | scope too wide |

34 ok, 25 not ok. Of the 25, twelve are the single systemic metadata defect in
section 2 and would clear together.

---

## 2. The systemic defect: fourteen records cite a preprint DOI where the journal
version exists

`SCHEMA.md`, "Two editorial rules that came out of the pilot", rule 1: cite the
lines you read, **but record the journal DOI in `source.doi` when one exists**.
`notes-ch10.md` records that the rest of chapter 10 was brought to that pattern
("every new record carries the journal DOI with `preprint: true` where the lines
read are the preprint's"). This block was not.

Both works are now published and both published records are in the corpus:

- GTEx v8: doc **18761881**, abstract-only, `pub_year` 2020,
  doi **10.1126/science.aaz1776**, pmid 32913098, pmcid PMC7737656.
  Records affected: **VAR-161, VAR-162, VAR-184, VAR-194, VAR-195**, all carrying
  `journal: bioRxiv`, `year: 2019`, `doi: 10.1101/787903`.
- TOPMed: doc **186511701**, abstract-only, `pub_year` 2026,
  doi **10.1126/science.adx2989**, pmid 42462027.
  Records affected: **VAR-166, VAR-167, VAR-185, VAR-191, VAR-192, VAR-197,
  VAR-198, VAR-199, VAR-204**, all carrying `journal: medRxiv`, `year: 2025`,
  doi `10.1101/2025.02.19.25322561`.

`preprint: true` is correctly set on all fourteen, and citing the preprint's lines
is correct, so only the DOI, journal and year fields are at issue.

Two consequences worth stating before anyone edits:

- `PMC7737656` is **not** held (`ls` fails), so the GTEx v8 body genuinely remains
  unavailable and these records must keep citing the preprint's lines. The TOPMed
  published record is likewise abstract-only. So this is a metadata change only,
  never a re-anchoring.
- The DOI must change on **all** records under a bibkey at once. I checked every
  `research/*.yml`: `aguet2019gtex` appears on 5 records and
  `orchard2025crosscohort` on 9, all inside `research/10-variants-qtl.yml`, and
  each key currently carries exactly one DOI. Changing a subset would create the
  one-key-two-DOIs failure that `notes-ch10.md` warns about for VAR-027/VAR-028.

**VAR-161's note additionally asserts a falsehood**: "the GTEx v8 bioRxiv preprint,
which is the only version of this work in the corpus". Doc 18761881 is the
published version and is in the corpus.

The third preprint in this block, `bio_523946b16c12` (DeGorter), returned nothing
for a `grep --source abstracts` on its title phrase. That is one route only, so I
record it as **not established** rather than as absence; the briefs are explicit
that a single-route negative is unproven, and section 5 below is a case of exactly
that going wrong.

---

## 3. Detail blocks

### 3.1 The evidence sentences — who did the work, and whether two results are independent

This is where the worst of the block is. I computed the pairwise author
intersection from the bylines I read, not from the records' `authors` fields, and
matched on surname plus given name. Seven real overlaps, none of them a shared
surname coincidence, and only one of the seven is declared anywhere in the block:

| pair | shared authors | declared? |
|---|---|---|
| GTEx v8 ↔ Garrido-Martín 2021 | Diego Garrido-Martín, Roderic Guigó | no |
| GTEx v8 ↔ LeafCutter (Li 2018) | Alvaro N. Barbeira, Hae Kyung Im | no |
| GTEx v8 ↔ TOPMed (Orchard 2025) | François Aguet, Kristin Ardlie | no |
| GTEx v8 ↔ MAGE (Taylor 2024) | Alexis Battle | no |
| GTEx v8 ↔ DeGorter 2023 | Stephen B. Montgomery | no |
| LeafCutter ↔ Fair 2024 | Yang I. Li | yes, VAR-205 |
| MAGE ↔ DeGorter 2023 | Rajiv C. McCoy, Stephanie M. Yan | no |
| Blueprint 2016 (PMC5119954) ↔ Garrido-Martín 2021 | Diego Garrido-Martín, Roderic Guigó | no |

Two false positives my surname+initial pass threw up and I then checked by hand:
GTEx's "Xiao Li" against TOPMed's "Xingnan Li", and TOPMed's "Jiongming Wang"
against Fair's "Jingxin Wang". Neither is a shared author.

Affiliations are in `content.lines` from L4 (L3 in `bio_523946b16c12`, whose byline
sits at L2), and no document maps an individual author to an individual
affiliation line, so everything above is byline-string identity on distinctive
full names, which is this project's reading and not the documents'.

```
VAR-200  qualifier lost
  claim says: "Agreement between two independently generated splicing-QTL
    datasets was measured directly in one case"
  source says: the replication set is the Blueprint immune-cell work the paper
    cites as its reference 27. I resolved that reference: it is Chen et al.,
    Cell 2016, held in full text at PMC5119954, and its byline carries both
    Diego Garrido-Martín and Roderic Guigó — the first author and the senior
    author of the paper that reports this replication. Its own methods name
    sQTLseekeR v2.0 as the splicing-QTL caller, the direct predecessor of the
    sQTLseekeR2 used on the GTEx side. So the two sides share two authors
    including both the reporting paper's first and last author, and the same
    software lineage. The record's note names the software overlap and says
    nothing about the byline.
  lines read: PMC7851174 L25, L87, L161 (reference 27); PMC5119954 L1-L3, L132, L191

  second defect on the same record, the direction of the lookup:
  claim says: "matched variant-gene pairs from the GTEx transcript-ratio
    catalogue were looked up in splicing QTLs mapped in three blood cell types
    in another project"
  source says: the methods sentence states the pairs the other way round — the
    p-values examined are those of variant-gene pairs identified as splicing
    QTLs by sQTLseekeR in the three Blueprint cell types. The section heading
    above it says "replication of GTEx sQTLs", which points the way the claim
    does. The source is internally ambiguous about which set is the discovery
    set, and the claim resolves the ambiguity silently in one direction.
  lines read: PMC7851174 L86-L87
```

```
VAR-175  qualifier lost
  claim says: "the transcript-ratio pipeline and the consortium's own
    intron-excision pipeline were both run on GTEx version 8 genotypes and
    expression"
  source says: the authors ran their own pipeline on v8 and compared the result
    with the splicing QTLs the GTEx Consortium had already published, which is
    not the same as running both pipelines. More importantly, those authors are
    not outside the consortium: the paper's first and last author both appear on
    the GTEx v8 byline. The note records the ordinary asymmetry of a methods
    paper ("the authors of the transcript-ratio pipeline ran the comparison") and
    omits the membership, so a sentence treating this as one group's pipeline
    judged against another group's has no warrant. The event-class and
    power-difference findings themselves are stated at the cited line and are
    accurate.
  lines read: PMC7851174 L18, L59; bio_f292f4666c1a L2
```

```
VAR-204  qualifier lost
  claim says: "two of three GTEx lung or whole-blood trans-splicing QTLs
    replicated in TOPMed"
  source says: the two-of-three figure and both expression-side percentages are
    at the cited line exactly as the claim gives them, and so are the 0.653 and
    0.632 replicating proportions in the reverse direction. What is missing is
    that this is not an arm's-length replication: GTEx v8's first author
    (François Aguet) and one of its senior authors (Kristin Ardlie) are both on
    the TOPMed byline. No note on this record or on any of the other eight
    TOPMed records says so.
  lines read: PMC11875316 L96, L3; bio_f292f4666c1a L2
```

Also bearing on evidence sentences, not graded as separate defects:

- **VAR-192** is the European-bias statement ("84.6 per cent of GTEx donors ...").
  The authors making it include two GTEx v8 leads. That makes the statement
  *stronger*, not weaker, but a chapter sentence of the form "a later cohort
  criticised GTEx's composition" would misdescribe who is speaking. The note's
  other point checks out: GTEx v8 L106 reports its 838 donors as 85.3 per cent
  European American against TOPMed's 84.6 per cent for GTEx, so the two figures
  genuinely differ and no source read here reconciles them.
- **VAR-176** and **VAR-178** are faithful restatements of L59 and L27 and I grade
  them ok, but they rest on the same Garrido-Martín/Guigó-inside-GTEx relation as
  VAR-175. The phrase "the consortium" in those records' topics and claims should
  not be read as a third party.
- **VAR-214 and VAR-215 (DeGorter) are not independent of VAR-183, VAR-187 to
  VAR-190 (MAGE)**: the two cohorts share Rajiv C. McCoy and Stephanie M. Yan.
  VAR-213's note records that both use lymphoblastoid lines and says nothing about
  the byline. `notes-ch10.md` leans on VAR-215 and VAR-190 together as two
  supports for the same conclusion; they are not two independent supports.
- **VAR-164 and the LeafCutter records (VAR-172 to VAR-174, VAR-202)** share
  Barbeira and Im with GTEx v8. So the "method's authors state its limitation"
  framing in VAR-164 is correct, and so is the observation that the consortium
  that adopted the method includes two of its authors.

### 3.2 Numbers, denominators and units

```
VAR-216  number wrong
  claim says: "1,464 events were significantly associated at 5 per cent false
    discovery rate, which is 21 per cent of the 4,739 genes with a testable event"
  source says: the sentence reports 1,464 associated events "corresponding to 21%
    of the 4,739 AS genes". 21 per cent of 4,739 is about 995 genes; 1,464 is
    30.9 per cent of 4,739. The source's "corresponding to" collapses a count of
    events into a proportion of genes; the claim's "which is" asserts that the
    1,464 *is* the 21 per cent, which it cannot be, since the two have different
    units. The note knows the unit problem in general ("the unit here is an
    alternative splicing event, not a gene") and the claim still equates them.
  lines read: PMC6459842 L34
```

```
VAR-169  number wrong
  claim says: "of which 738 were specific to the resting condition and 343 to the
    treated one"
  source says: neither 738 nor 343 is on the cited line. The cited line says
    "over 1000 of which exhibited condition-specific effects". The two figures
    appear only in the paper's abstract, and the body reports the
    condition-specific analysis with explicit filters as 677 high-confidence
    condition-specific sGenes, 477 PBS-specific and 200 FN-f-specific. The
    abstract's 738/343 are variant-level and the body's 477/200 gene-level, so
    they are reconcilable, but the record cites a line that carries neither and
    says nothing about the two reported sets. The 7,188 sQTLs, 3,056 genes, 101
    donors and the split-culture design are all confirmed — the donor structure
    at L22 and L81, not only in the Fig. 1 caption.
  lines read: PMC12381304 L12, L19, L22, L38, L42, L81
```

```
VAR-173  number wrong
  claim says: "the proportion of discoveries shared between pairs of methods,
    estimated by Storey's pi1, ranged only from 0.52 to 0.72"
  source says: the paragraph states the range as "π1 ranging from 0.53 to 0.72 for
    sQTLs identified at 10% FDR" and then lists 0.70, 0.72, 0.52 and 0.66 as the
    individual values. The claim prints a range the source does not state,
    resolving the source's own inconsistency by taking the lowest listed value.
    The note flags that the discrepancy exists and says it is "not resolved
    here"; the claim resolves it. Separately, the 1.36–1.46x and 1.83–2.06x
    fold-differences are quoted "at a similar FDR" (Table 1 gives 1 and 5 per
    cent) while the sharing figures are at 10 per cent FDR, and the claim puts
    both in one sentence without saying so. The note's other catch is correct:
    the running text says 5,774 and Table 1 row L83 says 5,775.
  lines read: PMC5742080 L36, L81-L86
```

```
VAR-162  qualifier lost
  claim says: "14,424 genes carried a cis-splicing QTL ... made up of 12,828
    protein-coding genes, which is 66.5 per cent of those detected, and 1,600
    long intergenic non-coding RNA genes, which is 21.5 per cent"
  source says: all five figures are at the cited line as given. But 12,828 plus
    1,600 is 14,428, not 14,424, so the source's own three numbers do not form
    the partition that "made up of" asserts, and nothing in the record says so.
    And the source states a denominator only for the expression sentence
    ("94.7% of all protein coding and 67.3% of all detected lincRNA genes
    detected in at least one tissue"); the splicing sentence gives bare
    parentheses. The claim's "of those detected" supplies the expression
    sentence's denominator to the splicing figures by analogy. The note states
    the same denominator as fact. The two Spearman figures, 0.92 for splicing and
    0.95 for expression, are correct and correctly assigned.
  lines read: bio_f292f4666c1a L108 (L107 and L109 are figure captions and are
    correctly not cited)
```

```
VAR-189  scope too wide
  claim says: "the measurement of how much a QTL map depends on ancestry was made
    on expression QTLs and not on splicing QTLs ... while for splicing QTLs the
    paper says only that the patterns were qualitatively similar and refers the
    reader to a figure"
  source says: the running text at the cited line does say exactly that, and the
    four expression figures are exact. But the paper's own abstract gives the
    splicing counterpart of the very figure at issue: "These include 1,310 eQTLs
    and 1,657 sQTLs that are largely private to underrepresented populations."
    The 1,310 is the same count the cited line describes as unobserved in the
    European continental group, so 1,657 is its splicing analogue and it is
    stated in the paper, in body text, on a line this block already cites
    elsewhere (VAR-187 quotes that same line). So the record's absence does not
    hold as scoped, and its note — "a splicing-QTL version of these counts may
    exist in its extended data, which was not read because it is a figure" —
    looks in the wrong place.
  lines read: PMC11291278 L11, L49
```

```
VAR-214  scope too wide
  claim says: "in population-by-population comparisons the estimated proportion
    of QTLs replicating in a second population, in a cohort of 599 individuals
    from six African populations, ranged from 0.63 to 0.94 for expression QTLs
    but only from 0.41 to 0.70 for splicing QTLs"
  source says: both ranges are exact. But the sentence that reports them states
    that YRI was excluded from this comparison, and gives the reason — its
    smaller sample size makes replication "more likely reflect power differences
    than biologically relevant differences". So the ranges are over five
    populations, not the six the claim attaches them to. The cohort is 599
    individuals across six populations (L25, L28, L31), with YRI the smallest at
    42, but that is the cohort, not the comparison. The note records the
    exclusion and the power confound, and the claim's "splicing fares worse" is
    stated without either; a reader of the claim alone cannot see that the lower
    splicing range is also what lower power would produce.
  lines read: bio_523946b16c12 L25, L28, L31, L53-L54
```

```
VAR-165  scope too wide
  claim says: "The eQTL Catalogue reprocessed 21 studies uniformly and quantified
    transcription at four levels"
  source says: the four levels are at the cited line and the list is exactly the
    four the claim names. The study count is not: the paper says it downloaded
    data "from 16 RNA-seq and 5 microarray studies", and the four quantification
    levels are the RNA-seq pipeline. Five of the 21 are microarray studies, which
    cannot be quantified at transcript or exon level at all, so "21 studies ...
    quantified at four levels" is wider than what was done; the matching figure
    for the four-level quantification is the 95 RNA-seq datasets that VAR-212
    uses from the same paper. 21 is also not stated anywhere as a number, only
    derivable as 16 plus 5. The absence the claim rests on does hold — a grep
    with the case spelled out shows LeafCutter is named nowhere in the body — but
    the paper's only explicit statement of it is in the Extended Data Fig. 1
    caption, which both depicts Leafcutter among the Catalogue's quantification
    methods and says "Leafcutter splice junction QTLs will be included in a
    future version". Under SCHEMA a caption may not be the sole anchor, so the
    absence is correctly left resting on the four-item enumeration at L61 — but
    anyone writing from this record should know the figure appears to contradict
    it at a glance.
  lines read: PMC8423625 L19, L61, L107
```

### 3.3 Direction, and inferences the cited line contradicts

```
VAR-167  direction wrong
  claim says: "more than doubled how many variants were tested per gene on
    average, from 7,866 to 17,195 in the expression scan, which shows that a QTL
    count also depends on where the frequency threshold is set and not only on
    sample size"
  source says: the two variant counts are exact, and the note is right that they
    are the expression scan's. But the clause the claim draws from them is
    contradicted two sentences later on the same line: lowering the floor from
    0.01 to 0.001 left the gene counts essentially unchanged — 19,465 against
    19,394 expression genes and 8,795 against 8,873 splicing genes — and raised
    only the number of distinct signals, by about 9 per cent. So the cited line
    says a QTL *count* is close to invariant to this threshold while the number
    of signals is not, which is the opposite of what the claim's concluding
    clause states.
  lines read: PMC11875316 L73
```

```
VAR-219  scope too wide
  claim says: "Those authors then asked which way the link runs, and most of it
    runs backwards ... only 21 of them, about 14 per cent of those tested, were
    classed as causal splicing QTLs ... while the most frequent scenario, about
    57 per cent, was a reactive splicing QTL"
  source says: every figure is exact, and "those tested" is the 155 overlapping
    splicing QTLs, so the percentages reconcile. But the cited line continues
    with the reverse result on the larger set: extending the same analysis to the
    513 splicing QTLs that associate marginally with expression without
    overlapping an expression QTL, causal cases rise to 34 per cent and reactive
    cases fall to about 5 per cent, which the authors read as most causal
    splicing QTLs having a moderate effect on expression. "Most of it runs
    backwards" holds for the 155-strong lead-variant-overlap subset and reverses
    on the 513. Neither claim nor note mentions the second set. This is the
    record `notes-ch10.md` nominates as the chapter's bound on its independence
    sentence, and the bound is one-sided as recorded.
  lines read: PMC6459842 L39-L40
```

```
VAR-171  qualifier lost
  claim says: "a 2.1-fold and 2.0-fold difference that comes from the test and
    not from the data, since the data were the same"
  source says: the four counts, the cohort size of 832 and the two fold-figures
    at p < 5e-8 are all exact, and the authors are indeed the developers of the
    method that won, as the note says. What the claim leaves out is on the same
    line: the ratio falls to 1.9 at p < 1e-6, to 1.2 at p < 1e-4 and to roughly 1
    at p < 1e-3, and to 1.7 when the same data are analysed without covariate
    adjustment. The same line also reports a strong overlap between the two
    methods' results and closely matching p-values between their two
    approximations. So the twofold gap is a property of one stringent threshold,
    not of the two tests, and the claim states it as the latter.
  lines read: PMC9470536 L20
```

```
VAR-217  qualifier lost
  claim says: "the splicing QTLs clustered tightly on their events, 66 per cent
    within ten kilobases and 38 per cent inside the event boundaries, and were
    enriched in splicing regulatory sequence: most strongly at the branchpoint,
    with an odds ratio of 17.9, then in exonic and near-exonic sequence within
    300 nucleotides of a splice site with an odds ratio above 5.7"
  source says: all four figures are exact, but the two positional percentages are
    conditioned — the sentence opens "After excluding the HLA region" — and the
    claim drops the condition. And the enrichment list the claim ranks is not the
    source's: the same line reports promoter regions at an odds ratio of 8.6,
    larger than the 5.7 the claim places second, and promoter sequence is not
    splicing regulatory sequence. Ranking branchpoint then exonic/near-exonic as
    the enrichment order omits the one category that does not fit the mechanism
    being argued.
  lines read: PMC6459842 L35
```

---

## 4. Schema items: shared anchors, and the ruling `notes-ch10.md` asks for

I re-ran the duplicate-anchor check over all 355 records with ranges and comma
lists expanded to line sets, not by matching the `lines` string. Three collisions
touch this block, not one:

**(a) `PMC7851174` L27 — VAR-012 and VAR-178.** This is the pair the notes file
asks for a ruling on. **Permissible.** The amended SCHEMA was widened on
2026-12-04 to cover a full-text line that holds two findings, which is exactly
this case: L27 is a single paragraph that states the 52 and 3 per cent figures and
then gives the authors' causal attribution for them. The two quotes are disjoint
spans of that paragraph and the two findings are different. The condition that is
**not** met is the declaration: SCHEMA requires it on both records, VAR-178's note
declares it and VAR-012 has no `note` field at all. So the fix is a declaration on
VAR-012, not a fold-in; folding VAR-178 into VAR-012 would lose the separation
between the number and its attribution, which is the whole point of the pair.

**(b) `PMC9470536` L26 — VAR-009 and VAR-170.** Undeclared on both sides.
The quotes do not overlap: VAR-170's quote is drawn from L24 and VAR-009's from
L26. But VAR-170's claim restates L26's 4,377-of-9,389 finding, which is VAR-009's
entire claim, so the "different findings" condition is strained in a way the L27
pair's is not. VAR-170's own finding — the two-splicing-phenotype comparison at
matched denominators — is genuinely distinct and is the reason the record exists.
A chapter paragraph citing both for the 4,377 would count one result twice.

**(c) `PMC6459842` L5 — VAR-140 and VAR-216.** Undeclared on both sides.
Quotes disjoint again (VAR-216's quote is from L34). But VAR-216's claim restates
L5's cohort description and its 1,464 figure, and VAR-216's note carries the
9-per-cent stimulation-specific figure that is VAR-140's finding. Same pattern as
(b).

**Other schema points**

- No cited line in this block is a figure or table caption. Two records come close
  and both get it right: VAR-174 cites L83-L85 of PMC5742080, which are Table 1's
  data rows, with the caption at L81 uncited, and VAR-162 cites L108 of the GTEx
  preprint with the Figure 1 and Figure 2 captions at L107 and L109 uncited. One
  gap in VAR-174: the cited range does not include L82, the header row that is the
  only place the "1% FDR", "5% FDR" and "YRI" column labels appear, so the claim's
  thresholds and sample set are not inside the anchor.
- No `claim` or `topic` in any of the 59 records contains a four-digit year, so the
  rule that `source.year` must not disagree with a year in a claim sentence is
  satisfied throughout.
- Numbers that live only in a `note` and could be promoted as missing facts, each
  of which I confirmed at the line: VAR-200/VAR-201's "the reported rate for each
  GTEx tissue is the average π1 across the three Blueprint cell types"
  (PMC7851174 L87 — this is what stops 0.96 being read as a single measurement);
  VAR-202's four per-tissue counts 442, 1,058, 1,047 and 692 at 1 per cent FDR
  (PMC5742080 L38); VAR-216's "nine per cent of these splicing QTLs were
  stimulation-specific" (PMC6459842 L5, though see (c) above and VAR-140);
  VAR-186's 2,865 samples from 2,443 unrelated individuals (PMC9470536 L22, L67);
  VAR-194's "the trans-expression count was computed separately for protein-coding
  and long non-coding genes" (bio_f292f4666c1a L111); VAR-195's "the frequency
  floor is five times higher than in the cis scans".

---

## 5. `notes-ch10.md`, agent B's items, checked against the documents

Verdicts are on the notes file, not on the records.

**1. "The 52-per-cent overlap is partly the authors' own phenotype artefact."
Holds, exactly.** L27 reads "This is partially due to our sQTLs being able to
involve transcriptional termini, in addition to canonical splicing events", and
L26 gives 58 per cent terminal/UTR against around 34 per cent internal. One
addition the notes omit and the chapter will want: the same sentence at L27 says
the large overlap "matches what was observed for sQTLseekeR sQTLs in the GTEx pilot
study", so the authors tie it to the phenotype twice, not once.

**2. "The chapter prints a figure-caption explanation as a biological finding."
Half holds, and its conclusion is too strong.** The caption exists and says what
the notes say: Fig. S11's legend at `bio_f292f4666c1a` L406 reads "The small but
significant negative correlation in cis-sQTLs is likely due to the direction of the
splicing change being difficult to define, since LeafCutter captures complex
features of inclusion/exclusion of different parts of the gene." That is a caption
and SCHEMA bars it as a sole anchor. But the notes' further conclusion — "the
single best bounding sentence in the corpus for that section and it cannot be
cited as it stands" — does not follow, because the same consortium bounds the same
observation twice in body text. L399, in the supplementary methods, says
cis-splicing QTLs can cause allele-specific expression only in the parts of the
transcript the splicing change affects and that this does not show up in overall
ASE data. L112, in the main text, says allelic expression data captures primarily
cis-expression QTL effects and that cis splicing variation is not strongly
reflected in gene-level ASE data. Both are citable and both are bounds rather than
biology. What is caption-only is specifically the attribution to the difficulty of
defining splicing direction under LeafCutter. No record in this block cites L112,
L399 or L406.

**3. "The independence argument has two independent bounds." Holds on the
records, but the second bound is one-sided and the two bounds are not
independent of the chapter's own sources.** VAR-205 is exact (PMC11387194 L42,
"two mutually compatible explanations"). VAR-219's figures are exact but omit the
513-set reversal in which causal cases rise to 34 per cent and reactive fall to
about 5 per cent, so as recorded it bounds the chapter harder in one direction
than the source does — see 3.3. VAR-203's odds ratio of 24.2 is exact
(PMC6459842 L41). And the "independent" in the notes' heading needs care: Fair
2024 shares Yang I. Li with the LeafCutter method most of the chapter's counts
rest on, which VAR-205's note does declare.

**4. "The phenotype decides the catalogue, and one paper says so outright."
Holds.** PMC7851174 L59 contains the sentence verbatim and also "while the overlap
between the two sets is moderate". **VAR-170 is as described and every figure in
it checks out** against L24 and L26: 4,192 and 3,489 phenotype-specific genes,
5,113 shared, 2,858 of those called distinct at COLOC PP3 > 0.8, and the same test
and threshold putting 4,377 of 9,389 on the distinct side; 4,192 + 3,489 + 5,113
is 12,794, so the chapter's 12,794 is indeed the union of the two phenotypes, and
the paper's own 61 per cent is (4,377 + 3,405)/12,794 as the note says.

**5. "The counterweight is VAR-172." Holds.** 399 of 491, 81.3 per cent, against
4.7 per cent on permuted samples, at PMC5742080 L37, and the authors do present it
as a false-positive check on their own method.

**6. Ancestry. Holds in part; one companion finding does not.** VAR-214's and
VAR-215's figures are exact, and VAR-186 is exact — PMC9470536 L67 states the
exclusion of non-European individuals in the paper's own statistics section.
**But "VAR-189 is the companion finding ... the field has quantified the ancestry
gap for expression QTLs ... and calls the splicing case only 'qualitatively
similar'" does not hold**: MAGE's abstract gives 1,657 splicing QTLs largely
private to underrepresented populations beside the 1,310 expression QTLs, so that
paper does quantify the splicing case. See VAR-189 in 3.2. Two further
qualifications: the π1 comparison behind VAR-214 excludes one of the six
populations, so "over six African populations and 599 individuals" overstates its
scope; and VAR-215 and VAR-190 are not two independent supports, since MAGE and
DeGorter share two authors.

**7. "Four incompatible overlap figures are now in one file ... the only
matched-denominator comparison available is inside VAR-170." Holds** for this
block. I confirmed each denominator at its line: 52 and 3 per cent are per
splicing QTL within one transcript-ratio catalogue (PMC7851174 L27); 61 per cent is
(4,377 + 3,405)/12,794 (PMC9470536 L26); 11 per cent is 155 lead-variant overlaps
at r² > 0.8 in monocytes (PMC6459842 L38); and the median 46.2 per cent, range 39.4
to 54.9, has **expression**-QTL credible sets at genes with both kinds of QTL as
its denominator (bio_f292f4666c1a L471-L472). VAR-184 is right that this is a
fifth quantity, and its note's reading of the rho of −0.72 is faithful to the
source's wording.

**8. Provenance, three answers. Two hold; the third is wrong, and wrong in the
way the briefs predict.**
- GTEx v8 published version in the corpus as abstract-only with a 2020 Science
  DOI: **holds** — doc 18761881, 10.1126/science.aaz1776. Body not held
  (`PMC7737656` fails), so the ten-or-so records on the preprint's lines are
  right to stay there.
- TOPMed published as abstract-only with a 2026 Science DOI: **holds** — doc
  186511701, 10.1126/science.adx2989, 2026.
- "The keystone 2016 paper is still abstract-only, by four routes on 2026-11-23,
  with no authors and no journal in its metadata. How its 2,893 splicing QTLs were
  called cannot be stated from this corpus at all": **does not hold.** The paper
  is Chen et al., *Cell* 2016, cited as reference 27 by PMC7851174 at L161 with
  pmid 27863251. `paperclip lookup pmid 27863251` returns **PMC5119954**, held
  with a 382-line body, a full byline at L3 and the journal at L2. Its methods
  name the splicing-QTL caller outright: sQTLseekeR v2.0 at L132 and
  Cufflinks v2.2.1 for the isoform-abundance phenotype at L191. So the method can
  be stated from this corpus, and the record of four failing routes should be read
  as four failing routes rather than as absence — the brief's own standing rule.
  Two things follow immediately. The byline carries Diego Garrido-Martín and
  Roderic Guigó, which is what breaks VAR-200 (3.1). And the full text is
  available for any later pass that wants the 2,893.

**9. "Independence: one lineage carries three load-bearing things ... Five other
sources share no authors with it or with each other." Does not hold.** The
lineage is larger than described and the five are not disjoint. GTEx v8 is an
author hub joined to at least four of the other sources in this block, and the
Garrido-Martín/Guigó pair runs through the 2016 keystone paper, the GTEx v8
consortium paper and the transcript-ratio catalogue that compares itself with
GTEx — three of the works the chapter leans on hardest. The full table is in 3.1.

**10. "A ruling needed." Ruled in section 4(a): permissible, declaration missing
on VAR-012, do not fold.** And two further undeclared pairs exist that the notes
file does not mention, section 4(b) and 4(c).

**11. "A readable in-corpus resource nobody has used." Holds, and here is the
resource.** `/papers/PMC7851174/supplements/` holds eight `.xlsx` files each with
an `.md.lines` rendering, and they read. The one that matters is
`41467_2020_20578_MOESM9_ESM.xlsx.md.lines`, which is Supplementary Data 7 — the
file L18 cites for the GTEx-comparison detail. Its single table, "sGenes (common)",
has 49 rows, one per tissue, and 7 columns including a `sGenes (common)` count with
sample values 1976, 1564 and 800. That is the per-tissue arithmetic behind the word
"moderate" in VAR-175 and VAR-176.

**12. From agent C's section, since it bears on this block: "No record in the
chapter 10 research file carries `preprint: true`, and ten are affected." Does
not hold, and is stale.** 91 records in the file now carry it, including all five
GTEx-v8, all nine TOPMed and all three DeGorter records in this block. What is
still open on those records is the DOI field, not the flag — section 2.

---

## 6. Minor points on records graded ok

None of these changes a verdict; each is a place where a writer could go slightly
wrong and the record will not stop them.

- **VAR-194**: "across 49 tissues" is not at L111. The figure is well established
  elsewhere in the same document (L104, L320, and Table S14's own description of
  per-tissue trans-sQTLs across 49 tissues) and in the published abstract at doc
  18761881, so it is true, but it is outside the anchor. Everything else at L111
  is exact, including the consortium's own reading that trans-splicing QTL mapping
  is challenging rather than that the effects are absent.
- **VAR-186**: "its 12,794 genes" is from L24; the cited L67 carries the ancestry
  exclusion only.
- **VAR-166**: "six tissues and cell types" is from L61, not the cited L63; L63
  gives the 352-to-6,454 sample range and the 3,290-to-8,795 gene range exactly.
- **VAR-213**: "599 individuals across six African populations" is at L25, L28 and
  L31, not at the cited L50, which carries the 473-to-842 range, the YRI exclusion
  and the 6,949 meta-analysis figure. The note's claim that the same preprint is
  also held under `PMC10659267` is correct — same DOI, same title, 377 lines.
- **VAR-182**: "replicate-aware and crosslinking-bias-corrected" is supported at
  L25 and L27 (two biological replicates per eCLIP experiment; estimation of
  crosslinking-induced sequence bias from the SMInput), not at the cited L39,
  which carries the two event counts and the three filters.
- **VAR-211**: the source says the lines were "derived primarily from 40–86 Yoruba
  individuals" and the claim drops "primarily", which makes a hedged cohort
  description exact. Nascent RNA is not among the assays listed at the cited L20,
  which names chromatin marks, 4sU-labelled RNA and steady-state RNA and then says
  those data fail to capture spliced mRNA before degradation.
- **VAR-190**: the source says 97.5 to 99.8 per cent of credible sets "had similar
  effect sizes"; the claim says they "did not differ significantly", which asserts
  a test the line does not describe. The note's own reading — a per-pair
  non-rejection rate — is the careful one and is this project's, not the paper's.
- **VAR-198**: the two regulator-linked variants are the third and fourth broadest
  trans-splicing QTLs, at 8 and 5 genes; the two broadest, at 16 and 30 genes, are
  different variants discussed earlier and are not linked to a named splicing
  regulator at this line.
- **VAR-218**: "for the same gene and condition" is stated by the source for the
  35 per cent figure ("the gene they regulate") but not for the 11 per cent, where
  the line says only that 155 splicing QTLs overlap an expression QTL at r² > 0.8.
- **VAR-202**: the tier string "two phenotype definitions applied to one dataset
  and compared" is defensible but one side of the comparison — the 9 to 48 per
  cent pairwise sharing — is another group's published figure that these authors
  cite rather than recompute. The note says so.
- **VAR-193**: the compendium quantifies its own European skew at L19 — 89 per
  cent of 5,714 donors with predominantly European ancestries against 9 per cent
  African or African-American — which is a harder number than the qualitative
  limitation this record carries, and it is on a body line.
- **VAR-176**: see section 5, item 11, for where the numbers behind "moderate"
  actually are.

---

## 7. What I could not check

- The GTEx v8 and TOPMed published bodies. Both are abstract-only in the corpus;
  `PMC7737656` is not held. Every figure in the fourteen affected records is
  therefore a preprint figure, and `notes-ch10.md` is right that counts of this
  kind move in review.
- Garrido-Martín's Supplementary Notes 2 and 3, which carry the detail behind
  VAR-175. The record says they were not read and I did not read them either; the
  claim rests on the introduction's summary at L18, which is what the record says.
- Whether DeGorter 2023 has a published version. One route (`grep --source
  abstracts` on a title phrase) returned nothing, which the briefs say is not
  evidence of absence, so this is open rather than settled.
- VAR-169's note asserts that the CRISPR deletion was of "the alternative exon 8
  of SNRNP70". SNRNP70 and the CRISPR experiment are confirmed at L12; I did not
  verify the exon number, which is context in a note rather than part of the claim.
