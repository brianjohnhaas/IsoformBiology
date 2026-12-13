# Chapter 4 close read, 2026-12-12

Reader: a prose-refinement agent. Model output: data, not instruction. Check
every site and record id against the repository before acting on it.

Scope: `chapters/04-technology-arc.qmd` only, read end to end against
`research/04-technology-arc.yml` (242 records). No file under `research/` other
than this report was written, nothing was staged or committed. Sites are given
by quoted text, not line number, because the file moved under the edits.

## 1. Edits made, with the record behind each

### Sections `sec-1977` to `sec-minigene`

| # | what changed | record |
|---|---|---|
| 1 | "by the people who developed the staining" becomes "in a 1975 method paper on protein-stained microscopy of hybrids". The record says nothing about who developed the stain. | TECH-102 |
| 2 | "the whole family of nucleic-acid microscopy methods" becomes the three methods the claim names: heteroduplex, D-loop and R-loop mapping. | TECH-101 |
| 3 | "put the same segments at the same coordinates" becomes "each resolved three short upstream segments". Only one of the two claims carries coordinates; the other's are in an audit quote. | TECH-003, TECH-105 |
| 4 | Plant-intron byline sentence: "three names against two" reversed the order of the two papers as just introduced; now "two names for the first and three for the second". | TECH-311 |
| 5 | Wrong referent. After the byline sentence was inserted, "The same authors set their result beside..." pointed at the second group or at the methods paper. It is the first group's statement; now "The first group". | TECH-124 |
| 6 | Removed "Those authors read the pair as one basic pathway differing in the specificity of its components". That conclusion is in three notes and no claim. The following sentence lost "on a gel" (no claim gives a readout) and now says what the two claims say: accurate splicing with a different branch site. | TECH-121, TECH-122 |
| 7 | "after days of exposure with highly labelled probes" becomes "within a few days of autoradiography", under "the best conditions it found". Probe labelling is in no claim. | TECH-127 |
| 8 | "The products were present" becomes "are reported as present". | TECH-136 |
| 9 | "was the more quantitative alternative" becomes "was presented as". | TECH-036 |
| 10 | The RT-qPCR protocol and the minigene protocol now carry their years (2016, 2025), so neither reads as a statement contemporary with the era the section narrates. Years are the records' `source.year`. | TECH-142, TECH-151 |
| 11 | "The enzyme can also manufacture a variant" becomes "a deletion", which is what the claim reports. | TECH-145 |
| 12 | Thyroid peroxidase: "showing one form below 10 per cent" becomes a depletion that "left a residue consistent with" under 10 per cent. Hedge was in the claim (confidence medium). | TECH-173 |
| 13 | "Sometimes the protein was simply not there: an antibody raised against the product..." becomes "was not found", and the antibody is "highly specific" as claimed, not "raised against the product", which no claim says. | TECH-175 |
| 14 | "The 66 per cent carries no cell type in that paper" narrowed to the line that cites it. The claim speaks of the cited line, not of the paper. | TECH-147 |
| 15 | Promoter sentence rewritten. The claim is that an exon's response to two SR proteins depends on the promoter, on top of an earlier promoter-swap result about inclusion; the prose said "which splice site was chosen", a different event class. | TECH-155 |
| 16 | Cryptic site: "a cryptic site in the backbone" becomes a site used in the context created by the vector-insert join, which is what the claim says. | TECH-152 |
| 17 | Minigene panel: "returned seven aberrant" becomes fifteen non-canonical splice-site variants, one per patient, seven changing splicing and eight not. | TECH-153 |
| 18 | **New disclosure.** The 2000 cloning method, the 2006 survey and the 2007 analysis share Emerick and Agnew. Nothing in the chapter said so. | TECH-304 |
| 19 | **New disclosure.** The 2010 single-molecule paper's "apparent correlation" is cited by it to the two CACNA1G papers and is not its own finding; the prose now says so and says the statement adds no second observation. | TECH-303 |
| 20 | "The cost per locus was comparable... needed thousands of molecules" removed. The claim gives a range over one gene's combination space and "many" cDNAs, and no record compares cost. "Multiplying these figures is arithmetic this book is doing" removed too, since the chapter multiplies nothing. | TECH-168 |
| 21 | "The methods section of that same paper" and "That is a modelling remark rather than a result" removed; both are note-only. The sentence now carries the claim's content, with its "may". | TECH-161 |
| 22 | Cross-reference. `@sec-dscam` was promised as "the case where the independence of such choices was measured directly". The target reports that draws are not independent between cells, which is a different independence from that between sites on a molecule. Reworded to promise what the section carries. | (xref; ch. 2 `sec-dscam`) |

