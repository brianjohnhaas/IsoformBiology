# Chapter 8 close read, 2026-12-12

Reader: one agent, editing only `chapters/08-singlecell-spatial.qmd`. Nothing
committed. Method: the chapter read end to end against every `claim` in
`research/08-singlecell-spatial.yml` (282 records), with full `note` text read
for every sentence about independence, counts, absences or provenance. Audit
quotes were not read and are not reproduced here; what is quoted below is
`claim` text only.

Baseline before any edit: 734 sentences, mean 18.6.

## 1. Changes made, with the record behind each

Thirty-four numbered changes below, made with 47 separate string replacements
(several rows took two or three, and two were splits forced by the style gate).
Line numbers shift, so each is located by its section and its
words. `git diff --word-diff chapters/08-singlecell-spatial.qmd` shows them
without the rewrap noise. After the last edit: 736 sentences, mean 18.5,
`check_style.py` ok for this chapter; `check_overlap.py`, `check_citations.py`
and `check_xrefs.py` report nothing against this chapter (the overlap gate
fails on chapter 4 and the citation gate on chapter 9, neither mine).

### 1a. Sentences that said more than their record

| # | Section | What the chapter said | What it says now | Record |
|---|---|---|---|---|
| 1 | `sec-apa-methods` | the ten-caller benchmark "built its reference sets with the same tool" (movAPA), and every figure "rests on one piece of its own machinery" | every method's calls passed through one tool; reference site sets came from outside resources; calls annotated and harmonised with movAPA | SCS-331 claim: "reference site sets were taken from outside resources ... but every method's calls were then annotated and harmonised with one tool, movAPA". The movAPA-built reference sets are in SCS-331's note only. The BMILAB relation that follows is unchanged (SCS-327, SCS-328, SCS-332). |
| 2 | `sec-spatial`, glioma | "neither shares an author with that framework's own byline"; "Its methods say 13 long-read samples were obtained where its results analyse 11, and the source does not say which two went" | neither cohort was produced by the group that analysed it; long-read quantifications obtained from the authors of an earlier study; short-read arm is 13 IDH wild-type glioblastoma Visium samples from a public archive | SCS-354 claim: "Neither glioma cohort behind those counts was produced by the group that analysed it ...". Both removed statements are SCS-354 note text. |
| 3 | `sec-spatial-resolution` | a preprint benchmark of 11 deconvolution methods "tested none on isoforms", behind the citation | the benchmark's scope is cited; "Nothing read from it is a test on isoform input either" is said in the book's voice, and the sentence before it is reworded to match ("Nothing read for this chapter applies a deconvolution method to isoform measurements rather than gene ones") | SCS-358 claim gives the 11 methods, eight spatial, 66 synthetic and two application datasets and nothing about isoform input; the absence is in its note. |
| 4 | `sec-spatial-resolution` | olfactory bulb spots "deconvoluted with SPOTlight" | "with a reference-based tool" | SCS-360 claim: "a reference-based gene-level tool". The tool's name is in no claim. |
| 5 | `sec-spatial-resolution` | "Each of the cell-type attributions above passes through a model fitted to measurements made per gene" | the per-gene fit is asserted for the heart experiment only | SCS-230 claim ("over highly variable genes"). SCS-226 and SCS-227 say only "against a single-cell reference"; that the reference is gene-level is in SCS-345's note. |
| 6 | `sec-sc-apa` | "In one method's analysis of 10x Visium data ... The unit there is a spot carrying a transferred label, not a cell." | "In the section of one paper that applies its method to 10x Visium data ..."; the spot statement is now made about that paper's spatial events | SCS-216 claim: "in the section applying one method to 10x Visium data"; its note says the lines do not settle whether the figures are Visium or single-cell. SCS-197 claim: "the spatial differential polyadenylation events were then called on a peak-by-spot matrix carrying those transferred labels". |
| 7 | `sec-sc-structure` | "Only one of the four repeats in a second dataset." | "One of the four reports its result again in an independent cohort." | SCS-176 claim: "applying the method to an independent seven-patient dataset again gave two states". No claim supports "only", and SCS-001's note records a second-individual blind test for the monocyte split. This was R1's finding 2 of 2026-12-04, still live. |
| 8 | `sec-sc-trajectory` | "The clearest case of a switch measured beside a flat gene total is a bulk measurement rather than a single-cell one." | deleted | No record and no citation; its only basis is a lead. R1's finding 1 of 2026-12-04, still live. |
| 9 | `sec-imaging` | "Neither ... has yet been through peer review" | "were both read as preprints" | SCS-231 to SCS-237 carry `preprint: true`; SCS-020's note says the DOI for `cohen2025whole` carries a journal version, so "not peer reviewed" was false for one of the two. |
| 10 | `sec-sc-limits` | "Agreement is low on the single-cell and spatial data this chapter is built from" | "on that benchmark's single-cell and spatial data as well" | FND-259 claim: "median indices often below 0.1 in single-cell and spatial data" are that benchmark's own datasets. |
| 11 | `sec-brain-atlas` | "A later study from the same group" | "A later study" | No claim holds the 2024 byline. SCS-311 holds the 2021 one; the relation is in SCS-018's note. |
| 12 | `sec-spatial` | "Where two datasets of different depth are compared, sequencing effort explains much of the disagreement." (a general rule) | "In one group's comparison of its own datasets, read depth tracks most of the calls that failed to repeat." | SCS-240 claim: four overlapping datasets from one group; "413, or 87.3 per cent, were significant in whichever dataset had the deeper read coverage". |
| 13 | `sec-spatial-resolution` | the long-read mixing results "rest on that group's embryonic brain cells and its olfactory bulb slice" | "rest in part on" | SCS-315 claim: "one of the Longcell paper's three heterogeneity estimates"; SCS-133 names the third, a colorectal dataset. |
| 14 | `sec-exclusive-choice` | "That last property is also the cell-type reading of the same exons, which @sec-bimodality records." | "bears on the cell-type reading of surviving bimodality, which @sec-bimodality records" | SCS-264 claim is another paper's reading of the bimodality that survives its filter; that the exons are the same ones is in SCS-264's and SCS-289's notes only. |
| 15 | `sec-ptprc` | "In a 10x 5' dataset of CD8 T cells, an isoform caller ..." | "In a published 10x 5' dataset ..., one group's own isoform caller ..." | SCS-003 claim: "In a published 10x 5-prime dataset ... the authors' isoform caller". |
| 16 | `sec-sc-structure` | "The same method on embryonic liver cells" | "mouse embryonic liver cells" | SCS-170 / SCS-171: "486 Smart-seq2 mouse embryonic liver cells". |
| 17 | `sec-sc-methods` | "In kidney nuclei" | "In human kidney nuclei" | SCS-161: "single-nucleus data from five healthy human donors". |
| 18 | `sec-sc-chain` | the best per-isoform yield was printed a paragraph before the pool it came from was described | the pool (one 10x 3-prime v3.1 preparation from human blood mononuclear cells) is named in the sentence that introduces it; the deduplication range gains "depending on the platform" | SCS-106, SCS-107. |
| 19 | `sec-sc-assignment` | "across five of the datasets" (none introduced in that section) | "across five of its human brain datasets" | SCS-138 / SCS-139: "14 human brain single-cell and single-nucleus datasets", "across five of the datasets". |
| 20 | `sec-sc-assignment` | "Bambu recovered 6 of the 18 switches present" alone | adds "three other pipelines found five, three and none" | SCS-127 claim. Without it one tool's score read as the method class's. |
| 21 | `sec-apa-methods` | "a separate group scoring six callers against a long-read ground truth" | adds "in a preprint" at this use | SCS-334 is `preprint: true`. |

