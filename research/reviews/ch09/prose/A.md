# A: chapter 9 prose against what the material supports

Target: `chapters/09-catalogs.qmd`, all 38 sections and the opening passage.
**md5 `dc40a1e32dbd93bf122e37f745b517c4`, 15,443 words by `scripts/wordcount.py`.**
Line numbers are against that version. **No chapter file was edited.**
Style-gate matters are out of scope and are not reported.

**What was read.** The chapter in full; `research/drafts/ch09/PLAN.md` in full,
including both join tables; and 40 records from `research/09-catalogs.yml`,
claim text and note text, named individually below.

**What was not read.** The nine `out-W*.md` hand-backs, so this is independent
of the writers' own. `routes.json`. And **25 of the 47 records in the plan's
dependence table were not opened** — the 22 opened are CAT-123, CAT-131,
CAT-298, CAT-299, CAT-300, CAT-302, CAT-303, CAT-308, CAT-332, CAT-401 to
CAT-404, CAT-407 to CAT-409, CAT-411, CAT-417, CAT-418, CAT-420, CAT-426,
CAT-444, CAT-471, CAT-472, CAT-477, CAT-480 to CAT-483, CAT-487, CAT-489,
CAT-490, CAT-493, CAT-497 to CAT-499. For the other 25 the finding below that
"each has a sentence of the right kind in its routed section" is a reading of
the chapter against the plan's table, not a check of the record against the
prose, and it should be treated as that much weaker.

---

## Verdict

**Modestly too long, and the excess is one kind of sentence spread across all 38
sections rather than padding in any of them.** Section bodies come to 15,121
words by `wordcount.py` against the plan's 13,750 of record-derived budget, so
+1,371; the chapter at 15,443 sits about 950 words above the plan's own 14,500
ceiling. Thirty-one of 38 sections are over budget and seven are under. The
overshoot concentrates in W3 (+400 across four sections), and W3's is the one
block where it is argument rather than bookkeeping.

By a regex count over sentences, with headings and the figure caption excluded
and checked by eye, **about 47 sentences and 970 words — a little over 6 per
cent of the chapter — are byline, affiliation, reference-entry,
competing-interests or house-tool provenance.** That material is the chapter's
fourth argument and is correctly placed. **But nowhere does a sentence say what
the 47 amount to.** The opening does not mention non-independence; neither does
the close. Until that claim exists, a thousand words read as a tic rather than
as evidence, which is exactly the complaint the author's instruction
anticipates — and it is also the chapter's best claim to its length.

**It is not too thin anywhere on count.** It is thin on argument in five places,
all in W5's, W7's and W8's blocks, and in each the writer had the records and
used them as a catalogue entry.

### Most serious first

1. **A1** — the chapter's only figure states a four-way comparison with no sign
   that one of the four rules is the scorers' own; `sec-appris` hedges the
   relation to "a correspondence this book notes" while the flat version sits
   unused two sections away.
2. **A4** — `sec-outside-benchmarks` asserts "three of them had a stake in what
   they ranked"; three records deny it for one of the three.
3. **A2** — `sec-quant-vs-id`'s governing claim rests on a simulation whose
   design and ownership are disclosed 500 lines later in another writer's
   section, and the benchmark scored detection, not quantification.
4. **A3** — the ToFU three-way spread is stated with no dependence; the record
   says the comparison is not independent, and the fact is note-only.
5. **A5, A6** — three dependences stated with the half the record requires
   beside them removed, one of them by juxtaposition.
6. **A7, A8, A9, A10** — a missing circularity, a misrouted pointer in the
   chapter's summation, the one disinterested comparison written as a suspicion,
   and the chapter's frame cited as neutral 1,480 lines before it is disclosed.
7. **A11** — forty-seven declarations and no claim.
8. **E** — `sec-what-novel-means` arrives eight sections after the evidence it
   frames. Moving it is the single best change and costs no words.
9. **B, C, D** — five passages that report rather than argue, three points the
   records support and the chapter leaves unlanded, and nine joins.

---

## A. Comparisons and their declared dependence

Each of the 47 records in the plan's dependence table has a sentence of the
right kind in its routed section, subject to the caveat above. Omission is not
the failure. The failures are one-sidedness, misplacement, one count the records
contradict, and the absence of any general claim.

### A1. The four-rule benchmark — the brief's named case, and the one the chapter does not land. `sec-appris`, line 641, and the figure caption

The brief names three cases; this is the third: "a four-rule selection benchmark
was written by the authors of one of the four rules." The chapter reports the
benchmark (line 625):

> Agreement was about 96.1 per cent for APPRIS core principal isoforms and 94.6
> per cent for MANE Select. The longest isoform gave 86.4 per cent and the
> most-expressed one 70.1 per cent, against about 30 per cent for randomly
> chosen isoforms [@pozo2022appris].

and declares the dependence like this (lines 639-643):

> That benchmark's introduction recalls, in the first person, its authors' own
> earlier finding, in which APPRIS principal isoforms predicted a gene's main
> protein isoform best [@pozo2022appris]. A bioinformatics unit at the Spanish
> National Cancer Research Centre and a Madrid proteomics laboratory head its
> addresses, and the clinical mapping's below, a correspondence this book notes
> [@pozo2022clinicalreference].

Two things are wrong, and the second is the worst defect in the chapter.

