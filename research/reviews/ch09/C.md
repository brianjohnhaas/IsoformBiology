# Records review: CAT-161 to CAT-219 ("annotation as process")

Reviewer C, claim records against their sources. Brief 2 contract.
59 records, 18 source documents. Every cited line was opened and read in
`papers/<id>/content.lines`. No `research/*.yml` file was edited, and no
replacement claim sentence appears below.

## What was done

Each cited line was fetched on its own with `paperclip cat ... --lines N-N`,
and where the surrounding paragraphs were needed to judge scope, a narrow range
around it as well (the section heading above a cited line decided two of the
findings). Nothing was piped through `cut`.

Two mechanical checks then ran over the block:

- **Digits.** A script asserted that every digit string in every `claim:` occurs
  on that record's own cited lines. It came back clean for all 59 records except
  publication-year descriptors ("that 2016 report", "that 2024 audit") and one
  false positive on a cross-reference to record id CAT-200. This is a substring
  test, so a short number can pass by coincidence — "56" in CAT-216 passes only
  because an unrelated "up to 56%" sits on the same line — and it cannot see
  whether a number means what the claim says it means. Both limits bit: all
  seven defects below are semantic.
- **Source metadata.** `meta.json` was read for all 18 documents (`cat`, not
  `grep`, because `paperclip grep` returns no matches against `meta.json`) and
  compared field by field with each record's `source:` block. Result in its own
  section below; nothing is wrong.

---

## Verdict table

| id | verdict |
|---|---|
| CAT-161 | qualifier lost |
| CAT-162 | ok |
| CAT-163 | ok |
| CAT-164 | ok |
| CAT-165 | ok |
| CAT-166 | ok |
| CAT-167 | ok |
| CAT-168 | ok |
| CAT-169 | qualifier lost |
| CAT-170 | ok |
| CAT-171 | ok |
| CAT-172 | ok |
| CAT-173 | ok |
| CAT-174 | ok |
| CAT-175 | ok |
| CAT-176 | ok |
| CAT-177 | ok |
| CAT-178 | ok |
| CAT-179 | ok |
| CAT-180 | ok |
| CAT-181 | scope too wide |
| CAT-182 | ok |
| CAT-183 | scope too wide |
| CAT-184 | ok |
| CAT-185 | ok |
| CAT-186 | ok |
| CAT-187 | ok |
| CAT-188 | ok |
| CAT-189 | ok |
| CAT-190 | ok |
| CAT-191 | ok |
| CAT-192 | ok |
| CAT-193 | ok |
| CAT-194 | ok |
| CAT-195 | ok |
| CAT-196 | ok |
| CAT-197 | ok |
| CAT-198 | ok |
| CAT-199 | ok |
| CAT-200 | ok |
| CAT-201 | qualifier lost |
| CAT-202 | ok |
| CAT-203 | ok |
| CAT-204 | ok |
| CAT-205 | ok |
| CAT-206 | ok |
| CAT-207 | ok |
| CAT-208 | ok |
| CAT-209 | ok |
| CAT-210 | ok |
| CAT-211 | ok |
| CAT-212 | ok |
| CAT-213 | ok |
| CAT-214 | ok |
| CAT-215 | ok |
| CAT-216 | ok |
| CAT-217 | number wrong |
| CAT-218 | ok |
| CAT-219 | qualifier lost |

52 `ok`, 7 defects. No `cannot check`: every document was full text at the lines
cited, and every cited line still held what the record said it did.

---

## Detail blocks

```
CAT-161  qualifier lost
  claim says: "level 2 means manual annotation alone"
  source says: level 2 means manually annotated, and the same line then splits
    level 2 in two: some of its transcripts have been merged with models from
    Ensembl's automatic pipeline, the rest are HAVANA-only. The record means
    "alone" as "without the RT-PCR-seq validation that defines level 1", but
    placed beside the record's own level-3 wording ("only Ensembl's automatic
    pipeline produced") it reads as "no automatic input", which the line
    contradicts for part of level 2.
    Everything else is exact: 9,019 / 118,657 / 33,699, the RT-PCR-seq
    condition on level 1, and the three-independent-strategies condition on
    level-1 pseudogenes.
  lines read: PMC3431492 L25
```

