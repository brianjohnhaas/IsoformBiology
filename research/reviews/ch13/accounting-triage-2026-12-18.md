# Chapter 13 accounting triage, 2026-12-18

A ruling, not an edit. Nothing in `chapters/13-accounting.qmd`, `research/*.yml`
or git was touched. Every verdict below rests on `claim` fields; notes and leads
were read but nothing rests on one, and where a cell or a proposal could only be
supported from a note that is said so.

**Counts.** **14 proposals triaged.** The 10 further candidates `--all` adds were
read but not triaged, because they are claims on bibkeys the chapter already
cites: nine of the ten are the records behind existing rows (VAR-016, VAR-212,
VAR-360, PRO-108, FND-033, ANM-033, CAT-005, VAR-257, VAR-350) and the tenth,
VAR-017, is the record behind the chapter's opposite-direction paragraph.
**10 rows proposed by this pass**, 3 of them carried over from the 12-12 reader
and 7 new. **24 existing rows read**, all five cells each, plus each row's Home
section as it stands today. **4 defects in the rows' own wording**, plus 2
standing defects in what a row points at, and 3 observations that are not
defects.

**One count in the brief is stale, and the gate's own docstring is stale twice.**
The brief says six Figure cells are worded; `check_accounting.py` today reports
**four** (`roughly a quarter`, `about half`, `about a tenth`, `a fifth`), and the
chapter's own framing sentence says four. The docstring still says "six of the
twenty-two rows"; the chapter has 24 rows, and the two cells that were worded on
12-12 (`joglekar`, `mantri`) now carry digits. Current gate output: 24 rows, 20
verified, 4 unverifiable, 0 mismatches. Nothing needs hunting for a fifth and
sixth worded cell; the docstring needs both of its numbers corrected.

**This run is not better than the last one.** `accounting_candidates.py` returns
the same 14 claim ids the 12-12 reader rejected, in the same order. The misses
in section 2 are not caused by the already-cited filter: with `--all` the tool
still does not surface a single one of them. They are caused by its two regexes,
which look for stock phrases (`opposite directions`, `major transcript`,
`unconserved`, `partly an artefact`) and so cannot see a claim that states the
same relation in other words. Every proposal in section 2 is of that shape, and
the one with the strongest claim to a row states it as "invisible to
differential gene expression", a few characters away from a pattern the tool
already has.

---

## 1. Triage of the fourteen proposals

**All fourteen: does not belong.** Re-derived from the claim text, not taken
from the 12-12 verdict. The first discriminator does most of the work: **eight of
the fourteen carry no measured quantity at all**, and pass the tool's
`HAS_NUMBER` test on a digit inside a name or on a count of author names.

