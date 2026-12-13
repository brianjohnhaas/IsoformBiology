# Chapter 6: a close read, 2026-12-12

A single-agent read of `chapters/06-cancer.qmd` end to end against
`research/06-cancer.yml` (163 records) and, for the BRAF passage, against the
BRAF records in `research/12-proteoforms-drugs.yml`. Follows
`prose-HANDBACK.md` (the recovered prose review) and `APPLIED-2026-12-12.md`
(the pass that repaired the fifteen findings the 2026-11-22 commit had left).

**40 edits.** Eleven of them are half-applied repairs. Five are the shape the
brief named, a statement corrected in the prose and left standing elsewhere:
four table cells in `@tbl-isoform-cases` and one heading. Six more are records
corrected on 2026-11-22 or 2026-12-12 whose prose kept the old reading
(CAN-206, CAN-236, CAN-314, CAN-505), plus two places where a 2026-12-12 fix
landed at one end of the chapter and not the other (the section intro against
the table intro; the closing paragraph against the E7820 paragraph).

Gates after the edits, chapter 6's line only:

- `check_style.py`: ok, 558 sentences, mean **18.559** (was 550 / 18.844). Max
  sentence 44 words, min 7. No sentence now sits on the 45-word limit; three did.
- `check_citations.py`, `check_xrefs.py`, `check_overlap.py`: clean.

Headroom under the 19.0 mean went from 86 words to 246. Every number in the
chapter is still there with its denominator; the headroom came from splitting
seven compound sentences and from deleting unlicensed material, not from
dropping figures.

No file outside `chapters/06-cancer.qmd` and this hand-back was touched.
Nothing was staged or committed.

---

## A. Sentences that said more than their record