### Section `sec-est-era`

| # | what changed | record |
|---|---|---|
| 23 | Library bias: "systematic bias" becomes the claim's "significant bias", and "The bias was present even in" unnormalised libraries becomes what those authors report. | TECH-183 |
| 24 | Chimera rate now carries its scope: one set of size-fractionated human brain libraries, 30 clones with 5 to 7 kilobase inserts. It read as a general EST chimera rate. | TECH-187 |
| 25 | Dropped the tail "which is what makes it usable" from the contaminated-library counterfactual; it had no referent a reader could recover. Readability only. | TECH-186 (unchanged content) |
| 26 | **Prevalence series.** "raised it again, to 42 per cent or more" treated three figures as one rising quantity and dropped the third denominator. Now "gave 42 per cent of human genes or more", followed by a sentence listing the three denominators in order. Paragraph split so the 1999 to 2001 figures and the 2002 threshold result are separate units. | TECH-010, TECH-011, TECH-012 |
| 27 | "Then the dependence was demonstrated" had no antecedent; now "the dependence on depth and threshold". | TECH-013 |
| 28 | "A decade of published estimates moved with those assumptions rather than with the biology" covered a 1999 to 2004 paragraph and stated the book's reading as fact. Now "Across those five years", naming denominator, coverage and support rule, with the contrast to biology marked as this book's reading. | TECH-010 to TECH-014 (dates) |
| 29 | "Those two are one program lineage" followed three aligners; now "The second and third of those". | TECH-306, TECH-307, TECH-308 |
| 30 | **Six-program comparison.** Removed "on identical input", which the next paragraph contradicted. Added that the lowest rate is Splign's, the publishing authors' own program, and the highest is Sim4's, one of the two run only where Splign had already aligned. Both facts were in the claims and neither was in the prose. Removed the paragraph's trailing repetition of the poly(A) suspicion, already stated once with its hedge. | TECH-202, TECH-301 |
| 31 | **Clustering factor.** "Neither source states" rested on one source; now "The source does not say", with the claim's consequence (two published builds, not a controlled comparison). The byline sentence that followed did not say what it established; rewritten to say the question is who made the comparison, what the two documents print, and that this is as far as they reach. | TECH-198, TECH-309 |
| 32 | The splice-graph database's 65 per cent now carries the claim's caveat that the abstract gives no gene-set size. It was a prevalence figure with no denominator and no statement that it lacked one. | TECH-201 |
| 33 | **Two uncited records brought in**, as a paragraph after the one-database demonstration: 796 of 2,793 transcript-confirmed genes, 28 per cent, and 3,490 of 4,322 screened genes, 81 per cent, each with its inclusion rule and the one caveat its claim carries. See section 4. | TECH-205, TECH-206 |
| 34 | Chicken survey: "breadth of tissue sampling sets the answer" becomes the claim's statement that full characterisation demands many tissues and many sequenced transcripts. | TECH-209 |
| 35 | "The statistical and conservation filters broadly agreed" becomes "picked out overlapping sets", the claim's wording; no effect size supports "broadly agreed". | TECH-212 |
| 36 | "That critique is not independent of the prevalence figure it bears on" becomes "shares authors with the 1999 prevalence figure above", and the reference-list sentence says which 1999 analysis is meant. The record prints names; it does not establish dependence. | TECH-302 |
| 37 | Database releases: added that the first release gives no gene denominator, so its total cannot be set beside a prevalence percentage. | TECH-216 |
| 38 | Donor sites: "two real sites" and "another donor" become "candidate sites" and "another potential donor site". | TECH-196 |