```
CAT-169  qualifier lost
  claim says: "about 62 per cent of human protein-coding loci had at least one
    polyadenylation feature annotated, up by about 10 per cent on release 3c"
  source says: two different measures, which this sentence fuses into one. The
    cited line itself defines a polyadenylation feature as signals plus sites,
    and then reports the roughly 10 per cent rise between releases 3c and 7 for
    genes carrying at least one such feature, and separately the roughly 62 per
    cent for loci carrying one or more polyA sites. Sites are the narrower of
    the two, so the rise is not a rise in the 62 per cent. The line also does
    not say whether the 10 per cent is relative or in percentage points.
    Second half: the record makes the fall in mean transcripts per polyA site
    a consequence of the transcript count outgrowing the end-site evidence. The
    line states the two as concurrent ("as"), not causal.
  lines read: PMC3431492 L49 (which carries both the feature definition and
    both figures), L51
```

```
CAT-181  scope too wide
  claim says: "they count 110,309 protein-coding transcripts on the primary
    chromosomes and unplaced scaffolds"
  source says: that counting region is stated in the legend of the table whose
    row the record cites, and the legend is not in `lines:`. The record cites
    the row itself (which carries the release label and the four counts) and
    the biotype sentence. So the region is real but unanchored, and the paper is
    not consistent about it: an earlier line says the discussion counts only
    genes on the primary chromosomes, the table legend adds unplaced scaffolds
    while excluding alternative ones, and the body sentence that restates the
    same 110,309 names the primary chromosomes alone. Which of the two readings
    produced the number cannot be settled from the paper, and the record picks
    one silently.
    The 33,750 and 20,933 biotype counts, the v41 attribution and the 110,309
    are all correct, and the 110,309 is correctly described as a count of
    transcripts whose own biotype is protein-coding.
    Knock-on for the record's note: the note forbids dividing CAT-181 into
    CAT-180 on two grounds, differing scaffold rules and differing counting
    units. Only the second is established, and it alone is decisive — 110,309
    counts transcripts labelled protein-coding, 167,599 counts every transcript
    at a protein-coding gene. The first is not established either way: GENCODE's
    own release-41 table states no scaffold rule at all, excluding only
    readthrough loci spanning several protein-coding genes.
  lines read: PMC10614308 L36, L37, L41, L42, L43; PMC9825462 L90
```

```
CAT-183  scope too wide
  claim says: "At the time of that 2012 report the result was 6,057 non-coding
    transcripts across 4,421 human genes"
  source says: the four grounds the record lists for a non-coding label are
    introduced as applying to "some of" the long non-coding transcripts the
    project had been adding. The 6,057 and 4,421 then arrive as the totals for
    RefSeq human non-coding transcripts and the genes carrying them, not as the
    output of those grounds. Calling the total "the result" of the rule hands
    the whole class to a rule the line applies to part of it.
    The clause this chapter actually wants — 1,134 non-coding transcripts
    sitting at 797 loci RefSeq nonetheless calls protein-coding — is exact.
  lines read: PMC3245008 L67
```

```
CAT-201  qualifier lost
  claim says: "At gene level the best automatic methods in EGASP recovered most
    of the manually annotated loci: Ensembl reached 71.6 per cent sensitivity
    against 69.6 per cent for the best combined aligner-predictor"
  source says: the cited line sits under the heading for category 3, the
    expressed-sequence-based methods, so 71.6 against 69.6 is a comparison
    inside one category of submissions, in the coding-sequence evaluation, not
    across EGASP. The paper's cross-category statement is on an uncited line and
    says that exactly two methods cleared 70 per cent gene-level sensitivity,
    JIGSAW and Ensembl, and that of those two JIGSAW was the more sensitive. So
    71.6 is not the gene-level ceiling in EGASP, and a chapter sentence of the
    form "the best method managed 71.6 per cent" would be wrong. The paper's own
    discussion is looser again, putting gene-level coding-structure prediction
    at up to 80 per cent of genes in at least one transcript.
    Exogean's 80.8 per cent specificity at 63.2 per cent sensitivity is exact,
    and the record correctly keeps it attached to a different program from the
    71.6. See also item 3 of the checklist section, where the research note
    fuses the two.
  lines read: PMC1810551 L96 (heading), L97-L100, L78, L131
```