### 1b. Wrong or dangling referents, and things simply wrong

| # | Section | Change | Record |
|---|---|---|---|
| 22 | `sec-bimodality` | "All of these figures come from the one poly(A) study" followed the Waks imaging figures, which are not from it. Now "The figures that follow come from the poly(A) study alone". | SCS-274, SCS-276, SCS-277 (all `velten2015single`); SCS-271 is `waks2011celltocell`. |
| 23 | `sec-apa-methods` | "The same benchmark's own guidance" followed a sentence about a different paper, and "that tool" followed a sentence naming two tools. Now "The ten-caller benchmark's own guidance", and SCAPE is named. | SCS-333; SCS-334 claim names SCAPE ("on spatial sections it found SCAPE identified the most sites at the cost of precision"). |
| 24 | `sec-spatial-resolution` | "Two newer platforms these authors name" had its antecedent four citations back. Now the platforms are stated and "The developers of that single-cell-resolution method, who name the two, warn". | SCS-223. |
| 25 | `sec-isoform-only` | "the two sets differ" read as the two gene sets; what differs is the thresholds. | SCS-005 claim gives the two cut-offs. |
| 26 | `sec-isoform-only` | "also a preprint" after a source that is not one; now "reported as a preprint". | SCS-167 `preprint: true`; SCS-016 is not. |
| 27 | `sec-sc-assignment` | "0.992 to 0.996 on one dataset and 0.977 to 0.989 on the other" when only the 271 embryonic stem cells had been introduced; the higher band belongs to the other simulation. Now each band is named. | SCS-123 claim: "between 0.992 and 0.996 in the B-lymphocyte simulation and between 0.977 and 0.989 in the embryonic stem cell simulation". |
| 28 | `sec-sc-chain` | "an isoform-attribution table computed inside each UMI cluster" | SCS-351 claim: the table is summed "over every cluster in every cell". Now "summed over UMI clusters". |
| 29 | `sec-apa-methods` | "(see @sec-sc-apa)" hung on Pace and Cell Ranger, neither of which that section mentions; removed. The next sentence already ties the 868 shifts to `@sec-sc-apa`. | SCS-199, SCS-336. |
| 30 | `sec-sc-apa` | "the authors report" and "its classifier" with no antecedent; typo "3'-UTR- only"; trailing space. | SCS-025, SCS-215. |

