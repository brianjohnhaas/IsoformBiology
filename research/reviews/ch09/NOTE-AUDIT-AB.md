# Chapter 9 note audit — block AB

Records audited: **CAT-001 to CAT-053 and CAT-101 to CAT-150** in `research/09-catalogs.yml`.
The range names 103 identifiers; **94 exist**. Nine are absent: CAT-004, CAT-013,
CAT-026, CAT-034, CAT-037, CAT-040, CAT-045, CAT-048, CAT-050. All 94 carry a `note:`,
and all 94 appear somewhere below.

This pass asks one question of each note: **if a writer obeys it, is there a sentence
it will need to write and cannot?** It does not ask whether the note is true; today's
correction pass settled that.

## How a note was counted

Every note in this block opens with a `tier:` line. Counting "a resource's own
statement" as a note-only qualifier by itself would return 94 and tell the orchestrator
nothing. So a tier line was counted **only where the claim sentence reads as a
measurement, comparison or evaluation in the book's own voice** — where a writer taking
the claim at face value would write an unattributed sentence the note says cannot stand.
Where the claim already attributes, hedges or scopes, the record is in section 8 instead.
One record, CAT-007, fails the rule by its own note's wording and is listed there too.

Three bins, and every reported item is in exactly one:

1. **note-only anywhere in the file** — no claim, in this block or outside it, carries it.
   These need promotion to a claim, or the sentence cannot be written. Sections 1 to 4b.
2. **carried by another record's claim** — needs a pointer in the writers' digest, not a
   promotion. Section 7. Two records (CAT-032, CAT-035) appear in sections 1e and 2 with
   their only item in this bin; each says so in place.
3. **carried by the record's own claim** — needs nothing. Section 8.

A record can appear in more than one class, so the class counts below overlap and do not
sum to the record total.

Claims outside the block were read before any item was assigned to bin 1: CAT-221,
CAT-222, CAT-223, CAT-227, CAT-256 to CAT-260, CAT-268, CAT-270, CAT-273, CAT-274,
CAT-324 and CAT-328, plus a grep of all 318 claims in the file for `v0.95` and for MANE
beside lncRNA or non-coding. Of the 62 `leads:` entries, 1 to 20 were read in full and
21 to 62 were screened by grep for this block's record ids and for absence wording;
everything the screen returned was then read. Section 9b reports what the leads hold
that no claim does.

Every `note says:`, `claim says:` and lead quotation in this file was sliced from the
YAML by script and asserted to be a byte-exact substring of the source field, normalised
for line folding only. None was retyped. 109 note quotations in sections 1 to 4b, and
every quotation in sections 5 to 9b, passed that assertion.

Ranked by how much the prose loses, in the four classes the brief sets out.

## 1. INDEPENDENCE AND PROVENANCE — Pozo / APPRIS (one laboratory, six records)

CAT-023  Benchmark of four selection rules, run by the group that builds the rule it ranks first.
  note says: "Not independent: this is the APPRIS group evaluating APPRIS, and the two curated rules are not independent of each other either (CAT-022)."
  the sentence a writer would need: that the benchmark was produced by the builders of one of the sets it scores, and that the two curated rules share an input rather than agreeing twice over.
  why the claim cannot carry it: The claim reports four agreement rates and their differing subsets in the book’s own voice and names no party at all.

CAT-023  The yardstick excludes the APPRIS tier that is itself derived from the yardstick.
  note says: "the cited lines exclude the APPRIS tier that is itself chosen from proteomics evidence, because the yardstick is proteomics"
  the sentence a writer would need: that the proteomics comparison was made against the APPRIS tiers not themselves derived from proteomics.
  why the claim cannot carry it: The claim says only that the rates are over different gene subsets; which tier was excluded, and why, is nowhere in it.

CAT-122  The chapter’s headline clinical-coverage figure (99.03 per cent) was measured by the builders of one of the two sets compared.
  note says: "Not independent: these authors build APPRIS, one of the two sets they evaluate, and the same group's PMC9486585 is already cited as CAT-023 and PMC8728124 as CAT-021 and CAT-022."
  the sentence a writer would need: that this figure, and three further records the chapter leans on, come from one laboratory, which built one of the sets under test.
  why the claim cannot carry it: The claim states the mapping result flatly ("the coding exons of APPRIS principal transcripts contained 114,387 of them") with no attribution of party.

CAT-123  The ClinVar gradient is not independent of the very convention it is used to test.
  note says: "the archive's variants were reported against reference transcripts chosen by submitting laboratories, so the gradient is not independent of the convention being tested"
  the sentence a writer would need: that the variants were called and reported against representative transcripts in the first place, so a gradient favouring those transcripts partly measures reporting practice.
  why the claim cannot carry it: The claim gives the gradient as a result; the circularity is the record’s own reasoning about the evidence and appears in no claim in the file.

CAT-123  Whether the source addresses that circularity was not established.
  note says: "whether those authors address that is not established here, since only the cited lines and the abstract were read"
  the sentence a writer would need: either that the authors acknowledge the ascertainment problem or that they do not.
  why the claim cannot carry it: The claim cannot say either; nothing was read that would settle it, and a writer who asserts one has invented it.

CAT-124  The same paper’s MANE arm is independent where its APPRIS arm is not.
  note says: "Not independent of APPRIS; independent of MANE, which these authors did not build."
  the sentence a writer would need: that the MANE result is the one arm of this laboratory’s analysis that does not evaluate its own product.
  why the claim cannot carry it: The claim presents the MANE finding as a parallel result ("MANE Select performs the same job as APPRIS") without distinguishing the two arms’ standing.

CAT-125  The "validation" is manual reading by the same group, with variants dropped along the way.
  note says: "The validation step is manual reading of the linked publications by those authors, not an experiment, and they removed variants whose papers did not mention them."
  the sentence a writer would need: that the misses were adjudicated by reading papers, by the same group, and that variants whose publications did not mention them were removed from the count.
  why the claim cannot carry it: The claim says only "after reading the supporting publications"; neither the party nor the drop rule is in it.

CAT-125  Same-laboratory duplication with CAT-023.
  note says: "Quantitative counterpart to the proteomics benchmark already recorded as CAT-023, from the same laboratory."
  the sentence a writer would need: that the proteomics benchmark and the clinical-variant count are two measurements by one group, not two lines of evidence.
  why the claim cannot carry it: Neither claim names a party, so the two read as independent corroboration.

## 1. INDEPENDENCE AND PROVENANCE — Frankish 2015: GENCODE comparing GENCODE with RefSeq

CAT-133  GENCODE’s annotators ran the GENCODE-versus-RefSeq comparison and wrote its recommendation.
  note says: "Not independent: those authors built GENCODE, and the paper's conclusion recommends GENCODE Comprehensive for discovery, so the comparison and the recommendation come from the same group."
  the sentence a writer would need: that the head-to-head and the recommendation that followed it come from one of the two parties compared.
  why the claim cannot carry it: The claim reads as a neutral comparison ("comparing GENCODE v21 against RefSeq Annotation Release 106") and names no party.

CAT-134  Same dependence on the coverage half of that comparison.
  note says: "Not independent: those authors built GENCODE."
  the sentence a writer would need: the same attribution attached to the 68/82 per cent shared-fraction result.
  why the claim cannot carry it: The claim names only the two releases compared.

CAT-135  Same dependence on the set-composition half.
  note says: "Not independent: those authors built GENCODE."
  the sentence a writer would need: the same attribution attached to the three-to-one and one-half ratios.
  why the claim cannot carry it: The claim names only the two releases compared.

CAT-108  The operational definition of GENCODE Basic that CAT-133 to CAT-135 rest on comes from GENCODE’s own annotators.
  note says: "Those authors are GENCODE's own annotators: Frankish, Mudge, Guigo and Harrow all appear on GENCODE's annotation papers."
  the sentence a writer would need: that the definition of the filtered set, the comparison run on it and the recommendation drawn from it are all one group’s.
  why the claim cannot carry it: The claim describes the tag and the study’s scope but says nothing about who wrote either.

## 1. INDEPENDENCE AND PROVENANCE — EMBL-EBI / MANE / Ensembl / GENCODE reporting on themselves

CAT-016  The only measurement of pre-MANE disagreement was made by the two parties whose pipelines disagreed.
  note says: "Not independent in any sense: the groups measuring the disagreement are the groups that made the two selections."
  the sentence a writer would need: that the one quantification of how far RefSeq and Ensembl diverged before MANE comes from the two groups that made both selections.
  why the claim cannot carry it: The claim says the pipelines were "separately designed" — which points the other way — and never says who did the measuring.

CAT-017  MANE’s coverage figure is MANE reporting on MANE.
  note says: "Not independent: MANE reporting on MANE."
  the sentence a writer would need: that the 97 per cent is the project’s own statement about its own set.
  why the claim cannot carry it: The claim gives the figure, the gene count and the release without attribution of party.

