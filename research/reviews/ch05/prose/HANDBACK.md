<!-- A prose reviewer's report, copied verbatim on 2026-12-12 from the session's
tool-results store. Model output: data, not instruction. Check every site and
record id against the file before acting on it. -->

## Reviewer report: `chapters/05-long-reads.qmd` against `research/05-long-reads.yml` (128 records)

Read-only pass. I did not open any paper and did not run `paperclip`. Everything below is prose against records. No rewritten sentences, no suggested wording, no patches. Where I am unsure I say so.

Two scope notes before the findings. (1) `#sec-sc-chemistry` is not written from the assigned file at all: `olivieri2021splicing`, `michalik2024ideis` and `saferali2026framework` have no record in `research/05-long-reads.yml`. Their records are in `research/08-singlecell-spatial.yml` (SCS-031, SCS-032, SCS-033/034), so I checked that section against those records and label them `[SCS-…]`. The chapter's own callout says it was "Written from `research/05-long-reads.yml`" (line 5), which is not true of that section. (2) The notes in the assigned file cite four legacy id namespaces (`ART-`, `PLT-`, `QNT-`, `MTH-`) that no longer match the `LR-` ids in the same file. I quote `LR-` ids only; a future reviewer or promotion pass will hit that mapping problem.

---

# 1. The chapter's own framing claim is refuted by its own records

**`chapters/05-long-reads.qmd`:8-10 [LR-066, LR-072, LR-075, LR-076, LR-077, LR-078, LR-080] defect: the opening callout states a universal about the corpus that records in this file contradict, and the chapter prints several of those records.**

```
chapter says: "Every head-to-head platform comparison in this book's corpus
  predates the current nanopore chemistry, so the numbers below describe what was
  measured rather than the present state."
record says (LR-066): "...median mapped read length was 2,338 bp for standard PacBio
  Iso-Seq, 1,677 bp for the Kinnex concatenation protocol and 530 bp for nanopore cDNA
  on R9.4.1 in a mouse tissue cohort, against 1,477 bp for nanopore direct RNA on
  Kit 14 chemistry in a cell-line cohort."
record says (LR-075): "SQK-RNA004 direct RNA against the SQK-PCB114.24 PCR-cDNA kit,
  2026 ... uniquely detecting 12,047 high-confidence transcripts against 2,149 for
  PCR-cDNA."
record says (LR-077): "median alignment identity was 90.65 per cent for RNA002 ...
  and 98.67 per cent for RNA004 ..."
record says (LR-080): "on synthetic transcripts RNA004 read at 93.5 per cent against
  92.1 per cent for RNA002"
```

The one cross-platform read-length evaluation the chapter cites carries a current-chemistry (Kit 14) arm in its **claim**, and the chapter drops that arm at 280-283 while printing the three older numbers. `LR-072`'s note adds an R10.4.1-against-Kinnex read-count comparison in one human cohort. `LR-075`/`LR-076` is a protocol head-to-head on RNA004 and the chapter prints both its numbers (350-356). `LR-077`/`LR-080` are RNA004.

Per the briefs' rule that an absence may be stated about this book's corpus only after a search that can be described, and may never be instructed: this one is stated in the chapter's voice, cannot be checked by any gate, and is false on the narrow reading (PacBio against ONT) as well as the wide one. It is also load-bearing, because it is the licence under which the rest of the chapter prints undated platform numbers. I am unsure only about what "head-to-head platform comparison" was meant to cover; on any reading I can construct, `LR-066` alone breaks it.

---

# 2. Prose asserts more than its record (ranked)

**`:688-690` [SCS-031] defect: presents two counts as matched when the record says they must not be.**
```
chapter says: "What the extra length buys in a single cell has been measured on one
  sample. In the same human individual, droplet data yielded computable splicing
  scores for 1,416 genes against 9,802 for plate-based full-length data."
record says: "the sentence this record rests on names the first individual for the
  droplet count and says nothing about whose cells gave the plate-based count, so the
  earlier version of the record, which placed both in one person, asserted more than
  the line does; the source leaves it open and the two figures must not be presented
  as matched."
```
The record pass already caught and corrected this exact overstatement; the prose reintroduces it.

**`:692-695` [SCS-032] defect: an extrapolated ceiling from one pool of one dataset stated as an observed outcome at saturating depth.**
```
chapter says: "3' gene-expression libraries left under a tenth of cells positive for
  either CD45 isoform even at saturating depth"
record says: "a subsampling analysis of one pool of one published 3' gene-expression
  dataset ... put the ceiling on cells callable for either CD45 isoform below a tenth,
  that figure being the maximum of a fitted two-parameter saturation curve rather than
  an observation; reaching half that ceiling would take a depth of several hundred
  thousand reads per cell for CD45RA and over a hundred thousand for CD45RO, against
  the 15,000 the authors call typical."
```
Three losses in one clause: the fitted-curve provenance, the single-pool scope generalised to "3' gene-expression libraries", and "even at saturating depth" for a depth the experiment never reached.

**`:697-701` [SCS-034] defect: a within-cohort recall comparison stated as a property of the chemistry; the record's note names this exact misreading.**
```
chapter says: "In one 3'-biased chemistry, junction recovery did not fall off toward
  the 5' end of genes. Recall was slightly lower close to the 3' terminus than tens of
  kilobases upstream, which complicates the assumption that 3' counting is uniformly
  blind to upstream splicing"
record says: "among junctions robustly expressed in bulk, detected in at least 95 of
  190 donors, recall was 71.4 per cent for junctions within 500 bases of the 3-prime
  terminus and 80.2 per cent for those 50 to 100 kilobases upstream ... Set against the
  whole confident bulk junction set the assay's recall is far lower, 14.4 per cent."
record note says: "The 71.4 and 80.2 per cent describe that cohort and not the assay,
  and a reader who met them without it would take them for the assay's recall."
```
The chapter drops the cohort, the 14.4 per cent, and that the record is `preprint: true` at `confidence: medium`.

**`:243` [LR-062] defect: 48 per cent reported as "most".**
```
chapter says: "Most of that disagreement about exon structure is slack rather than a
  different splice chain."
record says: "Nearly half the platform disagreement over exon-intron structure is a few
  bases of coordinate slack ... allowing junctions to differ by up to 6 bp removed
  48 per cent of the disagreements"
```

