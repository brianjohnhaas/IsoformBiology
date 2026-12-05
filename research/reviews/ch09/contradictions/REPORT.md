# Chapter 9, contradictions pass: what needs a decision rather than an edit

Pass C, 2026-12-04. Worklist: section 5 of `NOTE-AUDIT-AB.md`, `NOTE-AUDIT-CD.md`
and `NOTE-AUDIT-EF.md` — claims that disagree with their own notes. The
corrections are in `C.yml`, 13 whole records. Everything below is either a
finding about an audit, or a defect outside the worklist that this pass found
and deliberately did not edit.

## 1. The worklist holds 13 findings, not the fifteen the summary states

`NOTE-AUDIT-SUMMARY.md` says "fifteen claims across the three ranges disagree
with their own notes". The three sections hold 13:

| audit | section 5 contents | that audit's own count |
|---|---|---|
| AB | CAT-135, CAT-132, CAT-015, CAT-005 (last marked borderline) | §11: "Three ... with a fourth borderline" = 4 |
| CD | CAT-168, CAT-170, CAT-218, CAT-279 | §9.2: "7 claim-level defects in section 5" |
| EF | CAT-307, CAT-323, CAT-331, CAT-352, CAT-328 | §10: "Five claims" |

The summary's fifteen is 3 + 7 + 5, taking AB's three non-borderline items and
**CD's §9.2 count of seven, which its own section 5 does not support** — that
section contains four findings and names no others.

What was checked before saying so: CD's §9.1 ledger, which scores all 118
records P/U/X/N for promotability and does not mark claim defects at all, so it
cannot hold the missing three; and a grep of CD for "record defect",
"claim-level" and "claim defect". That grep returns exactly one further hit,
at CD line 532, and it is **CAT-170**, flagged in section 3 with the words "this
is a record defect as much as a promotion request: the claim needs rewriting,
not just a note promoted". CAT-170 is already in section 5 and already on this
worklist, so it is not a fourteenth finding. **Either three CD findings were
dropped before that report was written, or the §9.2 tally is wrong.** Worth
asking CD's auditor before anyone treats fifteen as the number of outstanding
claim defects.

EF also names four near misses it deliberately excludes (CAT-349, CAT-351,
CAT-388, CAT-377) plus two cross-references (CAT-347/CAT-346, CAT-290/CAT-382).
Those are cross-references, not findings, and were left alone.

## 2. CAT-323 no longer exists; its finding moved to CAT-205

EF section 5 item 2 was written against `09-catalogs.yml` before the rulings
pass merged. That pass dropped CAT-323 in favour of CAT-205. The defect
survived the drop: **CAT-205's claim printed the 81 per cent beside the group
size of 26**, which is exactly the reading CAT-323's note forbade and which
CAT-205's note now inherits. CAT-205 is corrected in `C.yml`. No record with
the id CAT-323 is emitted, so the merge cannot resurrect it.

## 3. Four audit findings are themselves wrong, in both directions

### 3.1 CAT-135 — the note was wrong, and the audit's remedy would have broken a correct claim

AB section 5 asks that "either the claim drops the 'found only in' gloss, or the
ambiguity goes into it". Neither is right. The methods settle the question in
the paper's body, at a line the record did not cite: L58 defines the calculation
as a pairwise comparison between genesets of what each holds in common with the
other and what belongs to it alone, matching transcripts on intron or exon
coordinates and translations on CDS exon coordinates. That is the set-difference
reading, and the argument rests on that line alone.

The note had been "softened" earlier the same day on the strength of the Figure
2 legend glossing the word as non-redundant. That gloss sits on the translation
and exon panels, where it is a rule for collapsing duplicates **within** a set
before the two are intersected, so it is not evidence the other way either. The
softening set a caption against the body, when `SCHEMA.md` does not allow a
caption even as the sole anchor for a fact. The claim was right all along. L58
is now cited and the matching unit is in the claim.

**One thing the audit did not see, and nor did the old claim.** Because the
comparison is pairwise, what counts as belonging to RefSeq NXR alone depends on
which GENCODE set it was matched against. The three-to-one ratio and the
half ratio therefore have **different RefSeq figures underneath them** and must
not be chained into a comparison of Comprehensive against Basic. The claim now
says so, because chaining them is the obvious thing a writer would do.

### 3.2 CAT-168 — the word the audit wanted removed is the paper's own

CD section 5 says "the claim needs the word 'independently' removed or
qualified". Removing it outright would delete the resource's own
characterisation: GENCODE describes its three-way consensus as independent
validation by three different strategies, at L25. The claim and topic now say
only that the three sets were produced separately, and the note records the
project's term as the project's.

**A promotable missing fact falls out of this.** CAT-161 is built on L25, but
its claim says the three strategies "agreed on" the pseudogene, not that they
were independent. So **GENCODE's own independence characterisation is at
present in no claim in this file**, while the chapter's argument about agreement
between methods leans on it. It is a fact on a line already cited by another
record, so it is cheap to promote, and it should be promoted rather than left
for a writer to infer.

The note's **reasons** for denying independence are the part with no source.
Neither was found in the document by a within-document search with the case
spelled out, so each is now scoped as not found rather than as absent: the paper
was not seen to say that the three run on one assembly, nor that pseudogene
annotators saw the pipelines' output. What it does say is that the manual set was
compared with the automatic models to form the consensus, and that a tracking
system shows annotators partners' data. The note's conclusion is therefore this
project's reading — SCHEMA kind 3 — and is marked as such so no promotion pass
tries to anchor it.

### 3.3 CAT-205 — the note's arithmetic is wrong, and the prohibition gets stronger

