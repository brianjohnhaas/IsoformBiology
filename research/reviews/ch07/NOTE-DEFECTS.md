# Note defects the promotion pass found, chapter 7

Each was found by an agent sent to promote the note, which then read the source
and found the note said more, or something else, than the lines carry. Apply
after all six blocks are merged.

## From P2 (brain, tau, other lesions)

1. **NEU-132's note names a genotype that is not in the body text.** It says
   the control oligonucleotide "did work in parallel in wild-type mice". The
   body of PMC9997918 at L37 and L39 says only that a validated
   Malat1-targeting oligonucleotide was given as a control and lowered its
   target in cortex and thalamus. "in wild-type mice" appears only in the
   figure captions at L38 and L40, which this project does not copy. A writer
   handed this note would have printed an uncitable genotype. NEU-425 carries
   the control without it.
2. **NEU-126's note cites the wrong line.** It places the counts-per-million
   figures at L12. L12 of PMC12679790 is the single word "Conclusions"; the
   numbers are at L38, where NEU-430 now anchors them.
3. **LEAD 14 generalises past its source.** It reads "a bulk exon-level
   measurement can miss a real shift". The source hedges twice, names
   progressive supranuclear palsy only, and names 1N4R and 2N4R rather than
   the 1N and 2N classes generally. It says nothing about Alzheimer disease and
   nothing about bulk assays as a class. NEU-422 keeps all three limits.
4. **NEU-118's note is broader than its source.** The source measures that 3R
   and 4R levels stayed similar between P301L and control neurons across the
   differentiation window. It does not state that the mutation cannot alter the
   ratio in any system. NEU-424 keeps the model attached.
5. **NEU-131's note asserts an absence no line states.** "no cells, no animal
   and no patient tissue" is an inference from the methods. NEU-434 records the
   affirmative version instead, purified recombinant protein with four
   cell-free readouts, which is what prose should carry.
6. **NEU-113's scrambled-RNA control and replicate count are caption-only**,
   at L41 rather than in the body. NEU-432 omits both and its note forbids
   saying the recovery was measured against a scrambled control.
7. **A 10.3 per cent figure in Bowles L36 has no denominator on the cited
   lines.** NEU-433 prints the count of fourteen instead and says so.

## NOT PROMOTABLE, from P2

**"Both halves of the seeding asymmetry come from one laboratory."** No line in
either paper states it. What the bylines carry: both papers' first affiliation
at L4 is the MRC Laboratory of Molecular Biology in Cambridge, and eight name
strings appear in both bylines. Recorded as a lead with both bylines quoted so
nobody re-derives it, and flagged as this project's own name-string comparison
rather than anything either paper says. NEU-107's note already says the two are
not independent, so nothing in the prose changes.

## From P3 (prediction, retina)

8. **NEU-312's note is wrong in two ways, and it was the highest-priority item
   on the whole queue.** The note says "the 202 were selected because a
   prediction tool had already flagged them".
   - Not all 202. The paper's L38 gives 176 of 202, 87 per cent. L48 says 25
     variants had no predicted effect and were tested anyway, on population
     frequency, clinical relevance, unexplained RNA-seq results or other
     algorithms. L47 says 182 of 202 were DNA-identified and initially assessed
     by the predictor, and L71 says only "many". The figures do not sum
     cleanly, so NEU-441 takes 176 of 202 from L38 alone.
   - **The flagging tool is not one of the benchmarked tools.** The flag came
     from four older algorithms inside Alamut Visual Plus, named at L32, not
     from the four modern predictors whose areas under the curve NEU-312
     reports. The ascertainment screen is a different generation of tool from
     the one being scored, which weakens the inference the queue entry wanted.
   - "Which inflates every tool's apparent discrimination" is unanchorable
     anywhere in that paper. It is the book's inference and must be written in
     the book's voice, not behind a citation.
9. **NEU-308's note understates its own problem.** The note calls the variants
   "ascertained as candidate splice variants". The source's L19 says the set is
   88 splice-site variants in 74 genes **already confirmed by RNA diagnostics
   to disrupt splicing**, admitted only on that basis. Every member is a true
   positive by construction and the set holds no experimentally neutral
   variants, so the two percentages are sensitivity on known positives and no
   specificity or false-positive rate can be read from them at all. NEU-445
   records the stronger reading.