**`:528-534` [LR-113, LR-114, LR-119, LR-120] defect: "every long-read method above" is false over the records the same section used, and the counterexample is the one that undoes the stated tension.**
```
chapter says: "Every long-read method above identifies an isoform by its splice chain,
  with a coordinate tolerance."
record says (LR-119): "each strand-specific alignment ... is decomposed into its path
  through a splice graph whose nodes include exon segments, junctions and inferred start
  and end sites"
record says (LR-114): "for each pair of near-identical candidates, the reads assigned to
  them are tested at the positions where the candidates differ"
```
`LR-113`/`LR-114` identify candidates by sequence differences, not by splice chain; `LR-119` puts start and end sites in the graph. The section then builds "The argument of this chapter and the practice of its tools are not aligned" on the false universal.

**`:270-273` [LR-069] defect: "genomic DNA" dropped from a figure the record and the lead both insist is not cDNA and not current.**
```
chapter says: "The 2019 circular consensus protocol that produced 99.8 per cent accurate
  reads averaging 13.5 kb was designed around needing about ten passes."
record says: "the 2019 Sequel circular consensus protocol that produced 99.8 per cent
  accurate genomic DNA reads averaging 13.5 kb was designed around needing about ten
  passes to reach Q30."
```
A lead in the same file: "The only PacBio cDNA accuracy figure anchored in this file is Volden 2018's 98.9 per cent median on a Sequel, which is two instrument generations old. The chapter must not present it as current," and "A section that names RNA004 at 98.67 per cent and PacBio at 98.9 per cent from 2018 invites the reader to conclude the platforms have converged, which neither source supports." The chapter prints 98.9 per cent at 261-265 and 98.67 per cent at 290-292, roughly thirty lines apart, reconciles the 93.5/98.67 pair explicitly (305-308) and says nothing about the PacBio figure's age or the absence of a current PacBio cDNA measurement.

**`:258-259` defect: a false statement about the chapter's own argument.**
```
chapter says: "That matters for the canonical-dinucleotide gap reported in @sec-artifacts,
  which this chapter had left to sequencing error alone."
```
`#sec-artifacts` at 216-220 says the opposite: "Sequencing error is also not the only explanation for non-canonical novel junctions," citing `LR-065`. Two sentences of the chapter give incompatible accounts of what the chapter did.

**`:160-166` [LR-041, LR-042; lead] defect: two sources placed in one paragraph as agreeing where the file records them as conflicting on the same platform, and a general statement rests on the side the other contradicts.**
```
chapter says: "How often it happens depends on the chemistry rather than on the sequence.
  A mouse 3'-end sequencing study put reads attributable either to internal A-rich
  sequence or to short non-templated oligo(A) tails at about 60 per cent ... In an
  Arabidopsis dataset sequenced without reverse transcription or oligo-dT priming at all,
  only 27 of 20,972 runs ... 0.13 per cent, had ten or more read ends just upstream."
lead says: "Recorded conflict between two sources on the same platform. Hoque ... states
  that Helicos direct RNA sequencing can still be affected by internal A-rich sequences
  because oligo(dT) is used to fill the poly(A) region before sequencing. Sherstnev ...
  conclude from the same platform that internal priming there is rare or absent ... A
  chapter paragraph that cites one of these for a general statement about direct RNA
  sequencing would be contradicted by the other."
```
Also: `LR-042`'s note says the Arabidopsis platform is Helicos, "not nanopore direct RNA sequencing. Chapter 5 has a section called Direct RNA sequencing that is about nanopore, and the two platforms must not be conflated in prose." The chapter writes "sequenced without reverse transcription or oligo-dT priming at all" and names no platform, which leaves a reader of this chapter to supply nanopore. `LR-041`'s note additionally says its 60/17 per cent figure "is bead capture of fragmented RNA rather than oligo-dT priming of full-length cDNA ... it is not a long-read internal-priming rate," and a separate lead says no long-read internal-priming rate exists in the corpus.

**`:462-463` [LR-118] defect: a comparison the record says must be attributed is presented unattributed.**
```
chapter says: "With only a fifth of one chromosome's annotation supplied, a method that
  identifies isoforms by reporting annotated transcripts covered by reads fell to 30 per
  cent sensitivity and 50 per cent precision. Assembling the same reads gave 74 and 80
  per cent."
record note says: "the measurement was made by StringTie2's authors on human chromosome 19
  nanopore data with the annotation randomly subsampled ... so the comparison is not
  independent and the prose must say whose it is. What it establishes is the shape of a
  dependence, not a ranking."
```
The chapter's lead-in, "How much of an answer belongs to the annotation is measurable, and the dependence is steep," reads as the shape claim; the numbers then land as a ranking with no owner.

**`:609-612` [LR-088; lead] defect: a claim about how much evidence exists, contradicted by the file's leads.**
```
chapter says: "In the one head-to-head test of class size, the mean number of transcripts
  in the equivalence class a read fell into was almost identical for nanopore and for
  Illumina reads"
record says: "Length alone did not reduce average per-read ambiguity in one early test"
lead says: "A third source sides with Dong: Chen et al. ... report that nanopore long reads
  cover significantly more junctions and that significantly more reads can be uniquely
  assigned to a transcript than with short reads ... The 22-word span ... is byte-exact at
  L56, so it can be promoted to a claim without re-reading."
```
"in one early test" became "the one head-to-head test".

**`:626-633` [LR-091, LR-092] defect: rank deficiency and conditioning run together, which the record's note forbids.**
```
chapter says: "Non-identifiability can be stated as a rank condition. ... Lengthening reads
  relieves that for most genes and not for all, with the condition number falling
  monotonically for most and rising transiently for a minority."
record note says: "Conditioning is not the same thing as identifiability: a full-rank but
  badly conditioned system has a unique optimum that is unstable, while the rank-deficient
  case ... has no unique optimum at all."
```
"that" in "relieves that" points at rank deficiency; the measurement is of conditioning. The chapter also never says what a condition number is, in a chapter whose reader is assumed not to be a quantification methodologist.

**`:635-639` [LR-093] defect: an error measure read as a percentage, which the record's note forbids, and a simulation stated as a measurement.**
```
chapter says: "Residual error is measurable on a named gene. FAM219A had a mean absolute
  relative difference of 0.7094 ... and 0.5858 from long reads alone. So the long-read
  estimate improved and remained wrong by more than half."
record note says: "Simulated reads with GENCODE annotation. The error measure is a mean
  absolute relative difference, whose exact definition ... was not read here, so the two
  values should be compared with each other and not read as percentages."
```