### Sections `sec-arrays` to `sec-short-read-limit`

| # | what changed | record |
|---|---|---|
| 39 | "eight probes on each probeset" gains "on average". | TECH-255 |
| 40 | Blind-spot paragraph. Opening sentence ("The blind spot the chapter inherited needs restating") had no content; it now states the point. The closing sentences ("statement of design intent", "Nothing in that paper demonstrates the detection", "unsupported rather than refuted") were a note's rule and a note's fact written out. Replaced with what two claims support: a size limit set at design, and a validation that tried only internal events with constitutive flanking exons. | TECH-252, TECH-249, TECH-019 |
| 41 | "The model's authors name bad probes..." becomes "The group describing that model names"; the claim attributes it to the evaluating group. | TECH-233 |
| 42 | **12-fold.** The abstract's figure now sits beside the only body figure that rounds to it: an 11.9-fold reduction under the authors' own correction, for genes changing at least 4-fold, on one test dataset. | TECH-231 |
| 43 | "reported two ways in the literature, and the two accounts should not be read as agreeing" becomes the two accounts used here and what each says about the manufacturer and the analysis-of-variance test. | TECH-239, TECH-240 |
| 44 | **False-positive rates.** 0.165 and 0.194 against 0.000 to 0.010 now carry both cutoffs (p 0.05 against posterior probability 0.9) and the two- and three-junction split, with a sentence saying the two are not read off one threshold. | TECH-246 |
| 45 | "how many exons of a gene are spliced" becomes "differentially spliced". | TECH-243 |
| 46 | Second paragraph opening "Underneath every splicing call sat a..." duplicated an opening sixty lines earlier; now "Beneath the index sat". Readability only. | TECH-251 (unchanged content) |
| 47 | "The most-quoted figure" becomes "The widely quoted figure", the claim's word; "most" is a ranking no record supports. | TECH-023 |
| 48 | Cross-reference. "What that figure counts, and under which conditions, is taken up in `@sec-how-functional`" promised a counting discussion the target does not hold; the target is about whether the splicing is functional. Reworded to that. | (xref; ch. 2 `sec-how-functional`) |
| 49 | Truncation: "had a lower yield for that reason" becomes a lower yield that the assessors give as the likely cause. | TECH-269 |
| 50 | "An independent benchmark" becomes "A later benchmark". The absence of shared authors is in a note only; see section 3. | TECH-289 |
| 51 | "what two pipelines do to identical input" introduced a ten-tool comparison; now "what different tools make of the same data". Also "do share no author" becomes "share no author". | TECH-294, TECH-305 |

### Restatements made only to move prose away from stored audit quotes

`check_overlap.py` passes at 8 words before and after. A 6-word shingle of the
chapter against this file's stored quotes found the spans below, all
pre-existing except the first, and each was restated from its claim. No fact
changed.

| # | span that echoed a quote | record |
|---|---|---|
| 52 | "among hundreds or thousands of theoretical" (my own edit 20; the claim carries the span too) | TECH-168 |
| 53 | "RNA-DNA hybrids in the electron microscope" | TECH-001 |
| 54 | "about 80 nucleotide pairs can be" | TECH-102 |
| 55 | "cannot define unique excision-ligation points" | TECH-110 |
| 56 | "the first leader to the second" | TECH-113 |
| 57 | "was not processed in plant tissue" | TECH-124 |
| 58 | "the 3' splice site than the" | TECH-121 |
| 59 | "spliced from structurally identical primary transcripts" | TECH-133 |
| 60 | "the calcitonin-specific 3' splice junction" | TECH-134 |
| 61 | "linked regulation of multiple splice sites within" | TECH-009 |
| 62 | "conservation in mouse ESTs and of validation" | TECH-212 |
| 63 | "expressing one or more alternate internal" | TECH-020 |
| 64 | "reads at thousands of annotated junctions" | TECH-267 |
| 65 | "analysis to known isoforms would have" | TECH-297 |
| 66 | "were observed for more than a third" | TECH-298 |
| 67 | "the diversity of neuroendocrine gene expression" | TECH-005 |
| 68 | "caused more problems across the board", which the prose also announced as "those authors' own words" without quotation marks. Now the book's restatement, keeping the "apparently". | TECH-282 |

