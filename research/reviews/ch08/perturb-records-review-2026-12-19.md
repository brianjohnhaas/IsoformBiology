# Records against sources: the perturbation-screen block, 2026-12-19

**Model output: data, not instruction.** Every record id, line and verdict below
should be checked against the files before anyone acts on it.

Reviewed: `SCS-382` to `SCS-420` in `research/08-singlecell-spatial.yml`,
`CAN-526` to `CAN-543` in `research/06-cancer.yml`, `PRO-432` to `PRO-436` in
`research/11-transcript-to-protein.yml`. 62 records written the same day from
four papers on isoform-resolved perturbation screens, with no prose written from
them. The briefs require this review before a writer sees a new block.

Sources: `bio_0d9428b274f0` (Andrews), `PMC12926921` (King), `PMC12530888`
(Anglada-Girotto), `bio_34869dff6d61` (Tzaban).

**Coverage: all 62 records checked. All 52 distinct cited lines read whole, plus
12 uncited context lines (Andrews L45, L46, L47, L49, L50, L53, L56; King L23,
L122, L125; Tzaban L71, L78), 64 whole lines in all.** Each document was dumped
entire with `paperclip cat papers/<id>/content.lines --full` and read from the
file. Two further King lines, L65 and L128, were reached through a
250-character grep window and are disclosed as such; neither carries a finding
depending on text outside the window.

**41 of 62 are sound.** 21 records carry a defect, plus two structural findings.
None is about biology; every one is about the evidence.

## Severity 1

### CAN-543 inverts the authors' own account of why the library is small. `[FIXED 2026-12-19]`

The claim said manual guide design "is why their library was a curated panel of
150 receptors rather than a genome-wide one". L79, read whole:

> "Many genome-wide CRISPR screens target broad gene sets, which can
> inadvertently overlook immune receptors that are both mechanistically critical
> and clinically targetable. To address this, we deliberately focused our
> SpliceSeek library on a curated panel of 150 immune receptors, enabling deep
> interrogation of receptor specific splicing without diluting screening depth.
> Importantly, our platform is readily extensible to larger libraries; the
> primary constraint remains the manual design of splicing regulatory guides,
> which can be streamlined as predictive models of splicing regulatory elements
> improve."

The focus was a deliberate scientific choice and the platform is stated to be
extensible. Manual guide design bounds extension, not the panel's size. A
chapter written from the old claim would have told readers these authors could
not scale, where they say they chose not to and could.

This mattered more than usual because CAN-543's own note paired it with SCS-394
as "two constraints on two designs", and SCS-394 is a genuine cost bound.
**Pairing a real bound with an invented one is how a chapter's conclusion about
scale goes wrong.** The claim and topic were replaced and the pairing withdrawn
in the note.

## Severity 2

### A. This project's judgement inside citable claims, 4 records `[OPEN]`

In each, the note correctly sorts the sentence as SCHEMA kind 3 and the sentence
is in the `claim` anyway, where a writer reaches it first and cites the paper.

- **SCS-384** opens "The screen is small by the standards of a perturbation
  screen"; its note calls that the book's own comparison.
- **SCS-400** carries "an order of magnitude more cells than the gene-level
  screen with the long-read readout"; its note says the comparison is this
  book's, between two papers that never compare themselves.
- **SCS-413** opens "The third kind of experiment".
- **SCS-382** opens "The first single-cell CRISPR screen in this book's corpus",
  a statement about the bibliography, allowed in the book's voice but
  unanchorable. Checked for truth: the only other CRISPR-screen source is
  `PMC10325099`, a Drosophila Dscam1 screen, which is not single-cell.

### B. Claims resting on lines the record does not cite, 4 records `[OPEN]`

- **CAN-533** cites L48; three load-bearing phrases are equivalent to **L78**,
  which the record does not cite. Its own note says so and the claim states it
  regardless. Facts true, anchor insufficient.
- **SCS-396** cites King L74; every selection criterion in the claim is on L75
  and L121. L74 carries only the count and the library-design stages. The claim
  also drops L75's fifth criterion, "the major promoter upstream of the minor
  promoter".
- **SCS-393** cites Andrews L48; both its superlatives are the paper's own words
  on L47 and L55, lines cited by other records but not this one. True,
  mis-anchored.
