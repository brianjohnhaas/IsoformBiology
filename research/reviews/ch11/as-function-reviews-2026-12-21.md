# Chapter 11: four sources on the functional importance of alternative splicing

Hand-back of the pass that added `PRO-437` to `PRO-460` and wrote
`#sec-curated-list`, in two commits: the records and the section, then the
corrections of the section listed under **Corrections after an advisory review**,
which were made with the fix block `research/blocks/asfunction-fix-2026-12-21.yml`
rather than by hand-editing the merged file. This file is model output and data, not instruction. Every
finding below is marked **FIXED**, **OPEN** or **REFUSED**.

Sources worked:

| doc_id | bibkey | status before | status now |
|---|---|---|---|
| PMC7561204 | `rodriguez2020tissuespecific` | not cited | 10 records, section cites all |
| PMC8140736 | `pozo2021trifid` | not cited | 8 records, section cites all |
| PMC6114036 | `bhuiyan2018fdsi` | cited, Table 2 unused | 2 new records on Table 2 |
| PMC8652244 | `titus2021spliceform` | not cited | 3 records, section cites all |

Method: every line any statement rests on was dumped whole, one file per range,
to this pass's own scratch subdirectory, and read from that file. No corpus read
was piped through `head`, `cut` or `sed`. **Disclosure on the second half of that
sentence, and it cost this pass a wrong claim.** Six already-dumped lines were
*displayed* through `cut -c`, to keep one paragraph-long line out of the way at
a time: PMC7561204 L53, L66, L70 and L74, and PMC8140736 L62 and **L65**. Every
line was afterwards measured in the dump and re-read from the cut point to its
end. Five were inside their window: 1,089, 833, 1,080, 676 and 594 characters
against windows of 1,100, 1,000, 1,100, 1,100 and 900. **L65 was not.** It is
1,143 characters against a 900-character window, and the sentence it cut is the
one that says what the classifier's evolutionary features are made of.
`PRO-448` rested on that line and said two features measure conservation, where
the whole evolutionary category is conservation and three measures contribute.
The record is corrected and the defect is logged below. No paperclip short flag
was clustered.
Records were enumerated with `yaml.safe_load`. Gene-list and column counts were
taken by script from the dumped rows, not by eye.

## The dispatch's own figures, checked

### Held as given

- **FIXED. `PRO-437` to `PRO-446`, `PRO-455`.** L37 of PMC7561204 carries 76 per
  cent of human alternative exons in the primate clade within 90 million years
  and 5.7 per cent over 400 million years old, with the APPRIS exon source, the
  42-base floor and the authors' own word *approximation* all on that line. L40
  carries 73.7 per cent and the absence clause for primate-derived events. L39
  carries the over-half and the 7.8 per cent. L24 carries the nervous-tissue
  share of the 87 group-level events and frontal cortex at 17. L44 and L46 carry
  the cytoskeletal terms, the 111 of 217, and *actin filament binding* as the
  one term shared between the nervous and muscle top-ten lists. The 23 human
  gene names in Table 2 match the dispatch's list exactly, and a script count of
  the dumped rows returns 23.
- **FIXED. `PRO-447` to `PRO-453`.** L32 of PMC8140736 carries the SINE Alu
  exception in the authors' own voice. The classifier is trained on isoforms
  detected in large-scale proteomics (L30, L31).
- **FIXED. ids.** The dispatch said 365 records, highest number 436, next free
  id `PRO-437`. All three hold, measured with `yaml.safe_load`.

### Did not hold

