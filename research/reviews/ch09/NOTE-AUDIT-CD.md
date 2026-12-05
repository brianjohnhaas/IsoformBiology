# Chapter 9 note audit — CAT-161 to CAT-219, CAT-221 to CAT-279

Auditor: note-audit-CD. Date 2026-12-04. 118 records, every one of which carries a
`note:`. No paper was read and no `paperclip` call was made; this is a read of the
records as they stand after today's corrections.

What this is for: a `note:` is not citable, so any qualifier that lives only in a
note is a sentence no writer can write however careful they are. Below, each item
names the note-only qualifier, the sentence prose will need, and why the claim
cannot carry it. Ranked by how much the prose loses.

Three outcomes were separated for every note, and only the third counts toward the
final total:

- the claim already carries it (listed in section 8);
- another record's **claim** carries it, so the fix is a citation and not a
  promotion (marked *citable elsewhere* where it applies);
- genuinely note-only (everything in sections 1 to 4).

Where the gap has a known shape it is labelled: **on a cited line** (the fact is
inside the span this record already reads, so promoting it costs nothing but a
second claim), **uncited body line** (the note names a line the record does not
cite — promotable by re-reading it), **caption-only** (the fact sits in a legend,
table row or supplementary figure, and `research/SCHEMA.md` forbids anchoring a
claim there — not promotable at all), **note-writer's arithmetic**, or **editorial
judgement** (no source anywhere — needs a different record or must be dropped).

---

## 1. Independence and provenance

### 1.1 Not declared in any note (derived from `source.authors`, surname plus first initial)

These are the worst class of defect this book has repeatedly found. Verified by
matching surname and first initial across `source.authors`; common surnames were
excluded by the initial check. Not declared here means: grepped across all 318
notes in `research/09-catalogs.yml` for the relationship in question (SALRR,
Isopedia, EGASP, LRGASP, co-author, same laboratory, shared authors) and found in
no note and no claim. One partial exception is recorded under CAT-205 below.

```
CAT-279  SALRR brain catalogue presented as the natural comparison for Isopedia
  note says: "it is the most recent human catalogue found and the only one scored against GENCODE v49, which makes it the natural comparison for the Isopedia rescoring at CAT-273 that also used v49"
  the sentence a writer would need: that the two catalogues being compared share
    five authors, including the first author of one and the senior authors of
    both, so a reader is not told the agreement is between independent groups.
  why the claim cannot carry it: nothing in either record states it; the overlap
    (Zheng X., Garcia-Ruiz S., Gustavsson E., Ryten M., Sedlazeck F.) is visible
    only by reading two author lists side by side. Affects CAT-273 to CAT-276 and
    CAT-279 together.

CAT-205  LRGASP scoring GENCODE curators' own rejections
  note says: "This is the only measurement located in this search that scores a reference project's rejections rather than its inclusions."
  the sentence a writer would need: that the assessment testing the curators'
    refusals was co-authored by those curators — ten to eleven shared authors
    with the GENCODE 2021, 2023 and 2025 papers this same block cites as GENCODE
    self-reports, among them the annotation leads.
  why the claim cannot carry it: the claim says only "LRGASP tested the curators'
    own rejections", which reads as an outside test. Partly declared elsewhere:
    CAT-046's note (out of range) states that "the author line names one author of
    the GENCODE 2025 report behind CAT-007 to CAT-012, CAT-051 and CAT-052 and one
    author of the LRGASP paper behind CAT-024 to CAT-030, and both of those two
    appear on the LRGASP author list", and CAT-321's note records that validation
    was run "by organisers who had not submitted predictions, on models submitted
    by groups many of whom are co-authors". Neither is CAT-205's note, neither is a
    claim, and neither says the curators whose rejections are being scored are on
    the author list.

CAT-270  ancestry result rescored against "a second, independent reference annotation"
  note says: "The only instance in this chapter of an ancestry result being rescored against a second, independent reference annotation, which is what separates it from an artefact of one project's curation history."
  the sentence a writer would need: that the group doing the rescoring includes
    five authors of GENCODE 2025 and three of GENCODE 2023 (Carbonell-Sala S.,
    Guigó R., Arnan C., Palumbo E., Perteghella T.), i.e. the curators of the
    annotation whose curation history is being controlled for.
  why the claim cannot carry it: the note asserts independence of the *annotation*
    and is silent on independence of the *analysts*; a writer obeying it would
    write the stronger sentence the note licenses. Same applies to CAT-265 to
    CAT-272 as a block, and PMC12675792 also shares Reese F. and Guigó R. with
    the ENCODE4 record at CAT-224 to CAT-226 that it is compared against.

CAT-199  EGASP's manual "ground truth" and the organisers who made it
  note says: "the reference annotation used as ground truth in a community assessment, with its own size and composition"
  the sentence a writer would need: that the assessment's organisers and the
    curators who produced the ground truth overlap (Guigó R., Harrow J.,
    Hubbard T., Reymond A. are authors of both the EGASP paper and the GENCODE
    paper behind CAT-161, CAT-168 to CAT-170, CAT-176, CAT-207 and CAT-210).
  why the claim cannot carry it: CAT-202 records the *evidential* circularity —
    the best methods used the same alignments the curators used — but no record
    says the people are the same. The whole curation-against-automation section
    (CAT-199 to CAT-207) rests on this one source set.
```

### 1.2 Declared in a note, needed in prose, not in any claim

