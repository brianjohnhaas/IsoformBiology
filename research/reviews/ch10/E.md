# Reviewer E — claim records against their sources

Block: `research/10-variants-qtl.yml`, VAR-281 to VAR-327 (47 records, all of them
agent D's clinical-classification material). Second, bounded job further down:
the four items the dispatch pulled out of the "From agent A (the colocalisation
gap)" section of `research/reviews/notes-ch10.md`, and a verdict per heading on
the agent D section that covers my own block.

Every cited line was opened and read with `paperclip cat` on
`papers/<id>/content.lines`, plus surrounding lines, the byline (L1-L3) and the
affiliation block (from about L4) of every document. Author overlaps were read
off the documents' own bylines, not off the records' `authors` fields, except
where a document carries no byline, which is said each time. Fourteen source
documents are involved. `verify_claims.py` was not re-run (read-only pass).

Not read: `chapters/`. Brief 2 forbids it, so nothing here is a judgement about
the chapter.

## Verdict table

| id | verdict |
|---|---|
| VAR-281 | ok |
| VAR-282 | scope too wide |
| VAR-283 | qualifier lost |
| VAR-284 | ok |
| VAR-285 | qualifier lost |
| VAR-286 | ok |
| VAR-287 | ok |
| VAR-288 | ok |
| VAR-289 | ok |
| VAR-290 | ok |
| VAR-291 | ok |
| VAR-292 | ok |
| VAR-293 | qualifier lost |
| VAR-294 | ok |
| VAR-295 | qualifier lost |
| VAR-296 | scope too wide |
| VAR-297 | ok |
| VAR-298 | ok |
| VAR-299 | ok |
| VAR-300 | ok |
| VAR-301 | ok |
| VAR-302 | qualifier lost |
| VAR-303 | ok |
| VAR-304 | ok |
| VAR-305 | ok |
| VAR-306 | ok |
| VAR-307 | ok |
| VAR-308 | ok |
| VAR-309 | qualifier lost |
| VAR-310 | ok |
| VAR-311 | ok |
| VAR-312 | qualifier lost |
| VAR-313 | ok |
| VAR-314 | ok |
| VAR-315 | ok |
| VAR-316 | ok |
| VAR-317 | ok |
| VAR-318 | ok |
| VAR-319 | ok |
| VAR-320 | ok |
| VAR-321 | qualifier lost |
| VAR-322 | ok |
| VAR-323 | scope too wide |
| VAR-324 | ok |
| VAR-325 | ok |
| VAR-326 | scope too wide |
| VAR-327 | ok |

Twelve of 47 are not `ok`. Several rows marked `ok` carry a finding in the
cross-cutting sections below — dependence, a one-sided shared line, a stale
note, or a figure that is right but not on a cited line. Those sections matter
more than most of the twelve: the five heaviest findings in this block are
numbered **D1 to D5** there, not in the detail blocks.

## Detail blocks

```
VAR-282  scope too wide
  claim says: "Guideline wording changed between the preprint and the published
    version in a way that narrows what an RNA result can do"
  source says: two abstracts differ. The preprint abstract (med_0ed2036e6c0d
    L15) extends BP7 to missense variants once protein functional impact is
    excluded; the published abstract (165536344 L1) names intronic and
    synonymous variants only. The published body is not in the corpus, so
    nothing read establishes that the recommendation itself changed, or that
    peer review is what changed it, which the record's topic asserts. The
    claim's second half is careful - it says what the published abstract names -
    but the lead-in and the topic are not. The record's note does not say the
    published body was unread; that caveat exists only in notes-ch10.md.
  lines read: med_0ed2036e6c0d L1-L16; 165536344 L1 and its whole meta.json;
    a read of PMC10357475 returns nothing and a keyword search on the title
    returns only the preprint and the abstract-only record, so "published full
    text not held" is confirmed as far as those two routes can confirm it.
```

```
VAR-283  qualifier lost
  claim says: "the subgroup recommends annotating the code itself -
    PVS1_Strength (RNA) -"
  source says: the sentence that recommends the annotation is scoped to
    canonical dinucleotide variants - its stated purpose is to tell PVS1 applied
    to those variants on assay data from PVS1 applied on prediction alone. The
    claim states the recommendation with no such restriction. The rest of the
    claim - the fallback of recording the reason in both the criterion
    explanation and the evidence summary, and the PS3/BS3 restriction - is on
    the line as stated.
  lines read: med_0ed2036e6c0d L66-L72
```

```
VAR-285  qualifier lost  (minor)
  claim says: "PVS1 and BP7 codes from experimental RNA data are to be applied
    at full weight only for assays on RNA from patient germline tissue"
  source says: the line is hedged twice - it opens with "Conservatively" and its
    verb is permissive, that such codes may be considered applicable at full
    weight only for those sources. The restriction is real; the obligation is
    not. The tissue list and the control-sample requirement match exactly.
  lines read: med_0ed2036e6c0d L73-L76
```