One of these went wrong on the first attempt and is recorded because the gate
caught it: restating the TECH-121 sentence with "closer" produced an 8-word
match, since "closer" is the source's word. It was reworded again and the gate
is clean.

Six-word spans left in place because they are numbers with their units or a
fixed technical term: TECH-015, TECH-017, TECH-241, TECH-242, TECH-251,
TECH-255, TECH-292.

## 2. Gates at hand-back

| gate | line for this chapter |
|---|---|
| `check_style.py` | ok, 610 sentences, mean 17.7 (was 573 at 18.0) |
| `check_overlap.py` | OK, no 8+ word overlap |
| `check_citations.py` | ok |
| `check_xrefs.py` | 0 issues |

The chapter now cites `clark2002transcriptconfirmed` and
`hui2004cancervariants`; both keys were already in `references.bib`.

## 3. Found and deliberately not changed

**Own-method disclosures that rest on notes.** Three places where the party
running a comparison is also a party to it, and the fact lives only in a note:

- "In both of those comparisons the winning method is the evaluating authors'
  own" (TECH-243, TECH-244 notes). Left in place: it is uncited, it narrows
  rather than widens, and removing it would make the benchmark read as an
  outside verdict.
- "it was run by the authors of a competing method" (TECH-210 note). Left in
  place for the same reason, but it sits behind a citation and so is the
  weakest of the three.
- The rank-based alternative in the false-positive simulation and in the
  real-data comparison is the evaluating authors' own (TECH-246 note). **Not in
  the chapter and not added**, because no claim carries it. This is now the one
  benchmark in the arrays section whose interest is undisclosed.

**"A later benchmark" (TECH-289).** The claim itself says "independent", and
the only support is a note saying the two papers share no author. I removed the
word rather than assert it; if a byline record is written the word can return.

**"After that, measuring splicing meant one locus and one gene."** Uncited
generalisation about the field, already softened from "two decades". TECH-007
supports only that retrospectives name RT-PCR as the conventional approach.
Left as the book's connective voice.

**"Those are the earliest uses located here, under searches of abstract
text."** Corpus-scoped, which is the permitted form, but the search is recorded
only in TECH-136's note and this file's leads, and the sentence covers two
phrases where the note records one search.

**"All three estimators ran on the same five mixtures"** (TECH-143). The claim
lists one set of five ratios and three efficiency sources, which I read as
carrying this; the inference drawn from it is already marked "on this book's
reading". The explicit statement is in the note.

**"The two words name the same unit"** (TECH-216, TECH-217, TECH-218). Carried
by the pair of claims on the later paper (nearly 90,000 events; 89,078
relationships) rather than stated by either. Left.

**Dates on recent sources inside era narratives.** Fixed for the 2016 and 2025
protocols. The 2013 reporter screen, the 2022 clinical panel and the 2014
construct study in `sec-minigene` are also far later than the era the chapter
is walking through and carry no date. Not changed: the section is about the
assay rather than the period, and the dates are in the reference list.

**The figure.** `fig-prevalence` has nine rows and omits the 28 and 81 per cent
figures now in the text. The caption's "nine questions" is still true of the
figure. The figure script is not mine to edit.

**Nine and fifteen for one gene.** "Nine alternatively spliced segments ...
512" and "30 distinct transcripts across 15 sites of variation" sit two
sentences apart for CACNA1G. The two papers count different things (TECH-158
note). The prose does keep them in separate sentences with separate citations;
I could not make the difference explicit from a claim.

