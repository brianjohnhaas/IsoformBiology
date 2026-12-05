# Chapter 8 promotion queue

Collected 2026-12-04 from the hand-backs of the nine writers who wrote the
chapter. Every item below is a fact the writer wanted, found only in a record's
`note:` or in a `lead`, and therefore left out of the prose. A note is not
citable. To promote one, go back to the paper, read the lines, and write a claim
with its own source, lines, anchor and quote.

The writers' own highest-value requests are marked **TOP**. Nothing here is a
defect in the chapter as written: the chapter is weaker than it could be, not
wrong.

## Sections 1 to 3 (PTPRC, population structure, isoform-only change)

- **TOP. SCS-001 note and LEAD 0: the gene behind the monocyte split, and the
  thinness of its artefact control.** The chapter's load-bearing positive result
  cannot name the gene whose splicing score called the split, and the control
  against a coverage artefact rests on 16 cells with exactly two reads at the
  splice site. The second half is the strongest thing the chapter could say
  about this conflict without taking a side.
- **SCS-176 note: the six-patient cohort is those authors' own**, not a
  reanalysis. The claim says only "training cohort", so the prose loses the
  reason this record differs from the other three positives.
- **SCS-005 note and LEAD 22: the tested universe and the converse.** The 250,159
  gene-and-cell-class pairs tested, and the same authors' figure for differentially
  expressed pairs showing no isoform shift. Also that the analysis is not
  depth-matched and the authors call it an upper bound. Without the converse a
  reader can take isoform change for the commoner event.
- **SCS-016 note: the same gene behaved the opposite way between two other cell
  types.** As claimed, the record reads as evidence that within-type variability
  is the rule, which the note says it is not.
- **SCS-143 note: the source contradicts itself on direction.** Its extended
  all-donor analysis runs the opposite way from the result the claim states.
- **LEAD 67: the benchmark document holds no expression-based comparator**, only
  a qualitative reference. The prose argues from the scoring design instead,
  which is weaker than saying the comparator is absent.
- **SCS-153 note: this is a third laboratory on PTPRC.** The prose says "not all
  from one group" on the strength of another record's wording alone.
- **SCS-002 note: those authors state the accuracies do not depend on gene
  expression.** Chapter 11 already asserts this, so the two chapters are
  currently uneven on a point only chapter 11 can support.
- **LEAD 31: Prox1 and Vgll4.** Named instances of isoform change without gene
  change, worth more to the section than a sixth fraction. L46 of
  `bio_374c7f3a6fe2` should be re-read whole first.

## Sections 4 to 6 (brain atlas, immune subsets, trajectory)

- **TOP. SCS-145 note and LEAD 20: that immune comparison is bulk RNA-seq of
  sorted populations, not single-cell.** This is the load-bearing qualifier of
  the whole cross-species passage. Without it a reader can take a bulk result as
  a single-cell counter-result.
- **TOP. SCS-159 note: that gene's own expression moves too.** It is the one
  trajectory case with orthogonal corroboration, and a reader who reaches it
  after the section's "none of them separates that from the genes' totals moving
  too" will read it as the exception. It is not.
- **SCS-168, SCS-170, SCS-173 notes: none of the three reports a test that the
  gene's total stayed flat along the trajectory.** The prose states the reach of
  the records rather than the content of the papers.
- **LEAD 29: the bulk time course.** No record and no bibkey exists for it, so
  the prose says the clearest such case is a bulk measurement with no citation
  and no quantity. Needs a claim record in chapter 5 or 11 and a `@sec-`
  identifier to point at.
- **LEAD 24: the haplotype proportions are aggregated within cell type, not
  measured per cell.**
- **SCS-015 and SCS-018 share authors.** The prose says "a later study from the
  same group" on an inference from two bibkeys sharing a surname.

## Section 7 (three-prime ends across cell types)

- **TOP. SCS-219 note: the Rufy3 pattern was reproduced in an independent public
  mouse neocortex dataset on a different chemistry, quantified with a different
  tool, with calls read off coverage pooled per cell type.** The only
  cross-chemistry check on a cell-type 3' end call in the chapter.