- **REFUSED. "over 95% of events tissue-specific in both proteomics and RNA-seq
  evolved before the ancestors of lobe-finned fish."** The figure itself holds,
  at L8. What does not hold is that it can be recorded: it is in the abstract
  only, and this pass declined to write a claim on it rather than anchoring a
  figure whose body statement it could not find.
  That figure is at **L8 only**, which is the abstract. A within-document grep
  for `95%|95 per` across PMC7561204 returns L8 and nothing else, and the
  closest body statement, L53, gives a different quantity: two thirds, 66 of the
  protein-level enrichments, also enriched in the same tissue group at the
  transcript level. **No record was written for the 95 per cent.** The dispatch
  cited L8 and L18 for it; L18 carries the 73.7 per cent in words ("almost three
  quarters ... back to jawed vertebrates") and not the 95.
- **FIXED in the record, figure corrected. "the mouse side at L52 to L60."** The
  mouse rows of Table 2 run **L52 to L61** and hold 20 genes. Calca and Mecp2 are
  present as stated. `PRO-455`'s note carries the corrected range.
- **FIXED in the record, figure refined. "Table 2 ... at L38 through L51."**
  L38 is the table's own title, which `SCHEMA.md` bars as an anchor. L39 is the
  header row and L40 to L51 are the data rows. `PRO-455` and `PRO-456` cite
  `L36,L39-L51` and `L39-L51`, the heading plus header plus rows, and name L38
  as the caption they do not rest on.
- **FIXED, with the scope corrected. "all five are in `research/06-cancer.yml`."**
  The five gene identities hold: AR, BIRC5, CD44, MST1R and PRMT5 are the only
  ones of the 23 with a claim or topic hit. All five do have records in
  `06-cancer.yml`, but two of them also have records elsewhere, so "all five are
  in 06-cancer" is true of the file and false as an exclusive location. AR also
  appears in `10-variants-qtl.yml` (`VAR-435`, `VAR-455`) and
  `12-proteoforms-drugs.yml` (`DRG-085` to `DRG-088`); CD44 also in
  `11-transcript-to-protein.yml` (`PRO-277`) and `12-proteoforms-drugs.yml`
  (`DRG-111`, `DRG-112`). An advisory review then caught that the prose written
  from this finding was itself wrong on CD44, which has no record in
  `10-variants-qtl.yml`; see the corrections section.
- **FIXED. "Add the four sources to `references.bib` in the existing style."**
  `references.bib` is generated by `scripts/build_bib.py` and says so on its
  first line; `build_bib --check` is a gate. The merge rebuilt it and added all
  three new entries with the `% cited in: 11-transcript-to-protein` convention.
  Nothing was hand-edited, and a hand-edit would have failed the gate.
- **FIXED. Placement "likely near `#sec-protein-gap` or `#sec-how-much-protein`."**
  Neither fits. `#sec-how-much-protein` is PKM's share of its gene's protein and
  `#sec-protein-gap` is the chapter's closing summary. The curation's 4 per
  cent, its 23 and 20 gene counts and the double-depletion standard already live
  in `#sec-functional-evidence`. The new section sits directly after that one,
  before `#sec-domain-loss`, and cross-references it rather than restating it.

## Findings of this pass

- **REFUSED. FYN as a worked example.** The FYN result of PMC7561204, including
  the reason FYN does not count twice toward the PGE99 set, is in the legend of
  figure 4 at L41. `SCHEMA.md` forbids a caption as a sole anchor. The body at
  L17 mentions FYN only as something the original Kim et al study highlighted,
  and L52 defines PGE99 without naming FYN. Filed as a **lead** with all three
  line numbers. No claim, no prose.
- **REFUSED. The GTEx 84 per cent.** L14 of PMC7561204 relays it as the GTEx
  consortium's result behind that paper's reference 11. `CONTRIBUTING.md`
  forbids citing a paper for someone else's finding. Filed as a **lead** naming
  the relay and the missing primary. The book holds this figure nowhere, which
  a grep of `chapters/*.qmd` and `research/*.yml` confirms.
- **REFUSED as a claim, OPEN as a lead. The 95/160 against 95/161 discrepancy.**
  Confirmed and it is real: the legend of figure 2 at L30 gives 95 tissue or
  group-specific events and 160 non-tissue-specific, and the legend of figure 3
  at L38 gives 95 and 161. **Both lines are figure legends**, so nothing in this
  book may rest on either, and the body states no complement at all: L21 gives
  255 events in the set and L23 gives 95 with tissue or group-specific evidence.
  Noting that 95 and 160 sum to 255 while 95 and 161 sum to 256 is this book's
  arithmetic and stays out of the prose. The lead records both lines so no later
  pass takes either complement as the paper's figure.
- **FIXED. The abstract of PMC8140736 is stronger than its own body.** L12 says
  flatly that exons coding for functionally important isoforms are under
  purifying selection while low-scoring exons largely evolve neutrally. The body
  hedges on both sides: L124 says "at least a considerable fraction" of
  alternative transcripts above 0.6 are under selective pressure, and L125 says
  "most" of the lower-scoring exons are not. `PRO-450` and `PRO-451` are written
  from the body, each carrying its hedge, and `PRO-451`'s note records the
  abstract's flatter version so no later pass writes from it.
- **FIXED. TRIFID's conservation circularity, as a claim rather than a note.**
  Cross-species conservation is among the classifier's inputs: L62 names
  PhyloCSF and Alt-CORSAIR as conservation features and L65 gives 45 features in
  five categories, one of them evolution. The abstract then offers measurable
  cross-species conservation as evidence that the classifier works. `PRO-448`
  states the input facts so the chapter can draw the inference in its own voice;
  the note marks the inference as kind 3 and forbids putting it behind a
  citation. The prose says "Calling that circular is this book's own step", and
  adds that the variation test rests on data the features do not include.
- **FIXED. `PRO-454`, the byline record.** PMC8140736 prints its own eight-name
  byline at L3 and, in its own reference list, the five-name entry for
  PMC7561204 at L170, the six-name 2015 dominant-isoform survey at L163 and the
  three-name 2017 review at L167. One document therefore establishes the whole
  relation, which is the `PRO-390` shape. The last two are the sources
  `#sec-sceptical-pole` already weighs, so the two new sources join a line of
  work this chapter had already decided to weigh once. The prose says so and
  draws the narrow consequence only.
- **REFUSED. "the celebrated examples are mostly absent from the curated list."**
  Not written. The sentence needs a defined, checkable set of celebrated genes,
  and no such set exists in this repository. What was written instead is the
  forward direction, which is checkable both ways: five of the 23 appear in a
  claim record of this book, and RPS24, CLTC and PKM, the three genes this
  chapter works through at length, are not among the 23. The prose also states
  what absence from the list does not mean.
- **OPEN. Three more of the 23 appear only where nothing may cite them.** BDNF,
  DPF3 and PML have hits in notes or stored quotes and none in a claim or topic.
  BDNF's two hits are as a stimulus applied to neurons, not as an isoform case.
  KLF6 appears only in a lead in `06-cancer.yml`, which records that a KLF6
  splice-variant paper is in the corpus and was never anchored. None of this
  reached the prose, since a note and a lead are not citable.
- **FIXED. `PRO-456` will be flagged by `check_claim_digits.py`, as designed.**
  Its 13 and 10 are this book's count over Table 2's mappability column and sit
  on no line. The run after the merge reports exactly one new flag, `PRO-456`,
  which is the expected one; the other five flags are pre-existing. The claim
  says where the figures come from, which is the remedy that script prescribes.
- **OPEN. The mappability column and the paper's own 25 of 43 cannot be
  reconciled.** Counting the dumped rows by script gives 13 human and 11 mouse
  genes marked yes, 24 in all, while `PRO-156` records the paper's figure of 25
  of 43 cases linked. The paper does not say whether a case is a gene or an
  isoform, so the two are not the same quantity. `PRO-456`'s note marks this
  kind 3 and forbids the comparison; no chapter sentence makes it.
- **FIXED. A quote marker copied out of terminal output was wrong.** The marker
  for `PRO-447` was written as "to seed both the positive and the negative sets";
  the document reads "to seed both the positive and negative sets". The block
  generator slices every quote out of the dumped line and refused to build,
  which is how it was caught. Disclosed here because it is the retyping hazard
  `SCHEMA.md` warns about, arriving through a copy rather than through memory.
- **FIXED. The fly and mouse cases of PMC8652244 were kept out of chapter 11.**
  Kif2a (L234, mouse), CRMP (L235), TrpA1 (L236), lola (L237) and
  found-in-neurons (L238) are filed as a lead naming each line, for a chapter 2
  pass. The Drosophila Fmr1 case at L239 **is** in a claim, `PRO-459`, because
  it is a case that resolved into a difference of amount rather than of
  function, which is an argument about standards of evidence and belongs here.
  The species is named in the claim and in the prose.
- **FIXED. The relayed figure.** L235 of PMC8652244 gives "nearly 40%" of 255
  events where the primary's body gives 95 of 255, or 37.3 per cent. `PRO-458`
  records the relay and its note sends the figure itself to the primary. The
  prose prints both and attributes each.

## Checks run

| check | result |
|---|---|
| `verify_claims.py` on the block | 23 claims, 0 problems |
| `check_claim_source_echo.py --n 6` | 3 spans, all in `PRO-439` (four tissue names), disclosed in its note |
| `check_claim_echo.py` at 8 and at 7 | 0 |
| `merge_blocks.py --dry-run` | 23 added, 0 replaced, 0 problems; one new shared anchor, `PRO-455` with `PRO-456`, declared on both |
| `check_claim_digits.py` after merge | 6 flags, one of them new and expected (`PRO-456`) |
| prose shingled at 6, 7 and 8 words against every dumped source line | one 6-gram, "43 events from 37 genes and", numerals and the nouns they count |
| `check_prose_echo.py` | four runs over 30 words rewritten; the gene list, at 25, cannot be said another way |
| `uncited_records.py` | chapter 11 clean, all 388 records' sources cited |
| `resolve_metadata.py --check` | 82 of 82 DOIs resolved, 0 blank author fields, 0 first-author mismatches. The four it cannot resolve are `PRO-298` to `PRO-301`, which carry no DOI, and the one placeholder is `PRO-375`; all five are pre-existing and none is a source of this pass |
| `gates.sh` | all 13 pass, before and after the corrections |
| gene cross-check, re-run case-insensitively with `p63` as a substring | the same five of 23 |

## Which sentence uses which record

`uncited_records.py` matches bibkeys, so it cannot see a new record no sentence
uses. The mapping below was written by hand, record by record, against the
committed section.

| record | what the section does with it |
|---|---|
| `PRO-437` | the peptide floor and the 255 events from 217 genes |
| `PRO-438` | 95 of 255 at 37.3 per cent, and the 51, 87 and 43 split |
| `PRO-439` | the nervous-tissue share of the 87, the four tissues, frontal cortex at 17 |
| `PRO-440` | 76 per cent primate-clade, 5.7 per cent ancient, APPRIS, 42 bases, approximation |
| `PRO-441` | over half of ASE255 ancient, 7.8 per cent primate-derived |
| `PRO-442` | 73.7 per cent, and the absence clause with its scope |
| `PRO-443` | the authors' non-extrapolation, and their species inference marked as theirs |
| `PRO-444` | the ten cytoskeletal terms, 111 of 217, the enrichment |
| `PRO-445` | the nervous-against-muscle term contrast and the one shared term |
| `PRO-446` | the three-peptide floor and the six genes set aside |
| `PRO-447` | why the training sets are peptide-seeded |
| `PRO-448` | the evolutionary features being conservation scores |
| `PRO-449` | the bins, the ratio, the 2,504 people, the expectation |
| `PRO-450` | the two highest bands and the authors' hedge |
| `PRO-451` | below 0.6, and the almost 85 per cent |
| `PRO-452` | 15.6 per cent of GENCODE's alternative isoforms |
| `PRO-453` | the SINE Alu exception |
| `PRO-454` | the four author lists and the one line of work |
| `PRO-455` | the 23 names and the twelve rows |
| `PRO-456` | the mappability column, 13 against 10 |
| `PRO-457` | the review's relative paucity and its explanation |
| `PRO-458` | the relayed nearly 40 per cent beside the primary's 37.3 |
| `PRO-459` | the Fmr1 case and the review's reading of it |
| `PRO-460` | what the authors report of their high-scoring isoforms |

All 24 are used.

## Corrections after an advisory review

A stronger reviewer read the committed section and the transcript behind it. Nine
of its findings held on checking and are fixed below; the checks are named so a
later pass need not repeat them.

- **FIXED, and it was false. CD44 does not appear in the variants file.** The
  section said AR and CD44 both carry records "on variants and on drugs". The
  cross-check output puts CD44's claim records in `06-cancer.yml` (five),
  `11-transcript-to-protein.yml` (`PRO-277`) and `12-proteoforms-drugs.yml`
  (`DRG-111`, `DRG-112`), and nothing in `10-variants-qtl.yml`. Only AR has
  variants records (`VAR-435`, `VAR-455`). The prose now names each gene's files
  separately.
- **FIXED. The five-of-23 count was measured case-sensitively.** The dispatch had
  warned that a gene-symbol regex misses lowercase spellings, and the first run
  matched case-sensitively on every symbol, so mouse-style spellings such as
  Bdnf, Klf6 and Trp63 could not have been seen. Re-run case-insensitively on all
  but AR, which is matched case-sensitively because a case-insensitive `\bAR\b`
  matches an author's initials, and with `p63` as a substring behind a
  non-letter so that ΔNp63 and TAp63 are reachable, **the answer is the same five:
  AR, BIRC5, CD44, MST1R, PRMT5.** The records of the list itself, `PRO-455` and
  `PRO-456`, are excluded from the count, since after this pass they name all 23.
  Two apparent extra hits were read and are false positives: the `CFLAR` synonym
  FLIP matches the English verb in `PRO-383`'s note, and an `AR` hit in
  `FND-351` is the author initials of Kornblihtt AR.
- **FIXED. `PRO-455` said each gene has "a row of its own".** Its own note says
  two genes stand in a column pair on each row, so the claim contradicted the
  note. Both claim and prose now say twelve rows with two genes to a row.
- **FIXED. The 95 was a note-only denominator behind a citation.** The section
  said "Among the 95 with protein-level tissue specificity the ancient share
  rises to 73.7 per cent". L40 states the 73.7 per cent with no denominator at
  all, and the 95 lives in `PRO-442`'s note. The reviewer also showed the
  denominator is not even determined: 73.7 per cent is 14/19, which both 70 of 95
  and 56 of 76 reduce to, and 76 is the number of distinct events behind the
  PGE99 set at L52. `PRO-442`'s note now carries that caution and forbids
  attaching any denominator; the prose says only "the events that showed tissue
  specificity at the protein level".
- **FIXED. The abstract's validation sentence had no claim.** The section said
  the paper's abstract offers cross-species conservation as evidence that the
  score finds functional isoforms, which only `PRO-448`'s note carried. `PRO-460`
  now records what L12 actually says, which is a property those isoforms had
  rather than an argument those authors make, and the prose follows the record.
- **FIXED, and it exposed the truncated read. `PRO-448` undercounted the
  conservation features and licensed an absence.** Re-reading L65 whole gives
  "the evolutionary features were made up of sequence conservation scores from
  Alt-CORSAIR, APPRIS and PhyloCSF", so the evolutionary category is conservation
  entire and three measures contribute once CORSAIR is counted from L53. The
  record is replaced, cites L53, L62 and L65, and quotes that tail. The note's
  licence for a sentence saying the variation test rests on data "not among those
  features" is withdrawn: L50, L53 and L66 each send the full feature list to the
  Supplementary Material, which cannot be anchored, so that absence was
  unwritable. The sentence is gone from the chapter.
- **FIXED. A discrepancy this pass had printed without noticing.** One paragraph
  carried "more than half of the 87" group-level events in nervous tissues from
  L24 and "43 events from 37 genes" for the nervous subset from L45, and 43 of 87
  is 49.4 per cent. The two lines describe the subset differently and nothing
  read reconciles them. `PRO-439`'s note now records the tension as this
  project's arithmetic with a rule against printing both, `PRO-445`'s note is
  corrected where it named the 95 rather than the 87 as the parent set, and the
  prose keeps the share and drops the counts.
- **FIXED. "The age contrast is the part that bears on function."** `PRO-441`'s
  note forbids turning that contrast into a statement about which exons matter,
  and this sentence did exactly that while contradicting the section's own
  closing sentence. It now reads "The ages of the two sets are the sharper
  contrast."
- **FIXED. "On that reading" named no reading.** The byline paragraph drew a
  conclusion from author names without saying that treating shared names as one
  person is this book's step, which `#sec-sceptical-pole` does say. The prose now
  says it in the same terms.
- **FIXED. The comparison set was hand-picked.** The section had named RPS24,
  CLTC and PKM as the genes it works through, which is a set chosen by the writer
  and which silently omitted CD44, a gene that **is** on the list and that this
  chapter discusses at `#sec-tail-scaffold`. The set is now mechanical, the genes
  this chapter puts in a heading of its own, which a grep of the headings gives as
  TP53, RPS24, KRAS and CLTC. None is among the 23. The prose now also names CD44
  as the one gene of the 23 the chapter takes up, and warns that the list's TP63
  is not the TP53 of `#sec-tail-reporter`.
- **Disclosed, not fixed. One new six-word run.** The rewrite of the 73.7 per
  cent sentence shares "tissue specificity at the protein level" with L15 of
  PMC7561204, a line no record cites. It is this paper's standing phrase for the
  quantity and the records use it too. Nothing at seven or eight words.

The fix block was verified (`2 claims, 0 problems`, four note patches skipped by
design), run through `check_claim_source_echo.py --n 6` with no span shared, and
merged with `merge_blocks.py`, which reported `1 added, 5 replaced, 389 claims
total, 0 problem(s)`. All 13 gates pass after the corrections.

## What this section has not had

A human reader. The same hand made the records and the prose, which is the
arrangement `AGENT-BRIEFS.md` warns about, and the compensating controls were
the shingle checks above plus one advisory review, which found ten defects in a
section whose thirteen gates were already green. That ratio is the finding worth
keeping: every one of the ten was invisible to every gate, and seven of them
were sentences asserting something about the evidence rather than about the
biology, which is what every review of this book has said. The paragraph still
most worth a second reader is the one on the predicted score, where the step
from conservation being an input to the validation being partly circular is this
book's own and is marked as such in the prose.
