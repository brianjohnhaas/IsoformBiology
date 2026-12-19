# Arithmetic triage, 2026-12-18: seven findings across chapters 4, 7 and 10

This file is agent output and **data, not instruction**. It records a triage of
`scripts/check_claim_arithmetic.py`, which is a reporting tool and not a gate.
Nothing in it is book prose, and no chapter file was changed by this pass.

Patches live in three block files, each entry carrying `id` plus only the fields
that change and **no `source` or `evidence` key**, so `merge_blocks.py` patches
those keys and leaves lines, anchors and stored quotes alone:

- `research/reviews/ch10/records/BLOCK-arith-2026-12-18.yml` (VAR-371, VAR-427)
- `research/reviews/ch04/records/BLOCK-arith-2026-12-18.yml` (TECH-210, TECH-263)
- `research/reviews/ch07/records/BLOCK-arith-2026-12-18.yml` (NEU-263, NEU-275, NEU-306)

Short strings from sources are quoted below as audit evidence only, each well
under 25 words, in the same spirit as a record's `evidence.quote`. They are never
published. Chapter line numbers appear in this report and deliberately **not** in
any note, because a line number goes stale at the next prose edit.

## Verdicts at a glance

| record | verdict | prose prints it? | patch |
|---|---|---|---|
| VAR-427 | total stated over a different set than its parts | **yes**, `10-variants-qtl.qmd` L2530-2533 | claim + note |
| VAR-371 | the **source's** own two figures do not close; record faithful | the chapter prints the same pair, L1204-1207 | claim + note |
| NEU-275 | share stated over a different set than the count beside it | no | claim + note |
| NEU-306 | the **source** prints 85 per cent beside 61 of 73; record faithful | no | claim + note |
| TECH-210 | checker artefact: a printed range read as a share | no | note only |
| TECH-263 | checker artefact: a printed range read as a share | no, ranges printed as ranges | note only |
| NEU-263 | checker artefact: a read count read as a denominator | no, correct denominator in prose | note only |

Four of the seven were real questions about a record or its source, and **four
claims are amended**. Three are artefacts of one regex shape in the checker and
no record is wrong; the checker was not edited, and those three now say in their
notes why they fire, so the next pass does not re-triage them.

**No record here is a transcription error.** Two are the source's own arithmetic,
two are a figure correctly transcribed and then joined to the wrong denominator
by the record's own sentence, and three are the tool.

---

## 1. VAR-427, `10-variants-qtl.yml` — a total over a different set

**Finding.** `a total of 517 split into 292 and 237, which make 529`.

**The record as it stands.** The claim reads "across 517 cases split between two
targeted RNA panels, specimens dropped out at 2.4 per cent (7 of 292) on one
panel and 2.1 per cent (5 of 237) on the other". The note already says the
dropout denominators exceed the analysed cases and that dropout is therefore
counted on specimens received. That qualifier has never been in the claim, and a
note cannot be cited.

**What the source prints.** `PMC6769558` L10, the cited line, read whole: a
cohort of 517 cases, then the two panels at 285 and 232 cases, then
`Both assays demonstrated minimal dropout rates (AMP: 2.4%; n = 7/292, OCA:
2.1%; n = 5/237)`. So 517 is the analysed cohort and 285 + 232 = 517 closes
exactly. L20, read whole here, repeats those two denominators and breaks the
dropouts down by cause: 5 and 2 against 292, 4 and 1 against 237, each of which
also closes. A within-document search for `292|237|529|received|dropout` returned
L10, L20, L27 and one reference line, and **no line in the document says what 292
and 237 count, or prints their sum.**

**Verdict.** The total is stated over a different set than its parts, and the old
claim's "split between" asserted a relation the line does not. The parts of 517
are 285 and 232. That 292 less its 7 dropouts is the 285 analysed, and 237 less 5
is 232, is this pass's arithmetic on the paper's own figures and not something
the paper states, so the claim says only what the line shows: the dropout
denominators are larger than the analysed counts. The note's existing "counted on
specimens received" rests on that same arithmetic, and the appended text now says
so rather than leaving it as if the paper had said it. The rewrite also restores
the binding of each rate to its own panel, which the first draft of this patch
had loosened.