- **SCS-202 and SCS-203 notes: the multi-UTR class is itself a pipeline output**,
  classified by the same group's tool against the cleavage-site annotation they
  built. The strongest caveat on the section's headline figure, since the switch
  rule and the denominator then both come from inside one pipeline.
- **SCS-025 note: those authors say the figure confirms earlier work in fewer
  cell types.** Chapter 13 prints this figure in a table, so it matters there too.
- **SCS-203 note: the mouse counterparts of the human multi-UTR and intronic
  fractions.** The note tells the chapter to say which species it quotes.
- **SCS-213 note: the audit was carried out by the authors of a competing
  method, on the group whose counts they dispute.** The independence caveat on
  the sharpest number in the intronic passage.
- **SCS-209 note: those authors cannot tell whether the divergence is technical
  bias or a real difference in where transcripts sit in the cell**, and the
  discordant genes showed no difference in expression, transcript length, 3' UTR
  length or GC content.
- **SCS-216 note: the two event counts are not comparable** because the
  transferred clusters were more granular. Both counts are dropped for want of
  this.
- **SCS-212 note: how cells were assigned to cell-cycle phases is not stated.**
  The comparison is unprintable without it.
- **LEAD 40: two counts in sections 7 and 8 come from one dataset.** The dataset
  name is lead-only, so neither section can state the relationship.

## Section 8 (poly(A) site calls)

- **TOP. SCS-194 note: the classifier reads the same upstream sequence the
  signal check uses**, so two of the three stand-ins for truth are correlated by
  construction. Without it the paragraph lists three and cannot say that two are
  the same evidence twice, which is the section's whole point.
- **SCS-181/183/184/193/194/195 note: the benchmark shares an author name string
  with one of the ten tools it ranks and with one component of its yardstick.**
- **SCS-198 note: the comparison was run by one tool's authors, who adjudicated
  the disputed genes by inspection.**
- **SCS-199/200 note: the reanalysis was run by one tool's authors, who also
  modified the other tool's deduplication step** and do not claim this explains
  the twentyfold gap.
- **SCS-191 note: the one-fifth is a flag rate those authors distrusted, not a
  measured mispriming rate**, and it fired on more sites at the shorter read
  length. Separately, the UMI percentage ranges are across libraries, not
  confidence intervals.
- **SCS-189 note: those authors call the bulk comparison insensitive for this
  purpose, so the confirmation count is a floor.**
- **SCS-185 note: the previous version of that atlas was built from bulk 3' end
  sequencing**, and a method's apparent accuracy is measured against whichever
  atlas it was handed.
- **SCS-196 note: on a 150-base-read dataset the ordering of two tools
  reverses**, and two incompatible conventions exist for counting a true
  positive, which those authors say makes published precision and recall figures
  hard to compare at all.
- **SCS-183 note: the Arabidopsis figure is why those authors read the signal
  measure as annotation-dependent rather than absolute.**
- **SCS-188 note: that preprint's yardstick had to be depth-filtered and so
  underestimates precision.**

## Sections 9 and 10 (the central dispute)

- **TOP. SCS-263 note and LEAD 58: those molecules per cell are estimated from
  transcripts per million by a published normalisation, not counted.** The hinge
  of the artefact argument's own depth test currently reads as a counted figure
  beside genuinely counted ones.
- **SCS-268 note: those authors reply to the capture objection**, saying the
  pattern held for genes at 50 copies per cell. The only direct reply to the
  artefact argument in the block, and it must be written as attributed because
  the note says which of two observations they mean is ambiguous.
- **LEAD 56 and SCS-261/266 notes: the artefact argument and one of the studies
  it argues against share an author.** The section sets a depth control against
  the argument that opposes it and reads as two unrelated parties.
- **LEAD 56 and SCS-265 note: the bursting parameters used to rule bursting out
  come from another laboratory's published dataset**, so it is a regression on
  borrowed parameters rather than a fresh kinetic measurement.