The note justified forbidding a denominator by saying "21 of 26 and 23 of 28
both round to the 81 per cent stated". They do not: 21/26 is 81 per cent but
23/28 is 82. The two candidate readings therefore **diverge**, which is a better
reason for the prohibition than the one given, not a weaker one. Corrected in
the note. The claim now states the rate and the unexplained count of 28 without
attaching either to the other, and says the 28 is in the sentence after the rate
rather than beside it.

### 3.4 CAT-132 — the note's disclaimer was the stale half

The note said "this record carries the two numbers rather than their reading of
them" while the claim opened with the reading. The reading is **those authors'
own**, stated in their discussion at L134, now cited and attributed in the
claim. Their discussion also puts the program-swap figure for the
loss-of-function class at 64 per cent where the results line gives 65 for exact
and 66 for category matches — an inconsistency internal to the paper, now in
the claim so a chapter can use the figure whose line it cites.

## 4. Defects outside the worklist, found while reading the lines — NOT edited

These need a ruling or a correction pass of their own. None is touched in
`C.yml`.

1. **CAT-368's claim contradicts the L58 definition.** It reads the same two L33
   ratios as a comparison of whole-set sizes: "GENCODE v21's comprehensive set
   held more than three times as many transcript structures as the full RefSeq
   set". Under L58 the ratios are of set-exclusive transcripts, not totals, so
   this claim is wrong as written; and the two ratios are from different
   pairwise comparisons, which it also chains. It is additionally a content
   duplicate of CAT-135's first two ratios, with non-overlapping quotes
   (CAT-368 has the opening of L33, CAT-135 from offset 119). **This is the
   highest-value item in this report:** a wrong claim, not a missing qualifier.
2. **CAT-364 duplicates CAT-132's finding and carries the reading unanchored.**
   Both rest on L118; CAT-364's claim states the 86.5 per cent, the 65 per cent
   and the comparative reading, citing only L118 and not the discussion line
   that supports the comparison. Its note's "roughly half the size of the
   transcript-set effect" is the ratio EF section 3 already flags as unsupported
   by its own records' numbers. **It also owes the reciprocal declaration of the
   L118 share**, which CAT-132's corrected note now makes from its side.
3. **CAT-392 still carries CAT-218's old topic string.** Both read "cost of a
   policy: a bigger annotation quantified worse". CAT-218's is corrected to
   "cost of a policy: one annotation against its own earlier release", keeping
   the topic family that CAT-214 to CAT-219 share, so **CAT-392 is now the only
   record in the file asserting the size framing in its topic** and should get
   the same edit. CAT-168's old topic string was checked the same way and was
   unique to CAT-168.
4. **CAT-354's note mis-locates CAT-352's quote.** It says CAT-352 "quotes a
   different span of [L49] for the accuracy comparison and the per-arm event
   counts". CAT-352's quote is on L28. The line-sharing relationship is real;
   the description of where the sibling's quote sits is not. CAT-352's own note
   now states the relationship correctly from the lines.
5. **CAT-368's note will go stale in the harmless direction.** It says "CAT-108,
   CAT-133, CAT-134 and CAT-135 do not [declare the pair], and are reported for
   the reciprocal." After this merge CAT-135 does declare it. Trim that clause.
6. **CAT-218 against CAT-356 is left open**, as instructed: both claims state the
   3.6-to-7.8-million growth figure from L96 and both state that the newer
   release quantified worse. Quotes are 563 characters apart and do not overlap.
   This pass did not settle which record owns the figure.

## 5. The summary's "item that must not be lost at merge" is already resolved

`NOTE-AUDIT-SUMMARY.md` warns that CAT-362's "there is no ground truth: this is
disagreement between two annotations, not error in either" has no home on
CAT-131, which inherits the 85 and 44 per cent figures. **The rulings pass
already moved it.** CAT-131's note now ends: what those lines measure is how far
two annotations agree with each other, so the figures bound reproducibility and
not accuracy, and no sentence may read the 44 per cent as an error rate for
either set. Nothing is lost. No action needed.

One optional follow-up: that qualifier is a rule living in a note, which
`SCHEMA.md` says a claim should foreclose instead. CAT-131's claim does say
"annotation match rate", which goes most of the way. Naming the two annotations
as the only two parties to the comparison inside the claim sentence would close
it. Not done here, because CAT-131 is not on this pass's worklist.

## 6. Which half was at fault, per record

The edits are in `C.yml` and each carries a dated sentence in its own note
saying what changed. This is only so the trail sits in one place.

**Claim at fault:** CAT-005 (denominator widened past the line), CAT-015
(authors' framing stated as fact, and a design rule stated as coverage), CAT-170
(performed a numeric comparison of two different units running in opposite
directions), CAT-205, CAT-218 (an unanchored size framing in claim, topic and
figure note alike), CAT-279 (a project gloss presented as a known rule), CAT-307
(scoped to one cell line where the line names no sample), CAT-328 (a derived
figure asserted and disowned), CAT-331 (two factors with the missing
perturbation unstated), CAT-352 (size framing against the authors' own
explanation).

**Note at fault:** CAT-135 (its softening), CAT-168 (its two reasons), CAT-205
(its arithmetic), CAT-132 (its disclaimer).

## 7. One check cannot be run from this directory

`check_review_leak.py --base` globs `*.md` in the review directory it is given.
Once this file exists in `research/reviews/ch09/`, it is itself read as a report
and C.yml matches its own report text: strict mode goes from 0 to 4 fields for
that reason alone. Run it against a copy of the directory with `REPORT.md`
removed, which returns 0 against all ten reports including the six reviewer
reports A to F.
