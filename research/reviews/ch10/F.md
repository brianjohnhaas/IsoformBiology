# Reviewer F — claim records against their sources, `research/10-variants-qtl.yml`, VAR-341 to VAR-385

Block: 45 records, 11 full-text documents and 5 abstract-only records. Every cited
line was opened with `paperclip cat --full` on `papers/<id>/content.lines` (dumped
once per document and line-addressed from the dump, never from a plain `cat`
preview). Author lists were read from each document's own byline
(`L2`–`L3`), from its reference list, or, for the two bioRxiv preprints whose
bodies begin at the abstract, from `meta.json` — not from the records'
`source.authors` fields.

Verdicts use brief 2's words only, worst defect first, with any further defects
listed inside the block. Records whose only problem is a schema-rule breach
(undeclared shared line, a number in `topic:`) are marked `ok` here and appear in
**§3**. Where a `note:` is wrong but the `claim:` holds, the row is still marked,
because a wrong note reaches the writer and no gate sees it.

Where a document says something in words that matter, I name the word and the
line rather than reproducing the sentence.

---

## 1. Verdict table

| id | verdict |
|---|---|
| VAR-341 | qualifier lost |
| VAR-342 | ok |
| VAR-343 | scope too wide |
| VAR-344 | ok |
| VAR-345 | tier wrong |
| VAR-346 | qualifier lost |
| VAR-347 | number wrong |
| VAR-348 | qualifier lost |
| VAR-349 | number wrong |
| VAR-350 | ok |
| VAR-351 | ok |
| VAR-352 | ok |
| VAR-353 | ok |
| VAR-354 | ok |
| VAR-355 | ok |
| VAR-356 | qualifier lost |
| VAR-357 | qualifier lost |
| VAR-358 | ok |
| VAR-359 | ok |
| VAR-360 | scope too wide |
| VAR-361 | ok |
| VAR-362 | ok |
| VAR-363 | ok |
| VAR-364 | ok |
| VAR-365 | ok |
| VAR-366 | ok |
| VAR-367 | scope too wide |
| VAR-368 | ok |
| VAR-369 | ok |
| VAR-370 | qualifier lost |
| VAR-371 | ok |
| VAR-372 | ok |
| VAR-373 | ok |
| VAR-374 | ok |
| VAR-375 | ok |
| VAR-376 | qualifier lost |
| VAR-377 | qualifier lost |
| VAR-378 | ok |
| VAR-379 | ok |
| VAR-380 | qualifier lost |
| VAR-381 | cannot check |
| VAR-382 | ok |
| VAR-383 | ok |
| VAR-384 | ok |
| VAR-385 | ok |

**29 `ok`, 16 not.** Of the sixteen: **seven** turn on a sentence about the
evidence — who built the method whose performance is being reported, whether a
comparison's two arms share a platform, whether two results share a laboratory
(VAR-349, VAR-356, VAR-357, VAR-370, VAR-376, VAR-377, VAR-380). **Two** present a
third party's or a textbook result as the cited authors' own (VAR-345, VAR-348).
**Two** report a figure against the wrong experimental arm or without its unit
(VAR-347, VAR-349 — VAR-349 falls in both groups). **One** is mis-anchored
(VAR-381). The remaining five are widened scope or lost qualifiers (VAR-341,
VAR-343, VAR-346, VAR-360, VAR-367).

---

## 2. Detail blocks

### VAR-341  qualifier lost
```
claim says: "methods that sum or average isoform abundances into a gene total had
  power comparable to isoform-aware tests when only 10 per cent of the SNP-isoform
  effects within a gene were negatively correlated"
source says: at negpct = 0.1 the summing and averaging approaches have power
  comparable to "some" of the isoform-aware approaches. The claim drops that word
  and makes the comparison one against the whole class.
lines read: PMC10890775 L41, L46, L50
```
Also on this record: the generative model that produces the result, and the
`negpct` parameter that drives it, are the authors' own design, and L16 is where
these authors say they are themselves proposing the class of methods they go on to
rank. The note names `negpct` as their parameter but does not say they are
advocates of the conclusion.

### VAR-343  scope too wide
```
claim says: "so part of the extra yield of isoform-level scans is the larger
  phenotype space rather than new signal"
source says: the cited lines make the error-control point about one named procedure
  only — the min-p approach that calls a gene if any of its isoforms is
  significant — and offer no explanation in terms of phenotype space. Both the
  generalisation to isoform-level scans as a class and the phenotype-space
  mechanism are the record's reading. At L56, not cited here, the authors do put
  two of their highest counts down to inflated error, so the generalisation is not
  baseless; it is simply not theirs and not on these lines.
lines read: PMC10890775 L18, L49
```

### VAR-345  tier wrong
```
claim says: (note) "tier: statement of a statistical property with the authors'
  own derivation"
source says: nothing on the cited lines is derived here. Each property carries a
  prior citation — the arbitrary-reference problem to Egozcue et al. 2003, the
  non-isometry and the singular covariance to Pawlowsky-Glahn and Buccianti 2011,
  the consequence for multivariate testing to Rencher 2002, the transformations
  themselves to Aitchison. What these authors own in this area is their remedy,
  not the diagnosis.
lines read: bio_f6ef09f66e08 L23, L24
```
Second point: the claim says the clr's singular covariance matrices "cannot be fed
to standard multivariate tests". The source's verb at L24 is "hinders", not a flat
impossibility.

### VAR-346  qualifier lost
```
claim says: "zero or near-zero isoform proportions are the common case rather than
  the exception"
source says: L124's word is "frequently", twice, with no frequency attached. The
  claim converts that into a majority statement.
lines read: bio_f6ef09f66e08 L124, L125
```
The undefined-at-zero and unstable-near-zero properties are also attributed on
L124 to Egozcue et al. 2003, which the note does not say; it credits the authors
with the property and them only with the workaround. The 5 per cent floor and its
stated motivation are correctly theirs (L125).

