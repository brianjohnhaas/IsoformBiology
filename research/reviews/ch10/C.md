# Chapter 10 records review — block C (VAR-161 to VAR-219)

Reviewer: records against sources (brief 2). 59 records, 12 source documents, all
cited lines opened and read at the cited line plus context. Every byline read from
`content.lines` L2 or L3 rather than taken from a record's `authors` field, except
where section 3.1 says otherwise.

Read-only pass. No `research/*.yml` file touched. No replacement claim sentences,
and the "source says" lines below are paraphrase with line pointers rather than
source wording, so that nothing in this report can be copied into a record.

**Method defect to disclose.** I piped several `paperclip grep` results through
`cut -c`, which the dispatch forbids. It truncated line *content*, never the list
of matching lines. Two conclusions in an earlier draft of this report were wrong
because of it and are corrected here: the identity of the keystone 2016 paper
(section 5, item 8) and a claim that "21 studies" appears nowhere in PMC8423625
(VAR-165). I re-read every line that a stated fact depends on without truncation.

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
| VAR-167 | qualifier lost |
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

34 `ok`, 25 not `ok`: 11 `source metadata wrong`, 7 `qualifier lost`, 4 `scope too
wide`, 3 `number wrong`, 0 `direction wrong`, 0 `proposal as finding`, 0 `tier
wrong`, 0 `cannot check`.

The eleven `source metadata wrong` rows are all the one systemic defect in section
2. That defect touches fourteen records in total; the other three carry a heavier
verdict instead, and all fourteen clear together.

---

## 2. The systemic defect: fourteen records carry a preprint DOI where a journal
version exists

`SCHEMA.md`, "Two editorial rules that came out of the pilot", rule 1: cite the
lines you read, but put the journal DOI in `source.doi` when one exists.
`notes-ch10.md` records that the rest of chapter 10 was brought to that pattern.
This block was not. Both works concerned are now published and both published
records are in the corpus:

- **GTEx v8** — doc `18761881`, abstract-only, `pub_year` 2020,
  doi `10.1126/science.aaz1776`, pmid 32913098, pmcid PMC7737656.
  Records: **VAR-161, VAR-162, VAR-184, VAR-194, VAR-195**, all carrying
  `journal: bioRxiv`, `year: 2019`, `doi: 10.1101/787903`.
- **TOPMed** — doc `186511701`, abstract-only, `pub_year` 2026,
  doi `10.1126/science.adx2989`, pmid 42462027.
  Records: **VAR-166, VAR-167, VAR-185, VAR-191, VAR-192, VAR-197, VAR-198,
  VAR-199, VAR-204**, all carrying `journal: medRxiv`, `year: 2025`,
  doi `10.1101/2025.02.19.25322561`.

`preprint: true` is correctly set on all fourteen and citing the preprint's lines
is correct, so only `doi`, `journal` and `year` are at issue.

Two things to know before anyone edits:

- `PMC7737656` is **not** held (`ls` fails) and the TOPMed published record is
  abstract-only, so neither body is readable. This is a metadata change only and
  never a re-anchoring.
- The DOI must change on every record under a bibkey at once. Across all
  `research/*.yml`, `aguet2019gtex` appears on 5 records and
  `orchard2025crosscohort` on 9, all inside `research/10-variants-qtl.yml`, and
  each key currently carries exactly one DOI. Changing a subset would produce the
  one-key-two-DOIs failure `notes-ch10.md` warns about for VAR-027/VAR-028.

**VAR-161's note additionally states something false**: that the bioRxiv preprint
is the only version of this work in the corpus. Doc `18761881` is the published
version and is in the corpus.

The block's third preprint, `bio_523946b16c12` (DeGorter), returned nothing from a
`grep --source abstracts` on a title phrase. That is one route, so I record it as
**not established** rather than as absence. Section 5 item 8 is a case of exactly
that reasoning going wrong, in this report.

---

## 3. Detail blocks

### 3.1 The evidence sentences: who did the work, and whether two results are
independent

I computed pairwise author intersections from the bylines I read, matching on
surname plus given name, then checked every hit by eye. Eight real overlaps among
the documents in this block and one adjacent document; one of the eight is
declared anywhere in the block.

| pair | shared authors | declared in a record? |
|---|---|---|
| GTEx v8 ↔ Garrido-Martín 2021 | Diego Garrido-Martín, Roderic Guigó | no |
| GTEx v8 ↔ LeafCutter (Li 2018) | Alvaro N. Barbeira, Hae Kyung Im | no |
| GTEx v8 ↔ TOPMed (Orchard 2025) | François Aguet, Kristin Ardlie | no |
| GTEx v8 ↔ MAGE (Taylor 2024) | Alexis Battle | no |
| GTEx v8 ↔ DeGorter 2023 | Stephen B. Montgomery | no |
| MAGE ↔ DeGorter 2023 | Rajiv C. McCoy, Stephanie M. Yan | no |
| LeafCutter ↔ Fair 2024 | Yang I. Li | **yes**, VAR-205's note |
| Blueprint 2016 (PMC5119954) ↔ Garrido-Martín 2021 | Diego Garrido-Martín, Roderic Guigó | no |