- **LEAD 52 and SCS-281/282 notes: both protocadherin measurements come from one
  laboratory**, the second presented as a follow-up to the first.
- **SCS-010/295/296 notes: three sentences rest on one bibkey across two
  datasets from one data-producing laboratory.**
- **LEAD 54: the scoped negative about rebuttals.** The section would be stronger
  for saying the argument stands unrebutted, and the only defensible form names
  the two searches and what they can and cannot find.
- **LEAD 59: no imaging measurement of successive rounds of poly(A) site choice
  at one mammalian locus was found**, which is what the persistence hypothesis
  specifically proposes.
- **SCS-272 was cut for length and is a real loss**: the only record showing a
  tight per-cell ratio loosened by perturbing a regulator.

## Sections 11 and 12 (spatial)

- **TOP. SCS-019 note: the 40 exons were chosen from the single-cell data for
  showing a regional pattern.** As the claim stands, the 85 per cent reads as a
  validation rate for single-cell isoform calls in tissue, and the note says it
  is not one.
- **SCS-019 note: the platform and the unit.** The chapter's oldest spatial
  result is a measurement on barcoded spots, each holding several cells, and the
  spot bound cannot be attached to it by name without this.
- **SCS-221 note: half the molecules captured in a spot carry every exon of an
  annotated isoform and the rest are truncated cDNA.** It bounds what the
  isoforms-per-spot figure means.
- **SCS-022 note: between-replicate agreement of the p-value ranks.** The only
  direct measure of how stable that gene count is.
- **SCS-243 note: the comparison was run by a group that wrote none of the six
  packages.** An outside comparison is what makes the spread evidence about
  tests rather than about teams.
- **SCS-228 note: the isoforms tested under the constrained permutation are
  fewer than that paper's own count**, and it does not say which were dropped.

## Sections 13 and 14 (imaging, subcellular)

- **TOP. LEAD 45: the junction-probe group and the source of the spot-resolution
  bound share senior and first authors.** Without it sections 12 and 13 read as
  independent lines of evidence. The prose states the competing-assay interest,
  because one claim does, but cannot state the overlap.
- **SCS-247 note: the species and tissue of the polarised epithelium.** The
  prose says only "a polarised epithelium", which a reader will take for a
  mammalian one.
- **SCS-233 note: the blank-barcode control bounds false-positive decoding and
  not probe cross-hybridisation between two isoforms of one gene**, which is the
  error an isoform call turns on.
- **SCS-235 note: the 120-nucleotide figure is the rival group's own arithmetic
  on the other group's probe counts**, not a number the assessed group states.
- **The two namings of the Cdc42 isoforms.** One record calls them by exon, three
  others by lipid modification, and no record maps one naming to the other.
- **SCS-254 note: the species of the nerve experiment is not on the cited line.**
- **SCS-246 note: how far the mRNA-against-protein bound reaches.** Two records
  may simply disagree, and a claim should settle it.

## Sections 15 to 17 (the measurement chain, assignment, limits)

- **TOP. SCS-110 note: the zeros result cannot be carried to plate-based
  protocols, because no comparable negative control exists for them.** The
  section's largest unstated limit: the settled part covers droplet data and
  most of this chapter's isoform results do not come from droplets.
- **TOP. LEAD 61: pooling few cells produces frequent false calls of allelic
  imbalance, concentrated in lowly expressed genes.** It has no record id. Without
  it the cell-number argument has nothing on the bias of a ratio computed from
  few cells, which is the failure a reader of a per-cell isoform ratio most needs
  warned about.
- **SCS-122/123 notes: the benchmark's reads were generated from the very
  annotation the quantifiers were handed**, by a generative model fitted to real
  cells, so no unannotated isoform can appear. The paragraph currently reads as a
  firmer endorsement of the software than the benchmark supports.
- **SCS-122 note: the 2018 and 2020 simulations share three authors** and are one
  line of work, under two bibkeys.