### VAR-347  number wrong  (the heaviest of the three on this document)
```
claim says: "under a null built by permuting condition labels on the GEUVADIS
  E-GEUV-1 data, one widely used differential-transcript-usage test run with
  bootstrap replicates reached a true false discovery rate of 0.464"
source says: 0.464 is not from the null arm. The figure caption at L61 states that
  Panel A is the null arm (change value = 1) and Panel B, which holds the True FDR
  curves, is the moderate-effect arm (change value = 2) — and that RATsBoot is
  absent from Panel B because its True FDR is 0.464 at an eFDR of 0.05. L60's
  definition of True FDR requires genes that do truly show differential usage,
  which only exists in the change-value-2 arm (L55 sets half the genes to show it).
  The null arm's own results for these methods are type I error rates and false
  positive rates, not 0.464. So the claim reports a correct number against the
  wrong arm of the same simulation.
lines read: bio_f6ef09f66e08 L55, L58, L60, L61, L62
```
Three further problems on the same record:
- **The 0.464 rests on a small residue of calls.** L62 reports greatly reduced
  sensitivity for both RATs variants at an eFDR of 0.05 and puts it down to the
  method's default reproducibility filter being too aggressive, leaving only the
  most significant results; L61 adds that only single points can be plotted for
  RATs because of that internal filtering. The claim carries the figure with no
  denominator. *That the 0.464 itself is an artefact of the filter is my
  inference, not the authors' — they attribute the reduced sensitivity to the
  filter and state the 0.464 without explanation.*
- **`topic:` says "a measured ninefold error inflation".** Ninefold is 0.464 ÷ 0.05
  and the 0.05 eFDR threshold exists only in the figure caption at L61. The note
  correctly says the body lines omit the threshold, and then the topic field
  silently uses it. `topic:` is indexed by the number gate, so this is a citable
  derived number whose sole anchor is a caption.
- **"widely used"** is a claim about the field with no anchor anywhere in the
  document.
The note's independence disclosure — a benchmark of competing methods reported by
the authors of one of them — is correct and verified: CompDTU and CompDTUme are
Van Buren and Rashid's own (L55). The record's attribution of the
sequence-overlap worsening to the *second* test is also correct; see §4 for the
notes-ch10 entry that gets that backwards.

### VAR-348  qualifier lost
```
claim says: "between a quarter and a third of the exon-exon junctions actually seen
  in RNA-seq are absent from transcript databases"
source says: L16 gives 25–35 per cent with an inline citation to Ongen and
  Dermitzakis 2015 — someone else's measurement cited by these authors, which the
  claim folds into the mechanism as though it were theirs. The 60 per cent
  Ensembl-truncation figure beside it is theirs; it is supported by their own
  figure supplements but stated in body text, so that anchor is sound.
lines read: PMC6349408 L16
```
Second point: the source's mechanism is hedged and schematic throughout L16 —
"might", "can lead to", "might also appear", with the illustration pointing at
Figure 1B, which is a diagram and not a measured instance. The claim opens with a
"can" and then states the chain in the indicative.

### VAR-349  number wrong
```
claim says: "in up to 84 donors of induced-pluripotent-stem-cell derived
  macrophages across five conditions, between 1,500 and 3,500 associations were
  detected per condition"
source says: there are six conditions. L22 names three inflammatory stimuli and
  one metabolic stimulus and adds that both datasets included their own
  unstimulated controls, named naive and Ctrl; the Figure 2A legend at L26
  enumerates all six by abbreviation. The record's note lists five and drops the
  acLDL dataset's own control arm.
  Separately, L25 attributes the 1,500–3,500 range to condition *and quantification
  method* jointly. The spread is six conditions crossed with four methods; the
  claim attributes it to condition alone, which understates exactly the method
  dependence this record exists to document.
lines read: PMC6349408 L22, L25, L26
```
**The more important half of this row is an evidence sentence.** The "event-level
method" whose yield and 55 per cent promoter/3′-end share this record reports is
these authors' own tool: L19 and L23 are where they state that they developed
txrevise. No `note:` on VAR-349, VAR-352 or VAR-353 says so — VAR-350's does, by
calling its finding the practitioners' own statement about their own result. The 55
per cent is also partly a property of the taxonomy they built: L23 describes
extending truncated transcripts from the longest transcript and masking
non-terminal alternative exons out of promoter and 3′-end events, and concedes
that some splicing events near gene ends will therefore go undetected. The
promoter/3′-end-versus-internal-exon split is in part defined by the method, and
the record states it as a property of transcript usage.
Two errors in the note itself: "all quantified with Salmon on Ensembl transcripts"
is wrong — gene read counts came from featureCounts (L59) and intron-excision
ratios from Leafcutter on junction reads (L22); only full-length transcript usage
and txrevise events went through Salmon (L61). And the note says the lines read do
not name the Ensembl release: true of those lines, but the document names it
consistently as **Ensembl 87** at L59, L61, L63 and L80.