Two false positives my surname-plus-initial pass produced, which I then rejected
by hand: GTEx's Xiao Li against TOPMed's Xingnan Li, and TOPMed's Jiongming Wang
against Fair's Jingxin Wang.

Five documents in this block share no author with any other: Qi 2022 (brain),
Kerimov 2021 (eQTL Catalogue), Byun 2025 (chondrocytes), Yang 2019 (BEAPR) and
Rotival 2019 (monocytes).

Caveats on the method. Affiliations sit in `content.lines` from L4 — L3 in
`bio_523946b16c12`, whose byline is at L2 — and no document maps an individual
author to an individual affiliation line, so every row above is byline-string
identity on distinctive full names. That is this project's reading, not the
documents'. The Li 2016 byline used in section 5 item 9 comes from VAR-005's
`authors` field (`metadata_source: crossref`), because that document is
abstract-only and carries no byline line.

```
VAR-200  qualifier lost
  claim says: "Agreement between two independently generated splicing-QTL
    datasets was measured directly in one case"
  source says: the replication set is the Blueprint immune-cell work PMC7851174
    cites as its reference 27. I resolved that reference from the reference list
    at L161: pmid 27863251, which `lookup pmid` returns as PMC5119954, held with
    a 382-line body. Its byline carries Diego Garrido-Martín and Roderic Guigó —
    the first author and the senior author of the paper that reports this
    replication. Its methods name the splicing-QTL caller as sQTLseekeR v2.0,
    the direct predecessor of the sQTLseekeR2 used on the GTEx side, and name
    Cufflinks v2.2.1 for the isoform-abundance phenotype. So the two sides share
    two authors, including both the reporting paper's first and last author, and
    the same software lineage. The record's note names the software overlap and
    says nothing about the byline, which is the part that bears on whether this
    is an arm's-length replication.
  lines read: PMC7851174 L25, L86-L87, L161; PMC5119954 L1-L3, L132, L191

  Also on this record, not graded as a second defect. The claim states a
  direction for the lookup — GTEx pairs looked up in the blood cell types. The
  running text at L25 and the section heading above L87 support that reading;
  the methods sentence at L87 reads more naturally the other way, with the
  Blueprint-discovered pairs as the set whose p-values were examined. The source
  is ambiguous on which set is the discovery set, and the claim resolves the
  ambiguity silently. A chapter sentence should not depend on the direction.
```

```
VAR-175  qualifier lost
  claim says: "the transcript-ratio pipeline and the consortium's own
    intron-excision pipeline were both run on GTEx version 8 genotypes and
    expression"
  source says: at L18 the authors describe running their own pipeline on v8 and
    comparing the result against the splicing QTLs the GTEx Consortium had
    already published, which is not the same as running both pipelines. More
    importantly, these authors are not outside that consortium: the paper's first
    and last author both appear on the GTEx v8 byline at L2 of the preprint. The
    note records the ordinary asymmetry of a methods paper and omits the
    membership, so a chapter sentence treating this as one group's pipeline
    judged against another group's has no warrant. The event-class findings and
    the power differences by expression level, intron length and allele
    frequency are stated at L18 and are accurate as recorded.
  lines read: PMC7851174 L18, L59; bio_f292f4666c1a L2
```

```
VAR-204  qualifier lost
  claim says: "two of three GTEx lung or whole-blood trans-splicing QTLs
    replicated in TOPMed"
  source says: the two-of-three figure, both expression-side percentages and both
    reverse-direction replicating proportions are at L96 exactly as the claim
    gives them. What is missing is that this is not an arm's-length replication:
    GTEx v8's first author and one of its senior authors are both on the TOPMed
    byline at L3. No note on this record, or on any of the other eight TOPMed
    records, says so. The record also carries the metadata defect in section 2.
  lines read: PMC11875316 L3, L96; bio_f292f4666c1a L2
```

Three further evidence-sentence observations that I did not grade separately:

- **VAR-192** is the European-bias statement about GTEx. The authors making it
  include two GTEx v8 leads, which makes the statement stronger rather than
  weaker, but a chapter sentence of the form "a later cohort criticised GTEx's
  composition" would misdescribe who is speaking. The note's other point checks
  out: the GTEx v8 preprint reports its own donor composition at L106 as a
  different European percentage from the one TOPMed attributes to it, and no
  source read here reconciles the two.