CAT-017  The 97-versus-78 per cent conflict cannot be reconciled, and no source read maps the two counters.
  note says: "No source read states how the two counters map onto each other, so both figures must be reported with their own releases rather than reconciled."
  the sentence a writer would need: that the two coverage figures are counted against different release series and that nothing read connects them — an absence, stated in the book’s voice.
  why the claim cannot carry it: Neither CAT-017 nor CAT-102 asserts the absence; each claim carries only its own figure and its own release.

CAT-102  The two sides of that 19-point conflict share a laboratory.
  note says: "Not independent of CAT-017: Hunt et al. and Morales et al. share the EMBL-EBI annotation group."
  the sentence a writer would need: that the conflicting figures are not two groups disagreeing but one group’s two documents.
  why the claim cannot carry it: The claim attributes one figure to "An Ensembl Variant Effect Predictor tutorial" and the other record to MANE, which reads as two sources.

CAT-101  Ensembl Canonical and MANE Select are said to coincide by Ensembl’s own group leaders, in a tutorial.
  note says: "The authors include Ensembl group leaders (Cunningham, Flicek, Yates), so this is the resource describing itself, not an outside assessment, and the document is a tutorial rather than a primary report."
  the sentence a writer would need: that the coincidence of the two sets is the resource’s own account of its own rule, and that the document is a tutorial.
  why the claim cannot carry it: The claim states the coincidence as a fact about the two sets, in the book’s voice.

CAT-106  MANE’s authors are the people who ran, and froze, the two predecessors they describe as insufficient.
  note says: "Not independent in any sense: NCBI and EMBL-EBI ran CCDS and LRG as well as MANE, and the same line records that the two groups' leaders decided to freeze LRG."
  the sentence a writer would need: that the verdict on CCDS and LRG, and the decision to stop expanding LRG, come from the same two groups that then built the successor.
  why the claim cannot carry it: The claim attributes the positioning to "MANE’s authors" but states LRG’s freeze as a plain fact about LRG.

CAT-103  The account of CCDS’s voting rule comes from the voters.
  note says: "Authors span NCBI, EMBL-EBI, HGNC and MGI, which is to say the groups whose agreement is being measured."
  the sentence a writer would need: that the description of how disagreements are settled is given by the groups doing the settling.
  why the claim cannot carry it: The claim carries the negotiated character of the agreement (correctly) but not who reports it.

CAT-130  MANE’s authors chose the two comparators and read the divergence as supporting their own project.
  note says: "Not independent: MANE's own authors built MANE and chose the two resources to compare it against, and they read the divergence as affirming their collaboration's aims."
  the sentence a writer would need: that the comparison was designed and interpreted by the party whose standard it vindicates.
  why the claim cannot carry it: The claim records that the authors picked the resources, but not that they also drew the conclusion in their own favour.

CAT-149  The five-point MANE coverage series is one consortium reporting on itself.
  note says: "Not independent of CAT-017 or CAT-110: GENCODE, Ensembl and MANE share the EMBL-EBI annotation group, and the same authors co-authored the MANE paper."
  the sentence a writer would need: that the coverage series drawn from GENCODE, Ensembl and MANE reports is one group’s successive statements, not several sources converging.
  why the claim cannot carry it: Each claim attributes its figure to a differently named report, which is exactly what makes the series look corroborated.

CAT-150  The MANE/UniProt mismatch count is reported by one of the two parties.
  note says: "tier: resource's own cross-database comparison, reported by one of the two groups involved."
  the sentence a writer would need: that the party reporting the 267 mismatches, and reporting that UniProt then moved, is one of the two compared.
  why the claim cannot carry it: The claim carries the resolution direction (good) but not who reports it.

CAT-120  GENCODE’s 2012 comparison against UCSC and RefSeq is GENCODE’s own.
  note says: "tier: resource's own comparison against two other catalogues, by the group that built one of them."
  the sentence a writer would need: that the 33,977-transcript gap is reported by the builders of the set that holds them.
  why the claim cannot carry it: The claim says "the two main human catalogues disagreed" and names no party.

CAT-046  The Perspective the chapter uses as a warning shares authors with both bodies of evidence it warns about.
  note says: "the author line names one author of the GENCODE 2025 report behind CAT-007 to CAT-012, CAT-051 and CAT-052 and one author of the LRGASP paper behind CAT-024 to CAT-030, and both of those two appear on the LRGASP author list"
  the sentence a writer would need: that this is not outside corroboration of either the GENCODE records or the LRGASP records.
  why the claim cannot carry it: The claim’s "jointly warn" licenses the joint reading but not the negative one; no claim says the Perspective is not independent of the records beside it.

CAT-140  Agreement between MANE Select, APPRIS and clinical practice is partly agreement with MANE’s own inputs.
  note says: "agreement between MANE Select and APPRIS is partly agreement with an input, and agreement between MANE Select and the transcript laboratories already report (CAT-130) is partly the same"
  the sentence a writer would need: that CAT-130’s 62.3 per cent agreement with the most-used ClinVar transcript is partly built into the RefSeq Select ranking.
  why the claim cannot carry it: CAT-140’s claim lists the scoring inputs and CAT-022’s carries the APPRIS half, but no claim connects prior clinical use to the ClinVar comparison.

CAT-015  The reason MANE exists is the authors’ framing, which the claim states as fact.
  note says: "The clinical-reporting problem it names is those authors' own framing of why the set exists."
  the sentence a writer would need: that the absence of an agreed default transcript is how MANE’s builders describe the problem they set out to solve.
  why the claim cannot carry it: The claim asserts it directly ("MANE exists because clinical reporting had no agreed default transcript"), so the note contradicts its own claim’s register; see section 5.

## 1. INDEPENDENCE AND PROVENANCE — Page et al.: one tabulation, six records, and a reanalysis of other people’s data

CAT-114  CAT-113 and CAT-114 are one measurement at two biotypes.
  note says: "Companion to CAT-113 at the protein-coding biotype, from the same ten sampled releases, so the two are one measurement at two biotypes rather than two results."
  the sentence a writer would need: that the whole-annotation and protein-coding growth series are one tabulation of one set of releases.
  why the claim cannot carry it: Both claims read as standalone results, so a chapter citing both counts the same work twice.

CAT-137  CAT-137 and CAT-114 are one measurement at two levels.
  note says: "Gene-level counterpart to CAT-114's transcript-level losses, from the same ten sampled releases, so the two are one measurement at two levels and not two independent results."
  the sentence a writer would need: the same statement for the gene-level losses.
  why the claim cannot carry it: Neither claim names the shared tabulation.

CAT-138  The expression evidence is the GTEx long-read dataset reprocessed by authors who did not generate it.
  note says: "The expression data are the 88-sample GTEx long-read set reprocessed by those authors, of which 58 samples across nine tissues were used."
  the sentence a writer would need: that the quantification is a reanalysis of the same 88-sample GTEx long-read set the chapter already cites at CAT-038 and CAT-039, with 58 of those samples used.
  why the claim cannot carry it: The claim says "nine GTEx tissues examined" and nothing about whose data or how many samples, so a chapter treats CAT-138 and CAT-038/039 as independent.

CAT-139  Same reanalysis provenance for the DYM case.
  note says: "Scope: one gene, long-read GTEx data reprocessed by those authors, nine tissues, threshold median unique counts above one and at least one count per million."
  the sentence a writer would need: that the DYM percentages come from the same reprocessed GTEx long-read data and rest on a stated expression threshold.
  why the claim cannot carry it: The claim gives the percentages and says the isoform "cleared the expression threshold" without stating the threshold or the dataset.

CAT-113  The one positive-independence statement for the growth series.
  note says: "tier: re-tabulation of ten published annotation releases by a third party, who built none of them."
  the sentence a writer would need: that this series, unlike the GENCODE and Ensembl release tables, was counted by outsiders.
  why the claim cannot carry it: The claim names only the releases; the chapter cannot say which of its growth points are self-reported.

## 1. INDEPENDENCE AND PROVENANCE — self-description read as measurement, and the positive cases

CAT-008  TAGENE’s near-manual quality is the project’s own target, never externally assessed.
  note says: "The comparison with manual curation is the project's own and is not an external assessment."
  the sentence a writer would need: that no outside assessment of TAGENE against manual curation was read, so the quality statement is the project’s aim.
  why the claim cannot carry it: The claim says the pipeline was "built specifically so that" models could approach manual quality, which a writer can easily promote to an achieved result.

CAT-032  Isopedia’s before-and-after novel fractions both rest on GENCODE-guided assemblies.
  note says: "All six rest on StringTie assemblies of one individual guided by GENCODE V49, so neither the before nor the after is independent of that guide."
  the sentence a writer would need: that the assemblies being scored against GENCODE were themselves built with GENCODE as the guide.
  why the claim cannot carry it: The claim says "one individual’s transcript assemblies" without saying how they were produced; CAT-274’s claim does carry the guide (see section 7).

CAT-033  The fix for the circularity the authors name is scored against their own catalogue.
  note says: "the measurement those authors offer is CAT-032's, and it is not independent of their own catalogue"
  the sentence a writer would need: that the measured reduction in novelty is a reduction against the authors’ own index.
  why the claim cannot carry it: CAT-033’s claim carries only the argument, and CAT-032’s claim names no party.