```
CAT-218  the benchmark whose every moving part is the authors' own
  note says: "The causal attribution is a suspicion those authors state, not a measurement, and must be reported as such."
  the sentence a writer would need: that the annotation that won the benchmark is
    the one shipped with the authors' own software package, and that the counting
    tool is theirs too, so the comparison is not arm's length.
  why the claim cannot carry it: that fact is in CAT-355, CAT-360 and CAT-361's
    notes ("Every moving part of the comparison except the data is therefore the
    authors' own"), not in this record's note and not in any claim. CAT-218's
    claim itself says the 2015 RefSeq "shipped as the Rsubread default" beat the
    2020 release without saying whose package that is.

CAT-208  RefSeq's curation share, tabulated by GENCODE
  note says: "Reported by GENCODE authors about RefSeq, which is worth stating because the comparison is not neutral, although the status codes themselves are RefSeq's."
  the sentence a writer would need: that the project tabulating how little of
    RefSeq is curated is RefSeq's principal competitor.
  why the claim cannot carry it: the claim opens "RefSeq is widely treated as the
    curated alternative to Ensembl, and its own status codes show how much of it
    is not" — no attribution at all. *Citable elsewhere*: CAT-131's claim shows
    the contrast case (authors independent of both catalogues), so the chapter can
    draw the distinction if it cites both.

CAT-216  the second loss-of-function measurement, by one of the two genesets' owners
  note says: "GENCODE authorship, so the comparison is not independent of one of the two genesets being compared, and the exome dataset used in part of the analysis was captured against RefSeq transcripts, which the paper states explicitly."
  the sentence a writer would need: that one of the two annotations being compared
    was built by the authors, and that part of the data was captured against the
    other one, so the capture design favours RefSeq while the authorship favours
    GENCODE.
  why the claim cannot carry it: the claim is written entirely in the neutral
    voice of "A second attempt at the same measurement". The capture-design point
    is an **uncited body line** the note says the paper states explicitly.

CAT-210  a three-way catalogue comparison reported by one of the three
  note says: "GENCODE authorship, so not independent. The counts are from GENCODE 7 and the contemporaneous UCSC and RefSeq sets, and they are not matched for inclusion rule"
  the sentence a writer would need: that the several-fold lead belongs to the
    catalogue whose own authors did the counting, and that the three counts were
    never matched for inclusion rule, so the gap is partly definitional.
  why the claim cannot carry it: the claim states the three numbers side by side
    as "The scale of the policy difference", which is exactly the reading the note
    forbids. The only hedge in the claim is GENCODE's own partial-transcript tag.

CAT-178  a downstream cost attributed to GENCODE that GENCODE attributes elsewhere
  note says: "The quantification consequence is attributed by those authors to another study, so the chapter should not present it as GENCODE's own measurement."
  the sentence a writer would need: that the truncated-3'-UTR quantification
    failure is a finding GENCODE cites, not one it measured.
  why the claim cannot carry it: the claim says "a measurable downstream price the
    project names", which reads as GENCODE's own measurement.

CAT-196  ten ORFs admitted, by one project acting alone
  note says: "The authors say the decisions were made unilaterally by GENCODE, which matters for any sentence about consensus."
  the sentence a writer would need: that the admissions were one project's
    unilateral decision inside a consortium effort, which is the point of the
    standard-of-proof passage.
  why the claim cannot carry it: the claim calls the sentence "a statement of the
    standard of proof reference projects actually apply" and names GENCODE only as
    the annotator, not as acting alone. **On a cited line**, so promotable.

CAT-277  the cost-of-comprehensiveness argument, written by the annotators
  note says: "One of these authors is a GENCODE lead, so this is the annotation project's own position and not an outside critique"
  the sentence a writer would need: that the argument the chapter closes on is the
    annotation project's own position, not a reviewers' critique of it.
  why the claim cannot carry it: the claim calls them "Annotation reviewers",
    which reads as the opposite.

CAT-273  six novel fractions, all from one GENCODE-guided assembly
  note says: "All six come from StringTie assemblies of HG002 built with GENCODE V49 as the guide."
  the sentence a writer would need: that the RefSeq-scored figures are not
    independent of GENCODE, because the assemblies they score were built with
    GENCODE as the guide — so the reference effect the record demonstrates is
    measured on GENCODE-shaped input.
  why the claim cannot carry it: the claim says the assemblies were "unchanged"
    and "scored twice", which invites the reading that the two references were
    tested symmetrically. CAT-032's note states the same thing in stronger terms
    ("neither the before nor the after is independent of that guide"), also
    note-only.

CAT-248  a reanalysis by one of the two parties, with its own tool
  note says: "The strongest evidence in this chapter that cross-catalogue disagreement is largely methodological."
  the sentence a writer would need: that the group that re-ran the other
    catalogue's data through "their own discovery tool and annotation" is one of
    the two catalogues in the disagreement, and that the conclusion favours their
    own pipeline.
  why the claim cannot carry it: the claim says "their own discovery tool" but
    draws no inference from it, and no note flags the conflict. The neighbouring
    CAT-246 note does say the related statement is "a third party's statement
    about another group's dataset, not a recomputation" — which is precisely the
    distinction CAT-248 needs and does not have.

CAT-256 / CAT-258  the chicken-against-bovine contrast
  note says: "Shares a laboratory with the bovine catalogue at CAT-049: Halstead, Islas-Trejo, Goszczynski, Ross and Zhou are authors of both, so the two are not independent."
  the sentence a writer would need: nothing further for CAT-258, whose claim says
    "The same laboratory's two non-human catalogues". For CAT-256 the writer needs
    the five shared authors to justify treating the two catalogues as one
    laboratory's protocol applied twice.
  why the claim cannot carry it: CAT-256's claim presents the chicken catalogue
    alone; CAT-049's claim (out of range) says only "one multiplexed Nanopore run",
    so neither end of the pair is citable for the shared laboratory. This is the
    pair the brief flagged; the note has it right, and it is still note-only on
    both sides.

CAT-197  peptide calls passed through, not re-evaluated
  note says: "The peptide calls are the source studies' own and were not re-evaluated."
  the sentence a writer would need: that the 424 peptide-supported ORFs rest on
    seven other groups' calls at face value.
  why the claim cannot carry it: the claim says the consortium "recorded in each
    ORF's metadata whether the original study had reported a unique peptide",
    which carries provenance but not the absence of re-evaluation.

CAT-161 / CAT-162 / CAT-163 / CAT-177  the GENCODE policy block is one source family
  note says: "GENCODE is also the source for CAT-162 to CAT-163 and most of the GENCODE policy records here, so these are not independent of each other." (CAT-161)
  note says: "Not an independent comparison: the first, seventh and last authors are GENCODE and HAVANA staff." (CAT-162)
  the sentence a writer would need: that the chapter's account of admission rules
    is almost entirely the annotators' own account of themselves, and in CAT-162's
    case that the GENCODE-against-RefSeq rule comparison was written by GENCODE.
  why the claim cannot carry it: each claim attributes to "GENCODE" or "the
    project's own account", which carries self-report for one record but cannot
    carry the aggregate point about the section. CAT-163's note adds only "Same
    GENCODE authorship as CAT-162".

CAT-212 / CAT-213  the "external audit" with a GENCODE author
  note says: "an external audit of three reference annotations against a dedicated homology-based prediction pipeline, on one gene family across many genomes"
  the sentence a writer would need: whether an audit reporting 88 per cent flawed
    annotation in Ensembl counts as external when one of its four authors is an
    author of the GENCODE papers this chapter cites elsewhere (Guigó R.).
  why the claim cannot carry it: single-author overlap, visible only across two
    author lists; the notes call the audit external without qualification. Lower
    confidence than the items above — reported for a ruling, not as established.

CAT-265  a diverse cohort that overlaps the reference panels
  note says: "One cell type only, which is the cohort's own ceiling: six samples overlap the human pangenome and 30 the 1000 Genomes Project."
  the sentence a writer would need: that 30 of the 43 donors are 1000 Genomes
    samples, so the cohort is not independent of the panels that shaped existing
    reference resources.
  why the claim cannot carry it: the claim gives cohort size, platform and
    populations and nothing about panel overlap.

CAT-164 / CAT-165 / CAT-183 / CAT-190 and CAT-166 / CAT-167 / CAT-209  two RefSeq papers, one group
  note says: "a reference project's own statement of its inclusion rule, with the curated share of two transcript classes in one named release" (CAT-164)
  the sentence a writer would need: that the seven RefSeq policy records rest on
    two papers from the same NCBI group (Pruitt K., Tatusova T., Maglott D. on
    both), so stacking them is not corroboration.
  why the claim cannot carry it: each note declares self-report for its own
    record; none says the two papers are the same project speaking twice. Minor
    beside the items above, but it is the mirror image of the GENCODE point the
    chapter does make.
```

---

## 2. A scope that decides the sentence