### VAR-356  qualifier lost
```
claim says: "the negative binomial model returning 27.5 per cent more such isoforms
  than a linear model on the same data while reproducing 78.9 per cent of the
  linear model's calls in the same direction"
source says: both figures are right at L27. What no field on this record says is
  that the winning model is the authors' own software. L27 maps the associations
  with jaxQTL, citing reference 37, and the reference list at L94 gives 37 as
  Zhang, Z. E., Kim, A., Suboc, N., Mancuso, N. and Gazal, S., "Efficient
  count-based models improve power and robustness for large-scale single-cell eQTL
  mapping". The lung preprint's own author list in
  papers/bio_8d0d37ad90b8/meta.json contains Zixuan Eleanor Zhang, Nicholas
  Mancuso and Steven Gazal — three of jaxQTL's five authors. So a 27.5 per cent
  method gain over the comparator it displaces (TensorQTL) is reported by people
  who wrote the winning method, and the 2,016/1,562 headline is that method's
  output.
lines read: bio_8d0d37ad90b8 L27, L78, L94 (reference 37);
  papers/bio_8d0d37ad90b8/meta.json authors
```
This bears on VAR-355 too, whose claim names the negative-binomial regression as
part of the design without the disclosure, and on notes-ch10's framing of VAR-356
as a count that "moved 27.5 per cent on a change of regression model" — true, but
it reads as a neutral sensitivity test rather than a developers' benchmark.

### VAR-357  qualifier lost
```
claim says: (note) the comparison is the cleanest of its kind in this file because
  the short-read gene-level data came from the same cDNA and the same cell
  barcodes, "so platform is held constant and only the phenotype differs"
source says: the first half is right and checkable — L62 states that the same set
  of cDNAs was used for the short-read libraries in the companion study, and L64
  that the barcode-matched short-read dataset uses the same cDNA samples. The
  second half is false. The isoform-level associations come from PacBio MAS-seq
  long reads on the Revio (L62); the gene-level associations come from the
  short-read companion dataset (L33). Platform and read length are precisely what
  differ; what is held constant is donors, cells, barcodes and cDNA. The
  read-length-against-phenotype confound that VAR-377 correctly names in the cattle
  study is therefore present here too, in milder form, and this record asserts the
  opposite.
lines read: bio_8d0d37ad90b8 L33, L58, L62, L64
```
Also undeclared: the gene-level eQTL set is this group's own companion paper. L58
calls it the companion short-read eQTL study, and the reference list at L94 gives
reference 29 as Luong, T., et al., "Single-cell lung eQTL dataset of Asian
never-smokers highlights the roles of alveolar cells in lung cancer etiology",
bioRxiv 2026 — and Thong Luong is the second author of this isoform paper. The
comparison's reference point is not an outside resource.
The claim's own numbers all check out at L33 (31.7 per cent; 250 of 466, 53.6 per
cent, at a posterior above 0.7; 46.4 per cent; 81.2 and 58.8 per cent, which do
describe the 250 colocalising eIsoforms and not the complement), and the note's
statement of the 466 denominator is right: L33 restricts to the overlapping genes
detected in the same cell types.

### VAR-360  scope too wide
```
claim says: "That cattle cohort is the only source found here that partitions the
  gene-level-invisible fraction by mechanism"
source says: nothing. This is the project's own statement about its own corpus
  search, sitting inside a sentence that carries a citation — SCHEMA.md's kind-3
  note smuggled into a claim, which no line of bio_af830efd6f52 can support or
  refute. The partition itself (606 of 4,751, 12.76 per cent; 63.7, 15.2, 14.4 and
  2.8 per cent) and the 12,330 at 71.79 per cent and 4,751 at 55.76 per cent are
  all exactly right.
lines read: bio_af830efd6f52 L12
```
Three further points:
- The four categories sum to 96.1 per cent. The shortfall is the **source's** —
  L12 offers no fifth category — but the record does not say so, and a chapter that
  treats the four as exhaustive will be out by 3.9 per cent.
- L12 attaches a qualifier to the opposing-effects category that the claim drops:
  within that 15.2 per cent, 47.92 per cent of the isoforms were low-expression, at
  an isoform ratio below 25 per cent. Since the chapter's opposite-direction
  argument leans on this category, that nearly half of its isoforms are minor is
  load-bearing.
- Note cross-reference error: it sends the reader to VAR-372 for the read-length
  confound. VAR-372 is the lung cell-type-specificity record; the cattle confound
  is VAR-377.

### VAR-367  scope too wide
```
claim says: (topic) "honest bound - fewer isoform-level than gene-level
  associations at matched power"; (claim) "Where a study reports both phenotypes on
  the same restricted sample, the isoform-level yield is the smaller one"
source says: L33's "equally powered" refers to comparing the three stimulation
  conditions with one another at a fixed 84 donors, not to comparing the two
  phenotypes. The record's own note says exactly this and forbids the reading, and
  then `topic:` asserts it — and `topic:` is the citable, gate-indexed field while
  the note is not. The units also differ: at L29 the isoform-level results are
  counted per isoform and the gene-level ones per gene, so the four numbers at L33
  are not on one scale, which the note says and the claim's "the isoform-level
  yield is the smaller one" ignores.
  All eight figures themselves, and the direction of each, are right at L33.
lines read: PMC6280757 L29, L33
```
The claim's opening clause also generalises from this one study.

### VAR-370  qualifier lost
```
claim says: (note) that total IRF7 abundance was similar between the two stimulated
  conditions while the dominant isoform differed, "which is the point: the gene
  total is uninformative here"
source says: the observation is right but it is a comparison between *conditions*,
  and the gloss turns it into a statement about the variant. The same line reports
  that rs1061502 — the variant in the claim — was the most significant association
  to overall IRF7 expression in both stimulated conditions, at p-values around
  10⁻⁴⁹ and 10⁻²⁵. At this locus the gene total is highly informative about
  genotype. A chapter that uses IRF7 as a case where gene-level analysis sees
  nothing would be wrong.
lines read: PMC6280757 L39
```
The four effect sizes (+5.3, +5.8, −3.4, −7.0 percentage points of usage) and the
SLE haplotype are right at L39. The note's independence disclosure also holds: L39
presents the trans result as replicating and extending the authors' own previous
findings, citing Lee et al. 2014. I did not map that citation to an individual —
it carries no initials on the line and the byline at L3 has two authors surnamed
Lee — so the dependence rests on the paper's own first-person claim of prior work,
which is enough.

