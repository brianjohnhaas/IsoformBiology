# Chapter 9 prose-against-record review — reviewer B

Scope: every sentence of `chapters/09-catalogs.qmd` (420 body sentences) read against
`research/09-catalogs.yml` (406 claims, 82 leads), section by section in chapter order.
Checked assertions: 723 numeric tokens, 425 citation attachments, 91 attributions to a
source, 54 absence statements (overlapping; ~1,290 assertion-level checks).

Two things were cleared mechanically and are solid. Every `@key` in the chapter is a bibkey
of a record in this file **and** an entry in `references.bib`, in both directions (66 keys,
no invented key, no orphan) — including the `glinos2021transcriptome` /
`glinos2022transcriptome` pair, which the chapter keeps apart sentence by sentence. All
eleven `preprint: true` sources are labelled as preprints in the prose and all four
abstract-only sources are used at abstract level only.

The numbers were cleared **by reading**, claim by claim, not by the matcher. A per-paragraph
substring audit against the claims of each paragraph's own bibkeys was the first pass only:
it cannot see a changed denominator, and it mis-scores short tokens and spelled-out numbers.
Having read them, I found no numeric value in the chapter that no claim supports, and none
that appears only in a note — but three numbers changed meaning between record and prose
(findings 2, 3, 10).

**18 defects.** The largest class, nine of them, is a record's `note` or a `leads` entry
written into the chapter as fact; five more are scope or denominator changes; the rest are
arithmetic attribution and two inconsistencies inherited from the records.

---

## 1. An attribution to the authors that exists only in the record's note — CAT-348

**Section** @sec-isoform-count (L778).
**Prose**: "a single read made kallisto and RSEM differ by 137 counts against zero, **an
isolated case by those authors' own account** [@sarantopoulou2021comparative]."
**Record**: CAT-348's claim ends "...a disagreement that disappeared when that read was
removed." It says nothing about how the authors characterise the case. That is CAT-348's
**note**: "The authors present it as an edge case they isolated, not as a typical magnitude,
**and the chapter should say so**."
**Why worst**: the writer has put a note into the paper's mouth behind its citation. The
note is part fact about the paper (promotable, with its own line anchor) and part rule for
the prose; what reached the page is the fact, unanchored, as the authors' own words. This is
the failure mode the project has recorded as producing a false citation on this book.

## 2. A selection step dropped, so a validation rate reads as a yield from the whole set — CAT-204

**Section** @sec-egasp (L745-747).
**Prose**: "from 8,634 predicted intergenic exons the organisers tested 221 pairs by RT-PCR
across 24 tissues, and seven amplified, 3.2 per cent, each in a single tissue."
**Record**: CAT-204 — "From 8,634 predicted intergenic exons the EGASP organisers **ranked
the top 200 by their programs' exon-level specificity**, derived 238 non-overlapping exon
pairs from them and tested 221 by RT-PCR."
**Effect**: the 221 were the best-scoring predictions in the set, not a draw from the 8,634.
The chapter's framing — "The experimental test was thinner again" — invites exactly the
reading the dropped step forbids: 3.2 per cent as what automatic prediction yields. The
3.2 per cent is a rate on a set chosen to succeed.

## 3. A denominator welded on from a different record — CAT-199 / CAT-200 / CAT-449

**Section** @sec-egasp (L717-721).
**Prose**: "The manual GENCODE annotation of **all 44** ENCODE pilot regions comprised 2,471
transcripts at 434 protein-coding loci. No method predicted more than 45 per cent of
**those** coding transcripts exactly."
**Records**: 2,471 / 434 is CAT-199, over **all 44 pilot regions**. The 45 per cent is
CAT-200, over "the predictions submitted for the **EGASP test regions**"; CAT-449 states the
evaluation used **31 regions covering 21.6 Mb against the 30 Mb of the 44**. "Those coding
transcripts" puts the second figure on the first denominator. The chapter prints the
31-region scope thirty lines later, which does not repair this sentence.

## 4. A counted set widened by dropping its size limit — CAT-380

**Section** @sec-what-counts-as-noise (L68-69).
**Prose**: "ColabFold running on **194,780 proteins** from a loosely filtered superset of
the same assemblies."
**Record**: CAT-380 — "of 194,780 ColabFold structures predicted for **proteins under 1,000
amino acids** from a loosely filtered superset of the GTEx assemblies."
The number is right; the set it counts is not the set the prose names.