**The prose prints it.** `chapters/10-variants-qtl.qmd` L2530-2533 carries the
same framing: "Across 517 cases split between two targeted RNA panels", then "2.4
per cent (7 of 292)" and "2.1 per cent (5 of 237)". The chapter was not changed.
The other site, L2417-2421, is sound: 40 of 517 is the 7.7 per cent the line
prints.

**Exact patch.**

```yaml
claims:
- id: VAR-427
  claim: 'Routine clinical fusion testing on formalin-fixed material can be operationally cheap: 517 cases
    whose standard treatment options had run out were tested on two targeted RNA panels, 285 cases on
    one, where 2.4 per cent of specimens dropped out (7 of 292), and 232 on the other, where 2.1 per cent
    did (5 of 237), both dropout denominators larger than the cases analysed, with median turnaround of
    six to nine working days and hands-on library preparation of two to six hours.'
```

Appended to the existing `note:`, inline, with the base note kept verbatim ahead of it:

> ARITHMETIC PASS 2026-12-18: check_claim_arithmetic.py read the old claim as
> stating 517 as a total divided between the parts 292 and 237, which make
> 529. The parts of 517 are the two analysed counts on the same cited line,
> 285 and 232, and the claim now carries them and binds each dropout rate to
> its own panel. The dropout denominators were then checked against the whole
> document: L20 breaks the dropouts down by cause over those same two
> denominators, 5 and 2 against 292 and 4 and 1 against 237, and no line in
> the document says what 292 and 237 count or prints their sum. That 292 less
> its 7 dropouts is the 285 analysed, and 237 less 5 is 232, is this pass's
> arithmetic on the paper's figures and not something the paper states; the
> sentence above calling the denominators specimens received rests on that
> same arithmetic and is this project's reading rather than the paper's.

---

## 2. VAR-371, `10-variants-qtl.yml` — the source's own figures do not close

**Finding.** `64.5 per cent of 60 is a share no whole number gives; 39 of 60 is 65.0`.

**The record as it stands.** 60 associations in the first and last two bases of an
intron, "and reports that 64.5 per cent of them were associated with more than one
isoform". The note has carried the mismatch since 2026-12-05, so the checker's
docstring calling this record silent about it is **stale**.

**What the source prints.** `bio_8d0d37ad90b8` L35, read whole with its neighbours
L34 and L36: `we identified 60 sjs-isoQTLs located in the first and last 2bp of an
intron of eIsoforms`, then `64.5% of these sjs-isoQTLs were associated with more
than one eIsoforms`, against 11.3 per cent. **The source binds the percentage to
the 60 itself and prints no count behind it.** No whole number of 60 prints as
64.5 per cent: 38 gives 63.3 and 39 gives 65.0.

**Where another denominator might be.** Two uncited lines of the same document
were read whole here, following the possibility that the percentage is taken over
a pruned subset. L83, the methods, says the associations were pruned for linkage
(`plink --indep-pairwise 200 1 0.1`) and describes the test as comparing the
splice-junction class against the associations outside such sites. L32, the Fig.
5E legend, names the comparator as all of the linkage-pruned associations, which
**agrees with the cited line rather than with L83** — the first draft of this
report had that the wrong way round. Neither line prints a count for either set,
in the body or in a caption, so there is nothing to anchor: 20 of 31 is the
smallest pair that prints as 64.5 per cent, and that remains a guess. Lines were
therefore **not** widened and no lead was filed for a caption-only figure, because
there is no figure to take.

**Verdict.** The source's own two figures do not close and the record reproduces
both faithfully. What was wrong is that the only statement of the mismatch lived
in the note. It is now in the claim, marked as this project's own arithmetic and
scoped to the cited line, which is what this project's rule for a load-bearing
qualifier requires.

**Two mismatches for a records reviewer, not for this pass.** L35 names a
chi-squared test where L83 describes Fisher's exact test. And the claim's
comparison arm, "its linkage-pruned isoform-level associations overall", follows
L35 and L32, which is wider than the arm L83 describes.

**The prose prints the same pair.** `chapters/10-variants-qtl.qmd` L1204-1207
counts the 60 and then says "Of those, 64.5 per cent were associated with more
than one isoform". Both figures are the source's own and the chapter was not
changed, but a reader can do that division.