```
CAT-217  number wrong
  claim says: "28.1 per cent of genes differed by 5 per cent or more between
    RefGene and Ensembl, and a further 9.3 per cent, which that paper equates
    to 2,038 genes, differed by at least half"
  source says: the line gives the 9.3 per cent as a share of the 28.1 per cent
    group, not as a group beside it ("among them"). And on any reading the genes
    differing by half or more are a subset of those differing by 5 per cent or
    more, so "a further" is wrong under both of the paper's own inconsistent
    accounts of that percentage.
    The record's note already catches the source's inconsistency — 2,038 is 9.3
    per cent of the common-gene total rather than of the 28.1 per cent subset —
    and correctly tells the writer to state the count instead of either
    percentage. The claim sentence then states a percentage anyway, with the
    wrong set relation.
    Two items for the note rather than the claim. The source gives its
    common-gene count three ways, not two: 21,958 in the abstract, results and
    summary; 21,598 where the three-way overlap is described and the analysis
    set defined; and 25,958 in the discussion. The note records only the first
    two. And it is the discussion line that proves the inconsistency is the
    source's own, because there the 9.3 per cent is explicitly a share of the
    common genes.
    The 20 per cent zero-count figure, the 16.3 per cent identical counts and
    the PIK3CA case (1,094 reads against 492 in liver) are all exact.
  lines read: PMC4339237 L8, L35, L36, L37, L39, L60, L90, L95
```

```
CAT-219  qualifier lost
  claim says: "mappability, the fraction of reads simulated from a transcript
    that align back to that transcript and nowhere else" / "At a simulated read
    length of 100 bases"
  source says: two problems, both about what the metric is rather than what its
    value is.
    (1) "And nowhere else" makes the metric stricter than it is. The methods
    line splits a read that maps to several places, giving each location a
    reciprocal share, and mappability is that fractional sum over the reads a
    transcript generates. A read landing on its own transcript and one other
    contributes a half, not nothing. The paper's own shorthand carries no
    uniqueness condition: the fraction of reads aligned to the original
    transcript.
    (2) The read length is on no cited line. The methods line says the
    computation was run with sliding windows of 50, 100 and 150 bases, and the
    results line reports that mean mappability moves with read length. The
    statement that the 0.58 and 0.44 pair is the 100-base figure appears only in
    the legend of Figure 2, which this project does not allow as an anchor.
    Context the record omits, which matters for how the chapter may use it. The
    paper measures the cause of low mappability and it is not catalogue size: it
    reports more transcripts per gene in RefSeq than in GENCODE (4.09 against
    3.74) and fewer unique exons per gene (70.4 per cent against 85.5), it says
    RefSeq's transcripts are aggregated at shared loci, and it explains RefSeq's
    weak response to longer reads by its transcripts sharing exons. Its
    mappability ranking runs NONCODE, then GENCODE Basic, then full GENCODE,
    then curated RefSeq, then full RefSeq — so full RefSeq is last and full
    GENCODE is ahead of both RefSeq sets. The paper gives no transcript count
    for GENCODE at all (it gives 160,796 for RefSeq and 73,442 for curated
    RefSeq), so the record's framing sentence, that mappability measures the
    cost of a large annotation, cannot even be tested against this paper. What
    the paper supports is the Basic-against-full GENCODE pair and the
    within-RefSeq pair, each a filtered subset against its own parent.
    The 0.58 and 0.44, the low-mappability peak in RefSeq coming from
    automatically annotated transcripts that the curated subset excludes, and
    the four release identities in the note are all exact. The note's
    "differential-expression performance rises monotonically with it" is also on
    the paper, but drops the exception the source names for one of the five
    pipelines.
  lines read: PMC8501603 L26, L28, L69, L80, L81, L85
```

---

