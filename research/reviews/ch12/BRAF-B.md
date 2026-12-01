# Review BRAF-B: logic and independence structure, DRG-072 to DRG-141

Reviewer scope: inference structure, independence, internal consistency, and the strength of
the reversal. Quote-checking was excluded by the brief and was not attempted.

**Warning to whoever applies these corrections.** This review contains short spans of source
wording, with line anchors, because an independence or tiering error cannot be demonstrated
without them. They are evidence, not drafting material. Do not paste any phrase from this file
into a `claim`, a `note` or the book, and do not treat any sentence here as a replacement
sentence. Each finding says what must change; re-derive the wording yourself and re-anchor it.
(This is the failure mode recorded in memory as "corrections can copy the source".)

**One correction to my own method, recorded because it nearly produced a false finding.** My
first pass searched the sources with `grep | cut -c1-260`. On this corpus a `content.lines`
line can be a whole paragraph, so `cut` silently hid the tail of every long line and I wrongly
concluded that a caveat was absent from Poulikakos 2011. It is there, at the end of L25. Any
later pass searching these documents must print whole lines.

Sources opened: Aya 2024 (`/clipboard/braf/usr_43dc345219f1`), Johnson 2018
(`/clipboard/braf/usr_302497547ad7`), Rizos 2014 (`/clipboard/braf/usr_da02758a0830`),
Shi 2014 (`/clipboard/braf/usr_277e2cb81eaa`), Poulikakos 2011 (`/papers/PMC3266695`),
Salton 2015 (`/papers/PMC4435825`), Pupo 2017 (`/papers/PMC5426037`), plus the two papers the
file's own leads named and had not opened: Ajiro & Zheng 2015 (`/papers/PMC4687071`) and
Bokharaie 2022 (`/papers/PMC9312936`).

Coverage note: DRG-086 to DRG-118 were checked for BRAF cross-references and contain none, so
nothing in that block is affected.

---

## 1. Independence

**Conclusion.** Aya 2024 is the only work in the set with no author in common with any other,
and that is the reversal's real strength. Everything else falls into two clusters — a
New York/UCLA/Vanderbilt/Bethesda cluster (Poulikakos 2011, Salton 2015, Shi 2014,
Johnson 2018) and a Sydney cluster (Rizos 2014, Pupo 2017) — joined through Melanoma Institute
Australia. Four independence statements in the file are overstated and one is wrong about which
papers are involved.

### The matrix

Shared authors, from the bylines in `research/12-proteoforms-drugs.yml`, each confirmed against
the paper's own author line. Diagonal is byline size.

|                | Poul 2011 | Salton 2015 | Rizos 2014 | Shi 2014 | Pupo 2017 | Johnson 2018 | Aya 2024 |
|----------------|-----------|-------------|------------|----------|-----------|--------------|----------|
| Poulikakos 2011| (24)      | 3           | 0          | **8**    | 0         | 1            | 0        |
| Salton 2015    | 3         | (6)         | 0          | 0        | 0         | 0            | 0        |
| Rizos 2014     | 0         | 0           | (16)       | 2        | **9**     | 0            | 0        |
| Shi 2014       | **8**     | 0           | 2          | (19)     | 2         | 2            | 0        |
| Pupo 2017      | 0         | 0           | **9**      | 2        | (12)      | 0            | 0        |
| Johnson 2018   | 1         | 0           | 0          | 2        | 0         | (13)         | 0        |
| Aya 2024       | 0         | 0           | 0          | 0        | 0         | 0            | (8)      |

- Poulikakos 2011 × Salton 2015 (3): Salton, Poulikakos, Misteli.
- Poulikakos 2011 × Shi 2014 (8): Shi, Kong, Moriceau, Dahlman, Kelley, Sosman, Ribas, Lo.
- Poulikakos 2011 × Johnson 2018 (1): Sosman.
- Rizos 2014 × Pupo 2017 (9): Pupo, Boyd, Fung, Carlino, Menzies, Kefford, Scolyer, Long, Rizos.
- Rizos 2014 × Shi 2014 (2): Kefford, Long.
- Shi 2014 × Pupo 2017 (2): Kefford, Long.
- Shi 2014 × Johnson 2018 (2): Johnson, Sosman.

### Shared material, not just shared authors

- **Pupo 2017's patients are Rizos 2014's patients.** Pupo L19 names them as patients 7, 10 and
  28 of its reference 5, and its reference 5 (Pupo L57) is Rizos 2014. Rizos uses the same
  numbering (L113, L116). Stated in the source, not inferred.