```
VAR-293  qualifier lost
  claim says: "Those authors also state why a calibration of RNA evidence
    against database classifications can mislead in four specific ways"
  source says: the four factors are there, and all four are as the claim states
    them. But the paragraph introduces them as things that have to be considered
    for a true clinical calibration, and it opens on assay-level calibration of
    massively parallel assays that do not report aberration type - it is not
    framed as a caveat the authors enter against their own minigene calibration.
    The record's tier string calls it "a limitation of their calibration method"
    and its note calls them "caveats on their own method"; that is this
    project's reading. It is a defensible reading, since their own calibration
    is retrospective against ClinVar and they ran an explicit circularity check
    (L49, VAR-327), but it is not what the paragraph says, and agent D's summary
    leans on the stronger version.
  lines read: PMC13753216 L159 (whole line), L48-L49, L147
```

```
VAR-295  qualifier lost
  claim says: "A multiplexed splicing reporter has been calibrated the same way"
  source says: on the cited line ParSE-seq converts control results to an odds
    of pathogenicity under the ClinGen SVI working group's OddsPath scheme (its
    reference 24) and lands PS3 and BS3 at strong. The calibration at VAR-291
    estimates a likelihood ratio per band of predicted loss-of-function
    transcript and maps it to points, and it lands PVS1 (RNA) and BP7 (RNA).
    What is scored differs - one assay-level odds against four
    aberration-level bands - and the code the evidence ends up under differs,
    which VAR-295's own note says two sentences later. Both reach "strong", so
    the two are not incommensurable; "the same way" is still a cross-record
    equation the lines do not make, and the Canson paper treats the ParSE-seq
    calibration as somebody else's method it is assessing (L147). Every number
    in the record is on the line: 47 controls, 24/25, 21/22, 21.1 and 0.042
    against cut-offs of 18.7 and 0.053, and 58 HEK293 controls giving 26.13 and
    0.032.
  lines read: PMC11437130 L33; PMC13753216 L120-L141, L147
```

```
VAR-296  scope too wide
  claim says: "The clearest observed counterpart to a modelled reclassification
    projection runs the other way."
  source says: nothing of the kind. The lines report one laboratory's series -
    202 referred variants, 63% (128/202) with a demonstrated splicing effect,
    177 previously uncertain, 54% (96/177) reclassified, 48% (85/177) upgraded,
    all exact - and make no comparison with any projection. The record's own note
    then says the two figures must not be lined up, so the record makes the
    comparison in its citable sentence and forbids it in its uncitable one. Per
    SCHEMA.md that note is this project's judgement (kind 3): the comparison
    belongs in the book's own voice or nowhere, not inside a claim that carries a
    citation. Separately, the study period in the claim is on L38, which this
    record does not cite.
  lines read: PMC12547740 L12, L23, L38
```

```
VAR-302  qualifier lost
  claim says: "Downgrades were a third of the movement in that series"
  source says: no fraction at all. Three of the nine individuals' variants went
    to class 2 and seven of the nine variants were reclassified in all, both on
    the cited lines. "A third" is true of three in nine and false of three in
    seven, and "the movement" most naturally denotes the seven reclassifications,
    so the figure is derived inside the claim with its denominator left unsaid -
    beside a claim sentence that supplies seven as the salient total. Everything
    else in the record is exact, including the 3/1/3 split and the two unchanged
    variants.
  lines read: PMC12120114 L63, L64
```

```
VAR-309  qualifier lost
  claim says: "among 36 oligonucleotide-amenable mutational events found in a
    235-patient ataxia-telangiectasia cohort"
  source says: 36 "probably/possibly" amenable events. Amenability is an
    assignment under that paper's own taxonomy with two tiers - 22 individuals
    had at least one probably amenable variant, 13 a possibly amenable one - not
    an established property of the variants. The three database figures are
    exact: 22% (8/36), 50% (18/36), 28% (10/36) against about 17% for
    non-amenable variants, as is the note's 36 events from 17 unique variants.
  lines read: PMC10371869 L50
```

```
VAR-312  qualifier lost
  claim says: "for a MIB1 variant at about 50 per cent abnormal splicing"
  source says: about 50 per cent abnormal splicing "for the allele with the
    variant". In a heterozygote an allele-level half is roughly a quarter of
    total transcript, and this block's whole argument is about which denominator
    an aberrant fraction is measured on - VAR-310's phasing, VAR-316's read
    fractions, the 20 and 80 per cent bands at VAR-291. The rest of the record is
    exact, including that the laboratory set no threshold of its own and the
    three worked cases.
  lines read: PMC12547740 L79
```