### VAR-376  qualifier lost
```
claim says: "105 transcript-level associations, of which 76 had not been detected
  as expression associations in a larger published short-read dataset of 317 samples"
source says: the abstract supports all three numbers, and the note's confound
  analysis is good. What is missing is the dependence. The record's
  Crossref-resolved byline contains an author named Dermitzakis, and the Geuvadis
  paper on which VAR-383, VAR-384 and VAR-385 all rest has E. T. Dermitzakis as
  last author; the cohort is also drawn from the 1000 Genomes and Geuvadis panels.
  So this record's "what read length buys" result and the chapter's three Geuvadis
  records may well not be independent, and neither side says anything. The
  abstract does not name the 317-sample comparison dataset, so whether the
  comparison runs against the same group's own cohort cannot be settled from the
  corpus — which is itself the qualifier the note should carry.
lines read: 150793747 L1 (abstract-only); PMC3918453 L3 for the Geuvadis byline
```
Limit on my own check: this document is abstract-only and its `meta.json` carries
no author list, so the overlap rests on the record's Crossref byline, which gives
only the initial "E.", and matching that to "E. T. Dermitzakis" is a name match
and this project's reading, not something either document states.

### VAR-377  qualifier lost
```
claim says: (note) the one study in this file that holds platform constant while
  varying phenotype is the lung work of VAR-357, whose short- and long-read data
  came from the same cDNA and the same cell barcodes
source says: the sentence contradicts itself — short reads against long reads is a
  difference of platform. L62 and L64 of the lung preprint establish the shared
  cDNA and barcodes; L62 and L33 establish PacBio Revio long reads for the isoform
  phenotype against a short-read companion dataset for the gene phenotype. The lung
  study holds the samples constant, not the platform, so it is a milder instance of
  the confound this record exists to name, not its exception.
lines read: bio_af830efd6f52 L10; bio_8d0d37ad90b8 L33, L62, L64
```
The record's own content is otherwise sound and carefully handled: L10 does state
the short-read/long-read phenotype split in body text, and the note correctly marks
the confound inference as the record's reading rather than the authors'.

### VAR-380  qualifier lost
```
claim says: "comparing allelic ratios in the hybrids against the parents let the
  authors class each gene's divergence as cis, trans, both or neither"
source says: the scheme at L83 has five classes, not four — cis only, trans only,
  cis + trans where the two promote the same allele, cis × trans where they
  counteract, and conserved. The claim's "both" collapses the two classes that the
  paper's own result actually distinguishes, which matters because what predominates
  at L39 is specifically the same-direction class. The 6,907 phased genes (L7) and
  the predominance across embryo, endosperm and root (L39) are right.
  The undeclared dependence: the phasing tool is the authors' own — L7 states that
  they developed IsoPhase — so this is a demonstration of a design reported by the
  people who built the tool for it. The affiliation block at L4–L6 also includes
  Pacific Biosciences, the manufacturer of the sequencing platform whose capability
  the record cites. L3 is a flat byline with no affiliation markers, so the document
  does not say which authors that affiliation belongs to.
lines read: PMC7028979 L3, L4, L5, L6, L7, L39, L83
```
The note's own independence statement concerns the comparison with chapter 5
("different species and different laboratories") and it holds: Tilgner, Grubert,
Sharon and Snyder share no surname with Wang et al. It says nothing about the
in-house tool or the vendor affiliation.

### VAR-381  cannot check
```
claim says: "at a fixed significance threshold of five times ten to the minus eight
  rather than a false discovery rate; the 1.1 million associations are a count of
  variants and correspond to more than 3.5 million variant-isoform pairs"
source says: not at the cited lines. L32 gives the SNP count, the 25,642
  transcripts, the 10,150 multi-transcript genes and n = 2,622, and names the
  replication cohorts; it carries no association count and no p-value threshold.
  I verified every figure elsewhere in the document — L54 gives over 1.1 million
  common cis-irQTLs, more than 3.5 million variant-isoform pairs and the 5 × 10⁻⁸
  threshold, and the abstract at L23 repeats them — so the defect is the anchor
  alone, not the content. A reader following the cited lines cannot confirm the
  claim's own headline. Note that L23 is already the anchor of VAR-019 on this same
  document, so adding it here would create a shared anchor needing declaration on
  both; L54 is unused.
  The rest of the claim (STAR, GRCh38, GENCODE release 30, FPKM rescaled by TMM,
  the ratio over the summed TMM of the parent gene, the zero-expression
  missingness rule) is exactly right at L146 and L148.
lines read: PMC12660940 L23, L32, L54, L146, L148
```
Also in the note: it gives the replication samples as a further 1,094 Framingham
participants and 2,005 Women's Health Initiative participants. L32 names a third —
the Jackson Heart Study at n = 1,010, using RNA from peripheral blood mononuclear
cells — and L97 reports its replication rate as 32.4 per cent, substantially lower
than WHI's, which the authors put down to the PBMC-against-whole-blood difference.
A chapter sentence about how well this resource replicates will be materially wrong
if written from the note.

---

## 3. Schema-rule findings

**3.1 Undeclared shared `(doc_id, line)` anchors.** SCHEMA.md as amended requires
the declaration on **both** records. In every case below the quotes are
non-overlapping and the findings differ, so each pair is legitimate — only the
declaration is missing, and a reviewer meeting the undeclared side first cannot
tell a pair from a double count.