## Source metadata: checked, and right

`meta.json` was read for all 18 documents and diffed against every record's
`source:` block on title, DOI, journal and year.

- **Titles and journals match everywhere**, up to one capitalisation
  normalisation ("Nature genetics" in the corpus, "Nature Genetics" in the
  record).
- **Two DOI substitutions**, both deliberate and both declared. The Ribo-seq
  ORF consortium records (CAT-191 to CAT-197) cite the journal DOI while the
  lines read are the 2021 preprint's, and the selenoprotein records (CAT-212,
  CAT-213) do the same against the 2024 preprint. Both carry `preprint: true`
  and both say so in `note:`. This is exactly the case SCHEMA says the gates
  cannot see, and it is handled correctly.
- **Five year offsets, all benign.** Five annual database papers carry a record
  `year` one later than the corpus `pub_year`: RefSeq 2012 (corpus 2011),
  RefSeq 2016 (2015), GENCODE 2021 (2020), GENCODE 2023 (2022), GENCODE 2025
  (2024). In each case the record's year is the journal issue year and the
  corpus year is the online date, and each record carries
  `metadata_source: crossref`, so none of this was written from memory. Worth
  stating only because a later reader diffing records against the corpus will
  hit five apparent errors that are not errors.
- One cosmetic residue: the GENCODE 2025 records (CAT-175, CAT-178) carry
  bibkey `mudge2024gencode` with `year: 2025`.

Nothing here changes a verdict.

---

## The checklist in `research/reviews/notes-ch09.md`

The dispatch named five assertions to test. Six are treated below, because the
"two figures that look contradictory" item is two separate pairs and they do not
get the same answer.

**1. "CAT-218: an older annotation release beat a newer, larger one on three
ground truths" — HOLDS, and the record is more conservative than the note.**
PMC8969366 says it in each of the three results sections separately: for
titration monotonicity the older RefSeq's mean squared error is lower than both
the newer RefSeq's and Ensembl's whether or not filtering was applied and
whether or not the comparison was restricted to common genes; for TaqMan it
gives the higher correlation across all samples and all three normalisation
methods; for microarray it gives the highest correlation in every comparison.
The discussion, which is the line CAT-218 actually cites, hedges to "almost all
the comparisons", and the record follows the hedge rather than the stronger
sections. Nothing to correct.
Two things the note does not carry. First, "larger" is established for the human
annotation only on an uncited line, which also warns that the older set is **not
a subset** of the newer one — new genes were added and existing ones modified —
so this is not a clean nested-size comparison. The 3.6-to-7.8-million figures
the record does carry are vertebrate mammalian RefSeq, which its note states.
Second, Ensembl is the third arm of the same experiment and lost both
comparisons, so the paper supports two results, "newer RefSeq worse than older
RefSeq" and "Ensembl worse than either RefSeq", and does not reduce them to one
size effect.

**2. "CAT-219 gives the mechanism" for CAT-218 — an untested inference of the
note's, which neither paper makes.** Both records are sound on their own; the
link between them is the problem, and it is the most consequential item in this
block because the chapter would state it as a finding.
What is true: the two papers compare different things. CAT-218 sets two RefSeq
releases and one Ensembl release against three ground truths; CAT-219 sets two
annotations against their own filtered subsets on a computed property. Neither
paper cites the other or draws the connection. CAT-218's authors advance a
different mechanism on the cited line — transcript-reconstruction errors
entering RefSeq once short-read data joined its pipeline — and present it as a
suspicion. And CAT-219 measures its own mechanism, which is exon sharing and
transcripts per locus rather than catalogue size, and never computes mappability
for two releases of one annotation, which is the comparison CAT-218 is about.
What is also true, and is why this is "untested" rather than "refuted": the two
are compatible. CAT-219 traces RefSeq's low-mappability peak specifically to
automatically annotated transcripts, and CAT-218's suspected cause is
pipeline-generated models from short-read data. A chapter could say that the two
results point the same way. It cannot say that one is the mechanism of the
other, and it must not borrow CAT-219's 0.58-against-0.44, which is a GENCODE
pair, as the quantity behind a RefSeq result.
One guardrail: in CAT-219's ranking full RefSeq has the lowest mean mappability
of the five sets, below full GENCODE, and that paper gives no transcript count
for GENCODE, so mappability cannot be presented as a function of how big a
catalogue is.