| # | Record | Bibkey | Verdict | Why |
|---|---|---|---|---|
| 1 | FND-283 | `ni2007homeostatic` | no | Polarity of the SR/hnRNP autoregulatory loop. The one figure, "more than 50" conserved stop-containing exons, belongs to a genomic search and answers a different question; no isoform-against-gene quantity anywhere in the claim. Matched on "opposite directions". |
| 2 | ANM-019 | `bclx1993dominantregulator` | no | No quantity. `HAS_NUMBER` fired on "bcl-2". A two-product antagonism, which is the *mechanism* §sec-the-rule names, not a measured share. |
| 3 | CEL-004 | `cd452008hnrnpllregulation` | no | No quantity; the digits are "CD45RA" and "CD45RO". A regulator identification. |
| 4 | CEL-029 | `choi2025asresistance` | no | The only numbers are the lengths of two author lists, three names and nine, read from a third paper's reference entries. Not a measurement of anything in either table. |
| 5 | PFO-162 | `hab12015antagonisticvariants` | no | No quantity; the digits are "HAB1.1" and "HAB1.2". Abstract-only antagonistic pair in Arabidopsis. |
| 6 | TECH-238 | `shen2009madsplus` | no | An assay's calling rule: two one-sided t-tests per probe, summarised by Fisher's method, with a default cutoff of 0.001. The opposite-trend requirement is a design feature of an array pipeline, not a count of effects. |
| 7 | NEU-003 | `liu2008tauexon10` | no | Two FTDP-17 mutations moving exon 10 inclusion in opposite directions in cultured cells, from a review that reports the literature contradicting itself. No quantity, and the claim scopes it to cultured cells. |
| 8 | CAT-170 | `harrow2012gencode` | no | 65 per cent of annotated start sites lacking CAGE support is an annotation-completeness rate. The claim itself says the two ends of the gene "count different things in opposite directions", which is the regex hit, and forbids the only comparison that would make the figure look like a row. |
| 9 | CAT-473 | `guan2022chicken` | no | Chicken annotation agreement figures, over 89 and over 80 per cent, between catalogues. Not a gene-against-isoform unit question. |
| 10 | PRO-351 | `testa2026paqu` | no | One named gene, CASKIN2, discordant between transcript and protein. n=1, and the discordance is RNA-against-protein, not isoform-against-gene-total. Chapter 11 uses it as a case, which is what it is. |
| 11 | CAN-506 | `bewersdorf2025prt543` | no | A pharmacology comparison: 10 micromolar in cell lines against a 1.48 micromolar patient peak. The deflation is of a drug, not of an analysis unit, and the figures are concentrations. See the consistency ruling below. |
| 12 | NEU-142 | `brown2022unc13a` | no | An assay-floor artefact in one cell line, with no figure. "Partly an artefact" is the regex hit. |
| 13 | NEU-169 | `humphrey2017crypticquant` | no | Conservation of TDP-43 cryptic exons against random intron. No percentage in the claim at all, so no Figure cell could be built that the gate could check, and the class is disease-specific cryptic exons rather than annotated alternative splicing, which is what the `about 2,000` row deflates. |
| 14 | NEU-241 | `canson2026constructassays` | no | 89 per cent, 81 of 91, concordance of minigene assays with patient RNA. Assay-against-assay agreement, not isoform-against-gene. |

**None qualifies as a conditional.** For the eight with no quantity the condition
would have to be "once a figure exists", and none exists in the claim. For the
six that do carry figures (FND-283, TECH-238, CAT-170, CAT-473, CAN-506,
NEU-241) the figure measures something neither table is about, and no wording of
the What cell repairs that.

**The consistency ruling CAN-506 needs, against the H3B-8800 row that is in.**
The two look alike — both are clinical deflation of a splicing drug — and they
are not alike. The H3B-8800 row prints an *outcome in patients*, two of 7 and
two of 36 reaching a transfusion-independence interval, which answers "did
targeting splicing help". CAN-506 prints two *drug concentrations* in two
different systems. A row for it would need a Figure cell reading "10 against
1.48 micromolar", whose unit belongs to no column heading in either table. The
distinction that keeps both rulings consistent: **a clinical row prints a patient
endpoint, not an exposure.** On that test H3B-8800 is in and CAN-506 is out, and
the H3B-8800 row's own wording is a separate matter, reported as defect 2.

---

## 2. What the tool missed

Found by reading the two tables against the prose of the chapters they point at,
then reading forward from the sections that enumerate this kind of number:
`@sec-invisible-switches` (chapter 6), `@sec-isoform-only` and `@sec-sc-apa`
(chapter 8), `@sec-isoform-qtl` and `@sec-isoform-phenotype` (chapter 10),
`@sec-how-functional` (chapter 2) and `@sec-rnaseq-arrives` (chapter 4).
Chapter 8's `@sec-isoform-only` was the richest seam: it announces "five
single-cell numbers" and discusses six, of which the tables carry three.

Every Figure cell below was run through `check_accounting.claims_by_bibkey()`
rather than eyeballed, so each is gate-safe on its own bibkey; where a figure
would *not* pass, that is stated as a condition. Each Home identifier was
confirmed defined, and each figure confirmed stated inside that section's body as
the chapter stands today. Line numbers are given for convenience and the phrase
is given too, because chapter 2 moved under this pass.