- **VAR-176** and **VAR-178** are faithful restatements of L59 and L27 and are
  graded `ok`, but they rest on the same relation as VAR-175. "The consortium" in
  their claims and topics is not a third party.
- **VAR-214 and VAR-215 (DeGorter) are not independent of VAR-183 and VAR-187 to
  VAR-190 (MAGE)**: the two cohorts share two authors. VAR-213's note records that
  both use lymphoblastoid lines and says nothing about the byline.
  `notes-ch10.md` leans on VAR-215 and VAR-190 together as two supports for one
  conclusion; they are not two independent supports.

### 3.2 Numbers, denominators and units

```
VAR-216  number wrong
  claim says: "1,464 events were significantly associated at 5 per cent false
    discovery rate, which is 21 per cent of the 4,739 genes with a testable event"
  source says: L34 reports 1,464 associated events and describes them as
    corresponding to 21 per cent of 4,739 genes. 21 per cent of 4,739 is about
    995 genes; 1,464 is 30.9 per cent of 4,739. The source's phrasing collapses a
    count of events into a proportion of genes without saying how; the claim's
    "which is" asserts that the 1,464 *is* the 21 per cent, which it cannot be,
    because the two have different units. The note knows the unit problem in
    general and the claim still equates them.
  lines read: PMC6459842 L34
```

```
VAR-169  number wrong
  claim says: "of which 738 were specific to the resting condition and 343 to the
    treated one"
  source says: neither figure is on the cited line, which states only that over a
    thousand of the splicing QTLs showed condition-specific effects. The 738 and
    343 appear in the paper's abstract at L12. The body's own condition-specific
    analysis, at L42, reports 677 high-confidence condition-specific sGenes after
    three stated filters, split as 400 and 277 lead variants by which condition
    showed the stronger genetic effect; the 477/200 split is given in the Fig. 3
    caption at L38 and so is not available as an anchor under SCHEMA. The record
    cites a line that carries none of these and says nothing about there being
    more than one reported count. I did not establish how the abstract's
    variant-level pair relates to the body's gene-level 677 and am not guessing.
    The 7,188 splicing QTLs, 3,056 genes, the 101 donors and the split-culture
    design all check out, the donor structure at L22 and L81 rather than only in
    the Fig. 1 caption.
  lines read: PMC12381304 L12, L19, L22, L38, L42, L81
```

```
VAR-173  number wrong
  claim says: "the proportion of discoveries shared between pairs of methods,
    estimated by Storey's pi1, ranged only from 0.52 to 0.72"
  source says: L36 states the range as 0.53 to 0.72, for splicing QTLs called at
    10 per cent FDR, and then lists four individual values of which the lowest is
    0.52. The claim prints a range the source does not state, resolving the
    source's own inconsistency by substituting the lowest listed value for the
    stated lower bound. The record's note says the discrepancy exists and is "not
    resolved here"; the claim resolves it. Separately, the two fold-difference
    ranges are reported at a matched FDR that Table 1 shows to be 1 and 5 per
    cent, while the sharing figures are at 10 per cent, and the claim puts both in
    one sentence without distinguishing the thresholds. The note's other catch is
    correct: the running text and the Table 1 row differ by one splicing QTL for
    the same analysis.
  lines read: PMC5742080 L36, L81-L86
```

```
VAR-162  qualifier lost
  claim says: "14,424 genes carried a cis-splicing QTL ... made up of 12,828
    protein-coding genes, which is 66.5 per cent of those detected, and 1,600
    long intergenic non-coding RNA genes, which is 21.5 per cent"
  source says: all five figures are at L108 as the claim gives them. But 12,828
    plus 1,600 is 14,428, not 14,424, so the source's own three numbers do not
    form the partition that "made up of" asserts, and nothing in the record says
    so. And the source states a denominator only for its expression sentence,
    where the percentages are explicitly of genes detected in at least one
    tissue; the splicing sentence gives bare parenthesised percentages. The
    claim's "of those detected" carries the expression sentence's denominator
    across to the splicing figures by analogy, and the note then states that
    denominator as fact. The two Spearman figures are correct and correctly
    assigned, 0.92 to splicing and 0.95 to expression.
  lines read: bio_f292f4666c1a L108; L107 and L109 are figure captions and are
    correctly not cited
```

```
VAR-189  scope too wide
  claim says: "the measurement of how much a QTL map depends on ancestry was made
    on expression QTLs and not on splicing QTLs ... while for splicing QTLs the
    paper says only that the patterns were qualitatively similar and refers the
    reader to a figure"
  source says: the running text at L49 does say that, and the four expression
    figures are exact. But the paper's abstract at L11 reports a count of
    splicing QTLs that are largely private to underrepresented populations,
    stated beside the matching expression count — and that expression count is
    the same 1,310 the cited line describes as unobserved in the European group.
    So a splicing figure for this question exists, in body text, on a line this
    block already cites for VAR-187. Whether the splicing figure is strictly the
    analogue of the expression figure is my inference from the two being paired
    in one sentence; I grepped for it without truncation and it occurs only at
    L11, with no definition in the body. The verdict does not depend on that
    inference: "the paper says only" is false as soon as L11 is read, and the
    record's note looks in the wrong place when it suggests a splicing version
    "may exist in its extended data".
  lines read: PMC11291278 L11, L49
```