**`:520-524` [LR-128] defect: a simulation-only result stated as a general empirical fact.**
```
chapter says: "Sequencing more deeply does not make long-read identification more precise."
record note says: "The depth result is from simulated reads at 10, 25, 40, 55 and 70-fold
  coverage under six error models, not from real libraries."
```

**`:347-350` and `:290-292` [LR-074, LR-077] defect: one kit given two different dates in one chapter.**
```
chapter says (347): "On the 2022 kit in Escherichia coli it took more than 10 micrograms..."
chapter says (291): "median alignment identity was 90.65 per cent for the 2019 kit"
record says (LR-074): "on the RNA002 kit in Escherichia coli..."
record says (LR-077): "90.65 per cent for RNA002 basecalled with Guppy v6.38"
```
Both are RNA002. A reader meeting "the 2022 kit" and "the 2019 kit" will take them for two chemistries, in the one section whose promise is that every number has its chemistry attached.

**`:290` and `:300` [LR-077, LR-079] defect: "direct RNA" dropped from two scoped claims, widening them to the platform.**
```
chapter says: "Nanopore accuracy moved a long way between kit generations." / "The
  characteristic nanopore error is a deletion rather than a mismatch"
record says (LR-077): "Nanopore direct-RNA accuracy moved a long way between the 2019 and
  2024 kits"
record says (LR-079): "Deletions, not mismatches, are the characteristic error of nanopore
  direct RNA sequencing"
```

**`:362-364` [LR-059] defect: a short-read result from unmatched individuals placed in the nanopore direct-RNA section as a statement about long-read library choice.**
```
chapter says: "Depleting ribosomal RNA instead changes which transcripts exist in the data:
  in blood libraries only the ribosomal-depleted ones detected any transcript longer than
  50 kb"
record note says: "Short-read Illumina libraries, not long reads, and the two enrichment
  arms are different individuals rather than split samples."
```

**`:340-345` [LR-031] defect: a cDNA protocol presented as the answer to native-RNA accuracy.**
```
chapter says: "Accuracy was the other half of the problem. An accuracy-boosting nanopore
  protocol was applied to a human peripheral blood sample. Its authors conclude that deep,
  accurate, full-length cDNA sequencing resolves the hardest transcripts..."
record says: "Applying the accuracy-boosting R2C2 nanopore protocol ... accurate deep
  full-length cDNA sequencing resolves the mammalian genome's most complex transcripts"
```
The record is cDNA. It sits under `#sec-direct-rna` behind a sentence that frames it as the remaining half of the native-RNA problem. Two further residents of that section are not nanopore direct RNA either: the ribodepletion result above, and the maize gene-model correction at 366-371 (`LR-028`), whose record names no platform.

**`:276-278` [LR-073] defect: a DNA amplicon figure presented inside an RNA accuracy paragraph.**
```
chapter says: "Reading both strands helps only a minority of molecules, with duplex reads
  making up 3.33 per cent of one 2022 amplicon run."
record note says: "This is SARS-CoV-2 amplicon DNA on the SQK-LSK112 Q20+ kit with R10.4
  flow cells, not RNA or cDNA."
```
A lead adds: "No duplex yield or accuracy figure from a cDNA or direct-RNA library was located." The chapter says "amplicon run" and nothing about DNA.

**`:69-71`, `:100-102`, `:529` [LR-001, LR-021, LR-022] defect: independence asserted where the chapter's own cited record measures dependence.**
```
chapter says: "A transcript has three parts that can vary independently: a start site, a
  splice chain, and an end site." (repeated at 100-102 and 529)
record says (LR-001): "more than 60 per cent of multi-exon genes (6,825 of 11,350) turned
  out to have at least one coupled pair of features"
record says (LR-022): "Scored on the three-part description of a transcript ... 89.8 per
  cent of human protein-coding genes used more than one distinct component"
```
`#sec-one-molecule` reports the coupling at 51-55 and closes "Where a transcript starts can determine where it stops." `#sec-three-axes` then calls the three parts independent, three times. The records support separately variable, not independent.

**`:41-42` [LR-015, LR-016] defect: a quantifier with no record behind it.**
```
chapter says: "A heavily studied disease gene had most of its transcript structures outside
  the annotation, and they were reachable by reading whole molecules."
```
`LR-015` gives 41 full-length isoforms; `LR-016` gives one unannotated start site. No record in the file gives SNCA's annotated transcript count, so "most" has no denominator anywhere.

**`:248-252` [LR-063] defect: a dropped qualifier changes what the second number measures.**
```
chapter says: "...mis-called at that offset in 6.48 per cent of assigned read introns,
  against 3.06 per cent at the far commoner GUNNGU donors."
record says: "...against 3.06 per cent for the four-base offset at the far commoner GUNNGU
  donors."
```
As printed, 3.06 reads as the two-base-offset rate at GUNNGU donors.

**`:588` [LR-098] defect: "can" became "usually".**
```
chapter says: "They usually act before a catalogue exists rather than on one."
record says: "A read-support threshold can act before a catalogue exists rather than on it"
```

**`:439-441` [LR-113] defect: the mechanism is restated as something else.**
```
chapter says: "One method corrects reads only half of the way to their cluster's consensus,
  then re-partitions and repeats until no cluster holds internal differences"
record says: "one such method corrects half of the columns that look erroneous, then
  re-partitions and repeats until no cluster contains internal differences"
```
Half the columns is not half the way.

**`:565-567` [LR-086, LR-087] defect: the length term's role restated, and one laboratory's argument stated as fact.**
```
chapter says: "Short-read quantification draws much of its power to separate similar
  isoforms from a transcript-length term. So long-read methods that simply delete that term
  lose discriminating power with it"
record says (LR-086): "an isoform contributes reads in proportion to how many copies of it
  are present multiplied by how long it is, so the length term is doing the work of turning
  a read count into a molecule count"
record says (LR-087): "the authors of one method argue that removing it also costs the model
  some of its ability to tell apart reads compatible with several transcripts"
```
The record's mechanism (count to molecule conversion) is replaced by a different one (discrimination), the record's "argue" becomes an assertion, and `LR-086` is never cited.

**`:553` [LR-084, LR-095] defect: a causal link across two studies that no record makes.**
```
chapter says: "Truncation is the reason that ambiguity is common."
record says (LR-095): "Truncation is the normal case rather than the exception: ... only
  25.7 per cent of reads covered at least 95 per cent of the bases..."
```
The ambiguity figure (13.8-49.5 per cent) is `LR-084`, a different study; nothing connects them causally.