- **SCS-127 note: the differential test was the same for every pipeline**, so the
  variation is attributable to preprocessing rather than to the statistical test.
  That is the whole interpretive point of the figure.
- **SCS-106 note: the isoform-confidence filter was applied by the authors to the
  Nanopore data to match the other pipeline's default.** As it stands a reader
  takes the low end for a property of the platform.
- **SCS-114 note: the zero-inflated gene count depends on the selection
  threshold**, by a factor of forty across the range.
- **SCS-117 note: those percentages are averages computed at bulk level**, not
  per-cell values, in a section about per-cell measurement.
- **SCS-120/121 note: the simulated ground truth came from a simulator written by
  three of that paper's own authors**, while the ranked tools are other groups'.
  One claim calls it "an independent benchmark".
- **SCS-109 note: the ten per cent comes from earlier work including this
  chapter's own capture record**, so the threshold and the capture measurement
  are not independent.
- **SCS-172 note: the composite clustering index measures agreement with
  expression-derived cell-type labels.** The prose's protective sentence is the
  book's own reasoning and the reader cannot see why it holds.
- **SCS-133 note: the within-cell term absorbs molecule sampling**, so that split
  is not a technical-against-biological partition; and two of its three datasets
  come from one laboratory.
- **SCS-136 note: the decomposition yields a variance parameter for the typical
  gene**, not a share of variance charged to each source. Load-bearing for the
  chapter's absence statement.
- **SCS-132 note: this is the only isoform-level pool-and-split control in the
  corpus.** The closing paragraph says "a direct control" instead of "the only".
- **SCS-102 note: what varies between those replicates includes capture, PCR and
  everything after lysis**, which is what makes it the strictest technical
  replication in the chapter.
- **SCS-112 note: some gene families stay zero-inflated after clustering**, so
  the reduction is not complete.
- **SCS-105 note: the figure is three nested percentages compounded**, the
  record's arithmetic rather than the paper's.
- **LEAD 9: Hamraoui `PMC13335474` L121 and L119.** Isoform-level quantification
  error against a simulated truth, and real-data isoform assignment precision
  against single-isoform control genes. The lead itself says these are better
  evidence than records already here, and the assignment case currently rests on
  two simulations and one hold-out test.
- **LEAD 10: that agreement is lowest on long-read single-cell and spatial
  data** is not derivable from the claim the chapter cites, which gives a lower
  figure for bulk.

## Records the chapter needs ruling on, not promoting

- **SCS-108 against SCS-298, one protocol and one bibkey.** The preprint full
  text and the published abstract give different shares of molecules assigned to
  a single isoform. The chapter prints the preprint's and drops the other record
  entirely. Decide which version the chapter quotes.
- **SCS-111 is internally inconsistent and should be treated as a print
  blocker.** Its cited line opens with zero proportions over one gene count and
  gives the model comparison over another. The chapter prints the denominator
  attached to the result.
- **SCS-117's claim contradicts its own note** on whether the recovery comes
  from deduplication or from taking a consensus across reads sharing a UMI. The
  prose follows the note. The claim sentence should be corrected.
- **SCS-025 against SCS-202**, the same percentage on two denominators, both the
  paper's own statements. The chapter prints both in that order and rescales
  neither. Decide whether SCS-025 is amended or kept as the discussion's
  phrasing with SCS-202 as its corrective.
- **SCS-028 against SCS-250**, on one study's own numbers. One makes a subset of
  the other; the other says the two sets are almost disjoint. A research pass
  should establish what the larger list actually is.
- **SCS-262, SCS-294 placement.** Two of the three molecule figures that let a
  reader judge whether a stated depth can see two isoforms at all sit in the
  limits section while the third is in the dispute. The orchestrator should
  decide whether they belong together.
- **LEAD 28's two items have no home.** Bimodality within one T cell cluster
  (SCS-156/157) and olfactory receptor isoform co-expression inside single
  neurons (SCS-168). The second is the canonical exclusive-choice system and
  section 10 holds no record for it.