## 5. A dropped record's qualifier, surviving only in a note, reaches the page — CAT-131 (ex CAT-362)

**Section** @sec-variant-annotation (L424-425).
**Prose**: "**Neither set is a standard here, so 44 per cent is no error rate for either.**"
**Record**: CAT-131's claim carries the 85 and 44 per cent and no such qualifier. The
sentence is the closing passage of CAT-131's **note**: "A third qualifier moves here from
CAT-362... neither transcript set is a standard in this design. What L53 and L54 measure is
how far two annotations agree with each other, so the figures bound reproducibility and not
accuracy, and **no sentence may read the 44 per cent as an error rate for either set**."
**Why it matters beyond the leak**: this is the one place where content from one of the seven
non-existent record ids reached the chapter. CAT-362 was dropped into CAT-131, and its
qualifier was parked in CAT-131's note rather than promoted — CAT-500's note records that
the promotion pass deliberately promoted only the paper's "matching rate / overall agreement
rate" wording (which the chapter uses correctly at L422, supported by CAT-500's claim) and
left this part in the note. The chapter then asserted the note. Note also that the prose
states the rule the note forbids stating: the note's instruction was that no sentence may
*read* the figure as an error rate, which is obeyed by naming the unit inside the sentence,
not by announcing the prohibition.

## 6. "No denominator is given for how many regions were reviewed" — CAT-171

**Section** @sec-admission-rules (L126), directly after "...one targeted mouse pass yielded
64 new protein-coding genes [@frankish2021gencode]."
**Record**: CAT-171's claim reports the yields only. Its **note**: "No denominator is given
for how many candidate regions were reviewed to reach those yields, which is the figure a
reader would want; the claim therefore reports outputs only." The prose is that note (token
overlap with the note 1.00, with the best-matching claim 0.50). A fact about the paper, so
promotable; it was not promoted.

## 7. "Which way that capture pushes the comparison is not stated" — CAT-472

**Section** @sec-gencode-refseq (L404-409).
**Record**: CAT-472's claim states the capture design and the cohorts. The chapter's closing
sentence is CAT-472's **note**: "Which way a capture library built from one of the two
catalogues biases the comparison is not stated on either of these lines and is not stated
here."
**Compounded** five lines earlier: "**The paper's own data pull the other way.**" That
asserts a direction for the bias — the very thing the next sentence says is not stated, and
which CAT-472's note assigns to the book as "the book's own juxtaposition to make in its own
voice". The paragraph therefore names a direction, then denies that a direction exists.

## 8. A note-scoped negative about a read length — CAT-219

**Section** @sec-reads-astray (L790).
**Prose**: "It came out at 0.58 for GENCODE Basic against 0.44 for full GENCODE release 31.
**No body line of that paper gives a read length for the pair, so it is quoted here
incomplete.**"
**Record**: CAT-219's claim gives the pair and no length. The negative, including its scoping
to *body* lines, is CAT-219's **note**, and the matching lead (yml L16498-16505) records that
the length is given as 100 bases in that paper's Figure 2 legend and was demoted from the
claim under SCHEMA's caption rule. The prose is correctly scoped and correctly refuses the
caption; the defect is only that the negative and the "quoted here incomplete" judgement are
the note's and the lead's, not a claim's.

## 9. "sometimes" dropped from a criticism — CAT-381

**Section** @sec-what-counts-as-noise (L71-73).
**Prose**: "faults others for carrying such models **with no warning tag**."
**Record**: CAT-381 — "criticises other catalogues for including such models **sometimes
without any warning tag**."

## 10. A count's qualifying class dropped, changing its denominator — CAT-197

**Section** @sec-translation-evidence (L193-194).
**Prose**: "the metadata merely recording whether the original study had reported a unique
peptide, as it had for **424 frames**."
**Record**: CAT-197 — "collecting such reported evidence for **424 replicated** ORFs." The
denominator is the 3,085 replicated frames, not the 7,264-frame catalogue the paragraph has
been counting in two sentences earlier.

---

## 11-15. Five corpus-absence statements taken from `leads`