```
CAT-199  EGASP's test regions were not a sample of the genome
  note says: "This is the denominator for every EGASP accuracy figure in CAT-200 to CAT-204 and must travel with them, because the regions were not a random sample of the genome: about half were manually selected for well-studied genes and prior comparative data."
  the sentence a writer would need: that every EGASP accuracy figure the chapter
    quotes was measured on regions half-chosen for being well studied, so they
    flatter the automatic methods and the curators alike.
  why the claim cannot carry it: the claim says "all 44 ENCODE pilot regions,
    about 1 per cent of the human genome", which reads as a genome sample.
    **Uncited body line.** Carries through to CAT-200, CAT-201, CAT-203, CAT-204.

CAT-241  "the reference used" is never named in the claim
  note says: "The reference used for alignment and for the full-length fraction is Ensembl release 105 on GRCh38, stated at document L32."
  the sentence a writer would need: that the 36.5 per cent full-splice-match
    figure is against Ensembl 105, which is what makes it comparable or not with
    the chapter's GENCODE-scored figures.
  why the claim cannot carry it: the claim deliberately says "full splice matches
    to the reference used". **Uncited body line** (L32 is not in `lines:`), so
    promotable by re-reading one line.

CAT-244  neither the tool nor the release is in the claim
  note says: "Discovery and quantification were by bambu against Ensembl v107. The methods state the release in body text twice, at document L84, where the version number is mistyped in the source, and again at L109, which is now cited."
  the sentence a writer would need: that this catalogue's 28,989 isoforms were
    called by bambu against Ensembl v107, which is the scope that decides whether
    its novel counts can sit beside GENCODE-scored ones.
  why the claim cannot carry it: the claim names neither. L109 *is* cited, so this
    is promotable from the lines already read.

CAT-222  the 98,372 is novelty against GENCODE v26 by intron chain
  note says: "Novelty in this dataset was called against GENCODE v26 by intron chain (document L31, recorded at CAT-039)."
  the sentence a writer would need: that the preprint's headline novel count is
    scored against a 2016 release and counted by intron chain, both of which the
    chapter's own argument says decide the number.
  why the claim cannot carry it: the claim gives the count and the sample number
    only. **Cross-citation only, not a promotion**: CAT-039's claim states both the
    release and the intron chain, so the fix is to cite CAT-039 beside CAT-222.
    Counted in the ledger as cross-cite, not in the 90.

CAT-224  the chapter's ENCODE4 headline figures have no scope attached
  note says: "This is the methods statement behind the chapter's 206,806-transcript and 76,469-novel figures, which the chapter currently reports without the reproducibility threshold or the release that TALON ran against."
  the sentence a writer would need: that the two ENCODE4 numbers the chapter
    quotes are outputs of a five-read, two-library rule against GENCODE v29.
  why the claim cannot carry it: the rule is in this record's claim, but the two
    numbers are in other records, and nothing links them except this note. The
    fix is a cross-citation the writer has to be told to make.

CAT-209  RefSeq curation as described applies to six vertebrates
  note says: "the project names six vertebrates as the focus of this manual effort, so the described process does not apply uniformly across RefSeq"
  the sentence a writer would need: that the triage workflow describes the
    curated core and not the database as a whole.
  why the claim cannot carry it: the claim opens "RefSeq curation is a triage
    process", unrestricted.

CAT-230  three releases in one paper, and the one that matters is absent
  note says: "GENCODE v34 on GRCh37/hg19 is named four times in this paper, as the annotation supplied to the StringTie2, FLAMES and NanoSim runs (document L115, L117, L121) and as the release behind the transcript length comparison at L54, while the tissue-specificity analysis uses Ensembl release 106 and GENCODE v40 (document L139)."
  the sentence a writer would need: that this catalogue's 58 per cent unannotated
    share has no stated release behind it although the paper names three releases
    for its other analyses.
  why the claim cannot carry it: the claim says the paper "nowhere states which
    annotation release was supplied to the discovery run", which is the absence
    but not the surrounding fact that makes it striking. The other releases sit on
    **uncited body lines**.

CAT-256  shallow depth, and two references scored at once
  note says: "Depth was shallow: the paper gives an average of 344,650 reads per tissue at document L36 and about 300,000 reads per sample at document L86, two orders of magnitude below the human catalogues in this chapter, and those authors name depth themselves as a probable reason for the high novel fraction."
  note says: "The catalogue was scored by GffCompare against two releases at once, Ensembl V102 and NCBI V105, with a similar pattern against each."
  the sentence a writer would need: that the 47 per cent novel-locus figure comes
    from a dataset two orders of magnitude shallower than the human catalogues
    beside it, and that the authors themselves name depth as the reason.
  why the claim cannot carry it: the claim gives 23.8 million reads in total and
    no per-sample depth, and names only the Ensembl release. L36 is cited; L86 is
    an **uncited body line**.

CAT-181  the counting region is given two ways, one of them caption-only
  note says: "This paper is itself inconsistent about its counting region: the body sentence now cited at L42, which restates the 110,309, names the primary chromosomes alone, as does the earlier L36, while the Table 1 legend at L37, which is not cited here, adds unplaced scaffolds and excludes alternative ones. The claim therefore takes the region from the body sentence, and a reader should be told that the paper gives it two ways."
  the sentence a writer would need: that the 110,309 has two counting regions in
    one paper, so it cannot be set against a GENCODE total as a like-for-like
    figure.
  why the claim cannot carry it: the claim states one region. The second is
    **caption-only** and therefore not promotable at all — the chapter can only
    say the paper is inconsistent if some body line says so.

CAT-275  the matching criterion for two of the three percentages is unstated
  note says: "The cited line attaches the GffCompare exact intron-chain class code to the 61,458 intersection alone and says nothing about how the two recovery percentages were matched"
  the sentence a writer would need: at what unit 77.92 per cent of GENCODE and
    70.88 per cent of RefSeq were "re-observed" — exact intron chain, overlap or
    something looser.
  why the claim cannot carry it: the claim gives the percentages bare. The source
    states nothing, so this is an **absence**, not a promotion: the chapter must
    say the criterion is unstated.

CAT-254  the most quotable figure in the record is mouse
  note says: "The second cited line also reports that over half of the isoforms Iso-Seq detected robustly failed to come back out of a matched short-read assembly, and that comparison is mouse rather than human"
  the sentence a writer would need: that short-read assembly recovered under half
    of the robustly detected long-read isoforms — in mouse.
  why the claim cannot carry it: the figure is not in the claim at all, and the
    note says this record previously carried it with no species attached. Needs
    its own claim, scoped to mouse, or the chapter loses it.

CAT-219  a mappability pair with no read length attached
  note says: "the computation was run at three window lengths of fifty, one hundred and one hundred and fifty bases, and only the legend of Figure 2 at document L81 ties the 0.58-against-0.44 pair to one of them; the read length has therefore been taken out of the claim"
  the sentence a writer would need: at which read length 0.58 against 0.44 was
    measured, given that the note itself says mappability is a property of the
    annotation *and the read length*.
  why the claim cannot carry it: **caption-only**, so not promotable. The chapter
    must either state the three window lengths without tying the pair to one, or
    not use the pair.

CAT-211  the three releases compared are in Table 1
  note says: "Versions are CHESS v3, RefSeq v110 and GENCODE v41 as given in the same paper's Table 1."
  the sentence a writer would need: which releases of the three catalogues the
    1,259-shorter-than-RPL41 comparison is between.
  why the claim cannot carry it: the claim says only "In the releases that paper
    compares". **Caption-only**, so not promotable; the chapter must leave the
    releases unnamed or find them in body text.

CAT-183  a 2011 release behind an undated claim
  note says: "Release 49, September 2011; these counts predate the large lncRNA expansions and should be dated in the prose."
  the sentence a writer would need: the release and date behind 6,057 non-coding
    transcripts, so a reader does not read it as a current figure.
  why the claim cannot carry it: the claim says "at the time of that report".

CAT-164  two percentages that belong to a subset
  note says: "The two percentages are of the human known RefSeq subset only; the cited line says the status codes do not apply to the model subset at all"
  the sentence a writer would need: that 92.5 per cent curated is of the known
    subset, which is why it does not contradict CAT-208's ~45 per cent MODEL
    share.
  why the claim cannot carry it: the claim says "92.5 per cent of human
    protein-coding transcripts", unrestricted. **On a cited line**, so promotable
    at the cost of one more claim.

CAT-192  class percentages on five different denominators
  note says: "The denominators for the class percentages are the identified ORFs of each class, which differ from each other; the 3,085 of 7,264 is the only whole-catalogue ratio."
  the sentence a writer would need: that the 62.8-to-12.8 per cent spread across
    ORF classes is five rates on five denominators, not a partition of one set.
  why the claim cannot carry it: the claim lists the five percentages in one
    sentence with no denominator for any of them.

CAT-192  the seven datasets are heterogeneous, which is why recurrence was used
  note says: "Datasets were seven published Ribo-seq studies using different protocols and ORF-calling tools, which the authors say is the reason recurrence was used at all."
  the sentence a writer would need: that the inclusion rule exists because the
    inputs were incommensurable.
  why the claim cannot carry it: the claim says "ORF lists that disagreed between
    studies" without the number or the heterogeneity.

CAT-236  short reads cannot test what the claim implies
  note says: "both are short-read, so this is cross-platform support for junctions rather than reproduction of whole transcript models, and it does not test transcript ends"
  the sentence a writer would need: that 81.7 per cent support is junction-level
    and leaves transcript ends untested.
  why the claim cannot carry it: the claim says "had every novel junction
    supported", which is accurate but does not tell the reader what is not tested.

CAT-203  both percentages move with a detection threshold
  note says: "The transfrag calls rest on a detection threshold set at an estimated 5 per cent false-positive rate using spike-in controls, as the same line states, so both percentages move with that threshold."
  the sentence a writer would need: that the 71-against-13 per cent split is
    conditional on one array threshold.
  why the claim cannot carry it: not in the claim; the note says it is **on a
    cited line**, so promotable.

CAT-184  the deletion average has no denominator in the claim
  note says: "Denominator is the 251,614 transcript annotations this paper assembled across all versions, recorded as CAT-014 of this file; the release span, 24 releases from 2008 to 2015, is stated on the lines cited by CAT-014 and CAT-053 rather than on the line cited here, and the paper puts that span two ways, document L26 working from 28 versions instead."
  the sentence a writer would need: what 2,160 deletions per release is a share
    of, and over how many releases.
  why the claim cannot carry it: the claim says "across the successive GENCODE
    releases this audit compiled". *Citable elsewhere*: CAT-014's claim carries
    both the 251,614 and the 24 releases, so this is a cross-citation. The "28
    versions" variant is an **uncited body line**.

CAT-226  a novel-gene count that holds only at one depth
  note says: "The authors qualify the figure as holding 'at our existing sequencing depth'."
  the sentence a writer would need: that "almost no new genes" is a statement
    about this depth, not about the genome.
  why the claim cannot carry it: the claim gives thresholds and counts but not the
    depth qualifier. **On a cited line**, so promotable.

CAT-166  the release behind a 2016 report
  note says: "the release is RefSeq FTP release 71 of July 2015 as stated elsewhere in the same paper"
  the sentence a writer would need: the release the 540,000 and 6,700 counts
    belong to.
  why the claim cannot carry it: the claim says "at the time of that 2016 report".
    **Uncited body line** elsewhere in the paper.

CAT-213  the denominator of the first three selenoprotein figures
  note says: "Denominator for the first three figures is the vertebrate selenoprotein genes predicted in NCBI RefSeq genome annotations; the 72.2 per cent denominator is RefSeq's misannotated cases only."
  the sentence a writer would need: that 76 / 6.1 / 17.9 per cent are of
    pipeline-predicted selenoprotein genes, not of RefSeq.
  why the claim cannot carry it: the claim says "In the NCBI RefSeq genome
    annotations that audit surveyed", which does not name the predicted set.

CAT-212  315 genomes
  note says: "Denominator is the selenoprotein genes predicted by Selenoprofiles in 315 Ensembl genomes and the corresponding NCBI set"
  the sentence a writer would need: how many genomes the 88 / 24 / 94 per cent
    error rates are over.
  why the claim cannot carry it: the claim says "Across the vertebrate genomes
    that audit surveyed".

CAT-253  no expression threshold, and an unclaimed CAGE figure
  note says: "The paper reports no expression threshold for these counts, only a fragment-removal filter. The same line reports that 80 per cent of the novel transcripts lay within 50 bp of a FANTOM5 CAGE peak, which is not claimed separately here."
  the sentence a writer would need: that the 36.4 per cent novel share rests on no
    expression threshold, and separately that 80 per cent of those novel models
    have CAGE support.
  why the claim cannot carry it: neither is in the claim; the CAGE figure is on
    the line already cited and needs its own record.

CAT-247  which two catalogues the 69.4 per cent is against
  note says: "The two catalogues compared against are the GTEx long-read survey and a cortex Iso-Seq dataset recorded here at CAT-253."
  the sentence a writer would need: which catalogues 297 of 428 isoforms were
    absent from, since the strength of the result depends entirely on that.
  why the claim cannot carry it: the claim says "two other long-read catalogues at
    once".

CAT-255  the junction support set is not the novel set, and n = 3
  note says: "The two units also differ in novelty and not only in granularity: the 99.4 per cent is over every unique human splice junction in the catalogue, while the 53.78 per cent covers novel transcripts alone. The short-read data this paper used for the human comparison is three samples (document L25)."
  the sentence a writer would need: that the 99.4-against-53.78 contrast changes
    unit *and* population, and that the corroborating short-read data is three
    samples.
  why the claim cannot carry it: the claim makes the contrast explicitly ("a far
    higher support rate than the same catalogue reports for whole novel transcript
    models") while carrying neither qualifier. L25 is an **uncited body line** for
    this record.

CAT-252  the tool decides the splice-against-ends distribution
  note says: "Bears on the chapter's claim that novelty is concentrated in splice patterns rather than in start and end sites: in any catalogue built this way that distribution is partly a property of the tool."
  the sentence a writer would need: that the chapter's splice-versus-ends split is
    partly an artefact of tools that cannot report end-only novelty.
  why the claim cannot carry it: the claim establishes the limit for one
    catalogue; the generalisation across the chapter is **editorial judgement**
    with no source, so it needs either a cited source or a sentence hedged to the
    single catalogue.

CAT-225  the same point from the other direction
  note says: "The same methods line states that new transcript models were created whenever one exon-junction chain mapped to several start and end sites, which means the catalogue's transcript count is partly a function of this end-site clustering step. Bears directly on the chapter's claim that novelty was concentrated in splice patterns rather than start or end sites."
  the sentence a writer would need: that ENCODE4's transcript count is partly an
    output of its end-site clustering rule, so a splice-versus-ends comparison
    built on it is partly circular.
  why the claim cannot carry it: the claim covers the 95 per cent replication
    target only. The model-creation rule is on the line already cited and needs
    its own claim.

CAT-265  one cell type
  note says: "One cell type only, which is the cohort's own ceiling"
  the sentence a writer would need: that an ancestry-bias result rests on
    lymphoblastoid cell lines alone.
  why the claim cannot carry it: the claim names the cell lines, so a careful
    reader can infer it; the ceiling framing is note-only. Low value on its own.

CAT-217  the dataset behind the quantification spread
  note says: "Human Body Map 2.0, 16 tissues, 75 bp reads."
  the sentence a writer would need: which dataset the 16.3 and 28.1 per cent come
    from.
  why the claim cannot carry it: the claim carries the read length only.

CAT-214 / CAT-215  version scope absent from both records
  note says: "Transcript-set versions are not stated on the cited line." (CAT-214)
  note says: "Software versions are stated in the paper's methods rather than on the cited line." (CAT-215)
  the sentence a writer would need: which releases and which tool versions the 85 /
    44 / 65 / 87 per cent figures belong to.
  why the claim cannot carry it: absent from both claims. *Citable elsewhere*:
    CAT-362's claim names RefSeq 57 and Ensembl 69, and CAT-131's note names
    ANNOVAR 2013Feb21 — so the releases are citable through CAT-362 and the tool
    version is not citable at all.

CAT-268  the denominator and release behind a figure the chapter already uses
  note says: "Gives the denominator for the 41,297 figure the chapter already carries at CAT-043, and the release it was scored against."
  the sentence a writer would need: that 41,297 is the 26.5 per cent complement of
    155,875 scored against GENCODE v47.
  why the claim cannot carry it: it is carried in this record's own claim, so this
    is a wiring note, not a note-only qualifier. **Cross-citation only**: a writer
    on CAT-043 must cite CAT-268. Counted in the ledger as cross-cite, not in the
    90.
```