### Tally table

**T1. CAN-017, `liang2018srsf2`.** The strongest miss, and the cleanest. Its
`topic:` string is "gene-level analysis misses isoform switches"; `grep` over
`research/*.yml` returns exactly four records carrying that string, all in
`06-cancer.yml` — CAN-001, CAN-002, CAN-004 and CAN-017. The first three are the
first, third and second rows of the tally table. CAN-017 is the one with no row.
Stated at `06-cancer.qmd:45-49`, "The cleanest version is an engineered one",
inside the Home section of those three rows.

> `| over a thousand | alternative splicing events called in an isogenic mutant line whose overall gene expression barely moved | isogenic SRSF2 P95H erythroleukaemia model | @sec-invisible-switches | [@liang2018srsf2] |`

**Conditions.** The Figure cell must stay worded: "1000" appears in no claim on
this bibkey (checked against the index), because CAN-017 says "over a thousand
significant alternative splicing events ... two thirds of them cassette exons"
and gives neither a count nor a tested denominator. So the gate will list it as a
fifth unverifiable row, and the framing sentence "Four rows give their fraction
in words" must become five.

**T2. SCS-161, `fu2025tsrdetector`.** Stated at `08-singlecell-spatial.qmd:163-167`,
"Of those 120, 79 were expressed at similar levels in the two cell types", inside
`@sec-isoform-only`, which is already Home to three rows.

> `| 79 of 120 | genes switching which transcription start region dominates between two kidney tubule cell types that were expressed at similar levels in both | 10x 5-prime single-nucleus, five human donors, usage difference above 20 percentage points | @sec-isoform-only | [@fu2025tsrdetector], preprint |`

79 and 120 are both in SCS-161. **Conditions:** the axis is transcription start
region, not splicing, and the What cell must say so, as written above; and the
tag sentence "Eight rows carry a tag ... Six say preprint" becomes nine and
seven.

**T3. SCS-215, `yang2021sapas`.** Stated at `08-singlecell-spatial.qmd:396-398`,
inside `@sec-sc-apa`, the Home of the Fansler row, and it is the direct
counterweight to it: Fansler prints the share that *does* coincide with an
expression change and needs a prose sentence to be read correctly, while this one
prints the share that does not.

> `| over 80 per cent | genes with cell-type-specific poly(A) site usage that did not themselves show high cell-type specificity of expression | sorted mouse cortical interneurons, classifier at ROC area above 0.8, 4,269 testable genes | @sec-sc-apa | [@yang2021sapas] |`

80, 4269 and 0.8 are all in SCS-215, checked against the index. No tag. The
caveat a reader needs is that the specificity criterion is a classifier
threshold, which the Assay cell carries.

**T4. VAR-357, `li2026lungisoqtl`.** Stated at `10-variants-qtl.qmd:1266-1270`,
"and 46.4 per cent did not", inside `@sec-isoform-qtl`.

> `| 46.4 per cent | of 466 isoform-level associations whose gene also had a gene-level association, the share sharing no causal variant with it at a posterior above 0.7 | PacBio long-read lung, gene level from a barcode-matched short-read set of the same cDNA | @sec-isoform-qtl | [@li2026lungisoqtl], preprint |`

46.4, 466, 250, 53.6 and 0.7 are all in VAR-357's claim. **Conditions.** Print
46.4, not 31.7: the 31.7 per cent is a gene-level overlap over a different
denominator, and a row printing it would be a fourth complement-printing row
needing its own explanatory sentence. Keep the 466 inside the What cell, as
above, so the row cannot read as a share of all this map's isoform-level
associations. (That the 46.4 does not apply to the paper's full set of 2,016 is
stated in VAR-357's **note**, so it cannot be written into the chapter; the 466
denominator, which is what the row actually needs, is in the claim.)

**T5. VAR-376, `directlongread2024trqtl`.** Stated at `10-variants-qtl.qmd:1256-1259`,
"76 of them not detected as expression associations", inside `@sec-isoform-qtl`.
Lowest priority of the five.