```
VAR-214  scope too wide
  claim says: "in population-by-population comparisons the estimated proportion
    of QTLs replicating in a second population, in a cohort of 599 individuals
    from six African populations, ranged from 0.63 to 0.94 for expression QTLs
    but only from 0.41 to 0.70 for splicing QTLs"
  source says: both ranges are exact at L54. But the same sentence states that one
    of the six populations was left out of this comparison, and gives the reason:
    its smaller sample size makes a replication estimate reflect power rather
    than biology. So the ranges are over five populations, not the six the claim
    attaches them to. The cohort is indeed 599 individuals across six populations
    (L25, L28, L31), with the excluded one the smallest at 42 samples, but that
    is the cohort and not the comparison. The note records both the exclusion and
    the power confound; the claim's "splicing fares worse" carries neither, so a
    reader of the claim alone cannot see that the lower splicing range is also
    what lower power would produce.
  lines read: bio_523946b16c12 L25, L28, L31, L53-L54
```

```
VAR-165  scope too wide
  claim says: "The eQTL Catalogue reprocessed 21 studies uniformly and quantified
    transcription at four levels"
  source says: the four levels are at L61 and the list is exactly the four the
    claim names, and the figure of 21 studies is stated in the paper's abstract at
    L7, so that part of the claim is sound. What is wrong is joining them. L19
    breaks the 21 into 16 RNA-seq and 5 microarray studies, and L20 states
    directly that the four-trait mapping was done for the RNA-seq datasets while
    the microarray datasets were analysed at gene level only. So the four levels
    apply to 16 of the 21 studies, and the matching denominator for that
    quantification is the 95 RNA-seq datasets VAR-212 uses from the same paper.
    The absence the claim rests on does hold — a within-document grep with the
    case spelled out shows no mention of intron excision in the body — but the
    paper's only explicit statement of it is the Extended Data Fig. 1 caption at
    L107, which both shows Leafcutter among the Catalogue's quantification
    methods and says its junction QTLs are deferred to a future version. SCHEMA
    bars a caption as a sole anchor, so leaving the absence on L61's enumeration
    is right; anyone writing from this record should nevertheless know that the
    figure appears to contradict it at a glance.
  lines read: PMC8423625 L7, L19, L20, L61, L107
```

### 3.3 Inferences the cited line does not carry, or contradicts

```
VAR-167  qualifier lost
  claim says: "more than doubled how many variants were tested per gene on
    average, from 7,866 to 17,195 in the expression scan, which shows that a QTL
    count also depends on where the frequency threshold is set and not only on
    sample size"
  source says: the two variant counts are exact and the note is right that they
    are the expression scan's. But the line goes on to report what lowering the
    floor did to the results: the number of genes with a QTL barely moved in
    either phenotype, by well under one per cent either way, while the number of
    distinct signals rose by about 9 per cent. So the inference is drawn from the
    size of the tested space and stated as though it were about the yield, and
    the only yield that moved is the signal count, not the gene count the rest of
    this block reports. A chapter sentence built on this claim would say
    something the cited line declines to say.
  lines read: PMC11875316 L73
```

```
VAR-219  scope too wide
  claim says: "Those authors then asked which way the link runs, and most of it
    runs backwards ... only 21 of them, about 14 per cent of those tested, were
    classed as causal splicing QTLs ... while the most frequent scenario, about
    57 per cent, was a reactive splicing QTL"
  source says: every figure is exact, and "those tested" is the 155 overlapping
    splicing QTLs, so both percentages reconcile against that denominator. But
    L40 continues with the reverse result on the larger set: extending the same
    classification to the 513 splicing QTLs that associate marginally with
    expression without overlapping an expression QTL, the causal share rises to
    about a third and the reactive share falls to a few per cent, which the
    authors read as most causal splicing QTLs having only a moderate effect on
    expression. So "most of it runs backwards" holds for the lead-variant-overlap
    subset and reverses on the larger set. Neither claim nor note mentions the
    second set. This is the record `notes-ch10.md` nominates as the chapter's
    bound on its independence sentence, and as recorded the bound is one-sided.
  lines read: PMC6459842 L38-L40
```