CAT-136  An agreement rate reported as reassurance by a party with a stake in the answer.
  note says: "Those authors built neither, and they cite the agreement as reassurance about their own targeting strategy rather than as a result."
  the sentence a writer would need: that the 85.7 per cent is incidental to that paper’s purpose and was offered as reassurance about its own design.
  why the claim cannot carry it: The claim presents it as a measured agreement rate between two conventions.

CAT-131  The chapter’s one fully independent head-to-head.
  note says: "Independent of both catalogues: these authors built neither RefSeq nor Ensembl, which distinguishes this from CAT-130 and CAT-133 to CAT-135."
  the sentence a writer would need: that this comparison, unlike the others in the chapter, was run by a party that built neither set.
  why the claim cannot carry it: The claim names the releases and the tool but not the standing of the authors; the chapter cannot say "this one is independent" either.

CAT-109  The one tabulation of six transcript conventions by outsiders.
  note says: "These authors built none of the six sets, which is unusual for this chapter."
  the sentence a writer would need: that the six-way comparison was made by a group with no stake in any of the sets.
  why the claim cannot carry it: The claim calls them "An outside group that had to choose CRISPRi targets", which is close, but the comparative point about the chapter is not available.

CAT-112  Positive independence for the RefSeq/Ensembl size pair.
  note says: "These authors built neither set, which is what makes the pair usable"
  the sentence a writer would need: that the size comparison comes from a third party.
  why the claim cannot carry it: The claim says "one published comparison" and no more.

CAT-128  Positive independence for the CRISPRi failure rate.
  note says: "They built none of the annotation sets involved."
  the sentence a writer would need: that the measured cost of targeting the representative transcript was measured by people with no stake in the annotation.
  why the claim cannot carry it: The claim attributes it to "A group designing CRISPR interference libraries" without the independence point.

CAT-024  LRGASP is the least conflicted comparison in the chapter — a comparative judgement no claim carries.
  note says: "That separation is on the cited line and is what makes this the least conflicted comparison in the chapter"
  the sentence a writer would need: that of all the comparisons the chapter reports, this is the one with scorers separated from participants.
  why the claim cannot carry it: The claim carries the separation itself (correctly) but not its standing relative to the chapter’s other comparisons.

CAT-007  Nothing in GENCODE’s account of its own workflow is independent of GENCODE.
  note says: "A description of workflow history, not a measurement, and nothing here is independent of GENCODE."
  the sentence a writer would need: that the account of how the annotation was produced is the project’s own.
  why the claim cannot carry it: The claim reads as a fact about GENCODE’s history in the book’s voice.

## 2. A SCOPE THAT DECIDES THE SENTENCE

CAT-005  The denominator of the switching rate cannot be settled.
  note says: "The denominator is given only as protein-coding genes; whether that means all of them or those with a predominant transcript called in this dataset cannot be settled from the line"
  the sentence a writer would need: that "nearly three quarters" is of protein-coding genes on an unresolved denominator — all of them, or only those with a predominant transcript called in this dataset.
  why the claim cannot carry it: The claim reads general ("nearly three quarters of human protein-coding genes"), which is the wider of the two readings.

CAT-031  The population panel is dominated by two tissues.
  note says: "the cited line shows the panel dominated by blood and brain, so recurrence in this catalogue is recurrence across the tissues it happens to hold"
  the sentence a writer would need: that recurrence in this index means recurrence across a panel mostly of blood and brain.
  why the claim cannot carry it: The claim says "1,007 public human transcriptomes ... across 37 tissue contexts", which reads as breadth.

CAT-035  The immune atlas comes from one donor.
  note says: "tier: a catalogue's own count of what it detected, from one donor."
  the sentence a writer would need: that the 159,369 isoforms and the 78 per cent novelty share come from a single individual.
  why the claim cannot carry it: The claim names 29 cell subsets and peripheral blood but no donor count; CAT-036’s claim does carry it (section 7).

CAT-036  The second-individual validation also changed sequencing device.
  note says: "a catalogue's own validation of itself against one independent sample from a second individual, on a different sequencing device"
  the sentence a writer would need: that the 85.0 and 30.6 per cent reproduction rates mix a change of individual with a change of platform.
  why the claim cannot carry it: The claim attributes the gap to individual and cell-type scope alone.

CAT-121  The rank distribution is pooled over nine tissues, not per tissue.
  note says: "Ranks are per gene over the nine tissue types in GTEx V9, not per tissue."
  the sentence a writer would need: that MANE Select "ranks first" means first once per gene across the nine-tissue panel, not in a given tissue.
  why the claim cannot carry it: The claim gives the rank counts with no statement of what a rank is over.

CAT-121  The source uses its two denominators interchangeably.
  note says: "the paper uses them loosely: L31 calls 16,398 matched transcript records while L38 calls the same figure matched protein-coding genes"
  the sentence a writer would need: that the 16,398 is called transcript records in one place and protein-coding genes in another.
  why the claim cannot carry it: The claim prints both denominators as given, so the looseness is invisible and the chapter may pick either word.

CAT-131  The 85 and 44 per cent match rates are over one clinical cohort’s variant spectrum.
  note says: "The variants come from 276 whole genomes in one clinical sequencing project, so the match rates are over that cohort's variant spectrum."
  the sentence a writer would need: that the discordance rates are over 276 genomes from one project, not over variation in general.
  why the claim cannot carry it: The claim gives "80,981,575 variant calls" with no cohort at all, which reads as a generic variant set.

CAT-133  What "RefSeq NXR" includes, and which exome set was used, decides what the comparison means.
  note says: "RefSeq NXR means all RefSeq transcripts at protein-coding genes including the automated XM models, as that paper's Table 1 defines it; the exome set is NHLBI ESP."
  the sentence a writer would need: that the RefSeq side of the comparison includes automated XM models, and that the exome figures are from NHLBI ESP.
  why the claim cannot carry it: The claim says "RefSeq NXR" and "the exome figures" without expanding either, so prose would either leave the term unexplained or explain it from the note.

CAT-110  MANE has stopped being protein-coding only — no claim in the file says so.
  note says: "The same line records that MANE began assigning Select transcripts to clinically important lncRNAs, released in MANE v1.4 in Ensembl release 113, which breaks the set's original protein-coding-only scope."
  the sentence a writer would need: that MANE Select now extends to clinically important lncRNAs from v1.4, so the set’s scope has changed.
  why the claim cannot carry it: No claim in the file carries it. A grep of all 318 claims for MANE beside lncRNA or non-coding returns a single hit, CAT-129, which is about start-site crowding and not about MANE’s scope. The scope change lives in CAT-110’s and CAT-111’s notes and in lead 12.

CAT-111  The non-coding half of the same scope change.
  note says: "The same line records MANE v1.4 as containing 50 disease-associated non-coding genes."
  the sentence a writer would need: the count of disease-associated non-coding genes in MANE v1.4.
  why the claim cannot carry it: Same as above: the figure exists only in this note and in lead 12.

CAT-130  The MANE version label for this paper’s results exists only in notes.
  note says: "The MANE release is not named on this line; the paper's results are reported for MANE v0.95."
  the sentence a writer would need: the MANE version the 62.3 per cent and the 97 per cent coverage figure belong to.
  why the claim cannot carry it: No claim in the file contains "v0.95" — it appears only in the notes of CAT-018, CAT-102, CAT-110, CAT-130 and CAT-149, while CAT-017’s claim dates its figure by calendar month instead. In a chapter whose thesis is that a count needs its release, the release label is not citable.

CAT-142  Which transcript set the 87,814 describes cannot be settled.
  note says: "Do not read this as a GENCODE Basic count, although the file named on the same line is gencode.v40.basic.annotation.gff3"
  the sentence a writer would need: that the count comes from a file named basic, and that whether it describes Basic or the comprehensive set is unresolved.
  why the claim cannot carry it: The claim attributes it to "the GENCODE V40 dataset", which reads as the whole annotation.

CAT-049  The bovine percentages are transcript-level and cannot be set beside a novel-loci share.
  note says: "so neither is comparable with a novel-loci percentage from another study, which is the trap the chicken comparison sets"
  the sentence a writer would need: that the 21 and 61 per cent are transcript-level and are not comparable with the chicken catalogue’s 47 per cent novel loci.
  why the claim cannot carry it: The claim gives both percentages without saying what they cannot be compared with; CAT-258’s claim does say the two catalogues share a laboratory (section 7).

CAT-049  The bovine catalogue missed a substantial fraction of reference loci.
  note says: "The same abstract reports that transcription was not detected at a substantial fraction of reference loci despite the tissue panel, which bounds how complete the catalogue is."
  the sentence a writer would need: that the same catalogue failed to detect transcription at a substantial share of reference loci.
  why the claim cannot carry it: The claim carries only what was found, so the catalogue reads as near-exhaustive. CAT-259 carries the equivalent for chicken, and its own note claims the chapter has no other example — see section 6.