- **Shi 2014 draws on the Sydney material three ways.** Kefford and Long are authors under
  affiliation 11, Melanoma Institute of Australia / Westmead / University of Sydney (Shi L15);
  and the acknowledgements (Shi L147) thank Gulietta Pupo (MIA) for technical assistance and
  Richard Scolyer (MIA) for pathology — two Rizos/Pupo authors contributing without a byline.
- **Shi 2014 and Poulikakos 2011 share tissue pipelines, not only authors.** Poulikakos's
  acknowledgements (L35) thank the Vanderbilt Innovative Translational Research Shared Resource,
  Pamela L. Lyle for scoring tumour sections, and Thinle Chodon for tumour procurement; Shi's
  (L147) thank the same Vanderbilt personnel, and Chodon is an author. Both cohorts accrued at
  UCLA and Vanderbilt-Ingram. Neither paper states whether individual patients recur, so the
  6/19 and the 6/48 cannot be presented as two independent samples of one population.

### Findings

1. **DRG-119** — "Independent of both earlier papers: no author of this byline appears on
   Poulikakos et al. 2011 or Salton et al. 2015" is true (0 and 0) but stops where it matters.
   Pupo 2017 shares 9 of its 12 authors with Rizos 2014 and uses Rizos's own patients. A writing
   pass reading DRG-119 beside DRG-136 will count Sydney twice: once as an independent group
   testing the lesion, once as an independent patient frequency.
   *Must change:* the note has to state that DRG-119 to DRG-122 and DRG-136 to DRG-137 are one
   group and one cohort, with the 9-author overlap and the Pupo L19 patient identity as the
   anchor.

2. **DRG-136** — "the one genuinely independent patient frequency in the record set" is
   overstated: independent of Poulikakos 2011 by authorship only, while its own institute
   supplied authors and personnel to Shi 2014, the third frequency. And "whose three patients may
   well be drawn from it" hedges a fact the source states.
   *Must change:* restrict the independence claim to authorship relative to Poulikakos 2011, and
   replace the hedge with the stated identity.

3. **DRG-136** — the units trap names two numbers; the paper gives three. Result: 12 of 38 Prog
   tumours, 32 per cent (L74, L75). Discussion: 31 per cent of patients (L140). Figure 1A panel:
   29 per cent (L82). The paper reconciles none of them.
   *Must change:* add the third figure, so a writer meeting 29 per cent in the figure does not
   treat it as a fourth series.