```
VAR-321  qualifier lost
  claim says: "36 per cent of the resolved variants had been discordant only
    because each laboratory used its own classification method"
  source says: the reasons for the initial difference were documented for a
    subset of 100 resolved variants, and both the 36 per cent and the 33 per
    cent for internal data sharing that this record's note carries are
    proportions of that 100 - not of the 211 resolved variants and not of the
    724 differences. The denominator is on L40, which the record does not cite;
    L46 and L47, which it does, print the percentages without it. Second, finer
    point: for the persistent differences the source says the functional-data
    (48%) and population-data (45%) categories contributed to the highest number
    of them, with several criteria counted per variant, so "came down to" reads
    as an exclusive attribution and 48 plus 45 invites a reader to think 93 per
    cent of the persistent differences are accounted for. The 48 and 45 figures
    and the same-data-in-hand statement are otherwise exactly on L46.
  lines read: PMC5600649 L40, L42, L46, L47
```

```
VAR-323  scope too wide
  claim says: "The cause of that disagreement was an assay design detail, not a
    difference of judgement"
  source says: the primer placement is one of five considerations listed on L115
    behind the downgrade - identification in seven families with nonclassical
    tumour types, low penetrance, a 3.6 per cent allele frequency in one
    population, a SpliceAI score of 0.08, and no aberrant transcript detected by
    RT-PCR in two heterozygous probands. Only the fifth is the assay. The second
    group identified the primer limitation in that RT-PCR; neither they nor the
    reporting authors say it caused the classification difference, and the other
    four considerations are judgement calls. L115 is not cited by this record, so
    the qualifier survives only in the note - the pattern this project has been
    burned by before. Second item: the claim attributes to the second group the
    point that residual wild-type transcript from the variant allele could be
    masked by the other allele. On L117 that sentence comes after the reference
    to the second group and opens with "Indeed", so it reads as the reporting
    authors' own observation. The primer-in-exon-9, primer-in-exon-8 and
    reinstate-likely-pathogenic facts are exactly on the line.
  lines read: PMC13129441 L115, L116, L117
```

```
VAR-326  scope too wide
  claim says: "Read length has begun to supply the complete transcript structure
    the recommendations say is missing"
  source says: a five-patient targeted amplicon assay on five named genes
    validated five candidate variants. The abstract says nothing about what the
    ClinGen recommendations call missing, and the record's own note then
    withdraws the framing, pointing out that a targeted assay on named genes is
    not comprehensive data and does not contradict the statement at VAR-028. As
    with VAR-296, the citable sentence asserts the relation and the uncitable one
    denies it. The five genes, four event types, multiple isoforms in two genes
    and preprint status are all exactly as the abstract has them.
  lines read: med_a4a241257e11 L1-L4 (and L22, L23, L31, L38 for the series)
```

## D1 to D5: the findings about the evidence

These are the ones to act on. Four of the five sit on records whose claims are
individually fine, which is why they are not in the table.

**D1. The inter-laboratory concordance study shares three byline authors with
the recommendations it is used against, not one.** VAR-318's note says "One
author, S. Harrison, is also an author of the splicing recommendations at
VAR-281", and the notes-ch10.md summary repeats "One further author". The two
bylines, read in the documents:

- PMC5600649 L3: Steven M. Harrison, Jill S. Dolinsky, Amy E. Knight Johnson,
  **Tina Pesaran**, Danielle R. Azzariti, Sherri Bale, Elizabeth C. Chao, Soma
  Das, **Lisa Vincent**, Heidi L. Rehm. Affiliations L4-L8 include Ambry Genetics
  (Aliso Viejo) and GeneDx (Gaithersburg).
- med_0ed2036e6c0d L2: Logan C. Walker, Miguel de la Hoya, George A.R. Wiggins,
  Amanda Lindy, **Lisa M. Vincent**, Michael T Parsons, Daffodil M Canson, Dana
  Bis-Brewer, Ashley Cass, Alexander Tchourbanov, Heather Zimmermann, Alicia B
  Byrne, **Tina Pesaran**, Rachid Karam, **Steven Harrison**, Amanda B Spurdle.
  Affiliations L3-L9 include GeneDx (Gaithersburg), Ambry Genetics (Aliso Viejo)
  and the Broad Institute.

Harrison, Pesaran and Vincent are on both bylines, and the affiliation blocks of
the two papers carry the same two companies, which is as strong as a name match
gets in this corpus (neither document maps an author to an affiliation line).
Heidi L. Rehm makes a fourth if the ClinGen SVI working-group list counts — see
the VAR-281 entry under Note defects. VAR-318 to VAR-321 and VAR-281 to VAR-290
are therefore three names, not one, from being independent voices, and the
understatement sits on one record of the four.