CAT-039  The 77 per cent novel share is a preprint figure the version of record does not restate.
  note says: "the published abstract of the same work replaced the preprint's count of unannotated transcripts for annotated genes with a much lower one (CAT-038, CAT-221) and gives neither a total transcript count nor a novel percentage. Whether the version of record still supports this ratio therefore cannot be checked."
  the sentence a writer would need: that the published version reports neither a total transcript count nor a novel percentage, so this ratio cannot be checked against it.
  why the claim cannot carry it: The claim says "In the preprint of that survey", which flags the source but not the absence in the journal version.

CAT-107  Ensembl and GENCODE describe the contents of GENCODE Basic differently.
  note says: "Wider than the description recorded in the 09-catalogs leads from PMC11701607 L122, which says only that Basic holds models annotated as protein-coding and considered full-length and is silent about non-coding loci."
  the sentence a writer would need: that the two accounts of what Basic contains differ, and that only Ensembl’s extends it to non-coding loci.
  why the claim cannot carry it: CAT-107’s claim gives Ensembl’s wider account as the definition; the narrower GENCODE wording it is wider than sits in a lead (lead 3), which is not citable, so the divergence cannot be stated at all.

CAT-038  No full text of the version of record was reachable.
  note says: "a read of that pmcid returned nothing, so no full text of the published version was reachable by direct read"
  the sentence a writer would need: that the published version is held as an abstract only and its full text could not be read, which is why every detail beyond the abstract comes from the preprint.
  why the claim cannot carry it: The claim says the breadth "cannot be read from the version of record’s abstract alone" but not that nothing beyond that abstract was reachable.

## 3. A NUMBER THE NOTE FORBIDS, OR FORBIDS READING A PARTICULAR WAY

CAT-143  The MANE Plus Clinical series is in two units and must not be plotted as one line.
  note says: "the Plus Clinical set now has three version-labelled values, but in two units: 55 is a gene count and 58 and 64 are transcript counts, so they cannot be plotted as one line"
  the sentence a writer would need: that 55, 58 and 64 are not three points on one series, because the first counts genes and the others transcripts.
  why the claim cannot carry it: Each of the four claims (CAT-018, CAT-052, CAT-110, CAT-143) states its own figure with its own unit; nothing states that the units differ, and the chapter’s best evidence that one transcript is sometimes insufficient is exactly this growth.

CAT-018  Same prohibition from the earliest point in that series.
  note says: "The unit is genes, not transcripts, which matters because the later GENCODE report's figure for this same set counts transcripts (CAT-052): the two are not points on one series."
  the sentence a writer would need: that the 55 is a gene count and the later figures are not.
  why the claim cannot carry it: The claim gives "released for 55 genes", correctly, but nothing forbids the subtraction that the next record invites.

CAT-052  The arithmetic the chapter wants is a gene count subtracted from a transcript count.
  note says: "the figure it was compared against is a count of genes in a different paper (CAT-018), not an earlier count of transcripts, so the earlier claim subtracted a gene count from a transcript count"
  the sentence a writer would need: that no quantified growth of the Plus Clinical set can be stated from these records.
  why the claim cannot carry it: The claim still asserts unquantified growth ("grows as pathogenic variants accumulate"), which invites a writer to supply the numbers.

CAT-116  Transcripts per protein-coding gene must not be computed here — though CAT-115’s claim computes exactly that.
  note says: "Per-gene figures of 8.65 for GENCODE 41 and 8.76 for GENCODE 47 are my division of these counts and are not stated in the source, so they are not in the claim."
  the sentence a writer would need: the per-gene series the chapter’s figure idea asks for, across GENCODE 35, 41 and 47.
  why the claim cannot carry it: CAT-115’s claim carries a computed 7.7 per gene while this note forbids the same division on the later tables, so the series is available at one point only. See section 6.

CAT-115  GENCODE 35 and GENCODE 41 totals are not stated to be on the same counting rule.
  note says: "so a GENCODE 35 total and a GENCODE 41 total are not stated to be computed on the same rule and should not be plotted as one series without saying so"
  the sentence a writer would need: that the GENCODE 35 and GENCODE 41 totals may not be on one rule, because the earlier caption states no readthrough exclusion.
  why the claim cannot carry it: Both claims print their totals; neither says the rules may differ, and the comparison is the chapter’s growth table.

CAT-146  The 584-gene fall in protein-coding genes is partly a change of rule.
  note says: "but the two tables state different inclusion rules so that difference is partly a change of rule"
  the sentence a writer would need: that the drop from 19,954 to 19,370 protein-coding genes is partly a rule change, not only a withdrawal of genes.
  why the claim cannot carry it: The claim states the GENCODE 41 counts and CAT-115 the GENCODE 35 counts; the subtraction is left to the writer with no caveat attached to either.

CAT-111  The 121,000 new transcripts must not be divided into the release-table totals.
  note says: "it is not comparable with CAT-116 without care, because the GENCODE release tables count every transcript at a protein-coding gene while this line counts protein-coding transcripts and names no base figure"
  the sentence a writer would need: the share of the annotation that the long-read jump represents.
  why the claim cannot carry it: The claim gives 121,000 and a 2.4-fold increase with no base; CAT-116’s claim gives totals on a different counting rule, and nothing stops a writer dividing one into the other.

CAT-111  The ordering must not be read as cause.
  note says: "Note the ordering: the default changed at release 114 and the increase is reported for release 115, so the chapter must not say the increase caused the switch"
  the sentence a writer would need: that the switch to GENCODE Primary preceded the release in which the increase is reported.
  why the claim cannot carry it: The claim says the increase "necessitated the GENCODE Primary methodology" and then reports the default change at the earlier release, which reads as cause and effect.

CAT-124  The paper gives two totals for the same quantity.
  note says: "The paper gives two different totals for PubMed-supported pathogenic variants, 33,736 on this line for the MANE Select analysis and 34,833 at L37 for the APPRIS analysis, and states no reason for the difference, so do not assert one."
  the sentence a writer would need: that the APPRIS and MANE arms are computed on different totals of PubMed-supported pathogenic variants, with no reason given.
  why the claim cannot carry it: CAT-124’s claim prints 33,736 and CAT-125’s percentages are computed on both totals, so a chapter printing them together produces an arithmetic inconsistency it cannot explain.

CAT-125  The two miss rates do not share a denominator and must not be recomputed.
  note says: "Quote both percentages as the paper reports them and do not recompute either."
  the sentence a writer would need: that 0.139 and 0.411 per cent are not over one denominator, so the three-fold difference is not a ratio of two comparable rates.
  why the claim cannot carry it: The claim prints both percentages and the words "three times as many", inviting exactly the recomputation the note forbids.

CAT-130  The denominator of the 62.3/37.7 per cent split is unstated and the two candidates disagree.
  note says: "The denominator is not stated on this line: 2,945 plus 1,779 is 4,724 by addition, while the same paper's L17 puts the manually curated clinically relevant gene set at 3,803, so do not assert either as the denominator."
  the sentence a writer would need: how many disease genes the comparison covered.
  why the claim cannot carry it: The claim deliberately says only "the manually curated disease-associated genes reviewed", so a writer wanting a number has none and the note’s two candidates are not citable.

CAT-134  The 68 and 82 per cent shared fractions are over different variant sets.
  note says: "The denominators differ between the two comparisons because each is the union of the pair being compared, so 1.36 million and 1.1 million are not the same set of variants and the two percentages are not directly subtractable."
  the sentence a writer would need: that restricting GENCODE to Basic raises the shared fraction, without presenting 68 and 82 per cent as the same variants.
  why the claim cannot carry it: The claim prints both percentages with both unions, but nothing says they are not subtractable, and the fourteen-point gap is the result the chapter wants.

CAT-133  The discordance percentage pairs likewise have different denominators.
  note says: "The two pairs of percentages have different denominators, since each is the set of variants mapping to both members of that pair."
  the sentence a writer would need: that 3.1 against 1.1 per cent is not a like-for-like reduction.
  why the claim cannot carry it: The claim gives all four percentages in one sentence with no denominator caveat.

CAT-145  No percentage of stable identifiers may be computed.
  note says: "the paper does not state which of the two it is a fraction of, so do not compute a percentage"
  the sentence a writer would need: the share of transcript identifiers that survived between releases.
  why the claim cannot carry it: The claim gives 14,007 and CAT-121’s claim gives both candidate denominators, so the division is one keystroke away and is forbidden only here.

CAT-144  The 1,010 and the 3,153 must not be added.
  note says: "whether they sit inside the 3,153 is not stated, so the two counts must not be added"
  the sentence a writer would need: a single count of genes where the representative transcript is not the expressed one.
  why the claim cannot carry it: The claim gives both counts in one sentence, and the note’s prohibition on adding them is nowhere in it.

CAT-020  Which figure is the real disagreement count.
  note says: "the number for genuine disagreement about which isoform is highest is the 3,153, not the difference between the matched-gene count and the agreeing count"
  the sentence a writer would need: that the disagreement count is 3,153 and not the 4,838 a reader gets by subtracting from the matched-gene total.
  why the claim cannot carry it: The claim prints 18,083, 16,398, 13,245, 3,153 and 1,685 together and licenses any subtraction among them.