---

## 3. A number the note forbids, or forbids reading a particular way

```
CAT-170  two percentages whose polarity runs opposite
  note says: "The 65 per cent is of annotated TSSs and the 62 per cent is of coding loci, so the two are not a matched pair despite being set against each other on the cited line."
  the sentence a writer would need: that the 5' end is worse supported than the 3'
    end — which is what the claim asserts and what the note says the numbers
    cannot show, since one counts transcripts without support and the other counts
    loci with it.
  why the claim cannot carry it: the claim itself performs the forbidden
    comparison: it puts "about 65 per cent of transcript start sites annotated in
    GENCODE 7 did not overlap any CAGE tag cluster" directly "against about 62 per
    cent of coding loci having support at the 3' end".
    This is a record defect as much as a promotion request: the claim needs
    rewriting, not just a note promoted.

CAT-214  an agreement rate against a disagreement rate
  note says: "the 44 per cent is an agreement rate, the roughly 30 per cent in CAT-216 is a disagreement rate, and the chapter must not line the two up as a single series"
  the sentence a writer would need: that the two published measurements of the
    same effect are not 44 against 30 but a rate and its opposite.
  why the claim cannot carry it: CAT-216's claim carries the polarity warning in
    its own sentence; CAT-214's does not, so a writer who reaches the firsthand
    source first has no warning at all. *Citable elsewhere* via CAT-216's claim,
    which is the cheapest fix in this block.

CAT-242  an eight-point difference whose two shares have different totals
  note says: "The denominators do not match, though: SQANTI3's share is explicitly out of 54,185, while each GffCompare count and its share imply a total near 53,315, and the paper treats both as classifications of one StringTie2 assembly without accounting for the roughly 870-model gap."
  the sentence a writer would need: that the catalogue's known fraction "moves by
    eight percentage points with the classifier alone" is a difference between two
    shares of two different totals.
  why the claim cannot carry it: the claim states the eight-point conclusion
    without the gap. The note does not say the eight-point figure is wrong; it says
    the two shares have different totals, which is a qualifier the headline needs
    and cannot carry.

CAT-217  a total the chapter cannot state and a percentage it cannot use
  note says: "The paper puts its common-gene count three ways, not the two this note had recorded. It is 21,958 in the abstract at L8, in the results at L39 and in the summary at L95; it is 21,598 at L35 to L37, where the three-way intersection is described and the analysis set is fixed; and it is 25,958 in the discussion at L90. The claim therefore names no total."
  the sentence a writer would need: what the 16.3 and 28.1 per cent are shares of.
  why the claim cannot carry it: the claim gives percentages with no denominator
    by design. The note also forbids the 9.3 per cent reading that CAT-359's claim
    states — see section 6.

CAT-205  a group size given two ways, so nothing may be computed on it
  note says: "the first of them is given two ways: the sentence defining the three groups puts the annotated group at 26, and a sentence immediately after works from a denominator of 28 when it accounts for five failures." and "because the group size itself is given two ways no chapter sentence should compute on it"
  the sentence a writer would need: how many of the 26 annotated isoforms
    validated — the natural sentence from an 81 per cent rate on a group of 26.
  why the claim cannot carry it: the claim states both the group size and the rate
    side by side, which invites exactly that multiplication.

CAT-207  one percentage doing duty for two scopes
  note says: "the paper restricts it to junctions unique to one annotated transcript, while the 82 per cent of 5,871 in the claim is over everything the assay assessed. One percentage does duty for both in the source, which is the source's own looseness; a sentence written out of this note would carry that looseness into the chapter."
  the sentence a writer would need: the 82-against-16 per cent contrast between
    targeted RT-PCR and deep untargeted RNA-seq, which is the figure the chapter's
    figure idea is built on.
  why the claim cannot carry it: the 16 per cent is not in the claim at all, and
    the note says writing the contrast from the note imports the source's own
    conflation. The chapter can only have this comparison if a new record states
    both scopes separately.

CAT-264  a permissive rate that must not sit beside a strict one
  note says: "The rule is permissive, since any one of the three assays counts, so this 80 per cent is not comparable with the 62 and 41 per cent whole-model detection rates in CAT-263 from the same paper, and a chapter sentence that put them side by side without saying so would overstate the evidence."
  the sentence a writer would need: a single validation story for the breast
    cancer catalogue — 80 per cent orthogonally supported but 41 per cent
    re-detected.
  why the claim cannot carry it: the non-comparability is stated in neither claim,
    and the two records sit adjacent in the file, which is how the error happens.

CAT-267  a ground-truth figure that bounds rather than measures
  note says: "It is a per-read rather than a per-model figure, and spike-ins are short and simple relative to real transcripts, so it bounds rather than measures the artefact rate."
  the sentence a writer would need: that 5.5 per cent is a floor on technical
    novelty, not an estimate of it — the sentence the chapter most wants from this
    record.
  why the claim cannot carry it: the claim gives per-read scope but not the
    bounding argument, which is partly **editorial judgement**.

CAT-246  a growth figure that will be read as an overlap figure
  note says: "It is annotation growth since 2016, NOT a count of GTEx novel isoforms that have since been curated in, and the source does not say how much the two sets overlap, so a sentence asserting the overlap reading would not be supported."
  the sentence a writer would need: that much of the GTEx novel set has since
    been annotated — the obvious and wrong reading of a 50,000 figure placed
    beside a 2016 release.
  why the claim cannot carry it: the claim puts the two facts in one sentence with
    no barrier between them.

CAT-248  an increase that is not a fraction
  note says: "The 33.8 per cent is an increase in overlap, not an overlap fraction, and the text does not give the before and after values."
  the sentence a writer would need: how much the two catalogues actually overlap
    once method is held constant.
  why the claim cannot carry it: absent from the source — an **absence**, so the
    chapter must say the before and after are not published.

CAT-196  a count that must be given no denominator
  note says: "A wording this note previously used made both figures shares of that catalogue, which the line supports for the 10 only, so no chapter sentence should give the 15 a denominator."
  the sentence a writer would need: that 25 ORFs in all became protein-coding — the
    natural sum of 10 and 15, and the natural share of the 7,264-ORF catalogue.
  why the claim cannot carry it: the claim prints 10 and 15 in one sentence, and
    only the 10 sits inside the catalogue. **On a cited line.**

CAT-219  a figure that must not be read as a size effect
  note says: "Mappability therefore cannot be offered as something catalogue size determines, and what the paper does support is a comparison of each trimmed set with the release it was trimmed from."
  the sentence a writer would need: that bigger catalogues are harder to assign
    reads to — which is what the claim's last sentence comes close to saying and
    what the note forbids, since NONCODE tops the ordering and full GENCODE
    outscores both RefSeq sets.
  why the claim cannot carry it: the ordering of the five sets and the two
    transcript counts that disprove the size reading are all note-only.

CAT-189  an asymmetry the note reads and the claim cannot
  note says: "The human-mouse asymmetry is the paper's own figures and is worth stating because it shows the churn tracks annotation effort rather than biology."
  the sentence a writer would need: that the human-mouse difference in churn
    reflects how much annotation effort each genome received, not a difference
    between the species.
  why the claim cannot carry it: **editorial judgement** — the note's reading is
    not attributed to the paper, and the claim states the counts only. Either a
    source says it or the chapter must not.

CAT-251  novel gene bodies the authors will not vouch for
  note says: "Those authors say plainly that whether these new gene bodies are meaningful or biological noise is unclear, which is the honest version of the claim the chapter needs when it reports novel-gene counts."
  the sentence a writer would need: that 267 novel gene bodies with 94 per cent
    read support are still of unknown significance by their own discoverers'
    account.
  why the claim cannot carry it: the claim gives the two support rates and the
    comparison with known genes, and nothing about the authors' agnosticism. **On
    a cited line.**

CAT-200  an accuracy figure that cannot travel without its denominator or its date
  note says: "Denominator is the coding transcripts of the GENCODE annotation in CAT-199." and "it dates from 2006, which bounds what it can be used to say about today's pipelines"
  the sentence a writer would need: that under 45 per cent exact transcript
    agreement is a 2006 figure measured on CAT-199's hand-picked regions.
  why the claim cannot carry it: the claim gives neither the denominator nor the
    date; `source.year` carries the date in the citation but not in the sentence.
    *Citable elsewhere* for the denominator, via CAT-199's claim.

CAT-276  one range, given two ways
  note says: "the figure is given as 'up to 26-70%' with three citations at document L28"
  the sentence a writer would need: that the published spread of novel fractions
    is 20 to 70 per cent, or 26 to 70 depending on which line of the paper is read.
  why the claim cannot carry it: the claim quotes the L13 form only (its audit quote at L13 carries the
    20-to-70 form), so the second form is on an **uncited body line**. Also note-only: that the range
    is a survey of three other papers, not this paper's measurement.

CAT-180  two releases that must not be subtracted
  note says: "Neither paper states any difference between the two releases, so the chapter should give the two sets of counts rather than their difference."
  note says: "the 110,309 of CAT-181 must not be divided into the 167,599 here"
  the sentence a writer would need: how much GENCODE grew between releases 35 and
    41, and what share of release 41's protein-coding-locus transcripts carry a
    protein-coding label.
  why the claim cannot carry it: the claim opens "Two years later the same table
    ...", which is an invitation to subtract. Both forbidden operations are
    **note-writer's arithmetic** territory; the chapter has to present counts only.

CAT-258  a contrast between two quantities that are not the same quantity
  note says: "the 6 per cent here is the chicken authors' restatement of them and is a different quantity from CAT-049's 61 per cent novel isoforms of known genes"
  the sentence a writer would need: the order-of-magnitude novelty contrast
    between the two catalogues, stated so that it does not collide with the 61 per
    cent the chapter already carries for the bovine one.
  why the claim cannot carry it: the claim says "47 per cent novel loci ... against
    about 6 per cent of predicted transcripts not matching a reference gene",
    which is correct but leaves the clash with CAT-049 invisible.

CAT-278  a count that does not survive publication
  note says: "Nowhere in the published paper does the string 78,199 appear, and its abstract puts a much smaller figure in the same sentence position, 33,984, relabelling those transcripts as plausible rather than high-confidence"
  the sentence a writer would need: that the GM12878 benchmark number later
    catalogues measure themselves against is 33,984, not the 78,199 of the
    preprint, and that the relabelling changed the claim's strength.
  why the claim cannot carry it: the claim is scoped to the preprint and states
    78,199. *Citable elsewhere*: LR-004 in `research/05-long-reads.yml` anchors
    the published 33,984, so the chapter can have the comparison if it cites both.

CAT-185  directional counts that exceed their own total
  note says: "The two directional counts exceed the 10,718 total because a single transcript can change more than once, which is also why the reversal counts exist."
  note says: "the cited line works from 10,718 transcripts, while document L26, where the 251,614-transcript compendium is defined, puts the overlap between the two biotype labels at 11,069"
  the sentence a writer would need: why 6,560 plus 5,463 is more than 10,718.
  why the claim cannot carry it: the claim prints all three numbers with no
    explanation, which reads as an arithmetic error. The 11,069 variant is an
    **uncited body line**.

CAT-187  a vocabulary size given two ways, the second caption-only
  note says: "Because the 71 is caption-only it cannot anchor anything, so the claim states the 70 from body text and the chapter should say about 70 or report the discrepancy as a discrepancy."
  note says: "The 54,815 figure here and the 54,840 stable-annotation figure in CAT-014 are different quantities from the same paper and must not be conflated."
  the sentence a writer would need: that the paper disagrees with itself about how
    many biotypes it found, and that two near-identical five-figure numbers in the
    chapter are different quantities.
  why the claim cannot carry it: **caption-only** for the 71, so the discrepancy
    cannot be stated as such; the 54,815/54,840 collision is note-only on both
    sides.

CAT-169  two figures that must not be chained
  note says: "The two figures count different things." and "so the two must not be chained, because what grew is not the quantity the 62 per cent measures"
  note says: "The line also leaves open whether the 10 per cent is a relative change or a change in percentage points."
  the sentence a writer would need: how much GENCODE's 3'-end evidence improved
    between releases 3c and 7.
  why the claim cannot carry it: the ambiguity is in the source, so this is an
    **absence** the chapter must state rather than a promotion.

CAT-201  two accuracy levels on the same submissions
  note says: "The last sentence sets this against CAT-200 from the same experiment; the two are different accuracy levels on the same submissions, not two independent results."
  the sentence a writer would need: that finding a gene was easier than getting
    its structure right — stated as one experiment's two readouts, not as
    corroboration.
  why the claim cannot carry it: the claim does make the contrast; the
    not-independent qualifier is note-only.

CAT-204  a top-ranked selection, so 3.2 per cent is a ceiling
  note says: "The 221 pairs were the top-ranked predictions, not a random sample, so 3.2 per cent is an upper bound on the yield of the predicted intergenic set rather than its average."
  the sentence a writer would need: that the real yield of unannotated predictions
    is below 3.2 per cent.
  why the claim cannot carry it: the claim says the organisers "ranked the top 200
    by their programs' exon-level specificity", which implies but does not state
    the bound.

CAT-243  a reproduction fraction that is a floor
  note says: "The paper notes the direct-RNA datasets were much shallower, so the fraction is a floor rather than a disagreement about what is real; it also reports expression concordance between the two protocols for the isoforms found in all three, R-squared 0.6832."
  the sentence a writer would need: that under 40 per cent three-way detection is
    a depth artefact rather than evidence against the novel models.
  why the claim cannot carry it: not in the claim, and without it the number reads
    as a 60 per cent failure rate. The R-squared is a second note-only figure on
    an **uncited body line** for this record.

CAT-263  the same problem, stated the other way
  note says: "Short reads cannot resolve full-length models, so this is a floor on reproduction rather than a verdict on the novel models."
  the sentence a writer would need: that 41 per cent short-read detection of
    novel-not-in-catalogue models is a platform limit.
  why the claim cannot carry it: not in the claim.

CAT-245  a three-and-a-half-fold gap that is an editorial choice
  note says: "Those authors say explicitly that they expect many of the 1,106 excluded models to be legitimate, so the three-and-a-half-fold gap between observed and reported is a stated editorial choice rather than a claim that the rest are artefacts."
  the sentence a writer would need: that 428 of 1,534 is a policy, and the authors
    expect much of the discarded 1,106 to be real — the chapter's whole argument
    in one record.
  why the claim cannot carry it: the claim gives only the counts and the threshold.
    On the lines already cited, so promotable, and it is the single highest-value
    promotion in the long-read block.

CAT-257  a filter whose two halves are only in the note
  note says: "The three discarded classes total 6,312 models, so the remaining reduction of about 13,000 came from filtering within the retained classes."
  the sentence a writer would need: that most of the 19,283-model reduction came
    from trimming inside retained classes, not from the three named artefact
    classes.
  why the claim cannot carry it: the claim gives 74,665 and 55,382 and names the
    three classes, so a reader will attribute the whole cut to them. Note also
    says "Table rows cited; quote is the totals row", so part of this is
    **caption-only**.

CAT-260  a one-directional agreement, and 80 against 83
  note says: "The paper gives the lncRNA agreement as over 80 per cent at document L84 and as about 83 per cent at document L76, so the two statements in one paper differ slightly; the lower figure is claimed."
  note says: "Agreement is one-directional in both comparisons, and the earlier study's full annotation was unavailable, which those authors say prevented a complete comparison."
  the sentence a writer would need: that the 89 and 80 per cent are one-way
    recoveries with no reverse figure, and that the paper gives the second one two
    ways.
  why the claim cannot carry it: the claim carries the complete-or-partial
    condition but not the direction or the variant figure.

CAT-227  a recovery rate with no reverse
  note says: "The 46 per cent is agreement in one direction only, the fraction of the smaller catalogue found in the larger, and the paper does not report the reverse fraction."
  the sentence a writer would need: how much of the larger catalogue the smaller
    one contains — the other half of any agreement statement.
  why the claim cannot carry it: **absence** in the source; the chapter must say
    the reverse is not published.

CAT-221 / CAT-223  a published figure that cannot be reconciled with its preprint
  note says: "The published figure is lower than the preprint's 98,372 recorded in CAT-222; the denominator wording is the same in both." (CAT-221)
  note says: "the two versions report this on different denominators and the published 10 per cent cannot be reconciled with the preprint from the abstract alone" (CAT-223)
  the sentence a writer would need: why the same work reports just over 70,000 and
    98,372 for what is described as the same quantity.
  why the claim cannot carry it: each claim states its own version's figure; the
    irreconcilability is note-only on both. The chapter's provenance passage needs
    it.

CAT-165 / CAT-168 / CAT-171 / CAT-197 / CAT-198  ratios the papers do not print
  note says: "the paper gives no ratio between them, so any statement of what share of reported readthrough events passed the rule is a computation rather than a cited figure" (CAT-165)
  note says: "All four counts are stated on the cited line and the paper gives no ratios between them." (CAT-168)
  the sentence a writer would need: the pass rate of each named rule — 120 of 358,
    7,183 of 18,046, 424 of 3,085.
  why the claim cannot carry it: the divisions are **note-writer's arithmetic**;
    the chapter may state them only if it says they are its own computation, which
    is exactly what the note tells the writer and the claim cannot.

CAT-186  what the 285 figure does not establish
  note says: "The 285 figure bounds how much of the deletion was contentious; it does not establish that the other deletions were correct, only that HGNC had not retained those identifiers either."
  the sentence a writer would need: that mass deletion was largely uncontentious.
  why the claim cannot carry it: the claim's last sentence comes close to that
    reading; the note's limit is **editorial judgement** and needs the hedge in
    the prose rather than a new record.

CAT-272 / CAT-262 / CAT-266 / CAT-269 / CAT-233 / CAT-231  smaller cases, same shape
  note says: "The remaining 55.6 per cent is unexplained by this analysis, which those authors ascribe to variation their method did not model, such as indels." (CAT-272)
  note says: "Those authors offer tumour heterogeneity and lack of coverage saturation as the two explanations and do not separate them." (CAT-262)
  note says: "the authors state that 76 per cent of discarded models failed more than one criterion" (CAT-266)
  note says: "such transcripts may exist in other populations below the level at which discovery would catch them" (CAT-269)
  note says: "The final catalogue is 48,232 isoforms across 11,760 genes including 15,535 novel-in-catalogue and novel-not-in-catalogue models." (CAT-233)
  note says: "The depth correlation itself is shown only in a figure, so no correlation coefficient is claimed here." (CAT-231)
  the sentence a writer would need: in order — the unexplained remainder of the
    personalised-genome gain; which of two explanations drives single-sample
    novelty; how redundant the filter criteria were; that population specificity
    is a detection statement; the cardiac catalogue's gene and novel-model counts;
    a coefficient for the depth correlation.
  why the claim cannot carry it: each is absent from its claim. The CAT-231
    coefficient is **caption-only** and not promotable; the rest are on cited
    lines or **uncited body lines** and are promotable.
```