**3. "CAT-202 is the bound ... the comparison is partly circular" — HOLDS.**
The EGASP organisers state it themselves on the cited line, in those words: the
programs that leaned on mRNA and protein alignments reproduced the manual
annotation best, which they call unsurprising and, to a degree, circular,
because the curators worked from the same alignments. It is their statement, so
the chapter must attribute it rather than report it flatly, and it genuinely
bounds CAT-200 and CAT-201, which score the same submissions. The companion
half of CAT-202's claim also checks out: the methods that compared genomes
instead, using no known transcript or protein sequence, did well at nucleotide
and exon level and markedly worse at finding whole genes.
One correction to the note's wording, not to the records. The note writes "gene
level was far easier at 71.6 per cent sensitivity and 80.8 per cent specificity
(CAT-201)". Those two figures belong to **two different programs**: 71.6 per
cent sensitivity is Ensembl, 80.8 per cent specificity is Exogean at 63.2 per
cent sensitivity. No EGASP submission achieved both. CAT-201's claim keeps them
apart; the note fuses them, and a writer working from the note would print a
program that does not exist. The within-category scope of the 71.6 is the
CAT-201 detail block above.

**4. "A polarity trap in the clinical figures" — HOLDS on the polarity, and the
like-for-like reading survives a closer look; but only one of the two records
carries the warning.**
The polarity is beyond doubt and sits on one line of PMC4502323: the earlier
study's 44 per cent is the share of loss-of-function variants annotated *in
common* by the two transcript sets, and this study's roughly 30 per cent is the
share *in conflict*. So putting 44 beside 30 compares an agreement rate with a
disagreement rate, and the like-for-like pair is 56 against 30 per cent
disagreement.
Whether those two are the same quantity is a fair question, since agent E's
section of the same notes file rules the analogous later pair, CAT-362 against
CAT-367, "not complements because the papers count different things". For
*this* pair the composition does match, and that can be shown. PMC4502323's
figure legend defines non-concordance as the union of variants annotated by only
one set and variants given different annotations by both. PMC4062061's Table 1
legend defines its overall match rate as the share of variants annotated by
either set that match under both — so its denominator is the same union and its
non-matching share likewise absorbs the one-set-only cases. Both are therefore
union-denominator disagreement over a loss-of-function class, and the later
paper itself treats them as measurements of one thing, attributing the gap to
the change of tool or to both genesets having moved. CAT-216 stays `ok`.
Three residues the chapter should carry anyway: the cohorts, releases, tools and
loss-of-function class memberships all differ, so "the same quantity" means the
same kind of quantity, not the same measurement; the 56 is a complement computed
by the record, not a figure either paper prints, and the digit check passed it
only because an unrelated "up to 56%" for untranslated and non-coding variants
sits on the same line; and the source itself commits the polarity error the
record warns about, since it compares its 30 with the earlier 44 as though they
were one series.
**Where the note is wrong: it says both records carry the warning. Only CAT-216
does.** CAT-214's note explains the 44 per cent denominator and calls itself the
firsthand source for the figure CAT-216 reports secondhand, but says nothing
about polarity. A writer who reaches CAT-214 first and does not open CAT-216 has
nothing stopping them putting 44 beside 30.
The rest of the item holds: CAT-216 is GENCODE authorship comparing GENCODE with
RefSeq, the paper states that the exome capture used in part of the analysis was
designed against RefSeq transcripts, and CAT-215 is the right control — 65 per
cent agreement on loss-of-function calls when the tool is swapped and the
transcript set held fixed.