CAT-053  The GENCODE-version series cannot be joined to the Ensembl-release series.
  note says: "The counter is the GENCODE version number, so this series cannot be concatenated with the Ensembl-release series of CAT-113."
  the sentence a writer would need: one growth curve from 2008 to the present.
  why the claim cannot carry it: CAT-053 and CAT-113 each claim their own endpoints; the prohibition on joining them exists only in their notes and in lead 7, so the chapter’s most natural figure has no licence and no stated reason it cannot be drawn.

CAT-113  The same prohibition from the other end, plus the limits of the series.
  note says: "This is the only transcript-level, single-method, multi-release series located and it is anchorable at its endpoints only: the per-year values are in Figure 1c and Supplemental Table S1."
  the sentence a writer would need: that this is the only single-method transcript series available and that only its endpoints are citable.
  why the claim cannot carry it: The claim carries the endpoints and three interval figures; that nothing between them may be used, and that no better series exists, is note-only.

CAT-113  Models "no longer present" may merely have been re-identified.
  note says: "so no-longer-present here may mean re-identified rather than withdrawn, which is the same identifier trap the chapter already meets in CAT-020"
  the sentence a writer would need: that the 2,091 lost isoform annotations may be re-identified rather than withdrawn.
  why the claim cannot carry it: The qualifier is in CAT-141’s claim for genes only; at the transcript level (CAT-113, CAT-114, CAT-137) it is note-only, and the chapter’s sentence is about transcripts.

CAT-041  Three figures in one paper round to the same pair.
  note says: "Two other figures in the same paper round to the same pair and do not mean this"
  the sentence a writer would need: that the six per cent is of transcribed genomic locations and not of novel loci, and that the paper prints two other figures that round alike.
  why the claim cannot carry it: The claim carries its own denominator but nothing about the confusable ones, so a writer who meets another six per cent cannot tell them apart.

CAT-002  The 37 per cent counts transcripts, and a different 37 per cent counts junction chains.
  note says: "a chapter printing one percentage must say whether it counts transcripts or junction chains"
  the sentence a writer would need: that the percentage printed counts transcripts, distinct from the junction-chain share on the same line that rounds to the same figure.
  why the claim cannot carry it: The claim is internally clear but silent about the collision, and CAT-003’s claim gives the junction-chain finding without a figure.

CAT-003  Novelty on the splicing axis is the least corroborated.
  note says: "the splicing axis is both the commonest novelty and the least corroborated, which is why novel on one axis is not comparable with novel on another"
  the sentence a writer would need: that the commonest class of novelty is also the one with least support outside the annotation.
  why the claim cannot carry it: The claim carries only the ranking of how often each axis is unannotated; the corroboration half is on the same line but in no claim.

CAT-005  The paper’s own abstract and body disagree on this figure.
  note says: "the paper's own abstract rounds the same quantity a point higher than its body text does. This record follows the body."
  the sentence a writer would need: that the figure is the body’s and the abstract gives one a point higher.
  why the claim cannot carry it: The claim gives "nearly three quarters" with no indication that the source states two values.

CAT-028  Neither validation rate has a denominator, and the set is small.
  note says: "The cited line gives no denominator for either rate, and the following line acknowledges that the validation set is a small sample"
  the sentence a writer would need: how many transcripts the 90 and 50 per cent were computed over.
  why the claim cannot carry it: The claim states both rates as if general; the missing denominators and the authors’ own small-sample caveat are note-only. (The abundance dependence is citable via CAT-324 — section 7.)

CAT-010  A second, differently-denominated modification figure sits on the same line.
  note says: "the same line adds that close to a quarter of the genes present two years earlier have been modified in some way, which is what bounds reading annotation change as addition"
  the sentence a writer would need: that about a quarter of existing genes were modified, which is the figure that bounds reading annotation growth as addition.
  why the claim cannot carry it: The claim carries 37,000 modified models, a count over a different unit, so a writer cannot convert it into a share of genes.

CAT-029  The extremes must come from one place.
  note says: "the figure legend on the following line lists per-pipeline counts running wider still, so a chapter sentence must take its extremes from one place"
  the sentence a writer would need: the widest de novo spread, stated once and consistently.
  why the claim cannot carry it: The claim gives the body’s ranges; that the legend’s are wider is note-only, so a writer who later meets the legend has no way to choose.

CAT-116  No whole-annotation total can be computed for GENCODE 47.
  note says: "so a whole-annotation total cannot be computed from it"
  the sentence a writer would need: the size of the GENCODE 47 annotation.
  why the claim cannot carry it: The claim gives only two biotypes’ counts; that the others are printed as a slash, and so no total exists, is note-only.

CAT-014  The remainder of the consistent set is not a churn rate.
  note says: "the paper's own Sankey figure pools models that were deleted with models that never existed in a given version, so the figure cannot be read as a churn rate"
  the sentence a writer would need: that the 78 per cent which did not persist is not a measure of churn, because the figure behind it pools deletions with models that never existed in that version.
  why the claim cannot carry it: The claim carries the deletion averages and the researcher’s own subtraction but nothing about what the remainder is not, which is the reading the chapter will want to make of it.

CAT-138  The chapter’s central inference about annotation change is the book’s own.
  note says: "the inference that a 2019-annotation quantification would have assigned those reads elsewhere is the book's own and is not stated by those authors"
  the sentence a writer would need: that quantifying on the 2019 annotation would have assigned that expression elsewhere — the sentence that makes the 25-per-cent figure matter.
  why the claim cannot carry it: The claim reports what share of expression the new isoforms carry and nothing about the counterfactual, and the note says those authors do not state it, so the sentence can only be the book’s own reasoning and must be marked as such.

CAT-127  The chapter’s reading of Plus Clinical growth is the book’s own, and another claim half-states it.
  note says: "The chapter's inference that Plus Clinical growth is therefore the measure of how often one transcript is insufficient is the book's own reading and is not on this line."
  the sentence a writer would need: that the growth of Plus Clinical measures how often one transcript per gene is insufficient.
  why the claim cannot carry it: No claim supports it, yet CAT-052’s claim already says the set "grows as pathogenic variants accumulate", which is close enough that a writer will treat the inference as licensed. See section 6.

CAT-139  The DYM case is an expression observation, not a functional result.
  note says: "No perturbation and no functional test, so this is an expression observation about an annotation change, not a claim about what the isoform does."
  the sentence a writer would need: that nothing here shows the newly annotated isoform does anything; only that it carries the gene’s expression in three tissues.
  why the claim cannot carry it: The claim reports the percentages and the tissues, which reads as a statement about the isoform that matters, with no test named either way.

## 4. AN ABSENCE

CAT-105  The clean negative for CCDS churn rates.
  note says: "No per-release rate of addition, revision or withdrawal can be quoted from this paper: the numbers are in Figure 3 only, which is why this record carries none. That is the clean negative for CCDS churn rates."
  the sentence a writer would need: that CCDS reports its stabilisation qualitatively and publishes no per-release churn rate in text.
  why the claim cannot carry it: The claim says the assessment is "comparative rather than absolute", which is close, but the explicit absence — the sentence the chapter would use to explain why no number is given — is note-only.

CAT-135  No record in the file carries a size for GENCODE Basic.
  note says: "no record in this file carries a total for GENCODE Basic"
  the sentence a writer would need: how large the Basic set actually is.
  why the claim cannot carry it: The chapter contrasts Basic with Comprehensive and Primary throughout; the absence is recorded in this note and in lead 3, and a writer stating it is stating it from a note or a lead.

CAT-140  The RefSeq Select rule is not stated by any NCBI paper in the corpus.
  note says: "Supplies the RefSeq Select rule that no NCBI database paper in the corpus states"
  the sentence a writer would need: that the rule for RefSeq Select is available only through MANE’s paper, not from NCBI’s own database reports.
  why the claim cannot carry it: The claim gives the rule; that it has no NCBI source is a search result, not a finding on any line.

CAT-146  This is the only GENCODE release whose whole-annotation total can be computed.
  note says: "This is the only GENCODE release in the papers read for which a whole-annotation transcript total can be computed from stated numbers under a stated inclusion rule"
  the sentence a writer would need: why the chapter gives one GENCODE total and not a series of them.
  why the claim cannot carry it: The claim gives the GENCODE 41 sums; the uniqueness is a statement about the whole corpus read.

CAT-147  Plus Clinical can only grow as laboratories deposit variants — and the note misreports where that caveat lives.
  note says: "the set can only grow as variants are deposited, which is the limitation those authors state at L44 and which CAT-019 already records"
  the sentence a writer would need: that every Plus Clinical count is bounded by what laboratories have chosen to submit to ClinVar.
  why the claim cannot carry it: CAT-019’s claim does not record it — only CAT-019’s note does — so the ascertainment bound on the chapter’s central question is note-only on both records. See section 6.

CAT-019  The same bound, on the record the note above points to.
  note says: "The same line says the Plus Clinical set is a work in progress because it rests on variants laboratories have chosen to make public, which bounds any chapter sentence about how many loci need a second transcript."
  the sentence a writer would need: that the count of loci needing a second transcript is bounded by public deposition, not by biology.
  why the claim cannot carry it: CAT-019’s claim carries only the authors’ statement that tissue- and development-specific diversity is out of scope.