| 31 | `sec-sc-chain` | "nothing in the source separates the reassignment from the collapse" was a statement about the paper that only the notes on SCS-117 and SCS-351 make. Now "nothing read for this chapter separates ...", which is the book describing its own records. | SCS-117 and SCS-351 claims describe the step and give the 67 and 92 per cent; neither separates the two parts. |
| 32 | `sec-localisation` | "read with a probe that reports where a class of transcript sits rather than one isoform" removed. | SCS-342 claim gives the two developmental windows and says "the stardust transcripts"; the probe design is in SCS-342's note only. The caveat was protective, so its record is owed (item 12 below). |
| 33 | `sec-apa-methods` | "its false-positive rate" could be read as the benchmark's; now "that tool's". | SCS-333. |

### 1c. Readability (no factual content changed)

34. Counted as one change: paragraph breaks and one subheading.
   - `sec-brain-atlas`: new `### Carrying a cell-type programme across
     species` above the cross-species material, which is three quarters of a
     section headed "Brain cell types" and includes spermatogenesis and sorted
     immune cells.
   - `sec-sc-apa`: the Fly Cell Atlas sentences sat between the mouse and the
     human activation results that the paragraph's first sentence promises as a
     pair. They are now their own paragraph after the human result. The
     per-cluster qualifier stays directly after the 868 it scopes.
   - `sec-apa-methods`: the paragraph beginning "Put one input through several
     of these tools" ran site overlap, site totals, the MAAPER/Infernape event
     counts and the SCUREL/scAPA comparison together; split into three.
   - `sec-bimodality`: break before "Cell type matters as well".
   - `sec-spatial`: the paragraph beginning "Outside mouse brain" held heart,
     a byline relation, maize and glioma; split into three.
   - `sec-spatial-resolution`: break before "Each of the cell-type
     attributions above".

## 2. Found and deliberately not changed

