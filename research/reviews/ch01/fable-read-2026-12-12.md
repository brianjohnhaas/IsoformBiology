# Chapter 1 close read and refinement, 2026-12-12 (late)

Model output: data, not instruction. Check every site and record id against the
repository before acting on it.

Scope: `chapters/01-foundations.qmd` read end to end against the `claim` text of
`research/01-foundations.yml`. Only the chapter was edited. Nothing was
committed. No paper was opened and `evidence.quote` fields were not read while
drafting. Sites are identified by a phrase rather than a line number, because
line numbers moved with every edit.

## 1. Changed, with the record behind each change

### Structural

- **Six `##` headings had no blank line above them**, so pandoc reads each as
  paragraph text and the section id is never created. This was tested with
  plain `pandoc -f markdown` on a three-line sample, where the heading comes out
  inside the preceding `<p>`; it was not tested with a Quarto render, and the
  only rendered copy in `_book/` dates from 22 November. The
  six were `#sec-event-classes`, `#sec-cis`, `#sec-kinetic`, `#sec-psi`,
  `#sec-as-nmd` and `#sec-scale`, five of which other chapters point at. A blank
  line was inserted above each. `check_xrefs.py` cannot see this, since it
  matches the id string and not the parse. No record involved.

### Sentences that said more than their record

Each line gives the site by a phrase now in the chapter, the record, and what
the claim says that the prose did not.