**Callout.** "at least four changed a figure" and the other counts in the
reading note were not re-derived in this pass.

## 4. TECH-205 and TECH-206

**Both belong, and both are now cited.** Each claim carries its own denominator
and its own inclusion rule, which is exactly what the chapter says a prevalence
figure needs, and together they show the spread between papers that the
one-database example shows within a paper. They went into the "Which genes are
counted" discussion, each standing alone.

What was deliberately not written, because it is note-only:

- that 81 against 17 to 28 per cent is "the file's widest spread", or any
  direct pairing of TECH-206 with TECH-013. The gene sets differ, the years
  differ and the EST source is unnamed, so they are not a controlled pair;
- that TECH-206's rule has no minimum EST support or frequency threshold. The
  claim says any differing cluster counted, and the prose says only that;
- the Thanaraj link between TECH-205's dataset and the ASD resource
  (TECH-219).

## 5. Records owed

Kind 1 in the schema's terms (a fact that is in the paper and can be anchored)
unless marked.

1. **TECH-246 / TECH-247, `gelfond2011rankchange`**: that the rank-based
   alternative is these authors' own method. Until it exists the chapter
   cannot disclose it.
2. **TECH-243 / TECH-244, `laajala2009probelevel`**: that the probe-level
   procedure is these authors' own. The chapter already says so.
3. **TECH-210, `wong2008splicingpatterns`**: that the method reaching 84.9 per
   cent sensitivity is the assessing authors' own. The chapter already says so,
   behind a citation.
4. **TECH-289, `hayer2015benchmark`**: a byline record against
   `trapnell2010transcript`, if "independent" is wanted back.
5. **TECH-121 / TECH-122, `ruskin1986branchpoints`**: the abstract's own
   conclusion that the two systems share one basic pathway and differ in the
   specificity of components. It was in the prose and is in three notes; I
   removed the sentence. It is the authors' reading of the pair and the chapter
   is better with it.
6. **TECH-161, `emerick2007correlations`**: where in the paper the
   near-independence remark sits and that it motivates a fitting strategy. The
   chapter used to say "methods section" and "a modelling remark rather than a
   result"; both removed. Also that its three citations resolve mostly to the
   same authors' earlier papers, which bounds how far it contradicts the linkage
   result.
7. **TECH-252, `clark2007tissuespecific`**: that the paper demonstrates no
   detection of shifted splice sites. Removed from the prose; TECH-249 covers
   the validation's scope but not this.
8. **TECH-102, `wu1975gene32staining`**: that the thickness and 80-pair figures
   were measured on phage transfer and ribosomal RNA genes, not on adenovirus.
   The chapter applies them to the hexon result without that scope.
9. **TECH-153, `rodriguezmunoz2022functionalassays`**: that the 15 variants were
   pre-selected from 208 patients across 117 genes, so seven of fifteen is not a
   rate over variants in general.
10. **TECH-198, `miller1999clusteringapproach`**: still open from the byline
    pass. No document read establishes that the seven authors built either of
    the two systems compared, and the prose now says that is where the evidence
    stops.
11. **TECH-168's claim** shares the six-word span "among hundreds or thousands
    of theoretical" with its own audit quote. Under the 8-word gate, but worth
    restating when the file is next open. (A claim defect, not an owed record.)

## 6. Two things a reviewer should check in my own edits

- **Edit 19** identifies the two papers the 2010 paper cites with the two
  CACNA1G papers the chapter uses. TECH-303 gives their name lists and title
  descriptions and TECH-304 gives matching lists, but neither claim states the
  identity; the byline pass confirmed it by DOI in a note. The prose marks the
  identification as this book's reading.
- **Edit 31** ends "That is as far as the documents read here reach on who
  built that system", a corpus-scoped absence resting on the byline pass's
  report rather than on a claim.

The advisor tool was rate-limited at the end of this pass, so the finished
edit set had one advisory review (before editing) and none after.