---

## 4. An absence

Every one of these is a sentence of the form "the source does not say", which the
chapter needs more than it needs most positive numbers, and which no claim states.

```
CAT-230  "The paper states no per-transcript expression threshold for this count and names no donor count for the 30 tissues, which were poly(A) RNA bought in; both are absent from the text, not omitted here."
  needed sentence: that a 198,509-model novel set has no stated expression
  threshold and no donors behind it. The claim states the missing release only.

CAT-195  "The comparison figure the paper gives for short annotated coding sequences appears only in a figure legend and is therefore not recorded here."
  needed sentence: what fraction of short *annotated* coding sequences score
  positive on PhyloCSF, without which 2.4 per cent has no baseline.
  **Caption-only — not promotable.** The chapter must state the comparator is
  unavailable.

CAT-171  "No denominator is given for how many candidate regions were reviewed to reach those yields, which is the figure a reader would want"
  needed sentence: the hit rate of GENCODE's conservation screen.

CAT-206  "No denominator is given for the models over which the rate was estimated."
  needed sentence: what the 0.1 per cent false-positive budget is 0.1 per cent of.

CAT-190  "The 2,068 figure is promotions from model to known, not deletions; the paper gives no count for removals."
  needed sentence: how many RefSeq records are actually removed — in a record
  whose claim is about the removal rule.

CAT-178  "No count of affected models is given on the cited line"
CAT-173  "no count of transcripts removed by this specific filter is given on the cited line"
CAT-198  "No count is given for how many of the roughly 70 produced each kind of annotation change."
CAT-242  "The same line reports that a third assembler, FLAIR, also left the majority of models novel, but gives no figure in the text."
CAT-241  "the paper reports no per-transcript expression threshold for this count"
CAT-261  "The paper reports no per-transcript expression threshold for these per-sample fractions."
CAT-253  "The paper reports no expression threshold for these counts, only a fragment-removal filter."
  needed sentence: in each case, the threshold the catalogue's counts rest on, and
  for CAT-173 / CAT-178 / CAT-198 the size of the thing the rule acts on. All of
  these sit on cited lines and are promotable as a stated absence;
  CAT-242's FLAIR figure does not exist in the source at all.

CAT-238  "The merged reference's size, 270,682 transcripts, is given only in that figure's legend and is therefore not claimed here."
  needed sentence: what reference the 366-sample quantification ran against.
  **Caption-only — not promotable.**

CAT-270  "the robustness checks themselves are reported in supplementary figures, with the main text stating the outcome"
  needed sentence: what the robustness checks actually showed, as opposed to that
  they were passed. **Supplementary — not promotable.**

CAT-279  "Only the abstract was read: the per-sample depth, the donor overlap and the validation rule are in the body and were not opened, so no claim is made about them here."
  needed sentence: the depth and the validation rule behind 31,607 isoforms — and
  whether the ten donors overlap the cortex catalogue at CAT-244 to CAT-252.
  Promotable by reading the body; until then the record cannot support a
  comparison with any other catalogue.

CAT-259  "The complement of a novel fraction, and the chapter has no other example of it"
  needed sentence: that this is the chapter's only measurement of what a catalogue
  failed to see. **Editorial judgement** about the corpus, not promotable; the
  prose can only say it of the records it cites.
```