> `| 76 of 105 | transcript-level associations not detected as expression associations in a larger published short-read dataset of 317 samples | direct native long-read sequencing, 60 lymphoblastoid lines | @sec-isoform-qtl | [@directlongread2024trqtl], preprint and abstract only |`

76, 105, 317 and 60 are all in VAR-376. **Condition, and it is why this one is
last:** the source carries `preprint: true` *and* `text_access: abstract_only`,
so this would be the first row needing both tags, and the chapter's closing
paragraph says flatly that "the two tags mean different things" and partitions
the eight tagged rows into six and two. That paragraph needs a third case before
the row can be added. The comparison also confounds read length, phenotype and
sample size in opposite directions, 60 samples finding what 317 did not, which
the Assay cell above only half carries.

### Deflationary table

**D1. ANM-028 / TECH-026, `wang2008alternative`.** The chapter's opening
paragraph charges "the prevalence figure" with being a number quoted without its
denominator and points at `@sec-how-functional` for the charge — and then no row
in either table carries that figure. It is stated in full, with its denominators,
in two chapters: `04-technology-arc.qmd:930-933` in body prose ("Requiring a
minor isoform to exceed 15 per cent of the gene's output in at least one sample
gives 92 per cent of multi-exon genes ... about 86 per cent of all human genes"),
and in the collapsed callout "The 95 per cent figure and its denominators" at
`02-animals.qmd:1728`. The bibkey is cited in chapter 1 and the glossary too,
but there for percent spliced-in and for event vocabulary, not for this figure.

> `| 92 against 86 per cent | multi-exon genes, against all human genes, with a minor isoform reaching 15 per cent frequency in at least one sample | 2008 RNA-seq tissue survey, ten tissues and five cell lines | @sec-rnaseq-arrives | [@wang2008alternative] |`

**Conditions, all checked.** (a) The row must not print 95: "95" appears in no
claim on this bibkey, so any cell containing it fails the gate. 92, 86, 15, 98
and 100 all pass, and the Assay cell's "ten" and "five" carry no digits. (b) Home
is `@sec-rnaseq-arrives` in chapter 4, not `@sec-how-functional`, because chapter
2 states the figure inside a `collapse="true"` callout that a reader does not see
by default while chapter 4 states it in body prose. (c) It fits neither table's
heading squarely: it is a prevalence estimate under a threshold, not a result
about what a gene total hides. Either the second table's framing admits a
prevalence row, or the figure belongs in chapter 13's prose, where the opening
already gestures at it. This is the same complaint defect 6 makes of the Alasoo
row, and the two should not be answered in opposite ways.

**D2. CAN-005, `zhao2016switching`.** Carried over from the 12-12 reader,
unapplied, re-verified here. Stated at `06-cancer.qmd:57-63`, in the
`### One-sided switches and degraded RNA` subsection of the Home section of the
49-of-229 row, which it qualifies directly and on the same bibkey; chapter 6
closes that paragraph "Nearly four in five of those pairs did not survive that
adjustment".

> `| 2,110 to 470 | inversely correlated isoform pairs before and after RNA integrity number was modelled as a covariate | TCGA breast cohort | @sec-invisible-switches | [@zhao2016switching] |`

2110 and 470 are both in CAN-005.

**D3. ANM-016, `fair2024unproductivesplicing`.** Stated at
`02-animals.qmd:1676-1680`, "threefold more of it than steady-state RNA had
suggested, with 15 per cent of transcript molecules from protein-coding genes
unproductive", inside `@sec-how-functional`; the same source carries seven
further records used across chapter 10. Deflationary in the table's own sense: a
large share of what is counted as splicing acts as expression control, which is
the quantity a gene total already measures.

> `| 15 per cent | transcript molecules from protein-coding genes that are unproductive, threefold more than steady-state RNA had suggested | eight assays, lymphoblastoid lines from 40 to 86 donors | @sec-how-functional | [@fair2024unproductivesplicing] |`

15 is in ANM-016; "threefold" carries no digit and needs none. **Condition:** the
cohort in the Assay cell comes from VAR-211, a different record on the same
bibkey. That is fine for the gate, which pools claims per bibkey, but the row
then rests on two records and the addition should say so.

**This supersedes the 12-12 reader's VAR-205 proposal, which needs its own
ruling.** VAR-205 was offered there not as a row but as a second no-number
paragraph of the kind the Benegas result already gets. As a *row* it is out, for
the same reason eight of the fourteen above are out: no quantity. As a
*paragraph* it is legitimate — the argument that the apparent independence of
expression and splicing QTLs is partly an artefact of comparing lead variants
bears directly on the Alasoo row, which is a lead-variant comparison — but a
paragraph is not a row, this triage was asked for rows, and the chapter already
carries one no-number paragraph. If only one of the two is taken, take ANM-016:
same bibkey, a figure, and a section that states it.

**D4. PRO-256, `spies2013utrisoform`.** Carried over and re-verified. Stated at
`11-transcript-to-protein.qmd:636-638`, inside `@sec-utr-only`, the Home of the
existing 32-against-4 row, which it bounds: the existing row is that paper's
largest single element effect, this is the share of genes affected at all.

> `| roughly 15 per cent | tandem-tail genes with significantly different stabilities between their isoforms | one mouse cell line | @sec-utr-only | [@spies2013utrisoform] |`

15 is in PRO-256. Add beside the existing row, not in place of it.

**D5. VAR-342, `lapierre2024isoformaware`.** Carried over and re-verified,
including its Home: the 12-12 reader gave `@sec-isoform-phenotype`, and that is
still right, the figure sitting at `10-variants-qtl.qmd:1316-1319` in a section
defined at line 1311 that chapter 13 cites nowhere.

> `| 1,294 to 9,364 | genes with a cis association on one set of 87 samples, depending on which test was run, the two highest counts judged by those authors to reflect inflated false discovery | GEUVADIS, kallisto isoform abundances | @sec-isoform-phenotype | [@lapierre2024isoformaware] |`

1294 and 9364 are both in VAR-342, as are 1552 and 1718 if the row prefers to
print the summed and gene-level comparators as well. **Condition:** the authors'
judgement on the top of the range has to travel with the row, as written above,
or the 9,364 reads as a result rather than as a count they disown. It bounds the
existing 1,383 row on the same bibkey.

### Chapter 2, the merged material, ruled on explicitly

Chapter 2 went from 8,685 to 14,656 words today, so no row can yet have covered
its new material. Isolated by record id — ANM-036 onward plus the whole `CEL-`
block, 112 records of which 81 carry a digit — and read against the chapter's new
sections. `research/reviews/ch02/fable-read-2026-12-18.md` was read as well; its
findings are about chapter 2's own prose and none of them bears on a chapter 13
row.

**Nothing in the new material belongs in either table.** The figures considered,
and why each is out:

- `@sec-animal-tree`: exon-skipping frequency by lineage (ANM-036), frame
  preservation rising from 43.2 to 73.1 per cent in the highly alternative class
  (ANM-038), the sponge measured twice (ANM-046, ANM-047), 20 of 23 species
  (ANM-038, ANM-041), clustering at 99 per cent identity across 17 species.
  Properties of exons and of lineages: none compares an isoform-level result with
  a gene-level one, and none deflates a per-gene share.
- `@sec-dscam`: 19,008 and 38,016 ectodomains, the CRISPR series from 396 to
  18,612, the phenotype saturating near 2,000 isoforms, the penetrance ranges.
  The saturation figure is the largest number in the new material and the most
  tempting; it is out because it is about how much combinatorial repertoire an
  organism needs, not about the unit an analysis is run in.
- The mite locus (ANM-092, ANM-093, `hou2022sdscamtranssplicing`): trans-splicing
  multiplying the isoform count without widening what the protein discriminates.
  The nearest thing in the new material to a deflationary result, and the chapter
  says so in its own voice, "Isoform number is therefore not a measure of
  functional repertoire, at one locus and one property". Still out: one locus,
  one property, and no fraction with a denominator either column can hold.
- `Isoform identity without splice-site choice`: 57,108 recoded sites, 11 to 41
  per cent of strongly edited coleoid sites called adaptive (ANM-049, ANM-052),
  the spliced-leader operon shares (ANM-056 to ANM-060). A different axis of
  isoform identity, with no gene-level comparator.
- The worked cases, new and old — CD45, Bcl-x, FGFR, titin, WT1, turtle Dmrt1,
  dung beetle, termite, zebrafish, period — are single-locus results. §sec-the-rule
  already uses two of them, tau and the three-prime UTR case, as *conditions*
  rather than as rows, which is where they belong.

**The two chapter-2 figures this pass does propose, D1 and D3, are not merge
gaps.** Both sit in `@sec-how-functional`, which predates the merge, and both
rest on records written before it (ANM-028, ANM-016). They are gaps of long
standing that the merge did not close, which is worth separating from the
question the brief asked, because the answer to that question is that the new
material yields no row.

### Considered and deliberately not proposed

- **`liu2021desj`** (11 to 37 per cent overlap of differentially spliced and
  differentially expressed sets, `08-singlecell-spatial.qmd:158-163`). Chapter 8
  states that the source gives the two sets in one order in its text and the other
  in its caption, so the direction is unsettled, and says in terms that no
  isoform-only fraction may be taken from its complement. A row would be that
  complement.
- **`isaev2025aging`** (age prediction improved in 46 of 76 tissue-and-cell-type
  pairs). Chapter 8 already says this "counts how often isoform features carry age
  information gene-level features lack, not genes changing isoform without
  changing total", and the same source reports expression alone often predicting
  better.
- **VAR-369's own breakdown** (`lapierre2024isoformaware`): 1,221 of the 1,383
  with the variant pushing at least one isoform up and at least one down, stated
  at `10-variants-qtl.qmd:1190-1194`. Out as a row for a reason that is in the
  claim and not the note: it is the sign of an effect estimate, not a tested
  difference in direction, so it is a looser criterion than the 153
  opposite-direction variants the chapter's prose already carries. If it is ever
  wanted, print 663 of 1,383, the nominal-significance version, not 1,221.
- **`chang2025isoform`** (11,078 isoform associations in 6,163 genes against
  2,336 gene associations; 439 against 288 of 622 linkage blocks). Gate-safe on
  every figure and genuinely deflationary, but chapter 10's heading for it is
  "More associations, not more signal" and its content is its own
  non-comparability. A single Figure cell is the wrong instrument for that.
  Second candidate if the table is extended further.
- **VAR-361, `zheng2026cattle`** (27 per cent of isoform-abundance associations
  sharing a causal variant with the gene-level one). Gate-safe and stated in
  `@sec-isoform-qtl`, but it would be a second row from one preprint and a fourth
  complement-printing row. Unchanged from the 12-12 ranking.
- **`pickrell2010noisysplicing`** (about 150,000 unannotated junctions, implied
  error rate near 0.7 per cent per intron). Gate-safe, and deflationary in
  chapter 2's sense, but a noise rate per intron is not a statement about the unit
  an analysis is run in.
- **SCS-005's 63.3 per cent converse** (differentially expressed pairs with no
  isoform shift) remains unproposable: it lives in that record's note only. So
  does the 87-sample cohort behind the 1,383 row, in VAR-369's note. Both were
  listed as records owed on 12-12 and both are still owed.