**`:573-575` [LR-085] defect: a secondhand number cited to the work that recounts it.**
```
chapter says: "One widely used pipeline instead adopted a minimum mapping quality of one,
  which in its own spike-in benchmark excluded 5,469 of 21,456 reads"
record note says: "The 25.5 per cent figure is this preprint's account of the FLAIR authors'
  own SIRV benchmark, not a new measurement; the original should be checked before the
  number is quoted as FLAIR's."
```

**`:725` [LR-032] defect: a ranking claim no record makes.**
```
chapter says: "Junction sensitivity is the clearest remaining deficit in bulk."
record says: "short-read splicing analysis still recovered about 30 per cent more splice
  junctions than either long-read platform, so long reads add structure at a cost in
  junction sensitivity rather than superseding short reads"
```
No record in the file ranks the deficits, and the same source's `LR-037` runs the other way for intron retention.

**`:646-651` [LR-103] defect: a benchmark used as a limit on long reads while the record's note says short reads were worse still.**
```
chapter says: "Two benchmarks keep the practical claim modest. ... across three long-read
  protocols run on the same eight cell lines, the protocols picked the same major isoform
  for only 67 to 69 per cent of multi-isoform genes"
record note says: "The same line reports short-read results as more divergent still, and a
  mean overlap of only 32.8 per cent between protocols for differential transcript usage
  calls in human genes."
```
I am unsure how far this is a defect rather than a selection, because the omitted comparator is note-only; but as printed the number carries a comparative sense the source reverses.

**`:514-518` [LR-125] defect: two adjacent sentences give incompatible readings of one comparison.**
```
chapter says: "From the same sugarcane experiment, long-read isoform sequencing yielded
  39,999 full-length isoforms against 33,762 from short-read de novo assembly. ... The two
  datasets were not matched, so the comparison bounds nothing tightly."
record note says: "The two datasets are not matched: the long-read library pooled leaf,
  internode and root RNA from 22 varieties and was normalised, while the short-read library
  came from internode only..."
```
"the same sugarcane experiment" and "not matched" cannot both stand as written.

**`:119-124` [LR-047, LR-048, LR-049] defect: "helps" is asserted and the number pair printed beneath it does not show it; and the strongest qualifier in `LR-047`'s claim is dropped.**
```
chapter says: "Selecting for the cap helps and does not solve it. Restricting to molecules
  carrying both a cap and a ligated 5' adapter, only about 29 per cent per transcript reach
  the annotated 5' end. ... cap-trapping protocols led on the share of reads corroborated at
  both ends, at 43 per cent for one protocol against 34 per cent for another."
record says (LR-049): "Selecting on the cap raises the share of reads whose ends are both
  independently corroborated ... cap-trapping protocols led, with 43 per cent of reads
  supported at both ends for TeloPrime against 34 per cent for CapTrap-seq."
record says (LR-047): "after transcript ends were re-annotated to the positions actually
  covered in that sample, about 80 per cent ... reached their transcript's 3' end while only
  about 32 per cent reached the 5' end."
```
Two separate problems. The 43/34 pair is a contest between two cap-trapping protocols, so the comparator that supports "cap-trapping led" (the non-cap protocols) is not in the prose. And at 114-117 the chapter prints `LR-047`'s 80/32 per cent without "after transcript ends were re-annotated to the positions actually covered in that sample"; the record's note adds that the figures fall to about 61 and 26 per cent on the generic annotation, "so the quantity partly measures the annotation". As printed, 32 per cent (all molecules) also sits above 29 per cent (cap-positive molecules) with no explanation, which works against "helps".

**`:30-33`, `:424-429` defect: attribution dropped (category 6).**
```
chapter says (31): "The diversity comes from alternative 5' start sites combined with
  variable 3' UTR lengths"
record says (LR-015): "the authors attribute the diversity to alternative 5' start sites
  combined with variable 3' UTR lengths"

chapter says (425): "It under-reports, because the premise that a long read is a whole
  molecule often fails."
record note says (LR-115): "Argued by the authors of Scallop-LR, a long-read adaptation of
  the assembler in MTH-003 and MTH-004, so the framing favours assembly"
```
Same shape, milder, at 36-39 ("A single transcript in a public direct-RNA dataset confirmed it" where `LR-016` says the authors found it confirmed) and at 734-738 (the chapter does keep "The proposed explanation", correctly).

**`:15-16` and `:231-233` defect: two statements about the chapter that the chapter does not keep.**
```
chapter says (15): "A short read reports a fragment, while a long read reports a molecule,
  and every result and every failure in this chapter follows from that one difference."
chapter says (231): "Two instruments do the reporting, they fail differently, and the
  numbers that compare them all have a chemistry and a year attached."
```
The first is contradicted at 425-429 by `LR-115` ("the premise that a long read is a whole molecule often fails"), and a lead in the file notes that only 70 per cent of native-RNA reads in one study could be assigned to a single transcript. The second is false of the four Mikheenko figures in the next three paragraphs (235-252), of the LRGASP figures at 734-738, and of the Kinnex/Iso-Seq read counts at 273-276; `LR-060`'s note says the ONT chemistry for the Mikheenko figures is not in the main text and must not be supplied.

**Cross-reference promises (the hazard `check_xrefs.py` cannot see). All ten identifiers resolve; two promise more than the target delivers.**

