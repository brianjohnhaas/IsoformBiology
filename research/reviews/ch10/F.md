# Reviewer F — claim records against sources, `research/10-variants-qtl.yml`, VAR-341 to VAR-385

Block: 45 records, 11 full-text documents and 5 abstract-only records. Every cited
line was opened with `paperclip cat --full` on `papers/<id>/content.lines` (dumped
once per document and line-addressed from the dump, never from a plain `cat`
preview). Author lists were read from each document's byline/affiliation block
(`L2`–`L8`) or, for the two bioRxiv preprints whose bodies start at the abstract,
from `meta.json`, not from the records' `source.authors` fields.

Verdicts use brief 2's words only, worst defect first. Records whose only problem
is a schema-rule breach (undeclared shared line, number in `topic:`) are marked
`ok` here and appear in **§3**; records where a `note:` is wrong but the `claim:`
holds are marked by the consequence for the writer, since the digest-hiding
problem means a wrong note reaches nobody who can catch it.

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
| VAR-347 | qualifier lost |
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
| VAR-362 | scope too wide |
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

33 `ok`, 12 not. The twelve split: 7 are sentences about the evidence (who did the
work, whether two results are independent, whether the comparison's referee was a
player), 1 is a count, 1 is a mis-anchor, 3 are lost qualifiers or widened scope.

---

## 2. Detail blocks