| document | records | shared line | declared? |
|---|---|---|---|
| PMC10890775 | VAR-343 (L18,L49) / VAR-344 (L18,L66) | L18 | neither |
| PMC6349408 | VAR-349 (L19,L22,L25) / VAR-350 (L25) | L25 | neither |
| PMC6349408 | VAR-349 (L19,L22,L25) / VAR-354 (L19,L31) | L19 | neither |
| bio_af830efd6f52 | VAR-359 (L1,L8,L10) / VAR-377 (L10) | L10 | VAR-377 only |
| PMC7338057 | VAR-382 (L19,L20,L25) / VAR-023 (L25) | L25 | VAR-382 only |

Two aggravating details. VAR-351's note states that VAR-349 and VAR-350 use
different lines — they share L25, and both of VAR-350's figures come from it. And
on the VAR-382/VAR-023 pair the quotes do not overlap (VAR-382 quotes L19, VAR-023
quotes L25) but the *finding* does: VAR-023's whole claim is the 602 nuclear
associations in 479 genes, and VAR-382's claim restates the 602. That is the one
pair in the block where the rule's second limb — that the two records state
different findings — is in doubt.

**3.2 A number in `topic:` resting on a caption.** VAR-347's topic asserts a
measured ninefold error inflation. Ninefold needs the 0.05 eFDR threshold, which
exists only in the Figure 2 caption at bio_f6ef09f66e08 L61. `topic:` is indexed by
the number gate, and the caption rule forbids a caption as the sole anchor for a
fact. See the VAR-347 block.

**3.3 Captions used elsewhere, correctly.** VAR-383's note reasons explicitly that
Table 1's rows at PMC3918453 L61–L64 are data rather than a caption and that the
3,773 quoted for audit sits in body text at L34. Both check out: L60 is the
caption, L61–L64 the data rows, and L34 states 3,773, 7,825 and 639 in prose.
VAR-372's NAPRT example and VAR-371's 60 splice-junction associations are likewise
stated in body text with the figure cited only as support. This is the right
handling and worth recording, given how inconsistent chapter 9 was here.

**3.4 `source.year` against years inside claims.** No claim sentence in the block
contains a year, so no record can disagree with its `source.year`. I checked
`pub_year` in `meta.json` against `source.year` for the five abstract-only records:
9860831 2021/2021, 1000140734 2026/2026, 186437854 2026/2026, 150793747 2024/2024,
72121605 2014/2014 — all agree. VAR-384's note calls its source the 2013
precedent, matching `source.year: 2013`; that is a note, not a claim, so the rule
does not bite.

**3.5 Five notes describe metadata that has since been resolved.** VAR-373,
VAR-374, VAR-375, VAR-376 and VAR-379 each say the author list and journal are
`RESOLVE_FROM_DOI` and the bibkey title-derived. All five now carry a full Crossref
author list and a real journal with `metadata_source: crossref`; only the
title-derived bibkeys remain, which also leaves those five inconsistent with the
author-derived bibkeys used elsewhere in the file. The direction of the error
matters: a reader of these notes would believe no byline exists for these works and
would skip exactly the independence check that turned up the Dermitzakis name match
on VAR-376.

**3.6 `preprint: true` and the byline that goes with it (VAR-364, VAR-365).** The
flag is right — the lines read are the medRxiv version and `doi` is the Science
one, the case SCHEMA.md names. But `source.authors` carries the Science
PsychENCODE consortium roster, while the byline actually read at
med_1c2d186d6c02 L2 is about forty names. Any independence statement built from
that field describes the journal version's roster, not the document the quote came
from. The overlap the notes assert survives either way: Arjun Bhattacharya and
Bogdan Pasaniuc are both in the preprint byline at L2 and both are authors of
Chang et al. (PMC11581093) behind VAR-020 and VAR-021.

---

## 4. Adjudication of `research/reviews/notes-ch10.md`, lines 440–531, item by item

