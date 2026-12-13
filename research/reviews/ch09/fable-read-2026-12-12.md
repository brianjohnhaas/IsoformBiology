# Chapter 9 close read and refinement, 2026-12-12

Scope: `chapters/09-catalogs.qmd` only, read end to end against all 497 claims
of `research/09-catalogs.yml`. The note of every record named in the tables below
was opened before hand-back, eight of the longer ones only in their first 900
characters (CAT-207, 218, 298, 351, 355, 360, 503, 507); the other notes were
not read. Nothing under `research/` other than this file was written, and
nothing was staged or committed. The earlier reviews in this directory were read
for rulings.

Gates after the last edit, run on this chapter: `check_style.py` ok (1,014
sentences, mean 18.5, 0 issues; it was 1,007 at 18.5), `check_citations.py` ok,
`check_overlap.py` ok, `check_xrefs.py` 0 issues, `check_withdrawn.py` 0
failures. A mechanical check of every numeral in the chapter against the claims
of the keys cited in its paragraph found none unaccounted for; spelled-out
numbers were checked by reading only.

One transient: a single run of `check_overlap.py` reported one 8-word span and
the next run, with this chapter unchanged, reported none. Other chapters were
being edited at the time. The span was never identified, so that it was not in
this chapter is an inference from the clean rerun.

## Edits applied (36 sites, listed as 36 rows)

### Sentences that said more than their record

| # | Section | What changed | Record |
|---|---------|--------------|--------|
| 1 | `sec-variant-annotation` | "Among the places where this chapter sets one reference annotation against another, that address block is the only one naming neither project" became a statement that the block carries no RefSeq or Ensembl institutional address. The chapter reads other annotation-against-annotation comparisons, and CAT-507 puts a Pfizer site on the address block of one of them (Zhao 2015), so "the only one" was wrong on the records themselves. For Chisanga and Alamancos no record characterises the block. Review A9 had warned of exactly this. | CAT-420, CAT-507 |
| 2 | `sec-what-a-reference-is-for` | The matching closing sentence, "The one comparison whose standing ... sets apart", now names the address-block fact and drops "the one". | CAT-420 |
| 3 | `sec-variant-annotation` | "Two reconciliation projects, which @sec-conventions dates, have been pushing the two sets together ... for years" was offered as a possible reason for a 2015 result. `sec-conventions` dates CCDS (2005) and LRG (2008), not MANE, and MANE's gap was measured in 2018. Narrowed to CCDS and its rule, with citations added. | CAT-103, CAT-426 |
| 4 | `sec-what-a-reference-is-for` | "donors most of whom also sit in the reference genome and the panels it is read against" became "mostly from 1000 Genomes donors, and so is not independent of the reference resources it is read against", which is the sentence `sec-ancestry` already owns in the book's voice. The record gives 30 of 43 in 1000 Genomes and 6 in the pangenome; nothing puts them in the reference genome. | CAT-467 |
| 5 | `sec-conventions` | The 17 per cent crowding figure had lost its transcript set. It is now "under the comprehensive set at that release". | CAT-129 |
| 6 | `sec-reads-astray` | The SEQC accuracy result had lost "gene level" in its own paragraph. Restored. | CAT-355, CAT-218 |
| 7 | `sec-filtering` | "reached 87.9 per cent completeness" had no denominator. It is now 87.9 per cent of the Eutheria BUSCO genes complete. | CAT-314 |
| 8 | `sec-biotypes` | "the order is what decides the count" removed. The record says the order is fixed and the functional label comes last; it says nothing about a count. GENCODE is now named as the owner of the order. | CAT-176 |
| 9 | `sec-biotypes` | "holds one protein-coding transcript, so one label can change the gene's class" became "at least one" and "can in principle change". | CAT-175 |
| 10 | `sec-biotypes` | The 33,750 and 20,933 were stated as release 41 counts. The claim attaches release 41 to the release that paper names as its comparison, not squarely to those two figures. The counts are now stated without a release, and the release is given as the one that paper names as its comparison. | CAT-181 |
| 11 | `sec-translation-evidence` | "A later GENCODE screen" asserted a time order no record gives. Now "GENCODE's 2023 report describes a screen". | CAT-198 |
| 12 | `sec-appris` | "The four rates have four denominators" became "are computed over different gene subsets". The claims give subset sizes for two of the four rates only; "four denominators" is in a note. | CAT-023, CAT-423 |
| 13 | `sec-appris` | "Expression is the worse yardstick of the two" was a verdict no record makes. Now "a different yardstick, and not a stable one", which is what the record measures. The 13,542 genes that kept their top transcript now stand beside the 4,974 that changed. | CAT-148 |
| 14 | `sec-egasp` | "69.6 per cent for the next" became "for the best combined aligner-predictor". The claim does not say it ranked next. | CAT-201 |
| 15 | `sec-lrgasp` | "the exercise built one, and it built four" became four reference sets standing in for truth. Two of the four existed before the exercise. | CAT-283 |
| 16 | `sec-conventions` | CCDS curators "settle the rest by voting" became "review the rest and try to settle it by voting". | CAT-103 |
| 17 | `sec-gtex-long-read` | The preprint's 98,372 was followed by "which those authors attribute to their sample size", which read as explaining the gap from the published count. The record has them explaining why it exceeds earlier studies' counts. Split into two sentences. | CAT-222 |
| 18 | Opening | "so the decision facing every catalogue is editorial rather than technical" sat behind the Perspective's citation. The record carries the warning about depth only. The citation now closes the warning and the reading is owned by the chapter. | CAT-046 |
| 19 | `sec-nonhuman` | "at lower depth" had no record behind it for the bovine run. Now "from a lower starting point", the claim's own words. | CAT-049 |
| 20 | `sec-curation-audit` | "extrapolate" became "estimate", the claim's verb. | CAT-207 |
| 21 | `sec-lab-practice` heading | "Clinical reporting runs on RefSeq" became "Surveyed clinical users report mostly on RefSeq". The section is one 2018 survey of 285 clinical respondents reached through the project's own channels, 73 per cent of whom reported RefSeq. The anchor id is unchanged. | CAT-625, CAT-623, CAT-630 |
| 22 | `sec-ancestry` | Added a disclosure the chapter held a record for and did not use: five of the cohort's ten names are on the GENCODE release paper's author line, so the RefSeq rescoring was not run from outside that project. The step from names to people is owned in the sentence. | CAT-445 |
| 23 | `sec-per-gene-counts` | "The fullest statement belongs to that first CHESS release" became "A full statement comes with". "Fullest" ranked the corpus with no record behind it. | CAT-041 |

