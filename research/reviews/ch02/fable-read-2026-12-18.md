# Chapter 2 close read, prose against records — 2026-12-18

Reviewer pass over `chapters/02-animals.qmd` (1,742 lines, as on disk after the
merge) against `research/02-animals.yml` (213 records on 114 bibkeys). Read-only.
No paper was opened, `paperclip` was not run, git was not run. No replacement
wording is offered anywhere below; each finding names the defect and the site.
Audit `quote:` fields were not read into this report.

## Method, and its limits

- Every `##` section of the chapter was read in place with true line numbers.
- **New material** (the headings the brief lists) was checked sentence by
  sentence against the full `claim` and full `note` of every record on every
  bibkey cited in that section.
- **Older material** was read in full as prose. Its records were read with
  claims in full and notes truncated for the Dscam1, fly sex-determination,
  closing and regulator sections; for lines 740-1228 (WT1, CD45, Bcl-x, titin,
  FGFR, PKM, neurexin, IL7R) the prose was read in full but records were opened
  only where a sentence was about the evidence (WT1 mouse records, two CD45
  transgene records, the Bcl-x access count). That block is the shallow part of
  this pass and is marked so in the coverage table. It had a full prose review
  on 2026-12-12 (`research/reviews/ch02/prose/HANDBACK.md`).
- The notes checklist the brief asks for was built by extracting every note
  sentence matching laboratory / independent / shares / byline / "no chapter
  sentence" / "must not" / "may not" / "should not", and each item bearing on
  new material was answered against the prose (section "Notes checklist").
- The chapter's statements about its own corpus were recomputed from the
  records (section "Checked and true").
- Cross-reference targets in chapters 1 and 3 were opened to see whether they
  deliver what chapter 2 promises.
- Sentence counts are mechanical (terminal punctuation after stripping
  citations and headings), so they are counts of sentences read, of which
  roughly four in five are factual.

Totals: **800 sentences read; 5 severity 1, 14 severity 2, 17 severity 3.**

---

## Severity 1 — the book states something false or unsupported about the evidence

**1.1 `chapters/02-animals.qmd`:1641-1642  [ANM-070]  defect: the chapter writes the one sentence the record's note forbids outright, saying what kind of measurement produced a result in a paper held only as an abstract.**

  chapter says: "A signature of that kind is a motif enrichment and not a measurement of binding."

  record says (note, ANM-070): "SCHEMA note kind 3, this project's reading and not the abstract's ... in a comparison of this shape a signature of binding is normally an enrichment of a factor family's motifs rather than a measurement of binding, but L1 does not say which it was and no other line of this paper is readable here, so no chapter sentence may say which, and a promotion pass should not go looking for a line, because there is none."

  The sentence is uncited, sits directly after two sentences cited to
  `mammals2012isoformregulation`, and is in the flat reporting voice. The claim
  says only "carried binding signatures". The note's "normally" has become "is".

**1.2 :12-15 (callout)  [ANM-086, ANM-087, ANM-088]  defect: the reason given for five sources being cited from a preprint is false for one of the five named, and the chapter's own line 646-648 contradicts it.**

  chapter says: "Five of the 114 are cited from a preprint rather than from a journal version, because this book's corpus holds no full text of the journal one. They are two of the Dscam1 papers, the clustered-protocadherin knockout, the long-read benchmark in @sec-animal-tree, and the dung-beetle cascade."

  record says (note, ANM-086): "the published text is PMC11923317 ... This record was read from the published text, which is why it carries no preprint flag, and ANM-088 was read from the preprint, which is why it carries preprint: true."  And: "where the records on one bibkey disagree about publication status, no chapter sentence gives the work a publication adjective, wherever in the chapter a writer meets it."

  chapter also says (:646-648): "Those counts sit in a supplementary table that this book's corpus reaches only in the preprint version of that paper. A search of the journal version for the same column heading returns nothing."

  The corpus holds the journal full text of the dung-beetle paper; two of its
  three records were read from it. Only the sample-size table is preprint-only.
  The count of five is right (see "Checked and true"); the because-clause is
  not, and it files a mixed-version source under a single publication status,
  which is the kind 2 rule on all three records. **This is the sixth seam**: the
  merge updated the numbers in the callout and left the clause that the
  dung-beetle source made false.

**1.3 :1657-1660  [ANM-038; ANM-005, ANM-009]  defect: a sentence added to an older paragraph says a quantity "has been measured" in 23 species when the record measures a different quantity over a different set.**

  chapter says: "The frame-preserving signature of the conserved minority has been measured in more animals than one nematode, in 20 of the 23 animal species with enough events to test [@graubove2018exonskipping], which @sec-animal-tree sets out."

  record says (claim, ANM-038): "the share of exons whose length is divisible by three ... was greater among skipped exons than among unskipped ones in 20 of the 23 animal species with enough events to test".

  The paragraph's "conserved minority" is the conserved (ANM-009) or
  tissue-differing and conserved (ANM-005) alternative exons. ANM-038 compares
  skipped with unskipped exons inside each genome and says nothing about
  conservation or tissue regulation. Two different contrasts are presented as
  one quantity measured in more species. The denominator restriction is kept;
  what the percentage is a percentage of is not.