| notes-ch10 claim | holds? |
|---|---|
| VAR-369 is 88.3 per cent against 50.1, and 47.9 against 22.1 when significance is required | **holds.** PMC10890775 L60 prints all four with their fractions: 1221/1383, 326/651, 663/1383, 144/651. |
| VAR-370 is the named case, one isoform up about 5 and another down 3 to 7 | **holds.** PMC6280757 L39. |
| VAR-372 adds opposite allelic direction in different cell types | **holds.** bio_8d0d37ad90b8 L28, one variant at NAPRT between alveolar macrophages and multiciliated cells. |
| VAR-342: the same 87 samples give 1,294 to 9,364 depending on the test, a sevenfold spread | **holds.** PMC10890775 L56–L57. |
| VAR-344: on a 494-sample tissue, 9,659 to 16,975 | **holds.** L66. |
| VAR-356: one map's own count moved 27.5 per cent on a change of regression model | **holds as arithmetic, misleading as evidence.** bio_8d0d37ad90b8 L27. The model that gained is the authors' own jaxQTL (§2, VAR-356), so this is a developers' benchmark and not a neutral sensitivity test. |
| VAR-343: about 20 per cent empirical false discovery for "any isoform significant" | **holds.** PMC10890775 L49. |
| VAR-347: true false discovery of 0.464 **under a permutation null**, **worsening with transcript sequence overlap** | **fails twice — this is the notes file wrong about the study it names.** (i) The 0.464 is from Panel B, the change-value-2 arm with a moderate induced effect, not from the null arm; L61 labels the panels and L60 defines True FDR in a way that requires truly-DTU genes. (ii) The sequence-overlap worsening at L60 belongs to DRIMSeq, whose inflation the same line calls slight, not to the method with the 0.464, which is reported across all genes with no overlap stratification. The record VAR-347 gets (ii) right and shares (i). The notes file also omits that the 0.464 sits on the residue of calls left by that method's own filter (L61, L62). |
| VAR-345: one transformation depends on an arbitrary reference, another gives a singular covariance | **holds** (L23, L24), though both are prior results the authors cite rather than derive (§2, VAR-345). |
| VAR-346: the third is undefined at zero and unstable near it, and zeros are the common case | **half holds.** Undefined and unstable: yes, L124, attributed there to Egozcue et al. "Zeros are the common case": the source's word is "frequently" and it gives no frequency. |
| VAR-363: single-isoform genes excluded from a ratio phenotype, so the annotation sets the denominator | **holds.** bio_af830efd6f52 L62 for the exclusion, L10 for the 43.5 to 47.3 per cent shift when the annotation grew. |
| VAR-383 and VAR-367 both report fewer associations at isoform level than at gene level on the same samples | **holds for VAR-383** (PMC3918453 Table 1: 639 transcript-ratio against 3,773 gene and 7,825 exon). **Over-stated for VAR-367**: those counts have different units, per isoform against per gene, and the paper's "equally powered" refers to conditions rather than phenotypes. "On the same samples" is right; "fewer" is not a like-for-like count. |
| VAR-348 says a variant linked to several transcript changes is **normally** an artefact of incomplete annotation, and most of the coupling **vanishes** when promoters, splicing and ends are quantified directly | **fails on both words.** L16 says such coupling *can* arise and a variant *might* appear associated; it asserts no frequency and calls nothing normal. And L44, the authors' own limitation, says that because the event-level method still relies on Salmon it remains subject to the same problem, which event-level analysis reduces only slightly. Slightly reduced, not vanished. The dispute with VAR-371 is real, but the notes file has mis-sized one side of it. |
| VAR-371 reports the same pattern at shared splice junctions and reads it as genuine reciprocity | **holds.** bio_8d0d37ad90b8 L35, and the reciprocal reading is explicitly offered there as a possible explanation. |
| "the two papers never meet" | **holds.** Neither cites the other: I grepped bio_8d0d37ad90b8's reference list at L94 for Alasoo, Gaffney and txrevise and found none, and Gaffney appears in PMC6349408's own reference list only. The author lists are disjoint. |
| VAR-349 and VAR-384: 55 per cent promoter/3′ end in one cell type; 15 per cent skipping against 48 and 43 per cent | **holds on the numbers** (PMC6349408 L19 and L25; PMC3918453 L35). "In one cell type" is loose — the 55 per cent is pooled across six conditions of iPSC-derived macrophages, and the taxonomy is the authors' own txrevise. |
| VAR-352 shows the three classes enriched in different features | **holds.** PMC6349408 L30: 2.76 at promoters, 3.60 at 3′ UTRs, 2.53 at splicing-factor sites for the junction and internal-exon classes, 1.17 there for the promoter and end classes. |
| VAR-377: read length and phenotype confounded in the cattle study, headline presented as what short-read mapping misses | **holds.** bio_af830efd6f52 L10 for the split, L1 for the framing. |
| "The one study that holds platform constant and varies phenotype is VAR-357 … and there 250 of 466 colocalise" | **250 of 466 holds** (bio_8d0d37ad90b8 L33). **"Holds platform constant" fails** — long-read isoforms against short-read genes (§2, VAR-357 and VAR-377). This is the sentence most likely to reach the chapter as a false claim about the evidence, precisely because the notes file offers it as the clean case. |
| VAR-374's 17.5 per cent does not resolve to a whole number of its 168 loci | **holds.** 0.175 × 168 = 29.4. |
| VAR-371's 64.5 per cent does not resolve to a whole number of its 60 associations | **holds.** 0.645 × 60 = 38.7; 38/60 is 63.3 per cent and 39/60 is 65.0 per cent. |
| "Do not back-compute either" | **holds**, and it is a kind-2 rule, so it cannot be promoted. Both records already name the inconsistency inside the claim, which is the right remedy. |
| "No record in the chapter 10 research file carries `preprint: true`, and ten are affected" | **stale.** Eighteen records in this block alone set it: VAR-345, 346, 347, 355, 356, 357, 358, 359, 360, 361, 362, 363, 364, 365, 371, 372, 376, 377. |
| VAR-364 shares two authors with the study behind VAR-020 and VAR-021 | **holds, and verified from the document rather than from the note.** med_1c2d186d6c02 L2 carries Arjun Bhattacharya and Bogdan Pasaniuc; both are authors of PMC11581093, the source of VAR-020 and VAR-021. |

---

## 5. Releases, versions and builds — which methods section governs

The task's chapter-9 lesson. Seven records in the block name a release. I read each
document's methods in order.