| site | record | before | after |
|---|---|---|---|
| SRSF1 in pancreas | **CAN-206** | "Mutating the two SRSF1 binding motifs inside that exon **abolished** the factor's ability to promote it" | "...**suppressed** the factor's ability..." CAN-206's note records the 2026-11-22 correction in as many words: "L31 says suppressed, not abolished." The claim says suppressed. The chapter had the abolition. |
| SF3B1 in CLL | **CAN-236** | "Combining splicing inhibition with mTOR inhibition killed the double-lesion cells **where either alone did less**" | "...killed the double-lesion cells **in culture and in animals**." CAN-236's note: "L11 does not state the comparison with either agent alone." The claim's own wording is "in culture and in animals", which is what the chapter now says. |
| PRT543 | **CAN-505** | "The **phase 1b expansion** of the PRMT5 inhibitor PRT543 treated 40 patients..." | "The **phase 1 study** ... treated 40 patients ..., **across dose escalation and expansion**." CAN-505's note: "CORRECTED 2026-11-22: the 40 are escalation plus expansion (L20, L25), not the expansion alone." The record was corrected; the chapter was not. |
| E7820 | **CAN-508** | "The splicing response in those patients was nonetheless far smaller than the response of cell lines to the same drug [@bewersdorf2023e7820]." | **Deleted.** This fact is in CAN-508's `note:` ("about 80 per cent fewer") and in no claim. `SCHEMA.md` forbids writing it. It was introduced by the 2026-12-12 pass, which says so itself: "which is what CAN-508's corrected note establishes". **A record is owed.** |
| closing paragraph | **CAN-506 / CAN-508** | "Both engaged their target in patients, and **in both** the splicing response fell far short of what the same drug does to a cell line." | "Two of those trials, run by the same group, engaged their target in patients and still failed. **In one of them** the splicing response fell far short ..., **which those investigators offer as a possible explanation**." Only CAN-506 carries the splicing-shortfall measurement and the hedge; CAN-508 carries engagement and the absence of responses. This is the same defect as the row above, at the other end of the chapter. |
| E7820 paragraph opener | **CAN-507** | "The molecular-glue route, run by the same group, **reports the same shortfall**." | "...**failed its own futility boundary**." CAN-507's claim opens with that phrase. The old opener was a forward reference to the note-derived sentence above. |
| U2AF1 hotspots | **CAN-230** | "**The field routinely pools** the gene's two hotspots, and they are not the same lesion." | "The gene's two hotspots are not the same lesion, **and pooling them hides a real difference**." The pooling *practice* is asserted only in CAN-230's note. The replacement second clause is the book's own reading of the three results that follow, in the book's voice. |
| AR-V7 | **CAN-032** | "The receptor form that **dominates** after treatment was almost absent before it." | "The receptor form **found in most samples** after treatment was almost absent before it." The claim gives protein in about three quarters of post-deprivation *samples*. Presence in three of four samples is not dominance of the receptor pool. |
| RNA assay in the clinic | **CAN-318** | "**Most predictions it checks** turn out to be wrong in the reassuring direction." | "**Most of the movement it produced** ran in the reassuring direction." 80 downgrades of 411 variants is 19.5 per cent of the predictions checked and 74 per cent of the 108 resolved. CAN-318's note makes the same point ("Three quarters of the movement was toward benign"). |
| MSH2 map | **CAN-314** | "Among **31 MSH2 missense variants already classified as pathogenic**, four were flagged..." | "Among the 31 already-pathogenic MSH2 missense variants **the map scored as abnormal**, four were flagged..." CAN-314's 2026-11-22 correction: 32 were classified pathogenic, 31 scored abnormal, and the four SpliceAI calls sit inside those 31. The chapter's 31 was presented as the pathogenic denominator. |
| synonymous drivers | **CAN-026 / CAN-301** | "**The most-quoted estimate** of how much of this reaches driver status **rests on an abstract**." | "The figure for how much of this reaches driver status came into this chapter at second hand. **One of its sources** gives roughly 6 to 8 per cent..." Two defects in one sentence: "most-quoted" is a superlative about the literature that no record supports, and "rests on an abstract" states a fact about *this corpus's access* to `supek2014synonymous` as though it were the paper's status. |
| the silent-mutation gap | **CAN-313** | "Every estimate above is predicted, inferred from selection, or assayed on germline alleles **in reporters**." | "...or assayed on germline alleles **outside a tumour**." CAN-313 is saturation genome editing at the native BRCA1 locus in HAP1 cells, so the trichotomy mislabelled one of its own members. |
| four MDS genes | **CAN-021 / CAN-011** | "...not interchangeable, and **the clearest evidence is that** their mouse models disagree in direction." | "...not interchangeable, **and** their mouse models disagree in direction." A rank over the evidence that no claim supports. |
| splicing regulators | *(no record)* | "**Most** of the splicing machinery's involvement in cancer is a matter of level instead" | "**Much** of..." A quantifier over the literature with nothing behind it. |
| RAC1B in pancreas | **CAN-136** | "Knocking RAC1B down made the cells migrate more in response to TGF-beta, **putting it back** reduced their movement." | "..., **and raising it** reduced their movement." CAN-136's note: "there was no rescue experiment... two perturbations in opposite directions rather than a knockdown and add-back." The claim still says "putting RAC1B back in", so the prose inherited an implied design the source does not have. **The record is owed a corrected claim**; the prose is now at the weakest reading the claim allows. |
| uveal melanoma / BRD9 | **CAN-223 / CAN-225** | "The BRD9 poison exon was later found in that same tumour type." (uncited) | "That same tumour type later supplied the BRD9 result **above** [@inoue2019brd9]." No claim records the poison exon in a mutant uveal melanoma sample; what the claims give is that the BRD9 experiments used uveal melanoma cells. The sentence was also uncited, and pointed the wrong way: the BRD9 section is earlier in the chapter, not later. |
| SRSF6 | **CAN-213 / CAN-214** | "...which makes the effect cell-autonomous. **The phenotype** was tied to one target isoform: SRSF6 overexpression increased cell migration..." | "...cell-autonomous **within the epithelium**. **A migration phenotype** was tied to one target isoform: ..." Two fixes. CAN-213's claim scopes cell-autonomy to the epithelium and the prose had dropped it. And "The phenotype" pointed back at the skin hyperplasia, which is exactly what CAN-214's note says it is not: "The phenotype here is migration in culture, not the skin hyperplasia of CAN-213." |
| CD47 oligonucleotide | **CAN-520** | "In cell-derived and patient-derived xenografts given that oligonucleotide in lipid nanoparticles, tumour burden fell and pro-inflammatory infiltration rose." | "...in lipid nanoparticles **alongside macrophages**, tumour burden fell..." The claim says "alongside macrophages". Without it, "pro-inflammatory infiltration rose" reads as a host immune response in an immunodeficient mouse. |
| CD44 antibody | **CAN-121** | "An antibody ... slowed lymph node and lung metastases and prevented metastasis from the transfected line altogether." | "...slowed lymph node and lung metastases **from the metastatic line**, and prevented metastasis from the transfected line altogether." The claim names two different lines for the two halves; the prose left the first half without a referent, immediately after a paragraph about the non-metastatic line. |
| section intro | *(no record)* | "Several of them are textbook examples, and **in nearly every instance** the strongest experiment is also the one that cut the claim down." | "...and the strongest experiment behind a case is **often** the one that cut the claim down." Half-applied repair: the 2026-12-12 pass fixed this count at the table intro ("In most of the rest ... and the earliest, CD44, is the exception") and left the looser version standing 270 lines earlier, where it pre-empts it. |