```
VAR-171  qualifier lost
  claim says: "a 2.1-fold and 2.0-fold difference that comes from the test and
    not from the data, since the data were the same"
  source says: the four counts, the cohort size and both fold-figures at the
    genome-wide threshold are exact, and the note is right that the authors
    developed the method that won. What the claim omits is on the same line: the
    ratio falls as the threshold is relaxed, reaching roughly one at the loosest
    threshold reported, and falls again when the same data are analysed without
    covariate adjustment. The same line also reports a strong overlap between the
    two methods' results and close agreement between their two p-value
    approximations. So the twofold gap is a property of one stringent threshold
    rather than of the two tests, and the claim states it as the latter.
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
    conditioned — the sentence that reports them begins by excluding the HLA
    region — and the claim drops the condition. And the ranking the claim builds
    is not the source's: the same line reports a larger odds ratio for promoter
    regions than the 5.7 the claim places second, and promoter sequence is not
    splicing regulatory sequence. Ordering branchpoint then exonic and
    near-exonic omits the one category that does not fit the mechanism being
    argued.
  lines read: PMC6459842 L35
```

---

## 4. Schema items: shared anchors, and the ruling `notes-ch10.md` asks for

I re-ran the duplicate-anchor check over all 355 records with ranges and comma
lists expanded to line sets rather than by matching the `lines` string. Three
collisions touch this block, not one.

**(a) `PMC7851174` L27 — VAR-012 and VAR-178.** The pair the notes file asks for a
ruling on. **Permissible.** The amendment of 2026-12-04 widened the exception to a
full-text line holding two findings, which is this case: L27 is one paragraph that
states the 52 and 3 per cent figures and then gives the authors' causal
attribution for them. The two quotes are disjoint spans of that paragraph and the
two findings differ. The condition **not** met is the declaration: SCHEMA requires
it on both records, VAR-178's note has it and VAR-012 has no `note` field at all.
So the remedy is a declaration on VAR-012, not a fold-in. Folding VAR-178 into
VAR-012 would merge a number with its causal attribution, which is the separation
the pair exists to preserve.

**(b) `PMC9470536` L26 — VAR-009 and VAR-170.** Undeclared on both sides. The
quotes are disjoint, because VAR-170's quote is drawn from L24 and VAR-009's from
L26. But VAR-170's claim restates L26's 4,377-of-9,389 result, which is VAR-009's
whole claim, so the "different findings" condition is strained in a way the L27
pair's is not. VAR-170's own finding — the two-splicing-phenotype comparison at
matched denominators — is genuinely distinct and is why the record exists. A
chapter paragraph citing both for 4,377 would count one result twice.

**(c) `PMC6459842` L5 — VAR-140 and VAR-216.** Undeclared on both sides. Quotes
disjoint again, VAR-216's being drawn from L34. But VAR-216's claim restates L5's
cohort description and its 1,464 figure, and VAR-216's note carries the
stimulation-specific percentage that is VAR-140's finding. Same pattern as (b).

**Other schema points**

- No cited line in this block is a figure or table caption, and two records get
  close and get it right: VAR-174 cites the Table 1 data rows of PMC5742080 with
  the caption at L81 uncited, and VAR-162 cites L108 of the GTEx preprint with the
  Figure 1 and Figure 2 captions at L107 and L109 uncited. One gap in VAR-174: the
  cited range omits L82, the header row that is the only place the FDR thresholds
  and the sample set named in the claim appear, so those are outside the anchor.
  VAR-169 is the one record whose defect runs the other way: the split closest to
  its claim lives in a caption (section 3.2).
- No `claim` or `topic` among the 59 records contains a four-digit year, so the
  rule that `source.year` must not disagree with a year inside a claim sentence is
  satisfied throughout the block.
- The one document held twice is `bio_523946b16c12`, also present as
  `PMC10659267` with the same DOI and title and a 377-line body. VAR-213's note
  says so and is correct. No record cites `PMC10659267`.

---

## 5. `notes-ch10.md`, agent B's items, checked against the documents

Verdicts here are on the notes file, not on the records.

**1. "The 52-per-cent overlap is partly the authors' own phenotype artefact."
Holds, exactly.** L27 attributes the large overlap partly to the authors' own
splicing QTLs being able to involve transcriptional termini, and L26 gives the
terminal-and-UTR share against the internal-exon share as VAR-177 records them.
One addition the notes omit: the same sentence at L27 also says the overlap
matches what an earlier application of the same software family found, so the
authors tie it to the phenotype twice rather than once.