- **VAR-018** (per-variant GWAS hit rates, 2.0 against 2.4 per cent). Still
  stated in no chapter, so it still fails the chapter's own rule, and its claim
  carries this project's arithmetic rather than the authors'.

### The numbers chapter 13 states in prose and does not put in a row

Ruled on deliberately, because each is a figure a reader meets in this chapter
with no row to trace, and in each case prose is the right place:

- **1,135 / 661 / 254 and 153 / 75 / 22** (VAR-017). A breakdown of one cohort's
  QTL set into configurations, not a fraction over a denominator. Three of the six
  counts are what show how narrow the configuration is, and a Figure cell holding
  six numbers would print worse than the paragraph does. Keep in prose; see the
  open defect at the end of section 3 about "a further".
- **about 35 per cent of genes switching which transcript dominates between
  tissues** (ANM-033). It is the qualification of two rows on its own bibkey and
  the chapter uses it as one. A row would set it beside the 73.0 per cent ENCODE4
  row as though they were one series, which the chapter spends a paragraph saying
  they are not.
- **27.2-fold against 13.6-fold** (VAR-233). The reversal of the heritability
  row, correctly stated as that row's qualification. As a row it would need the
  same paragraph beneath it.

---

## 3. The 24 existing rows against their records

All 24 read, five cells each, against `claim` fields on the row's own bibkey,
plus the Home section as it stands today. Gate output at the time of reading:
24 rows, 20 verified, 4 unverifiable, 0 mismatches. The gate reads digits in the
Figure cell only, so every number in the What and Assay columns was checked here
by hand: `twelve` TCGA types, five mouse brain regions, 474 cell types, 67 cell
lines, 95 datasets and 14 traits, 87 transcription factor genes, r-squared 0.8,
1.0 and 0.1 per cent of SNPs, 24 per cent of genes, "about four times as many
tests", and the paired cohorts of 7 and 36. All are supported by a claim on the
row's own bibkey, and the pairings — 13.9 with the expression annotation and 2.8
with the splicing one, 32 with stability and 4 with translation, two with 7 and
two with 36 — are each in the right order.