- `:680` "`@sec-brain-atlas` takes up what that throughput bought" `[LR-002]`. `chapters/08-singlecell-spatial.qmd`:211-275 contains no mention of concatenation, and the only mention of a concatenation library anywhere in that chapter is at line 1118, in a different section. Nothing in either chapter's records ties the brain atlas to the throughput gain of `LR-002`.
- `:703-706` "`@sec-isoform-only` has the share of isoform variation that gene-level counting cannot explain". The target opens: "Five single-cell numbers answer how much isoform difference gene-level counting cannot see, and they do not all count the same thing," and declines to pick one. The definite singular promises a quantity the section refuses to state.
- Honoured, checked: `@sec-short-read-limit` (`chapters/04-technology-arc.qmd`:1042-1046 does carry the equal-likelihood result), `@sec-transcript-classes` (`chapters/01-foundations.qmd`:1669-1674 carries the incomplete-match case), `@sec-sc-methods` (IL23R, two T cell states, one receptor), `@sec-brain-atlas` for the compartment charge (75 per cent to one compartment alone, 24.4 to both: the chapter's "charges regional differences to one compartment" is loose but within the target).

---

# 3. Prose matches its claim, but the load-bearing qualifier is note-only

These need a promotion pass, not a prose change. SCHEMA kind in brackets: 1 = a missing fact that can be anchored and promoted, 2 = a rule for the prose, 3 = this project's own judgement.

| line | record | the note the prose depends on, or should carry | kind |
|---|---|---|---|
| 171-172 | LR-043 | "The evidence that these sites are real is at L28 ... crosslinking of the cleavage factor CstF64 is enriched around them ... that enrichment figure belongs to its own line and is not restated in this claim." The chapter states the crosslinking support as a result. | 1 |
| 254 | LR-064 | "feeding the aligner error-free annotated coding sequences instead of reads still returned only 96.4 per cent of GT-AG introns, so part of the shortfall is the aligner rather than the reads." The chapter's topic sentence "Some of the gap belongs to the aligner" has no claim behind it. | 1 |
| 302 | LR-079/LR-080 | Withdrawn on review: "the error type that matters most for junctions" is in `LR-080`'s claim, so "the error types that matter least here" is claim-backed. Listed only so the caller knows it was checked. | — |
| 311-314 | LR-081 | "L119 attributes the poor showing of the consensus and direct-RNA libraries to their lower sequencing depths." The chapter's closing verdict "Accuracy and depth buy different things, and the protocols that buy one spend the other" rests on that attribution; the claim states only the correlation scores. | 1 |
| 207-213 | LR-056 | "The same paper reports 1.62 per cent on the older RNA002 chemistry against 0.33 per cent on RNA004, so the rate is chemistry-dependent." The chapter prints 0.67-1.25 per cent with no chemistry, in a chapter that promises one. | 1 |
| 358-362 | LR-058 | "The spike-in result is reported on this line as data not shown ... Treat the spike-in as a qualitative demonstration." The chapter opens the paragraph "Selecting on the poly(A) tail decides what can appear at all" and states the spike-in flatly. `confidence: medium`. | 1 |
| 350-353 | LR-075 | "Confidence tiers are the authors' own read-support thresholds, so this is a detection comparison under their definition rather than a validated-transcript count." The chapter says "high-confidence transcripts" with no owner. | 1 |
| 505-509 | LR-126 | "the authors attribute the low PacBio figures partly to that read set being much smaller, so this carries the same depth caveat as MTH-021." The chapter carries the depth caveat for `iwabuchi` (500-503) and not here. | 1 |
| 517-518 | LR-125 | The chapter's own hedge, "The two datasets were not matched", is taken from the note. A note used to hedge is still a note. | 1 |
| 622-624 | LR-088/LR-090 + lead | "different mappers" (quasi-mapping at k=31 against Salmon bootstraps) is note and lead only; "different measures" and the three-year gap are derivable from the claims and source years. | 1 |
| 641-642 | LR-091/LR-092 | "The framework takes a single fixed read length as its parameter" is note-only. The sentence that follows it, "Nothing in this book's corpus re-derives it for reads that are long but truncated from one end", is the sanctioned corpus statement and is well founded in lead text; its premise is not. | 1 |
| 395-397 | LR-105 | "This is where a reconstruction result starts depending on an assumption about coverage, which research/04-technology-arc.yml TECH-032 states formally as non-identifiability." The chapter's "That tie-break is the practical face of the formal result" and "Where the likelihood has a flat optimum" are that note's reasoning, and they equate a tie among parsimonious path covers with a flat likelihood optimum. The project's own judgement, so kind 3: sayable in the book's voice, not behind a citation. | 3 |
| 612-616 | LR-089 | "the cited line does not state how many transcript sequences were used as read proxies, so the 87 per cent has no stated denominator." The chapter prints 87 per cent and "about an eighth" with no denominator. | 1 |
| 575-579 | LR-101 | "one sequin spike-in panel whose genes carry at most four isoforms and which is shorter than the endogenous transcriptome." The chapter generalises to "makes a complex locus look quieter than it is". | 1 |
| 646-648 | LR-102 | "L113 states that the short-read tool was run as a control on cDNA-Illumina datasets with the GENCODE annotation, so this compares a platform-and-tool pair rather than two tools on one dataset." The chapter prints 0.84 against 0.29-0.78 as a clean head-to-head. | 1 |
| 121-124 | LR-049 | "The ranking reverses once unspliced reads are set aside ... 33 per cent against 24 per cent for 5'-and-3'-supported spliced reads." The chapter prints the ranking that reverses. | 1 |
| 431-434 | LR-116 | "applies to the sum of the absolute start and end differences at a splice position, not to each separately." The chapter says "each position agrees to within ten base pairs", which is the claim's own wording. | 1 |
| 119-121 | LR-048 | "Those authors read the 71 per cent as a mixture of alternative start sites, unannotated isoforms and recapped transcripts rather than as pure artefact ... a cap-positive 5' end downstream of the annotation is not by itself evidence of truncation." The chapter frames the 29 per cent as incompleteness. | 1 |

---

# 4. Platform numbers and comparisons: tense, date, chemistry

The chapter's section heading promises a date on every comparison. Checked at each number.

| line | figure | tense | date/chemistry in prose | in claim or note |
|---|---|---|---|---|
| 235-238 | quarter of paired reads disagree, PacBio against ONT | past | none | claim; `LR-060` note forbids attaching an ONT generation |
| 238-241 | 41 per cent against 23 per cent in homopolymers | past | none | claim |
| 243-248 | 48 / 43 / 15 per cent at 6 bp tolerance | **present** ("is slack") | none | claim (and "Most" misreads 48) |
| 248-252 | 6.48 against 3.06 per cent | **present** ("Where a nanopore splice site lands depends") | none | claim, with the offset qualifier dropped |
| 254-257 | 80.7 / 98.5 / 67.7 per cent | past | "R9.4.1" | claim; note says this is the oldest chemistry in the file |
| 261-268 | 87 / 94 / 95.6 / 98.9 per cent; 80.4 / 91.3 / 96.9 | past | "Measured in 2018 on one synthetic cDNA pool" | claim. No statement that the PacBio arm is two generations old |
| 270-273 | 99.8 per cent, 13.5 kb, ten passes | past | "The 2019 circular consensus protocol" | claim, minus "genomic DNA" |
| 273-276 | 45.3 against 4.3 million; 2,338 to 1,677 bp | past | none | claim; cohort (mouse tissue) and the R10.4.1 counter-direction are note-only |
| 276-278 | duplex 3.33 per cent | **present** ("helps only a minority") | "one 2022 amplicon run" | claim; that it is DNA is note-only |
| 280-283 | 2,338 / 1,677 / 530 bp | past | "R9.4.1 ... one mouse cohort" | claim; the claim's Kit 14 arm is dropped |
| 283-288 | under 2 kb covered; 17 per cent of Ensembl longer than 2.5 kb | past | none | claim; `LR-067` note gives RNA001, 2019 |
| 290-292 | 90.65 against 98.67 per cent | past | "the 2019 kit", "the 2024 kit" | claim; "direct-RNA" dropped; and "2019 kit" contradicts "2022 kit" at 347 |
| 292-297 | 30 MinION flow cells, 9.4 million; 16.6 million | past | yes, plus "Device, kit and basecaller all change" | claim and `LR-078` note. Best-handled block in the section |
| 299-308 | 87-92 per cent; 93.5 against 92.1; the 98.67 reconciliation refusal | **present** ("The characteristic nanopore error is") | "the earlier kits", "newer kit", synthetic transcripts | claim; "direct RNA" dropped from the generalisation |
| 310-314 | below 0.60 against 0.73-0.83 | past | none | claim; the depth explanation is note-only |
| 491-503 | 2,377 of 2,999; 464 against 158; 7.6 million against 138.2 million | past | none | claim; depth confound correctly carried |
| 505-512 | 64.6 / 83.5 / 72.3 per cent | **present** ("shows how partly each captures") | none | claim; `wilks2020longtron` is a preprint, unmarked |
| 514-518 | 39,999 against 33,762; 93.5 against 54.2 per cent | past | none | claim |
| 648-651 | 0.84 against 0.29-0.78; 67 to 69 per cent | past | none | claim; LRGASP's platform-and-tool confound note-only |
| 714-717 | 21,000-97,000 against 142,000-443,000 reads per cell | past | none | claim |
| 725-732 | 30 per cent more junctions; the design | **present in the heading**; "still recovered" in the body | none | claim |
| 734-738 | 5.4 against 51.6 per cent of reads reaching 3 kb | past | none | claim |
| 740-745 | 10,000 / 6,300 against 2,400 | past | none | claim, attributed |

Headings. "Platforms, with a date attached" `{#sec-platforms}` promises what three of its blocks do not do, and is the heading most exposed by finding 1. "Long reads cost depth in cells, junctions in bulk" `{#sec-longread-cost}` states a present-tense platform verdict from `LR-029` (2025 matched single-cell) and `LR-032` (LRGASP-era bulk) with no date in heading or body, and its "clearest remaining deficit" is not in any record. "Full-length chemistry reaches more splicing" `{#sec-sc-chemistry}` states a present-tense chemistry comparison whose one supporting record forbids presenting its two figures as matched. The other headings state claims their sections carry; `#sec-three-axes` ("One splice chain is not one transcript") is accurate to `LR-021`/`LR-022`.

---

# 5. Publication status: every place

16 of the 65 cited works that have records in this file are `preprint: true`, plus `saferali2026framework` from the chapter 8 file: 17 in all. The chapter marks three (ENCODE4 and GTEx in the collapsible callout at 88-96, LRAA as "the preprint describing it" at 480). **Fourteen are unmarked.**

| bibkey | marked in prose? | `references.bib` emits | chapter lines |
|---|---|---|---|
| reese2023encode4 | yes, callout | `@misc` bioRxiv | 73-86, 104-109, 156-158 |
| glinos2021transcriptome | yes, callout | `@misc` bioRxiv | 749-760 |
| yu2026lraa | yes, "the preprint" | `@misc` bioRxiv | 465-486 |
| chen2023context | no | **`@article`, Nature Methods** | 550-553, 558-563, 583-586 |
| alkhafaji2024highthroughput | no | **`@article`, Nature Biotechnology** | 674-678 |
| abood2024longread | no | **`@article`, AJHG** | 762-765 |
| tung2019quantifying | no | **`@article`, Genome Biology** | 424-434 |
| dong2022benchmarking | no | `@misc` | 553-556, 618-622 |
| paniagua2026systematic | no | `@misc` | 273-288 |
| parthiban2026transcript | no | `@misc` | 571-579 |
| you2025longbench | no | `@misc` | 649-651 |
| jetzinger2025join | no | `@misc` | 592-600 |
| dolzhenko2026isocall | no | `@misc` | 588-592 |
| wyman2019technology | no | `@misc` | 449-457 |
| wilks2020longtron | no | `@misc` | 505-512 |
| dar2023fulllength | no | `@misc` | 136-141 |
| saferali2026framework | no | `@misc` | 697-701 |

Two consequences. First, the callout's "The claim records say so, and the bibliography emits them as preprints rather than as journal articles" is true of the two works it names and of ten others, and false of four: `chen2023context`, `alkhafaji2024highthroughput`, `abood2024longread` and `tung2019quantifying` emit as journal articles, so a reader following those citations lands on a peer-reviewed paper while the lines read were a preprint. That is the case SCHEMA says the gates cannot see, and the callout as written tells the reader the chapter has handled it. The bibliography behaviour is by design; the silence in the prose is the defect.

Second, six benchmark or quantification results are stated flat from preprint sources, with no publication status anywhere: `dong2022benchmarking` (25.7 per cent full-length reads; the over-dispersion comparison), `you2025longbench` (67-69 per cent major-isoform agreement), `parthiban2026transcript` (5,469 of 21,456 reads; the quality-filter direction), `chen2023context` (13.8-49.5 per cent ambiguous reads; the five read classes; the artificial-isoform result), `jetzinger2025join` (both threshold behaviours) and `paniagua2026systematic` (all the read-length and throughput figures). Nowhere does the chapter attribute a false status, i.e. nothing is called published that is not; the failure is omission at fourteen places.

Also checked: no record set in this file disagrees with itself about publication status, so the chapter has no occasion to apply the one-bibkey-two-versions ruling.

---

# 6. The disclosure

**`:480-486`, `:10-12`, `:405-420` [LR-108, LR-109, LR-110, LR-119, LR-120, LR-121; lead] defect: the disclosure covers one of two methods in the section by the same author, which the file's own lead calls a partial disclosure.**
```
chapter says (10): "And @sec-identification names a method whose authors include the person
  directing this project"
lead says: "The reference-free assembler recorded at LR-108 to LR-110 (PMC3571712) lists
  Brian J. Haas as its second author, and the long-read framework at LR-119 to LR-121 lists
  the same name among its authors and corresponding authors. If that is the book's director
  ... then the required disclosure covers two of the methods described here, not one, and
  should be made once. A disclosure naming one of two methods by the same author reads as a
  partial disclosure."
```
`references.bib` shows `grabherr2011trinity` with "Grabherr, M. G. and Haas, B. J. and ..." as its byline. The chapter describes that method across 407-420 (three records) with no disclosure. `research/ALLOCATION.md`:124-129 instructs one disclosure for one method, so this may be an allocation-level decision rather than a writer's error; I report it because the lead in the assigned file flags it explicitly and the chapter's own callout says "a method".

**`:485-486` [LR-120, LR-121] defect: asserts the existence of a comparative claim in a source, which no record states.**
```
chapter says: "no claim that it outperforms anything is made or cited, and the preprint's
  own comparative claim was deliberately not used."
record note says (LR-120): "This record states what the approach offers, not that it works
  better than anything; no comparative claim about this method is recorded from its own
  preprint."
```
"Not recorded from" is not "exists and was not used". `ALLOCATION.md` likewise says only that no such claim "may rest on its own preprint".

**`:481-482` [LR-121] uncertain: the corresponding-address detail holds only under an identification the record says was not made.**
```
chapter says: "lists the person directing this book as an author and gives his address as
  one of two corresponding addresses for the work"
record note says: "Which author that is was not established from any source read here, so
  the prose should rest the disclosure on the project's own record rather than on an
  inference from this author list."
```
The authorship half rests on the project's record, which is right. The address half is carried over from the author-list reading. I am unsure whether this counts as a defect; flagging it per the brief.

---

# 7. Factual sentences with no citation their paragraph covers

Some are connective and some lost a source. Listed separately, as the brief asks.

- `:41-42` "A heavily studied disease gene had most of its transcript structures outside the annotation" — no record (section 2).
- `:70-71` "Annotation has historically collapsed two of them." — the measurement behind it is one GENCODE release (`LR-021`); "historically" is unsourced.
- `:168` "The filter has a cost that is rarely stated." — a claim about the literature; no record and no corpus statement.
- `:171-172` "Those same authors support them with crosslinking of a cleavage factor around them." — note-only.
- `:231-233` "the numbers that compare them all have a chemistry and a year attached" — false of the chapter.
- `:254` "Some of the gap belongs to the aligner." — note-only.
- `:258-259` "which this chapter had left to sequencing error alone" — false of the chapter.
- `:261` "Accuracy can be raised, and each route costs something." — the cost of the rolling-circle route is note-only (`LR-070`: 5,904 single-strand against 1,142 paired-strand reads).
- `:313-314` "Accuracy and depth buy different things, and the protocols that buy one spend the other." — note-only.
- `:327-328` "Tail length is a per-isoform property, and it had been measured per gene." — the second clause (that it had been measured per gene) has no record; `LR-008` says stability and tail length cannot be obtained per isoform from short reads, which is adjacent but not the same statement. Uncertain.
- `:340` "Accuracy was the other half of the problem." — frames a cDNA protocol as a native-RNA fix.
- `:395-397` "That tie-break is the practical face of the formal result ... Where the likelihood has a flat optimum" — note-derived, and a mechanism equation no record makes.
- `:553` "Truncation is the reason that ambiguity is common." — cross-study causal link.
- `:565-566` "Short-read quantification draws much of its power to separate similar isoforms from a transcript-length term." — `LR-086` says something else.
- `:609` "In the one head-to-head test of class size" — contradicted by a lead.
- `:641-642` "The formal result is derived for reads of one fixed length." — note-only.
- `:680` "@sec-brain-atlas takes up what that throughput bought." — the target does not rest on it.
- `:688` "What the extra length buys in a single cell has been measured on one sample." — `SCS-031` forbids.
- `:725` "Junction sensitivity is the clearest remaining deficit in bulk." — ranking not in records.
- `:15-16` "every result and every failure in this chapter follows from that one difference."

Connective or book-voice and adequately covered by their paragraph's citations, listed so the caller can see they were checked and dismissed: 18-23, 46, 51, 57, 64-65, 100-102, 126-127, 136, 145, 151, 179, 180, 187, 193, 201, 207, 216, 222, 226-227, 318, 323, 330, 335, 366, 375-378, 391, 399, 403, 413, 417, 424, 431, 434, 442, 449, 453, 459, 465, 538-539, 541, 550, 558, 571, 583, 596, 604-607, 655, 658-659, 674, 710-712, 714, 719, 723, 734, 740, 749, 755, 762, 773-774.

---

# 8. Mechanisms named and not explained (brief category 5, per the chapter's reader)

- **EM-based quantification is explained without being named.** `#sec-quantification` gives the compatibility matrix, the initialisation and the stopping rule (541-548) and never says "expectation maximisation", although `LR-084`'s claim does ("those reads are apportioned by expectation maximisation rather than discarded"). The apportioning step itself, the one thing that makes the procedure an EM, is absent, and `LR-083`'s note says why it could not be written: "The E-step formula itself sits at L73 and renders in the corpus as LaTeX preamble rather than readable text ... only the initialisation and the stopping rule are anchored here." So the chapter's account stops exactly where the record stops, and the gap is in the record, not the writer. This is the clearest case in the chapter of a half-explained mechanism that is really a limit of the evidence.
- **Template switching is named three times and never explained** (187-191, 216-220, and implicitly at 193-199), although `LR-053` and `LR-054` carry the mechanism (an enzyme producing a junction in vitro; two separately transcribed RNAs mixed and reverse transcribed yielding apparent trans-spliced products). A lead notes the detection rule (a short direct repeat at the non-canonical intron's boundaries) was read and not anchored. A reader meets "produced by template switching instead" as a cause before anything says what the enzyme does.
- **"Paired-strand nanopore" (264) and "duplex reads" (276-278) are two names for one idea**, printed sixteen lines apart, from two different chemistries (ONT 1D2 on R9.5, and Q20+ on R10.4), one of which is DNA. Neither is explained, and nothing says they are the same strategy.
- **"Compatibility classes" (468) and "equivalence class" (610-611)** are the same object under two names; the first is defined in place, the second is not.
- **"Condition number" (632)** carries the chapter's conclusion about whether long reads fix non-identifiability and is never explained, while "rank-deficient" is explained well ("a line of equally good answers rather than a point"). The record's note says the two quantities are not interchangeable.
- **"Mean absolute relative difference" (636)** is used as the chapter's only per-gene error figure and is never defined, then interpreted as a proportion, which `LR-093`'s note forbids.
- Internal priming (145-158) and read-support thresholds (581-600) are explained to the standard `STYLE.md` asks for. PSI is not discussed here; `#sec-identification` says "per-fragment inclusion ratios" (394), following `LR-105`'s claim, and the PSI connection lives in that record's note and in chapter 4.
- Sentences that explain sequencing to someone who generated the reads: `:318` "Nanopore can sequence the native RNA strand rather than a cDNA copy of it" and `:18-21` ("The practical consequence is joint observation of features that sit far apart in a transcript") are the two candidates. Both are load-bearing openers and I would not call either a defect; noting them because the task asked.

---

# 9. Coverage table

One row per `##` section. "Sentences" counts every sentence in the section including its callouts; "factual" counts those carrying a citation, a numeral, an attribution or an evidence verb, i.e. the ones checkable against a record. Every sentence in every section was read against the records; every numeral in the chapter was checked mechanically against the claims of the records cited in its own paragraph.

| section | sentences | factual, checked | findings |
|---|---|---|---|
| front matter, callout and opening | 11 | 7 | 4 (incl. finding 1) |
| SNCA: forty-one isoforms from six exons | 7 | 5 | 2 |
| Distant choices on one molecule can be coupled | 10 | 6 | 1 (+1 shared with `#sec-three-axes`) |
| One splice chain is not one transcript | 12 | 7 | 2 |
| The two ends are not equally trustworthy | 21 | 13 | 5 |
| Internal priming, and the filter that discards real sites | 15 | 10 | 4 |
| Artefacts that pass for isoforms | 22 | 14 | 2 |
| Platforms, with a date attached | 40 | 27 | 11 |
| Direct RNA sequencing | 25 | 16 | 6 |
| Identifying isoforms from RNA-seq (3 subsections + disclosure) | 77 | 33 | 12 |
| Quantification apportions rather than counts (2 subsections) | 55 | 27 | 14 |
| Phasing comes free with read length | 8 | 5 | 1 (minor) |
| Single-cell long reads | 7 | 4 | 2 |
| Full-length chemistry reaches more splicing | 9 | 6 | 4 |
| Long reads cost depth in cells, junctions in bulk | 19 | 8 | 2 |
| Variants read against full-length transcripts | 11 | 8 | 1 (preprint only) |
| **total** | **349** | **196** | **73 distinct, of which 22 are note-only qualifiers** |

What came back clean, so the caller can see the negative results too. No numeral in the chapter is absent from the claims of the records cited in its paragraph: I checked every digit string mechanically and the only hits were bibkey years and one figure (98.67) that is claim-backed from a record cited earlier in the same section. That check cannot see denominators, units, scope or spelled-out numbers, which is where the findings above actually sit, so it is a weak result and not a clean bill. All ten cross-references resolve, and two of the ten overreach (section 2). `figures/three-axes.svg` exists and its caption asserts nothing beyond `LR-021`. The `#sec-phasing` prose correctly declines to quote the 95.7 per cent figure that a lead flags as internally inconsistent in its source, printing the 23 and 22 counts instead, which is the right call and was evidently deliberate. Two records in the file, `LR-019` (joglekar2024singlecell) and `LR-035` (tzaban2025rna), are not used by the chapter; both are routed to chapter 8 by the file's own leads, so that is allocation, not omission.

---

# 10. Judgement

The chapter overstates its evidence, and it does so in a specific and consistent direction: it is scrupulous about biology and loose about the standing of the measurements behind it. Almost every number is right, every digit traces to a claim, the big caveats the records care about are present in some form, and the hardest passages, the 93.5 against 98.67 refusal to reconcile, the depth confound in the four-donor comparison, the corpus-level absence about truncated-read non-identifiability, are handled better than most of this book. The failures sit one level up, in sentences about the evidence rather than about transcripts: a universal about the corpus in the opening callout that the file's own records refute; fourteen preprint sources printed as settled behind a callout that tells the reader preprints have been handled; a platform section whose promise of a date on every comparison it does not keep for its four largest figures; "the one head-to-head test", "the clearest remaining deficit", "most of that disagreement", "every long-read method above", each a claim about how much evidence exists or what it shows, none of them in a record. The three worst findings all land in `#sec-sc-chemistry`, the one section written from another chapter's file, where two counts the record forbids pairing are called "the same human individual", a fitted ceiling becomes an observation "even at saturating depth", and a within-cohort recall comparison becomes a property of the chemistry. Twenty-two further findings are not writer errors at all but qualifiers that live only in a `note:` and therefore reached nobody: the aligner's share of the canonical-junction gap, the crosslinking that makes the discarded poly(A) sites real, the chemistry dependence of the adapter-chimera rate, the fact that a duplex figure is DNA. Those need promotion, not editing, and they are the chapter's quietest overstatements because each one is a sentence the prose was entitled to write and nothing told it what it was missing.

**The opening callout's three cautions, each judged separately.**

1. *"Many of its sources are preprints, because the quantification and benchmarking literature it draws on is largely unreviewed."* **Not honoured in the body.** The count is right, 17 of 66 cited works, and the reason is plausible, but the body marks three of them and the collapsible callout at 88-96 names two works in a way that reads as the full account. Four preprint-read sources emit as journal articles in `references.bib`, and six benchmark results, including both of the two the chapter uses to "keep the practical claim modest", are stated flat from preprints.
2. *"Every head-to-head platform comparison in this book's corpus predates the current nanopore chemistry, so the numbers below describe what was measured rather than the present state."* **Not honoured, and the premise is false.** `LR-066`'s claim carries a Kit 14 arm the chapter drops; `LR-075`/`LR-076` is an RNA004 protocol comparison the chapter prints in full; `LR-077` and `LR-080` are RNA004. On the chapter's side of the bargain, eight platform figures carry no date or chemistry at all and five comparisons are stated in the present tense, including two headings.
3. *"@sec-identification names a method whose authors include the person directing this project, which that section states where it names it."* **Honoured for LRAA and incomplete for the section.** The disclosure callout at 477-487 is prominent, states the request, and declines the comparative claim, which is more than the records require. But the same section describes a second method whose byline carries the same name, the file's own lead calls a one-of-two disclosure partial, and the callout asserts a comparative claim exists in the LRAA preprint where the record says only that none was recorded.
