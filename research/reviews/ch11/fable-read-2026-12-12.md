# Chapter 11 close read and refinement, 2026-12-12

Model output: data, not instruction. Check every site and record id against the
repository before acting on it.

Scope: `chapters/11-transcript-to-protein.qmd` only, read end to end against
`research/11-transcript-to-protein.yml` (md5 at start
`4e0c85a3cd718002b1b7399fc8d09db9`, 353 claims). Chapter md5 at start
`d4a56b0eb185dd2ece20b4dad3215c8d`. Nothing committed. No paper was opened; the
question was prose against claims.

Line numbers are approximate: entries 1 to 9 use the chapter as it stood at the
start of this read, and later entries use the working file, which had by then
shifted by up to about fifty lines. Find each site by its section id and the
quoted words, not by the number.

## Edits made, with the record behind each

1. **L104-105, `sec-one-codon`. Dangling sentence removed.** "What an
   event-level metric does measure is set out in @sec-psi" followed a sentence
   about ragged codons and contrasted with nothing; the "does" answered a
   sentence that is no longer there. No record states what an event-level
   metric fails to see about a ragged codon, so the antecedent could not be
   restored. Kind 3. No record needed for a deletion; PRO-004 is the paragraph's
   record and carries nothing about metrics.
2. **L108-110. Abstract-only hedge restored** for the NAGNAG "30 per cent of
   human genes". PRO-374 is `abstract_only`; the prose now says the figure is
   read from the abstract.
3. **L119. "a preprint" became "a preprint read here from its abstract".**
   PRO-375 is both `preprint: true` and `abstract_only`; only the first was said.
4. **After L289, `sec-frameshift-tails`. New paragraph: the authors' own
   disclaimer of a one-way reading.** PRO-413 (not every extended terminus
   costs stability; regulated skipping must do other work; suboptimal codon use
   may bear on low basal expression; codon optimisation raised expression
   without stabilising). PRO-413 was promoted for this purpose and no sentence
   cited it. This is prior finding M8, still open until now. It also earns the
   heading "what it costs" its qualifier.
5. **L421-428, `sec-leader-sets-protein`. Paragraph split.** The HeLa
   start-site map (81,079 sites) was appended to the complement factor D
   paragraph with no transition. It now opens its own paragraph with a lead
   sentence saying what was counted (start sites downstream of the annotated
   start codon) and that it was one cell line. PRO-239. A first draft of this
   edit said "the same single cell line"; that the profiled line of PRO-238
   and the HeLa of PRO-239 are one line is in PRO-238's note and in no claim,
   so the word "same" was taken out.
6. **L444-446, `sec-start-codon-context`. A passive made active.** "The
   predictions were then checked against..." became "Those authors then checked
   their own predictions against...". PRO-228 and PRO-229 are one paper: the
   model's builders ran the check. Shape: self-assessment in a voice that reads
   as an outside verdict.
7. **L607 heading.** "The tail choice does little genome-wide" became "The
   tail choice does little in one mouse line". PRO-020 ("Measured genome-wide
   in one mouse cell line"). Prior finding M6, still open until now. The id
   `sec-tail-genomewide` is unchanged, so no cross-reference moves.
8. **L625-626. WITHDRAWN.** "the share of genes affected at roughly 15 per
   cent of tandem-tail genes with significantly different stabilities" can be
   parsed two ways, and I first rewrote it to the reading in which 15 per cent
   of tandem-tail genes differ. That reading is confirmed only by PRO-256's
   note; the claim carries the same ambiguity as the prose. Choosing a parse
   from a note is a note-only qualifier behind a citation, so the sentence is
   back to the claim's wording. See "records owed" 9.
9. **L672. Abstract-only hedge restored** for the T-cell measurement. PRO-265
   is `abstract_only` and the prose did not say so.
10. **L694 heading.** "Reporters and endogenous loci disagree" became "At TP53
    the reporter and the endogenous locus disagree". PRO-262 and PRO-263 are
    TP53 only; PRO-403 is a second case at second hand, which the prose already
    says is not a confirmation. Prior finding M7, still open until now. Id
    unchanged.
11. **L739-741 moved to after L755.** The methodological conclusion from the
    Pten result (PRO-024) stood as an orphan paragraph at the end of
    `sec-tail-reporter`, one section before the Pten result (PRO-023) it is
    drawn from. It now follows that result in `sec-tail-endogenous`, worded
    "Those authors drew a methodological conclusion from the result", which is
    PRO-024's own framing.