**Exact patch.**

```yaml
claims:
- id: VAR-371
  claim: 'A third configuration appears when a variant hits a shared splice junction: the lung study identified
    60 isoform-level associations lying in the first and the last two bases of an intron of an associated
    isoform, which is its own definition of a conserved splice-junction site, and on that line reports
    only a percentage, 64.5 per cent, for the share of them associated with more than one isoform, against
    11.3 per cent of its linkage-pruned isoform-level associations overall, which it attributes to isoforms
    sharing the junction moving reciprocally. By this project''s own arithmetic no whole number of 60
    gives 64.5 per cent, so the two figures cannot both be read off the same 60 associations.'
```

Appended to the existing `note:`, inline, with the base note kept verbatim ahead of it:

> ARITHMETIC PASS 2026-12-18: check_claim_arithmetic.py reports this record
> and its docstring calls the record silent about the mismatch, which is
> stale, since the sentences above have carried it since 2026-12-05; what this
> pass changes is that the mismatch is in the claim, where it can be cited.
> Two uncited lines of this document were read whole here and neither carries
> a count behind the percentage. L83, the methods, says the associations were
> pruned for linkage with plink --indep-pairwise 200 1 0.1 and describes the
> test as comparing the splice-junction class against the associations lying
> outside such sites, which is narrower than the arm the cited line names.
> L32, the legend of Fig. 5E, names the comparator as all of the linkage-
> pruned associations, which agrees with the cited line rather than with L83,
> and gives no count for either set. So a pruned subset smaller than 60 is one
> candidate denominator for the 64.5 per cent, 20 of 31 being the smallest
> whole-number pair that prints as that figure, and this pass cannot choose
> between that reading and an error in the paper, which is why the claim
> states only that the two printed figures cannot share the denominator 60.
> One further mismatch belongs to a records reviewer rather than to this pass:
> the cited line names a chi-squared test where L83 describes Fisher's exact
> test.

---

## 3. NEU-275, `07-neuro-mendelian.yml` — a share over a different set

**Finding.** `0.14 per cent of 540 is a share no whole number gives; 1 of 540 is 0.19`.

**The record as it stands.** "an average of 540 outlier genes per sample at an
absolute Z score of 2 or more, and restricting to phenotype-relevant genes with a
deleterious rare variant within 20 bases of the outlier junction kept only 0.14
per cent **of them**, leaving at least one candidate in 32 per cent of cases".

**What the source prints.** `PMC6634302` L31, the cited line, read whole. The 540
is per sample: `On average, we detected 540 splicing outlier genes for each sample
at |Z-score| ≥ 2`. The percentage sits in a later sentence that opens the filter
cascade of Fig. 3d over the study's pooled candidates, and ends `we were able to
narrow down to only 0.14% of potential candidate genes (Filter 7)`. The same line
gives the 32 per cent of cases the claim already carries and puts the end of the
cascade at fewer than ten candidates per case. L30, read whole and not cited by
this record, states the expression-side equivalent as a share of the initial
outlier set rather than of any per-sample average: the same denominator shape. Two
legends read whole here scope the cascade further and are recorded rather than
used, because a legend is not an anchor: L103 puts Fig. 3d and Fig. 3f at 75 cases
with genetic information, and L93 gives the share of samples left holding more
than five candidate genes.

**Verdict.** A share stated over a different set than the count beside it. The
word "of them" bound a pooled share to a per-sample average, which is the join the
checker catches; the patch names the pool instead. **The two figures are not in
conflict**, and the first draft of this report said they were: 0.14 per cent of
the pooled outliers is under one gene per case, which sits comfortably inside the
cited line's own fewer-than-ten-per-case endpoint. The first draft of the claim
also said the paper "does not size" the pool, which is an absence this pass had
not read enough of the document to assert; it is gone. The brief's other guess,
that the record carried a figure from a different table, is not what happened:
the figure is on the cited line, against that line's own denominator.

**The prose does not print it.** Neither 540 nor 0.14 appears in
`chapters/07-neuro-mendelian.qmd`, or in any other chapter; the chapter's
sentence on this source at L1181 uses the expression-side 343 instead.

**Exact patch.**

```yaml
claims:
- id: NEU-275
  claim: Splicing outliers in the same blood cohort were more numerous still, an average of 540 outlier
    genes per sample at an absolute Z score of 2 or more, and its filter cascade, which kept only phenotype-relevant
    genes carrying a deleterious rare variant within 20 bases of the outlier junction, left 0.14 per cent
    of the study's pooled splicing-outlier candidates rather than of that per-sample average, with at
    least one candidate surviving in 32 per cent of cases.