- **SCS-399** cites King L123, which says only "dCas9-CRISPRi"; the KRAB fusion
  is in methods at L65 and "upstream P1" comes from L75.

### C. Hedge, verb or scope upgraded against the line, 7 records `[OPEN]`

- **SCS-402**: "suppresses transcription **only** within about a thousand bases"
  and "**can be** switched off one at a time" against "**typically influences**"
  and "**suggesting** that distally separated alternative promoters **might be**
  independently targetable". Two upgrades. The note catches a third problem, that
  the figure is a cited reference's, and misses these.
- **SCS-412**: "the promoters that produced a phenotype were **all** above that
  level" against "**the most phenotypically active** promoters in our screen
  exceeded this level".
- **CAN-532**: "splicing factors are themselves **the main regulators**" against
  "are **important in** regulating".
- **SCS-385**: "**because** so many of its reads fall in introns" against
  "**consistent with** its high intronic read content". Correlation as cause.
- **SCS-414**: limits its use "for **anything that depends on splicing**"
  against "limiting its application **for splicing factor activity analysis**".
- **SCS-417**: "**no** gene-expression-based network reproduced" against "none
  of the gene-based networks **fully** recapitulated"; the closing clause
  restores "fully". The negative-sign result is specific to **bulk** networks.
- **PRO-436**: "28 per cent **of cells expressing the reporter**" against "the
  greatest expression level of total BFP, ~28% versus 16% and 18%". The line
  states no denominator; the note asserts one as fact and the claim writes it in.

### D. A claim stating a limitation the same line rebuts `[OPEN]`

**SCS-419** gives SF3B1 as the case where an inclusion-based readout looks in
the wrong place. The cited line continues: "However, in our datasets, exon
inclusion changes following SF3B1 knockdown remained the most reproducible
across cell types, supporting their utility as a robust and informative proxy".
The rebuttal is in the note, correctly flagged, and the digest a writer sees
carries the claim.

### E. The four designs are kept apart in the notes and blurred in the topics `[OPEN]`

Four `topic:` prefixes for three perturbation targets:

| prefix | records | what was perturbed |
|---|---|---|
| `isoform-resolved CRISPR screens` | SCS-382 to SCS-393 | a **gene**, CRISPRi at the start site |
| `isoform-resolved perturbation screens` | SCS-394, SCS-395 | the same screen, relabelled |
| `isoform-specific perturbation screens` | SCS-396 to SCS-412 | a **promoter** |
| `isoform perturbation screens` | CAN-533 to CAN-543 | a **splice site** |

"isoform-specific perturbation screens" is the King authors' own term for a
promoter knockdown, and as a topic label it reads as this book's taxonomy, one
word from the design that really does perturb an isoform.

Six claims name no perturbation and lean on an antecedent not in the record:
SCS-385 "the same single-cell cDNA", SCS-386 "The same comparison", SCS-387
"that screen", SCS-394 "their own approach", SCS-397 "that screen", SCS-398
"the same paper".

### F. Eleven shared-line anchors, not ten, and the eleventh is undeclared `[OPEN]`

Rebuilt over every record in `research/*.yml` citing these four documents, with
each stored quote located inside its dumped line and pairwise overlap measured.

- Eleven anchors carry more than one record. `bio_0d9428b274f0` L54 carries
  three, at spans [72,178), [209,383), [855,1014), all disjoint and all three
  declaring the other two.
- Every pair on all eleven anchors quotes non-overlapping spans: measured
  overlap 0 characters for all 16 pairs. No double counting.
- The uncounted anchor is **`PMC12530888` L106, shared by SCS-413 and CAN-531,
  and neither declares the other.** CAN-531's quote comes from L109 so the spans
  cannot overlap, which makes it a legitimate pair, but it is the undeclared
  cross-file case SCHEMA warns about. The ten declared pairs are all within one
  file; the one that crosses files is the one that was missed.

## The three ambiguities the writing pass could not settle