10. **My own dispatch was wrong to hedge the CAGI6 overlap.** I told the writer
    not to claim all 56 challenge variants sit inside the 243 unless a line
    says so. L50 says so, in the sentence that defines the 243. NEU-442 records
    it at full strength.
11. **NEU-235's note cannot be checked on the age half.** The 2009 abstract
    gives no age at examination anywhere. It also reports its negative only for
    fundus examination, and says electroretinogram and retinal morphology
    results "are presented" without stating them, so that paper records no
    negative ultrastructural result and the tension with NEU-233 is smaller
    than the note implies.
12. **LEAD 59 has two wording errors.** The source writes the exon against
    intron gap as "an average of 36.9%", not percentage points, and does not
    disambiguate. The call rate is not genome-wide: the background is 500,000
    simulated variants drawn from inside protein-coding exons or within 100
    base pairs of them, which is why those authors call the metric
    transcriptome-normalised. NEU-450 reports both as the source does.

## NOT PROMOTABLE, from P3, with one discovery that matters

**The clinical-rule consequence of two tools behaving as one.** Nothing in the
benchmark paper states a rule, and every search for one returns either the
reference list or a measurement. The consequence is this project's inference
and belongs in the book's voice. Worth knowing from the same line: the two
tools each correlate with a third at about 0.8, and across all eight tools the
median pairwise agreement reappears at 0.60 on a random background set, falling
to 0.39 within exons. So the redundancy is not an artefact of the benchmark.

**The retina byline overlap, and why it is worse than not promotable.** Two of
the four retina documents hold **no author line at all** in `content.lines`,
and their `meta.json` files carry no `authors` and no `journal` key. The
bylines now sitting in NEU-233 and NEU-235 therefore reached those records
through Crossref resolution, not from anything read in the documents. Only one
of the four prints its byline, at its L3. **The independence structure the
retina section rests on is metadata, not read text.** Chapter 7's retina
paragraph states it as a name-string comparison, which is the right strength,
but a reviewer should know the comparison's inputs were never read.

**The link from a named author to a named method in the community challenge.**
No line ties one to the other; it needs comparing a byline against another
paper. What is anchored is the design, and it is strong: entrants wrote their
own method descriptions and those were hidden from assessors until assessment
closed, and the contributions statement credits six sets of initials with
running the challenge while stating that every remaining author is on the
byline because they submitted a method. Note the direction that licenses: every
further author entered a method, not that every entrant became an author.

## From P4 (RNA sequencing as a diagnostic)

13. **THE BIGGEST FINDING OF THE PASS. The two mitochondrial cohorts do not
    merely share authors, they share patients, and it is sourced.** The queue
    entry asked only for "the two papers share fourteen authors with matching
    initials", which is byline arithmetic no line states. What the later paper
    does state: it calls itself an extension of the earlier one (L97); **70 of
    its 303 recruits are the earlier study's individuals** (L61); and of its 32
    solved cases, **seven were previously published and nine appeared in a
    companion manuscript** (L99). So sixteen of the thirty-two cases behind its
    16 per cent had already been reported elsewhere. The chapter sets a 10 per
    cent and a 16 per cent side by side as two cohorts. NEU-463 records the
    overlap. Nothing in either note said any of this.
14. **NEU-294's note is wrong a second way**, having already been corrected
    today for a counting error. It says those authors "attribute the frameshift
    blindness to incomplete nonsense-mediated decay". The line reads that the
    partial recovery of stop and frameshift variants "may reflect" incomplete
    decay. It is a hedge, not an attribution, and it covers the stop class as
    well as the frameshift class. Prose must not say the authors explain the
    frameshift result alone. NEU-467 states it as one possible explanation of
    partial recovery across both classes.