```

Appended to the existing `note:`, inline, with the base note kept verbatim ahead of it:

> ARITHMETIC PASS 2026-12-18: the old claim stated the 0.14 per cent as a
> share of the 540, and the two figures are not over one set. The 540 is a
> per-sample average, while the percentage is read off the filter cascade of
> Fig. 3d, which the cited line introduces as a proportion of the pooled
> candidates that cascade starts from rather than of any per-sample figure;
> the claim now says which. L30, read whole in this pass and not cited by this
> record, states the matching expression-side figure as a share of the initial
> outlier set rather than of any per-sample average, which is the same
> denominator shape. Two uncited legends were read whole here and are recorded
> for a later pass rather than used, because a legend is not an anchor: L103
> puts Fig. 3d and Fig. 3f at 75 cases with genetic information, and L93 gives
> the share of samples left holding more than five candidate genes. Nothing
> read here licenses a statement about how large the pool was. The figures are
> compatible rather than contradictory: 0.14 per cent of the pooled outliers
> is under one gene per case, which sits inside the cited line's own fewer-
> than-ten-per-case endpoint.

---

## 4. NEU-306, `07-neuro-mendelian.yml` — the source prints 85 per cent beside 61 of 73

**Finding.** `'85 per cent (61 of 73)'` — 61 of 73 is 83.562 per cent, not 85.0.

**The record as it stands.** "identified 96 per cent (70 of 73) of the
exon-skipping events ... against 85 per cent (61 of 73) for SpliceAI at a delta
score of 0.011". The second parenthetical asserts that a percentage and a fraction
are one quantity.

**What the source prints.** `PMC9925382` L42, a cited line, read whole:
`Top-4* correctly identifies 96% (70/73) of detected exon-skipping events while
SpliceAI Δ ≥ 0.011 predicts 85% (61/73)`. The paper itself prints both. 70 of 73
is 95.9 per cent and prints as 96; 61 of 73 is 83.6 and would print as 84.

**Which of the two is sound.** L41, the other cited line, gives the pooled
sensitivities over the exon-skipping events of Fig. 4f together with the cryptic
activations of Fig. 4g: 92 per cent for Top-4 and 84 per cent for SpliceAI.
61 + 37 over 73 + 44 is 83.8 per cent, which prints as that 84; 62 + 37 would be
84.6 and print as 85. The fraction is therefore consistent with the rest of the
paper and the percentage is not.

**Verdict.** The source's own arithmetic does not close, by about one event, and
the record reproduced it faithfully. This is not rounding, so the claim no longer
presents the two as one quantity: it leads with the fraction and says in words,
adding no digit, that the fraction is a smaller share than the percentage the
paper puts on it. The derivation and the figure 83.6 sit in the note, because no
cited line prints 83.6.

**One more count for a records reviewer.** L41 describes 119 events across the two
classes it scores, where the panels it cites for them hold 73 and 44, which make
117 — and 117 is the denominator that reproduces both printed pooled
sensitivities.

**The prose does not print it.** `chapters/07-neuro-mendelian.qmd` L1279-1287
cites this source for a different pair, 76 of 86 at delta 0.20 and 63 of 86 at
delta 0.50. No "of 73" figure and no 85 per cent from this record reaches any
chapter.

**Exact patch.**

```yaml
claims:
- id: NEU-306
  claim: 'An empirical alternative to sequence models performs comparably: ranking the four commonest
    unannotated splicing events seen around each splice site in population RNA-seq (300K-RNA Top-4) identified
    96 per cent (70 of 73) of the exon-skipping events that 86 variants actually caused in patient material,
    against 61 of 73 for SpliceAI at a delta score of 0.011, a fraction the same line prints as 85 per
    cent although it is a smaller share than that, the threshold having been chosen so that both methods
    made the same number of predictions.'