---

## 5. Notes that contradict their own claim

```
CAT-168  "GENCODE's pseudogene rule made agreement between three independently built sets the test"
  note says: "The three sets are not fully independent, since all three operate on the same reference assembly and HAVANA annotators see the computational output."
  The claim calls the three sets independently built; the note says they are not.
  A writer obeying the note cannot write the claim's own sentence. Record defect:
  the claim needs the word "independently" removed or qualified.

CAT-170  claim: "about 65 per cent of transcript start sites annotated in GENCODE 7 did not overlap any CAGE tag cluster" set "against about 62 per cent of coding loci having support at the 3' end"
  note says: "the two are not a matched pair despite being set against each other on the cited line"
  The claim performs the comparison the note forbids, and it also inherits the
  source's own polarity flip. This is the clearest claim-level defect in the block.

CAT-218  claim: "The clearest evidence that expansion has a price comes from comparing one catalogue with its own earlier self"
  note says: "The same applies to the characterisation of the newer annotation as larger and to the fact that the older RefSeq is not a subset of it, both of which sit on uncited lines."
  The claim's framing rests on a fact the note says is not anchored in this
  record. Either the lines are added or the framing has to go.

CAT-279  claim: "with spike-in calibration and a stated isoform-validation step standing in for an expression threshold"
  note says: "the per-sample depth, the donor overlap and the validation rule are in the body and were not opened"
  Tension rather than flat contradiction — the abstract can state that a step
  exists without the record knowing what it is — but the claim reads as though the
  rule were known. Worth a ruling before a writer leans on it.
```