### Wrong referents and dangling antecedents

| # | Section | What changed | Record |
|---|---------|--------------|--------|
| 24 | `sec-curation-audit` | "The same paper then gives that percentage a narrower scope" followed the 10 and 18 per cent and meant the 82. The narrower-scope pair now sits directly after the 82 per cent and names it. | CAT-451, CAT-207 |
| 25 | `sec-mane` | "Those authors expected to finalise Select" followed two Ensembl citations and meant MANE's builders. | CAT-127 |
| 26 | `sec-admission-rules` | The readthrough rule had no owner and its count hung on "at that release" with no release in reach. RefSeq now owns the rule, the count is tied to its 2012 report, and "human" and "at least" are restored. No release number was borrowed from CAT-164. The predicate keeps the chapter's earlier wording: a first rewrite tracked the record's audit quote clause for clause while staying under the eight-word gate, and was withdrawn for that reason. | CAT-165 |
| 27 | `sec-admission-rules` | The lncRNA exon preference now names RefSeq. | CAT-166 |
| 28 | `sec-outside-benchmarks` | "All of them were moderately biased" followed the Illumina sentence. Now "all the long-read methods". | CAT-333 |
| 29 | `sec-churn` | "Counted on those sampled Ensembl releases" had its antecedent in the previous section. Now cross-referenced. | CAT-137 |
| 30 | `sec-which-annotation` | "it matched the variability" was separated from its subject by a sentence about the sample. | CAT-353, CAT-503 |
| 31 | `sec-per-gene-counts` | "A project can do the same to itself" had nothing for "the same" to mean. Now says a project can change its own count by changing its rule. | CAT-377 |
| 32 | `sec-surplus-models` | "The same asymmetry appears for long reads" followed no asymmetry. Now says one design prices surplus and missing models together. | CAT-351 |