**5. "Two figures that look contradictory and are not" — the CAT-164 / CAT-208
pair HOLDS; the CAT-181 / CAT-180 pair holds, but not for the stated reason.**
CAT-164: the line that gives 92.5 per cent of human protein-coding transcripts a
curated status at release 49 is immediately preceded by the statement that those
status codes apply to the known subset and not to the model subset, so the 92.5
per cent is necessarily of the known set. CAT-208: the roughly 45 per cent
MODEL share is out of transcripts within protein-coding genes in NCBI Annotation
Release 106, which spans both subsets. Different denominators, and three years
apart. Both records carry the reconciliation; CAT-208's note names CAT-164
explicitly.
CAT-181 / CAT-180: the counting units do differ and the two numbers must not be
divided into each other, but the "different scaffold rules" half of the stated
reason is not supported by the cited lines of either source. See the CAT-181
detail block.

**6. "A measured error rate across three references" (CAT-212) — HOLDS, with
the ratio restated.** The cited line gives flawed selenoprotein annotation at 88
per cent for Ensembl, 24 for RefSeq and 94 for GenBank, and the abstract line
gives the complements and the composition — 12 and 6 per cent well annotated in
Ensembl and GenBank, with 81 and 84 per cent being overlapping models that lack
the selenocysteine-encoding UGA — which is the two-part definition CAT-212's
claim uses. CAT-213's 76 / 6.1 / 17.9 for RefSeq sums to the same 24, so the two
records are arithmetically consistent, and the 72.2 per cent stop-codon share of
RefSeq's residual errors is exact. The denominators in the notes are right: the
predictions come from a dedicated homology pipeline run over 315 Ensembl genomes
and 1,224 NCBI vertebrate genomes.
The dispatch described this as differing "by a factor of three between
references". It is nearer four: 88 against 24 is 3.7-fold, 94 against 24 is
3.9-fold. The records state the three percentages and no ratio, which is the
right call, so nothing needs amending — but no chapter sentence should say
"threefold".

**Other items in the agent B section, spot-checked and holding.** CAT-200's 45
per cent ceiling, with the definition of an exact transcript prediction on a
second cited line; CAT-205's 81, 63 and two-of-nine, with both amplifying
rejects later shown mismapped across tandem repeats; CAT-206's sub-0.1 per cent
false-positive rate reached after repeated manual review, correctly not
presented as a measured agreement rate; CAT-196's standard of proof, which the
consortium states as not requiring certainty but only that coding be the most
likely reading of the body of evidence, with 10 ORFs annotated and 15 more in
the preceding two years; CAT-192's 3,085 of 7,264 with the per-class pass rates;
CAT-193's 4,179 and the consortium's explicit refusal to call them false;
CAT-195's 75 of 3,085 at 2.4 per cent; CAT-197's 424 ORFs whose peptide
evidence was recorded as metadata at face value; and the deletion and churn
series at CAT-184, CAT-186, CAT-187 and CAT-189, every figure of which is on its
cited lines. The 23-sub-biotype pooling is correctly carried in all three of
CAT-184, CAT-185 and CAT-186.
**"No published account exists of a reference model deleted and later restored"
also holds as scoped.** The 650 and 688 reversals in CAT-185 are transcripts
whose biotype returned to an earlier label, not models deleted and reinstated,
and the record's claim and note both describe them that way.

---

## Minor observations: not verdicts

Below the threshold for a verdict, but each could become a chapter defect, and
several live in `note:` fields, which the digest does not show the writer.

- **CAT-171.** The claim has PhyloCSF producing *ranked* lists of candidate
  coding regions. The line says updated lists, examined by manual annotators.
  No ranking is stated. Every count in the record is exact.
- **CAT-205.** The source contradicts itself on the size of the known group,
  giving n = 26 where the three groups are defined and then "5 of the 28
  targets" two sentences later. The record's note uses the 28 to explain why
  the known group validated at 81 rather than 100 per cent, which is faithful
  to the line, but does not flag that the group size itself is stated two ways.
- **CAT-207.** The claim is clean. The note's 82-against-16 comparison drops a
  scope the source states: that comparison is confined to junctions specific to
  a single annotated transcript, whereas the 82 per cent of 5,871 in the claim
  comes from the earlier line and covers all assessed junctions. The paper
  reuses "82%" for both, which is its own looseness, and a chapter sentence
  built from the note would inherit it.