First, **"a correspondence this book notes" is insinuation, and it is weaker
than the records.** The sentence sets two address blocks beside each other and
labels the fact as something the book has noticed, without saying what it means.
The records do not require that hedge. CAT-403 and CAT-404 state the bylines:
three of the benchmark's five printed names appear identically on the clinical
mapping's four, Pozo first on both, Tress last on both (differing only by a
point after the initial), with the same two Madrid institutions leading both
address blocks. What that overlap licenses is a step the chapter is entitled to
take in its own voice, and `sec-gencode-refseq` shows how ("The step from
printed names to one party is this chapter's, and this chapter takes it").

Second, **the figure states the comparison as independent and travels alone**
(line 635):

> ![Four ways of choosing one transcript, scored against what proteomics finds
> dominant. The two convenience heuristics are the ones people reach for when
> no curated set is to hand.]

A caption is the one piece of prose a reader meets out of order and quotes out
of context. This one presents a four-way scoreboard — 96.1, 94.6, 86.4, 70.1 —
with no sign that the group behind the winning rule ran the scoring and had
published its superiority before. On the brief's own standard this is "a
comparison written as independent evidence when a record says it is not," and it
is in the chapter's only figure.

**Do:** in `sec-appris`, before the four rates, state the relation as a fact in
the book's voice from CAT-403 and CAT-404 — the four-rule benchmark and the
clinical mapping of `@sec-clinical-coverage` are one laboratory's two papers,
three of four or five names shared and the same two Madrid addresses. Delete "a
correspondence this book notes." **Add one clause to the caption** saying that
the group behind the top-scoring rule ran the scoring. Keep the paper's own
mitigation, already there, that the proteomics-picked tier was excluded.

*Do not write "its own introduction says We developed the APPRIS database" into
`sec-appris`.* That first-person statement is in the **clinical-mapping** paper
(CAT-401, `pozo2022clinicalreference`), which is why
`sec-clinical-coverage` at line 695 can and does use it. CAT-402's note is
explicit that no document read establishes that the benchmark's authors are the
same people as the authors of the earlier APPRIS result; the only anchored link
between the two papers is the byline overlap.

### A2. `sec-quant-vs-id` states a governing claim whose design, scope and ownership are in another writer's section. Lines 796-800 and 1328-1337

The section's claim (line 796):

> Chapter 5 reads quantification as apportioning rather than counting
> (@sec-quantification). What the catalogue adds to that is a ceiling. In one
> assessment, all seven methods that accept a reference annotation performed
> better as the completeness of the supplied annotation rose
> [@su2024assessment]. On nanopore data the sensitivity ranking crossed over at
> about 40 per cent completeness.

Nothing there says what the result was measured on. Five hundred lines later, in
`sec-outside-benchmarks` (line 1328), the same paper returns unnamed and
unlinked:

> A second group answered the same absence by writing its own simulator. It
> varied read depth, isoforms per gene, read completeness, error rate and the
> reference annotation's completeness [@su2024assessment]. Those simulations ran
> on the Caenorhabditis elegans genome under six error models.

So the ceiling claim — a load-bearing step in the chapter's third consequence —
rests on **simulated nematode reads from a simulator the benchmarkers wrote,
with annotation completeness as one of five dials they turned.** All of that is
in CAT-299's claim and is therefore writable today; CAT-303's note confirms it
("Simulated Caenorhabditis elegans data from the authors' own simulator under
six platform error models"). The reader of `sec-quant-vs-id` gets none of it,
and both writers obeyed the plan: W6 had the result, W8 had the design, neither
could see the other.

Two scope notes, both of which narrow the charge and add to it:

- The chapter does not claim the result is on human data. It says nothing about
  the organism at all, which in a human-transcriptome chapter is what lets a
  reader supply it.
- **The benchmark scored isoform *detection*, not quantification** (CAT-299: "A
  benchmark that scored long-read isoform-detection methods on their precision
  and sensitivity"; CAT-303 reports precision and sensitivity). The chapter uses
  it in a section headed "Discovery and quantification pull apart" and attaches
  it to a claim about what the catalogue costs a quantifier. That is a second
  defect in the same sentence, independent of the dependence.

**Do:** in `sec-quant-vs-id`, name the design in the same sentence as the result
— simulated *C. elegans* reads from the benchmarkers' own simulator with the
annotation deliberately degraded — say that what improved was detection
precision and sensitivity, and cross-reference `@sec-outside-benchmarks`. One
clause and one pointer.

### A3. The ToFU comparison is stated with no dependence, and the record says the comparison is not independent. `sec-tool-disagreement`, line 1366

> The same PacBio reads from one mouse neural sample gave about 90,000, 13,000
> and 16,000 transcripts under the TAPIS, IDP and ToFU pipelines
> [@tardaguila2018sqanti].

This is the chapter's cleanest illustration of pipelines disagreeing on one
dataset, and it is the one comparison I found with a dependence declared
nowhere. CAT-308's note: "The authors of this comparison went on to build the
filter recorded in CAT-309 to CAT-312 and took ToFU, the middle of the three
outputs, as their own starting point, so the comparison is not an independent
one."

It is undeclared because **the fact is note-only.** The plan's table routes
CAT-308 as an *antecedent* for CAT-484, CAT-485 and CAT-486 in `sec-filtering`,
but no record qualifies CAT-308 itself. This is a promotion needed, not a
writer's fault; the writer could not have written it.

**Do:** promote CAT-308's note. Then one clause: the group reporting the
three-way spread took the middle output as the starting point for its own
filter, which is `@sec-filtering`.

### A4. `sec-outside-benchmarks` states a count the records contradict three times. Line 1308

> Benchmarks run outside the consortium met the absence of truth in four ways,
> and three of them had a stake in what they ranked.

Of the four:

- **dong2022benchmarking** — stake in what it ranked. edgeR and limma are two of
  the five differential-expression tools compared, and authors of both are on
  the byline (CAT-298). Correct.
- **wissel2026kinnexbenchmark** — stake in what it ranked, since a platform is
  among the ranked things and its manufacturer is in the affiliation block
  (CAT-499). Correct.
- **su2024assessment** — **no stake in what it ranked.** CAT-299: "none of the
  tools compared is theirs." CAT-300: "None of the compared tools is the
  authors' own." CAT-302: "None of the compared tools is the evaluating authors'
  own." Its stake is in the *truth set*, which the chapter's own next paragraph
  states correctly.
- **sequins / mehrotra2020sequins** — no stake stated.

So the sentence asserts, for one of its three, a stake its records deny three
times. It is also a lost point: owning the truth a comparison is scored against
is a sharper dependence than owning one of the compared tools, and the better
version is already in the next paragraph.

**Do:** "three of them had a stake in the comparison, two in what they ranked
and one in the truth it was ranked against." Accurate on all four records, and
it says more.

Same section: the heading **"Benchmarks outside the consortium"** claims an
independence the records partly deny. CAT-298's note puts two of dong's authors,
Du and Ritchie, on the consortium's author line. Note-only, so unwritable, but
the heading asserts it. **Do:** promote, or retitle to something the records
support ("Four answers to the absence of truth").

### A5. Two declared dependences are stated with the half the record says must travel with them removed

**(a) `sec-reads-astray`, line 792, final sentence of the section:**

> The release that won is the house annotation. It ships as the default of the
> toolkit the benchmark ran in, the aligner and counter are that toolkit's, and
> the reference entries for both carry two of the paper's three names
> [@chisanga2022annotationchoice].

CAT-487's note: "L97 is the mitigation a writer must carry beside this: it
reports that the same ranking of the three annotations held when a third party's
aligner was used in place of the authors' own, **which bounds how much of the
result the pipeline can be charged with**."

The paper ran the control. The chapter withholds it and puts the unbounded
version in the section's last sentence, the most loaded position available. The
mitigation is note-only, so it cannot simply be written.

**Do:** promote the L97 control and state it in the same sentence. Until then,
move the dependence out of the terminal position and drop "The release that won
is the house annotation" — six words doing the work of an accusation the chapter
is not yet entitled to make.

**(b) `sec-outside-benchmarks`, line 1349:**

> That comparison's affiliation block lists Pacific Biosciences of Menlo Park
> beside academic institutions, and its last author is on the consortium
> benchmark's author line [@wissel2026kinnexbenchmark].

CAT-499's note: "The note on CAT-333 carries a mitigation this record does not:
what was compared is a platform and not a tool of the authors' own, and **a
writer should state both halves or neither**." The chapter states one half and
piles a second overlap on it. It also omits the result that cuts against the
insinuation: the Illumina comparator scored *higher*, 0.88 against 0.70, which
the chapter reports two sentences earlier and never connects to the affiliation.

**Do:** state both halves or neither. The cheapest honest fix keeps the
affiliation sentence and adds that the higher correlation went to the other
platform, which the chapter already has in claim form.

### A6. The dong benchmark's dependence is delivered by juxtaposition, and it qualifies an arm the chapter never reports. `sec-outside-benchmarks`, lines 1324-1327

> Its author line includes authors of two of the five differential transcript
> expression tools it compares, by its own reference list
> [@dong2022benchmarking]. It names those two among the best of the five, and
> declares no competing interests [@dong2022benchmarking].

Putting "names those two among the best" and "declares no competing interests"
in one sentence, joined by "and", is the only place in the chapter where a
dependence is delivered by implication rather than stated. The sentence does not
say the declaration is false and does not have to; the conjunction does the
work. The brief calls implication "worse than silence", and this is it.

**Why this is insinuation where `sec-gencode-refseq`'s identical fact is not.**
There, "The byline of that comparison runs to eleven names over four addresses,
and it declares no competing interests" sits in a list of byline facts, and the
paragraph then states what the chapter concludes from them and whose step that
is. CAT-407's note asks for exactly that treatment: the declaration "is recorded
as a fact about the document and not as a charge against it." Here it is yoked
by "and" to a favourable ranking, so the conjunction asserts a relation the
chapter never states and cannot source. The defect is placement and conjunction,
not the fact.

**Second defect in the same passage.** The stake as written qualifies the
**differential-expression** ranking, which the chapter never reports. What the
chapter does report from this paper is the detection arm (recovery of removed
isoforms, "about 0.28 to 0.80"). CAT-298's *claim* carries a stake that bears on
that arm: "its reference for FLAMES, one of the six isoform-detection tools
compared, is first-authored by one of its own co-authors." So the stake the
reader needs is available and the one given is not.

*Do not write "bambu, the winner, is not an author's tool."* That is note-only
(CAT-298, CAT-296), and it also names the wrong arm: the chapter reports
recovery of the removed isoforms, where Cupcake and StringTie2 led; bambu led on
the full data with the complete annotation.

**Do:** state the relation flatly, unjoined from the declaration, and add the
FLAMES stake from CAT-298's claim so the dependence qualifies the arm the reader
was shown.

### A7. The stronger dependence in the clinical arm is missing, and it is not a byline. `sec-clinical-coverage`

The section declares the authorship relation well (line 695: "The figures belong
to the group that built one of the two sets, as that paper's introduction says
plainly"). It does not carry the circularity, which is what actually threatens
the result. CAT-123's note: "A reader should note that the archive's variants
were reported against reference transcripts chosen by submitting laboratories,
**so the gradient is not independent of the convention being tested**."

The gradient is the one the chapter reports at line 671 — the share of ClinVar
variants falling outside a principal transcript dropping as the clinical label
strengthens, 1.6 per cent overall and 0.37 per cent for pathogenic ones. CAT-123
carries the full series (2.3 per cent benign, 1.31 VUS, 0.37 pathogenic, and
five of 9,491 expert-panel variants) and attaches the warning to it. So the
chapter's cleanest piece of evidence that one transcript is clinically
sufficient rests on an archive whose variant coordinates were chosen by
laboratories using the conventions under test.

This is the same family of circularity the chapter names well twice elsewhere —
`sec-egasp` ("which they call partly circular, because the manual annotation was
built from the same evidence") and `sec-filtering` ("A threshold calibrated on
an annotation's completeness cannot show that annotation to be incomplete") —
and it is absent here. It is note-only, so: a promotion. The section has room; it
is +42 words and would be worth more.

### A8. The chapter's summation routes one pointer so that half its evidence points the wrong way. Line 1504

> No single annotation serves every use, those authors argue. A comprehensive
> set helps transcript identification and gene-level read assignment, while for
> isoform-level work they expect it to hurt, citing no measurement for that cost
> [@monzo2025challenges]. What was measured sits in @sec-which-annotation,
> @sec-reads-astray and @sec-surplus-models.

The third pointer is **half right, which is why the fix is not to drop it.**
`sec-surplus-models` holds two arms running in opposite directions:

- the transcriptional-noise simulation, which prices what transcription *outside*
  an annotation costs — the cost of an annotation being too small. CAT-341's
  note states the bar: "this measures what transcription outside an annotation
  does to quantification against it, not what a larger annotation costs, **and a
  chapter citing it for the latter would be overreading it**."
- the LIQA arm, which does price a surplus: "an index carrying 50 per cent more
  transcripts than the truth, cost LIQA about 1 per cent of its Spearman
  correlation" against 10 per cent the other way. CAT-483's note calls that and
  the sarantopoulou removal test the two legs under the chapter's position that
  a surplus of annotation carries a measured and small cost.

So the pointer sends the reader to a section where the first and larger half
prices the opposite error, with nothing telling them which arm answers the
question. In the chapter's summation, that is where a misrouted pointer does the
most damage: it is the sentence that tells the reader what the chapter measured.

**Do:** keep the pointer and name the arm — the surplus is priced by the
long-read arm of `@sec-surplus-models` and by the removal test, at about one per
cent and "marginally"; the rest of that section prices the opposite error.

### A9. `sec-variant-annotation` turns the one disinterested comparison into a suspicion. Line 439

> That work came from one university, seven names over three Oxford addresses,
> and a single-institution comparison is a fact this chapter records rather than
> a criticism it makes [@mccarthy2014transcriptchoice].

CAT-131's note says what this work is: "**Independent of both catalogues:** these
authors built neither RefSeq nor Ensembl, which distinguishes this from
CAT-130." CAT-420's note calls it, in the record's own words, "the one
comparison in the chapter standing apart from both catalogues."

So the chapter has one head-to-head annotation comparison whose address block
names neither project, and it reports that in the register of a disclosure, with
a disclaimer attached to stop it reading as an accusation. The disclaimer is
honest and still leaves the reader feeling something has been conceded.

This matters for the whole fourth argument. If every comparison is compromised,
the argument is a mood. It becomes an argument only if the chapter can point to
one that is not, and set the Frankish run against it — and the two sit 60 lines
apart in the same writer's block, so the join was available.

**Scope, and do not overstate.** "The only comparison in the chapter" is not
checkable from here: `zhao2015annotations` compares three gene models with no
stake recorded in CAT-217 or CAT-358, and I did not open every record. CAT-388's
note also bars ranking records by freedom from stake. So the claim to write is
the narrow one the records do carry: of the chapter's head-to-head comparisons of
*two reference annotations*, this is the one whose authors built neither, which
is the contrast CAT-131's note draws and which it says belongs in the book's own
voice.

**Do:** state that standing in one sentence, before or after the byline fact,
and let `@sec-gencode-refseq`'s "one of the two projects scoring itself" be
measured against it.

### A10. The chapter's own frame is cited as neutral 1,480 lines before it is disclosed. Opening, line 11

The opening cites `@monzo2025challenges` for the chapter's framing with no
qualification. `sec-what-a-reference-is-for` (line 1496) then says "Its three
authors are not outside observers." CAT-498's note anticipates it: "a chapter
that leans on that review as a neutral frame should say so." CAT-046's note has
the detail, and it is the heavier version: the author line names one author of
the GENCODE report behind `sec-gencode` and one author of the long-read
assessment, and both appear on the assessment's author list.

**Do:** one clause in the opening. "A Perspective by three authors, two of them
on the projects and exercises this chapter reads, puts it…"

### A11. Forty-seven declarations and no claim

About 47 sentences and 970 words state a shared author line, an affiliation
overlap, a reference entry, a house tool, or a group recommending or evaluating
its own product. (Counted by regex over sentences with headings and the figure
caption excluded, then checked by eye; treat the figure as approximate, not as a
census.) The plan was explicit that this was "a fourth thing the chapter must
say, and it is not optional." The chapter says it case by case and **not once
generally.** There is no sentence in the opening and none in
`sec-what-a-reference-is-for` that states the pattern. The closest it comes is a
methodological aside inside one case (`sec-gencode-refseq`, line 404: "The step
from printed names to one party is this chapter's, and this chapter takes it").

The consequence is that a thousand words of careful, anchored, correctly scoped
provenance work reads as a nervous habit rather than as evidence. It is also the
chapter's best claim to length: a chapter that has done this arithmetic forty-odd
times has earned a paragraph saying what it found.

**Do:** write the general claim twice. In the opening, one sentence that the
comparisons this literature rests on are mostly not independent of the things
compared, with the shapes named — a shared author line, a house tool, a group
scoring its own product. In `sec-what-a-reference-is-for`, a short paragraph
stating what the chapter found, naming the comparisons that stood apart (A9
gives one), and drawing the consequence: that the field has no arbitration,
which is the reason the closing choice between a reference per use and a
labelled maximal set cannot be settled on the evidence. That last step is what
the close currently asserts without support.

---

## B. Passages that report rather than argue

### B1. Five sections in 1,533 words where two should be one argument. Lines 760-828

| section | words | paragraphs |
|---|---|---|
| `sec-surplus-models` | 282 | **1** |
| `sec-isoform-count` | 243 | **1** |
| `sec-which-annotation` | 293 | 2 |
| `sec-reads-astray` | 396 | 3 |
| `sec-quant-vs-id` | 319 | 2 |

Five headings in 1,533 words, two of them with a single unbroken paragraph
underneath. `sec-surplus-models` is the plainest case: one paragraph of fourteen
sentences carrying two papers, five numbers with their denominators, a
dependence declaration and a cross-reference, with no internal joint at all.
`sec-isoform-count` names four benchmarks in one paragraph and concludes "The
question has no score to report." Both announce a claim their one paragraph
cannot develop. `sec-reads-astray` is paragraphed and is the only one of the five
that reads.

The record counts justify the words; the heading density does not.

**Do:** make them two sections with internal structure, split at the real seam,
which is **what has to be true for the question to have an answer** rather than
larger-against-smaller. The larger/smaller split does not work: `sec-surplus-models`
holds both directions (A8), and the sarantopoulou removal test prices a surplus
while sitting in `sec-isoform-count`. The seam that does work is:

- *what the annotation costs a read assigner and a quantifier* —
  `sec-reads-astray`, `sec-which-annotation`, and the LIQA and removal-test arms;
- *why none of it settles the question* — the mismatched units of
  `sec-isoform-count`, the noise simulation's opposite direction, and
  `sec-quant-vs-id`'s ceiling with its scope attached (A2).

That also puts the two directions in separate places where a pointer cannot
confuse them, which is A8's fix.

### B2. `sec-isoform-count` asserts the incomparability instead of showing it. Line 776

> The obvious suspect is a gene carrying many annotated isoforms. That suspicion
> has been tested in designs whose units do not convert into one another. One
> simulation sorted transcripts into bands by the isoform count of the gene each
> belonged to [@zhang2017isoformtools]. Scored against GENCODE v25, accuracy fell
> across those bands. Another binned genes by their own annotated isoform count,
> against a synthetic dataset of 30 million reads [@kanitz2015isoformabundance].
> Most quantifiers came out least accurate on the single-isoform genes, and above
> that bin the isoform count made little difference.

The claim is in sentence two, which is right. Then four entries follow and the
claim is never demonstrated. A reader sees one study find accuracy falling with
isoform count and the next find it flat, and reads a wash. The records say
something sharper and the chapter has it. CAT-391's note: "The unit also differs:
here genes are binned by their own annotated isoform count, while CAT-346 bins
transcripts by their gene's count, so the chapter cannot pool them," and "what
these authors state is a small effect with one exception at the single-isoform
end, **which is the opposite end of the range from where CAT-346 finds its
loss**."

So the two are not a wash: they disagree, and they disagree at opposite ends of
two different axes. That is the argument, and it makes the verdict earned rather
than announced.

**Do:** name each design's unit as you report it, and say that the one place both
have a reading is the single-isoform end, where they point opposite ways.

### B3. `sec-second-platform`'s governing claim covers one of its four studies. Line 1041 (W7)

> Every reproduction figure here comes from a second donor, a second protocol on
> the same RNA, a second platform on the same samples, or a larger short-read
> cohort. Where a study reports by class, the rate falls as the structure gets
> further from the annotation.

The first sentence is the right claim and holds for all four studies. The second
does not: only the breast resource reports by class here (89, 62, 41 per cent),
and the by-class retention gradient is in the *previous* section,
`sec-curating-an-atlas` (100, 78.9, 44.2, 41.1 per cent). So the sentence
announces a pattern the section cannot show, and the paragraphs that follow
become catalogue entries — most plainly the cortex one (line 1064):

> A cortex Iso-Seq catalogue ran seven donors, three fetal and four adult. It
> called 11,913 of its 32,745 full-length transcripts of annotated genes novel
> against GENCODE v31, or 36.4 per cent [@leung2021cortex]. Of those, 53.78 per
> cent came back when a subset of the same samples was sequenced on Nanopore at
> 40.7 million reads.

Topic sentence, number, denominator, next.

**Do:** cut the second sentence, or merge `sec-curating-an-atlas` into this
section so the claim has its evidence. The first sentence governs alone and is
what earns the section: there is no replication in this literature, only second
measurements on the same material — which is also the claim C1 needs.

### B4. `sec-nonhuman`'s third paragraph: five facts, no claim, and an anaphor with no referent. Line 1172

> It also reports the complement: about 20 per cent of the loci in the Ensembl
> reference went undetected across its 19 tissues [@guan2022chicken]. Scored
> against other catalogues, it matched over 89 per cent of an earlier chicken
> study's novel transcripts [@guan2022chicken]. Over 80 per cent of its own long
> non-coding RNAs matched a short-read catalogue from 364 chicken transcriptomes
> [@guan2022chicken]. Complete and partial matches are counted together in both,
> so neither counts transcripts recovered [@guan2022chicken]. **The two also run
> in opposite directions.** The paper also names a comparison it could not make,
> with an earlier PacBio chicken annotation that was not available to it
> [@guan2022chicken].

Six sentences, five unrelated facts, no claim holding them. And "The two also run
in opposite directions" has no referent a reader can fix: the nearest candidates
are the 89 and the 80 per cent, both high and pointing the same way.

**Do:** name the two and say why, or cut the sentence. Then cut the paragraph to
the one fact that bears on the section's claim — 20 per cent of the reference's
own loci not detected at all, which is the complement of a novel fraction and
the strongest non-human fact in the chapter.

### B5. `sec-benchmark-truth`'s second paragraph is leftovers with a broken opening. Line 1294

> Its long unspliced members carry no splice sites, so low precision on them is
> read as false variability at transcript start and end sites
> [@pardopalacios2024lrgasp].

"Its" opens a paragraph. The nearest plural antecedent is five sentences back,
across a paragraph break, in "The panel is of limited complexity." The paragraph
then runs four facts — unspliced members, PacBio reaching 100 per cent
sensitivity, 33.01 against 82.17 per cent ERCC detection, tools reporting between
28 and 136 spike-ins — with no claim. The section's argument ("Where there is no
truth a benchmark builds one, and this one built four") is complete at the end of
paragraph one, and the section has only two.

**Do:** name the spike-in panel at the paragraph opening, and move the one fact
that argues — quantification tools disagreeing by a factor of five about how much
of a *known* panel was present — into paragraph one or into `sec-lrgasp`. Cut the
rest. That leaves `sec-benchmark-truth` at about 200 words, at which point it
should be `sec-lrgasp`'s closing paragraphs rather than a section.

---

## C. Points the chapter had the records for and used as catalogue entries

### C1. The measurement half of novelty. `sec-what-novel-means`, line 1214

> That run gave 33,920, 25,061 and 31,426 transcripts from the three platforms,
> only 8,010 of them shared by all three [@zheng2026isopedia].

One person's RNA, three platforms, and the shared set is **23.6 per cent of the
PacBio output, 25.5 per cent of the Illumina and 32.0 per cent of the Nanopore**
— fewer than a third of any one platform's transcripts, and under a quarter of
two of the three. (CAT-274's note says "under a quarter of any one platform's
output," which is false for two of the three; the arithmetic above is from the
chapter's own four numbers and is the version to use.)

What the chapter does not state is the inference, which CAT-274's note otherwise
has right: this "bounds how much of a catalogue is a property of the
transcriptome rather than of the measurement."

That is a second thesis the chapter has the records for and never states. The
section argues, correctly and well, that novel is a relation to a chosen
*reference*. This fact says the catalogue is also partly a property of the
*instrument*, and the chapter has the same shape twice more: the renal carcinoma
protocol comparison in `sec-second-platform` (26,834 novel isoforms on PCR-cDNA,
14,544 on direct RNA, 13,336 in a cell line, "under 40 per cent, detected in all
three datasets") and the mouse arm of the cortex study ("over half the isoforms
robustly detected on the long-read platform did not come back out of a short-read
assembly"). Three cohorts, one shape, each reported as a reproducibility caveat
on its own catalogue.

The section ends instead on "A novel count with no reference named is not a
result but half of one" — the reference half only, which leaves the chapter's own
sentence literally half-finished.

**Do:** give the measurement half its own sentence at the end of
`sec-what-novel-means`, with the correct arithmetic, and let it govern
`sec-second-platform`, where the renal and cortex figures already sit. That is
the claim B3's section is missing.

### C2. `sec-conventions`' topic sentence describes a different paragraph. Line 595

> Of everything that separates the two conventions, size separates them most
> sharply. Counted as unique transcription start sites at protein-coding genes
> in GENCODE release 48, MANE Select and Ensembl Canonical come to less than a
> seventh of the comprehensive set. GENCODE Primary, GENCODE Basic and the
> functionally protein-coding subset each add roughly 20,000 transcripts
> [@srikanth2026crispri].

The paragraph does not separate the two conventions from each other at all. It
shows them to be **the same size** and both to be a seventh of the comprehensive
set. ("Each add roughly 20,000 transcripts" also has no stated baseline — add to
what?)

The real claim is the opposite of the one printed, and it is the better claim for
a chapter about policy: the choice that moves a catalogue's size sevenfold is not
between one-per-gene conventions, which are interchangeable on size, but between
any convention and the comprehensive set. The paragraph that follows then lands —
two defensible one-per-gene rules disagreeing on a seventh of genes matters
precisely because size does not separate them.

**Do:** restate the topic sentence as what the numbers show, and give the 20,000
a baseline.

### C3. A cross-reference that promises a price the target does not pay. `sec-gencode-refseq`, line 408

> Both cohorts are European-ancestry, which @sec-ancestry prices, and one
> project's own pipeline placed the variants on the assembly.

`sec-ancestry` prices ancestry for *catalogue content* — which structures get
discovered — and says of its central result "That is a direction of enrichment,
**with no effect size attached**." It never returns to variant-consequence
concordance, and it is 680 lines away. So the pointer promises a price that is
not there, and a reader who follows it finds a direction without a magnitude.

**Do:** the honest minimum is to drop "prices" for something the target can
support — "which @sec-ancestry returns to" — since `sec-ancestry` has no effect
size to lend. Anything stronger (that a European-only cohort is the condition
under which two annotations look most alike) is an inference no record in the
file carries, and would need its own claim first. CAT-472's note says the
juxtaposition of the capture design against the ancestry results "is the book's
own juxtaposition to make in its own voice," which licenses naming the two facts
side by side but not a direction for the bias; the paper itself does not state
which way the capture pushes, and the chapter correctly says so.

---

## D. The joins

### D1. The same set twice, 585 lines apart, under two descriptions, with no link either way

`sec-quant-vs-id`, line 821 (W6):

> Mouse short-read libraries were quantified against the full RefSeq annotation
> of about 160,000 transcripts and against an **11,970-transcript curated
> sample-specific set** [@tardaguila2018sqanti].

`sec-filtering`, line 1406 (W9):

> Applied to a **16,104-transcript** mouse neural PacBio transcriptome, a
> combined machine-learning and intra-priming filter removed 4,134 novel
> transcripts, leaving **11,970**.

One set, introduced twice as new, with no cross-reference in either direction.
The adjective is not the defect — CAT-332's own claim says "curated
sample-specific transcriptome," so the chapter is faithful to its record, and
CAT-309's claim also says "a curated set of 11,970 models." The defect is the
missing link: the reader of `sec-quant-vs-id` is handed a number whose
construction, and whose bearing on the chapter's argument about inclusion rules,
is 585 lines away.

The same study appears a third time, in `sec-tool-disagreement` at line 1366,
where the ToFU output is "about 16,000 transcripts." That this is the same object
as `sec-filtering`'s 16,104-transcript transcriptome is **an inference from
CAT-308's note** ("took ToFU, the middle of the three outputs, as their own
starting point") and not something either record states. If it holds, the
chapter's pipeline-disagreement example and its filter-cost example are the same
output, and three sections run on one paper with no pointer between any of them.

**Do:** in `sec-quant-vs-id`, call it the filtered set of `@sec-filtering`. In
`sec-tool-disagreement`, cross-reference `@sec-filtering` for what became of the
middle output — which also delivers A3. Ask research to confirm or deny the
16,000/16,104 identity rather than writing it.

### D2. One paper under four indefinite descriptions

`su2024assessment` appears as "In one assessment" (line 797, `sec-quant-vs-id`),
"A second group answered the same absence by writing its own simulator" (line
1328, `sec-outside-benchmarks`), "One assessment scored twelve methods on sixteen
synthetic spike-in datasets" (line 1363, `sec-tool-disagreement`) and "One
assessment's authors measured pairwise overlap" (line 1387, same section). Four
introductions, no identification, three sections. A reader cannot know that the
completeness ceiling, the own-simulator design, the two-orders-of-magnitude
spread and the browser re-inspection are one paper — and the dependence lives
with the second of the four. This is what makes A2 possible.

**Do:** name it once, in the earliest section, and refer back.

### D3. "The consortium" is used 460 lines before the consortium is introduced, and a different consortium has already appeared

First definite use: `sec-curation-audit`, line 768, "GENCODE's expert staff
annotated the loci from the consortium's long-read data." Then `sec-quant-vs-id`,
line 813, "given an annotation the consortium calls inaccurate." The exercise is
not named until `sec-lrgasp` at line 1229 — and `sec-translation-evidence` (line
169) has already introduced "A consortium led by the annotation projects," a
different one, while ENCODE4 is a third.

**Do:** name the exercise at its first use and cross-reference `@sec-lrgasp`, or
move `sec-lrgasp` earlier. The second is probably right for other reasons: see E.

### D4. "The release paper this chapter cites for that project's own totals," with no pointer. `sec-curation-audit`, line 769

The chapter cites four GENCODE release papers. Two other sections make the same
reference *with* a pointer — `sec-ancestry` ("the release paper this chapter
cites in @sec-gencode for that project's own figures") and
`sec-what-a-reference-is-for` ("which are @sec-gencode and @sec-curation-audit").
This one has none, so the anaphor does not resolve.

### D5. The CHESS assembly total, stated twice as though new

`sec-per-gene-counts`, line 38: "assembled over 30 million distinct transcripts
from thousands of GTEx samples at some 700,000 genomic locations." Twenty-five
lines later, `sec-what-counts-as-noise`: "Assembly across the GTEx samples
produced 30,467,424 transcripts, 62 per cent of them single-exon." Same writer
(W1); the plan told them to "state the counts here and send the reader on."

**Do:** second mention becomes "Of those 30,467,424 transcripts, 62 per cent were
single-exon."

### D6. 149 and 89 absent gene bodies, described in near-identical words, with no relation stated

`sec-annotation-growth`, line 285: "Of the gene bodies present in both the 2019
and 2021 releases, 149 were absent from 2023." `sec-churn`, line 333: "Counted on
those sampled Ensembl releases, 89 protein-coding gene bodies carried in both
2019 and 2021 were absent from the 2023 one."

Two numbers for what reads as one event, 48 lines apart, same writer. CAT-141 is
all gene bodies; CAT-137 the protein-coding ones. The chapter does exactly the
right thing twenty lines earlier — "The 2,038 genes that differed by at least half
are a subset of that 28.1 per cent, not a group beside it" — and misses it here.

**Do not write "89 of those 149."** Neither record states a subset relation, and
it need not hold: a biotype reassignment can take a gene body out of the
protein-coding count without removing it from the annotation, which is the
mechanism CAT-137 itself describes for the gene that left and returned. **Do:**
state the two counting rules in the chapter's own house style ("one counts all
gene bodies and the other only the protein-coding ones, and no source relates
them"), and ask research whether the relation is anchorable.

### D7. 87,852 restated as new

`sec-annotation-growth`, line 298: "its results 87,852 from its own integration of
the release files." `sec-churn`, line 310: "and its own first release held 87,852
models." Legitimate as a denominator reminder, but written as a fresh fact.
**Do:** "the 87,852 of @sec-annotation-growth."

### D8. The opening and the closing section share their load-bearing clause

Opening, line 11: "**Depth alone could inflate reference transcript sets by
millions of models**, so the decision facing every catalogue is editorial rather
than technical [@monzo2025challenges]."

`sec-what-a-reference-is-for`, line 1496: "A Perspective written jointly by
annotators and benchmarkers warns that **depth alone could inflate reference sets
by millions of models**, which turns the question from whether novel transcripts
are real into what a reference annotation is for [@monzo2025challenges]."

A bookend should return changed. This one returns verbatim, and the second
instance is where the source's dependence is finally disclosed (A10).

**Do:** let the opening pose the question in the book's voice without the source,
and let the closing section be where the Perspective is first met, with its
dependence attached.

### D9. The opening is a third of the length the plan asked for

About 52 words against the plan's "about 150 words… on a catalogue as an editorial
product." The two sentences there do not state the chapter's thesis (a count is
the output of a policy), do not mention non-independence (A11), and hand the
framing straight to a cited source (A10). Of everything in this review this is
the cheapest fix with the largest effect: the chapter's three consequences and
its fourth argument are all in `PLAN.md` in publishable form, and none of them is
in the chapter's opening.

---

## E. Section boundaries and order

**The chapter's second thesis arrives eight sections after its evidence.**
`sec-what-novel-means` is section 31 of 38 and opens:

> Novel is not a property of a transcript. It is a relation between a transcript
> and the one reference it was scored against. Change the reference and the
> answer changes, while the transcript does not.

Before it the reader has been through ENCODE4, the GTEx survey, four catalogues'
novel fractions, a reporting-threshold study, a cardiac atlas, second platforms
and donors, the ancestry cohort and the non-human catalogues — about 3,700 words,
eight sections, each reporting a novel fraction against a reference the reader has
not been told is arbitrary. The chapter notices this itself:
`sec-novel-fraction` closes by pointing *forward* to its own thesis
("@sec-what-novel-means measures the first by rescoring transcripts that do not
themselves change"), which is the sentence a section writes when its claim has
been put after it.

**Do: move `sec-what-novel-means` to immediately after `sec-quant-vs-id` and
before `sec-encode4`.** Nothing in it depends on the eight catalogue sections — it
is one preprint rescoring one individual's assemblies — and with it in front those
eight become instances of a stated claim rather than a tour of catalogues.
`sec-novel-fraction`'s closing line then becomes a back-reference, which is what
it wants to be. This is the single change that most improves the chapter and it
costs no words.

**Thirty-eight sections for 15,443 words is one every 406 words, and in three
places that is too many:**

- **Merge into two:** `sec-surplus-models`, `sec-isoform-count`,
  `sec-which-annotation`, `sec-reads-astray` and `sec-quant-vs-id`, split at the
  seam B1 names rather than larger-against-smaller. Five headings in 1,533 words,
  two of them with one paragraph underneath, is the worst stretch in the chapter.
- **Merge:** `sec-curating-an-atlas` into `sec-second-platform`, which supplies
  the by-class evidence `sec-second-platform`'s governing sentence needs (B3).
- **Fold:** `sec-benchmark-truth` into `sec-lrgasp` after B5's cut, which leaves
  it at about 200 words.
- **Consider moving `sec-lrgasp` earlier**, which also fixes D3. The chapter calls
  it "the closest thing this chapter has to an arbitration," and an arbitration
  that arrives at section 32 cannot arbitrate the thirty-one sections before it.

**No section should be split.** The two longest, `sec-variant-annotation` (631)
and `sec-curation-audit` (553), hold one argument each and are paragraphed into
four and five.

---

## F. Where the length is

All figures by `scripts/wordcount.py` on each section's body, so they are
comparable with the plan's budgets and with the 15,443 total. Section bodies sum
to 15,121; the remainder is headings, the opening passage and the draft callout.
**Thirty-one of 38 sections are over budget, seven under; net +1,371.**

| writer | sections | net over |
|---|---|---|
| W3 | `sec-gencode-refseq`, `sec-variant-annotation`, `sec-mane`, `sec-mane-growth` | **+400** |
| W8 | `sec-nonhuman`, `sec-what-novel-means`, `sec-lrgasp`, `sec-benchmark-truth`, `sec-outside-benchmarks` | +230 |
| W7 | `sec-reporting-choices`, `sec-curating-an-atlas`, `sec-second-platform`, `sec-ancestry` | +192 |
| W4 | `sec-conventions`, `sec-appris`, `sec-clinical-coverage`, `sec-egasp` | +180 |
| W6 | `sec-quant-vs-id`, `sec-encode4`, `sec-gtex-long-read`, `sec-novel-fraction` | +162 |
| W9 | four sections | +95 |
| W1 | five sections | +81 |
| W5 | five sections | +57 |
| W2 | three sections | **-26** |

The five largest single overruns are `sec-ancestry` (+117), `sec-variant-annotation`
(+111), `sec-mane-growth` (+108), `sec-mane` (+102) and `sec-outside-benchmarks`
(+93).

**W3's +400 is argument, not padding.** `sec-variant-annotation` is the best-argued
section in the chapter: two independent runs of one experiment, the one fact that
makes them comparable and the three that do not, and a refusal to average the 30
and the 44 per cent. `sec-gencode-refseq` earns its words on the dependence
passage alone, which is the model the rest of the chapter should follow. W3's
release and denominator bookkeeping is load-bearing, because the chapter's thesis
is that a number without its rule is unusable.

**Where the words are not earned:** the ~970 words of provenance arithmetic (A11)
are over-priced by roughly a third until the general claim exists, because most
of those sentences are the same sentence about a different paper. "Denominator"
appears 11 times, "those authors" 20. The bookkeeping caveat has become the
default closing move of nearly every paragraph, and that rhythm — topic sentence,
study, bracket, moral — is what makes W5's, W7's and W8's blocks read as
catalogue even where the facts are right.

**Rough budget for the revision.** B1's merge saves no words but converts five
headings into two arguments. B4 and B5 cut about 150 words of unclaimed facts.
The provenance arithmetic, once it has a claim to belong to, can lose about 250
by stating the pattern once and compressing eight of the weaker byline sentences
to a clause. A11's new paragraph and D9's rewritten opening add about 250. Net:
roughly 15,150 words with two more arguments in it than the current 15,443
carries — which is still above the plan's ceiling, and defensibly so once the
fourth argument is actually made.

---

## Promotions needed before six of these fixes can be written

Notes are not citable, so these are research tasks, not writer faults.

| record | what the note carries, and no claim does | blocks |
|---|---|---|
| CAT-308 | the comparers took ToFU, one of the three outputs, as their own starting point, so the three-way spread is not an independent comparison | A3, D1 |
| CAT-487 | L97: the same ranking of the three annotations held under a third-party aligner, which bounds the stake | A5(a) |
| CAT-123 | ClinVar's variants were reported against transcripts chosen by submitting laboratories, so the benign-to-pathogenic gradient is not independent of the convention tested | A7 |
| CAT-333 / CAT-499 | what was compared is a platform and third-party tools, not a tool of the authors' own | A5(b) |
| CAT-298 | two of the benchmark's authors, Du and Ritchie, are on the consortium's author line, in a section headed "outside the consortium"; and bambu, the winner on the full-data arm, is not an author's tool | A4 heading, A6 |
| CAT-346 | `zhang2017isoformtools` overlaps `zhao2015annotations` at two names, Zhang and Zhao, "so the two results are not independent" — and the chapter uses both, in `sec-isoform-count` and `sec-reads-astray`, with no relation stated | B2, A9 scope |
| CAT-210 | the paper publishing GENCODE as 3.7 times RefSeq is GENCODE's own, which the chapter's very first comparison needs | A11 |

Two further items for research rather than promotion: whether CAT-137's 89 and
CAT-141's 149 stand in a subset relation (D6), and whether the "about 16,000"
ToFU output and the 16,104-transcript transcriptome are one object (D1).