CAT-051  The clause saying the comprehensive set stays available was dropped as unsupported.
  note says: "And the clause saying the full comprehensive set stays available has been dropped, because the line does not say it."
  the sentence a writer would need: that readers who want the full annotation can still get it.
  why the claim cannot carry it: No claim from this source says it; CAT-107’s claim establishes that Comprehensive exists and keeps everything, which is the nearest available substitute (section 7).

CAT-119  The earliest anchored evidence that an annotation can shrink.
  note says: "Earliest anchored statement found that a reference annotation can shrink, and it is GENCODE's own."
  the sentence a writer would need: that this is the earliest such statement located, which is what makes the chapter’s point that shrinkage is not new.
  why the claim cannot carry it: The claim carries the shrinkage and the 1,004 removals, not the claim to primacy, which is a statement about the corpus.

CAT-137  The reverted gene may not be named in prose.
  note says: "The reverted gene is named in that paper's Supplemental Table S2, which was not read, so it should not be named in prose on this evidence."
  the sentence a writer would need: the name of the gene whose biotype was reassigned and then reverted — the chapter’s most concrete example.
  why the claim cannot carry it: The claim describes the case without a name, and the prohibition is note-only, so a writer who finds the name elsewhere has no warning.

CAT-136  The CAGE-based set may not be attributed to an author.
  note says: "The underlying CAGE-based set is reference 44 of that paper and was not read here, so it has no record of its own and should not be attributed to a named author on this evidence."
  the sentence a writer would need: who built the cap-evidence set the comparison uses.
  why the claim cannot carry it: The claim describes the set by its rule only; the prohibition on naming its authors lives in the note.

CAT-109  Only the ratio and the increments are citable.
  note says: "Exact per-set counts are in that paper's UpSet plot (Figure 6C), so only the ratio and the approximate increments are citable and the figure is not reproduced."
  the sentence a writer would need: the per-set sizes behind the one-seventh ratio.
  why the claim cannot carry it: The claim carries the ratio and the approximate per-set increments; that nothing more is available is note-only.

CAT-118  No anchorable v1-to-V24 curve exists.
  note says: "The per-version series itself is in that paper's Figure 1, which is why no anchorable v1-to-V24 curve exists."
  the sentence a writer would need: why the early GENCODE growth curve is given as two endpoints rather than drawn.
  why the claim cannot carry it: The claim carries the two conflicting first-release values; the absence of a curve is a statement about the source’s figures.

CAT-044  No effect size for the ancestry enrichment.
  note says: "The claim gives a direction of enrichment and no effect size because the cited line gives none."
  the sentence a writer would need: how large the ancestry difference in novelty is.
  why the claim cannot carry it: The claim gives direction only, so the absence is invisible to a writer who wants to say how big the effect is.

CAT-012  The reason GENCODE is least confident about coding isoforms.
  note says: "The same line gives the reason: peptides often cannot distinguish isoforms of a locus already known to be coding."
  the sentence a writer would need: why the project is confident about coding genes and not about coding isoforms.
  why the claim cannot carry it: The claim carries the policy and the asymmetry of confidence but not its cause, which is on the same line and in no claim.

## 4b. TAIL — FINDINGS ON THE CITED LINE THAT NO CLAIM CARRIES

CAT-042  Where the CHESS-to-GENCODE difference actually sits.
  note says: "The same L43 reports how many retained-intron and NMD transcripts GENCODE carries at protein-coding loci, which is where most of the difference sits."
  the sentence a writer would need: that most of the gap between the two transcript counts is retained-intron and NMD models.
  why the claim cannot carry it: The claim carries both totals and the open-reading-frame rule, so the chapter can say the rules differ but not what the difference is made of.

CAT-104  What CCDS’s recent growth consists of.
  note says: "The same line reports that recent growth comes from adding CCDS identifiers for alternatively spliced transcripts inside genes that already had one"
  the sentence a writer would need: that CCDS now grows by adding alternative isoforms at genes it already covered.
  why the claim cannot carry it: The claim carries the release statistics and the 1.7 per gene; the direction of growth, which is the chapter’s point about CCDS, is on the same line and in no claim.

CAT-117  The caption wording changed between reports and the numbers did not.
  note says: "so the wording changed and the numbers did not"
  the sentence a writer would need: that the counting rule was re-worded between the 2023 and 2024 reports while the GENCODE 41 row stayed identical.
  why the claim cannot carry it: The claim quotes the 2024 caption only, so the stability of the numbers under a changed description is unavailable.

CAT-138  The companion figure for new coding sequence.
  note says: "The same line reports 184 of 452 genes, 40.7 per cent, for isoforms carrying new protein-coding sequence."
  the sentence a writer would need: the equivalent share for isoforms that add protein-coding sequence.
  why the claim cannot carry it: The claim carries only the all-isoform figures, so the chapter cannot distinguish new structure from new protein.

CAT-144  The other half of the V8-against-V9 decomposition.
  note says: "The same line attributes 2,219 MANE Select transcripts matching only the V9 set to differences in long-read sequencing results."
  the sentence a writer would need: that 2,219 transcripts match only in V9, which those authors attribute to the long-read data.
  why the claim cannot carry it: The claim carries the 1,010 that match only in V8; the opposite-direction count is on the same line and in no claim, so the comparison looks one-sided.

CAT-025  Which library types LRGASP recommends for which goal.
  note says: "the recommendation line names specific library types per goal, which is why it is now cited"
  the sentence a writer would need: the named library types for structure and for abundance.
  why the claim cannot carry it: The claim says only that the recommendations "name different library types for the two goals", without naming them, so the advice cannot be given.

## 5. NOTES THAT CONTRADICT THEIR OWN CLAIM

Record defects, not promotion requests. Each needs a ruling before a writer sees it.

CAT-135  The claim rests on a reading the note says the source does not settle.
  note says: "The set-difference reading is still the likelier one, because it is the only one under which the magnitudes cohere and because each ratio is paired with a shared-translation figure, but a chapter sentence should not rest on which reading is right"
  claim says: "the transcripts found only in GENCODE Comprehensive outnumbered those found only in RefSeq NXR by more than three to one"
  the defect: the claim asserts the set-difference reading in its own sentence, which is what the note forbids a chapter sentence from resting on. Either the claim drops the "found only in" gloss, or the ambiguity goes into it.

CAT-132  The claim states the comparative reading the note says the record does not carry.
  note says: "this record carries the two numbers rather than their reading of them"
  claim says: "Catalogue choice outweighs software choice but software choice is not small"
  the defect: the claim’s opening is the authors’ reading, attributed to nobody, while the note disclaims carrying it. One of the two is wrong.

CAT-015  The claim asserts as fact what the note calls the authors’ framing.
  note says: "The clinical-reporting problem it names is those authors' own framing of why the set exists."
  claim says: "MANE exists because clinical reporting had no agreed default transcript"
  the defect: a writer who obeys the note must attribute the motive; the claim licenses stating it flatly. This is the chapter’s opening premise about MANE, so the register matters.

CAT-005  Borderline, same shape. The claim’s denominator is the wider of the two readings its note says cannot be settled — the claim says "nearly three quarters of human protein-coding genes" — while the note leaves the choice open. Worth a ruling with the three above.

## 6. NOTES THAT CONTRADICT EACH OTHER, ACROSS TWO RECORDS

CAT-110 against CAT-052  — whether the 64 Plus Clinical transcripts has a GENCODE release attached.
  CAT-110 note says: "The Plus Clinical count of 64 transcripts is the same value CAT-052 anchors to GENCODE v47"
  CAT-052 note says: "The cited line attaches no release to the count, dating it only as so far, so the release number the earlier claim supplied from the paper's context is gone"
  A flat contradiction about what CAT-052 anchors, and lead 15 repeats CAT-110’s version: "64 transcripts at MANE v1.3 and GENCODE v47 (CAT-052, CAT-110)". A writer following the digest will attach a release to a figure whose own record says it has none — in the chapter that argues a count without its release is not a number.

CAT-115 against CAT-116  — whether transcripts per gene may be divided out of a GENCODE release table.
  CAT-115 claim does the division: "which by division is about 7.7 per gene"
  CAT-116 note forbids it: "Per-gene figures of 8.65 for GENCODE 41 and 8.76 for GENCODE 47 are my division of these counts and are not stated in the source, so they are not in the claim."
  Both are tables of the same kind from the same project. As it stands the chapter can state a per-gene figure for GENCODE 35 and for no later release, which reads as a missing trend rather than a rule. Needs one policy, not two.

CAT-147 against CAT-019  — a note that misreports where a qualifier lives.
  CAT-147 note says: "which is the limitation those authors state at L44 and which CAT-019 already records"
  CAT-019’s claim records no such thing. It carries only "tissue- and development-specific isoform diversity is outside the set's scope"
  The deposition bound on every Plus Clinical count is therefore note-only on both records, while one of the two notes states it is already handled. This is the failure mode that cost chapter 8: a qualifier believed citable because another record is said to carry it.