- **CAT-212.** The mechanism clause — in-frame UGA being *penalised* by the
  algorithms that build gene models — is not on the cited line, which says only
  that the recoding of UGA aggravates the problem. The nearest support is an
  uncited line saying selenoproteins are usually *neglected* by standard gene
  annotation programs, which is weaker.
- **CAT-212 and CAT-213** describe the work as "that 2024 audit" while the
  record's year is 2026, correctly and deliberately (preprint lines, journal
  DOI, `preprint: true`). The chapter will therefore cite a 2026 reference
  beside a sentence that says 2024, so prose should give both years or neither.
  Both notes still say authors and journal are `RESOLVE_FROM_DOI`; they have
  since been filled from Crossref, so those two sentences are stale.
- **CAT-187.** The note places the source's second vocabulary count, 71, "in
  its methods". It is in the legend of Figure 3. Under this project's ban on
  citing captions, the discrepancy can only be stated as "about 70".
- **CAT-185.** The source gives its own churn total two ways and the note does
  not say so: the cited line has 10,718 transcripts with fleeting identities,
  which is the figure the record uses and quotes, while an earlier line has
  11,069 with potential moonlighting identities. The same paper also says 24
  versions in one place and 28 in another.
- **CAT-196.** The note says the 10 and the 15 are both out of the 7,264-ORF
  Phase I catalogue. For the 10 that is right. For the 15 it is doubtful: the
  cited line calls them additional ORFs that became protein-coding in the
  preceding two years through work predating this effort, and the methods say
  ORFs already annotated as protein-coding in the relevant GENCODE update were
  discarded before the 7,264 set was formed. The 15 should not be stated as a
  share of 7,264.
- **CAT-162.** "The difference is editorial rather than technical" is the
  record's framing, not the source's. The two rules themselves are faithful.
- **CAT-218.** The note's ground-truth denominators are right: 846 to 901
  matched TaqMan genes, and about 14,400 matched microarray genes, which is the
  Ensembl figure — the two RefSeq sets give 14,561 and 14,508. The note's claim
  that Ensembl and the 2020 RefSeq come out close together on genes common to
  all three annotations is supported for TaqMan only; on the microarray
  comparison Ensembl was worst in every comparison.
- **Shared anchors.** Five overlapping `(doc_id, line)` pairs exist inside this
  block: CAT-169 with CAT-170 on PMC3431492 L49, CAT-172 with CAT-181 on
  PMC10614308 L43, and CAT-184, CAT-185 and CAT-186 all on PMC5084464 L171. The
  first two are declared in the notes and quote non-overlapping spans with
  different findings, which is what SCHEMA's rule cares about. The three-way
  share of L171 is undeclared, but that line is only the 23-sub-biotype
  definition carried as context; each of those three records takes its quote and
  its finding from its own primary line. No double counting in any of the five.

---

## Judgement

This block is in good shape. Nothing in it reverses a direction, presents a
proposal as a finding, or gets its source metadata wrong, and the notes are
unusually disciplined about denominators, about which figures are a third
party's and which are a project's own, and about declining to compute ratios the
sources do not state.

One pattern accounts for most of what is wrong, and it is about provenance
rather than truth. In CAT-181, CAT-201 and CAT-219 a correct number has been
given a scope, a counting region or a read length that lives on an uncited line
or in a figure legend. That is the same defect class agent E's digit check found
twenty-eight of, and a digit check cannot find it, because the digits are right.
The remaining four — CAT-161, CAT-169, CAT-183, CAT-217 — are each one phrase
widening or re-pointing a relation the line states narrowly ("alone", feature
against site, "the result", "a further").

The single item the writer most needs is not a record defect at all. The
research note's claim that CAT-219 supplies the mechanism for CAT-218 is the
chapter's own inference across two unrelated experiments: CAT-218's authors
name a different suspected cause, CAT-219 never measures two releases of one
annotation, and in CAT-219's own ranking the full RefSeq set has the lowest
mappability of the five measured, so the quantity does not order annotations the
way the argument needs. The two results are compatible and may be reported as
pointing the same way. They are not one result.