### VAR-341  qualifier lost
```
claim says: "methods that sum or average isoform abundances into a gene total had
  power comparable to isoform-aware tests when only 10 per cent of the SNP-isoform
  effects within a gene were negatively correlated"
source says: at negpct = 0.1 the summing and averaging approaches have power
  comparable to *some* of the isoform-aware approaches, not to the class. The
  authors' own ranking on the same figure puts several isoform-aware methods well
  above the sum/mean curves even at negpct = 0.1.
lines read: PMC10890775 L41, L46, L50 (and L47, L48 for the figure and the ranking)
```
Also on this record: the simulation's generative model, including the `negpct`
parameter that produces the result, is the authors' own design, and these authors
are the proposers of the "isoform-aware methods" framing they are measuring
(`L16`: "we propose and examine the performance of several approaches ... which we
collectively refer to as isoform-aware methods"). The note names `negpct` as their
parameter but does not say they are advocates of the conclusion.

### VAR-343  scope too wide
```
claim says: "so part of the extra yield of isoform-level scans is the larger
  phenotype space rather than new signal"
source says: the cited lines make this statement about one named procedure only —
  min-qtltools-iso, "counting a gene as an eGene if a SNP is significantly
  associated with any of the isoforms" — and give no explanation in terms of
  phenotype space. The generalisation to isoform-level scans as a class, and the
  phenotype-space mechanism, are the record's own reading. (Elsewhere, at L56, the
  authors do attribute two of their highest counts to inflated FDR, so the
  generalisation is not baseless — it is simply not on these lines and not theirs.)
lines read: PMC10890775 L18, L49
```

### VAR-345  tier wrong
```
claim says: (note) "tier: statement of a statistical property with the authors'
  own derivation"
source says: every property in the claim is a standard compositional-data result
  that these authors restate with a citation — the alr's dependence on an
  arbitrary reference to Egozcue et al. 2003, its non-isometry and the clr's
  singular covariance to Pawlowsky-Glahn and Buccianti 2011, and the consequence
  for multivariate testing to Rencher 2002. Nothing on the cited lines is derived
  here. The only thing the authors own in this area is their remedy.
lines read: bio_f6ef09f66e08 L23, L24
```
Second point on the same record: the claim says the clr's singular covariance
matrices "cannot be fed to standard multivariate tests"; the source's word is
"hinders the application of common multivariate testing approaches" (L24).

### VAR-346  qualifier lost
```
claim says: "zero or near-zero isoform proportions are the common case rather than
  the exception"
source says: "Proportions being zero or close to zero arises frequently in DTU
  analysis, as TPM values for a particular transcript isoform in a specific sample
  are frequently zero or close to zero." The source says frequently and gives no
  frequency; the claim converts that into a majority statement.
lines read: bio_f6ef09f66e08 L124, L125
```
The undefined-at-zero and instability-near-zero properties are also attributed on
the line to Egozcue et al. 2003, which the note does not say (it credits the
authors with the property and them only with the workaround). The 5 per cent floor
and its motivation are correctly the authors' own (L125).

### VAR-347  qualifier lost  (the heaviest of the three on this document)
```
claim says: "one widely used differential-transcript-usage test run with bootstrap
  replicates reached a true false discovery rate of 0.464"
source says: the 0.464 is RATsBoot's True FDR, and on the two lines around it the
  authors state that RATs' default filtering "filters out almost all genes,
  resulting in p-values for these genes being set to 1", that for RATs "only single
  points are able to be shown due to internal filtering procedures", and that this
  behaviour follows Love, Soneson and Patro's finding that the default procedure is
  "overly aggressive". So 0.464 is the false-discovery proportion among a very
  small residue of calls that survived the method's own filter, and the authors
  attribute it to that filter rather than to the ratio phenotype. The claim carries
  the figure with no denominator and no filter caveat.
lines read: bio_f6ef09f66e08 L58, L59, L60, L61, L62
```
Two further problems on the same record:
- The `topic:` field reads "a measured **ninefold** error inflation". Ninefold is
  0.464 ÷ 0.05, and the 0.05 eFDR threshold exists **only** in the figure caption
  at `L61` ("RATsBoot does not appear in Panel B because the True FDR observed is
  0.464 at an eFDR value of 0.05"). The note correctly says the body lines omit the
  threshold, then the topic field silently uses it. `topic:` is indexed by the
  number gate, so this is a citable derived number resting on a caption.
- "widely used" is an evidence claim about the field with no anchor anywhere in the
  document.
The note's own independence disclosure ("benchmark of competing methods reported by
the authors of one of them") is correct and verified: CompDTU and CompDTUme are
Van Buren and Rashid's methods (L55: "our proposed methods").
The record's attribution of the sequence-overlap worsening to the *second* test is
correct — it is DRIMSeq's, not RATsBoot's (L60). See §4 for the notes-ch10 entry
that gets this backwards.

### VAR-348  qualifier lost
```
claim says: "between a quarter and a third of the exon-exon junctions actually seen
  in RNA-seq are absent from transcript databases"
source says: "25–35% of the exon-exon junctions observed in RNA-seq data are not
  present in transcript databases (Ongen and Dermitzakis, 2015)" — this is someone
  else's measurement cited by these authors, and the claim presents it inside the
  mechanism as if it were theirs. The 60 per cent Ensembl-truncation figure beside
  it *is* theirs (supported by their own figure supplements but stated in body
  text, so the anchor is sound).
lines read: PMC6349408 L16
```
Second point: the source's mechanism is hedged and schematic — reads "**might** be
erroneously assigned", "This **can** lead to", "a genetic variant regulating
promoter usage **might also appear** to be associated with the inclusion of an
internal exon (Figure 1B)". The claim's opening keeps a "can", then states the
chain in the indicative ("reads from an unannotated transcript **are** reassigned
... **comes out** associated"). Figure 1B is a schematic, not a measured instance.

### VAR-349  number wrong
```
claim says: "in up to 84 donors of induced-pluripotent-stem-cell derived
  macrophages across five conditions, between 1,500 and 3,500 associations were
  detected per condition"
source says: there are six conditions, not five. L22 names three inflammatory
  stimuli plus one metabolic stimulus and states that "Both datasets included
  independent unstimulated control samples (denoted as 'naive' and 'Ctrl')"; the
  Figure 2A legend at L26 enumerates them — "N, naive; I, IFNɣ; S, Salmonella;
  I + S, IFNɣ+Salmonella; Ctrl; AcLDL". The record's note lists the same five and
  drops the acLDL dataset's own Ctrl arm.
  Separately, L25's range is "Depending on the experimental condition **and
  quantification method**, we detected between 1500 and 3500 QTLs at a 10% FDR".
  The spread is across six conditions crossed with four methods; the claim
  attributes it to condition alone, which understates exactly the method dependence
  this record exists to document.
lines read: PMC6349408 L22, L25, L26
```
Evidence sentence, and the more important half of this row: **txrevise, the
"event-level method" whose yield and 55 per cent promoter/3′-end share this record
reports, is these authors' own tool.** L19: "we also developed a complementary
approach (txrevise)"; L23 describes building it. No `note:` on VAR-349, VAR-352 or
VAR-353 says so (VAR-350's does, by calling its finding "practitioners' own
statement of a limitation in their own result"). The 55 per cent is also a property
of the event taxonomy they built: L23 states that txrevise extends truncated
transcripts from the longest transcript and "masks alternative exons in promoter
and 3ʹ end events that are not the first or last exons", conceding that "some
splicing events near the promoters and 3ʹ ends of the genes may remain undetected"
— i.e. the promoter/3′-end-versus-internal-exon split is partly defined by the
method, and the record states it as a property of transcript usage.
Also in the note: "all quantified with Salmon on Ensembl transcripts" is wrong.
Gene read counts came from featureCounts (L59) and intron-excision ratios from
Leafcutter on junction reads (L22); only full-length transcript usage and txrevise
events went through Salmon (L61). And the note says the lines read do not name the
Ensembl release — true of those lines, but the document names it unambiguously and
consistently as **Ensembl 87** at L59, L61, L63 and L80.

### VAR-356  qualifier lost
```
claim says: "the negative binomial model returning 27.5 per cent more such isoforms
  than a linear model on the same data while reproducing 78.9 per cent of the
  linear model's calls in the same direction"
source says: both figures are right (L27). What no field on this record says is
  that the winning model is the authors' own software. L27 maps isoQTLs "using
  jaxQTL37, which was shown to be powerful for sparse datasets and well calibrated
  on permuted data", and jaxQTL is Zhang, Kim, Suboc, Mancuso and Gazal
  (med_78b4792b74f4, "Efficient count-based models improve power and robustness for
  large-scale single-cell eQTL mapping"). The lung preprint's own author list in
  papers/bio_8d0d37ad90b8/meta.json contains "Zixuan Eleanor Zhang", "Steven Gazal"
  and "Nicholas Mancuso" — jaxQTL's first and two senior authors. So a 27.5 per
  cent method gain is reported by the method's own authors against the comparator
  (TensorQTL) they are displacing, and the whole 2,016/1,562 headline is the output
  of their own tool.
lines read: bio_8d0d37ad90b8 L27, L78; papers/bio_8d0d37ad90b8/meta.json authors;
  med_78b4792b74f4 search result byline
```
This also bears on VAR-355, whose claim names the negative-binomial regression as
part of the design without that disclosure, and on notes-ch10's framing of VAR-356
as "one map's own count moved 27.5 per cent on a change of regression model" —
which is true but reads as a neutral sensitivity test rather than a developer
benchmark.

### VAR-357  qualifier lost
```
claim says: (note) "The comparison is the cleanest of its kind in this file because
  the short-read gene-level data came from the same cDNA and the same cell
  barcodes, so platform is held constant and only the phenotype differs."
source says: the first half is right and checkable — L62, "The same set of cDNAs
  was used for short-read sequencing libraries in the companion study 29", and L64,
  "our barcode-matched short-read dataset that uses the same cDNA samples". The
  second half is false. The isoform-level associations come from PacBio MAS-seq
  long reads on the Revio (L62); the gene-level associations come from the
  short-read companion dataset (L33, ref 29). Platform and read length are exactly
  what differ. What is held constant is the donors, cells, barcodes and cDNA.
  So the read-length-versus-phenotype confound that VAR-377 correctly flags in the
  cattle study is present here too, in weaker form, and this record says the
  opposite.
lines read: bio_8d0d37ad90b8 L33, L62, L64
```
Also undeclared: the gene-level eQTL set is a **companion study** by this group
(L58, "this study and the companion short-read eQTL study 29"), not an independent
reference point. The claim's numbers themselves all check out at L33 (31.7 per
cent; 250/466 = 53.6 per cent at PPH4 > 0.7; 46.4 per cent; 81.2 and 58.8 per cent,
which do describe the 250 colocalising eIsoforms, not the complement), and the
note's statement of the 466 denominator is right: L33 restricts to the overlap
subset detected in the same cell types.

### VAR-360  scope too wide
```
claim says: "That cattle cohort is the only source found here that partitions the
  gene-level-invisible fraction by mechanism"
source says: nothing. This is the project's own statement about its own corpus
  search, sitting inside a sentence that carries a citation — SCHEMA.md's kind-3
  note smuggled into a claim. No line of bio_af830efd6f52 can support or refute it.
  The partition itself (606 of 4,751, 12.76 per cent; 63.7 / 15.2 / 14.4 / 2.8 per
  cent) is verbatim correct at L12, as are 12,330 (71.79 per cent) and 4,751
  (55.76 per cent).
lines read: bio_af830efd6f52 L12
```
Two further points:
- The four categories sum to 96.1 per cent. That shortfall is the **source's**, not
  the record's — L12 lists no fifth category — but the record does not say so, and
  a chapter that treats the four as exhaustive will be wrong by 3.9 per cent.
- L12 attaches a qualifier to the opposing-effects category that the claim drops:
  "15.2% reflected opposing effects across different isoforms, **with 47.92% of
  isoform were low expression (isoform ratio < 25%)**". Since the chapter's
  opposite-direction argument leans on this category, that nearly half of its
  isoforms are minor is load-bearing.
- Note cross-reference error: "which is the confound recorded in VAR-372". VAR-372
  is the lung cell-type-specificity record. The cattle read-length confound is
  VAR-377.

### VAR-362  scope too wide
```
claim says: "measured against ninety bovine complex traits"
source says: "we analyzed GWAS summary statistics from 39 metabolites and 105
  complex traits, yielding 1,114 independent loci from 90 traits". 144 GWAS were
  analysed; 90 is the number of traits that yielded any independent locus, and it
  mixes metabolites with complex traits. "Ninety bovine complex traits" is neither
  the analysed set nor a set of complex traits.
lines read: bio_af830efd6f52 L31
```
The four heritability shares (12.8, 12.3, 11.5, 11.0 per cent), the three
per-variant leaders and the authors' word "lower" rather than "lowest" all check
out at L31. But the note inverts which quantity is QTL-count-corrected: it says
"the percentages quoted are shares of heritability explained by each annotation
after correcting for the number of QTLs". L31 presents the percentages as the plain
proportion of h² explained, and it is the per-variant figures (2.07/2.05/1.49 ×
10⁻⁵) that are the per-variant quantities. A writer following the note would
describe the percentages as adjusted when they are not.

### VAR-367  scope too wide
```
claim says: (topic) "honest bound - fewer isoform-level than gene-level
  associations at matched power"; (claim) "Where a study reports both phenotypes on
  the same restricted sample, the isoform-level yield is the smaller one"
source says: L33's "equally powered comparisons" refers to comparing the three
  stimulation conditions with one another at a fixed 84 donors — not to comparing
  the two phenotypes. The record's own note says exactly this and forbids the
  reading ("this record must not be presented as a matched-power test of isoform
  against gene mapping"), and then the `topic:` field asserts it. `topic:` is a
  citable, gate-indexed field; the note is not. The units also differ — L29 counts
  isoQTLs per isoform (2,763 isoforms / 1,425 genes) and eQTLs per gene (6,694
  genes) — so the four numbers at L33 are not on one scale, which the note says and
  the claim's "the isoform-level yield is the smaller one" ignores.
  The eight figures themselves (1,715 / 1,755 / 2,108 and 717 / 644 / 692, and the
  direction of each) are verbatim correct at L33.
lines read: PMC6280757 L29, L33
```
"Where a study reports both phenotypes..." also generalises from this one study.

### VAR-370  qualifier lost
```
claim says: (note) "The same line reports that total IRF7 abundance was similar
  between the two stimulated conditions while the dominant isoform differed between
  them, which is the point: the gene total is uninformative here."
source says: the first clause is right, but it is a *condition* contrast, and the
  gloss turns it into a statement about the variant. The same line reports that the
  very variant in the claim is one of the strongest gene-level signals at the locus:
  rs1061502 "was the most significant association to overall IRF7 expression in
  IFNB1-stimulated (P < 2.87 × 10−49) and flu-infected cells (P < 2.21 × 10−25)".
  At this locus the gene total is highly informative about genotype. If the chapter
  uses IRF7 as a case where gene-level analysis sees nothing, it will be wrong.
lines read: PMC6280757 L39
```
The four effect sizes (+5.3, +5.8, −3.4, −7.0 percentage points of usage) and the
SLE haplotype are correct at L39, as is the note's independence disclosure — L39's
"These results replicate and expand our previous findings ... (Lee et al. 2014)",
and Mark N. Lee is the ninth author of this paper (L3), so the trans result is
genuinely the same group's.

### VAR-376  qualifier lost
```
claim says: "105 transcript-level associations, of which 76 had not been detected
  as expression associations in a larger published short-read dataset of 317 samples"
source says: the abstract supports all three numbers (L1) and the note's confound
  analysis is good. What is missing is the dependence. The record's own
  Crossref-resolved byline includes "Dermitzakis, E.", and E. T. Dermitzakis is the
  last author of the Geuvadis paper that VAR-383, VAR-384 and VAR-385 all rest on,
  and the senior author (with H. Ongen) of the 25–35 per cent junction figure that
  VAR-348's mechanism is built from. The cohort is also drawn from
  "1000 Genomes/Geuvadis". So this record's "what read length buys" result and the
  chapter's three Geuvadis records are not independent, and neither side says so.
  The abstract does not name the 317-sample comparison dataset, so whether the
  comparison is against this group's own cohort cannot be settled from the corpus —
  which is itself the qualifier the note should carry.
lines read: 150793747 L1 (abstract-only); PMC3918453 L3 and source.authors for the
  Geuvadis byline; PMC6349408 L16 for the Ongen and Dermitzakis attribution
```
Stated as a limit on my own check: this document is abstract-only and its
`meta.json` carries no author list, so the Dermitzakis overlap rests on the
record's Crossref byline, not on anything in the corpus.

### VAR-377  qualifier lost
```
claim says: (note) "The one study in this file that does hold platform constant
  while varying phenotype is the lung work of VAR-357, whose short- and long-read
  data came from the same cDNA and the same cell barcodes."
source says: the sentence contradicts itself — "short- and long-read data" is a
  difference of platform. bio_8d0d37ad90b8 L62 and L64 establish shared cDNA and
  shared barcodes; L62 and L33 establish PacBio Revio long reads for the isoform
  phenotype against the companion short-read dataset for the gene phenotype. The
  lung study holds the *samples* constant, not the platform, so it is a weaker
  version of the same confound this record exists to name, not its exception.
lines read: bio_af830efd6f52 L10; bio_8d0d37ad90b8 L33, L62, L64
```
The record's own content is otherwise sound and well handled: L10 does state the
srRNA-seq/lrRNA-seq split in body text (17,176 gene expression and 86,780 splicing
events from srRNA-seq; nine isoform-level features from lrRNA-seq), and the note
correctly marks the confound inference as the record's own reading rather than the
authors'.

### VAR-380  qualifier lost
```
claim says: "full-length single-molecule cDNA sequencing of two maize inbred lines
  and their reciprocal crosses phased 6,907 genes in the hybrids, and comparing
  allelic ratios in the hybrids against the parents let the authors class each
  gene's divergence as cis, trans, both or neither"
source says: 6,907 is right (L7) and cis + trans predominating across embryo,
  endosperm and root is right (L39). But the scheme at L83 has five classes, not
  four — "cis only", "trans only", "cis + trans" (same allele), "cis × trans"
  (counteracting) and "conserved" — and the claim's "both" collapses the two that
  the paper's result actually distinguishes.
  The undeclared dependence: the phasing tool is the authors' own (L7, "we developed
  IsoPhase"), and three of the eleven authors — Elizabeth Tseng, Primo Baybayan and
  Kevin Eng — are at "Pacific Biosciences, 1380 Willow Road, Menlo Park" (L3, L5),
  the manufacturer of the platform whose capability this record cites as a
  demonstration of design. The note's independence statement is about the comparison
  with chapter 5 ("different species and different laboratories" — which holds:
  Tilgner/Grubert/Sharon/Snyder share no author with Wang et al.) and says nothing
  about the vendor co-authorship or the in-house tool.
lines read: PMC7028979 L3, L5, L7, L39, L83
```

### VAR-381  cannot check
```
claim says: "at a fixed significance threshold of five times ten to the minus eight
  rather than a false discovery rate; the 1.1 million associations are a count of
  variants and correspond to more than 3.5 million variant-isoform pairs"
source says: not at the cited lines. L32 gives 12,887,093 SNPs, 25,642 transcripts,
  10,150 multi-transcript genes and n = 2,622, and names the replication cohorts.
  It carries no association count and no p-value threshold. The figures are in the
  document — L54, "We identified over 1.1 million common cis-irQTLs (minor allele
  frequency ≥ 0.01) associated with 10,883 isoform transcripts, representing more
  than 3.5 million significant cis-irQTL-isoform pairs (P < 5 × 10−8) across 4971
  genes", and the abstract at L23 — but neither line is cited, so a reader following
  the anchor cannot verify the claim's own headline. The rest of the claim (STAR,
  GRCh38, GENCODE release 30, FPKM→TMM, ratio over the summed TMM of the parent
  gene, the zero-expression missingness rule) is exactly right at L146 and L148.
lines read: PMC12660940 L23, L32, L54, L146, L148
```
Also in the note: "The replication samples are a further 1,094 Framingham
participants and 2,005 Women's Health Initiative participants." L32 names a third —
"the JHS[22] (n = 1010), using WGS and RNA-seq from peripheral blood mononuclear
cells" — and L97 reports that its replication rate was 32.4 per cent, "substantially
lower than in WHI", which the authors attribute to the PBMC-versus-whole-blood
difference. A chapter sentence about how well this resource replicates will be
materially wrong if it works from the note.

---

## 3. Schema-rule findings

**3.1 Undeclared shared `(doc_id, line)` anchors.** SCHEMA.md (amended
2026-12-04) requires the declaration on **both** records. In every case below the
quotes are non-overlapping and the findings genuinely differ, so each pair is
legitimate — only the declaration is missing, and a reviewer meeting the
undeclared side first cannot tell a pair from a double count.

| document | records | shared line | declared? |
|---|---|---|---|
| PMC10890775 | VAR-343 (L18,L49) / VAR-344 (L18,L66) | L18 | neither |
| PMC6349408 | VAR-349 (L19,L22,L25) / VAR-350 (L25) | L25 | neither |
| PMC6349408 | VAR-349 (L19,L22,L25) / VAR-354 (L19,L31) | L19 | neither |
| bio_af830efd6f52 | VAR-359 (L1,L8,L10) / VAR-377 (L10) | L10 | VAR-377 only |
| PMC7338057 | VAR-382 (L19,L20,L25) / VAR-023 (L25) | L25 | VAR-382 only |

Two aggravating details. VAR-351's note states "VAR-349 and VAR-350 use different
lines" — they share L25, and both the ~30 per cent and the ~24 per cent figures in
VAR-350 come from it. And on the VAR-382/VAR-023 pair the quotes do not overlap
(VAR-382 quotes L19, VAR-023 quotes L25) but the *finding* does: VAR-023's whole
claim is the 602 nuclear apaQTLs in 479 genes, and VAR-382's claim restates "the
nuclear fraction gave 602 associations". That is the one pair in the block where
the second limb of the rule — "state different findings" — is in doubt.

**3.2 A number in `topic:` resting on a caption.** VAR-347's topic says "a measured
ninefold error inflation". Ninefold requires the 0.05 eFDR threshold, which exists
only in the Figure 2 caption at bio_f6ef09f66e08 L61. `topic:` is indexed by the
number gate; the caption rule says a caption may not be the sole anchor for a fact.
See the VAR-347 block.

**3.3 Captions used elsewhere, correctly.** VAR-383's note explicitly reasons that
Table 1's rows at PMC3918453 L61–L64 "are data rather than a caption" and that the
3,773 quoted for audit is in body text at L34. I confirmed both: L60 is the table
caption, L61–L64 are the data rows, and L34 states 3,773, 7,825 and 639 in prose.
VAR-372's NAPRT example and VAR-371's 60 sjs-isoQTLs are likewise stated in body
text with the figure cited only as support. This is the right handling and worth
recording as such, since chapter 9 was inconsistent here.

**3.4 `source.year` against years inside claims.** No claim sentence in the block
contains a year, so no record can disagree with its `source.year`. I checked
`pub_year` in `meta.json` against `source.year` for the five abstract-only records:
9860831 2021/2021, 1000140734 2026/2026, 186437854 2026/2026, 150793747 2024/2024,
72121605 2014/2014 — all agree. VAR-384's note calls its source "the 2013
precedent", matching `source.year: 2013`; that is a note, not a claim, so the rule
does not bite.

**3.5 Five notes describe metadata that has since been resolved.** VAR-373,
VAR-374, VAR-375, VAR-376 and VAR-379 each say the author list and journal are
"RESOLVE_FROM_DOI and the bibkey is title-derived". All five records now carry a
full Crossref author list and a real journal with `metadata_source: crossref`; only
the title-derived bibkeys remain. The notes are stale, and the direction of the
error matters: a writer or reviewer reading them would believe no byline exists for
these five works and would skip exactly the independence check that caught the
Dermitzakis overlap on VAR-376.

**3.6 `preprint: true` on VAR-364/VAR-365 and the byline that goes with it.** The
flag is right — the lines read are the medRxiv version and `doi` is the Science
one, which is the case SCHEMA.md names. But `source.authors` is the Science
PsychENCODE consortium roster (several hundred names), while the preprint byline
actually read at med_1c2d186d6c02 L2 is about forty names. Any independence
statement built from that field is a statement about the journal version's roster,
not about the document the quote came from. The specific overlap the notes assert
survives either way: "Arjun Bhattacharya" and "Bogdan Pasaniuc" are both in the
preprint byline at L2, and both are authors of Chang et al. (PMC11581093) behind
VAR-020/VAR-021.

---

## 4. Adjudication of `research/reviews/notes-ch10.md`, lines 440–531, item by item

| notes-ch10 claim | holds? |
|---|---|
| VAR-369 is 88.3 per cent against 50.1, and 47.9 against 22.1 when significance is required | **holds.** PMC10890775 L60 prints all four: 88.3% (1221/1383), 50.1% (326/651), 47.9% (663/1383), 22.1% (144/651). |
| VAR-370 is the named case, one isoform up about 5 and another down 3 to 7 | **holds.** PMC6280757 L39: +5.3/+5.8 and −3.4/−7.0 percentage points of usage. |
| VAR-372 adds opposite allelic direction in different cell types | **holds.** bio_8d0d37ad90b8 L28, rs896962 at NAPRT-204, alveolar macrophages against multiciliated cells. |
| VAR-342: the same 87 samples give 1,294 to 9,364 depending on the test, a sevenfold spread | **holds.** PMC10890775 L56–L57. |
| VAR-344: on a 494-sample tissue, 9,659 to 16,975 | **holds.** L66. |
| VAR-356: one map's own count moved 27.5 per cent on a change of regression model | **holds as arithmetic, misleading as evidence.** bio_8d0d37ad90b8 L27. But the model that gained is the authors' own jaxQTL (§2, VAR-356), so this is a developer benchmark, not a neutral sensitivity test. |
| VAR-343: about 20 per cent empirical false discovery for "any isoform significant" | **holds.** PMC10890775 L49. |
| VAR-347: true false discovery of 0.464 under a permutation null, **worsening with transcript sequence overlap** | **does not hold — this is the notes file wrong about the study it names.** bio_f6ef09f66e08 L60 attaches the sequence-overlap worsening to **DRIMSeq**, whose inflation it calls "slightly inflated", and reports 0.464 for **RATsBoot** "across all genes" with no overlap stratification. The record VAR-347 gets this right and the notes file conflates the two tests. The notes file also omits that the 0.464 sits on a residue of calls left by RATs' own filter. |
| VAR-345: one transformation depends on an arbitrary reference, another gives a singular covariance | **holds** (L23, L24), though both are prior results the authors cite, not their own (§2, VAR-345). |
| VAR-346: the third is undefined at zero and unstable near it, and zeros are the common case | **half holds.** Undefined and unstable: yes, L124, attributed to Egozcue et al. "Zeros are the common case": the source says "arises frequently" and gives no frequency. |
| VAR-363: single-isoform genes excluded from a ratio phenotype, so the annotation sets the denominator | **holds.** bio_af830efd6f52 L62 for the exclusion, L10 for the 43.5→47.3 per cent shift when the annotation grew. |
| VAR-383 and VAR-367 both report fewer associations at isoform level than at gene level on the same samples | **holds for VAR-383** (PMC3918453 Table 1: 639 transcript-ratio against 3,773 gene and 7,825 exon). **Over-stated for VAR-367**: the comparison there is between counts with different units (per isoform against per gene) and the paper's "equally powered" refers to conditions, not phenotypes. "On the same samples" is right; "fewer" is not a like-for-like count. |
| VAR-348 says a variant linked to several transcript changes is **normally** an artefact of incomplete annotation, and most of the coupling vanishes when promoters, splicing and ends are quantified directly | **does not hold.** PMC6349408 L16 says such coupling "can" arise and a variant "might also appear" associated; it asserts no frequency and calls nothing normal. And L44, the authors' own limitation, says the opposite of "vanishes": "since txrevise relies on Salmon for event-level quantification, it is still susceptible to some of the same limitations ... Even though event-level analysis reduces the problem slightly". Slightly reduced, not vanished. The dispute with VAR-371 is real but the notes file has mis-sized one side of it. |
| VAR-371 reports the same pattern at shared splice junctions and reads it as genuine reciprocity | **holds.** bio_8d0d37ad90b8 L35, and the reciprocal reading is explicitly the authors' explanation ("potentially due to"). |
| "the two papers never meet" | **holds** as far as I can check: neither document cites the other, and the author lists are disjoint. |
| VAR-349 and VAR-384: 55 per cent promoter/3′ end in one cell type; 15 per cent skipping against 48 and 43 per cent | **holds on the numbers** (PMC6349408 L19/L25; PMC3918453 L35). "In one cell type" is loose — the 55 per cent is pooled across six conditions of iPSC-derived macrophages, and the taxonomy is txrevise's own. |
| VAR-352 shows the three classes enriched in different features | **holds.** PMC6349408 L30: 2.76 at promoters, 3.60 at 3′ UTRs, 2.53 at splicing-factor sites for Leafcutter and internal-exon QTLs, 1.17 there for promoter and end QTLs. |
| VAR-377: read length and phenotype confounded in the cattle study, headline presented as what short-read mapping misses | **holds.** bio_af830efd6f52 L10 for the split, L1 for the headline framing. |
| "The one study that holds platform constant and varies phenotype is VAR-357 ... and there 250 of 466 colocalise" | **250 of 466 holds** (bio_8d0d37ad90b8 L33). **"Holds platform constant" does not** — long-read isoforms against short-read genes (§2, VAR-357 and VAR-377). This is the sentence most likely to reach the chapter as a false claim about the evidence, because it is the one the notes file offers as the clean case. |
| VAR-374's 17.5 per cent does not resolve to a whole number of its 168 loci | **holds.** 0.175 × 168 = 29.4. |
| VAR-371's 64.5 per cent does not resolve to a whole number of its 60 associations | **holds.** 0.645 × 60 = 38.7; 38/60 = 63.3 per cent and 39/60 = 65.0 per cent. |
| "Do not back-compute either" | **holds**, and it is a kind-2 rule, so it cannot be promoted; both records already name the inconsistency inside the claim, which is the right remedy. |
| "No record in the chapter 10 research file carries `preprint: true`, and ten are affected" | **stale.** Twelve records in this block alone set it: VAR-345/346/347, VAR-355/356/357/358/371/372, VAR-359/360/361/362/363/377, VAR-364/365, VAR-376. |
| VAR-364 shares two authors with the study behind VAR-020 and VAR-021 | **holds, and I verified it from the document rather than from the note.** med_1c2d186d6c02 L2 carries "Arjun Bhattacharya" and "Bogdan Pasaniuc"; both are authors of PMC11581093 (Chang et al.), VAR-020/VAR-021's source. |

---

## 5. Releases, versions and builds — which methods section governs

The task's chapter-9 lesson. Seven records in the block name a release. I read each
document's methods in order.

| record | release in the claim | section that states it | governs the cited result? |
|---|---|---|---|
| VAR-344 | none ("GTEx v8", a dataset not an annotation) | — | **no release named anywhere** in PMC10890775; L65 describes preprocessing "largely the same way as ... the GTEx v8 paper" without an annotation version. The note's "annotation release not stated" is right, and it is not stated elsewhere either. |
| VAR-355, VAR-357 | GENCODE v32 | bio_8d0d37ad90b8 L63 (read alignment, from 10x), L66 (gffcompare validation), L67 (short-read CellRanger alignment) | **yes, consistently.** The only other release in the document is GENCODE v26 at L14, and that is the *GTEx* study's release quoted in a comparison ("34.6% in GENCODE v32 vs. 12% in GENCODE v26 6"), not this study's. The records do not confuse them. |
| VAR-358 | GTEx v8 lung, n = 515 | L31 | **yes**, and the note already lists ancestry, read length, cell type, annotation and phenotype as five simultaneous differences. |
| VAR-359, VAR-363 | ARS-UCD2.0 | bio_af830efd6f52 L8, L10, L62 and the methods at L47–L52, L84 | **yes.** ARS-UCD2.0 is the only build named in the document; no section uses another. |
| VAR-364 | GENCODE v33lift37 | med_1c2d186d6c02 §3.3 "Gene and isoform quantification", L247 | **yes — and this one needed the check.** §3.1 "Alignment" at L242 uses a *different* release: "aligned to the hg19 reference genome with GENCODE v29lift37 ... using STAR-2.7.3a". The resolution is that §3.1's alignment feeds QC and the sample-swap check (§3.2, L244), while **both** gene-level and isoform-level quantifications come from Salmon against v33lift37 (L247: "All subjects' quantifications and gene-level quantifications were compiled using Tximport"), and the splicing realignment in §3.4.1 (L251) also uses v33lift37. So the record's attribution is right and the three phenotypes it compares share one annotation. Had §3.3 inherited §3.1's alignment, the record's three-way overlap would have spanned two releases. |
| VAR-381 | GENCODE release 30, GRCh38, STAR | PMC12660940 L146, "RNA sequencing ... following a standard protocol for data processing", explicitly "Consistent normalization was conducted across the FHS, JHS, and WHI samples" | **yes.** The only other GENCODE mention, L87, is a variant-annotation database list with no version and does not govern quantification. |
| VAR-383 | GENCODE v12, FluxCapacitor, 67,603 transcripts | PMC3918453 L51 | **yes**, and L51 also uses v12 for the variant reannotation, so one release throughout. |
| VAR-382 | none, by design | PMC7338057 L19 | **correct to claim none.** L19 states the de novo peak-calling and the reason ("Our approach obviates the need for existing annotations, which are biased towards highly expressed isoforms"). The note's reading of this is right. |

Not in the table because the record does not name it: PMC6349408 is **Ensembl 87**
at L59, L61, L63 and L80 — one release across featureCounts, Salmon, txrevise
construction and the enrichment tracks. VAR-349's note says the release is not
stated; it is, consistently, and knowing that removes a caveat the note raises.

---

## 6. Evidence sentences — the consolidated picture

Collecting §2 and §4, because the pattern is what matters and no single record
carries it.

**Three records in the block report a method's performance as measured by the
method's own authors, and only one says so.**
- txrevise, PMC6349408: "we also developed a complementary approach (txrevise)"
  (L19, L23). Carried by VAR-349 (30 per cent more associations, 55 per cent
  promoter/3′ end), VAR-352 (the three-way enrichment contrast, which exists only
  within txrevise's taxonomy) and VAR-353 (>60 per cent agreement between txrevise
  and full-length). **Declared only on VAR-350.**
- jaxQTL, bio_8d0d37ad90b8: three of its five authors (Zhang, Gazal, Mancuso) are
  authors of the lung preprint. Carried by VAR-356 (27.5 per cent more eIsoforms,
  78.9 per cent reproduction) and implicitly by VAR-355. **Declared nowhere.**
- IsoPhase, PMC7028979: "we developed IsoPhase" (L7), with three PacBio employees
  among the authors (L3, L5). Carried by VAR-380. **Declared nowhere.**
- CompDTU/CompDTUme, bio_f6ef09f66e08: carried by VAR-347. **Declared, correctly
  and in the right words** ("benchmark of competing methods reported by the authors
  of one of them, which is the independence problem on this record"). This is the
  model the other three should match.

**One laboratory stands behind four records that the file treats as separate.**
E. T. Dermitzakis is last author of PMC3918453 (VAR-383, VAR-384, VAR-385), a
co-author of the Research Square preprint behind VAR-376, and — with H. Ongen, also
a Geuvadis author — the source of the 25–35 per cent unannotated-junction figure
that VAR-348's mechanism rests on (PMC6349408 L16, "Ongen and Dermitzakis, 2015").
None of the five records mentions any of this. VAR-384's note asserts "a different
group" for the VAR-349 comparison, which I confirmed holds (Gaffney appears in
PMC3918453 only in the reference list at L91), but the Dermitzakis chain it does
not address runs through four of the block's records.

**One independence claim in the block is verified and sound.** VAR-369's "no
shared authors with the B-cell long-read study": LaPierre and Pimentel
(PMC10890775 L3) against Nagura, Shimada, Kuribayashi, Ikemoto, Kiyose, Igarashi,
Kaname, Unoki, Fujimoto (PMC12060498). Disjoint. VAR-380's "different species and
different laboratories" against chapter 5's record also holds.

**One comparison set is a companion paper, undeclared.** The lung study's
gene-level eQTLs (VAR-357, VAR-372) come from "the companion short-read eQTL study
29" (bio_8d0d37ad90b8 L58), not from an outside resource.

**Three source-internal inconsistencies the records reproduce without comment.**
None is the record's error; each would become the chapter's.
- PMC6280757: 243 individuals at L15, but L23's own breakdown ("84 from all three
  conditions, 127 from both stimulation conditions, and 46 from only one") sums to
  257 donors and 552 samples, and its per-condition N of 250 for influenza exceeds
  243. VAR-366 states 243 and 552.
- bio_af830efd6f52 L8: 13,177 + 81,536 = 94,713, and the paper prints 94,712.
  VAR-359 reproduces all three figures, so a chapter sentence that adds the two
  components will not match the total it also cites.
- bio_af830efd6f52 L12: the four-way partition sums to 96.1 per cent with no fifth
  category offered. VAR-360 reproduces all four.

---

## 7. Smaller observations, by record

- **VAR-342, VAR-369** — "lymphoblastoid" is not in PMC10890775 anywhere (checked
  with the case spelled out, and for "LCL"). It is true of GEUVADIS and stated by
  other records in the file, but it is not in these lines.
- **VAR-342** — the authors' hedges on the two high counts are "seemingly
  suggesting" and "likely also due to"; the claim's "the authors judging ... to
  reflect inflated false discovery" is firmer, though properly attributed.
- **VAR-353** — the claim uses "transcript level" two ways in one sentence: the
  11–25 per cent figure is across all three transcript-level methods including
  Leafcutter ("independent of which quantification method was used", L27), while
  "the two transcript-level methods agreed ... more than 60 per cent of the time"
  is txrevise against full-length only. No fact is wrong. Separately, L76 states a
  caveat on this record's own operational definition that the note omits: "our
  definition of replication ignores the direction of the effect of the genetic
  variant", with a worked example of an opposite-direction call still counted as
  successful replication. For a record whose topic is the operational definition of
  "invisible at gene level", that belongs in the note.
- **VAR-352** — the note calls the fgwas enrichments natural-log values. L30 says
  only "log enrichment".
- **VAR-361** — L14 says "for the same gene" of the isoQTL/eQTL colocalisation;
  L17 does not say it of the irQTL/sQTL colocalisation. The claim applies the
  phrase to both.
- **VAR-368** — the synonymous enrichment is reported for baseline and IFNB1 only
  (1.9×, 2.1×) and the missense for baseline and flu only (1.9×, 1.8×); the claim's
  "about twofold" for each does not say a condition is missing from each pair.
- **VAR-371** — "falling in the two terminal bases of an intron" renders L35's "the
  first and last 2bp of an intron", which is two bases at each end. Also, L35's
  framing is about *conserved* splice-junction sites; the claim drops "conserved".
- **VAR-372** — "which those authors put at 19.4 per cent of the gene-level pairs
  tested". L28 says "19.4% (4,372 pairs) were specific to a single cell type" and
  gives no denominator and no "tested". The note correctly says the gene-level total
  cannot be stated, and then the claim describes it.
- **VAR-378** — the note says the authors "call two of the three candidate SNPs
  candidates". L45 calls one a candidate (rs2548538); rs2248374G is "the known
  splice site mutation" and rs2549797G "a splice-site mutation that creates a
  competing alternate splice site". The note's larger point — that the whole
  assignment is presented as a model ("We present a model of ERAP2 regulation", "The
  genetic signals ... suggest") — holds.
- **VAR-379** — the abstract says "The DAI method is largely independent of the
  distance between exon and SNV"; the claim says the method's *power* was largely
  independent. The note already says no quantity is given.
- **VAR-383** — "a transcript-ratio association for 639 genes out of 7,855 tested".
  7,855 is the "Total" column of Table 1 (L61, L64) and the table's caption at L60
  does not say that column is the number tested; the reading is reasonable and
  consistent across the three phenotypes, but it is a reading. Also "462
  individuals of the 1000 Genomes Project": L29 says 462 had mRNA data, of whom 421
  are in 1000 Genomes Phase 1 and the rest were imputed from SNP arrays.
- **VAR-373 to VAR-376, VAR-379** — all five abstract-only claims are faithful to
  `L1`, and the four percentages I could test for resolvability behave as the notes
  say. The bibkeys remain title-derived although the bylines are now resolved (§3.5).

---

## 8. What I could not check

- **bio_8d0d37ad90b8 reference numbers.** The body has no numbered reference list
  (supplementary figure blocks begin at L94), so refs 29 (the companion short-read
  eQTL study) and 37 (jaxQTL) cannot be resolved inside that document. I resolved
  jaxQTL by one `search -s abstracts` and the companion study by L58's own wording;
  I did not identify ref 29's byline.
- **150793747 (VAR-376).** Abstract-only, and `meta.json` carries no author list.
  The Dermitzakis overlap rests on the record's Crossref byline.
- **The 317-sample comparison dataset in VAR-376.** Not named in the abstract. I
  did not try to identify it, and the record does not assert anything about it.
- **Whether the cattle study's mapping tool OMIGA shares authors with the cattle
  paper.** Refs 36 and 96 are "Teng, J. et al. OmiGA", and Teng is not in the
  cattle byline, but FarmGTEx self-citation at ref 9 ("Fang, L. et al.") makes a
  weaker relation plausible. Not pursued; VAR-359 to VAR-363 do not rest on OMIGA's
  performance against a comparator, so the referee-as-player risk is low.
- **Searching:** 1 `search` start used in total. Everything else was `grep` and
  `cat` against local dumps, per the rate-limit instruction.