---

## 6. Notes that contradict each other across two records

```
CAT-217 against CAT-359 (same paper, same line L39)
  CAT-217 note: "The claim therefore names no total." and "That is why this claim gives the 2,038 count and neither percentage."
  CAT-359 note: "2038 is 9.3 per cent of 21,958 and would be a far larger share of that subset, so the percentage belongs to the whole common set"
  CAT-359's claim states both the 21,958 total and the 9.3 per cent that CAT-217
  declines to print. CAT-217 does not forbid CAT-359's reading — it declines to
  choose between three totals — but the chapter now holds one record that says the
  total cannot be named and another that names it, from one line of one paper.
  Needs a ruling before either is written from.

CAT-216 against CAT-367 (same paper, same line L45)
  CAT-216 note: "the like-for-like pair is 56 against 30 per cent disagreement, not 44 against 30"
  CAT-367 note: "The 30 per cent is non-concordance, which these authors define to include both discordant and set-unique calls, so it is not the complement of the earlier 44 per cent agreement; the chapter should not subtract one from the other."
  CAT-216 constructs a 56 by subtraction and then names it the like-for-like
  partner of the 30; CAT-367 says the 30 is defined differently, which makes that
  pairing unsafe too. Both notes are trying to protect the same sentence and give
  opposite instructions. CAT-216's `figure_idea` still asks for a chart of "56 and
  30 per cent", a figure its own claim no longer states.

CAT-205 against CAT-323 (same paper, same line L138)
  CAT-205 note: "whose quote is the group definitions earlier on the same paragraph line while this record's is the rejected group's definition; the two quotes do not overlap"
  CAT-323 note: "states the same three group sizes and the same three validation rates, so the two are one finding recorded twice and the orchestrator should keep one of them"
  One side declares a legitimate shared anchor, the other declares a duplicate.
  Also CAT-323's note adds "a chapter quoting the 81 per cent should not also quote
  a denominator", which is the operational rule CAT-205's note states differently.

CAT-180 against CAT-181 on the scaffold question — no contradiction found.
  CAT-180 note says "Nothing in this paper or in CHESS 3's text states a scaffold
  rule for these GENCODE counts". CAT-181 note says of the same clause that it "is
  not established either way, and that clause has been dropped". The two agree, and both name the
  counting unit as the decisive reason. Recorded here because the brief expected a
  scaffold conflict: today's corrections appear to have resolved it.
```

---

## 7. Notes that are now stale

The two the brief named are both real, and there are seven more of the same kind:
a note describing a neighbouring record that today's corrections changed.

```
CAT-273  "the chapter's existing 27-to-52-per-cent range at CAT-032 is the span of these six numbers"
  CAT-032 no longer carries a 27-to-52-per-cent range: its note records that the
  range was removed today precisely because it is "the corner-to-corner span of a
  two-reference by three-platform grid". CAT-273's note, and its `figure_idea`
  ("to show that the chapter's quoted range is a corner-to-corner read of this
  grid"), describe a range that is gone. The substance is still worth keeping as a
  warning; the cross-reference is wrong.

CAT-222  "CAT-038 already records the abstract's rounded figure from L23 of this document"
  CAT-038 is now anchored to the published abstract at 175536821 L1 and, in its
  own words, "As corrected this record carries the panel and not the count". The
  figure CAT-222's note points at is no longer in that record, and the two records
  no longer share an anchor at all, so the pair-declaration sentence has nothing
  left to declare. This is the stale note describing a figure a corrected record no
  longer carries.

Stale pair-declaration statements — each says a neighbour fails to declare a
shared anchor, and each named neighbour now declares it:
  CAT-222 "CAT-038 does not declare the pair"      -> CAT-038 names CAT-222, and
    the shared anchor itself is gone (CAT-038 now cites 175536821 L1, not the
    preprint), so the statement is moot rather than merely wrong.
  CAT-227 "CAT-039 does not declare the pair"      -> CAT-039 names CAT-227.
  CAT-268 "CAT-043 does not declare the pair"      -> CAT-043 names CAT-268.
  CAT-270 "CAT-044 does not declare the pair"      -> CAT-044 names CAT-270.
  CAT-273 "Neither CAT-274 nor CAT-032 declares the three-way share" -> both do.
  CAT-274 "CAT-032 does not declare the share"     -> CAT-032 names CAT-274.
  CAT-205 "CAT-323 declares a pair with CAT-321 but not with this record" -> CAT-323
    names CAT-205 and goes further, calling the pair a duplicate.
  CAT-218 "none of those four records declares the relationship" -> CAT-355,
    CAT-360 and CAT-361 all name CAT-218; only CAT-356 does not.

Still accurate as written, checked: CAT-177 on CAT-368, CAT-179 on CAT-115,
CAT-180 on CAT-146, CAT-214 on CAT-362 and CAT-131, CAT-181 on CAT-378.
```