### Readability, no change of content

| # | Section | What changed | Record |
|---|---------|--------------|--------|
| 33 | `sec-gencode-refseq` | Comprehensive and Basic were used before GENCODE's two views were introduced. One sentence added. | CAT-163 |
| 34 | `sec-outside-benchmarks` | The opening packed three benchmarks, two kinds of stake and a cross-reference into one sentence. Split into three. | CAT-298, CAT-499, CAT-299 |
| 35 | `sec-curation-audit` | The last paragraph ran the selenoprotein audit into the cost of hand annotation. Split at the seam. | none needed |
| 36 | `sec-quant-vs-id` | Two paragraph breaks, where the text moves from the simulator to discovery on spike-ins, and from LRGASP's factors to the mouse attribution switch. | none needed |

## Found and deliberately not changed

- **CAT-270, `sec-ancestry`.** The prose says the authors ran three checks and
  withholds that the result survived them, which the claim states. This is a
  deliberate softening: `promotions2/REQUESTS.md` records that the checks sit in
  supplementary figures and asks for a ruling that was never made. Left as it
  is. The ruling is still owed.
- **`sec-which-annotation`, last sentence.** "The sibling-isoform question has
  no score to report" is obscure, and the meaning could not be recovered with
  enough confidence to rewrite it.
- **`sec-mane`, coverage paragraph.** Its first two sentences build a curve (97
  per cent at v0.95, past 99 by v1.3) that the next two disclaim, and 99.1 per
  cent at v1.0 already precedes "passed 99 per cent by version 1.3". Every
  figure matches its claim. Repairing the paragraph means choosing which series
  the chapter keeps, which is an editorial decision.
- **`sec-per-gene-counts`.** "Contemporaneous" for the UCSC and RefSeq sets
  stands seven lines before "names no release for either set". CAT-210 supports
  the word. Review B already listed it as borderline.
- **`sec-egasp`.** "The first community attempt" rests on CAT-199's "first
  published attempt", a statement about the literature carried by one claim.
  Not checked against the source, since this pass did not open papers.
- **`sec-which-annotation`.** "What was operative was which models are present
  and where their ends fall" is the book's inference from one group's
  explanation of its own result. It is in the book's voice and left.
- **`sec-reads-astray`, "the smaller April 2015 set".** CAT-360's claim calls
  that set the smaller; `promotions2/REQUESTS.md` records that CAT-218's note
  says the relative size is unanchored and that a writer dropped the adjective.
  The adjective is in the chapter. That is a ruling between two records, not an
  edit for this pass.
- **The callout at the top** still says the chapter is a first draft not yet
  reviewed by a second reader. This directory holds more than a dozen reviews.
  Left for the owner of the book to decide.
- **Lines 852 to 926** (`sec-which-assembly` through `sec-surplus-models`) are
  unwrapped, one paragraph per line, unlike the rest of the file. Cosmetic, and
  rewrapping would bury the substantive diff.

## Records owed

1. **CAT-363 against CAT-112.** CAT-363's claim gives 115,091 Ensembl
   transcripts used; CAT-112's claim and its stored quote give 115,901. The
   chapter uses 115,901. Review B reported this on 2026-12-05 and CAT-363 still
   carries the other figure.
2. **CAT-181.** The claim should say whether the 33,750 and 20,933 are counts
   in GENCODE release 41. The link is tighter in the note than in the claim.
3. **CAT-165.** The claim says "that release" without naming one.
4. **CAT-423.** No claim carries the gene subsets behind the longest-isoform
   and most-expressed rates. Until one does, the chapter cannot say the four
   rates have four denominators.
5. **CAT-049.** No record gives the read depth of the bovine run, so the
   chapter cannot contrast depth across the non-human catalogues.
6. **Address blocks for two other annotation comparisons** (Chisanga 2022,
   Alamancos 2015; Zhao 2015 has CAT-507). The closing argument that no body arbitrates would be
   stronger if the chapter could say which comparisons stand outside both
   projects. McCarthy 2014 has a record scoped to exactly that (CAT-420).
7. **CAT-270.** A ruling on whether the outcome of the three robustness checks
   may be stated, attributed to the authors.