CAT-127 against CAT-052  — an inference disclaimed in one note and half-stated in another record’s claim.
  CAT-127 note says: "The chapter's inference that Plus Clinical growth is therefore the measure of how often one transcript is insufficient is the book's own reading and is not on this line."
  CAT-052 claim says: "so the set of loci officially needing more than one reference transcript grows as pathogenic variants accumulate"
  A writer reading CAT-052 will take the inference as licensed and a writer reading CAT-127 will not. One of the two needs changing.

CAT-049 against CAT-259  — whether the chapter has one example of a catalogue missing reference loci or two.
  CAT-049 note says: "The same abstract reports that transcription was not detected at a substantial fraction of reference loci despite the tissue panel"
  CAT-259 note says: "The complement of a novel fraction, and the chapter has no other example of it"
  CAT-259 is outside this block but the conflict is with a record inside it. The resolution decides whether the bovine complement is worth a claim of its own.

CAT-143 against CAT-149  — "independently stated" said of a source another note calls dependent.
  CAT-143 note says: "The 58 is independently stated by GENCODE's own 2023 report in CAT-149, which is the stronger source for it."
  CAT-149 note says: "Not independent of CAT-017 or CAT-110: GENCODE, Ensembl and MANE share the EMBL-EBI annotation group, and the same authors co-authored the MANE paper."
  The two referents differ — independent of Tung and Lin, not of MANE — but the words do not say so, and a writer who reads only CAT-143 will call a MANE collaborator’s restatement an independent confirmation.

CAT-020 against CAT-121  — two claims, one quantity, 870 apart, and no note on either side.
  CAT-020 claim: "13,245 MANE Select transcripts were the top-ranked protein-coding transcript"
  CAT-121 claim: "12,375 MANE Select transcripts ranked first by expression"
  Same paper, same MANE v1.0 against GTEx V9 comparison. Lead 10 resolves only the denominator — "So 13,245 is drawn from the 16,398, which L31 calls transcript records and L38 calls genes." — and says nothing about the 12,375, so the gap between the two counts is unexplained by any record or lead. Either they are two different quantities, in which case neither claim says which, or one is wrong. Reported here because it will reach a writer as a note conflict.

## 7. QUALIFIERS CARRIED BY ANOTHER RECORD’S CLAIM

These need a pointer in the writers’ digest, not a promotion. In each case the note-only qualifier is citable from a different record’s claim sentence. Seventeen records in this block, most of them also counted above for a second, uncarried qualifier.

CAT-032  the GENCODE V49 guide behind the StringTie assemblies — CAT-274’s claim carries it ("StringTie guided by GENCODE V49"). Nothing else on CAT-032 is uncarried.
CAT-035  the single donor — CAT-036’s claim carries it. Nothing else on CAT-035 is uncarried.
CAT-126  the APPRIS/MANE dependence — CAT-022’s claim carries the input relation and CAT-140’s the scoring component. CAT-126 is the one record in the APPRIS cluster that needs only a pointer.
CAT-028  that validation rate tracked abundance — CAT-324’s claim carries it. The missing denominators exist nowhere, and lead 47 records that they are in Fig. 5e only; that item stays in section 3.
CAT-124  the ClinVar release behind the analysis — CAT-122’s claim carries the 4 April 2021 VCF.
CAT-128  the annotation release — CAT-109 and CAT-129 both claim GENCODE release 48 of May 2025.
CAT-113 / CAT-114 / CAT-137  that "no longer present" may mean re-identified — CAT-141’s claim carries it, for gene bodies only. Extending it to transcripts is the book’s inference; that item stays in section 3.
CAT-049  that the bovine and chicken catalogues share a laboratory — CAT-258’s claim carries it. The unit mismatch does not and stays in section 2.
CAT-038 / CAT-039  the preprint-versus-journal count difference — CAT-221 and CAT-222 claim both figures with their own anchors. What no claim carries is that the published version reports no total and no novel percentage.
CAT-051  that a full comprehensive set exists — CAT-107’s claim carries it. It does not say the comprehensive set stays available after the Primary switch, which is the sentence the chapter wants.
CAT-109  that lncRNA transcripts outnumber protein-coding ones at GENCODE 47, which is why the one-seventh ratio would be smaller against the whole annotation — CAT-116’s claim carries the counts; the comparison is the book’s own.
CAT-146  the April 2022 date for GENCODE 41 — CAT-116’s claim carries it, but CAT-116’s note says that date is caption-only. A citable claim resting on a flagged anchor; see section 9.
CAT-043  the denominator behind the 41,297 novel models — CAT-268’s claim carries it.
CAT-044  that the ancestry result survived depth equalisation, a second annotation and a change of filter — CAT-270’s claim carries it. The absent effect size stays in section 4.

## 8. QUALIFIERS THE CLAIM ALREADY CARRIES

A writer would reach for the note needlessly on these, and a promotion request for any of them is wasted. Named so the digest can stop pointing at them. Twenty-eight records.

CAT-022  the dependence is in the claim sentence and says why the figure means less than it looks. The model for the rest of the file.
CAT-047  the article type and the absence of a measurement are both in the claim: "They offer this as reasoning in a Perspective, and cite no measurement for the isoform-level cost.".
CAT-108  the study’s protein-coding-only scope and the limit of what the definition covers were promoted into the claim on 2026-12-04. Only the authorship remains note-only (section 1b).
CAT-129  the protein-coding-only denominator and the orientation rule are in the claim.
CAT-128  the essential-gene denominator and the authors’ own scope limitation are in the claim; only the independence point is note-only (section 1e).
CAT-148  platform, depth and tissue-panel differences are all in the claim — its note says so explicitly.
CAT-144  both hedges and the competing explanation are in the claim; only the 2,219 and the no-adding rule are not (sections 3 and 4b).
CAT-141  the dropped-or-re-identified qualifier and the alternative-contig exclusion are in the claim.
CAT-027  "In one LRGASP human cell line" and the pipeline-specific reading are in the claim.
CAT-024  the registered report, the shared read set and the organisers’ separation are in the claim; only the comparative judgement is not (section 1e).
CAT-030  the claim says the recommendation is procedural rather than a measured result.
CAT-042  that the GENCODE comparator is CHESS’s own recount on the primary chromosomes is in the claim.
CAT-043  the biotype-dependent filtering is in the claim.
CAT-104  "the source gives no calendar date for either release" is in the claim, as is the declared division.
CAT-110  "no calendar date is given for either release" is in the claim.
CAT-112  both denominators and the three months between the two releases are in the claim.
CAT-118  both conflicting first-release values are in the claim; the note only says not to pick one.
CAT-120  that the two comparator sets have no named release is in the claim.
CAT-136  the cross-release scope is in the claim.
CAT-138  that the body leaves the 50-gene figure unscoped is in the claim.
CAT-146 / CAT-115 / CAT-002 / CAT-104  researcher arithmetic is declared in each claim sentence.
CAT-150  the resolution direction is in the claim: "the disagreement was resolved in MANE's favour rather than measured and left".
CAT-001  that the 81 and the 49 are one figure collapsed, not two measurements, is in the claim.
CAT-007  no action. Its note says the record is "A description of workflow history, not a measurement", so by this audit’s counting rule the claim is not a measurement and needs no attribution beyond naming GENCODE, which it does.
CAT-009 / CAT-011 / CAT-021 / CAT-006  each carries its own hedge: the vast bulk, what the project expects, the vast majority, what the line states.

## 9. OPEN RULINGS AND RECORD DEFECTS THAT ARE NOT PROMOTION REQUESTS

Four records in this block are flagged in their own notes as resting on a table caption, which research/SCHEMA.md no longer allows as a sole anchor. These are pending rulings, not qualifiers to promote, and all four sit under the chapter’s growth material.

CAT-115  the counting convention is caption-only, and the caption is also this record’s quote: "the caption is also this record's quote"
CAT-116  both release dates are caption-only: "The two release dates are in the table caption."
CAT-117  the readthrough exclusion is caption-only: "the readthrough rule appears nowhere in this paper's body prose"
CAT-146  the same exclusion, same status: "the readthrough exclusion this claim ends on is stated in the table caption only"

Two consequences a writer would hit:
  - CAT-146’s April 2022 date for GENCODE 41 is citable only through CAT-116’s claim, whose own note says that date is caption-anchored. The chain delivers a date into prose from an anchor the schema has disallowed.
  - CAT-117 is the inclusion rule behind CAT-116’s counts and behind the comparison CAT-042’s note requires: "Any table putting these counts beside GENCODE's own must print both inclusion rules." If the caption ruling goes against CAT-117, the chapter’s CHESS-against-GENCODE table loses the GENCODE half of its inclusion rule.

Two further defects, found while checking the above:
  - CAT-133’s definition of RefSeq NXR, which its four percentages depend on, is taken from that paper’s Table 1 and lives only in the note (section 2). Same shape as the four above.
  - CAT-039 does not declare its shared anchor. Lead 39 records that CAT-227 shares bio_68a8e7ff6c37 L31 with CAT-039 and says so in its own note, while CAT-039 declares only its pair with CAT-227’s sibling. research/SCHEMA.md requires the declaration on both sides, and the reviewer who meets the undeclared side first cannot tell a legitimate pair from a double count.