---

## 8. Qualifiers the claim already carries

A writer reaching for the note here would be duplicating the claim; worth saying
so because several of these notes read as though the claim were silent.

```
CAT-176  "that qualifier is in the quoted span and not only in this note" — the note says so itself.
CAT-166  the eukaryote scope and the manual-record scope are both in the claim.
CAT-172  "The characterisation of RefSeq and GENCODE is CHESS 3's" — the claim says
         "Those authors place RefSeq close to their own position".
CAT-177  "by the project's own account" is in the claim.
CAT-179  the gene-biotype counting unit is the claim's second sentence.
CAT-181  "CHESS 3's authors, arguing for their own valid-ORF rule" is in the claim.
CAT-183  "separately gives the project's standing totals" and "gives examples" are both in the claim.
CAT-188  gene-level counting and "by that point" are in the claim.
CAT-191  "The annotation projects' own account" is in the claim.
CAT-193 / CAT-194  the attribution and the operational-not-biological framing are in the claims.
CAT-198  "which the paper does not express as a proportion" is in the claim.
CAT-202  "the organisers call that result partly circular" is in the claim.
CAT-206  "tuned against a stated error budget rather than against an agreement rate" is in the claim.
CAT-207  the low-confidence selection and "those authors estimate" are both in the claim.
CAT-215  the claim states which comparison each pair belongs to — "Holding the
         Ensembl transcripts fixed and switching between Annovar and VEP" for the
         65 and 87 per cent, "across the two transcript sets" for the 79 and 83 —
         so the note's "not a single series" is largely carried. Only the software
         versions remain note-only.
CAT-228 / CAT-235 / CAT-239 / CAT-250 / CAT-271  each claim already carries the
         hedge, the conditioning, both thresholds or the unit split that its note
         restates.
CAT-253  the GENCODE v31 release is in the claim.
CAT-258  "The same laboratory's two non-human catalogues" is the claim's opening.
CAT-264  the permissive "at least one of the three" is in the claim.
CAT-269  the discovery-rule definition is the claim's opening clause.
```

---

## 9. Ledger, count and comparison

### 9.1 Ledger

One row per record, all 118. Verdict: **P** note-only and promotable (the fact is
on a line this record cites, or on one named body line it does not); **U**
note-only and not promotable (caption, table row, supplementary figure, or the
note-writer's own editorial judgement with no source anywhere); **X** no
promotion needed, the qualifier is carried by another record's *claim* and the fix
is a cross-citation; **N** nothing note-only that prose will need. Section is the
dominant class: prov = independence and provenance, scope, num = a forbidden
number or reading, absent = an absence.

```
161 P prov  | 162 P prov  | 163 P prov  | 164 P scope | 165 P num   | 166 P scope | 167 P prov
168 P prov  | 169 P num   | 170 P num   | 171 P absent| 172 N -     | 173 P absent| 174 N -
175 N -     | 176 N -     | 177 P prov  | 178 P prov  | 179 N -     | 180 P num   | 181 U scope
182 N -     | 183 P scope | 184 P scope | 185 P num   | 186 P num   | 187 U num   | 188 N -
189 U num   | 190 P absent| 191 N -     | 192 P scope | 193 N -     | 194 N -     | 195 U absent
196 P prov  | 197 P prov  | 198 P absent| 199 P scope | 200 X scope | 201 P num   | 202 N -
203 P scope | 204 P num   | 205 P num   | 206 P absent| 207 P num   | 208 P prov  | 209 P scope
210 P prov  | 211 U scope | 212 P scope | 213 P scope | 214 P num   | 215 P scope | 216 P prov
217 P num   | 218 P prov  | 219 U scope | 221 P num   | 222 X scope | 223 P num   | 224 P scope
225 P scope | 226 P scope | 227 P num   | 228 N -     | 229 N -     | 230 P absent| 231 U absent
232 N -     | 233 P num   | 234 N -     | 235 N -     | 236 P scope | 237 N -     | 238 U absent
239 N -     | 240 N -     | 241 P scope | 242 P num   | 243 P num   | 244 P scope | 245 P num
246 P num   | 247 P scope | 248 P num   | 249 N -     | 250 N -     | 251 P num   | 252 U scope
253 P absent| 254 P scope | 255 P scope | 256 P prov  | 257 U num   | 258 P num   | 259 U absent
260 P num   | 261 P absent| 262 P num   | 263 P num   | 264 P num   | 265 P prov  | 266 P num
267 P num   | 268 X scope | 269 P num   | 270 U absent| 271 N -     | 272 P num   | 273 P prov
274 N -     | 275 P scope | 276 P num   | 277 P prov  | 278 P num   | 279 P prov
```

### 9.2 Counts, derived from the ledger

- **92 of 118 records carry at least one note-only qualifier that prose will need**
  (80 P + 12 U).
- **80 need a promotion** — a new claim with its own source, lines, anchor and
  quote. Most are on lines the record already cites, so they are cheap.
- **12 cannot be promoted at all.** Nine because the fact is caption-only, a table
  row or a supplementary figure, which `SCHEMA.md` forbids as an anchor: CAT-181
  (the second counting region), CAT-187 (the 71 biotypes), CAT-195 (the comparator
  for 2.4 per cent), CAT-211 (the three releases), CAT-219 (the read length behind
  0.58 against 0.44), CAT-231 (the depth coefficient), CAT-238 (the merged
  reference size), CAT-257 (the 6,312 class total), CAT-270 (the robustness
  checks). Three because the note's qualifier is the note-writer's own judgement
  with no source: CAT-189 (churn tracks effort, not biology), CAT-252 (the
  splice-versus-ends split is partly the tool, in general), CAT-259 (the chapter's
  only measurement of its kind). For all twelve the chapter must state the absence
  or not write the sentence.
- **3 need only a cross-citation**, not a promotion: CAT-200 (its denominator is in
  CAT-199's claim), CAT-222 (release and counting unit are in CAT-039's claim),
  CAT-268 (its own claim carries what CAT-043 lacks).
- **23 need nothing**: CAT-172, 174, 175, 176, 179, 182, 188, 191, 193, 194, 202,
  228, 229, 232, 234, 235, 237, 239, 240, 249, 250, 271, 274.

Of the 92, these **32 are load-bearing** — the prose cannot make its point at all
without them, rather than making it less precisely: CAT-168, 170, 178, 180, 181,
196, 199, 205, 207, 208, 210, 214, 216, 217, 218, 225, 241, 242, 244, 245, 246,
248, 254, 255, 256, 264, 267, 273, 275, 277, 278, 279.

Separately, and not part of that count: 7 claim-level defects in section 5, 3
cross-record contradictions needing a ruling in section 6, 9 stale notes in
section 7, and 4 undeclared provenance relationships in section 1.1 that no
reading of the notes would have surfaced.

### 9.3 Comparison with chapter 8

The two numbers are not the same measurement and should not be subtracted. Mine is
one auditor's pre-hoc judgement of what prose *will* need; chapter 8's queue
(`research/reviews/ch08/PROMOTIONS.md`) is what nine writers asked for *after*
writing, which is a narrower and better-evidenced set — a writer only asks for what
a sentence actually blocked. For scale: chapter 8 held 282 records, all with notes,
and its queue holds 112 items across 72 distinct records, of which 14 are marked
TOP.

**My judgement is that this block is more exposed, qualitatively**, for two reasons
visible in the records rather than inferred from counts:

1. These notes are doing more work than chapter 8's. Many run two or three hundred
   words and contain a *rule for the prose* — "the chapter should give the two sets
   of counts rather than their difference", "no chapter sentence should compute on
   it", "the chapter must not line the two up as a single series", "a sentence
   written out of this note would carry that looseness into the chapter". A rule
   for the prose that lives in a note is unwritable by construction, and there are
   at least a dozen of them here. Chapter 8's notes more often held a missing fact,
   which a writer can ask for.
2. The provenance problem is denser. GENCODE, EGASP, LRGASP and the ancestry cohort
   are one overlapping author community, so almost every independence qualifier in
   section 1 is about the same handful of names — and four of those relationships
   are in no note and no claim, so no amount of obedient reading would surface
   them. That is the failure mode this pass exists to catch, and it is the part a
   writer cannot fix.

Against that, the mitigation here is larger: 80 of the 92 are promotable, most from
lines already read. The expensive residue is small and specific — the 12
unpromotable cases, the 4 undeclared provenance items, the 3 cross-record
contradictions, and the 7 claims that contradict their own notes, which need
rewriting rather than any promotion.