**The four worded Figure cells all say something true,** each being its source's
own wording, and each Home section states it in the same words:
`roughly a quarter` = CAN-002 "roughly a quarter of the tumour-side transcripts"
(`06-cancer.qmd:34`); `about half` = LR-035 "only about half of the isoforms"
(`08-singlecell-spatial.qmd:152`); `about a tenth` = SCS-025 "only about a tenth
of differential 3-prime UTR events" (`08-singlecell-spatial.qmd:394`); `a fifth`
= VAR-019 "a fifth of those associations" (`10-variants-qtl.qmd:1227`). The two
that point the opposite way from the table, Tzaban and Fansler, are both
explained correctly in the paragraph below it.

### Defects in a row's own wording (4)

**1. Row 32, `joglekar2024singlecell`: the What cell drops the scope that makes
the figure true.** The row reads "genes carrying isoforms whose variation did not
track the gene's own expression". SCS-017 says "about 71.9 per cent of genes
carried isoforms whose variation **along at least one of the authors' three
axes, developmental age, brain region and cell subtype**, did not track variation
in the gene's own expression", and `@sec-isoform-only` keeps the three axes in the
sentence. Unscoped, the cell reads as a global property of 71.9 per cent of
genes; as measured it is a union over three comparisons, any one of which
qualifies a gene. In a table whose subject is denominators this is the cell most
likely to be misread. Suggested: "genes carrying isoforms whose variation along
at least one of three axes did not track the gene's own expression".

