# Chapter 3 close read and refinement, 2026-12-12

Reader: one agent, owning `chapters/03-plants-fungi-other.qmd` only. Nothing
under `research/` other than this file was written, nothing was staged or
committed. The chapter went from 845 sentences (mean 18.3) to 869 (mean 18.4).
All four gates pass on the chapter as left: `check_style.py` ok,
`check_citations.py` 0 issues, `check_overlap.py` no 8+ word overlap,
`check_xrefs.py` 0 issues.

Method: the chapter read end to end; every passage I touched checked against
the `claim:` text of the cited records. **Notes were read in full only for the
records behind edits that added content** (PFO-424, 486, 487, 488, 489, 490,
491, 492, 495, 496, 497, 498, 499, 500, 449, and ANM-117 to its end), and that
reading changed four sentences. For edits that only narrowed or re-scoped a
sentence I worked from the claims, with notes seen truncated or not at all.
Nothing was written from a note. The
earlier reviews under `research/reviews/ch03/` were read and treated as model
output; where one of their findings was still in the text I checked for a newer
record before fixing or re-reporting.

## The ANM-117 scope clause: written

Verdict: **it can be written from the claim, and it is in.** New paragraph at
the end of the second paragraph group of `@sec-class-balance`, citing
`graubove2018exonskipping` (in `references.bib`; its records are chapter 2's).

What it says, and from what:

- that the animal end of the contrast is an expressed-sequence result:
  `PFO-426` ("working from expressed-sequence and cDNA alignments");
- that a later survey's authors account for the gap between what they measured
  and the older picture of animal transcriptomes by detection, retained introns
  sitting in weakly expressed transcripts and escaping notice, particularly in
  expressed-sequence-tag work: `ANM-117` claim, attributed to those authors;
- that the survey used here is the first of the three studies they cite for
  that kind of evidence: `ANM-117` claim;
- that its animal figures are therefore statements about what such alignments
  picked up: the book's own voice, uncited.

What it deliberately does not say, because it is in `ANM-117`'s note and not
its claim: which way the later survey's animal ordering runs; that the
explanation is offered as a possibility; that the two are "not independent
measurements". It does not extend the detection explanation to fungi, protists
or plants. It passes no verdict on either survey.

**It carries no `@sec-` pointer into chapter 2**, because chapter 2's prose
does not yet cite that survey (grep on 2026-12-12), and the boundary ruling's
correction 2 is exactly a pointer written against prose that did not exist.
The sentence says only that the later survey's animal findings "are the
previous chapter's to report", which is the boundary ruling's ownership.
**Owed:** a reciprocal `@sec-class-balance` pointer from chapter 2 once its
section exists, and then a `@sec-` pointer back from here.

`ANM-117`'s claim was re-read immediately before finishing and was unchanged.

## Edits made, with the record behind each

### Sentences that said more than their record

| # | Where | Change | Licence |
|---|---|---|---|
| 1 | intro | "the people who first tried the comparison" (a priority claim) -> "the authors of one eight-species comparison" | PFO-413, PFO-305 |
| 2 | intro | own-count "150 sources, 41" -> "the 147 sources this chapter cites, 41"; comment updated | the book's own count; recomputed: 147 distinct keys cited, 41 with an abstract-only record. The old pair matched neither the file (now 151/42) nor the citations (145/40 before this pass, +2 keys cited by it) |
| 3 | sec-no-annotation | heading "Annotation reaches..." -> "The annotation benchmark reaches..."; "Most of the lineages in this chapter have no isoform count, and the reason is" -> "Several ... and one reason is" | PFO-469 (the six groups are the benchmark's reach); the chapter itself gives counts for many lineages |
| 4 | sec-no-annotation | "for most of them is coding genes" -> "for seven of the twelve methods assessed" | PFO-476 |
| 5 | sec-no-annotation | "cannot represent a choice of first or last exon ... are exactly such choices" narrowed to choices that leave coding sequence unchanged, "can be" | book's voice, narrowing only; PFO-477 says the loss is expected, not measured |
| 6 | sec-not-the-spliceosome | the one-substrate result now carries its authors' own bounds (robustly expressed genes; they decline the strong form; a weakly expressed substrate could be lost in array noise) | PFO-491, PFO-492 |
| 7 | sec-dna-processing | the 777-kilobase split gene now cites the paper that reported it, with the later paper cited for what it adds | PFO-498 (primary), PFO-449 |
| 8 | sec-dna-processing | the three Chilodonella sources no longer read as separate groups: "those authors" (wrong referent, it pointed at the 2018 paper) -> "An older study"; added that the 2015 and 2018 papers share a last-named author, then in the book's voice that the Chilodonella results are not independent | PFO-447, PFO-500, PFO-448, PFO-495 |
| 9 | sec-dna-processing | "A second group": added that the two bylines share no name | PFO-496 |
| 10 | sec-flm-dose | "FLM is the better known of them" removed; "argued over for more than a decade" -> "the sources read here disagree" (sources run 2013 to 2022) | no record carried either; narrowing |
| 11 | sec-maf2 | "stands unresolved in the literature" -> "Nothing in this book's corpus settles the disagreement" | corpus scope; PFO-144, PFO-145, PFO-402 |
| 12 | sec-coolair | "the literature answers it both ways" -> "the sources read here answer it both ways" | corpus scope |
| 13 | sec-stress-splicing | "the literature on it is overwhelmingly descriptive" -> "the work on it read for this chapter is mostly descriptive"; dropped "a reader scanning review articles would not guess it" | corpus scope; no record on what reviews say |
| 14 | sec-rgenes | heading "need" -> "appear to need"; opener no longer says all five were tested "by removing the relevant introns" (RCT1 was not) and now says one of the three positives is contradicted by a second assay | PFO-157, PFO-184 |
| 15 | sec-one-isoform | "Two of the three supply it from the gene's own promoter, which is what the resistance-gene experiments above mostly do not do" replaced by the three designs as the claims state them | PFO-194 (native promoter), PFO-180 ("from the same promoter" only), PFO-406 (overexpressed fusions). CPK28's own-promoter fact is note-only |
| 16 | sec-hab1 | "the clearest opposing-isoform pair in plants" -> "among the plant cases in this chapter"; "Three unrelated lesions then converge" -> "Lesions in three different parts of the splicing machinery then point at" | PFO-164, PFO-165, PFO-192; "unrelated" is in no claim |
| 17 | sec-crops | "The oldest of these traits" -> "One of the oldest bred quality traits in rice" | PFO-170 |
| 18 | sec-budding-yeast | "The organism that taught most biologists what splicing is" removed | no record |
| 19 | sec-cryptococcus | "Across the kingdom" -> "Across a wider sample of fungi"; heading "buys no extra proteome" -> "buys little" | PFO-019 (23 fungi); PFO-237 ("inefficient", not none) |
| 20 | sec-fungal-pathogens | "Pathogens remodel their isoform repertoire" -> "One plant pathogen remodels its" | PFO-023 |
| 21 | sec-fungal-pathogens | "Losing the kinase costs the fungus everything that matters" -> "leaves the fungus unable to cause disease" | PFO-208 |
| 22 | sec-fungal-pathogens | the seven-pathogen comparison now says what the seven are: three Candida with introns in under a tenth of genes, four with over four fifths | PFO-489 |
| 23 | sec-fungal-pathogens | "Some fungi operate the host's splicing machinery instead of their own" removed; one sentence from the claim | PFO-249 |
| 24 | sec-protists | "two cases are the exception" -> "with a few exceptions" (more than two follow) | the section itself |
| 25 | sec-intron-deletion, prevalence paragraph | "and the gene counts behind them are small" removed | no claim; PFO-253 carries no expressed-gene denominator (the traps report already found PFO-407's note wrong about this) |
| 26 | sec-ciliate-noise | "Ciliates run splicing close to its physical minimum" -> "*Paramecium* runs"; heading "no study" -> "neither study" | PFO-029's evidence is one genus; narrowing |
| 27 | sec-ciliate-noise | "Neither study of that retention" followed the Tetrahymena paragraph but the two studies are Paramecium ones; rewritten, and the first study's own repair-not-control framing added | PFO-267, PFO-486, PFO-268 |
| 28 | sec-loss-floor | "Several eukaryotic supergroups ... Amoebozoa is the clearest example" -> "Several lineages in this chapter ... The social amoebae"; heading "Intron loss has a floor" -> "How far intron loss goes" | PFO-270 ("social amoebae"); no record assigns a lineage to a supergroup (boundary ruling, correction 1); the section's own nucleomorph result has no introns left |
| 29 | sec-algae | "Retention leads skipping there as it does in other single-celled eukaryotes" -> "in that count of gene models" | PFO-275, narrowed to its own numbers |
| 30 | sec-trend | "ten plant genomes against twelve others" -> "twelve fungal and protist ones" | PFO-309 |
| 31 | sec-comparisons | "across three generations of sequencing technology" removed (two of the three are expressed-sequence studies; the phrase came from PFO-320's note); the three sources are now named and cited | PFO-310, PFO-314, PFO-320 |

### Readability

| # | Where | Change | Licence |
|---|---|---|---|
| 32 | sec-class-balance | the ANM-117 scope paragraph (above) | ANM-117, PFO-426 |
| 33 | sec-exitrons | "14.1 per cent of them" had two possible denominators -> "of all retained introns" | PFO-451 |
| 34 | sec-not-the-spliceosome | the message is now named HAC1 where it is introduced; it was first named only in sec-fungal-pathogens | PFO-490 |
| 35 | sec-dna-processing | the two ciliates are named (Oxytricha, Chilodonella uncinata) instead of "one of them" and "a ciliate in a second class"; "Two ciliate groups" -> "Two research groups working on ciliates" | PFO-487, PFO-488, PFO-499 |
| 36 | sec-rgenes | the 60-line closing paragraph split where it turns from tobacco to the two negatives, which are now named; the flax passage gained the tobacco context without which "No tobacco transformant" had no antecedent | PFO-424, PFO-417, PFO-425 |
| 37 | sec-one-isoform | the orphaned paragraph "Those viable plants..." moved from after the JAZ family paragraph to the SRF1 sentences it belongs to | PFO-414, PFO-178 |
| 38 | sec-crops | "Two further cases sit at the level of flowering ... Tomato supplies a third" (tomato is ripening, and the Brassica case was unannounced) -> three cases, two flowering and one ripening, each labelled | PFO-183, PFO-138 |
| 39 | sec-yeast-introns | "The companion paper... The two 2019 papers came from different groups." folded into one sentence; U1 sentence given its condition ("Under starvation"); two consecutive "That is a ... claim" sentences merged; heading -> "keeps introns in few of its genes" | PFO-222, PFO-224, PFO-015 |
| 40 | sec-cryptococcus | "It now has a direct figure" -> "Fission yeast now has"; the stranded budding-yeast YRA1 paragraph tied to the section by the Cryptococcus result on the same gene | PFO-234, PFO-497 |
| 41 | sec-fungal-pathogens | "the comparative survey this section opened with" pointed at the wrong paper -> "of @sec-cryptococcus" | PFO-019 is the survey; the section opens with PFO-023 |
| 42 | apicomplexan prevalence paragraph | one 33-line paragraph split in three at its own turns | none needed |
| 43 | sec-algae | heading and opener promised two lineages and delivered one (the red alga was removed in an earlier repair; the green alga is in sec-trend) -> "A diatom with more to work with" | PFO-274 |
| 44 | sec-trend | "applied to the same eight species" had no antecedent -> "An eight-species comparison was redone by a method..." | PFO-305 |
| 48 | chapter opening | one uncited roadmap paragraph stating the chapter's four parts; the run of sections from exitrons to Euglena had no stated principle | the chapter's own structure |
| 45 | sec-one-organism | heading "one method" -> "two methods" (the survey's estimate against a single-species study's) | PFO-316 |
| 46 | sec-introners | "They came from the 175 genomes in which the search found any", a note-only reading under a citation (traps report item 1, still in the text), folded back to the claim's wording: "in 548 families and 175 genomes" | PFO-466 |
| 47 | sec-cryptococcus | "That span is a compilation drawn from three other sources", a note-only fact (traps report), removed; the 47 per cent sentence reworded so it needs no such antecedent and now carries its citation | PFO-236, PFO-235 |

Section ids were not changed anywhere; only heading text.

## Found and deliberately not changed

1. **Byline overlaps the prose still does not state, because no claim states
   them.** `source.authors` shows them, but a byline is not a claim and the
   brief required a claim. Each is a sentence that presently reads as two
   lines of evidence:
   - FLM: "A second report the same year" and "Two further lines of evidence".
     Schmid is on four of the six FLM sources and Posé on three (earlier
     review HIGH-7, still open).
   - SR45: "Defence separates the two isoforms as well". Same isoform-only
     lines reused, same last author; in PFO-176's and PFO-190's notes only
     (HIGH-2, still open).
   - HAB1: the three rescues. PFO-192's note says its paper and PFO-162's were
     published together; three name-string overlaps (HIGH-3). I removed
     "unrelated" and "converge"; the overlap itself is not stated.
   - Spliced leader: "gets the same answer there" joins the trypanosome test
     and the cryptomonad test, and S. W. Roy is on both (MEDIUM-21). He is
     also on `gao2015alternativeprocessing` and
     `roy2017diplomonadtranssplicing`.
   - `sieber2018pathogens` shares two name strings with `grutzmann2013fungal`
     (Voigt, Schuster); the prose says "one of whose authors". Left.
   - Paramecium: the 2008 and 2017 papers share three authors (HIGH-1). The
     prose no longer asserts a dispute or independence, so nothing false is
     said, but the overlap is unstated.
2. **Claims that themselves generalise from one species.** I narrowed the
   prose; the claims are as they were. PFO-029 says "Ciliates run eukaryotic
   splicing close to its physical minimum" on Paramecium alone. PFO-275 says
   retention leads "as it does in other single-celled eukaryotes" with nothing
   on the line about other organisms. PFO-020 states the animal-versus-other
   contrast from an introduction; the prose already attributes it.
3. **The organelle-scope comment** at the top of the chapter is still there and
   still unanswered. It is the author's decision; I did not write the
   sentences.
3a. **The 2014 review that objects to the flax and tomato negatives is by Yang,
   Tang and Zhu, and all three name strings are on the four-author RCT1 paper**
   (`rct12013splicingrequired`: Tang, Yang, Gao, Zhu), which is the section's
   third positive case. I lengthened that passage, and "A 2014 review objects"
   reads as an outside verdict. No claim states the overlap; it is a
   name-string match from `source.authors`. Not written; owed below.
3b. **The own-count changed definition as well as value.** It was the number of
   bibkeys in the research file (150/41 when written; the file is now 151/42).
   It is now the number of distinct keys the chapter cites (147/41), because
   the sentence says "this chapter cites" and a reader can check that against
   the bibliography. `check_citations.py` only requires the declaration; no
   ruling in `AGENT-BRIEFS.md` fixes the definition. If the file definition is
   the intended one, the pair is 151/42 and the sentence needs "holds", not
   "cites". Five sources in the file are uncited (`yu2018oslg3b`,
   `hooks2016intronicrna`, `lukacisin2022intronheterogeneity`,
   `qiu2018galdieria`, `mlocus2007alternativesplicing`), and two cited keys
   are new in this pass (`graubove2018exonskipping`,
   `posttranscriptional2011hsp90repair`).
4. **Giardia is unnamed in sec-dna-processing and named *Giardia intestinalis*
   in sec-loss-floor**, while PFO-498 calls it *Giardia lamblia*. No record
   says the two names are one species, so I left the first passage as "a
   parasitic diplomonad" rather than put two names in one chapter unlinked.
5. **PFO-498's note records two disagreements between the 2011 abstract and
   the 2021 paper's account of it** (scaffold against chromosome; a hedged
   mechanism against trans-splicing stated as settled), read in full. The new
   wording keeps the two apart: the 2011 sentence uses only what PFO-498's
   claim holds ("two fragments", 777 kilobases, "one scaffold", "presented
   evidence") and the 2021 sentence only what PFO-449's holds ("two open
   reading frames", "one chromosome", "canonical boundaries"), introduced as a
   paper "citing that result" so it does not read as a second measurement. The
   disagreement itself, the 2011 hedge, and that the two papers are one
   laboratory's are note-only and are not written.
6. **"The figures most often quoted"** (sec-plants) is a count of the
   literature, but it is PFO-302's claim wording, so it stands. The claim
   overstates; the source is one introductory sentence.
7. **"Those are, one for one, the classes this chapter is about"**
   (sec-no-annotation). PFO-474's claim says "this book", and pseudogenes and
   chimeric transcripts are not this chapter's subject. Left because the claim
   licenses the sentence; I would soften it.
8. **sec-meiosis heading** "The spliceosome is in short supply at meiosis"
   localises a general shortage (earlier LOW-5). Left.
9. **"A later study supplies the most likely reconciliation"** (sec-coolair) is
   the book's judgement about a paper from the group already declared to hold
   five of the eight sources. It is stated as the book's voice and the
   dependency is declared two sentences earlier, so I left it.
10. **Table caption in sec-rgenes** still says "costs resistance in three of
    these genes"; it also names the disagreement, so it stands.

## Records owed

1. **Byline records** for each overlap in item 1 above, of the kind PFO-495 and
   PFO-496 already are: FLM (Schmid, Posé, Ahn), SR45 (Zhang, and the reuse of
   the isoform-only lines, which is a fact in the 2025 paper), HAB1 (the
   paired publication, checkable from the two papers), Roy across four
   sources, Paramecium 2008 against 2017, Sieber against Grützmann, the 2014
   plant-immunity review against the RCT1 paper, and the 2011 against the 2021
   Giardia paper (PFO-449's note calls the first the laboratory's own earlier
   result).
2. **CPK28 constructs under the gene's own promoter** (PFO-180 note). The prose
   can now say only "a single shared promoter".
2a. **The 2011 Giardia paper's hedge on mechanism** (PFO-498 note): the claim
   says "presented evidence"; the abstract's own hedge is note-only.
3. **Expressed-gene denominators for the apicomplexan retention percentages**
   (PFO-253). The clause removed in edit 25 can return when a claim holds them.
4. **Giardia lamblia and Giardia intestinalis as one species**, if the corpus
   holds a line for it.
5. **A narrower claim for PFO-029 and PFO-275** (item 2 above), so a later
   writer is not handed the clade statement.
6. **The reciprocal chapter 2 pointer** for the ANM-117 clause.
7. Carried over from the earlier reviews and still open: that the 175 genomes
   in sec-introners are those in which introners were found (PFO-466 note);
   that the fortyfold span is a compilation (PFO-236 note).

## Where the chapter is weakest

The functional sections are sound and well bounded. The weak part is the frame
around them: the opening and closing sections argue that only within-study
comparisons survive, yet the chapter's one event-class comparison
(sec-class-balance) rests on a single 2008 expressed-sequence survey whose
animal end a later survey explains as a detection artefact, and the chapter has
no record of its own testing whether the fungal and protist end has the same
problem. Second, most of the declared-dependency work has been done for COOLAIR
and the apicomplexans and not for FLM, HAB1 or SR45, which are the chapter's
best functional cases and each lean on one or two laboratories.