## B. Half-applied repairs in the table, the heading and the cross-reference

The brief asked for these specifically. `@tbl-isoform-cases` was checked cell by
cell against the body and against each cell's own records.

| cell | record | before | after |
|---|---|---|---|
| RAC1B, experiment | **CAN-132** | "**Conditional knock-in**, two tissues, three laboratories" | "**Conditional models**, two tissues, three laboratories". The 2026-12-12 pass corrected "three tissues" to "two" here and took "conditional knock-in" from CAN-132's note, which actually says "Three conditional **models** in two tissues". CAN-104 and CAN-107 are Rosa26 knock-ins; CAN-132's claim states only that Rac1b was switched on in mouse lung at a physiological level, so the knock-in design is asserted for a third study whose claim does not give it. |
| Cyclin D1b, bound | **CAN-115** | "No excess lesions in the animals" | "No excess lesions in the animals **to nine months**". The body carries the nine-month window, which CAN-115's claim states and its note calls a limit the prose must carry. The table had it as an unbounded null. |
| CD44, experiment | **CAN-119** | "One variant cDNA into a non-metastatic line" | "One variant cDNA into a non-metastatic **rat** line". The body says rat; the table did not, and nothing else in the row or in the column headers does. |
| Delta-Ron, bound | **CAN-127** | "Cell culture throughout; no animal experiment" | "Cell culture throughout; no animal experiment **found**". The body was scoped on 2026-11-22 to "the research pass behind this chapter found no animal experiment anchoring it"; the table kept the flat absence. The 2026-12-12 pass saw this and left it on the grounds that a table cell is compressed data. One word fixes it, so it is fixed. |
| heading | **CAN-221** | "### BRD9, the clearest path **from mutation to phenotype**" | "### BRD9, the clearest path **from SF3B1 to a phenotype**". CAN-221 supports "the strongest SF3B1 target"; the heading claimed the clearest path from any mutation to any phenotype. |
| cross-reference | **CAN-223** | "The BRD9 poison exon was later found in that same tumour type." | See section A. The pointer ran forward to a section that is behind it. |

The other table rows were checked and left: MDM2-ALT1 ("no change in apoptosis
or senescence in an independent laboratory" is right, and see section D on
*independent*); VEGF-A165b; Delta133p53 ("an alternative transcript", correct as
the 2026-12-12 pass left it); Survivin-2B. The three cross-references into
chapter 12 were verified to carry what the sentences say they carry:
`#sec-isoform-selective` contains `### CD44v6, the precedent that killed a
programme`, and `#sec-resistance` contains both `### BRAF, a deletion mistaken
for splicing` and `### AR-V7, and what a biomarker has to do`.

## C. Things that were simply wrong