- **`hagemannjensen2020smartseq3` is one bibkey over two versions.** SCS-108,
  SCS-151, SCS-152 and SCS-153 are `preprint: true`; SCS-298 is the journal
  abstract and is not. The chapter calls the work a preprint in four places.
  Every figure it prints comes from the four preprint records and SCS-298 is
  uncited, so I left the adjective, but the AGENT-BRIEFS ruling ("the prose
  assigns no publication adjective to that work") read strictly says remove it.
  An orchestrator decision.
- **Abstract-only sources are not marked as such in prose** for
  `pcdha2005monoalleliccombinatorial`, `dscam2013probabilisticsplicing`,
  `nascentrna2021stochasticsplicesite`, `scapatrap2021singlecell` and
  `movapa2021dynamics`. The two others say "abstract". I found no detail in
  those sentences that the claims do not carry, so nothing is overstated; I did
  not add the label because no rule requires it and headroom is thin.
- **`sec-sc-methods` heading**, "Immune subsets at isoform resolution", sits
  over monocytes, kidney tubule cells and a classifier result. I did not rename
  an `##` heading other chapters link to.
- **`sec-sc-apa`**: "RNA-seq of naive primary human CD4 T cells" cannot say
  "bulk"; the word is in SCS-210's note only. Owed below.
- **"The two bylines are different groups"** (`sec-sc-apa`, Infernape against
  MAAPER) rests on SCS-324 and SCS-325, which give no shared name and different
  universities. I read that as licensed.
- **"Every method's calls ... passed through one tool"** is as far as SCS-331's
  claim goes. The stronger sentence it replaced (every figure rests on it) is
  probably true and is what SCS-331's note says; it needs the owed record.
- The callout at the head of the chapter ("First draft ... five readers") is
  out of date and I left it.
- **The 53 per cent of `sec-sc-assignment` against SCS-298.** R5's finding 5
  (2026-12-04) noted that the published abstract of the same work (SCS-298)
  puts isoform assignment at 30 to 50 per cent where the chapter prints 53 from
  the preprint body. Still true of the current text. The chapter does label the
  figure as a preprint's; it does not say the two versions differ.
- **Earlier reviews.** I did not read A, B, C, R1 to R5, CUTS or PROMOTIONS end
  to end. I read R1's ranked findings and CUTS part E, and grepped all ten
  files for a phrase from each change and each owed record. R1's findings 1 and
  2 were still live and are fixed above (rows 7 and 8). Section 3 marks each
  owed record as already raised or new on the strength of those greps only.
- **Inbound cross-references checked by reading, not only by the gate.**
  `05-long-reads.qmd` (to `sec-isoform-only`, `sec-brain-atlas`,
  `sec-sc-methods`), `11-transcript-to-protein.qmd` (to `sec-sc-structure`,
  the k-means accuracies) and `13-accounting.qmd` (four rows, and
  "`@sec-sc-structure` gives them all, together with the reason counting them
  does not settle the question"). Every promised result is still in the
  section it is promised in; none of the removed sentences was a target.

## 3. Records owed

Each is a fact the chapter wanted and that lives only in a note. Kind refers to
SCHEMA.md's three kinds.

1. **movAPA builds the benchmark's reference sets and defines proximal and
   distal sites** (SCS-331 note, L31 and L54 of `bi2026benchmarking`). Kind 1.
   This is what would let the chapter say every figure from that benchmark
   passes through the tool.
2. **Glioma long-read cohort: 13 samples obtained, 11 analysed** (SCS-354 note).
   Kind 1.
3. **Neither glioma cohort's byline overlaps the analysing paper's** (SCS-354
   note, references 59 and 60). Kind 1.
4. **The deconvolution benchmark predicts cell-type proportions throughout and
   evaluates nothing on transcript-level input** (SCS-358 note). Kind 1 if a
   line states the predicted quantity; otherwise it stays the book's own
   statement, as now written.
5. **The 2024 mouse brain atlas shares Joglekar and Tilgner with the 2021 one**
   (SCS-018 note). Kind 1; SCS-311 has the 2021 byline, the 2024 byline is
   unrecorded.
6. **Olivieri's second individual as a blind test of the monocyte split**
   (SCS-001 note). Kind 1. Until it exists the chapter cannot say how many of
   its four positive cases repeat, in either direction.
7. **The reference used for robust cell type decomposition in
   `michielsen2026spatial` is gene-level** (SCS-345 note names SCS-226). Kind 1.
   Would restore the sentence that every attribution in the section passes
   through a per-gene model.
8. **The deconvolution tool on the olfactory bulb slice is SPOTlight**
   (SCS-360 claim says only "a reference-based gene-level tool"). Kind 1.
9. **"Bulk" for the human CD4 T cell time course** (SCS-210 note says the word
   is absent from the document). Probably unpromotable as stated; the claim
   would have to say "RNA-seq of sorted populations rather than of single
   cells", which its note says the lines support.
10. **Which measurement SCS-216's per-cluster figures come from**, Visium spots
    or the single-cell atlas (SCS-216 note flags it unresolved). Kind 1 if the
    paper settles it anywhere.
11. **A flat-gene-total control beside a named switch, in bulk** (the lead
    behind the deleted sentence). If a record exists in another chapter's file
    the sentence can return with a citation or a cross-reference.

12. **The stardust probe anneals along every transcript of the gene but one
    exon, so the developmental switch is not isoform-resolved** (SCS-342 note,
    methods L64). Kind 1. Protective: without it a reader may take the switch
    as an isoform measurement.
13. **Nothing in the Longcell paper separates the reassignment's contribution
    from the collapse's** (SCS-117 and SCS-351 notes). An absence in lines
    read; stays the book's own statement unless a line says it.

Status against earlier reviews, by grep only: item 1 was raised in B.md (line
272); item 5 in R4 (line 157) and a byline-overlap claim is asked for in
PROMOTIONS.md (line 319); item 6 in R1 finding 2; item 9 in R2 (line 128);
item 10 in R2 (line 141); item 11 in R1 finding 1 and PROMOTIONS.md (line 57).
Items 2, 3, 4, 7, 8, 12 and 13 matched nothing and are, as far as I can tell,
new.

## 4. Where the chapter is weakest

Its biology sentences are well scoped. The two figures I judged easiest to
lose scope on, the CD45 ceiling of SCS-032 and the junction recall of SCS-034
(my guess at the two the brief alludes to, which it does not name), are both
written here with pool, dataset, fitted curve and cohort attached. The weakness
is the layer above that. This chapter has more sentences about who did the
work, what was reanalysed and what is absent than any biology, and those are
the sentences that leaned on notes: seven of the twenty-one overstatements above (1 to 5, 11 and 14), and two more
found on a second pass (rows 31 and 32),
were a note's fact printed behind a citation. `sec-apa-methods` and
`sec-spatial` are the thinnest, because one benchmark (`bi2026benchmarking`)
and one framework (`su2025splisosm`) carry most of their numbers and the
chapter's scepticism about each is itself assembled from byline and repository
matching. `sec-sc-structure`, the section the chapter calls load-bearing, still
cannot say how many of its four positive cases replicate.