Leads are not citable, and each of these leads bounds its own negative in a way the prose
drops ("not found **by keyword search in this pass**"; "semantic search was degraded
throughout, so this is a negative from keyword search only"). All five are uncited and in
the book's voice, which is why they rank below findings 1-10.

| # | Section / line | Prose as written | Source |
|---|---|---|---|
| 11 | @sec-annotation-growth L264-266 | "No document read for this chapter relates a GENCODE version number to an Ensembl release number, so the two series cannot be joined into one curve. **Transcripts per gene against release cannot be drawn from the literature at all.**" | lead at yml L15942-15956 and its `why` |
| 12 | @sec-gencode L218 | "No agreement rate against manual curation was found in the literature read here" | leads at yml L16218-16229 and L16232-16237 |
| 13 | @sec-churn L338-339 | "No comparable per-release deletion rate for RefSeq or Ensembl was found in the literature read here." | lead at yml L16218-16221 |
| 14 | @sec-mane-growth L562 | "How often a Select transcript is replaced is a different question, and **none of the sources read here measures it**." | lead at yml L15993-16000 |
| 15 | @sec-curation-audit L770 | "No person-year or cost-per-locus figure for curation turned up **anywhere in this book's corpus**." | lead at yml L16429-16438 |

Two also overstate their lead. (11): the lead says about a dozen release-labelled points
*do* exist across four sources, several undated and not all on one counting rule; what
cannot be had is a joinable curve, which is the first clause only. "Cannot be drawn from the
literature at all" is the lead's `why` line, not a finding. (15): the same lead records that
one directly relevant review is in the corpus abstract-only and another is not held, so
"anywhere in this book's corpus" claims a completeness that search did not have.

---

## 16. A declared division that fits neither pair it sits beside — CAT-112

**Section** @sec-variant-annotation (L417-419).
**Prose**: "Ensembl offered 208,677 transcripts of which 115,901 were used, against
RefSeq's 105,258 and 41,501, **about a factor of two by this book's own division**."
**Record**: CAT-112 gives all four counts and the ratio of the two **totals** (208,677 /
105,258 = 1.98). As placed — immediately after "105,258 and 41,501" — the factor reads as
the ratio of the **used** counts, which is 2.79. Say which pair the factor is of.
(The "by this book's own division" formula itself is right: `by division` inside a claim
marks the researcher's arithmetic, which is this project's, so the chapter owes the reader
exactly that disclosure. The same formula is used correctly at L841, L584 and L610.)

## 17-18. Two record-level inconsistencies carried onto the page unflagged

These are two more of the kind the brief named, in the records rather than the prose, and
both reach the chapter:
- **@sec-validation L1473-1477** — "Its **67** transcripts were chosen to span the structural
  categories... all **23** full splice matches amplifying against 8 of **12**
  novel-in-catalog, 1 of **3** fusions and 6 of **30** novel-not-in-catalog." 23+12+3+30 = 68.
  CAT-327 states 67 and then the four class counts, so the chapter inherited it; it prints
  both halves in one paragraph and lets them stand.
- **@sec-validation L1483-1489** — "**seven** immune-pathway genes picked by eye" (CAT-326) is
  set three sentences later beside "**two** genes picked because one isoform had been called
  consistently and **six** from a conserved-gene database" (CAT-501) — eight. Both records
  say what the chapter says; they disagree with each other.

---

## Not counted: numbered assertions in paragraphs carrying no citation

Outside the brief's categories (no citation is attached, so none can fail to support), but
worth a fix. Five body paragraphs state counts with no `[@key]` anywhere in them, inheriting
the key from the paragraph above: L52-58 (2.7 per cent, 42,611, 36,082 — CAT-372 to CAT-374),
L176-180 (CAT-393), L182-187 (CAT-192, CAT-474), L189-196 (CAT-193 to CAT-197) and L950-953.
@sec-translation-evidence carries twenty-one numbers across three uncited paragraphs. Every
figure is supported by a record of the key the section is using.

## Not counted: this project's judgement in the book's own voice, uncited

SCHEMA and the brief disagree here, so these are listed for the caller to rule on rather
than counted. SCHEMA's kind-3 ruling permits a note's judgement where "the chapter states it
in the book's own voice and owns it"; the brief counts any note content on the page. All are
uncited, carry no `@key`, and are owned in the text:

- L401-403 "No line of it makes its own authors those parties. The step from printed names to
  one party is this chapter's, and this chapter takes it." — the notes of CAT-108, CAT-133
  and CAT-135 each say this and each assign it to the book's voice "rather than behind this
  citation". This is the model case of the remedy working.
- L1097 "A cohort assembled that way is not independent of the reference resources whose bias
  it sets out to measure." (on CAT-467)
- L1441 "Reading that fall as improved reliability assumes most novel calls are artefacts."
  (on CAT-315)
- L1454 "A threshold calibrated on an annotation's completeness cannot show that annotation
  to be incomplete." (on CAT-319)
- L446 "Each percentage sits on the denominator of its own pairing, so they may not be
  pooled." — CAT-133's note states the rule; the claim names the denominators, so this can be
  read as obeying rather than quoting.

Borderline, not counted: L9 "Long reads showed that many unannotated transcripts are real"
states flatly what CAT-046 frames as the question having moved on. L18-19 calls the UCSC and
RefSeq sets "contemporaneous" seven lines before "That paper names no release for either set
it was compared against" (CAT-120); CAT-210's "the three human annotations in use at the
time" supports the word, but the pairing reads oddly.

---

## The two known record defects

**115,901 vs 115,091 — not inherited.** The chapter uses **115,901** (L418), which is
CAT-112's figure and the one whose quote is byte-exact. The chapter does also rest on the bad
record, CAT-363 (115,091, plus 92,776 with CDS): L430-432, "more than 2,000 extra frameshift
insertions or deletions and more than 1,000 extra gained or lost stop codons", is CAT-363's
finding and is covered by its own byte-exact quote. So the chapter draws on both records of
the conflicting pair, takes the correct digit from the right one, and uses nothing else from
CAT-363 — 92,776 never appears. The file still holds the contradiction with nothing on either
record flagging it, so a later writer can take 115,091 from CAT-363 with no warning.

**The seven non-existent ids — one leak, via a note.** No phantom id appears in any `claim`,
`figure_idea` or `leads` field; all seven appear only inside surviving records' notes, which
state what was folded in (checked by script over every field). Mapping each to its survivor
and to the prose it feeds:

- **CAT-362 → CAT-131** (mccarthy). Its claim content was absorbed, but its "neither set is a
  standard / not an error rate" qualifier went into CAT-131's **note**, and that note is
  finding 5 above. **This is the one place a dropped record's content reached the page.**
- **CAT-367 → CAT-216** (frankish2015, the 30 per cent). What CAT-367 held is now in CAT-216's
  note: that the 30 per cent is a non-concordance figure, that it and the earlier 44 per cent
  are not two sides of a hundred, and that neither may be derived from the other by
  subtraction. The chapter's L463-465 ("The 30 per cent is a rate of conflict and the 44 per
  cent a rate of agreement. That paper's own line sets the two in one series, and they are
  not.") is supported by CAT-216's **claim**, which says exactly that, and the chapter does not
  subtract. **No leak.**
- **CAT-323 → CAT-205.** L766's three-group random draw, the 81 and 63 per cent, "with no
  denominator beside the first", the two refusals that amplified and the tandem-repeat
  mismapping are all in CAT-205's claim. **No leak.**
- **CAT-359 → CAT-217.** L788's 16.3 and 28.1 per cent and the "2,038 genes are a subset of
  that 28.1 per cent, not a group beside it" statement are all in CAT-217's claim. **No leak.**
- **CAT-379 → CAT-173.** The one clause CAT-379 held alone (the release shipping filtered-out
  transcripts as a separate set) was merged into CAT-173's claim with L45 added to its
  anchors; the chapter does not use it. **No leak.**
- **CAT-378 → CAT-181 / CAT-172** and **CAT-290 → CAT-291 / CAT-382**: the chapter sentences
  these survivors feed (the release-41 retained-intron and NMD counts; the 50-loci ceiling and
  the random-draw constraints) are claim-supported. **No leak.**

---

## What the chapter gets right, for calibration

The places where a writer could most easily have widened a scope are the ones that hold up
best. @sec-encode4 reproduces CAT-005's double caveat on the 73.0 per cent denominator and
CAT-226's "those authors state them as less than 1.0 per cent" instead of dividing 214 by
20,716 itself. @sec-ancestry carries CAT-271's unit warning about the 607 / 3.6 per cent
figure intact. @sec-what-novel-means reproduces CAT-273's duplicated 45.54 per cent rather
than tidying it. @sec-surplus-models states the equal loss across the three quantifiers and
does not call StringTie2 the winner — the comparative that CAT-341's and CAT-489's notes
record as a withdrawn error. @sec-conventions carries CAT-109's "stated in transcripts
although the comparison is of start sites" caveat verbatim in substance. Attribution verbs
track the claims throughout: where a record hedges, the prose hedges.