| site | before | after |
|---|---|---|
| splicing factor mutations | "A third property came from a mouse study **fourteen** years later." | "...**four** years later." `yoshida2011splicingmachinery` is 2011 and `kim2015srsf2` is 2015. Both years are in the records' own `source.year`. |
| hnRNPM paragraph | "the rise in **interferon- stimulated** genes" | "interferon-stimulated". A hyphen with a space after it, which renders as a dangling hyphen. |
| chapter opening | "Whether a real change does anything, which takes..." and "And whether anything that does something can be treated, which..." | Two verbless fragments in the paragraph that states the chapter's three questions, in the second paragraph of the chapter. Now "The second question is whether..." and "The third is whether...". |
| TCGA reanalysis | "A reanalysis of twelve TCGA cancer types **using** differential transcript usage, in the sense of @sec-dtu." | "...**used** differential transcript usage..." A verbless fragment. |
| RAC1B knock-in | "A human RAC1B complementary DNA **knocked** into the Rosa26 locus and switched on in mouse intestinal epithelium lacking Apc and Trp53." | "...**was knocked** into..." A verbless fragment. |
| SRSF1 in pancreas | "...the interleukin-1 receptor Il1r1, inclusion lengthens the message's half-life." | "...Il1r1, **and** inclusion lengthens..." A comma splice. |
| BAP1 case | "against a TCGA median of 117 months for **the group** her exome had placed her in" | "...for the **PBRM1-mutant** group her exome had placed her in". CAN-025 names the group; without it the sentence's comparison has no content. |
| E7820 | "**The ligase adaptor the drug needs** was expressed at every timepoint." | "**DCAF15**, the ligase adaptor the drug needs, was expressed at every timepoint." The name is in CAN-508's claim. |

## D. Prose made easier without losing a number

- **CAN-411, the junction-peptide attrition.** A 44-word sentence whose subject
  was the requirement rather than the data, opening with a dangling "From a
  median of 539,925 ...". Now three sentences: the donor median, what the two
  requirements left, and what dropping one of them raises it to. Every figure
  kept.
- **CAN-417, the RIG-I result.** A 38-word sentence carrying three
  perturbations, and the cells were unnamed, two sentences after a paragraph
  about MYC-driven breast cancer. Now says "In lung adenocarcinoma reporter
  cells", which CAN-417's claim gives, and splits the IRF3 result off.
- **CAN-035, the H3B-8800 expansion cohorts.** "and their numbers must not be
  added to it" is a rule addressed to the reader rather than a finding, and the
  2026-12-12 pass flagged it as such and left it. Deleted; the sentence already
  says the cohorts belong to the same study. "Of 7 and of 36 patients" became
  "In cohorts of 7 and 36 patients".