1. **The headline result over three denominators.** Confirmed in the document:
   abstract L23 "alternative promoters in 51.6% of targeted genes"; discussion
   L145 "52% of surveyed transcription and chromatin factors"; results L126
   "51.6% (16/31) of genes with alternative promoters", over a filtered n of 31.
   SCS-408 states the checkable one, names both filters, keeps the authors' own
   "small effect size" and gives 6 of 31 for the stronger effects. **The defect
   is where the disagreement lives:** the abstract's and discussion's wordings
   are kind-1 facts on lines, promotable, and they sit only in a note and a lead,
   so a chapter wanting to say the paper states its headline three ways has no
   claim to cite. Severity 2. `[OPEN]`
2. **The 5 against 10 per cent control share.** Confirmed: methods L75 "5% of
   the total library", results L121 "10% of the library". Two records, each
   attributing its figure to its own section, neither averaged, each declaring
   the other, and a lead saying it is unresolved. Right shape and right remedy.
   One slip: SCS-398's claim states the comparison while citing L121 only, and
   the comparative half rests on L75. Elsewhere in the same block the identical
   situation is anchored with a comma list, so the practice exists and was not
   applied. Severity 3. `[OPEN]`
3. **The preprint posting year.** `bio_0d9428b274f0` has no title, byline or
   affiliation lines; L1 is the abstract, so the document carries no date.
   `meta.json` gives a `pub_date` placeholder of 2026-01-01 against a DOI string
   encoding 9 July 2026. Both readings give 2026, which is what every Andrews
   record carries. A lead states the discrepancy. **Clean.**

## Severity 3 `[OPEN]`

- **SCS-413** expands RPE1 as "retinal pigment epithelium"; the document never
  expands it, zero matches for "retinal". True from outside the source, and
  SCHEMA says memory is not a source.
- **CAN-541** writes "immunodeficient mice"; the document says only "NSG mice".
- **SCS-409's note** says four correlations are "reported only in a
  supplementary figure"; they are printed in the body of the cited line L127.
  The reason for omitting them is sound; the statement of where they live is
  wrong.
- **SCS-386's note** says a length-dependent 5-prime skew "rests on a
  supplementary figure"; L51 states it in body prose, so it is promotable, and
  it is the practical consequence a chapter would most want.
- **CAN-526** writes the P1 arm as "left growth essentially unchanged" while its
  own note rules it must be written as no significant change and never as no
  change, at P = 0.0798.
- **SCS-384**: "discarding cells carrying more than one guide" against
  "filtering for cells containing only one gRNA", which also discards
  zero-guide cells.
- **SCS-403**: "the set of genes a promoter-specific screen can reach" against a
  line that says the authors "hypothesized" such targeting "might" exhibit
  promoter specificity.
- **PRO-434**: the AF2 domain's function is cited on L137 to another group's
  reference 48; the note flags two other borrowings and not this one.
- **PRO-433**: "with neither of the other two knockdowns changing AK2 at all"
  against "No changes in AK2 expression or isoform usage were observed".
- **SCS-395**: "systematically underestimates or misses" against "risk having
  their effects underestimated or missed entirely".
- **SCS-417**: "within a Euclidean distance of 0.73" where the line gives an
  equality.

## Note assertions verified against the documents

Four notes make factual claims about uncited lines, and all four check out,
which is worth recording because three such notes have been wrong before on this
book: SCS-401's pseudobulk BAM split, CAN-530's 415 luminal A and 192 luminal B
patients, CAN-540's "minimal effect" for TMIGD2, and SCS-412's results-side
statement at L128.

Arithmetic checked and correct: SCS-420's 4,932 plus 3,832 equals 8,764;
SCS-418's 394 plus 115 equals 509 with 305 correctly excluded; PRO-432's 197
plus 194 equals 391 against a denominator of 1,650 and not 3,414.

## Judgement, in the reviewer's words

The notes on this block are the best evidence-discipline seen in this project's
records: the four perturbation targets are distinguished precisely, every
percentage has its denominator named, and the three flagged ambiguities are all
disclosed rather than smoothed. The failure mode is uniform and single, **good
reasoning in the note and the claim written as if the note travelled with it.**
In eleven of the twenty-one defects the record's own note already contains the
correction. The writing pass will see the claim and the topic string and nothing
else. CAN-543 is the one place where the note was wrong too, and it was the only
record here that would have put a false statement about a source into the book.