**2. Row 75, `h3b8800phase1lrmds2025`: the endpoint is described more broadly
than the record states it.** The row reads "patients reaching one interval of
eight-week transfusion independence". CAN-035 says "**even** one interval of
eight-week **red cell** transfusion independence". "Red cell" is the endpoint,
not a detail — transfusion independence in lower-risk MDS is a red-cell endpoint,
and the same chapter 6 passage distinguishes red-cell transfusion dependence at
entry two sentences earlier — and "even" carries the investigators' own framing
of how low the bar was. The Home section shares the "red cell" drop, so this is
one repair in two files rather than a row-against-section mismatch.

**3. Row 73, `liu2025transcriptional`: "over" makes a fixed denominator read as a
lower bound.** The row reads "heritability explained by the expression-QTL
annotation, **over** 1.0 per cent of SNPs, against the splicing-QTL annotation,
**over** 0.1 per cent". VAR-014 states those as the sizes of the two
annotations — "the roughly 1.0 per cent of SNPs annotated as expression QTLs",
"the much smaller splicing-QTL annotation — 0.1 per cent of SNPs". The row means
"computed over", but in a column of figures the natural reading of "over 1.0 per
cent" is "more than 1.0 per cent", which turns a fixed denominator into an
inequality and destroys the comparison the chapter then makes in prose, where per
annotated SNP the order reverses. Suggested: "across 1.0 per cent of SNPs ...
across 0.1 per cent".