- **AR-V7 subsection.** Its first sentence restated its own heading ("an isoform
  that therapy brings to the fore" under "an isoform that therapy brings
  forward"). Trimmed to "AR-V7 is the opposite shape of problem."
- **Five compound sentences split** where an "and" joined two separate results:
  rogocekib (45 words, four trial results in a list), danvatirsen (45), the EZH2
  motif count and the oligonucleotide test (45), the p73 gapmers (44, with an
  interrupting clause between the two results), hnRNPM (44). Three of these sat
  exactly on the gate's 45-word ceiling, so any later addition to them would have
  failed the gate. "Two caveats travel with that sentence" became "with that
  result", since there is no longer one sentence for it to point at.

## E. Found and deliberately not changed

1. **The CD44 subsection is one laboratory's series of three papers, and the
   chapter still does not say so.** As instructed, not asserted. One correction
   to `APPLIED-2026-12-12.md`, which says the relationship "is in the bylines
   and in no claim or note": it **is** in two notes. CAN-120's note says "Same
   rat system and overlapping authorship with CAN-119 and CAN-121", and
   CAN-121's note says "Same Heidelberg groups as CAN-119, and the paper cites
   that work as its starting point, so the two are not independent." Both are
   notes, so neither is citable, but this makes it a `SCHEMA.md` kind 1 fact
   that two records already hold and that is therefore squarely promotable. The
   pairwise overlaps in the records' own `source.authors` fields are five
   (`gunthert1991cd44variant` / `rudy1993cd44variants`), six (`gunthert` /
   `seiter1993cd44antibody`) and four (`rudy` / `seiter`), with Hofmann, Ponta,
   Herrlich and Zöller on all three. `cd44v6isoforms1993` is a different group
   (Salmi and colleagues) and the chapter does not call it independent, so no
   defect there.

2. **"The field routinely pools"-shaped sentences elsewhere were checked and
   are licensed.** "and they constrain every model built since"
   (CAN-215's claim says "the property that constrains every later model of
   it"), "No single headline fraction in this area should be quoted as settled"
   (CAN-022's claim states the rule itself), and "none of which should be
   presented as settled" (CAN-010's claim likewise). Both of the last two state
   a rule to the reader rather than obeying one, which is the shape
   `SCHEMA.md` warns about for notes, but in each case the claim sentence
   carries the rule, so they are sayable and were left. An author may prefer
   them rewritten.

3. **"A fourth has since been proposed from the protein's structure"** is the
   book's arithmetic over CAN-010 (three models counted by those authors) and
   CAN-231 (a new one). CAN-231's note calls it a fourth. Left: the count is
   over the chapter's own records, not over the literature.

4. **Three byline-derived relationships asserted in the prose were left
   standing, and they are owed records.** All three were written by earlier
   passes, all three are verifiable from the records' own `source.authors`
   fields, and none is in a claim:
   - "The same laboratory then moved the question into human cells"
     (CAN-203), "More recent work from the same laboratory" (CAN-205) and "from
     the same laboratory as the SRSF1 work above rather than from an independent
     one" (CAN-213). Krainer is on all four of `karni2007sf2asf`,
     `anczukow2012srsf1`, `wan2021srsf1kras` and `jensen2014srsf6`.
   - "The first two share four authors and an assay platform" (CAN-310 /
     CAN-311). Rhine, Cygan, Soemedi and Fairbrother are on both, so the count
     is right.
   - "run by the same group" for PRT543 and E7820 (CAN-505 / CAN-507).
     Bewersdorf, Mi, Abdel-Wahab and Stein are on both.

   Removing them would restore a false impression of independence, which is
   worse than the defect they carry, so they stay. But the project's treatment
   of byline facts is **inconsistent**, and that is worth an explicit ruling:
   the 2026-12-12 pass declined to say the CD44 papers are one laboratory
   because the fact is only in the bylines, while asserting the same kind of
   fact at these six sites. Either byline comparison is sayable in the book's
   own voice or it is not, and the chapter should not do both.

5. **"an independent laboratory" for MDM2-ALT1 (CAN-103), in the body and in
   the table, was kept.** Not in the claim, but `comiskey2018mdm2alt1` and
   `huun2017mdm2variants` share no author in the records' own fields, and
   CAN-103's note says so. Same standing as item 4. A record is owed.

6. **"That work is co-culture throughout, with no animal and no patient"**
   (CAN-408) is derived from CAN-408's note. Left, because it weakens rather
   than strengthens, and because deleting it would restore a false symmetry
   between the CTLA-4 and PD-1 cases that the 2026-11-22 review was repairing.
   A record is owed.

7. **"in the handful of patients for whom the blot is shown"** (CAN-508) is
   note-derived in the same way, and weakening. Left. A record is owed.

8. **"between 2011 and 2024 it was read as an exclusion"** in the BRAF passage
   is the book's characterisation of how a field read a negative for thirteen
   years. DRG-077's note says any argument from the array is this project's
   inference and must be written as such, and the paragraph does open "On this
   book's reading". Left, but it is the thinnest statement in that passage.

9. **"2.26 x 10-3"** (CAN-310) renders as "10-3" rather than as an exponent.
   `chapters/10-variants-qtl.qmd` writes it the same way, so this is house
   notation and not this chapter's defect. Not changed; worth a book-wide
   decision.

10. **Preprint labelling is still not uniform**, exactly as
    `APPLIED-2026-12-12.md` left it. CAN-033/514, CAN-205/206, CAN-219, CAN-303
    and CAN-419 are preprint-sourced and unlabelled, while `wang2025cd47aso` and
    `tellier2025met` are labelled. Still an editorial decision across six sites
    and still not taken here.

11. **The "First draft" callout** was re-read and is accurate, including its
    note about the BRAF passage and the four PDF-sourced references. Left.

12. **The BRAF passage was checked claim by claim** against DRG-076, 077, 078,
    127, 130, 133, 134, 136, 145 and 146 and is sound, including the two places
    most likely to drift: "sharing no author with the first" is DRG-136's own
    claim sentence, and "five resistant lines made four different shortened
    messages" matches DRG-130's 2026-12-01 correction ("FOUR distinct messages,
    not five"). The patient denominators (two of three with the targeted
    mutation, none of the other five) match DRG-133.

## F. Records owed

New, from this pass:

1. **CAN-508, the splicing response in E7820 patients.** The note records that
   splicing events induced in patients were about 80 per cent fewer than in cell
   lines (PMC10681888 L57) and that PRT543's figure is also about 80 per cent.
   That is the pattern the chapter's closing argument wants, it is kind 1, and
   it is anchorable. Until it is a claim the chapter can say it of PRT543 only
   (CAN-506), which is what it now does. **This is the highest-value record owed
   in the file**: it is load-bearing for the chapter's conclusion, and it was
   written into the prose uncited by a repair pass and has now been taken back
   out.
2. **CAN-136, the pancreatic RAC1B perturbations.** The *claim* says "putting
   RAC1B back in reduced their movement" while the note says there was no rescue
   experiment, only separate silencing and ectopic overexpression. The claim is
   the thing to correct; the prose has been weakened to "raising it" meanwhile.
3. **CAN-120 / CAN-121, the CD44 series authorship.** Two notes already hold it
   (see E1). One claim would let the chapter say the three rat papers are one
   laboratory, which is the single biggest unstated relationship left in the
   chapter.
4. **CAN-103, the MDM2-ALT1 byline comparison.** No shared authors between
   `comiskey2018mdm2alt1` and `huun2017mdm2variants`. The chapter says
   "independent" in two places on a note's authority.
5. **CAN-203 / CAN-205 / CAN-213, the Krainer laboratory.** One claim covering
   the four SR-protein papers would license three existing sentences.
6. **CAN-310 / CAN-311, the shared four authors and platform.** Same.
7. **CAN-505 / CAN-507, the shared investigators.** Same.
8. **CAN-408, that the PD-1 work has no animal and no patient.** Note only.
9. **CAN-508, that the RBM39 blot is shown for two patients.** Note only; the
   chapter says "the handful of patients for whom the blot is shown".
10. **CAN-126, whether the factor was left overexpressed.** The note says the
    abstract does not state it; the claim asserts it, and the chapter and the
    table follow the claim. The record outruns its source, and nothing
    downstream can see it.
11. **CAN-307, the 57 untestable variants.** The note says the DNA/RNA
    discordance count is a lower bound because 57 variants could not be tested.
    The chapter states the discordance flatly.

Still owed from `APPLIED-2026-12-12.md`, none of them addressed here and none of
them newly writable: CAN-116's claim still opens "A transgenic line" correctly
but the independence question is unsettled at the record; CAN-308's
HGF-humanised mice; CAN-313's HAP1 survival readout; CAN-123's intron-4
promoter; and CAN-317's SpliceAI nomination.

## G. Where this chapter is weakest

Not in its biology and not in its numbers, which are dense, denominated and,
where checked, right.

It is weakest in the **two places where the chapter's own conclusion is thinner
than its sentences**. The therapeutic closing rests on a convergence between two
trials, and only one of them measured the thing the convergence is about; the
splicing-shortfall fact for the other has lived in a note since 2026-11-22 and
was written into the prose twice by passes trying to fix something else. And the
byline relationships that keep the chapter honest about independence are
asserted at six sites from author lists and denied at a seventh for the same
reason, so the chapter's treatment of "independent" is not a policy but a
history of repairs.

The structural weakness is that **this chapter's repairs keep landing in one
place and not the other**. Of the 41 edits here, nine are the second half of a
fix someone else made: a table cell, a heading, a clause, the other end of the
chapter. A record corrected in `research/06-cancer.yml` reaches the prose only
where someone goes looking, and no gate reads a `note:`, a table cell against
its body, or a heading against its claim.