**2. "The chapter prints a figure-caption explanation as a biological finding."
Half holds, and its conclusion is too strong.** The caption exists and says what
the notes say: the Fig. S11 legend at `bio_f292f4666c1a` L406 attributes the small
negative correlation to the difficulty of defining the direction of a splicing
change under the intron-excision quantification. That is a caption, and SCHEMA
bars it as a sole anchor. But the notes' further conclusion — the single best
bounding sentence in the corpus and uncitable as it stands — does not follow,
because the same consortium bounds the same observation twice in body text. L399,
in the supplementary methods, explains that a splicing QTL can produce allelic
imbalance only over the part of the transcript its splicing change affects, and
that this does not surface in whole-gene allelic expression data. L112, in the
main text, concludes that the allelic expression data mainly capture expression
QTL effects and that cis splicing variation is weakly reflected at gene level.
Both are body lines and both are bounds rather than biology. What is caption-only
is specifically the attribution to the direction problem under that quantification
method. No record in this block cites L112, L399 or L406.

**3. "The independence argument has two independent bounds." Holds on the
records, but the second bound is one-sided and the pair is not independent of the
chapter's own sources.** VAR-205 is exact against L42, including that the two
reconciliations are offered as compatible explanations rather than a measured
decomposition. VAR-219's figures are exact but omit the reversal on the larger set
(section 3.3), so as recorded it bounds the chapter harder in one direction than
the source does. VAR-203's odds ratio is exact against L41. And Fair 2024 shares
an author with the intron-excision method most of the chapter's counts rest on,
which VAR-205's note does declare.

**4. "The phenotype decides the catalogue, and one paper says so outright."
Holds.** The sentence the notes quote is at PMC7851174 L59, in the authors' own
discussion, and the same sentence describes the overlap between the two
catalogues as moderate. **VAR-170 is as described and every figure in it checks
out** against L24 and L26: the two phenotype-specific gene counts, the shared
count, the number of shared genes called distinct at the colocalization threshold,
and the same test and threshold applied to the splicing-against-expression
comparison. The three counts sum to 12,794, so the chapter's 12,794 is indeed the
union of two phenotypes, and the paper's own 61 per cent is the composite the
note describes.

**5. "The counterweight is VAR-172." Holds.** The lookup, the two percentages and
the permuted control are all at L37, and the authors do present it as a
false-positive check on their own method.

**6. Ancestry. Holds in part; one companion finding does not.** VAR-214's and
VAR-215's figures are exact, and VAR-186 is exact — the ancestry restriction is
stated in the paper's own statistics section at L67, not in a caption. **But the
notes' claim that VAR-189 shows the field quantifying the gap for expression QTLs
and calling the splicing case only "qualitatively similar" does not hold**: MAGE's
abstract gives a splicing count beside the expression count (section 3.2). Two
further qualifications on this item: the π1 comparison behind VAR-214 excludes one
of the six populations, so the notes' "over six African populations and 599
individuals" overstates its scope; and VAR-215 and VAR-190 are not two
independent supports, since the two cohorts share two authors.

**7. "Four incompatible overlap figures are now in one file ... the only
matched-denominator comparison available is inside VAR-170." Holds** for this
block. I confirmed each denominator at its line: the 52 and 3 per cent are per
splicing QTL within one transcript-ratio catalogue (PMC7851174 L27); the 61 per
cent is a composite over that paper's union of two splicing phenotypes
(PMC9470536 L26); the 11 per cent is a lead-variant linkage overlap in monocytes
(PMC6459842 L38); and the median 46.2 per cent has **expression**-QTL credible
sets at genes carrying both kinds of QTL as its denominator
(bio_f292f4666c1a L471-L472). VAR-184 is right that this is a fifth quantity, and
its note's reading of the negative rho and the authors' power explanation for it
is faithful to the source.

**8. Provenance, three answers. All three hold.** I had this wrong in a first
draft, by misidentifying the keystone paper from a reference list rather than from
the record, and the `cut -c` truncation disclosed above is how the error survived
a check. The corrected findings:
- GTEx v8 published as abstract-only with a 2020 Science DOI: **holds** — doc
  `18761881`, `10.1126/science.aaz1776`. The body is genuinely unavailable:
  `PMC7737656` is not held, so the records on the preprint's lines are right to
  stay there.
- TOPMed published as abstract-only with a 2026 Science DOI: **holds** — doc
  `186511701`, `10.1126/science.adx2989`.
- The keystone 2016 paper still abstract-only, and its method unstatable from this
  corpus: **holds.** The record is **VAR-005**, whose source is doc `59002764`,
  *RNA splicing is a primary link between genetic variation and disease*,
  Science 2016, `10.1126/science.aad9417`, `text_access: abstract_only`. Its
  `meta.json` names pmcid PMC5182069, which is **not** held; `lookup pmid 27126046`
  returns nothing, and a `grep --source abstracts` on its title phrase returns
  only the same abstract-only record. The 2,893 splicing QTLs occur in that
  abstract and nowhere else I could reach, so how they were called cannot be
  stated from this corpus. The record and the notes file are both right.

  **A separate and genuinely new finding sits next to this one.** The Blueprint
  immune-cell paper that VAR-200 and VAR-201 use as the replication set is a
  *different* 2016 paper, and it **is** held in full text, at `PMC5119954`, 382
  lines, reachable by `lookup pmid 27863251` from PMC7851174's reference 27. Its
  methods name the splicing-QTL caller and the isoform quantifier outright. No
  record in the file cites it, and its byline is what breaks VAR-200's
  independence sentence (section 3.1).