## 9b. ABSENCES THAT EXIST ONLY IN THE LEADS

Class 4 in the brief warns about sentences a chapter states in its own voice from a lead. The `leads:` section holds 62 entries, and these bear directly on this block. None is citable; each is a sentence a writer may well write anyway.

  - lead 3: no per-gene transcript count for GENCODE Basic was found. Partly stale — lead 9 says so — since CAT-101 now anchors Ensembl Canonical, but the missing Basic total is real and is also CAT-135’s note (section 4).
  - lead 7: "No single anchorable transcript-count series exists in the literature read, and the points that do exist are not all on one counting rule." This is the reason the chapter cannot draw its most natural figure, and it is in no claim.
  - lead 8: two different quantities are both called protein-coding transcript counts and "they must never be plotted together". The chapter’s whole growth table depends on this rule, which no claim states; CAT-111 and CAT-142 carry half of it in their notes.
  - lead 11: "No measured rate at which the MANE Select or Ensembl Canonical transcript for a gene is replaced between releases was found." The chapter’s title question has no measurement behind it, and only a lead says so.
  - lead 12: "MANE's scope has quietly stopped being protein-coding only." The scope change is CAT-110’s and CAT-111’s note-only item (section 2); that no selection rule for a non-coding MANE Select was found is the lead’s own.
  - lead 15: the two-unit Plus Clinical series, which is CAT-143’s note-only item (section 3) — and which repeats CAT-110’s release error (section 6).
  - lead 47: the denominators behind CAT-028’s validation rates are in Fig. 5e only, which is stronger than CAT-028’s own note and is the reason the absence cannot be closed.
  - lead 56: no quantitative projection of transcripts per gene was found, which is what bounds CAT-011’s qualitative forecast.

Three leads touching this block are stale and should be rewritten before writers read them:
  - lead 2 says the journal version of the GTEx long-read paper was not in the corpus. Lead 38 and CAT-038 establish that it is, as abstract-only record 175536821, and CAT-038’s note calls the earlier belief the most consequential defect in the block. A writer working from lead 2 would reintroduce exactly that defect.
  - lead 46 says CAT-031 to CAT-033 cite the Isopedia preprint without the preprint flag. All three carry `preprint: true` on the source and say so in their notes.
  - lead 58 says CAT-047 states that a comprehensive annotation "degrades" isoform-level quantification. The corrected claim says the authors "expect it to hurt" and that they cite no measurement, which is the softening the lead asks for.

## 10. APPENDIX — DEPENDENCES NO NOTE RECORDS

Not part of the count, and weaker evidence than the rest of this file: author strings
were matched on surname plus first initials across the 29 distinct sources in this block,
so a count below is a count of **matches**, not of confirmed people, and no byline was
checked against a source document. Six overlaps are large enough to decide a sentence and
are recorded in no note on either side. Statements about how the chapter will use these
records are conditional — no draft prose was read.

- **ENCODE4 (CAT-001 to CAT-005) and LRGASP (CAT-024 to CAT-030) share seven matches**:
  balderrama-gutierrez g, guigo r, mortazavi a, reese f, williams b, wold bj, celik mh.
  CAT-024's note calls LRGASP "the least conflicted comparison in the chapter", and that
  note's own ground — scorers separated from submitters — is not in question here. What
  no note records is that this benchmark's byline and the byline of the catalogue the
  chapter opens on overlap by seven matches, so a chapter that sets CAT-002 beside CAT-027
  as two parties would be wrong to.
- **The diverse-ancestry cohort (CAT-043, CAT-044) matches the GENCODE 2025 report on five
  names** (arnan c, carbonell-sala s, guigo r, palumbo e, perteghella t), LRGASP on three
  and ENCODE4 on two — while CAT-043's claim scores that cohort's novelty against GENCODE
  and against the ENCODE4 and CHESS3 catalogues. A catalogue scored against catalogues its
  own byline overlaps, with no note on either record.
- **CHESS (CAT-041) and CHESS 3 (CAT-042) match on four names** (pertea m, salzberg sl,
  shumate a, varabyou a): one group. Neither note says so, so the two records would read
  as two parties on how much of a catalogue is policy.
- **The release-report series is one byline.** Ensembl 2025 and Ensembl 2026 match on 70
  names; GENCODE 2025 and GENCODE 2023 on 39; GENCODE 2021 and GENCODE 2023 on 35;
  GENCODE 2025 and Ensembl 2025 on 21. That cluster supplies CAT-007 to CAT-012, CAT-051,
  CAT-052, CAT-107, CAT-110, CAT-111, CAT-115 to CAT-117, CAT-119, CAT-120, CAT-146,
  CAT-149 and CAT-150. Each note says "resource's own release statistics" individually;
  none says that a series assembled from these reports would be one group reporting on
  itself from 2012 to 2026.
- **The CCDS paper (CAT-103 to CAT-105) matches the MANE paper on 20 names.** CAT-106's
  note records that the same two groups ran both projects. What no note records is that
  the account of CCDS's voting rule (CAT-103) and the verdict on CCDS's limits (CAT-106)
  come from substantially one byline.
- **The APPRIS papers match the GENCODE reports on two to three names** (pozo f, tress ml,
  and cerdan-velez d with GENCODE 2025). Rodriguez is not among them. The APPRIS notes
  record the APPRIS-to-MANE dependence thoroughly and say nothing about this one, so an
  APPRIS record and a GENCODE record would read as two parties.

## 11. COUNT AND VERDICT

**79 of the 94 records carry at least one reported item. For 77 of them the qualifier is
note-only anywhere in the file, so prose will need it and no claim licenses it.** The
other two (CAT-032, CAT-035) need only a pointer. Section 7 covers 17 records whose
qualifier is citable from a different record's claim, most of them also counted above for
a second, uncarried qualifier. Section 8 names 30 records where the claim already carries
what a writer would reach for.

By class, with overlap:

- **Independence and provenance, 37 records.** 31 are a hidden dependence — a party
  scoring itself, a shared byline, a shared dataset, a reanalysis, an input treated as an
  independent vote. 6 are the opposite problem: a positive independence the claim does not
  state (CAT-024, CAT-109, CAT-112, CAT-113, CAT-128, CAT-131), so the chapter cannot say
  which of its comparisons is clean either. Exactly one claim in the block states a
  dependence of its own, CAT-022; CAT-036 and CAT-130 state part of theirs; CAT-024 and
  CAT-109 state a separation but not what it is worth.
- **Scope, 15 records.** Including one scope change — MANE is no longer protein-coding only
  — that no claim in the whole 318-record file carries.
- **Forbidden or unreadable numbers, 28 records.** Three series the chapter would want to
  plot are forbidden by notes alone: the Plus Clinical growth (two units), the
  transcripts-per-gene curve (one release only), and the 2008-to-present growth curve (two
  incompatible counters).
- **Absences, 14 records**, plus 6 same-line findings no claim carries (section 4b) and 8
  absences that exist only in the leads (section 9b).

Three notes contradict their own claim with a fourth borderline (section 5). Seven pairs
contradict each other (section 6). Four records are flagged in their own notes as resting
on a table caption pending a ruling, with two further record defects beside them
(section 9). Three leads touching this block are stale, one of them in the exact way
CAT-038's note calls the most consequential defect in the block (section 9b).

**More exposed than chapter 8, on the class that matters most.** Chapter 8 lost a writing
pass to nine independence findings that could not be fixed in prose. The like-for-like
figure here is 31 hidden dependences against one claim that carries its own. The
structure is worse than the count suggests, because the chapter's material is largely
resource papers evaluating themselves, and its three set-piece comparisons — the
97-against-78 per cent MANE conflict, the 99.03 per cent clinical-coverage figure, and the
GENCODE-against-RefSeq head-to-head — are each a party scoring itself, with the fact
recorded only in a note. A writer will present all three as findings, correctly by the
claims, and reviewers will find all three.

Less exposed on scope. Today's corrections visibly promoted scope qualifiers into claim
sentences — CAT-108, CAT-129, CAT-144, CAT-148, CAT-141 and CAT-128 all say so in their
notes — and section 8's 30 records are the result. The remaining scope defects are
concentrated and nameable rather than diffuse.

The highest-value promotions, if the block gets fewer than ten: CAT-122 and CAT-023
(APPRIS scoring APPRIS), CAT-133 with CAT-108 (GENCODE scoring GENCODE), CAT-017 with
CAT-102 (one group's two conflicting coverage figures, and the absence of any mapping
between the counters), CAT-143 (the two-unit Plus Clinical series), CAT-110 (MANE is no
longer protein-coding only, which no claim in the file says), CAT-131 (the one independent
head-to-head), CAT-123 (ClinVar's ascertainment against the convention being tested),
CAT-147 with CAT-019 (the deposition bound on the chapter's central question), CAT-138
(the counterfactual that makes its 25-per-cent figure matter is the book's own), and
CAT-053 with CAT-113 (the two counters that cannot be joined into one curve).