**1.4 :671-673, and :577-578  [ANM-090]  defect: the prose restores the exact reading the claim was reworded to remove and the note forbids; a second sentence widens it to the whole clade.**

  chapter says (:671-673): "In the termites themselves the *doublesex* orthologue is carried on a single exon in each of the four predicted transcripts recovered from the three termite genomes available [@miyazaki2021termitedsx]."

  record says (claim, ANM-090): "in each of the four predicted transcripts recovered from three of the termite genomes available".

  record says (note, ANM-090): "the reason the claim no longer reads the three termite genomes available: Table 1 ... lists a genome for five of the seven termites surveyed ... So the claim now reads three of the termite genomes available, and no chapter sentence may say only three termite genomes were available."

  chapter says (:577-578): "What recurs across the holometabolous insects is sex-specific splicing of *doublesex* at the foot of the chain, and the termites lack it [@miyazaki2021termitedsx]."

  The first site is a two-word transposition that turns "three of" into "the
  three", which is the forbidden statement. The second states for "the termites"
  a result the claim scopes to four transcripts from three genomes with
  expression data in two species. The heading at :661, "Termites replaced the
  splice switch", carries the same unscoped form.

**1.5 :1683-1685 (the closing seam)  [no record; ANM-095, ANM-097, ANM-099, ANM-094 bear on it]  defect: the repaired generalisation is still unsupported by any record and is contradicted by the chapter's own new cases.**

  chapter says: "A minority are switch-like, frame-preserving and conserved, and a further portion sets expression level through decay. Every case earlier in this chapter that ties an isoform difference to a phenotype comes from the second group. The surveys do not, and nor do the measurements that stop short of that tie."

  record says: no record places any of the chapter's worked cases among
  switch-like, frame-preserving, conserved splicing events. Three of the new
  phenotype-tied cases cannot be there on their own records. ANM-095: "Zebrafish spastin makes two proteins from two translation start codons on the same message" (not a splicing event). ANM-097: "A morpholino against one splice-acceptor junction ... kept intron 3 in" (a forced retention). ANM-099: "a novel splice form of the paralogous tardbpl locus appears" in the mutant (a compensating form, not a conserved switch).

  Narrowing the sentence to phenotype-tied cases removed the surveys and the
  turtle from it and left the claim itself standing. It is the book's own
  judgement, uncited, and it assigns every worked case to a category defined by
  survey measurements that none of those cases was put through. Reported at
  severity 1 because it is the chapter's concluding statement about its own
  evidence; if the editor reads it as rhetoric it drops to 2.

---

## Severity 2

**2.1 :365-372 (`#sec-one-lab` seam)  [DSC-022, ANM-092]  defect: the sentence inserted about the mite work sits between "one primary study" and "That study", so the LC4 result now reads as the mite paper's.**

  chapter says: "A search of this book's corpus for independent tests found one primary study from another group. The mite work later in this chapter is not a second one, because its byline shares eight surname-plus-initial strings with this section's splicing-bias paper. That study reports that Dscam1-dependent dendrite spacing is not general in the fly central nervous system."

  record says (claim, DSC-022, `wilhelm2022dscamneurontypes`): "An independent laboratory found Dscam1-dependent dendrite spacing is not general in the fly central nervous system".

  The counts in this passage are all correct (see "Checked and true"). The
  repair is true and its placement misattributes the independent result.

**2.2 :649-654  [ANM-087, ANM-088]  defect: "that null" follows a sentence about the *transformer-2* arm, so the authors' evolutionary reading is attached to the wrong knockdown.**

  chapter says: "The unchanged splicing in that arm is the weaker of the two results. / Those authors read that null as support for the gene's sex-determining role being a derived feature of the Drosophilidae rather than the ancestral arrangement".

  record says (claim, ANM-087): "Knocking down Sex-lethal in the same dung beetle changed nothing in either sex ... which its authors read ... as support for the gene's sex-determining role being a derived feature of the Drosophilidae".

  "The gene" is not named until :658. As written the derived-status reading
  rests on the three-survivor arm.