**9. "Independence: one lineage carries three load-bearing things ... Five other
sources share no authors with it or with each other." Holds as far as it goes,
and is incomplete.** The lineage the notes describe is real and is the one running
through VAR-005, the intron-excision method and Fair 2024: the keystone paper's
byline (from VAR-005's Crossref-resolved `authors`) shares three names with the
LeafCutter byline, and Fair 2024 shares one with LeafCutter. The five sources in
my block with no author overlap at all are Qi 2022, Kerimov 2021, Byun 2025,
Yang 2019 and Rotival 2019 — exactly five — so the sentence may be literally true
of those. What the sentence omits is a **second, GTEx-centred cluster** that no
record declares: GTEx v8 is joined by shared authors to Garrido-Martín 2021, to
TOPMed, to MAGE, to DeGorter and to the LeafCutter method, and MAGE and DeGorter
are joined to each other. Five of the eight overlaps in section 3.1 run through
GTEx v8. A paragraph treating the GTEx counts, the transcript-ratio comparison,
the TOPMed replication and the two ancestry cohorts as independent voices would be
wrong in the same way the notes warn about for the other lineage.

**10. "A ruling needed." Ruled in section 4(a): permissible, declaration missing
on VAR-012, do not fold.** Two further undeclared pairs exist that the notes file
does not mention, 4(b) and 4(c).

**11. "A readable in-corpus resource nobody has used." Holds, and here it is.**
`/papers/PMC7851174/supplements/` holds eight `.xlsx` files, each with an
`.md.lines` rendering, and they read. The one that matters is
`41467_2020_20578_MOESM9_ESM.xlsx.md.lines`, the rendering of Supplementary Data 7,
which is the file L18 cites for the GTEx-comparison detail. Its single table is
titled for shared sGenes, with 49 rows — one per tissue — and 7 columns including a
count of sGenes common to both pipelines. That is the per-tissue arithmetic behind
the word "moderate" in VAR-175 and VAR-176.

**12. From agent C's section, since it bears on this block: "No record in the
chapter 10 research file carries `preprint: true`, and ten are affected." Does
not hold, and is stale.** 91 records in the file now carry it, including all five
GTEx-v8, all nine TOPMed and all three DeGorter records in this block. What is
still open on those records is the DOI field, not the flag — section 2.

---

## 6. Qualifiers that live only in a note, and so are invisible to the writer

The digest does not show record notes. Each item below is a caveat I confirmed at
the line, which the claim sentence does not carry. None changes a verdict; all of
them change what a chapter sentence may say. Following SCHEMA's three kinds, each
is marked as a **missing fact** (promotable), a **rule for the prose** (never
promotable), or **this project's judgement** (the book's own voice or nothing).

- **VAR-198** — the claim says what the few trans-splicing QTLs "act through",
  while the note says the link to a splicing regulator is positional and
  correlative with no perturbation of either regulator. *Judgement, bordering on
  rule.* The claim's verb is stronger than the note allows.
- **VAR-206 and VAR-209** — neither claim names the cohort. Both rest on
  lymphoblastoid lines from tens of Yoruba individuals, which is stated only in
  VAR-211's claim and in these two records' notes. *Missing fact*, and it is
  already anchored in VAR-211, so the cross-reference is what needs to reach the
  writer.
- **VAR-219** — "inferred rather than demonstrated" and "the authors say so"
  appear only in the note; the claim says most of the link runs backwards.
  *Missing fact* for the model-comparison method, *rule* for what may be
  concluded from it.
- **VAR-214** — the power confound and the excluded population appear only in the
  note. *Missing fact* for the exclusion, *judgement* for the reading that the
  splicing figure may be power rather than ancestry.
- **VAR-200 and VAR-201** — that the reported replication rate for each GTEx
  tissue is an average over three cell types appears only in the notes, and it is
  what stops the highest figure being read as a single measurement. *Missing
  fact*, anchored at L87.
- **VAR-204** — that a two-of-three ratio is not a replication rate and must not
  be printed as a percentage appears only in the note. *Rule for the prose*; it
  cannot become a claim, and what the claim needs is the denominator inside the
  sentence, which it already has.
- **VAR-177** — that the event classes are not mutually exclusive, and that one
  splicing QTL is associated with several events, appears only in the note, while
  the claim prints two shares that a reader will add. *Missing fact*, stated at
  L26.