**D2. VAR-299/VAR-300 and VAR-308 are the same laboratory, sharing two authors,
and no record says so.** PMC12954937 L3-L4: Shoji Ichikawa, Katie Yergert,
**Brooklynn Gasser**, Meghan C. Towne, Dana Burow, "From Ambry Genetics, Aliso
Viejo, California" — a single affiliation. PMC12966700 L3-L4: Grace E. VanNoy,
Catherine Schultz, **Brooklynn Gasser**, Jessica Gage, Jessica Grzybowski,
Carolyn Horton, Melissa Holman, **Shoji Ichikawa**, Emily Kudalkar, Melissa
Samons, Heather Zimmermann, Marcy E. Richardson, "Ambry Genetics, Aliso Viejo,
CA" — also a single affiliation. Two single-institution papers from the same
institution, with Ichikawa and Gasser on both. VAR-308's note says only "One
laboratory, one study period"; nothing on either record says it is the *same*
laboratory as VAR-299's series, and notes-ch10.md presents them under separate
headings. A sentence counting them as two laboratories' experience, or using
VAR-308's eligibility funnel as an external bound on VAR-299's yield, would be
wrong. Heather Zimmermann is additionally on the VanNoy byline and on the
recommendations byline above.

**D3. Three of the block's quantitative "grey zone" figures are one dataset.**
VAR-313 (33 of 119, 28 per cent of wild-type full-length constructs giving one
clean band), VAR-324 (MGP c.94+2T>C retaining about 80 per cent residual
wild-type transcript) and VAR-325 (15.6 per cent, 7/45 and 18.4 per cent,
19/103) are all restatements, in Lin et al. 2026, of that same group's 2019
study — its reference 12 in every case (PMC13129441 L118 "in our previous study
... [12]", L58 "was shown by FLGSA[12]", L45 "In our 2019 study,[12]"). Each
record's note names reference 12 on its own, but no record says the three
figures come from one primary that none of them read. Add VAR-322 and VAR-323 and
five of my 47 records rest on one paper by one group (Lin, Wu, Tang, Masson,
Stenson, Phillips, Cooper, Férec, Liao, Zou, Chen — PMC13129441 L3, independent
of every other group in the block). notes-ch10.md distributes these five across
three arguments, which makes them read as independent support.

**D4. The calibration shares four authors with the recommendations it
calibrates — confirmed, including by affiliation.** PMC13753216 L3: Daffodil M.
Canson, George A. R. Wiggins, Eladio A. Velasco-Sampedro, John F. Pearson,
**Logan C. Walker**, **Amanda B. Spurdle** — four of its six authors (Canson,
Wiggins, Walker, Spurdle) are on the recommendations byline, and QIMR Berghofer
and the University of Otago, Christchurch appear in both affiliation blocks.
VAR-291's note states this correctly and VAR-292's refers to it; VAR-293,
VAR-294 and VAR-327 carry it by reference or not at all. Agent D's reading holds.
Note that VAR-286 is the recommendation asking for exactly this calibration, so
the chain from recommendation to "the calibration this recommendation asks for"
to calibrated evidence strength runs through one author group end to end.

**D5. The consortium series is probably not independent of the recommendations
either, and this is the one dependence I cannot check in a document.** Bouvet et
al. classified under the SpliceACORD recommendations (PMC11919142 L43, L57), and
its reference 27 (L145) is Bournazos et al. 2022 with the same DOI as doc
3715694 — so VAR-303 and VAR-304 applied the scheme whose own series is VAR-307
and VAR-310. Doc 3715694 is abstract-only; its `meta.json`, read in full, carries
title, DOI, PMID and `pub_year` but no `authors` and no `journal` key, and L1
names the group only as the Australasian Consortium for RNA Diagnostics
(SpliceACORD). The Crossref-derived `authors` field on VAR-307/VAR-310 lists, in
its second block, Canson D., Parsons M., Spurdle A. and Walker L. — four of the
recommendations' authors. That overlap is real if the field is, but it cannot be
read in the document, so it should be reported as a Crossref-derived overlap and
not as something checked. The same caveat applies to doc 165536344, which also
carries no byline.

## Shared `(doc_id, lines)` anchors

SCHEMA.md allows the overlap when the quotes do not overlap and the findings
differ, and requires the declaration on **both** records. In every pair below the
quotes are non-overlapping and the findings differ, so the pairs are legitimate;
the declarations are not.

| pair | shared line | declared |
|---|---|---|
| VAR-291 / VAR-292 | PMC13753216 L123 | neither record mentions the shared line (291 points at VAR-327, 292 at VAR-291, both for other reasons) |
| VAR-296 / VAR-298 | PMC12547740 L23 | neither |
| VAR-301 / VAR-302 | PMC12120114 L63 | VAR-302 only |
| VAR-303 / VAR-304 | PMC11919142 L43 | neither |
| VAR-307 / VAR-310 | 3715694 L1 | both — the model case |

No record in this block takes a fact from a figure caption as its sole anchor.
VAR-291 and VAR-292 cite Table 3's body rows and its "All reference set
variants, n = ..." rows (L128 to L140) but not the table's title line L124, which
is the right side of that rule. VAR-317's two percentage pairs are in body text
on L59, with the table only cross-referenced there.

## Figures that are right but not on a cited line

Each was found in the document, so none is wrong; each is unanchored by the
record that states it, which is what SCHEMA.md rule 7 is about.

- VAR-291: the reference-set sizes (83 benign or likely benign, 28 pathogenic or
  likely pathogenic) are on L139 and L49, not on any line the record cites, and
  the October 2025 ClinVar extraction date is on L46, also uncited. The 111 and
  249 totals, all four likelihood ratios with their intervals, the strength
  labels and the point weights are on cited lines.
- VAR-296: the 2015-to-2023 study period is on L38.
- VAR-303: the 36 prioritised variants are on L28, L30 and L50, not on L43 or
  L47.
- VAR-325: the ascertainment-bias reading carried in the note is on L46, not
  L45.
- VAR-314: that the decay-inhibition work was on fibroblast cultures is on L1,
  not on L22 or L23.

## Note defects

- **VAR-289's note cites the wrong record.** It says "VAR-308 records one
  laboratory's different rule for the same situation, which takes the weakest
  applicable criterion rather than a weighted overall one". VAR-308 is the
  eligibility audit and says nothing of the kind; the weakest-criterion rule is
  VAR-305 (PMC11919142 L45), which matches the description exactly.
- **VAR-303's note has a wrong denominator.** "Five of 36 unclear results is the
  ambiguity rate for this assay in this cohort": on L47 the five are variants
  *with splicing anomalies* that stayed uncertain, so they sit inside the 33 with
  an effect (L33) and inside the 31 uncertain variants (L47), not inside the 36
  prioritised, which includes three with no splicing defect.
- **VAR-327's note overstates the outlier exclusion for the panel it bears on.**
  It says the 20-per-cent-or-less cell "is a cell from which two pathogenic
  variants were removed as outliers after review". The two excluded outliers are
  BRCA2 c.9501G>A and PALB2 c.108+2T>C (L49); the second is a canonical +2
  dinucleotide variant, so it is outside the 111-variant panel that excludes
  those positions — the panel whose zero cell drives the benign-strong ratio the
  note is explaining. For the 249-variant panel, where the same cell holds one
  pathogenic variant, both exclusions bear. The claim itself is accurate; the
  note's gloss is not.
- **VAR-281's note misdescribes its own metadata.** It says the author list was
  "taken from the preprint's own L2". The field holds about 35 names, of which 17
  are not on preprint L2, with Harrison and Pesaran each appearing twice — the
  Crossref byline-plus-SVI-working-group concatenation, consistent with
  `metadata_source: crossref`. The list is not obviously wrong; the note's
  account of where it came from is, and that provenance is what D1 and D5 turn
  on.
- **VAR-307's note is stale in the same way.** It says authors and journal "are
  left as RESOLVE_FROM_DOI"; the record now carries a full consortium author list
  and "Genetics in Medicine". Journal, year 2022 and DOI check out against the
  Bouvet reference-list entry for the same work (PMC11919142 L145); the author
  list is Crossref-derived and unverifiable in the document.
- **VAR-319's note is right and underanchored.** "The 242 were a chosen subset of
  the 724, not a sample, and the authors say so" holds: PMC5600649 L31 and L38
  say each laboratory pair selected variants for reassessment, prioritising
  medically significant differences. Neither line is cited by the record. A
  missing fact, so SCHEMA.md kind 1 — promotable. (Minor, same record: the source
  resolves differences "by reassessment with current criteria and/or internal
  data sharing"; the claim's "and" reads as both in every case.)
- **VAR-299's note holds, with a correction to how it holds.** Table 2, read at
  L59 to L96, applies PS3 to almost every upgrade and BS3 to the downgrades, so
  the note's point about PS3 standing where PVS1 (RNA) was recommended is right.
  PVS1 appears in only two rows, L82 and L86, and L103 (read in full) shows both
  are nonsense variants where the RNA result was used to decide whether an
  in-frame rescue transcript could spare the nonsense codon, and so to set the
  PVS1 strength — the RNA evidence mattered there, but still did not enter under
  a code of its own. The reference-list citation of Walker et al. is at L126 as
  the note says.
- **VAR-301's note holds.** The text on L63 writes the code as PS4_PM while that
  paper's own Table 2 row for the same individual (L43) reads "PM2, PM4_PM,
  PS2_PM", so the text looks like a typographical error and the record is right
  to name the strength rather than the code.
- **VAR-306, worth one line.** The claim counts nine uncertain variants upgraded
  to likely pathogenic; L36 identifies eight uncertain variants as abnormal in
  the assay and then reports nine reclassified to likely pathogenic on those data
  together with SpliceAI predictions. The record's note flags the inconsistency
  and keeps both figures, which is the honest handling; a chapter sentence should
  not present the nine as nine abnormal uncertain variants.

## Source-internal inconsistencies, including one not yet recorded

- **Not recorded anywhere: Bouvet's reclassification count differs between its
  abstract and its body.** PMC11919142 L11 puts the number of uncertain variants
  reclassified as likely pathogenic at 24; L47, L50 and L57 all say 23 of 31 (74
  per cent). VAR-303 uses 23, the body's thrice-repeated figure, which is the
  right choice — but the discrepancy is not noted on the record, and the next
  pass that meets the abstract will think the record is wrong.
- Recorded and verified: the 37-versus-23 exon-trapping counts in Drost (L38
  against L77, VAR-297 and VAR-311); the eight-versus-nine line in ParSE-seq
  (L36, VAR-306); the PS4_PM/PM4_PM code in De Cock (VAR-301).
- One sentence of VAR-327 puts two different 28s side by side — the 28 excluded
  missense pathogenic or likely pathogenic variants and the 28 reference-set
  pathogenic variants outside the canonical dinucleotides. Both are on L48-L49
  and both are right; a writer working from the record alone could read them as
  one number.

## The one mechanical item agent D flagged is already fixed

notes-ch10.md warns that "the existing VAR-027 and VAR-028 still carry the
preprint DOI under the same bibkey", which would give one bibkey two DOIs. They
no longer do: both read `doi: 10.1016/j.ajhg.2023.06.002` with
`bibkey: walker2023application`, `preprint: true` and
`doc_id: med_0ed2036e6c0d`, the same combination VAR-282 to VAR-290 carry. One
residue: VAR-027 and VAR-028 still title the work with the preprint's wording
("evidence relevant to") while VAR-281 to VAR-290 use the published title
("evidence related to"), so eleven records under one bibkey carry two titles for
one work. A one-word difference, and no gate will see it either way.

## Agent D's section, heading by heading

My block is agent D's, so each heading of notes-ch10.md's agent D section gets a
verdict here. "Partly" always means the measurements hold and something around
them does not.

| heading | verdict |
|---|---|
| Observed reclassification runs opposite to the chapter's projection | partly — every count checks out; the denominators do not permit the comparison, and see below |
| The guideline wording changed in peer review, and it narrows a code | partly — the abstracts differ as described; "in peer review" is not established, and the mechanical consequence it warns about is already fixed |
| The calibration is not an external check | holds — four shared authors confirmed in the bylines (D4); one of its two sub-claims about VAR-293 is weaker than stated |
| The threshold question has three answers in one period | holds |
| The inter-laboratory record the chapter wanted, and the case that explains it | partly — the denominators hold; the 48 per cent and the 36 per cent need their denominators (VAR-321), the "case that explains it" claims a single cause the source does not (VAR-323), and the study is three authors short of independent (D1) |
| How rarely the assay is even eligible | partly — all three figures hold; VAR-308 and VAR-300 are the same laboratory (D2) |
| Source-internal inconsistencies recorded in notes | partly — the three named ones hold; a fourth (Bouvet 23 against 24) is unrecorded |

On the first heading: VAR-296 (54 per cent of 177, 48 per cent upgraded),
VAR-299 (30 of 38, 18 up, 11 down), VAR-303 (23 of 31 to likely pathogenic),
VAR-306 (9 to likely pathogenic of 42, 28 of 34 conflicting to likely benign)
and VAR-307 (informative data in 96 per cent of 74 families) are each exact
against their lines. Two cautions the section does not carry. VAR-306's own
series moves *towards benign* on its larger arm — 28 of 34 conflicting variants
to likely benign — so the claim that the observations run uniformly opposite to a
benign-leaning projection is not what the five records say taken together. And
VAR-307's 96 per cent is an informative-assay rate over cases, not a
reclassification rate, while its 75 per cent is over variants with no
denominator in the abstract; the two must not be read as one series.

## The four agent-A items

Out of block, done as the dispatch asked, against the documents rather than
against notes-ch10.md.

**Item 1, "the chapter's headline is a union of three methods": HOLDS, and is
sharper than the note says.** PMC9842386 L41, read in full, has all of it in one
sentence: colocalisation support for 7 of 147 genes (4.8 per cent) by coloc, 10
of 147 (6.8 per cent) by JLIM and 8 of 147 (5.4 per cent) by eCAVIAR; then,
accounting for the overlap between methods, 18 of 220 putatively causative genes
(8.2 per cent), or 18 of 147 (12.2 per cent) for those near GWAS peaks, which the
authors say is not obviously better than chance. So the 18 is the de-duplicated
union of three methods' hits — 25 hits, 18 genes — exactly as the note claims,
and VAR-101 states it correctly.

Two things the note does not say, and both change the quantity:

1. **The denominators differ.** The 4.8, 6.8 and 5.4 per cent are over 147; the
   headline 8.2 per cent is over 220. The same-denominator comparison the note is
   reaching for is 4.8/6.8/5.4 against **12.2** per cent, which the paper prints
   on the same line. Put the other way, the 220 includes 73 genes that were not
   near a GWAS peak and so were never tested for colocalisation, which makes the
   headline a union of three methods over a denominator larger than the set
   tested. "A union across methods that individually agree much less" compares
   fractions that are not on one base.
2. **VAR-001, the record that carries the headline, has no `note:` field at all**
   (nor does VAR-002). It states 18 of 220, 8.2 per cent and the authors' "not
   clearly better than chance", all correct, but carries neither the
   union-of-three-methods fact, nor the 147-of-220 tested subset, nor the 12.2
   per cent the paper gives beside it. A writer reading VAR-001 alone cannot know
   the number is a union. Four records share the L41 anchor (VAR-001, VAR-002,
   VAR-101, VAR-102) and only the last two declare it.

**Item 2, "the methodological control that is worth more than any of it": HOLDS
on the measurement, overreaches on the scope.** PMC7836161 L57 gives 1,069
independent credible sets from the GIANT height GWAS, 66.2 per cent with a
colocalisation probability below 0.01 against UK Biobank and 48.9 per cent below
0.001, and states that the low colocalisation cannot be attributed to lack of
power, UK Biobank being the larger study (337,119 against 253,288). VAR-157
reproduces all of it accurately and the positive-control reading is the authors'
own. But the same line attributes the failure largely to sensitivity to small
linkage-disequilibrium differences between the European populations making up a
meta-analysis such as GIANT, and ends by saying the limitation belongs to
currently available large-scale GWAS meta-analysis results rather than to the
colocalisation method itself. The bound is therefore on colocalisation against
large European meta-analysis summary statistics, not on colocalisation as such;
notes-ch10.md's "it bounds every colocalisation fraction in the chapter" is this
project's extrapolation, and per SCHEMA.md it has to be owned in the book's voice
rather than cited. That sentence also sits in VAR-157's note, where it is not
citable.

**Item 3, "the other direction, which the chapter has none of": the measurements
HOLD; the claim about the chapter I cannot check.** PMC5695635 L17 gives two of
38 lupus loci (5.3 per cent) at gene level, L30 gives four (10.5 per cent) at
junction and at intron level and seven (18.4 per cent) at exon level, and L32
gives nine of 38 (24 per cent) combining all five resolutions in lymphoblastoid
lines alone, with the authors' own comparison to the earlier study's roughly 25
per cent across three cell types. VAR-106 and VAR-107 match those lines. Two
notes. The "same 373 Geuvadis transcriptomes" and the method's identity as a
joint likelihood test, both in VAR-106's claim, are not on L17 or L30 and I did
not read the methods, so I mark them unread rather than wrong. And the note's
"different denominators, so not a direct rebuttal" is right and understated:
Odhams counts *loci* out of 38 lupus loci while Connally counts *genes* out of
147 or 220, and L17 shows the earlier study's comparable gene-level figure as 16
of 272 (5.9 per cent), so a 5.3-to-18.4 swing inside one study's own denominator
cannot be set against 8.2 per cent from another's. Whether the chapter has
anything in this direction is a question about `chapters/`, which brief 2 forbids
me to open; the records are sound and the absence claim is unchecked.

**Item 4, "context dependence ... with a counterweight": HOLDS.** PMC5559603
L41, read in full: coloc on 33 GWAS traits gave four loci with strong evidence of
a shared causal variant, under thresholds the line states; and separately 29
response-eQTL genes whose top variant is in high linkage disequilibrium (r² >
0.8) with a catalogued association, ten of them with no baseline eQTL. VAR-138
matches, with one small qualifier lost: the source's "absent under baseline
condition" is a threshold statement (p > 0.01 at baseline), not the record's "no
expression QTL at all in unstimulated cells". The coloc prior of 1e-6 in the
record's note is not on L41, which gives posterior thresholds instead.
PMC8248987 L45, read to the end: of 338 treatment-dependent-ASE genes in
cardiomyocytes, 170 and 178 are GTEx eGenes in left ventricle and atrial
appendage, not significantly enriched in either (odds ratios 1.02 and 0.95); and
of 167 such genes in lymphoblastoid lines, 26 are Geuvadis eGenes, a significant
depletion (odds ratio 0.55, p = 7.7e-3). VAR-145 matches exactly. VAR-146's 80.5
per cent single-treatment specificity is on L47, and the twelve treatments its
claim counts against are on L29, so both cited lines carry their part; L47 also
carries the power caveat the record's note reports. One caveat to pass on, which
VAR-145's note already states: allelic imbalance and eQTL mapping are different
measurements and the source does not flag the comparison as such, so "not
enriched" is weaker than a like-for-like catalogue overlap.

What I did not check from agent A's section: the independence paragraph beyond
item 4 — the "same statisticians" overlap, the audit's three shared authors with
its predecessor, and the two context-mapping methods sharing an author — needs
VAR-108, VAR-111, VAR-112 and VAR-118 and their bylines, which is a second block
of records. The one piece inside the records I did read is that Odhams and Chun
both analyse Geuvadis (PMC5695635 L17 and L32), which VAR-107's note states
correctly, though those two author groups do not overlap.

## Coverage

| source document | records | lines opened |
|---|---|---|
| 165536344 (published recommendations, abstract-only) | VAR-281 | L1, whole meta.json |
| med_0ed2036e6c0d (recommendations preprint) | VAR-282 to VAR-290 | L1-L16, L66-L80, L111-L113 |
| PMC13753216 (construct calibration) | VAR-291 to VAR-294, VAR-327 | L1-L6, L46-L50, L120-L141, L147, L157-L160 |
| PMC11437130 (ParSE-seq) | VAR-295, VAR-306 | L33, L36 |
| PMC12547740 (Drost, routine RNA) | VAR-296 to VAR-298, VAR-311, VAR-312 | L12, L23, L38, L77-L79 |
| PMC12954937 (Ichikawa, targeted RNA) | VAR-299, VAR-300 | L1-L8, L10, L16, L59-L99, L103, L112, L126 |
| PMC12120114 (De Cock, PBMC protocol) | VAR-301, VAR-302, VAR-317 | L43, L59, L63, L64 |
| PMC11919142 (Bouvet, monogenic diabetes) | VAR-303 to VAR-305 | L11, L28, L30, L33, L43-L47, L50, L55, L57, L145 |
| 3715694 (SpliceACORD, abstract-only) | VAR-307, VAR-310 | L1, whole meta.json |
| PMC12966700 (VanNoy, eligibility) | VAR-308 | L1-L10 |
| PMC10371869 (Kim, ASO framework) | VAR-309 | L50 |
| PMC13129441 (Lin, GT>GC) | VAR-313, VAR-322 to VAR-325 | L1-L6, L10, L45, L46, L58, L115-L118 |
| med_a4a241257e11 (Quartesan, Amp-LRS) | VAR-314 to VAR-316, VAR-326 | L1-L4, L22, L23, L31, L38 |
| PMC5600649 (Harrison, concordance) | VAR-318 to VAR-321 | L1-L8, L13, L15, L17-L19, L26, L31, L34-L36, L38, L40, L42-L47 |
| agent-A side check | VAR-001, VAR-101, VAR-102, VAR-106, VAR-107, VAR-138, VAR-145, VAR-146, VAR-157 | PMC9842386 L41; PMC5695635 L17, L30-L32; PMC5559603 L41; PMC8248987 L29, L45, L47; PMC7836161 L57 |

Tiers: every record in the block carries a descriptive tier rather than one of
the three biology strings, which is correct for a classification chapter, and in
each case the tier matches what the source did — expert-subgroup recommendation
for VAR-281 to VAR-290, retrospective calibration against ClinVar-classified
reference variants for VAR-291, VAR-292 and VAR-295, practitioners' statement of
a limitation for VAR-294, VAR-312 and VAR-316, cohort counts for the series
records. The one tier I would call misaligned is VAR-293's, for the reason in its
detail block. `preprint: true` is set on all nine Walker-preprint records and all
four Quartesan records, and on no record whose lines were a journal version;
`text_access: abstract_only` is correct on VAR-281, VAR-307 and VAR-310 and on no
other. No `source.year` in the block disagrees with a year inside its own claim
sentence — the years that appear inside claims (the 2015-to-2023 period in
VAR-296, October 2025 in VAR-291, January 2016 in VAR-318, the 2015 guidelines in
VAR-321) all denote study periods, data releases or a cited framework, not the
dates of the works cited.