15. **The 41 per cent is not that cohort's own arithmetic.** The paper
    attributes it to the series' earlier publications. This study sampled 134
    of those participants and diagnosed 61, which is 45.5 per cent. NEU-461
    states the 41 per cent as the earlier reports' figure for the series the
    134 were drawn from, and the two must not be conflated.
16. **The second half of my own queue entry was unsourced.** I asked for "the 7
    per cent is what the transcriptome added on top of that". NEU-289's claim
    records that none of the five gained a stated diagnosis, so it is a
    candidate rate and not an increment to a diagnostic rate. Not claimed.

## NOT PROMOTABLE, from P4

**The 22-fold and 14-fold gradients.** Project arithmetic over rates the two
papers state separately. Within-document greps of both for every form of
"fold", "times", "higher" and the written-out numbers return only other things:
a units label, a p-value threshold's sensitivity, an RNA integrity comparison,
and one paper's twofold improvement of its own optimised workflow over the
conventional one. **Neither document states any ratio between its own strata.**
The input rates are in the existing claims, so a writer can set them side by
side, but the quotients stay in the notes as this project's arithmetic and must
not be cited to either paper.

**The fourteen shared authors, literally.** Recounted by script from the two
records' own author strings: fourteen shared of thirty-two and fifty-three
names, matching on surname plus initials. The count is correct and
unsourceable. What the later document *says* about the relation is NEU-463,
which is stronger anyway.

## From P5 (SCN1A poison exon)

17. **NEU-354's note is wrong that the paper carries no funding declaration,
    and I repeated that error in a commit message today.** The paper's L176
    carries one, and the funding it names is an NIH-NINDS grant to two of the
    authors, not anything from the company. Verified directly. The
    competing-interests half of the note stands: a within-document search for
    every form of competing, conflict, disclosure, declaration and interest
    returns only incidental "regions of interest". Note corrected in place, and
    the funding line is now NEU-483.
18. **The same note was read as saying the group injected both compounds.**
    Only one went into mouse brain; the other was transfected into a kidney
    cell line. A prose sentence about the compounds it injected would be wrong
    about one of the two.
19. **NEU-368's note undercounts the sponsor's authors, and the truth is
    stronger.** The note says fourteen of twenty-one authors are at the
    company. The paper's own disclosure names fifteen current employees with
    stock, three former employees with stock and three consultants, which is
    all twenty-one authors declaring a tie. Its separate claim of five shared
    authors is right, but **two of those five are in the former-employee
    sentence**, so calling the shared authors company staff would be wrong for
    two of them.
20. **NEU-373's "one brain sample per developmental time point" is the
    authors' own wording and is not literally true at the adult end.** The
    methods say both adult samples were purchased commercial cortex RNA, one of
    them pooled from three donors aged 24 to 27. The chapter may call it a
    single-sample series only if it does not also call every point one brain.
21. **A queue entry of mine undercounted.** I wrote that six claims rest on the
    platform paper. Eight did before this pass added more.
22. **The research file's `corpus:` field says paperclip 0.8.23 and the tool is
    now 0.9.7.** New records in this pass record 0.9.7.

## NOT PROMOTABLE, from P5, including one that must not become a negative

**That the compounds were the sponsor's own, and that no declaration exists.**
The document never names the company anywhere, says nothing about any compound
being supplied by it, and its only provenance statement names catalogue
vendors, inside the stem-cell-neuron methods paragraph, while the mouse
injection methods name no source at all. So the sponsor's material contribution
is **unstated**, which is weaker than the note implies, and **the chapter must
not convert that silence into a negative either.** What is anchored instead:
both reference compounds come from the prior publication rather than this
group's own design.

**Any fold change for this drug class, on a primary.** Both primaries are
abstract-only and carry no magnitude. One has no PubMed Central identifier at
all; the other's recorded identifier is for a document the corpus does not
hold, and lookup by identifier, by DOI and by title all fail. So the conflict
between a 1.5-fold and an up-to-25-fold figure, both from reviews, stays
unresolved and the chapter still states no magnitude. The agent explicitly
declined to let a 1.5 to 2.6-fold figure from the platform paper stand in,
because that is protein rather than transcript, for three other genes, and the
same paper says the protein in question was not quantifiable in those cells.