- **VAR-181** — that the allele-specific binding calls were consumed from the
  BEAPR analysis rather than generated here, so this enrichment and VAR-182 are
  not independent, appears only in the note. *Missing fact*, stated at L44.
- **VAR-202** — the four per-tissue splicing QTL counts behind the sharing
  estimate appear only in the note. *Missing fact*, stated at L38.
- **VAR-162** — the denominator of the two percentages appears only in the note,
  and the claim carries it over from the paper's expression sentence. *Missing
  fact* only if the source states it for splicing, which it does not; otherwise a
  *rule*, and section 3.2 is the finding.
- **VAR-186** — the analysed sample and individual counts appear only in the
  note. *Missing fact*, stated at L22 and L67.
- **VAR-194** — that the two trans counts use different gene-level FDR procedures
  appears only in the note, while the claim sets them side by side. *Missing
  fact*, stated at L111.
- **VAR-195** — that the trans scan's allele-frequency floor is five times the cis
  scans', so the two counts are not drawn from one tested space, appears only in
  the note. *Missing fact*, and the comparison it guards is VAR-194's.
- **VAR-173** — both source-internal discrepancies appear only in the note.
  *Missing fact* for each, and section 3.2 is the finding on the one the claim
  silently resolved.

---

## 7. Minor points on records graded `ok`

Each is a place where a writer could go slightly wrong and the record will not
stop them.

- **VAR-194**: "across 49 tissues" is not at L111. The figure is well established
  elsewhere in the same document — the introduction, the sample-selection methods
  and the description of the per-tissue trans-splicing QTL table — and in the
  published abstract at doc `18761881`, so it is true but outside the anchor.
  Everything else at L111 is exact, including the consortium's own reading that
  trans-splicing QTL mapping is hard rather than that the effects are absent.
- **VAR-186**: the 12,794 figure is from L24; the cited L67 carries only the
  ancestry restriction and the other exclusions.
- **VAR-166**: "six tissues and cell types" is from L61, not the cited L63, which
  carries the sample-size range and the gene-count range exactly.
- **VAR-213**: the cohort size and the number of populations are at L25, L28 and
  L31, not at the cited L50, which carries the per-population range, the
  exclusion and the meta-analysis figure.
- **VAR-182**: the two properties the claim attributes to the test are supported
  at L25 and L27, not at the cited L39, which carries the two event counts and
  the three filters.
- **VAR-211**: the source hedges the cohort's composition and the claim states it
  flatly. Nascent RNA is not among the assays listed at the cited L20, which names
  chromatin marks, briefly labelled RNA and steady-state RNA and then says those
  data cannot capture spliced messenger RNA before degradation.
- **VAR-190**: the source says the effect sizes were similar; the claim says they
  did not differ significantly, which asserts a test the line does not describe.
  The note's own reading — a per-pair non-rejection rate — is the careful one and
  is this project's, not the paper's.
- **VAR-198**: the two regulator-linked variants are the third and fourth broadest
  trans-splicing QTLs at that line; the two broadest are different variants
  discussed earlier and are not tied to a named splicing regulator there.
- **VAR-218**: the source attaches "the gene they regulate" to the larger,
  marginal-association figure, not to the 11 per cent, where it reports only an
  overlap at a linkage threshold.
- **VAR-202**: the tier string is defensible, but one side of the comparison — the
  lower pairwise sharing range — is another group's published figure that these
  authors cite rather than recompute. The note says so.
- **VAR-193**: the compendium quantifies its own European skew at L19, as a
  percentage of its 5,714 unique donors, which is a harder number than the
  qualitative limitation this record carries, and it is on a body line.
- **VAR-176**: see section 5 item 11 for where the arithmetic behind "moderate"
  actually is.

---

## 8. What I could not check

- The GTEx v8 and TOPMed published bodies. Both are abstract-only;
  `PMC7737656` is not held. Every figure in the fourteen affected records is a
  preprint figure, and `notes-ch10.md` is right that counts of this kind move in
  review.
- Garrido-Martín's Supplementary Notes 2 and 3, which carry the detail behind
  VAR-175. The record says they were not read and I did not read them either;
  VAR-175's claim rests on the introduction's summary at L18, which is what the
  record says it rests on. Supplementary Data 7 **is** readable (section 5, item
  11) and was not read by the research pass.
- How the chondrocyte abstract's condition-specific splicing-QTL figures relate to
  the body's filtered gene-level count. VAR-169's defect does not depend on the
  answer.
- Whether DeGorter 2023 has a published version. One route returned nothing,
  which the briefs say is not evidence of absence, so this is open.
- VAR-169's note asserts that the CRISPR deletion removed a specific numbered exon
  of a named gene. The gene and the CRISPR experiment are confirmed at L12; I did
  not verify the exon number, which is context in a note rather than part of the
  claim.