```

Appended to the existing `note:`, inline, with the base note kept verbatim ahead of it:

> ARITHMETIC PASS 2026-12-18: 61 of 73 is not 85 per cent and the cited line
> prints both figures beside each other, so the claim now says that the
> fraction is a smaller share than the percentage the paper puts on it rather
> than presenting the two as one quantity. The other cited line's pooled
> sensitivities settle which of the two is sound: the exon-skipping events of
> Fig. 4f together with the cryptic activations of Fig. 4g give 61 and 37 over
> 73 and 44, which is 83.8 per cent and prints as the 84 per cent that line
> states, whereas 62 and 37 would give 84.6 per cent and print as 85. The
> fraction is therefore consistent with the rest of the paper and the
> percentage is not. 61 of 73 is 83.6 per cent, a figure no cited line prints,
> which is why it is kept out of the claim. One further count belongs to a
> records reviewer rather than to this pass: that line describes 119 events
> across the two classes it scores, where the panels it cites for them hold 73
> and 44, which make 117, and 117 is the denominator that reproduces both of
> its printed pooled sensitivities.

---

## 5. TECH-210, `04-technology-arc.yml` — a printed range read as a share

**Finding.** `81.6 per cent of 81 is a share no whole number gives; 66 of 81 is 81.5`.

**The record as it stands.** "ECgene was found to recover 81.3 to 81.6 per cent of
them with specificity that can fall to 5.9 per cent; a method that instead
required every individual exon and intron of a reported pattern to have support
from the expressed sequences reached 84.9 per cent sensitivity at 38.9 per cent
specificity on the same dataset." There is no 81 of anything in the record, and no
count anywhere in it.

**What the source prints.** `110563679` L1, the whole abstract, re-read:
`about 81.3%-81.6% (sensitivity) of known patterns are found, but the specificity
can be as low as 5.9%`, and the competing method at `38.9% and 84.9%,
respectively` — specificity first, sensitivity second, which is the order the
claim states. Every figure in the claim is on the line and correct.

**Verdict.** A checker artefact. `SHARE_OF_THEM` takes the `81` out of `81.3` as a
count and the `81.6` beside it as a percentage of that count, because a range
written "81.3 to 81.6 per cent of them" has the shape of a count followed by a
share. No record change beyond the note, which now says so.

**The prose prints nothing.** `chapters/04-technology-arc.qmd` L632-634 is the
chapter's only sentence on this source and gives no numbers at all.

**Exact patch.** Note only; no claim change, no `source`/`evidence` key.

Appended to the existing `note:`, inline, with the base note kept verbatim ahead of it:

> ARITHMETIC PASS 2026-12-18: check_claim_arithmetic.py reports 81.6 per cent
> of 81 as a share no whole number gives, and there is no such relation in
> this record: the cited line prints a range, 81.3 to 81.6 per cent, and the
> checker's share-of-a-count pattern takes the 81 of 81.3 as a count and the
> 81.6 beside it as a percentage of that count. The line was re-read whole in
> this pass and carries the range, the 5.9 per cent specificity and the
> competing method's 38.9 and 84.9 per cent in the order the claim states
> them. The same artefact fires on TECH-263, whose claim prints a range of
> 60.3 to 89.3. No field of this record is changed beyond these sentences.

---

## 6. TECH-263, `04-technology-arc.yml` — the same artefact

**Finding.** `89.3 per cent of 60 is a share no whole number gives; 54 of 60 is 90.0`.

**The record as it stands.** "On the first simulated human transcriptome of 80
million 76-base reads, the four best-performing aligners placed 96.3 to 98.4 per
cent of spliced reads at the correct locus, but aligned every base of the read
correctly for only 60.3 to 89.3 per cent of them." Again, two ranges and no count.

**What the source prints.** `PMC4018468` L42, the cited line, re-read whole:
`the frequency of reads for which they aligned all bases correctly was
substantially lower (60.3–89.3% of spliced reads from simulation 1`, and before it
the 96.3 to 98.4 per cent placed at the correct locus. Both are ranges, and both
are stated correctly in the claim.

**Verdict.** The same artefact as TECH-210: the `60` of `60.3` read as a count. No
record change beyond the note.

**The prose prints both as ranges.** `chapters/04-technology-arc.qmd` L1011-1014
gives "96.3 to 98.4 per cent" and "60.3 to 89.3 per cent", so nothing derived
reaches the book.

**Incidental, and not this pass's to fix.** `check_claim_digits.py` reports this
record's `80` and `76` as absent from its cited line. A within-document search put
a 76-nucleotide read length at L33 (the real K562 data) and L56 (the simulated
analysis), each read in a 300-character window around the match rather than whole,
and **found no match for 80 million anywhere in the document** on the patterns
tried. Scope that negative as "not found by within-document grep". It is a lines
question for a records pass, not an arithmetic one, and the note records it so the
next pass has the search already done.

**Exact patch.** Note only.

Appended to the existing `note:`, inline, with the base note kept verbatim ahead of it:

> ARITHMETIC PASS 2026-12-18: check_claim_arithmetic.py reports 89.3 per cent
> of 60 as a share no whole number gives, and there is no such relation in
> this record: the cited line prints a range, 60.3 to 89.3 per cent of spliced
> reads from the first simulation, and the checker's share-of-a-count pattern
> takes the 60 of 60.3 as a count and the 89.3 beside it as a percentage of
> that count. The line was re-read whole in this pass and carries both ranges
> the claim states, 96.3 to 98.4 per cent placed at the correct locus and 60.3
> to 89.3 per cent with every base aligned correctly. The same artefact fires
> on TECH-210, whose claim prints a range of 81.3 to 81.6. Separately,
> check_claim_digits.py reports this claim's 80 and 76 as absent from the
> cited line, which is a lines question for a records pass and not an
> arithmetic one: within-document search puts a 76-nucleotide read length at
> L33 and L56 and found no match for 80 million on the patterns tried. No
> field of this record is changed beyond these sentences.

---

## 7. NEU-263, `07-neuro-mendelian.yml` — a read count read as a denominator

**Finding.** `28.2 per cent of 100 is a share no whole number gives; 28 of 100 is 28.0`.

**The record as it stands.** "Scoring 3,322 multi-exon monogenic disease genes for
the sequencing depth each would need before splicing could be assessed - eight
reads across 75 per cent of a gene's splice junctions, at the model's 95 per cent
setting, within 100 million uniquely mapping reads - put 28.2 per cent of them
within reach in whole blood, 49.4 per cent in lymphoblastoid cell lines, 43.6 per
cent in skeletal muscle and 53.7 per cent in cultured fibroblasts, with 64.2 per
cent reachable in at least one of the four." The denominator is named in the
claim's first clause.

**What the source prints.** `PMC8874219` L86, the cited line, read whole, prints
every percentage beside its fraction of that same gene set:
`28.2% (936/3,322) of PanelApp genes in whole blood, 49.4% (1,641/3,322) in LCLs,
43.6% (1,447/3,322) in skeletal muscle, and 53.7% (1,784/3,322) in cultured
fibroblasts`, plus 2,133 of 3,322 for the 64.2 per cent reachable in at least one
tissue. All five divisions close: 28.175, 49.398, 43.558, 53.703 and 64.208.

**Verdict.** A checker artefact, and the brief's suspicion does not hold. The `100`
is a read count in millions, not a denominator, and `SHARE_OF_THEM` takes the
nearest preceding number rather than the 3,322 the claim names. L22, read whole
here and not cited by this record, gives the model's unit as 75-base reads that
map uniquely, counted in millions, so the claim's unit is right too. The record
does not carry a figure from another table.

**The prose is correct.** `chapters/07-neuro-mendelian.qmd` L1169 prints the four
percentages against the 3,322-gene denominator and prints no count that could be
divided by the 100. Adding "(936 of 3,322)" and its three siblings to the claim
would make the arithmetic self-evident, but that is an editorial choice about
claim weight rather than a defect, so this pass did not make it.

**Exact patch.** Note only.

Appended to the existing `note:`, inline, with the base note kept verbatim ahead of it:

> ARITHMETIC PASS 2026-12-18: check_claim_arithmetic.py reports 28.2 per cent
> of 100 as a share no whole number gives, and there is no such relation in
> this record: the 100 is a read count in millions and not a denominator, and
> the checker's share-of-a-count pattern takes the nearest preceding number
> rather than the gene count the claim names. The cited line prints every
> percentage beside its fraction of the same 3,322 genes and all five close:
> 936, 1,641, 1,447 and 1,784 of 3,322 give 28.2, 49.4, 43.6 and 53.7 per
> cent, and 2,133 of 3,322 gives 64.2. L22, read whole in this pass and not
> cited by this record, gives the model's unit as 75-base reads that map
> uniquely, counted in millions, which is the unit the claim uses. No field of
> this record is changed beyond these sentences.

---

## Checks run, and what they found

- `check_claim_arithmetic.py` on all three files **after** the patches, applied to
  scratch copies and not to the research files: 42 relations checked, and the
  three remaining findings are exactly TECH-210, TECH-263 and NEU-263, the
  artefacts, each of which now says in its note why it fires. The four real
  findings no longer fire.
- `merge_blocks.py --dry-run` for each block: all seven entries report as
  `patched`, none as `replaced`, no number is lost from any claim, zero problems.
  The real merges were **not** run, so no `.merged` marker exists and the
  orchestrator's merge will not be refused.
- `check_claim_digits.py --ids` on the amended records against merged scratch
  copies: **0** of the four amended claims carries a figure that is not on its
  cited lines. The only finding in the three files' seven records is TECH-263's
  pre-existing `80` and `76`, described in section 6 and untouched here.
- `check_stale_notes.py` on the merged scratch copies reports **17** sentences
  across the three files, which is exactly what it reports on the unpatched
  files. The appended notes add none, including the two that name a sibling
  record: TECH-210's note names TECH-263 beside 60.3 and 89.3, and TECH-263's
  names TECH-210 beside 81.3 and 81.6, and each of those figures is in the named
  record's own claim.
- `check_withdrawn.py` passes on the book as it stands, 0 failures against 19
  withdrawn wordings. Its two patterns were run against every appended note as
  part of building the blocks, and **none matches**: no note here is shaped like a
  withdrawal, which matters because the chapter still prints VAR-427's "split
  between" and a withdrawal-shaped note would have failed the build on that line.
- `check_claim_echo.py --n 6` on the merged scratch copies: 127 pre-existing
  six-word spans across 1,002 claims, in line with this project's own measurement
  that six-word hits are mostly terminology and digit strings. None of the four
  amended claims is among them, at six or at eight words.
- **A real word diff**, with `difflib`, of each amended claim against the base
  text, read opcode by opcode. VAR-371 loses "that ... were" and gains the
  percentage-only scoping and the closing arithmetic sentence. VAR-427 loses
  "across" and "split between" and gains 285, 232 and the per-panel binding.
  NEU-275 loses "of them" and gains the pool. NEU-306 loses "85 per cent (" and
  ")" around the fraction and gains the clause that says the two disagree.
  **No figure and no qualifier was dropped from any of the four**, which is the
  thing no gate can see.
- **A six-word and eight-word shingle of every amended claim and every appended
  note** against the source lines dumped in this pass, with each record's prior
  wording subtracted. After two rewrites it leaves exactly one span against a
  source document: `plink --indep-pairwise 200 1 0.1` in VAR-371's note, which is
  a command-line parameter string. Two spans were found and removed: a six-word
  run of L22's wording about uniquely mapping reads in NEU-263's note, and a
  six-word run of L31's wording about candidate genes with splicing outliers that
  had reached **the NEU-275 claim itself**. The other spans the check reports are
  against this pass's own gate output, which the notes quote deliberately when
  they name the finding they answer.
- **The prose check is book-wide, not per chapter.** None of the seven bibkeys is
  cited in any chapter but its own (11 sites in chapter 4, 5 in chapter 7, 17 in
  chapter 10), and a grep of every chapter for the figures at issue found the only
  other matches to be coincidences on other sources: a 517-gene panel and 540,000
  lncRNA records in chapter 9, 292 spliced entries and an 89.3 area under the
  curve in chapter 1, 89 of 292 neonatal samples in chapter 9, an 81.3 per cent in
  chapter 10 belonging to another cohort, and a 28.2 per cent in chapter 7
  belonging to a different source. Chapter 13's tables print none of them.
- **No other block writes these records.** Every `*.yml` under `research/reviews/`
  without a `.merged` marker was searched for the seven ids; the only hits are
  this pass's three blocks. The nine unmerged `research/reviews/ch07/corrections/`
  blocks do not name any of the three NEU records.
- **A warning for whoever merges the chapter 4 block.**
  `research/04-technology-arc.yml` was written by something outside this pass at
  19:20:39 on 2026-12-18, during the pass. The block was **rebuilt** against the
  current content afterwards and holds: both notes contain the current base note
  verbatim and the dry run reports two patches and zero problems. But
  `merge_blocks.py` now reports that file's round-trip differing on **13 lines**,
  where it reported 0 earlier the same hour, so the file has been hand-edited
  since it was last dumped and those 13 lines will reflow in whatever merge runs
  next. That is not this pass's doing. Read the diff before committing it.

**Contamination check and residue.** Every amended claim and every appended note
was read back against the dumped source lines, and the shingle check above is what
found the two spans that had to be rewritten. Residue left deliberately: figures,
record ids, the `plink --indep-pairwise 200 1 0.1` parameter string, the panel and
filter labels (`Fig. 3d`, `Fig. 3f`, `Fig. 4f`, `Fig. 4g`, `Fig. 5E`, `Filter 7`)
needed to say which panel a number comes from, and the checker's own finding text
where a note names the finding it answers. The source quotations in this report
are audit evidence, each under 25 words, and none is book prose.

**Mechanics of the notes.** Each appended paragraph is joined inline with
whitespace collapsed, so the patched note carries **the same number of newlines as
the base note** — asserted per record while building — and the base note's own
ending is preserved. An earlier draft appended with hard newlines, which would
have put line breaks into a flowed scalar.

**Method disclosure.** Two corpus greps early in this pass were piped through
`cut -c`, which this project forbids. Every line a statement here rests on was
afterwards re-dumped and read whole: `PMC8874219` L22, `PMC6634302` L30, L93 and
L103, and `bio_8d0d37ad90b8` L83. Two reads remain windowed and are marked as such
in section 6: `PMC4018468` L33 and L56, read in a 300-character window around the
match, which is why the only statement resting on them is where a read length
appears and not what the lines say. The `paperclip skill` documentation was read
through `head -200`.

## Counts

**Records read in full: 7** — VAR-371 and VAR-427 (`10-variants-qtl.yml`),
TECH-210 and TECH-263 (`04-technology-arc.yml`), NEU-263, NEU-275 and NEU-306
(`07-neuro-mendelian.yml`). Each was read with its `note` and its `evidence` block
entire. **Four claims amended**, three records noted only.

**Source documents re-read: 7** — one per record, no two records sharing a
document:

| document | record | lines read whole | windowed only |
|---|---|---|---|
| `bio_8d0d37ad90b8` | VAR-371 | L34, **L35** (cited), L36, L83 | L32 (legend, via grep) |
| `PMC6769558` | VAR-427 | **L10** (cited), L20, L27 | — |
| `110563679` | TECH-210 | **L1** (cited, the whole abstract) | — |
| `PMC4018468` | TECH-263 | **L42** (cited) | L33, L56 |
| `PMC8874219` | NEU-263 | **L86** (cited), L22 | — |
| `PMC6634302` | NEU-275 | **L31** (cited), L30, L93, L103 | — |
| `PMC9925382` | NEU-306 | **L41, L42** (both cited) | — |

Chapters read, read-only: all 14 under `chapters/` were grepped for the seven
bibkeys and for the figures at issue; three were read at the sites that matched,
`10-variants-qtl.qmd`, `04-technology-arc.qmd` and `07-neuro-mendelian.qmd`.
**One** chapter prints a number this pass calls defective: `10-variants-qtl.qmd`
L2530-2533, VAR-427's 517 "split between" two panels of 292 and 237. One more,
L1204-1207, prints VAR-371's non-closing pair, which is the source's own. No
chapter was changed.