| record | release in the claim | section that states it | governs the cited result? |
|---|---|---|---|
| VAR-344 | none (GTEx v8 is a dataset, not an annotation) | — | **no release named anywhere** in PMC10890775. L65 describes preprocessing modelled on the GTEx v8 supplement without naming an annotation version. The note's "annotation release not stated" is right, and it is not stated elsewhere either. |
| VAR-355, VAR-357 | GENCODE v32 | bio_8d0d37ad90b8 L63 (read alignment reference), L66 (gffcompare validation), L67 (short-read alignment) | **yes, consistently.** The only other release in the document is GENCODE v26 at L14, and that is the GTEx study's release quoted inside a comparison, not this study's. The records do not confuse them. |
| VAR-358 | GTEx v8 lung, n = 515 | L31 | **yes**, and the note already lists ancestry, read length, cell type, annotation and phenotype as five differences at once. |
| VAR-359, VAR-363 | ARS-UCD2.0 | bio_af830efd6f52 L8, L10, L62, and the methods at L47–L52 and L84 | **yes.** It is the only build named in the document; no section uses another. |
| VAR-364 | GENCODE v33lift37 | med_1c2d186d6c02 §3.3 "Gene and isoform quantification", L247 | **yes — and this is the one that needed the check.** §3.1 "Alignment" at L242 names a *different* release, GENCODE v29lift37 with STAR against hg19. The resolution is that §3.3 at L247 quantifies with Salmon against v33lift37 and states that gene-level quantifications were compiled from that same Salmon output, and §3.4.1 at L251 realigns for splicing against v33lift37 as well. So all three phenotypes the record compares share one annotation and the record's attribution holds. The document does not say what else the §3.1 alignment's BAMs feed, beyond the sample-swap check described immediately after it at §3.2 (L244). Had §3.3 inherited §3.1's alignment, the record's three-way overlap would have spanned two releases. |
| VAR-381 | GENCODE release 30, GRCh38, STAR | PMC12660940 L146, which also states that normalisation was consistent across the FHS, JHS and WHI samples | **yes.** The only other GENCODE mention, at L87, is a list of variant-annotation databases with no version and does not govern quantification. |
| VAR-383 | GENCODE v12, FluxCapacitor, 67,603 transcripts | PMC3918453 L51 | **yes**, and L51 uses v12 for the variant reannotation too, so one release throughout. |
| VAR-382 | none, by design | PMC7338057 L19 | **correct to claim none.** L19 states the de novo peak calling and gives the authors' reason for not using an annotation. The note's reading of this is right. |

Not in the table because the record does not name it: PMC6349408 is **Ensembl 87**
at L59, L61, L63 and L80, one release across featureCounts, Salmon, txrevise
construction and the enrichment tracks. VAR-349's note says the release is not
stated; it is, consistently, and knowing that removes a caveat the note raises.

---

## 6. Evidence sentences — the consolidated picture

Collecting §2 and §4, because the pattern is what matters and no single record
carries it.

**Four records in the block report a method's performance as measured by that
method's own authors. One says so; three do not.**
- **Declared, correctly, and in the right words:** VAR-347, whose note calls it a
  benchmark of competing methods reported by the authors of one of them and names
  that as the record's independence problem. This is the model the other three
  should match.
- **txrevise** (PMC6349408 L19, L23 — the authors state they developed it).
  Carried by VAR-349 (30 per cent more associations, 55 per cent promoter and 3′
  end), VAR-352 (a three-way enrichment contrast that exists only inside
  txrevise's taxonomy) and VAR-353 (the >60 per cent agreement between txrevise and
  full-length). Declared only on VAR-350.
- **jaxQTL** (bio_8d0d37ad90b8 L27 with reference 37 at L94; three of its five
  authors are authors of the lung preprint). Carried by VAR-356 and implicitly by
  VAR-355. Declared nowhere.
- **IsoPhase** (PMC7028979 L7 — the authors state they developed it; the
  affiliation block at L5 includes the sequencing platform's manufacturer, though
  the byline does not say which authors it covers). Carried by VAR-380. Declared
  nowhere.

**A possible single-laboratory thread behind five records, declared nowhere.** The
Geuvadis paper's last author is E. T. Dermitzakis (PMC3918453), and VAR-383,
VAR-384 and VAR-385 all rest on that paper. VAR-376's Crossref byline carries an
author "Dermitzakis, E." and its cohort is drawn from the 1000 Genomes and
Geuvadis panels. And the 25–35 per cent unannotated-junction figure that VAR-348's
mechanism rests on is attributed at PMC6349408 L16 to Ongen and Dermitzakis 2015,
a citation string with no initials — though H. Ongen and E. T. Dermitzakis are both
in the Geuvadis author list. **These are surname-and-initial matches plus a
citation string, assembled by this project; no document states a relation.** They
are enough to require a check before the chapter calls any pair of these records
independent, and not enough to assert a shared laboratory. VAR-384's note does
assert "a different group" for its comparison with VAR-349, and that part holds:
Gaffney appears in PMC3918453 only in its reference list at L91.

**One independence claim in the block is verified and sound.** VAR-369's "no shared
authors with the B-cell long-read study": LaPierre and Pimentel (PMC10890775 L3)
against Nagura, Shimada, Kuribayashi, Ikemoto, Kiyose, Igarashi, Kaname, Unoki and
Fujimoto (PMC12060498). Disjoint. VAR-380's "different species and different
laboratories" against chapter 5's record also holds on surnames.

**One comparison set is a companion paper, undeclared.** The lung study's
gene-level eQTLs (VAR-357, VAR-372) come from the companion short-read eQTL study
at reference 29, which L94 gives as Luong, T., et al., bioRxiv 2026 — and Thong
Luong is the second author of the isoform paper itself (L58, L94).

**Three source-internal inconsistencies the records reproduce without comment.**
None is the record's error; each would become the chapter's.
- PMC6280757 gives 243 individuals at L15, while L23's own breakdown (84 in all
  three conditions, 127 in both stimulation conditions, 46 in one) sums to 257
  donors, and its per-condition figure of 250 for influenza exceeds 243. VAR-366
  states 243 and 552.
- bio_af830efd6f52 L8: 13,177 plus 81,536 is 94,713, and the paper prints 94,712.
  VAR-359 reproduces all three figures, so a chapter sentence that adds the two
  components will not match the total it also cites.
- bio_af830efd6f52 L31 describes the GWAS set as 39 metabolites and 105 complex
  traits yielding loci from 90 traits, while the methods at L70 describe GWAS for
  90 complex traits in Holstein cattle and itemise them as 23 production, 18
  health, 39 metabolite, four conformation, five reproductive and one longevity
  trait — which sums to 90 and includes the metabolites. VAR-362's phrase
  "ninety bovine complex traits" matches L70 exactly, which is why that record is
  marked `ok`; the inconsistency is between the paper's own two sections.