4. **DRG-138** — both counts are correct: 8 shared authors with Poulikakos 2011 (Shi H. being
   Shi 2014's own first author), 2 with Rizos 2014 (Kefford, Long). The Australian-institute
   point is correct and understated. What the note omits is on the other side: the same
   acknowledgement-level overlap with Poulikakos 2011 described above, which bears directly on
   whether 6/48 and 6/19 are independent.
   *Must change:* add the Poulikakos 2011 material overlap.

5. **DRG-131** — "a genuinely independent one, sharing no authors with it" is **correct**
   (Aya 2024 × Salton 2015 = 0). "The 2024 authors thank the originators for the reporter, so
   they tested the same construct among others" is half-supported: Aya L134 thanks Misteli and
   Salton for sharing their minigene reporter, but the paper never says which of its five
   reporters that was.
   *Must change:* tier the second half as inference from the acknowledgement.

6. **DRG-123** — "NOT fully independent of Poulikakos et al. 2011: Sosman, J. A. is an author of
   both" is correct (1 shared). It now needs a second overlap: Johnson 2018 shares two authors
   with Shi 2014 (Johnson, Sosman), and Shi 2014 entered the set today as DRG-138.
   *Must change:* record that overlap on DRG-123, DRG-140 or DRG-141.

7. **DRG-139 — wrong about which papers the figure cites.** Aya L113 attaches "up to 30% of
   melanoma patients under BRAFi" to its references 17, 18 and 23. From Aya's reference list
   (L148–L150): 17 is **Poulikakos 2011**, 18 is **Rizos 2014**, 23 is **Johnson, Menzies,
   Zimmer, Eroglu, Ye, Zhao, Rizos, Sucker, Scolyer, Gutzmer et al. (2015), a multicentre
   meta-analysis** in Eur J Cancer. Shi 2014 is Aya's reference 27 and is not cited there. So the
   note's "Two of the three cited sources are the papers at DRG-136 and DRG-138" is wrong twice:
   the second held source is the originating 2011 paper itself (DRG-076), and the third is a
   pooled re-analysis whose own authors include Rizos, Scolyer and Menzies.
   *Must change:* restate the trio correctly; mark Shi 2014's 6 of 48 as a fourth series not
   cited for this figure; and drop any implication that fetching the 2015 paper would complete
   the range, since a meta-analysis over those cohorts cannot add an independent member.

8. **DRG-121** — the note calls Pupo's reference 11 "a separate combination-therapy cohort, so it
   is secondhand here". Pupo's reference 11 (Pupo L63) is Long, Fung, Menzies, Pupo, Carlino,
   Hyman, Shahheydari, Tembe, Thompson, Saw et al., Nat Commun 2014 — the same Sydney group, with
   at least six authors shared with Rizos 2014.
   *Must change:* identify it as the same group's own series rather than a separate cohort.

9. **The standing SOURCE INDEPENDENCE lead** (file line ~3575) covers CD19, PD-L1 and AR and says
   nothing about BRAF, although fifteen records added today turn on independence.
   *Must change:* put the two clusters and the MIA bridge in that lead, so the structure sits in
   one place instead of being distributed across five notes that each see part of it.

---

## 2. Inference versus measurement, DRG-127 to DRG-141

**Conclusion.** The measurement-versus-interpretation tiering is mis-assigned in three records
(DRG-129's note, DRG-131's note, DRG-135). Beyond tiering, ten of the fifteen have a defect in
the claim, the note or the figure_idea; five are clean as written (DRG-128, DRG-134, DRG-136,
DRG-138, DRG-141, the last three subject to §1). The worst case is DRG-135, where the project's
own conclusion about what the drug does is attributed to the authors, who decline it two pages
later.

| id | what it actually is | tiered right? | other defect |
|----|---------------------|---------------|--------------|
| DRG-127 | measurement (WGS + genomic PCR across the breakpoint) | yes | figure_idea, finding 10 |
| DRG-128 | the 2024 authors' report of the 2011 reasoning | yes | — |
| DRG-129 | measurement (the 2011 wording itself) | **no** | finding 11 |
| DRG-130 | measurement | yes | claim, finding 12 |
| DRG-131 | measurement (non-replication) + measurement (SNV present) | **no** | finding 13 |
| DRG-132 | interpretation, correctly labelled | yes | claim, finding 14 |
| DRG-133 | measurement | yes | claim, finding 15 |
| DRG-134 | the authors' own limitation statement | yes | — |
| DRG-135 | measurement + project inference as the authors' | **no** | finding 16 |
| DRG-136 | measurement | yes | §1 findings 2, 3 |
| DRG-137 | measurement | yes | claim, finding 17 |
| DRG-138 | measurement | yes | §1 finding 4 |
| DRG-139 | observation about a citation | yes | note wrong, §1 finding 7 |
| DRG-140 | measurement | yes | claim, finding 18 |
| DRG-141 | measurement | yes | — |

### Findings

10. **DRG-127, figure_idea** specifies depth "falling to nothing between two marked points". The
    paper reports a decrease in coverage at specific regions (L91), and the whole reason the
    deletion was missed in 2011 is that it sits in a subpopulation — L91 frames the hypothesis as
    deletions present in only a sub-population of cells. Drawn to zero, the figure would assert
    clonality the paper denies, and it would be the book's own error, not an inherited one.
    *Must change:* the figure_idea must not show coverage reaching zero, and the note must record
    that the deletion is subclonal in C3. Separately, Aya treats C3 as a non-clonal subline (they
    derive C3 clone #3 from it, L62), so "its drug-resistant clone" in the claim is the 2011
    usage, not the 2024 one.

11. **DRG-129, note.** Two defects. (a) The explanation it offers for why the array missed the
    deletion — windows wider than the deletion, single-copy loss near the detection floor — is
    the project's own reasoning, but the note attributes it to "the 2024 authors' explanation".
    Aya's actual explanation is cell heterogeneity (L91). (b) The cross-reference is wrong:
    "recorded at DRG-133's note" points at insufficient *patient* sequencing depth, a different
    assay answering a different question.
    *Must change:* label the window-width argument as the project's own, give Aya's heterogeneity
    explanation as the authors', and delete the DRG-133 pointer.

12. **DRG-130, claim.** Three errors in one sentence.
    - "each carrying a different one of the shortened messages" is **false**. Aya L63 assigns
      BRAF3-9 to C3, BRAF1-9 to PRT#3, BRAF2-11 to PRT#4, BRAF1-11 to M397AR and BRAF1-9 to
      SK94AR — four distinct isoforms across five lines, BRAF1-9 twice. (L92 swaps PRT#3 and
      PRT#4 relative to L63, so the paper is internally inconsistent about which subline carries
      which; the book must not name sublines.)
    - "Five vemurafenib-resistant melanoma lines" is five resistant derivatives of **four**
      parental lines: PRT#3 and PRT#4 both come from 1205Lu (L62, L63). Five lines are not five
      independent genomes.
    - Whole genomes were read for **three** resistant lines. This is settled by Aya's key
      resources table (L165), which deposits WGS data for exactly four samples: SKMEL-293,
      SKMEL-293 C3, PRT#4 and SK94AR, under BioProject PRJNA1002475. PRT#3 and M397AR were not
      sequenced; their breakpoints came from PCR and Sanger (L114). A further consequence: only
      the SKMEL-293/C3 pair has a parental genome, so for PRT#4 and SK94AR the absence of the
      deletion from the parental line rests on the genomic PCR (L103), not on WGS.
      **DRG-080 and the resolution lead repeat the error**, both saying the report sequenced the
      genomes of five resistant lines.
    *Must change:* correct the isoform count, the line/parental count and the genome count in
    DRG-130, DRG-080 and the lead, anchoring the genome count to L165. Also tier the "precisely
    encompassing the skipped exons" statement as the authors' own discussion summary (L114)
    rather than a per-line comparison the record checked.

13. **DRG-131, note.** "it rides along in this one clone, which also carries the deletion" is the
    project's inference stated as settled. The substitution is one of only three single-nucleotide
    differences Aya reports between the two genomes at the locus (L65, L76) and was acquired with
    resistance, which the passenger reading has to absorb rather than ignore. There is also a
    completeness problem with that three-variant list: Ajiro & Zheng (PMC4687071 L10, L19) state
    that C3 carries a second intron 8 substitution, −435 C-to-A, which Aya does not list. Ajiro
    cite this to their references 10 and 11 — Poulikakos 2011 and Salton 2015 — so it is
    secondhand and most likely from Salton's supplementary data, which this project does not
    hold; it is not an independent contradiction.
    *Must change:* tier the passenger reading as the project's inference, and record the −435
    variant as a reported variant absent from Aya's list, flagged as needing confirmation against
    Salton's supplement before it is relied on. Aya's conclusion that SNVs are unlikely to explain
    altBRAF (L89) should be tiered accordingly.

14. **DRG-132, claim.** "In every resistant line examined, the shortened message came only from
    the mutant copy of the gene and never from the normal copy." One line has no normal copy:
    SK94AR's parent SKMEL-94 is homozygous for T1799A, which Aya states on the same line (L64),
    so that line cannot demonstrate allele restriction at all.
    *Must change:* restrict the claim to lines carrying both copies. The note's tiering ("an
    argument from a measurement rather than a measurement") is correct and should stay.

15. **DRG-133, claim.** "Two of eight" mixes populations and is not a statement about resistant
    melanoma. Of the 8 altBRAF-positive tumours (L96): 3 were BRAF V600E (two melanomas, one
    breast carcinoma); only those two melanomas had received MAPK inhibitors; the other five were
    non-V600E or BRAF wild type and MAPKi-naive. The two deletions (L97) were in one of the two
    MAPKi-treated V600E melanomas and in the V600E breast cancer. **No deletion was demonstrated
    in any non-V600E or BRAF wild-type tumour.** The informative figures are therefore 2 of 3
    V600E tumours and 0 of 5 others, across five cancer types.
    Also, "the samples sequenced most deeply across the gene" is stronger than L97, which says
    those two had particularly high coverage in that region compared with the rest.
    *Must change:* give the breakdown by mutation status and treatment, and soften the depth
    statement.
    **Related trap:** Aya's discussion (L117) says they found evidence for genome deletions
    associated with altBRAF "in treatment-naive, non-V600 BRAF mutant and even in wild-type BRAF
    tumor samples". L97 does not support that for non-V600E or wild-type tumours. Any record
    built from L117 inherits the paper's own overstatement; DRG-133 or DRG-135 needs a warning.

16. **DRG-135 — the project's conclusion attributed to the authors, and it sets the chapter's
    framing.** The claim's second sentence has two halves and they need separating.
    - "deletions in this stretch of the gene arise on their own" **is** the authors' inference.
      L116 says the detection of altBRAF in treatment-naive samples suggests genomic alterations
      in that region are relatively frequent even in the absence of selection pressure. It is
      their inference and it is weakly anchored — no deletion was shown in any treatment-naive
      non-V600E or wild-type tumour (finding 15) — but the record is right to attribute it.
    - "with the drug selecting the cells that carry them rather than causing them" is **the
      project's addition, and the authors contradict it**. L117: it will be of interest to
      investigate whether MAPK inhibitors contribute to the generation of altBRAFs, and it is
      conceivable that MAPK inhibitors promote genome rearrangements of this kind, followed by
      clonal selection. L127 (Limitations) leaves open whether the deletions become apparent
      because of their selective advantage under V600E plus vemurafenib.
    The note escalates further — "The drug does not create the form, and on this evidence it does
    not even create the lesion; it selects cells in which the lesion is already present" — which
    is the file's strongest sentence about this case and is unsupported by the paper it cites.
    *Must change:* split the claim so the frequency inference is attributed and the selection
    statement is removed; add the authors' own open question from L117 and L127; rewrite the note
    so it no longer asserts what the drug does. See §3 finding 22 for the knock-on.

17. **DRG-137, claim.** "while full-length message from the same tumours carried both the mutant
    and the normal form" puts the observation in the wrong sample. Rizos L75: the shorter
    transcripts were mutant-only in the **progressing** tumours, but the heterozygous full-length
    product was seen in the **matched pre-treatment** samples, available for 9 of the 12 patients,
    and the paper says "usually" heterozygous rather than always.
    *Must change:* move the heterozygosity to the pre-treatment samples, give the 9-of-12
    denominator, and keep the paper's hedge.

18. **DRG-140, claim.** "sequencing the RNA confirmed a single shortened message" — "single" is
    the project's addition. Johnson L31 says the breakpoints gave an in-frame internal deletion
    rather than a fusion product, confirmed by RNA sequencing, and says nothing about how many
    transcripts.
    *Must change:* remove the numerical claim.

---

## 3. Internal contradiction

**Conclusion.** No new record flatly contradicts a surviving older one, but seven older records
were left un-annotated, the resolution lead cites the wrong record for what survives, one older
record duplicates a new one's anchor, and — most seriously — the chapter can no longer claim
that the drug *selects* a pre-existing form. The 2011 authors raised that possibility as
something their assay could not exclude; nobody has measured it; and the 2024 authors leave the
opposite open.

19. **DRG-077 and DRG-129 are the same record.** Both cite PMC3266695 lines L20, and their quotes
    overlap (DRG-129's is DRG-077's with one word prepended). `research/SCHEMA.md` forbids reusing
    a `(doc_id, lines)` anchor outside the single-line abstract-only case and says explicitly that
    two records sharing a line and quoting overlapping text is still double-counting. This is full
    text. Neither note names the other.
    *Must change:* merge or re-anchor, keeping DRG-129's observation about the hedged wording.

20. **The resolution lead cites the wrong record for what survives.** It reads "WHAT SURVIVES
    REGARDLESS: the dimerisation mechanism, and the enrichment of these forms under treatment,
    DRG-077 and DRG-078." DRG-077 *is* the array-CGH-plus-splicing-attribution record, the
    reasoning that did not survive. Enrichment under treatment is DRG-076. (DRG-078, the
    dimerisation record, is unaffected in content but has no note of its own.)
    *Must change:* cite DRG-076 and DRG-078.

21. **DRG-076 has no note and now reads as contradicted.** It records the variants in none of 27
    tumours from drug-naive patients; DRG-135 records them in treatment-naive tumours. These are
    not in conflict: Poulikakos used an RT-PCR product-size assay on 27 tumours, Aya counted
    non-canonical junction reads across 2,835 RNA-seq samples, and the altBRAF read fractions Aya
    reports are a small minority of BRAF reads in every case. (Those fractions sit in an
    OCR-rendered figure panel at L107, so the individual values should be re-read from the figure
    before any of them is quoted.) Nothing in the file says this, and the one lead that addresses
    it overstates, saying the 2024 result removes the clean before-and-after contrast.
    *Must change:* note on DRG-076 stating the sensitivity difference, so the pair reads as a
    difference in assay sensitivity rather than a reversal of the 2011 negative; and soften that
    lead.

22. **"Selects" is not available, and neither is "induces".** The most consequential item here.
    - The caveat the file attributes to Poulikakos 2011 **is in the paper**, at the end of L25:
      the assay employed cannot exclude that such variants are expressed in small amounts prior
      to drug selection and are subsequently selected under continuous treatment. The lead's
      attribution is accurate. (My first pass reported it absent; that was a `cut` artefact, see
      the method note at the top.)
    - What is wrong is the lead's `why`, which concludes that "the drug selects an isoform the
      tumour was already making" is *supported*. A statement that an assay cannot exclude
      pre-existence is not evidence of pre-existence. It supports neither branch.
    - Nothing since has measured it. Rizos L75 found full-length only in the matched
      pre-treatment samples of 9 of the 12 variant-positive patients — again an absence at that
      assay's sensitivity, the same limit invoked in finding 21. Aya L63 reports no altBRAF in
      the parental lines, also by RT-PCR, so it carries the same limit; and Aya's parental WGS
      was targeted at about 30× (L207), which would not resolve a rare subclone.
    - The best argument for a pre-existing lesion is in the 2011 paper and is about the lesion
      rather than the splicing, and the file does not have it. Poulikakos generated five
      independent vemurafenib-resistant populations from SKMEL-239 (L17); the p61 band appeared
      in three of them, C1, C3 and C4 (L19), with the exon 3/9 junction confirmed in C1 and C4 by
      junction-specific qPCR (L20); and DNA fingerprinting confirmed all the resistant clones came
      from the same patient, excluding cross-contamination (L25 methods). Three independent
      selections from one culture yielding the same transcript is more parsimoniously read as one
      pre-existing deleted subclone selected three times than as three independent rearrangements
      — but only C3's breakpoint has ever been sequenced, so this is the project's inference and
      must be tiered as one.
    - Against it stands Aya L117, where the authors raise drug-promoted rearrangement followed by
      selection as their own open question.
    *Must change:* the chapter may say the form is not made by splicing. It may not say the drug
    selects a form the tumour was already making, and it may not say the drug makes it. The lead's
    `why` has to stop calling selection supported; DRG-135's note and the resolution lead's
    closing sentence about selecting rather than inducing have to go; and if the project wants the
    selection reading, it needs its own record built on Poulikakos L17/L19/L20, labelled as
    inference, with the single-breakpoint caveat on it.
    *Asymmetry worth recording:* for CD19 the pre-existence *is* measured. DRG-072 anchors exon 2
    skipping at a median inclusion near 96 to 97 per cent in 75 untreated marrows, so a few per
    cent of transcripts lack the exon before any drug. The chapter's selection theme survives on
    CD19 and not on BRAF, and the two anchor cases should not be presented as parallel.

23. **DRG-125's instruction is stale and uncross-referenced.** Its note says not to present the
    heterogeneity as evidence for either cause because no source in this corpus makes that
    argument. Aya now makes it: one isoform per line argues against a general misregulation of
    BRAF splicing (L63), with the per-line deletions at L92 and L114. DRG-130's note says it
    "absorbs DRG-125", but DRG-125 was left unamended, so the prohibition still stands in the file.
    *Must change:* amend DRG-125 to point at DRG-130 and to record that the argument now exists in
    a source. The caution should be retained for the *patient-level* heterogeneity — Poulikakos's
    four patterns (DRG-125) and Rizos's three (L75) have never had deletions sought in them.

24. **DRG-079 is the record the reversal most damages, and it has no note.** It states that a
    splicing change can have a single-base cause, anchored on the −51 substitution. On the
    evidence now held, that substitution does not have the effect attributed to it: Aya could not
    reproduce it across five reporters (L76), Pupo found it absent in three patients (DRG-119),
    and Ajiro & Zheng's experimental branch-point mapping found no branch point at −51 in either
    wild-type or mutant lariats and no change in the predicted branch-point conservation value
    (PMC4687071 L23).
    *Must change:* note on DRG-079 pointing to DRG-131 and DRG-120, and demote the claim from what
    was shown to what was proposed.

25. **Older records the new set should have annotated and did not:** DRG-076 (finding 21), DRG-077
    (finding 19), DRG-079 (finding 24), DRG-120 (its prediction-based doubt is now confirmed twice
    over and deserves the upgrade), DRG-121 (finding 26), DRG-122 (finding 27), DRG-125
    (finding 23) — seven. DRG-078 needs no content change but is miscited by the lead
    (finding 20). DRG-123 and DRG-126 were correctly updated.

26. **DRG-121 now sits beside three combination-treated cases.** Its claim says patients on a BRAF
    plus MEK inhibitor rarely acquire resistance by this route. Johnson 2018's index patient
    progressed on dabrafenib with trametinib carrying a deletion (DRG-140), and both of Aya's
    MAPKi-treated HMF melanomas had had dabrafenib plus trametinib (L96). Still the 2017 authors'
    reading, but no longer unqualified.
    *Must change:* note on DRG-121 pointing at DRG-140 and DRG-133.

27. **One observation, three records, two of them secondhand.** The allele restriction is recorded
    at DRG-122 (Pupo 2017, which its own note says has it secondhand from Poulikakos 2011 and
    Rizos 2014), DRG-132 (Aya 2024) and DRG-137 (Rizos 2014, the primary). The new set neither
    promoted DRG-137 nor demoted DRG-122.
    *Must change:* note on DRG-122 naming DRG-137 as the primary anchor.

28. **The "STILL OPEN" lead asks for a paper that cannot close the gap.** It calls the third source
    behind "up to 30%" a 2015 paper by Johnson and colleagues on acquired resistance, not held and
    not sought, and says the range cannot be stated completely without it. It is a multicentre
    meta-analysis (Aya ref 23; Pupo ref 3) pooling the same series, with Rizos, Scolyer and
    Menzies among its authors, so it cannot add an independent member to the range.
    *Must change:* rewrite that lead to say the trio contains no third independent cohort.

---

## 4. The reversal itself

**Conclusion.** "Resolved for the cell models, open for patients" is the right shape and should
be kept. The file's version is **too strong in two places** — what it says the drug does
(§3 finding 22) and the patient arithmetic (§2 finding 15) — and **too weak in one**: it has
filed away as "therapeutics rather than resistance" the only published result that the 2024
paper's own therapeutic conclusion contradicts. The project is not over-reading one paper on the
central question; it is inheriting that paper's two overstatements without noticing them.

### The best remaining case that the messages are genuinely spliced

29. **The splicing-modulator result stands and the file does not hold it.** Aya L113 concludes
    that splicing modulatory drugs will not restore BRAF's splicing patterns and therefore will
    not restore susceptibility to BRAF inhibitors. They tested no splicing modulator. Salton 2015
    did, and the results are specific rather than general: spliceostatin A and meayamycin B
    lowered BRAF3-9 in C3 cells while leaving BRAF8-9 unchanged, SF3B1 knockdown reproduced it,
    ERK1 alternative splicing was unaffected as a control, the effect repeated in M397AR for
    BRAF1-11 with BRAF10-11 only moderately changed, and spliceostatin A blocked C3 xenograft
    formation and shrank established C3 tumours with a matching fall in BRAF3-9 but not BRAF8-9
    (PMC4435825 L21, L24, L26). Aya's conclusion does not follow from Aya's own model: on a
    deleted allele the exon 3-to-9 junction is still a real splice junction, so inhibiting SF3B1
    can still lower its product. The mechanism changed; the drug target did not disappear.
    *Must change:* Salton's modulator result belongs in claims, with a companion record or note
    that Aya's therapeutic conclusion is an inference its own data do not test.
    *And the point that runs the other way, which the file also lacks:* in the endogenous cells
    BRAF3-9 fell while BRAF8-9 did not. That is what two separate alleles predict and not what
    competition between splice sites on one pre-mRNA predicts. It is a point *for* the reversal,
    read off the splicing paper's own data.

30. **A second intron 8 variant is missing from Aya's list.** See §2 finding 13. Secondhand in
    Ajiro & Zheng and unconfirmed here, so it is a gap in an argument the deletion data do not
    need rather than a counter-result.

31. **Trans-acting regulation of the junction.** Salton reports that knocking down SRSF6, but not
    SRSF1 or SRSF3, reduced endogenous BRAF3-9 by about 30 per cent in C3 cells, and that mutating
    an SRSF6 site at −129 did likewise in the minigene (L19). Aya's allele-specificity argument
    does not exclude this, because on the deletion model only one allele carries the junction, so
    a trans factor acting on it would also look allele-specific. This does not rescue the splicing
    account of origin, but it does mean the junction's use is regulated, and it is worth a claim.

32. **Bokharaie 2022 (PMC9312936)** reports differential expression of spliceosome components
    between SK-MEL-239 and its resistant derivative. Correlative, and with the deletion known the
    natural reading is consequence or coincidence. Weak.

### Is the project over-reading one paper from one group?

On the central question, no, and the reasons are worth recording because they are what makes the
reversal hold rather than merely contradict:

- Aya 2024 has zero author overlap with every other work in the set (§1), and it thanks three
  other laboratories for the five cell-line pairs (L134), so the models are not its own.
- The C3 breakpoint is established twice by different methods: a coverage drop with reads spanning
  both introns, then a genomic PCR product whose Sanger sequence crosses the junction at the
  predicted position (L91).
- The pattern repeats across four parental backgrounds and four distinct isoforms, with each
  line's deletion boundaries tracking its own missing exons (L92, L114). A shared splicing defect
  does not produce a different lesion per line.
- Negative controls are reported: no other BRAF deletions in the same alignments, in cell lines
  (L92) or in patient samples (L97), which is what rules out alignment artefact.
- The −51 account fails independently in three places: Aya's five reporters (L76), Pupo's three
  patients (DRG-119), and Ajiro & Zheng's experimental branch-point mapping.
- The allele restriction was on record in patients in 2014 (DRG-137) and the deletion model
  explains it without extra assumptions.

**The file's own lead list named the two strongest potential objections — Ajiro & Zheng 2015 and
Bokharaie 2022 — said "Neither opened", and the pass then declared the question resolved.** I
opened both. Neither weakens the reversal, and the way they fail to is the most interesting thing
in this review.

- Ajiro & Zheng mapped branch points experimentally by lariat RT-PCR and found **no** branch point
  at −51 in either wild-type or mutant lariats, nor at the two cryptic positions Salton proposed,
  and found the C-to-G change did not alter the predicted branch-point conservation value (L23).
- Their positive result — mutant BRAF using proximal branch points where wild type uses distal
  ones (L25) — was obtained on a **chimeric substrate in which intron 3's 5′ splice site was
  fused to intron 8's 3′ splice site** (L19, L30). Structurally, that construct is the deletion
  allele. The experiment shows that the deletion topology splices efficiently and picks nearby
  branch points; it is not evidence that an intact pre-mRNA can skip exons 4 to 8. (Their
  wild-type substrate also had a different intron and a different donor, so the branch-point
  comparison is confounded independently of this.)
- Three independent groups — Salton (NCI Bethesda), Ajiro & Zheng (NCI Frederick) and Bokharaie
  (UCD Dublin) — analysed the same SK-MEL-239 pair with RNA-level methods and all three called it
  alternative splicing.

### My position, plainly

- **"Resolved for the cell models" is right and can be stated with more confidence than the file
  does**, provided the record stops saying five genomes were sequenced (three resistant lines
  were, L165) and stops saying five different messages (four were). Fixing those makes the claim
  both accurate and stronger, because the argument is four distinct lesions across four parental
  backgrounds, each matching its own transcript.
- **"Open for patients" is right but stated in the wrong units.** The defensible version: a
  deletion has been demonstrated in three patient tumours in total — Aya's two (L97) and
  Johnson's one (DRG-140) — every one BRAF V600E; no published series has looked for these
  deletions in a cohort of resistant tumours at sufficient depth; and in the only cross-cancer
  screen the deletion appeared in two of the three V600E transcript-positive tumours and in none
  of the five that were non-V600E or BRAF wild type.
- **Too strong:** DRG-135's note, and the resolution lead's closing claim about selecting rather
  than inducing. Nothing measures when the lesion arose; the 2011 caveat says only that
  pre-existence cannot be excluded, and Aya L117 and L127 keep drug-promoted rearrangement open.
  The chapter's theme has to survive on the form not being what it was thought to be, not on the
  drug selecting it. The strongest available selection argument (Poulikakos's three of five
  independent selections, §3 finding 22) is the project's own inference and is not yet in the file.
- **Too weak:** the Salton modulator result and the deletion model's own prediction about it
  (finding 29). That is the live objection to the 2024 paper's therapeutic conclusion and it also
  supplies a point in the reversal's favour the file currently lacks.
- **The case is worth keeping,** but for a sharper reason than the lead gives. The lead's version
  is that a low-resolution DNA assay found nothing and was believed. The evidence supports
  something narrower and more useful: the RNA evidence was correct and reproducible, three
  independent groups reproduced it, and it still supported the wrong cause for thirteen years
  because the measurement could not distinguish a skipped exon from a deleted one. That
  distinction is what the chapter should be built to carry, and it is a statement about
  measurement, which means it needs its own record rather than being asserted in prose.