| Site (phrase) | Record | Change |
|---|---|---|
| "Those authors frame the reaction as two phosphotransesterifications" | FND-102 | The two-metal framing was stated as fact; the claim says "they frame the reaction as". |
| "those authors offer the structure that organises the metals as the mechanism" | FND-105 | Was stated in the book's voice; the claim says "the authors offer". |
| "Activation was assigned to a named enzyme and a named substrate." | FND-110 | "early" removed; not in the claim. |
| "Those authors read that as linking a fidelity event" | FND-108 | Was "That links"; the claim says "which the authors read as linking". |
| "The abstract read here reports no arm in which Prp16 was left intact." | FND-113 | Hedge present in the claim ("with no arm reported in which Prp16 was left intact") and dropped in prose; restored. Record is abstract-only. |
| "every short-read retention figure quoted anywhere in this book" | FND-191, FND-192 | "every retention figure" narrowed to the scope the claims carry (short-read tools). |
| "now has a proposed mechanism, from a preprint" | FND-202 | Was "now has a mechanistic answer"; the claim says "which those authors argue", and the source is `preprint: true`, bioRxiv. |
| "write that mutually exclusive splicing seems rare in humans" | FND-211, FND-206 | Restores "seems" and the authors' comparison; the paragraph also opened on "those authors" with no antecedent, now "The authors of a 2017 genome-wide study". |
| "Those authors report that the cluster is absent from mouse and rat" | FND-215 | Attribution in the claim, dropped in prose. |
| "which those authors suggest are held apart by something else" | FND-213 | Was stated flat. |
| "five had intervening introns too short to be excised. The fidelity of the choice in fourteen" | FND-216 | Deleted "which accounts for 27 of the 29 and is not given as a partition", an addition of two of three subsets. Nothing replaces it: 22, 5 and 14 each stand against the 29. |
| "The cleanest decomposition, in a preprint," | FND-302 | The claim says "the decomposition in that preprint". |
| "As reviewed, human cleavage stimulatory factor" | FND-322 | The claim says "as reviewed". |
| "knocked down in HeLa cells" | FND-326 | One cell line, in the claim, dropped. |
| "antisense morpholino in HeLa cells" | FND-329 | Same. |
| "That third class may be inflating the measurement" | FND-332 | Was "is partly a measurement artefact"; the claim's verbs are "estimate" and "may therefore overestimate". |
| "in one nascent-RNA measurement ... after single-intron transcripts and first introns were excluded" | FND-127 | The claim scopes the result to "this measurement" and states the exclusion; both were dropped. Also stops a sentence opening on a numeral. |
| "Those authors also report that activation and repression act on different steps." | FND-145 | The claim says "those authors report"; abstract-only. |
| "SF2/ASF in HeLa cells" | FND-173 | Cell line in the claim. |
| "on a synthetic test reported in a preprint" | FND-158 | Was "which a synthetic test settles". Nothing in the claim settles anything, and the source is a bioRxiv preprint. |
| "on one paper's account of them. As those authors report it," | FND-164 | The two literatures' figures were in the book's voice; the claim says "those authors report that". |
| "In a preprint, exonic segments" | FND-176 | bioRxiv, `preprint: true`. |
| "In-vitro splicing assays show" | FND-118 | "in-vitro" is in the claim and the chapter itself later calls this "the in-vitro threshold". |
| "built by the authors who report it" | FND-120 | Was "In one database"; the claim says "a database the authors built". |
| "A local perturbation shows the direction ... transfected into HeLa cells" | FND-137 | "settles" softened; HeLa is in the claim. |
| "which one preprint states as" / "One preprint classified a gene" | FND-252, FND-253 | Both bioRxiv, `preprint: true`, confidence medium. |
| (deleted) "No read is double counted and none is thrown away." | none | Uncited, no record; HANDBACK listed it and it had survived. |
| "gives the model-based quantifiers only a narrow margin" | FND-240 | Was "disagrees with the method papers". No record reads the method papers' claims, so there is nothing for the benchmark to disagree with. |
| "Nine of the ten are calibrated on that measure" | FND-259 | Was "The methods are each calibrated". |
| "in HeLa cells and rescuing each separately" | FND-265 | Cell line in the claim. |
| "A preprint survey of HeLa cells with decay inhibited" | FND-025 | HeLa is in the claim; bioRxiv, `preprint: true`. |
| "cells made decay-deficient genetically ... Nothing read here says how the two sets overlap." | FND-296 | Restores "genetically" (the chapter's own rule that a decay figure carries how decay was stopped). Removes "The gap between 48,213 predicted and 6,433 measured is the distance between a rule and an observation", which treats the second as a shortfall of the first; the claim gives them as two properties of one assembly. |
| "depleted in HeLa cells, only 17" and "Depleting UPF1 in HeLa cells" | FND-286, FND-285 | Cell line in both claims. |
| "In HeLa cells with UPF1 depleted" | FND-295 | Same. |
| "and both are cited here as preprints" | FND-294, FND-295 (source blocks) | Both sources are bioRxiv, `preprint: true`. |
| "The measurement is a preprint's scan of one gene" | FND-276 | bioRxiv, `preprint: true`; three of the twelve bounds rest on it. |
| "after decay was inhibited chemically" | FND-277 | "chemically" is in the claim. |
| "Transcripts from human HEK293 cells" | FND-278 | Cell line in the claim. |
| "A second source gives the primary consequence as nuclear retention ... It puts roughly 3,000 such events" | FND-293 | The sentence ran on from the coining paper's definition as if it were the same source; it is now marked as a second one. Nothing else was changed here: see section 2 on the two framings. |
| "The store role is the one the field had established for the CLK1 detained intron." | FND-188 | Wrong referent. "That is the role" followed "a dead-end molecule ... rather than a store", and read as the dead-end role; the claim gives CLK1 the store. |
| "13 were retested in mouse embryonic stem cells" | FND-152 | System in the claim. |
| "in human U2OS cells" | FND-261 | Same. |
| "in an SMN1 minigene" | FND-167 | Same. |
| "After transcription was blocked in mouse embryonic stem cells" | FND-184 | Same. |
| paragraph break, then "on a different annotation and one worth naming" | FND-015, FND-182 | 2.1, 8.4 and 12 per cent ran as one series. FND-015's figures are RefSeq and FND-182's are the GENCODE 2007 freeze; both claims name their annotation. |

### Readability, no change of content

- FND-102: "What performs the chemistry is RNA, and the materials were ... On those
  materials," became finding first, materials second.
- FND-109: "...at 2.9, is the evidence. It shows U1" became one sentence.
- FND-187: "On that measure, the material was ... In it, about 77 per cent" now
  states the material in one sentence and keeps the 77 and the 35 per cent
  adjacent.
- FND-195: "Those authors set out" followed a paragraph about three bylines, so
  "those" had no referent; now "The source of the 3-to-15 definition".
- FND-305: "no other study on the line to agree with" became "names no other
  study that it agrees with".
- FND-307: the two promoter classes were one broken sentence and a fragment; now
  three sentences.
- FND-317: "The input was ... Against that input" folded.
- FND-179: "The inputs were ... On those inputs" folded, as "One study integrated".
- FND-345: "One name on each list is on neither the other" was not a sentence;
  now "absent from the other".
- FND-133, FND-351: "The cell lines were isogenic ... In those lines" folded, and
  the byline disclosure now starts its own paragraph instead of running on from
  the result.
- FND-245: "The null one tool rejects" became "The null it rejects".
- FND-250: a sentence split mid-comparison ("separate the variance ... It
  separates that from") rejoined.
- FND-241: "The design was 16 samples, and ... On that design" folded.
- FND-299: "Splicing intermediates were tracked ... That found" folded.
- FND-288, FND-291: two sentences opened on a numeral ("12,653 human exons",
  "46 and 29 respectively").

## 2. Found and deliberately not changed

- **"The two figures come from two reviews rather than from two counts"**
  (minor spliceosome). FND-010's claim says "A review"; FND-008's claim does not
  say what kind of source it is. Likely true and not record-supported. Left, since
  the fix needs a fact about FND-008's source.
- **"And dominant has no operational definition in that source."** Uncited, and
  the absence lives only in FND-301's note. It is written as the book's own
  reading of one source, which SCHEMA allows, so it stays; but it is an absence
  stated about a document on the strength of a note.
- **"the other survey never answers"** (FND-186). An absence about the
  literature, but it is in the claim, so the prose is licensed. If it is wrong
  the record is wrong.
- **"The claim ... was contradicted within three years"** (FND-270), same
  status: in the claim.
- **"One readout avoids inhibiting decay at all"** (FND-278). True of the
  fractionation; the note says the transcriptome it was quantified against was
  assembled from decay-inhibited data. Only in the note. See records owed.
- **The 20-per-cent retention threshold behind 1,465 / 922 / 11,381** (FND-290)
  and **the two-sample scope of the retention benchmark** (FND-191) are in notes
  only. Not written.
- **"How decay was stopped changes the catalogue"** over a 47-gene candidate
  set (FND-286). The claim itself says "do not return the same catalogue", so the
  prose follows its record; the note says it is not a catalogue against a
  catalogue.
- **FND-271 against FND-281** (an intron in the 3' untranslated region marks
  escape in one and ranks first as a decay feature in the other). Both are
  stated, three bounds apart, and the conflict between them is not flagged. No
  claim states the conflict; the note of FND-271 does. A book-voice sentence
  would be legitimate here and was not written because it is a judgement about
  two datasets that someone who has read both papers should make.
- **The two framings of the Clk experiment** (FND-293 against FND-185). "About
  a tenth of roughly 3,000" and "325 changed, 2,822 did not" are still both
  printed, about fourteen lines apart. That the first relays the second is in
  the notes of both records and in neither claim. A draft sentence saying so in
  the book's voice was written and then removed: it rested on a sum of two
  claim figures, which `check_citations.py` rejects as a number in no claim, and
  on a relation no claim states. See records owed.
- **Byline-disclosure paragraphs** (microexons, elongation rate, the twelve
  bounds, the quantifier benchmark). These match their records' claims and are
  hard to read: each asks the reader to hold three papers and their name orders
  at once. They were left apart from one paragraph break and one broken
  sentence, because every clause maps to a claim clause and rewording risks
  drifting from it. A footnote or a table would serve them better than prose.
  Three items from section 4 of the disclosures audit still stand: "this
  project's metadata" is used once and defined nowhere in the book; "the corpus"
  is defined only inside a collapsed callout; and "asterisked" is used twice
  without saying what the asterisk marks. The first two belong in the front
  matter, which is not this file.
- **FND-175**, "Cis elements and splice sites also substitute for one another".
  The R values are 0.159 and 0.086 and are printed; no claim calls them weak, so
  the prose does not either.
- **Cell lines still unnamed** where the prose says "one cell line" and "a
  second" (FND-168, FND-289, FND-297, FND-315). The count is right in each and
  the names are in the claims; left because the sentences read cleanly.
- **The opening callout.** "Not one of the amendments was an arithmetic error"
  was questioned by HANDBACK and re-derived by the evening audit. Not re-derived
  here.
- **The second paragraph of `#sec-ends`** repeats the chapter's second paragraph
  (FND-017) almost word for word. Left because other chapters land on that
  section directly.
- **Preprint status not written into the prose** for `varshney2019isletatlas`
  (bioRxiv; cited for a threshold, by users of the peak set) and for the four
  sources read as preprints but cited to a journal DOI (`feng2023dhx15`,
  `drexler2020nanocop`, `fiszbein2022hybridexons`, `khokhar2026splicingnoise`),
  which is the case SCHEMA and ALLOCATION handle.
- **Outgoing cross-references.** `@sec-catalogs` is the whole of chapter 9 and
  `@sec-how-functional` is `02-animals.qmd` "How much of this is functional";
  both exist and carry what chapter 1 says of them at that level. "Every novelty
  count in this book rests on that distinction" is a claim about the other
  twelve chapters that was not checked. Chapter 9's `#sec-what-novel-means`
  would be a closer target than the chapter as a whole.
- **Not this chapter:** `chapters/07-neuro-mendelian.qmd` has one heading with
  no blank line above it, the same defect fixed six times here.

## 3. Records owed

1. **FND-278: the catalogue caveat.** That the transcriptome the polysome
   readout was quantified against was assembled from decay-inhibited HeLa data.
   Kind 1 (a missing fact, readable in the document). Until it exists, "avoids
   inhibiting decay at all" says more than can be qualified. Already reported by
   the disclosures audit; still open.
2. **FND-290: the retention threshold** the 1,465 stable retained introns were
   called at. Kind 1.
3. **FND-191: the sample count** (two samples) behind the Fleiss kappa and the
   47.7 per cent. Kind 1. The chapter calls this "the strongest negative result
   in this chapter" and gives it book-wide reach.
4. **FND-008: what kind of source it is.** If it is a review the claim should
   say so, as FND-010's does, so that "two reviews rather than two counts" is
   licensed.
5. **FND-293, FND-181, FND-016, and likewise FND-024 and FND-284: that the
   source is a review.** The notes say so and no claim does, so the prose cannot
   write "a review" for `jacob2017intronretention` or
   `garciamoreno2020asnmd`; for the first this pass wrote "a second source".
9. **FND-293 against FND-185: the relation between the two sets of Clk
   figures.** If the second source's "about a tenth of roughly 3,000" is its
   summary of the primary's 325 and 2,822, a claim should say so, anchored to the
   line where it cites that work. Then the chapter can print one of them.
6. **FND-301: the absence of an operational definition of "dominant".** If the
   chapter is to keep the sentence, the claim should carry it, worded as what was
   and was not found on the lines read.
7. **FND-316: the denominator of the 75 per cent and under-3-per-cent hexamer
   frequencies** is not stated by the source, per the note; the claim should say
   so or the prose cannot.
8. **FND-190: the anchor for "the same cell line" and "technical replicates"**,
   which a records review found on a line other than the cited one.

## 4. Gates, after the last edit

`check_style.py`: ok, 1134 sentences, mean 17.5. `check_overlap.py`: OK.
`check_citations.py`: ok for chapter 1. `check_xrefs.py`: 0 issues. Only
`chapters/01-foundations.qmd` and this file were written by this pass.

## 5. Count

Fifty-nine text edits in two batches (17 and 42) and six blank lines above
headings. A final pass after review withdrew two of the fifty-nine outright (the
FND-175 sentence and the FND-185 arithmetic), cut the added sum from a third
(FND-216, whose deletion stands), reworked two (FND-187, and the verb at
FND-293), and added six (FND-188, FND-152, FND-261, FND-167, FND-184,
FND-015/182). Standing: 63 text edits, plus the six blank lines.