---

## 7. Smaller observations, by record

- **VAR-342, VAR-369** — "lymphoblastoid" is not in PMC10890775 anywhere (checked
  with the case spelled out, and for "LCL"). It is true of GEUVADIS and stated by
  other records in the file, but it is not in these lines.
- **VAR-342** — the authors' own wording at L56 hedges both high counts
  ("seemingly suggesting", "likely"); the claim's "the authors judging … to reflect
  inflated false discovery" is firmer, though properly attributed.
- **VAR-353** — the claim uses "transcript level" two ways in one sentence: the
  11–25 per cent figure holds across all three transcript-level methods including
  the junction-based one (L27 says it is independent of which method was used),
  while the ">60 per cent" agreement is txrevise against full-length only. No fact
  is wrong. Separately, L76 states a caveat on this record's own operational
  definition that the note omits — the authors' definition of replication ignores
  the direction of the variant's effect, with a worked example of an
  opposite-direction call still counted as a successful replication. For a record
  whose topic *is* the operational definition of invisible-at-gene-level, that
  belongs in the note.
- **VAR-352** — the note calls the fgwas enrichments natural-log values. L30 says
  only "log enrichment".
- **VAR-361** — L14 says "for the same gene" of the isoform/expression
  colocalisation; L17 does not say it of the ratio/splicing colocalisation. The
  claim applies the phrase to both.
- **VAR-362** — `ok`, but two things to pass on. The 90-trait description is the
  paper's own inconsistency between L31 and L70 (§6). And the note says the
  percentages are shares of heritability "after correcting for the number of
  QTLs": neither L31 nor the methods at L71 and L81 state that, so the note asserts
  a property of the figure that the document does not. The note's
  "MAF-matched random variants" is supported, at L65, L71 and L77.
- **VAR-368** — the synonymous enrichment is given for two of the three conditions
  and the missense for a different two (L30); the claim's "about twofold" for each
  does not say a condition is missing from each pair.
- **VAR-371** — "falling in the two terminal bases of an intron" renders L35's
  first-and-last-2bp, which is two bases at each end. L35's framing is also about
  *conserved* splice-junction sites; the claim drops "conserved".
- **VAR-372** — "which those authors put at 19.4 per cent of the gene-level pairs
  tested". L28 gives the percentage and the 4,372 count, no denominator and no
  "tested". The note correctly says the gene-level total cannot be stated, and then
  the claim describes it.
- **VAR-378** — the note says the authors call two of the three candidate SNPs
  candidates. At L45 one is called a candidate; the second is described as the
  known splice-site mutation and the third as a splice-site mutation creating a
  competing site. The note's larger point holds — L45 opens by presenting the whole
  thing as a model, and its verb for the assignment is "suggest".
- **VAR-379** — the abstract says the method is largely independent of the distance
  between exon and variant; the claim says its *power* was. The note already says
  no quantity is given.
- **VAR-383** — "out of 7,855 tested". 7,855 is the "Total" column of Table 1
  (L61, L64) and the caption at L60 does not say that column is the number tested.
  The reading is reasonable and consistent across the three phenotypes, but it is a
  reading. Also, "462 individuals of the 1000 Genomes Project": L29 says 462 had
  mRNA data, of whom 421 are in 1000 Genomes Phase 1 and the rest were imputed
  from SNP arrays.
- **VAR-373 to VAR-376, VAR-379** — all five abstract-only claims are faithful to
  `L1`, and both percentages the notes flag as non-resolving do behave that way.
  The bibkeys remain title-derived although the bylines are now resolved (§3.5).

---

## 8. What I could not check, and what I did not pursue

- **150793747 (VAR-376).** Abstract-only, and `meta.json` carries no author list,
  so the Dermitzakis overlap rests on the record's Crossref byline and on a
  surname-plus-initial match (§6).
- **The 317-sample comparison dataset in VAR-376.** Not named in the abstract. I
  did not try to identify it, and the record asserts nothing about it.
- **Individual-to-affiliation mapping.** No document in the block maps an author to
  an affiliation line. Where affiliation matters — Pacific Biosciences in
  PMC7028979 (VAR-380) — I report only that the block contains it.
- **Roster-level name matches in the Wen consortium author list (VAR-364,
  VAR-365), not pursued.** The record's `source.authors` is the Science version's
  roster, and it contains names that also appear on other sources in this block —
  Raj with Ye et al. 2018 (VAR-366 to VAR-370, VAR-378), Kellis and Tsai with the
  brain polyadenylation abstract (VAR-374), Shin with the lung preprint (VAR-355 to
  VAR-358, VAR-371, VAR-372). These are unverified roster-level surname matches
  against a field that does not describe the document actually read (§3.6). They
  are listed so they need not be rediscovered, not as findings.
- **Whether the cattle mapping tool OMIGA shares authors with the cattle paper.**
  References 36 and 96 give it as Teng, J. et al., and Teng is not in the cattle
  byline, though reference 9 is a FarmGTEx self-citation. Not pursued: VAR-359 to
  VAR-363 do not rest on OMIGA's performance against a comparator, so the
  referee-as-player risk is low.
- **Reference 29's own author list beyond its first author.** L94 gives it as
  "Luong, T., et al."; the lung preprint does not expand it.
- **Searching.** One `search` start used in total, and that one is now superseded —
  jaxQTL's authorship is anchored in the lung preprint's own reference list at L94.
  Everything else was `grep` and `cat` against local dumps, per the rate-limit
  instruction.