**2.3 :1272-1274 (the fruitless seam)  [SWI-021, ANM-083]  defect: the pointer added by the merge runs the wrong way; the beetle no-phenotype case is 650 lines above, not below.**

  chapter says: "Establishing that takes an isoform-specific loss with a phenotype, and the beetle case below shows what the same experiment looks like when no phenotype appears."

  record says (claim, ANM-083): "Knocking down only the short female-specific doublesex variant of the broad-horned beetle changed none of the sexually dimorphic weapon traits" — written up at :619-625. The other beetle section (:1229-1251) is also above and reports phenotypes for both isoforms.

  The generalisation itself ("redundant in expression and non-redundant in
  function") is supported by SWI-021 and is fine.

**2.4 :158-165  [ANM-048 note; ANM-117 note]  defect: an uncited sentence whose content exists only in a note, stripped of the note's hedge and attribution, is then used to set up a contrast between "two orderings".**

  chapter says: "The comparator half of that reading is that skipping leads the mix in bilaterians. It sits beside the 65-species survey, where retention was the commoner event in all but one species ... So the two orderings, that survey's and the one at @sec-class-balance, are not two independent measurements of one quantity."

  record says (note, ANM-048): "the comparator half of this sentence, that skipping usually leads the mix in bilaterians, is attributed by these authors to earlier work at L103 and was not measured here, so the chapter must take that half from ANM-036 and ANM-037 instead".

  No claim carries the comparator. The note's "usually" and "attributed ... to
  earlier work" are gone. The paragraph then slides from the sponge authors'
  comparator to "the one at @sec-class-balance" without any record saying that
  the sponge paper's earlier work is that survey. And the target does not hold
  an ordering for animals: chapter 3 :106-108 says cassette exons occurred "much
  more frequently in the 13 multicellular animals, and sometimes in greater
  numbers there than retained introns". The independence judgement in the last
  sentence is ANM-117's kind 3 reading, stated in the book's voice, which is
  permitted.

**2.5 :1716-1719  [ANM-043 note]  defect: two note-only facts, one of them a byline relation, are stated flatly with no citation and no audible own voice.**

  chapter says: "The ancestral densities that projection consumes come from earlier comparative-genomics work rather than from this survey. One piece of that work is credited to this paper's own first author, so the holozoan nodes of the reconstruction are not independent of this group."

  record says (note, ANM-043): "the ancestral intron densities it consumes are taken from two earlier comparative-genomics papers listed in the paper's Table 1 ... SCHEMA note kind 3, this project's reading: one of those two earlier sources is credited in Table 1 to this paper's own first author, so the ancestral densities for the holozoan nodes are not independent of this group."

  The claim says only "reconstructed ancestral intron densities and lengths".
  Under the 2026-12-12 byline ruling a relation sitting in a note is to be
  promoted, not written; and this one is not read from this project's author
  lists but from a table in the paper, so the standard own-voice formula used
  elsewhere in the chapter would not be true of it either.

**2.6 :1549 heading  [ANM-055]  defect: the heading asserts as fact the inference the section's own last sentence declines to assert.**

  chapter says (heading): "Recoding gained again inside the insects". And (:1561-1562): "One species cannot establish independent origins on its own, so the inference is theirs and is reported here as theirs."

  record says (note, ANM-055): "a single species cannot demonstrate independent origins on its own ... so the chapter should attribute the inference rather than state it."

  "Again" also ties the insect gain to the coleoid one, which no record does.

**2.7 :695 heading, :697-698, :709-710  [ANM-105]  defect: a statement about a paper held only as an abstract is made about the primary, and a statement about "the citing literature" rests on three documents the record mentions only in its note.**

  chapter says (heading): "The horn primary is a gene-level result". And: "One beetle result in this literature is restated elsewhere in isoform terms ... The citing literature turns this into an isoform story".

  record says (note, ANM-105): "text_access is abstract_only ... nothing in this abstract separates a male-specific from a female-specific doublesex transcript" and "three documents in this corpus attribute an isoform-restricted version of this experiment to it".

  The body scopes correctly at :698 ("the primary as held here") and :707-709.
  The heading does not: what the abstract does not separate, the paper may. And
  "the citing literature" is three documents in this corpus, none of them cited
  at the sentence, so a reader cannot check who restated it. The claim sentence
  of ANM-105 itself says "the citing literature turns into an isoform story" on
  an abstract anchor, which is a records-side matter flagged at the end.

**2.8 :1601-1606  [ANM-060]  defect: the *C. elegans* figure is credited to the paper the note says it must not be credited to.**

  chapter says: "About 4 per cent of *T. spiralis* genes were identified as operonic, against 15 per cent in *C. elegans* [@wenzel2020sl2conserved]. ... That is one species surveyed there against a figure for another".

  record says (note, ANM-060): "the 15 per cent for C. elegans was not measured here but carried from earlier work ... so a chapter sentence that uses this contrast must not credit the C. elegans side to this paper."

  "A figure for another" gestures at it without saying whose figure, and the
  only citation on the sentence is this paper's. The claim carries both numbers,
  so the prose matches the claim and breaks the note; unsure whether the editor
  will rule the gesture sufficient.

**2.9 :1467-1469  [ANM-056 to ANM-060; ANM-054; ANM-095]  defect: the section's opening count and its characterisation of spliced leaders are not supported by the records under it.**

  chapter says: "Two animal lineages reach protein diversity from one locus by routes that are not splice-site choice at all."

  record says: the nematode records are about operon resolution and leader
  phylogeny (ANM-056: "placed operons as older than the SL2-like leaders that resolve them"); none says spliced-leader addition yields protein diversity from one locus. The section also reports a third lineage (ANM-054, a hemipteran), and the chapter has already given a fourth such route at :1335-1336 ("Neither protein comes from a splice choice", zebrafish spastin, ANM-095).

**2.10 :215-216 (the Dscam1 identity-label seam) and :1697-1698  [ANM-094, ANM-092]  defect: the repair is true in substance and drops the qualifier the record is "worded to obey ... twice over"; the closing restates a kind 3 identification flatly.**

  chapter says (:215-216): "The count and the set of distinctions do not have to move together, and one animal below is a case where they did not."

  record says (note, ANM-094): "every aggregation measurement here was made in Sf9 cells transfected with mite constructs, not in a mite, so the chapter must not state this as a property of mite neurons."

  The mite section itself (:470-471) and the closing (:1699-1702) both keep the
  cell line. The seam sentence says "one animal ... is a case".

  chapter says (:1697-1698): "At one mite locus, studied by the laboratory of @sec-one-lab".

  record says (note, ANM-092): the overlap is name strings, and "which lead 14 of research/02-animals.yml places inside the laboratory" — a lead plus a kind 3 reading. At :455-460 the chapter makes this judgement audibly and gives its basis; at :1698 it is a flat attributive.

**2.11 :1632, :1644  [ANM-066, ANM-069]  defect: two framing words assert relations between sources that no record carries.**

  chapter says: "The multi-species version of that split has been measured." And: "A companion survey compared organ transcriptomes across vertebrate species".

  record says (claim, ANM-069): "which genes a tissue expresses was largely conserved, while how those genes are spliced was well conserved in only some tissues" — a conservation result, not the frame-preserving split of the preceding paragraph. No claim or note calls the two 2012 papers companions; both are abstract-only with `RESOLVE_FROM_DOI` bylines, so nothing in the file can say how they relate.

**2.12 :1480-1490, :1533-1547  [ANM-049, ANM-050, ANM-115]  defect: the recoding independence disclosure names two legs of a triangle and leaves the third unsaid.**

  chapter says: "The adaptive side and the prevalence survey are not two separate parties. ... On it, the adaptive side shares authorship with that survey as well."

  record says (note, ANM-115): the ten-name list of the 2017 survey is "Liscovitch-Brauer N, Alon S, Porath HT, Elstein B, Unger R, Ziv T, Admon A, Levanon EY, Rosenthal JJC, Eisenberg E"; the 2015 census byline this project records is "Alon, S.; Garrett, S. C.; Levanon, E. Y.; Olson, S.; Graveley, B. R.; Rosenthal, J. J. C.; Eisenberg, E."

  Four strings recur between the 2015 census and the 2017 survey, which the
  chapter introduces at :1480 as "A later comparative survey" with nothing
  to say the two prevalence sources are connected. The ten names are in a note
  only, so this is a promotable kind 1 fact; the briefs' "A disclosure naming
  one of two reads as a partial disclosure" is the pattern. The two legs the
  chapter does state are correct.

**2.13 :26-33 (the opening seam)  [no record]  defect: the repaired inclusion test is true of the chapter and not sufficient, and the inserted sentences changed what the next paragraph's "They" refers to.**

  chapter says: "Two other kinds of evidence sit beside them. One is the surveys of how much of this biology exists across the animals, which @sec-animal-tree sets out. The other is measurements that stop short of the tie, which are here because what they stop short of is worth seeing. / They are also the cases where the evidence is thickest, which means they are where disagreement shows up."

  The surveys are not only at `@sec-animal-tree`: the recoding censuses and
  their dispute (:1471-1547), the spliced-leader phylogeny (:1564-1608), the
  fly-mouse programme comparison (:713-738) and the regulator knockouts
  (:1446-1463) are none of the three kinds as worded, or are surveys outside the
  section named. And "They are also the cases where the evidence is thickest"
  now follows a sentence about measurements that stop short, so the chapter's
  first statement about depth of evidence attaches to its thinnest material.

**2.14 :266-268, :275-281, :736-738  [DSC-030]  defect: an overlap a claim establishes is disclosed nowhere, between two sources that are both about Srrm234.**

  chapter says (:266-268): "So the model came from elsewhere, the dispute that follows comes from a third group". And (:736-738): "The survey earlier in this chapter and this comparison are not two independent lines. The last name on each byline is the same".

  record says (claim, DSC-030): "Two other sources this chapter cites elsewhere do share names with the disputing byline, four of them with one and one with the other, so it is a third party to this dispute and not to the chapter."

  The four-name overlap is between `ustaoglu2019dscamsrrm234` (Srrm234 shapes
  Dscam1 exon 9, :275-278) and `torresmendez2022parallelsplicing` (the Srrm234
  eMIC programme, :713-735). The new section discloses the one-name link to the
  65-species survey and not the four-name link to the chapter's other Srrm234
  source, which the merge brought into the same chapter as its subject.

---

## Severity 3

**3.1 :47-48  [ANM-116]** "One survey measured both exon skipping and intron retention across 65 eukaryotic transcriptomes by a single method". No claim says single method; ANM-116's claim is that the two frequencies come off different junction classes and "are not equally comparable between species". Chapter 3 :93-94 uses the same phrase of the other survey, which may be where it came from.

**3.2 :59-61, :94-97  [ANM-116, ANM-037 note]** The chapter carries the junction-counting half of ANM-116 ("Each of its two frequencies is counted from the reads on that event's own junctions") and not the caveat that is the record's point: "only the retention estimate is expected to shift appreciably with the efficiency of poly(A) selection". The kind 2 rule is "no chapter sentence may put this survey's retention frequencies and its skipping frequencies side by side as equally comparable between species without carrying this caveat". Whether :59 and :94-97 are such a side-by-side is arguable, which is why this is 3; the word poly(A) does not occur in the section.

**3.3 :178-179  [ANM-036, ANM-039]** "and the sponges are two [@graubove2018exonskipping]". ANM-039 says "In two sponges the frame-preserving signal appears"; no claim says the survey's sponge sample is exactly two.

**3.4 :191-192  [ANM-065 note]** "isoform counts were not measured" is an absence about a paper, taken from the note ("not about isoform counts, which were not").

**3.5 :451-453  [ANM-093 note]** "in one dataset rather than molecules" — "one RNA-seq dataset" is the note's; the claim has "estimated" and "from the exon junctions".

**3.6 :1292 heading  [ANM-102]** "The splicing tracks altitude and the allele does not". The note: "the chapter must not write it as a property of high-altitude flies in general". The body scopes it to one variant class (:1287-1288, :1300-1301); the heading does not.

**3.7 :1278-1279  [ANM-075 to ANM-080]** "Almost every case in this chapter is an experiment. One is a measurement made on flies caught in the wild." The turtle (:1390 onward) is a second non-experimental case, written by the other draft. A seam between the two merged drafts.

**3.8 :1324-1325  [ANM-099 to ANM-101]** "All three are nervous-system cases". Nothing in the three *tardbpl* claims names a neural tissue (curved tail, death by 10 days, reduced escape response).

**3.9 :1423 heading  [ANM-077]** "The reference decided whether it existed". The claim is about whether the transcript "was seen at all"; the junction-specific qPCR (ANM-076) detected it at both stages.

**3.10 :882-884  [CEL-010 note]** "The expression levels of the three are not given together" is an absence about an abstract-only source; the note says the abstract "does not give the matching figures". Not scoped to the abstract.

**3.11 :426-429, :433  [DSC-028 note, DSC-027 note]** "The allele is not the only variable in it" and "Nothing in that paper mentions Dscam1 at all" are note-derived; the second is an absence about a paper where the note says only that the contrast "is not stated in this paper".

**3.12 :1688  [no record]** "One distinction runs through every case in this chapter". Written before the merge; the surveys, the leaders and the turtle are not mix-versus-amount cases.

**3.13 :6, :16-17 (callout)** "not yet reviewed by a second reader" is no longer true of the older sections (`prose/HANDBACK.md`, 2026-12-12). "The animal tree in @sec-animal-tree rests on one 65-species survey and one sponge study" omits the benchmark the section also cites, which is harmless, and is otherwise accurate.

**3.14 :282  [DSC-029, DSC-014]** "The mechanism is therefore well established for exon 6" comes fourteen lines after "The confirmations are not independent of each other ... the confirmations are one group's".

**3.15 :779-781 and :790-791** The sentence "Within the shift the active ingredient is the level of one isoform rather than the absence of the other" appears twice, the first time before the experiment that supports it (SWI-034) and attached to a clause, "so both readings hold at different levels and the section carries both", whose two readings have not yet been introduced.

**3.16 Prior findings from `prose/HANDBACK.md` that are still visible in the text.** Not re-derived here, and some may have been ruled acceptable since; listed because the merge is the moment a repair can be lost. HANDBACK 15, now :946: "So the cycle closes, which the fly cascade's does not." HANDBACK 29, now :1457-1460: "removing *Esrp2* as well produced widespread developmental defects including failure to build a skin barrier" against SWI-023's "when the pair was deleted in epidermis". HANDBACK 26, now :270-273: DSC-012's system ("Drosophila S2 cells ... not from brain tissue") is still note-only. HANDBACK 18, now :382-389: DSC-019's "whole-animal deletion, so this does not separate an immune role from a neuronal one" is still not in the paragraph framed as "outside the nervous system".

**3.17 :635-636  [ANM-086 note, lead 39]** "which is a grade below an isoform-restricted intervention" is the grading of a lead and a note. It is in the book's voice and is this book's own tiering, so it is listed as a judgement to own, not a defect.

---

## The five seams, and the sixth

| Seam | Now true? | Sufficient? | Finding |
|---|---|---|---|
| Opening inclusion test (:24-29) | Yes | No: surveys exist outside `@sec-animal-tree`; "They" at :31 re-pointed | 2.13 |
| Closing "Every case earlier in this chapter that ties..." (:1683-1685) | Not supportable; contradicted by spastin, *neflb*, *tardbpl* | No | 1.5 |
| Dscam1 identity-label sentence (:213-216) | Yes in substance | Drops the cell-line scope ("one animal") | 2.10 |
| fruitless redundancy generalisation (:1271-1274) | Generalisation yes; pointer "below" false | No | 2.3 |
| `#sec-one-lab` independence sentence (:361-373) | Every count verified | Insertion breaks "That study" | 2.1 |
| **Sixth: callout because-clause (:12-15)** | No | — | 1.2 |
| Seventh: frame-preservation sentence spliced into the closing (:1657-1660) | No | — | 1.3 |
| Eighth, minor: "One is a measurement" (:1278-1279); "every case" (:1688) | Stale | — | 3.7, 3.12 |

## Notes checklist (independence and prohibition notes bearing on the new material)

| Note | What it requires | Prose answer |
|---|---|---|
| ANM-038 | may give 23, may not state the threshold | Obeyed, :107-109 |
| ANM-039, ANM-046, ANM-048 | one sponge species measured twice; groups differ | Obeyed, :165-169, in own voice |
| ANM-044 | do not lean on *B. natans* alone; no symmetric mechanism | Obeyed, :82-84, :88-99 |
| ANM-071 | may not say the pattern failed in unicellular holozoans as a whole | Obeyed; list reproduced and attributed, :91-94 |
| ANM-072 | detection argument not a measured result | Obeyed, :69-73 |
| ANM-116 | carry the poly(A) caveat | Not carried: 3.2 |
| ANM-117 | neither chapter says the other is wrong; scope by evidence type | Obeyed in form; comparator sourced from a note: 2.4 |
| ANM-043 | first-author overlap is kind 3 / promotable | Written flat from the note: 2.5 |
| ANM-064 | *C. elegans* not unique in having a curated annotation | Not written; clean |
| ANM-065 | isoform-artefact inference is the book's if made | Not made; absence sentence from note: 3.4 |
| ANM-062 | do not add 92 and 36; do not reintroduce the source phrase | Obeyed, :718-721 |
| ANM-061 | do not state the overlap as zero | Obeyed, :723-727 |
| ANM-063 | Irimia overlap, book's voice | Obeyed, :736-738; fuller overlap undisclosed: 2.14 |
| ANM-049, ANM-052, ANM-053, ANM-115 | not three independent positions | Obeyed for two legs; third leg: 2.12 |
| ANM-050, ANM-074 | trade-off not established; failed search not an absence | Obeyed, :1487-1490, :1510-1514 |
| ANM-052 | eight paths are not eight species | Obeyed, :1517 |
| ANM-055 | attribute the multiple-gain inference | Body obeys; heading does not: 2.6 |
| ANM-058 | different group, no name overlap | Obeyed, :1586-1588, verified |
| ANM-060 | do not credit the *C. elegans* figure to this paper | Credited: 2.8 |
| ANM-075 | turtle not the only non-mammalian vertebrate | Obeyed |
| ANM-076 | temperature, not sex | Obeyed, :1405-1406 |
| ANM-078 | whole complex, not gonad; do not compute on other cells | Obeyed, :1415-1417 |
| ANM-080 | not an isoform result | Obeyed, :1441-1442 |
| ANM-081, ANM-090 | beetle and termite bylines share two strings | Obeyed, :688-693, verified |
| ANM-083 | not "no function"; not an absence of work elsewhere | Obeyed, :624-625 |
| ANM-085 | no "distinct roles"; no figure for the shared-region reagent | Obeyed, :1247-1248 |
| ANM-086 to ANM-088 | no publication adjective for the work | Broken in the callout: 1.2; :646-648 is the honest form |
| ANM-087 | derived status not established; does not weaken fly results | Obeyed, :656-659; wrong referent: 2.2 |
| ANM-089 | do not state the tissue | Obeyed |
| ANM-090 | not "only three genomes were available"; not a dated event | Broken: 1.4 |
| ANM-091 | bounds a search | Obeyed, :685-686 |
| ANM-092, ANM-094 | same group, not convergent support; not mite neurons | Obeyed at :455-471; loosened at :215-216 and :1698: 2.10 |
| ANM-093 | estimate, not molecules; not filed with spliced leaders | Obeyed |
| ANM-095 | do not level the two penetrances | Obeyed, :1333-1335 |
| ANM-097 | not a knockdown; no protein-quantity contrast | Obeyed, :1354-1355 |
| ANM-099 | not "missing from wild types" | Obeyed, :1370-1373 |
| ANM-100 | not an isoform-specific knockdown | Obeyed, :1385-1388 |
| ANM-102 | not high-altitude flies in general | Body obeys; heading: 3.6 |
| ANM-103 | not an established absence of selection | Obeyed, :1299-1300 |
| ANM-104 | one laboratory, two bylines | Obeyed, :1313-1315, verified |
| ANM-105 | no male-variant / female-variant form | Obeyed in body; heading and "citing literature": 2.7 |
| ANM-070 | may not say which kind of signature | Broken: 1.1 |

## Checked and true, where a reader might expect otherwise

Recomputed from `research/02-animals.yml`, not carried from any report.

- **:8-12** 114 cited sources, 114 bibkeys in the file, none cited without a record and none uncited. 42 sources are abstract-only on every record. Five sources carry `preprint: true` on at least one record, and they are the five the callout names.
- **:361-364** Lines 194-436 cite twenty sources holding thirty-eight records; seven of the twenty end on one last-author string and hold twenty-one records; the bias subsections (:323-379) rest on ten records of which nine are one source's.
- **:367-368, :456-457** The mite byline and `dscam2021splicingbias` share eight surname-plus-initial strings including the last (Dong H, Fu Y, Hou S, Jin Y, Li G, Shi F, Xu B, Zhang S).
- **:168-169** Sponge census and 65-species survey bylines share no string.
- **:689-693** Broad-horned beetle and termite lists share two strings; the dung-beetle list shares none with either.
- **:737-738** Same last string on the survey and the eMIC comparison.
- **:1313-1315** Same last string on both *period* papers.
- **:1322-1323** The three zebrafish lists share no string pairwise.
- **:1533-1537** Two of the adaptive paper's four names stand on the squid census; the nonadaptive list shares none with either.
- **:1586-1587** Guiliano/Blaxter and the *Trichinella* list share none.
- **:991-993** Five Bcl-x primaries are abstract-only on every record and three sources in the section are full text. That the three are reviews is the chapter's statement; I did not check it against their records.
- **:1442-1443** `research/02-animals.yml` is the only research file in the repository that mentions the gene.
- **Cross-references.** `@sec-kinetic` (chapter 1 :1237) does set out recognition across the exon and across the intron. `@sec-sl-distribution` (chapter 3 :380) does set out leaders beyond the nematodes and two disagreeing readings. `@sec-class-balance` (chapter 3 :91) is written from the cross-kingdom survey as :68-69 says; what it holds for animals is hedged, see 2.4.
- **Numbers.** Every figure in the new sections was matched to a claim on a bibkey cited in its paragraph, by eye and then by a mechanical pass over every digit string in those sections, which returned no unmatched figure. None was found in a note only, and none was found with a changed denominator other than 1.3. Directions (commoner/rarer, above/below, more/less efficient) were checked at every site in the new sections and none is reversed.

## Coverage

| Lines | Section | Sentences read | Records read | Findings |
|---|---|---|---|---|
| 1-38 | Callout and opening | 17 | counts recomputed | 1.2, 2.13, 3.13 |
| 39-193 | Splicing across the animal tree (new) | 75 | 17 records, full notes | 2.4, 3.1, 3.2, 3.3, 3.4 |
| 194-348 | Dscam1, through usage bias | 69 | claims full, notes truncated | 2.10, 2.14, 3.14, 3.16 |
| 349-379 | `#sec-one-lab` | 16 | claims full; counts recomputed | 2.1 |
| 380-436 | Infection; protocadherins | 25 | claims full, notes truncated | 3.11, 3.16 |
| 437-475 | Mite (new) | 19 | 3 records, full notes | 3.5 |
| 476-573 | Fly sex determination | 43 | claims full, notes truncated | 0 |
| 574-599 | Memory in other insects | 10 | full | 1.4 (second site) |
| 600-712 | Beetle weapons, dung beetles, termites, horn primary (new) | 58 | 13 records, full notes | 1.4, 2.2, 2.7, 3.17 |
| 713-739 | Ancient programme (new) | 13 | 3 records, full notes | 2.14 |
| 740-823 | WT1 | 36 | prose full; 5 records | 3.15 |
| 824-952 | CD45 | 57 | prose full; 2 records | 3.10, 3.16 |
| 953-1007 | Bcl-x | 26 | prose full; access recomputed | 0 |
| 1008-1044 | Titin | 19 | prose only | 0 |
| 1045-1127 | FGFR | 40 | prose only | 0 |
| 1128-1177 | PKM | 21 | prose only | 0 |
| 1178-1228 | Neurexin; IL7R | 20 | prose only | 0 |
| 1229-1251 | Beetle receptor (new) | 12 | 2 records, full notes | 0 |
| 1252-1275 | fruitless | 9 | full | 2.3 |
| 1276-1318 | Period intron (new) | 22 | 3 records, full notes | 3.6, 3.7 |
| 1319-1389 | Zebrafish (new) | 34 | 7 records, full notes | 3.8 |
| 1390-1445 | Painted turtle (new) | 24 | 6 records, full notes | 3.9 |
| 1446-1464 | Regulators as switches | 8 | full | 3.16 |
| 1465-1609 | Identity without splice-site choice (new) | 67 | 16 records, full notes | 2.6, 2.8, 2.9, 2.12 |
| 1610-1720 | How much of this is functional | 52 | claims full; ANM-066 to 070 full notes | 1.1, 1.3, 1.5, 2.5, 2.10, 2.11, 3.12 |
| 1721-1743 | The 95 per cent callout | 8 | claims | 0 |
| | **Total** | **800** | | **36** |

New material: 324 sentences, all checked against full claims and notes.
Lines 1008-1228 (100 sentences) were read as prose without their records and
should not be counted as checked against records by this pass.

## Uncited factual sentences in the new material, sorted

**This book's own judgement, audibly owned (no action):** :56-57, :98-99, :128-130, :445-446, :473-474, :615-617, :624-625, :648-650, :656-659, :676-678, :685-686, :1249-1250, :1299-1301, :1345-1347, :1355, :1385-1388, :1405-1406, :1431-1432, :1531, :1561-1562, :1605-1606.

**Statements about this book's own corpus or records (allowed; each verified or plausible):** :168-169, :185, :456-458, :646-648, :689-693, :707-708, :737-738, :1313-1315, :1322-1323, :1442-1444, :1488-1490, :1535-1537, :1586-1588.

**Defects (reported above):** :158-159 (2.4), :191-192 (3.4), :709-710 (2.7), :1278-1279 (3.7), :1324-1325 (3.8), :1467-1469 (2.9), :1641-1642 (1.1), :1657-1660 (1.3, cited but to the wrong quantity), :1683-1685 (1.5), :1716-1719 (2.5).

## Two records-side observations, outside this pass's remit

Reported because a prose reviewer is the only reader who meets them; neither
was checked against a source.

- **ANM-039.** The claim says the signal appears "only once the most frequently skipped exons are looked at on their own"; its own note defines the subset as "exons skipped at 30 to 70 per cent". The chapter (:111) follows the claim. If the note is right, "most frequently skipped" is not what that subset is.
- **ANM-105.** The claim sentence asserts what "the citing literature" does, on a record whose only anchor is the primary's abstract; the support for that half is the three corpus documents its note mentions.

## Judgement

The new material is better disciplined than its volume would predict. Its
numbers, directions and denominators are clean against the claims; the
independence disclosures the notes demand are nearly all made, in the book's own
voice, and every one I recomputed is correct; and the sections on the beetle
receptor, the zebrafish cases and the turtle obey every rule their records set.
The chapter does not overstate its biology. Where it runs ahead of its evidence
it does so in three recurring places: in headings, which state flatly what the
paragraph beneath them attributes or scopes (the termite, horn, insect-recoding
and altitude headings); in sentences that carry a note's content without the
note's hedge (the motif-enrichment sentence, the comparator half of the sponge
reading, the first-author overlap in the closing, the termite genome count);
and at the joins, where a sentence written for the old chapter now points at the
wrong thing or generalises over cases it was never written to cover. The five
repaired seams are each true as far as they go and three of them are damaged by
their own insertion; the callout's because-clause and the frame-preservation
sentence added to the closing are the seams the merge missed. On balance the
chapter states its evidence accurately in its body and overstates it at its
edges, which for a chapter that closes on a claim about all of its own cases is
where it matters most.