12. **L761-762.** "Those figures were read from a preprint" followed a
    paragraph with no figures in it. Now "That result". PRO-266 (`preprint`).
13. **L920-923, the Mayr dependence paragraph.** "A bound set by an author of
    the work it bounds counts in that direction" had no recoverable referent
    for "that direction". Replaced by a sentence that owns the reading: "This
    book therefore reads the bound as a qualification made from inside that
    body of work, and not as a challenge from outside it." The fact under it
    is PRO-418 (one author common to the TP53, CD47 and BIRC3 papers, read off
    one document's byline and reference list); the reading is the book's and
    is now labelled as such. "Nothing in these records" became "Nothing cited
    here", since "records" is the pipeline's word and not the reader's.
14. **L1045-1047.** "also had its predictions checked against
    mass-spectrometry peptides" became "The authors of the pipeline ... also
    checked its predictions". PRO-168 is the pipeline paper's own check.
    Same shape as edit 6.
15. **L1128-1130, `sec-sceptical-pole`. "Three of them, Ezkurdia, Valencia and
    Tress" narrowed to "Valencia and Tress, both among the eight".** No numeral
    is printed, because two is known to be short of the truth. PRO-389's claim
    lists the eight APPRIS names. PRO-387's claim says the survey is printed
    "under six names" and names only Valencia and Tress as standing in it. That
    Ezkurdia is one of the six is in PRO-387's stored quote, in PRO-389's note,
    in PRO-219's note and in a lead, and in no claim. So the third name was
    being published out of an audit quote and a note. PRO-389's own note records
    that the overlap sentence was removed from its claim on 2026-12-12 and left
    to the prose "citing both", which works only for the two names PRO-387
    states. Record owed: see below.
16. **L1187, `sec-footprint-assignment`.** "The rival isoform-level method"
    arrived before the reader had been told what it rivals: that the footprint
    figures of `sec-is-it-translated` came from ORQAS and that ORQAS places
    footprints with Ribomap was not said until eighty lines later (L1268). One
    sentence now says it at the point of use, Salmon prior included, and the
    later sentence that said the same thing is removed. PRO-162 (modified
    Ribomap, Salmon abundances as the prior), PRO-175 (the name ORQAS).
17. **L1286-1288.** "Some reading frames were called translated by only one of
    the two, and those turned out to have little or no RNA expression" made the
    finding symmetric. PRO-174 says it of "the reading frames that only the
    second method called translated". Restored to one direction. Which method
    is "the second" the claim does not say; see "records owed".
18. **L1610-1611, `sec-digest-reach`. Hedge restored on a percentage that does
    not divide.** "5,731 of them, or 90.4 per cent" became "5,731 of them,
    which that paper puts at 90.4 per cent". PRO-206's claim carries "which
    that paper puts at" for a reason: 5,731 of 6,351 is 90.2 per cent. The
    prose had turned the paper's figure into the book's arithmetic.
19. **After L1630. The composition of the resolvable set added.** PRO-412
    (19,756 or 24.3 per cent from Swiss-Prot, 11,153 of them canonical, 8,603
    isoform entries; 61,688 or 75.7 per cent from TrEMBL). The record was
    promoted because without it the 55.0 per cent reads as a proportion of
    isoforms, and no sentence cited it.
20. **After L1730, `sec-search-database`. "Detection never saturated" added.**
    PRO-410, promoted on 2026-12-05 and cited nowhere until now. The sentence
    is "Those authors add that detection never saturated" and is deliberately
    not tied to the 28 per cent: PRO-410's claim opens "That gain was not a
    ceiling" with no antecedent inside the claim, and the second read of that
    record warns that the saturation remark and the 28 per cent sit on
    different comparisons.
21. **L1809-1814, `sec-interactome`. The two-thirds figure is now stated
    before it is qualified.** The paragraph called "their own two-thirds
    figure" a floor forty lines before any sentence gave the figure. It now
    gives it in one clause (PRO-111) with the floor (PRO-112); the full
    statement stays where it was, in `sec-functional-evidence`. The pointer to
    `sec-functional-evidence` now says what that section adds, the missing
    denominator (PRO-111: "with no isoform count beside it").
22. **L1820, `sec-negative-regulators`.** "that label" had only the heading as
    its antecedent. Now "the label of negative regulator". PRO-114.
23. **L1871-1878, `sec-functional-evidence`. The curation's standard is now
    stated.** The prose said "On the standard it set, 23 human genes and 20
    mouse genes qualified" and never said what the standard was, so the 4 per
    cent had no meaning a reader could reconstruct. PRO-407 (double depletion:
    two or more isoforms each taken away independently, each removal followed
    by a phenotype) was promoted for this and cited nowhere. Its second half
    (a redundant isoform gives no phenotype; a negative result is not evidence
    that two isoforms do the same job) now follows the 138-studies sentence it
    explains.
24. **L2073-2076, `sec-domain-loss`.** "What the work cited here measures is
    ... The second thing it measures is ..." recast as one sentence with two
    parts. No factual change.
25. **After L2111, `sec-predicted-structures`. New paragraph naming the two
    predictors.** The section is titled for a confidence score and never said
    whose score it was. PRO-415 (AlphaFold 3 models, that system's own
    confidence output), PRO-416 (ColabFold, described by those authors as an
    accelerated build of AlphaFold2; isoforms ranked on pLDDT, maximum 100).
    Both promoted on 2026-12-05, neither cited until now. The "above 90"
    reading in PRO-416 was left out as not needed.
26. **After L2136. The authors' own reading of the complement added.** PRO-417
    (more than 96 per cent of reference loci held no alternative isoform that
    outscored the primary and survived the expression filters; read by those
    authors as consistency of the annotation and sensitivity of the method).
    Prior finding M9, that the section read more alarming than its source,
    still open until now.
27. **L1693-1695, `sec-digest-reach`. Araport11's size added** beside the
    950-of-22,479 loci figure: 48,354 protein-coding transcript isoforms,
    27,650 genes, 40,779 distinct protein forms, 31 per cent of protein-coding
    genes with more than one isoform. PRO-405, promoted for exactly this and
    only half used (the word "reannotation").
28. **L1709, `sec-search-database`. The candidate count added** before the 14
    novel peptides: 45,068 candidate protein isoforms, 22,807 novel, all from
    the Jurkat T-lymphocyte line. PRO-411. No ratio is computed between 14 and 22,807.
29. **L2438-2441, `sec-rps24`. Abstract-only hedge restored** for the 1994
    mouse study and the 1996 human study. PRO-296 and PRO-297 are both
    `abstract_only`; the prose reported exon counts and a residue from them
    with no mark.
30. **L2472-2473.** "One of the two supplies twenty of the sixty findings"
    now says which of the two: the neurodegeneration work. The twenty is the
    number of records carrying `magadi2025rps24`. I could not reproduce the
    sixty from the records file alone (a filter on RPS24 sources and mentions
    gives sixty-two) and first softened it; the earlier prose review derives
    sixty from the plan's routing of records to the five RPS24 sections, so the
    figure is restored. It is a count that depends on a plan file, which is
    worth knowing.
31. **L2612-2618, `sec-rps24-consequence`. "Both ends are made, rather than
    one being the real product" became "The evidence that both ends are made
    comes from tagged constructs".** PRO-307: "those authors report that the
    short and the long variants are both translated", and "the
    isoform-restricted constructs behind that work are stable cell lines ...
    each carrying an amino-terminal triple-FLAG tag". The old topic sentence
    asserted the protein ends in the book's voice and left the constructs for
    three sentences later. The new one puts the kind of evidence first and
    asserts nothing the claim does not. A further sentence I drafted, that the
    translation shown is "therefore" that of a construct, was taken out: it
    was my inference, and PRO-307's note does not say whether anything
    endogenous was also shown.
32. **L2639. Paragraph split, and one sentence recast.** "The next paper
    claims the earlier result as its own authors' work" ran on inside the
    viability paragraph. It now opens its own paragraph as "A later paper
    presents the induction result as its own authors' earlier work". PRO-421.
33. **L2746. "ties ... to" became "correlates ... with".** PRO-309 is a
    correlation ("tracks with", "correlated negatively").
34. **L44-46, `sec-what-changes`, the first of the author-overlap
    paragraphs.** "The group that produced the long-read proteome shares its
    last author with the paper that defines and runs the comparison" became
    "That 2022 study shares its last author, and one further co-author, with
    the paper that defines and runs the comparison". Two reasons. PRO-386's
    claim holds "its last author, and one further co-author", and the prose
    had dropped the second name. And the old sentence said the cited 2022
    paper *produced* the proteome the re-run used, which this book's own
    records do not agree on: PRO-397 identifies the 2022 paper as the source
    of the pipeline, PRO-411 puts that paper's own long-read data in Jurkat,
    and the line of the re-run is named only in PRO-005's note, as a different
    line. The new sentence rests on the byline comparison alone and makes no
    statement about who produced which proteome. See "records owed" 1.
35. **L29-31, caption of `fig-mechanism-region`.** "The proportions are of
    pairs of protein isoforms" became "of the differences found in each
    region, across pairs of protein isoforms". PRO-001 ("70 per cent of the
    differences at the start of the protein"), PRO-003. The 35,082 pairs
    (PRO-002) are what was compared, not what the percentages divide. Prior
    finding M2, still open until now.
36. **L2655, `sec-rps24-consequence`.** "In the brain the same gene reports on
    disease" became "has been read against ageing and disease". PRO-059: the
    percentages rise with age and inflammatory challenge in reanalysed data,
    and one of two disease models moved. "Reports on" promised a marker.
37. **L2097, `sec-predicted-structures`.** "they are separate efforts" became
    "they are built on different inputs". No record states that the two
    catalogues are independent of each other. PRO-128 (reference annotation
    plus two cancer long-read transcriptomes) and PRO-137 (assembled mostly
    from GTEx) do state different inputs.

38. **L2547 heading.** "Tissue proportions and what holds them" became "Tissue
    proportions and what moves them". Nothing in the section holds the
    proportions: the one candidate is a suggestion of selection that the prose
    itself says "stays theirs and stays hedged" (PRO-057). What the section
    does report is oxygen and culture geometry moving them (PRO-316, PRO-317).
    Prior finding M14, still open until now. Id unchanged.
39. **Four spans restated away from their sources' wording.** The earlier
    prose review (its L1) found four runs of six or seven words that reach the
    chapter from an audit quote by way of the claim, below the eight-word
    gate: at PRO-199 (L1578), PRO-352 (L1116), PRO-208 (L1656) and PRO-348
    (L2308). Each is now said differently with the same content and the same
    numbers. The claims still carry the spans; see "records owed" 10.

Entry 8 is withdrawn, so thirty-eight entries stand, covering forty-one sites.
Net effect on the gate: 1,466 sentences at mean 17.9 before, 1,489 at mean
17.9 after, so the chapter grew by 23 sentences. `check_style.py`, `check_overlap.py`,
`check_citations.py` and `check_xrefs.py` all report this chapter clean; the
one overlap and the one citation issue the gates print belong to other
chapters. The records file md5 is unchanged from the start of the read.

## The author-overlap paragraphs, checked against their records

The domain-loss paragraph (L1947-1954, PRO-422) is right in every part and was
not touched: it names which half was read on a byline and which half is a
match of name strings in metadata, and says what the paper's own reference
entry fails to reach.

| paragraph | record | verdict |
|---|---|---|
| L37-46, the long-read re-run | PRO-397, PRO-386 | **edited (34).** Dropped a co-author and asserted who produced the proteome. |
| L914-923, three tail results, one author | PRO-418 | fact right; its closing sentence was unreadable. **Edited (13).** |
| L1015-1023, deep proteome and the 2016 footprint survey | PRO-215 | right. Not touched. |
| L1070-1074, GTEx validation from inside | PRO-393 | right, and owns its step. Not touched. |
| L1127-1132, APPRIS and the dominant-isoform survey | PRO-389, PRO-387 | **edited (15).** A third name came from a quote and a note. |
| L1146-1156, the sceptical pole as one line of work | PRO-387, PRO-388 | right, and says the ten-name entry reaches no Valencia. Not touched. |
| L1350-1358, the five-tool benchmark | PRO-391, PRO-392 | right. Not touched. |
| L1405-1425, the frame catalogue and its peptide test | PRO-394, PRO-395, PRO-423 | right. Not touched. |
| L1509-1513, the decoy warning's authors | PRO-419 | right. Not touched. |
| L1800-1807, the 2016 reading and the 2025 comparison | PRO-390 | right, and owns its step. Not touched. |
| L2026-2030, prediction and transcription-factor study | PRO-424, PRO-414 | right. It states the names and draws no consequence, which is weaker than the model but not wrong. Not touched. |
| L2639-2648, the hypoxia strand | PRO-421 | right; **recast for reading (32).** |
| L2789-2801, the three RPS24 cancer papers | PRO-399, PRO-400, PRO-420 | right. Not touched. |

## Found and deliberately not changed

1. **L585-588, `sec-tail-against-leader`.** "Tested in five cell lines ...
   alike in kind across all six conditions." Five and six are both in
   PRO-252's claim and nothing in the claim says what the sixth condition is.
   The answer (one line at a second timepoint) is in PRO-252's note. Not
   citable, so not written. Owed 4.
2. **L996-1002, `sec-is-it-translated`.** The monosome and polysome result
   follows a paragraph saying the human footprint measurement "rests on glia
   and glioma alone". PRO-217's note puts the fractionation in human embryonic
   stem cells and neurons. The claim names no material, so the prose cannot.
   This is prior finding M13 and it is still open. Owed 5.
3. **L1360-1373, `sec-footprint-assignment`.** "One benchmark uses simulated
   footprints" reads as an outside benchmark. PRO-183's note says it was run
   by the authors of the winning method, that the simulator ships with one of
   the comparators, and that whole workflows were compared. None of the three
   is in the claim. This is the benchmark-as-outside-verdict shape and I could
   not repair it. Owed 3.
4. **L1777-1785 and L1746-1756, `sec-interactome`.** The 3,509 pairs, the 936
   gene-level interactions and the 73 per cent are yeast two-hybrid results,
   and the 2016 pairs are interaction profiling of cloned frames. "Yeast
   two-hybrid" is in the notes of PRO-106 to PRO-108 and in no claim in the
   file (the only assay name in a claim is the yeast one-hybrid of PRO-149).
   The prose therefore reports "684 of 936 not shared by all isoforms" with no
   assay named, and a reader cannot tell an assay negative from an absent
   interaction. The brief listed this hedge as one that is in the claim and
   dropped in the prose. It is not in the claim. Owed 2.
5. **L285-289, `sec-frameshift-tails`.** "In all cases tested" stands with no
   count. PRO-366's note says it is a handful of cases in a supplementary
   figure. Left as the authors' phrase, attributed, which is how the prose
   already has it. Owed 7.
6. **L808-811, `sec-tail-stress`.** "The consequence is that shortening the
   untranslated region is protective." The prose follows PRO-027's claim
   exactly. PRO-027's note says the cited line's verb is weaker than the
   claim's framing. That is a record-level question, not a prose one.
7. **L1036-1037.** "read here at medium confidence" publishes the record's
   `confidence` field, a term the chapter never defines. It is accurate
   (PRO-171 is `confidence: medium`). Left, because removing it deletes a
   hedge and I could not judge whether the book defines the term elsewhere.
8. **L1284-1293.** After edit 17 the sentence says "the second of the two".
   The reader will take that to be ORFquant, the second method the section
   describes. PRO-174 does not say which method is second. Owed 6.
9. **L3-5, the chapter's first paragraph.** It says `sec-ends` established
   that most isoform differences sit "at the start of the coding sequence, at
   the end, or outside the reading frame". The target section is about
   alternative nucleotides sitting at transcript ends and about start-site
   and poly(A) choice outweighing splicing. Close, not identical, and this
   chapter has no record for it. Not changed; the orchestrator can check it
   against chapter 1's records, which I did not open.
10. **L2468-2473, `sec-rps24`.** The paragraph on which versions are held is
    written in the pipeline's vocabulary ("held here", "findings recorded
    here"). It is true to PRO-281 and PRO-282 and it is a disclosure, so I
    changed only the count (edit 30).
11. **L2612.** After edit 31 the paragraph still opens the consequence
    section's protein evidence with a result on tagged constructs. No record
    holds an endogenous observation of either RPS24 protein end in the
    hypoxia work, and the staining in brain (PRO-283) is of one end only. The
    chapter says so in pieces; it nowhere says it in one sentence. I did not
    add that sentence because it is an absence, and the scoped form of it
    needs the orchestrator's ruling.
12. **Figures.** I did not open any SVG or figure script. Prior findings H3
    (five label strings in `rps24-microexons.svg` whose only source is an
    audit quote) and H9 (two denominators on one axis in
    `translated-denominator.svg`) are outside this file and I cannot say
    whether they are repaired.
13. **Inbound cross-references** from chapters 12 and 13 into this chapter
    (prior M10 to M12) were not checked. `check_xrefs.py` passes over all
    chapters.

## Records owed

1. **The cell line of the re-run in `sec-what-changes`, and a check of
   PRO-386's claim.** PRO-386 says the proteome on which the comparison was
   repeated "was produced by a group sharing its last author" with the
   comparison paper, citing the 2022 paper's byline. PRO-411 says that 2022
   paper's long-read data are Jurkat. PRO-005's note names a different line
   for the re-run. If the note is right, the 2022 paper supplied the pipeline
   and not the proteome, and PRO-386's "was produced by" should go. The line
   name is a missing fact (SCHEMA kind 1) and is promotable.
2. **The assay behind the isoform interaction results.** A claim stating that
   the protein-binding data of PRO-106 to PRO-108 are yeast two-hybrid
   against an open reading frame library with pairwise retest, and one for
   the 2016 dataset if the citing paper states it. Kind 1.
3. **Three facts about the simulated-footprint benchmark (PRO-183):** who ran
   it, what generated the simulated footprints, and that whole workflows were
   compared. PRO-183's note calls two of them "readable facts and promotable".
4. **The sixth condition in PRO-252.** Kind 1.
5. **The material of the monosome and polysome fractionation (PRO-217).**
   Kind 1.
6. **Which method is "the second" in PRO-174.** The claim should name it.
7. **How many cases "all cases tested" is (PRO-366).** Kind 1.
8. **The six names of the 2015 survey as the reference entry prints them.**
   PRO-387's claim says "under six names" and names two. If the claim listed
   the six, the APPRIS overlap could go back to three names (edit 15).
9. **PRO-256's claim** carries an ambiguous phrase that the prose therefore
   also carries (entry 8, withdrawn): "roughly 15 per cent of tandem-tail genes with significantly
   different stabilities". Its note gives the denominator; the claim should.

10. **Four claims that reuse six or seven words of their own stored quote:**
    PRO-199, PRO-352, PRO-208, PRO-348. The prose no longer carries the spans
    (entry 39) but any later writer working from those claims will put them
    back. PRO-352 was already restated once for an eight-word span.
11. **The construct behind the AKR7A2 and ALDH9A1 localisation results.**
    `sec-leader-sets-protein` reads as endogenous protein. PRO-236's and
    PRO-237's notes say transfected in vitro transcribed messenger RNA with a
    carboxy-terminal GFP tag. Prior finding L10; note-only, so unwritten. Kind
    1 and promotable.
12. **What called the disordered regions in PRO-129 and PRO-409.** The prose
    at L233-237 follows PRO-409's claim ("that disorder comparison was made on
    models"). The second read of PRO-409 says the cited line does not name the
    tool that assigned disorder, so the claim may itself be a step past its
    line. A record question; the prose was not changed.

## Coverage

Every line of the chapter was read with the claims of every bibkey it cites
beside it; notes were read in full for the dependence records and for any
record where a hedge was in question, and at their first forty-five words
elsewhere. All 353 claims were also screened for records the prose does not
use: the screen found PRO-405, PRO-407, PRO-410, PRO-411, PRO-412, PRO-413,
PRO-415, PRO-416 and PRO-417, all promoted on 2026-12-05, all unused or half
used, and all now cited (edits 4, 19, 20, 23, 25 to 28). PRO-011, PRO-016 and
PRO-041 screen as unused but their content is in the prose in other words.

| section | edits |
|---|---|
| `sec-what-changes` and its three subsections | 1, 2, 3, 4, 34, 35 |
| `sec-utr-only` through `sec-leader-efficiency` | 5, 6 |
| `sec-tail-against-leader` through `sec-tail-scaffold` | 7, 9 to 13 |
| `sec-is-it-translated`, `sec-two-routes-agree` | 14 |
| `sec-sceptical-pole` | 15, 39 |
| `sec-footprint-assignment` | 16, 17 |
| `sec-unannotated-frames` | none |
| `sec-digest-reach`, `sec-search-database` | 18, 19, 20, 27, 28, 39 |
| `sec-interactome` through `sec-isoform-localisation` | 21 to 26, 37 |
| `sec-how-much-protein`, `sec-rna-against-protein`, `sec-protein-gap` | 39 |
| `sec-rps24` and its subsections | 29 to 33, 36, 38 |
| `sec-cltc-microexon` | none |

## Where the chapter is weakest

Not in its numbers and no longer in its dependences. It is weakest where a
protein-level word is carried by an experiment one rung below it. Three
places: the isoform interaction results, where the assay is in no claim and
so in no sentence; the RPS24 consequence section, where every functional
result is a tagged construct and the chapter's own case study never shows
either endogenous protein end apart from one antibody stain; and the
footprint sections, where "translated" is a threshold on occupancy assigned
by a rule, which the chapter explains well eighty lines after it first uses
the word. The second weakness is length doing the work of structure:
`sec-footprint-assignment` and `sec-digest-reach` are each a run of
well-scoped paragraphs with no sentence saying which of them a reader needs.