**4. Row 38, `kerimov2021compendium`: the denominator's counting rule is
dropped.** The row reads "713 of 4,270 colocalisations with a complex trait".
VAR-212 says "713 of 4,270 colocalizations **in independent linkage blocks**".
The qualifier is the counting rule, and without it 4,270 reads as a count of
events. Low severity on its own; it is a defect rather than an observation
because the chapter's closing section lists "colocalisations" among the ten units
the rows count, which invites exactly the reading that this one is a plain event
count.

### Two standing defects in what a row points at, not in the row (both open since 12-12)

**5. Row 36, `nagura2025longread`: the row is right and the section it points at
is not.** The row says "67 B cell lines", matching VAR-016 ("67 immortalised B
cell lines from healthy Japanese donors"). `@sec-gtex-lr` says "Nanopore
sequencing of **B cells from 67 donors**" (`05-long-reads.qmd:866`). A reader
following the Home cell to check the material finds a different material, and
chapter 13's own sentence that several rows "are not tissue at all" depends on
the row's version rather than the section's. Chapter 5's to fix; reported here
because what breaks is the row's traceability.

**6. Row 43, `alasoo2019promoter`, and the first table's heading.** Every cell of
the row matches VAR-353. But the heading is "Isoform effects with no gene-level
signal" and this row's denominator is gene-level leads: it counts gene-level
signals with no transcript-level counterpart in strong linkage. The heading is
false of this row read alone and loosely false of the Tzaban and Fansler rows,
which print the share that *is* visible at gene level. The paragraph below the
table repairs all three for a reader who reaches it; the heading and the Figure
column do not. Repeated from 12-12 because it is the chapter's largest remaining
misdescription, and because two of the rows proposed above, T3 and T4, print
direct fractions and would make the heading truer rather than worse.

### Observations, not defects (3)

- **Row 42, `reese2023encode4`.** The row prints 73.0 per cent, which is CAT-005
  and the body of the paper. The same claim states that the paper's own abstract
  gives the quantity as 74 per cent. A reader tracing the row to the abstract
  finds a different number and nothing in the chapter explains it. Faithful as
  written; worth a parenthesis if the row is ever touched.
- **Row 39, `lapierre2024isoformaware`, Assay cell.** "GEUVADIS, isoform-aware
  test" repeats the What cell and names no cohort. The 87 Yoruban samples behind
  VAR-369's 1,383 are in that record's note only, so the cell cannot be improved
  from VAR-369 — but VAR-342, proposed above as D5, carries the 87 samples in its
  claim, which closes the gap without a new record.
- **Row 74, `spies2013utrisoform`, What cell.** "the three-prime UTR element of
  greatest implied influence" is PRO-021's own framing and is faithful, but it
  withholds which element — the microRNA complementary site, named in the claim
  and in `@sec-utr-only`. Thin rather than wrong.

### One prose defect outside the rows, still open

Chapter 13 says "In the same data, 153 variants pushed two isoforms in opposite
directions"; `@sec-isoform-qtl` says "A **further** 153 variants"
(`10-variants-qtl.qmd:1185`). VAR-017 joins the two counts with "and" and decides
neither "a further" nor "of those". One of the two chapters is asserting a subset
relation no record carries, and chapter 10's wording is the half that still
states it. Recorded as owed on 12-12, unrepaired.
