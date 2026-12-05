# Chapter 9, rulings pass 2 — three claim-level items

Block: `research/reviews/ch09/rulings2/R2.yml`, 6 records.
Three whole records (CAT-326, CAT-347, CAT-391), three note-only patches
(CAT-346, CAT-482, CAT-501). `research/09-catalogs.yml` was not touched.

Every correction below was written from lines opened in this pass. Lines read:
`PMC8145802` L33–L35, L39–L48, L56–L60, L63–L64, L69, L73–L96, L105–L110;
`PMC4502323` L27–L42, L57; `PMC11543605` L113–L123, L137, L141–L145, L232–L248,
L284, L334–L339; `PMC4511015` L52–L56. The shingle check below runs against
all of them, including the lines that came back from the NRP and seven/eight
greps rather than from a deliberate read.

---

## 1. CAT-347 — the opposition is out of the claim

The claim opened "A second benchmark on the same question reached the opposite
conclusion", which is a count of two and a positioning. Both are gone. The new
claim states only what L58 and L59 describe, and **it does not claim a position
in a ranking of all the properties tested**: my first draft opened "A ranking of
the structural features ... put isoform number low on it", which the body does
not support. L59 names hexamer entropy and compression complexity among the
properties investigated but says nothing in the body about where they placed;
the full ranking, with length and sequence entropy at the top, is in the Fig. 5
legend at L60 alone, and a caption cannot anchor it. The claim now says only
that sibling number came out behind two of the properties, which is what L59's
body sentence states. The note records the distinction. What the claim does
state: the foreground/background design
(the 2,000 transcripts furthest from the known counts, per method per simulated
tissue), the measure (a structural property's distribution across that set
against its distribution across all transcripts, by Kolmogorov–Smirnov, with p
values Bonferroni-corrected for the methods and properties tested), and the
result (length and exon count associated with error far more strongly than the
count of other isoforms at a transcript's gene, with one method excepted).

Two things worth knowing about that result, from the lines rather than from the
record as it stood:

- **"Far less relevant" on L59 is strength of association, not a loss of
  accuracy.** The quantity ranked is how far a property separates the
  worst-estimated transcripts from the rest. The claim now says "associated
  with error", not "mattered less for accuracy".
- **The finding is scoped to the realistic simulated data, and that scoping is
  this project's reading, not the paper's.** L59's sibling-isoform sentence
  names no arm. Three things point to the realistic one: L58 defines the
  foreground set "in each tissue in the realistic data"; the sentence
  immediately before the finding names that arm ("in the realistic data length
  becomes much more relevant"); and the Fig. 5 legend at L60 scopes its own
  version of the statement to it. Against that, the same L59 reports an
  idealized-arm comparison for length and exon count, so Fig. 5 plainly covers
  both arms. The claim names the arm and **the note says the scoping is this
  project's reading of an unscoped sentence.** The claim does not say "two
  tissues": L58 says only "each tissue", and the species and tissues are
  CAT-482's claim.
- **"For only one method ... did that sibling count itself show a strong
  association"** keeps the comparison comparative. L59 does not say sibling
  number was irrelevant for the other six; it says it was far less relevant
  than length or exon count, and that for NRP the association was strong. An
  earlier draft of this claim said the count "mattered for only one method",
  which reads as a null for the rest. The word "annotated" was also dropped
  from the claim: it is not on L59, and L56 and L57 speak of *expressed*
  isoforms per gene, a distinction this chapter cannot afford to blur.

**`lines:` widened from `L58,L59` to `L34,L58,L59`** (anchor updated to match).
The claim names the exception as "the naive read-proportioning approach", and
that expansion of NRP is on L34, which lists the seven compared methods. L108
is the line that calls it a baseline; that is CAT-481's anchor and CAT-388
describes it the same way, so the claim does not need the word. The quote is
unchanged and still on L59.

**The note carried the same defect one field down and was reworked.** It said
"This contradicts CAT-346 directly". It now records that the two do not measure
one quantity, in the terms of each study's own unit, and carries the bar in the
same words CAT-346's note uses: no count of results, and no pooling of units.
It does **not** say the four may never be set against each other at all — see
"A proposal, not a ruling" below. The author-overlap sentence is kept but is now
scoped to what the file holds: *the recorded bylines of the two papers have no
name in common.* Nothing in this pass checked affiliations or resolved name
strings to people.

## 2. CAT-391 — the same defect, in a record the dispatch did not name

**This is a case where the brief I was given is wrong in the other direction.**
The dispatch says "no tally is written into any record". One is. CAT-391's
claim opened:

> A third benchmark of whether a gene's isoform count degrades its own
> quantification found the effect close to absent **rather than reversed**.

"A third benchmark" is an ordinal over results and "rather than reversed"
positions it against another study — the identical defect to CAT-347's, in the
identical claim position, on the identical question. A writer obeying that
claim writes the forbidden sentence. Its note opened "This is the third result
on whether a gene's isoform count worsens its own quantification". I fixed
both, and I re-read L53 and L55 to confirm every figure in the measurement half
(30-million-read synthetic data, Spearman, Scripture the exception, 621 of
1,322, ≈47.0%, <0.01 Sailfish to ≈0.09 rSeq, seven methods under 0.01). All of
it holds.

**One correction to my own first draft, for the record.** Rewriting the opener,
I also wrote "least accurate on single-isoform genes for all of them but
Scripture". L55 says "by most methods except Scripture", and that paper uses
"all methods but Scripture" on L53 for a *different* feature, so the
most/all distinction is the authors' own. "Most of the methods, Scripture
excepted" — the old claim's wording — is restored. The rest of the measurement
half is unchanged.

**Its `figure_idea` was worse than either field, and is also rewritten.** It
asked for

> ... set beside the same axes from the study that did find a slope, which shows
> that the two disagree on the direction and not only on the size.

That instructs the book to draw CAT-391's bins and CAT-346's on shared axes —
which is the pooling CAT-391's own note forbids two sentences earlier ("here
genes are binned by their own annotated isoform count, while CAT-346 bins
transcripts by their gene's count, so the chapter cannot pool them"), and it
asserts a direction disagreement the ruling bars. A figure is as citable as a
sentence. It now describes this study's bins alone.

## 3. CAT-133 and CAT-365 — a duplicate, not a legitimate shared anchor

**Offsets, computed inside L41 itself** (label stripped, whitespace collapsed,
L41 = 1,123 characters). Both are fragments of one sentence:

| record | lines | quote offset in L41 | length |
|---|---|---|---|
| CAT-133 | `L41,L57` | 130–233 | 103 |
| CAT-365 | `L41` | 268–336 | 68 |

They do not overlap; 35 characters separate them. *Non-overlap is not the test
that fails here.* The test that fails is "state different findings". L41's
sentence reads, in one breath, "For 1KG variants, 29,376 (3.1%) ... had
different calls when using GENCODE Comprehensive and RefSeq NXR ..., compared
with just 9,974 (1.1%) between GENCODE Basic and RefSeq NXR." CAT-133 quotes
the first half and CAT-365 the second, and **both claims state the whole
comparison, both halves plus the ESP figures.** CAT-365's figures are a strict
subset of CAT-133's: it gives the exome result as "1.7 and 0.9 per cent" where
CAT-133 also gives 22,499 and 11,147. I found no measurement in CAT-365's
claim that CAT-133's claim lacks.

So this is one finding recorded twice, and **no shared-anchor declaration is
written for either record in `R2.yml`.** The dispatch's own framing ("state the
same two findings") turns out to be the accurate description; the inference that
non-overlapping quotes make them two findings does not survive reading the
sentence.

**Recommendation: CAT-133 survives; CAT-365 is dropped. Chapter 9 owns the
finding either way** — `PMC4502323` appears in no other `research/*.yml`.

Four discriminators, in the order they weigh:

1. **CAT-133's claim is a superset.** Two ESP counts CAT-365 does not carry.
2. **More of CAT-133's claim sits on its own cited lines.** It cites L57, which
   is the methods paragraph naming GENCODE v21, Annotation Release 106 as
   imported into Ensembl 77, the GRCh38 main-chromosome restriction, and the
   full definitions of Comprehensive, Basic and NXR. CAT-365 cites L41 alone;
   its "one tool" is on L39 and its RefSeq gloss is, by its own note, on L28 —
   a Table 1 row, which could not anchor it in any case. Note L28 and L57 also
   differ: L28 says NXR includes "manually annotated NM, NR and automated XM",
   while L57 says "known (with NM or NR prefix) or predicted (XM, XR)".
3. **Inbound references.** CAT-108, CAT-131, CAT-134, CAT-368, CAT-407, CAT-408,
   CAT-409 and CAT-410 name CAT-133, plus one `leads` entry. One record
   (CAT-498) and one lead name CAT-365.
4. **No chapter prose exists yet** for chapter 9, so no draft has to be rewritten.
   `research/drafts/` holds ch06, ch07, ch08 and ch12 only.

**For whoever executes the drop** (I did not, as instructed — the merge tool has
no drop syntax and the survivor's note has to be written knowing the other is
gone):

- CAT-133's note must absorb what only CAT-365 carries: that the variants come
  from the 1000 Genomes and Exome Sequencing Project call sets; that the
  denominator of each percentage is the variants mapping to a transcript in
  *both* sets being compared; that "discordant" means a different consequence
  for a variant both sets annotate, which these authors distinguish from
  variants unique to one set; and the independence point — this is GENCODE
  assessing GENCODE. CAT-133's note already carries the different-denominators
  point and the "those authors built GENCODE" point, so the merge is small.
- CAT-498's note says it was "Written for CAT-365, whose claim attributes
  nothing". It must be repointed at CAT-133, whose claim also attributes
  nothing. **This is the only stale reference inside a record's note**; the
  lead below is the other site, and no chapter prose cites either record.
- `leads` entry 57 (the CAT-047 lead, `research/09-catalogs.yml` near L16193)
  ends "whose second author also co-authored CAT-365 to CAT-368". The range
  needs rewriting.
- CAT-366's claim opens "The same authors state the trade-off" and CAT-368's
  "The sizes behind those numbers" — both read as following CAT-365 in file
  order. Neither depends on CAT-365's *numbers*, so neither claim has to change,
  but a reader meeting CAT-366 first will have no antecedent for "the same
  authors". Worth one look.
- The two records carry different `topic:` strings — CAT-133 "catalogues against
  each other", CAT-365 "annotation-dependence of a reported result" — so a drop
  leaves the second topic without this finding. If the chapter has a section
  under that heading, it needs CAT-133 cited there or another record for it.
- **No gate can see this pair.** `merge_blocks.py` keys its shared-anchor
  warning on the exact `lines:` string, and `L41,L57` ≠ `L41`, so the dry run
  lists 37 shared anchors and not this one. A check for *partial* overlap
  between `lines:` sets would catch it, and would have caught it in any earlier
  pass that ran the merge.

## 4. CAT-326 — the dispatch is wrong about where the phrase is, and the counts hold

**"two of the seven" is in CAT-326's `note:`, not its claim** (`09-catalogs.yml`
L9682). The claim carried only L143's own counts, and I confirmed each against
L143: seven immune-pathway genes manually selected on a custom UCSC Genome
Browser track; 22 primers for 26 transcript predictions; amplified region 78 to
2,633 bp; all isoforms validated at the five genes with few isoforms; about half
the targets at the two genes with many predicted models and more variability
across participants. Five plus two is seven and the split is L143's own. **On
the count question the claim needed no change.**

**The relation to L235–L236 cannot be established, and the arithmetic is worse
than the promotion pass reported.** L235 gives two genes (SPP1, GZMK) selected
because one clear isoform had been called consistently across pipelines; L236
gives six more (IL2, IL7, IL1B, PTX3, TAP1, TNFAIP3) chosen from BUSCO for a
role in immunity and for varying in predicted isoform number. That is **two plus
six, which is eight, against L143's seven** — not two of seven. Nothing in the
body reconciles them.

**Exactly what was searched. My first two drafts of this report and of the
notes each overstated it, so here it is in full.**

1. Read the whole of this methods section, L233 to L243, confirming it ends
   where "Reporting summary" begins at L244.
2. Grepped for all eight symbols (`SPP1|GZMK|IL2|IL7|IL1B|PTX3|TAP1|TNFAIP3`)
   and all eight spelled-out names, each pattern carrying its own
   capitalisation rather than relying on `-i`. **Outside L235 and L236 four of
   them do occur**, but only in reference entries: TNFAIP3 at L334, PTX3 at
   L339, "Secreted phosphoprotein 1" at L335, "Granzyme K" at L336. No *body*
   line outside L235–L236 gives any of the eight. (My first pass covered six
   symbols and four names; IL2 and IL7 were missing from the pattern and the
   claim "none occurs on any other line" was false as written.)
3. Grepped `Seven|seven|Eight|eight`, and separately for the counts written as
   digits (`7 genes|8 genes|target genes|gene[s]? of interest`), since a word
   grep cannot see a numeral. The manatee validation count is stated at L143
   and in the Fig. 5l legend at L137, both as seven and never as a digit, so
   the legend reconciles nothing and a caption could not anchor it anyway.
   L240's "two or four primer sets ... for each gene of interest" gives no
   count.
4. Grepped `Manatee|manatee` and read the hits: L54, L63, L126–L134, L142,
   L201, L203, L233–L243. None outside L143 states a gene count.

If a reconciliation exists it is in Supplementary Data 17 (the primer list,
L240) or Supplementary Data 18 (the per-amplicon statistics, L243), neither of
which the corpus holds. **That is the limit of the negative: not found in the
document body, with the supplements unread because they are not there.**

So the note's "two of the seven" was an inference, not a reading, and the
note's "positive controls" is not the paper's word either — L235 says only that
the pair was selected "to validate our approach". Both are withdrawn.

**How each got into the note I did not fully establish, and my first draft of
this report asserted a chain it had not checked.** What is checkable: neither
phrase is in `PMC11543605`. The wording now in the base file's note is
`corrections/EF.yml` L1015's wording, which is the block that wrote the note.
`E.md` L447 separately reports the same relation and calls it real ("two of the
seven manatee genes were chosen because a single isoform was called consistently
across pipelines ... The fact is real but sits on an uncited line").
`NOTE-AUDIT-EF.md` L391–L400 quotes the note back under "note says:", so it
came *after* the note, not before it — my first draft had the audit as the
conduit, which is the wrong direction. Which of the review and the corrections
block the phrase originated in is not settled by anything I read.

**One trap the rewritten note now names.** CAT-326's claim and CAT-501's claim
each contain a "two genes", and they are described in *opposite* terms —
CAT-326's two have many predicted models and more variability across
participants, CAT-501's two have a single consistently called isoform. A writer
holding both records could merge them into one pair. Nothing stopped that
before. The note on CAT-326 now says so, and no record asserts the two pairs
are disjoint either, because the document does not say.

**One change to CAT-326's claim, and it is not about counts.** The claim opened:

> The non-model validation used **the most hand-picked sample of the three**: ...

That ranks three validation experiments. It is a claim about the evidence, it
has no anchor on L142 or L143 or anywhere else this pass read, and it is the
same family of defect as items 1 and 2 — a comparative over studies sitting in
a claim where a writer will obey it. It is replaced by "The validation that ran
without a reference annotation, on the manatee data", both halves of which are
L142's own framing ("To validate long-read-based isoform discovery without a
reference annotation, we focused on the manatee dataset"). Naming the manatee
inside the claim is a small improvement on the old one, which left the species
to the note; "Florida" stays in the note, because neither cited line gives it. **Flagging it because it was outside the three assigned
items**: if the chapter wants the comparison, it needs a record that measures
it, or it belongs in the book's own voice.

## 5. CAT-501 — the ruling it asked for, recorded

Its note said "A discrepancy a later pass must rule on". That is now stale and
is replaced by the ruling in §4: unresolved in the source, with the lines read
and the negative scoped to a within-document search. The note keeps its
statement that the record relates the two sets in no way and states no total,
and keeps the editorial question it raises for the chapter, which is correctly
posed as a question and not as a finding.

## 6. CAT-482 — a note premise the ruling invalidates

Its note read "It matters because the chapter sets CAT-347 against CAT-346,
which is simulated human data scored against a GENCODE release". The *reason* is
good — a claim that names its species and release stops a reader reading two
simulations as two readings of one quantity — but the premise is the comparison
the ruling forbids, and a note that states the chapter does something licenses
a writer to do it. Patched to give the reason without the premise, and to carry
the bar. Note-only patch.

---

## Things I did not change, and why

- **`leads` entry 57 (the CAT-047 lead).** It reads "The measurements found in
  this pass split: CAT-341 to CAT-343 and CAT-351 support a cost, CAT-349,
  CAT-355 and CAT-357 find the larger or extended annotation more accurate, and
  CAT-347 and CAT-353 find isoform count not to be the operative variable."
  That is a tally in all but name, and the digest now reaches leads. `leads` has
  no patch syntax in `merge_blocks.py` — appending is all it does — so it needs
  a hand edit by the orchestrator. **Recommended.**
- **CAT-353's note** says "This is the record that stops the chapter attributing
  every annotation-choice effect to catalogue size." That is a rule, SCHEMA's
  kind 2, which can live in a note and can never be promoted. It states no
  count. Left alone.
- **CAT-346's note did need something, and is now a patch in this block.**
  My first draft said it "needs nothing". It states the bar correctly, but two
  sentences earlier it calls CAT-391 "That third result" — an ordinal over
  results on the very question the next sentence bars counting. Withdrawn; the
  rest of that long note is untouched. Left in place: that note's phrase "the
  four do not measure the same quantity on the same unit", which counts the
  *records* bearing on the question rather than tallying their outcomes, and
  reads to me as inside the bar. Flagging it as a judgement call.
- The rewritten notes state the bar in the same terms as CAT-346's note, not
  verbatim: CAT-346 words it "no chapter sentence **should** state a count of
  results on this question at all" and the three rewritten notes say "may".
  Worth normalising if anyone cares; I did not change CAT-346's wording.
- **37 pre-existing `check_claim_digits.py` findings** across chapter 9's 283
  numeric claims, on the file as it stands before this merge. None is on the
  five records in this block. Out of scope here, but somebody should read them.

## The sweep CAT-391 made necessary

CAT-391 proved the dispatch's "no tally is written into any record" false, and I
found it by accident while checking the units. So I swept the base file:
every `claim:`, `figure_idea:` and `topic:` against an ordinal/opposition
pattern, and separately for any of the four record ids appearing inside a claim
or figure idea.

- **CAT-392 and CAT-393**, added alongside CAT-391, are **not** on this
  question. CAT-392 is annotation-choice against two external measurements;
  CAT-393 is a Ribo-seq exclusion pipeline. No tally in either.
- **CAT-346's note** carries one, now patched. See "Things I did not change".
- **CAT-299's claim opens "A second benchmark of long-read isoform
  detection..."** — an ordinal over benchmarks in a claim, on a *different*
  question (long-read isoform detection) for which no bar has been ruled. I did
  not touch it. **Reported as a candidate for the same treatment**, because the
  defect is structural: a claim that counts studies licenses a chapter sentence
  that counts them.
- **CAT-325's "In the third comparison group"** is the paper's own third
  comparison group inside one study, not a count of studies. Fine.
- The broad pattern also hits about 60 records on words like "disagreement" and
  "agreed". Those are chapter 9's subject matter — catalogues disagreeing with
  each other — and are not claims about how many results exist. I read the
  hit list and did not pursue them.

No other claim or figure idea in the file positions a result against another
study on the isoform-count question.

## Merge order and a collision

**`promotions/Q3.yml` carries CAT-482 and CAT-501**, two of the six ids in this
block. I compared field by field: every field of both records in Q3.yml is
identical to the base file's, so Q3 is already merged and there is no conflict
*now*. But **if Q3.yml is re-merged after this block, it silently reverts both
notes.** Merge R2.yml last, or drop those two records from Q3.yml.

CAT-391 also goes in as a whole record while `resolve_metadata.py` is still
pending on it — its `metadata_source` reads "paperclip meta.json for
/papers/PMC4511015; not queried against crossref", and `rulings/REPORT.md` §9
asks for that run. The two touch different fields (this block changes `claim`,
`note` and `figure_idea`; the metadata run changes `source`), so either order
works, but a whole-record replacement carries this block's copy of `source`,
taken from the file as it stands today. **If the metadata run has already been
applied, merge this block first and re-run it.**

## A proposal, not a ruling: how wide is the bar?

My first draft of these notes wrote the bar as "no chapter sentence may state a
count of results on this question, **nor set any two of the four against each
other as agreement or disagreement**", and attributed the whole of it to
CAT-346's note. **The second clause is not in CAT-346's note and I have removed
it from all three.** It is wider than the settled position and it would
contradict records this pass was told not to reopen:

- CAT-391's note, retained, says the third study's loss is "the opposite end of
  the range from where CAT-346 finds its loss". That *is* setting two against
  each other, correctly and with the unit named.
- CAT-346's claim and note carry those authors' own L85 disagreement with the
  earlier study, attributed to them. A blanket bar would forbid reporting it.

What the three notes now carry is the settled bar — **no count of results** —
plus **no pooling of units**, which is what CAT-391's and CAT-482's notes
already said in their own words. The wider rule, that no two of the four may be
presented as agreeing or disagreeing in the chapter's own voice, is **a proposal
for whoever rules next**, not something I wrote into a record.

## Gates

On the block, all clean:

```
verify_claims.py       3 claims checked, 0 problems; 3 note-only patches skipped
check_claim_echo.py    6 claims checked, 0 reusing a stored quote at 8 words
check_claim_digits.py  3 claims with a number checked, 0 off their cited lines
check_stale_notes.py   0 note sentences stale
merge_blocks.py        0 added, 6 replaced, 407 claims total, 0 problems
                       (claim numbers: CAT-347 lost "2000", gained "2,000")
```

Also merged onto a scratch copy of `09-catalogs.yml` and re-run there, because
`check_claim_echo.py` on a block sees only the block's own quotes and
`check_stale_notes.py` needs the records a note names. Diffed against pre-merge:
echo identical (407 claims, 0 reuse), stale-notes identical (24 sentences, none
naming any of the six), digits 0 on the six ids.

## Shingle check, six words

Every field changed, against: the paper lines opened in this pass; all 407
stored quotes in the file; the dispatch; this pass's advisor message; and
`rulings/REPORT.md`, `E.md`, `NOTE-AUDIT-EF.md`, `NOTE-AUDIT-SUMMARY.md`.
Spans already present in the field's previous text were separated out, so what
is reported is what this pass introduced.

**No new span matches any source paper text, and none matches any stored quote.**
Eight spans of reviewer or dispatch prose were found across three builds and
reworked; the third build introduced none. First build: CAT-347's note had taken the dispatch's wording for
CAT-346's unit ("bins transcripts by their gene's isoform count"); CAT-326's
claim had converged on `E.md`'s "about half the targets at the two"; CAT-391's
note had the dispatch's "whether isoform count drives quantification error";
CAT-391's figure idea had `rulings/REPORT.md`'s "the one bin that is clearly
worse"; CAT-501's note had the dispatch's "relates the two sets in no way";
CAT-482's note had a phrasing `NOTE-AUDIT-EF.md` had quoted back from the note
itself. Second build, after the search statements were rewritten: CAT-326's and
CAT-501's notes had both taken `rulings/REPORT.md`'s "spelled out in an
alternation rather than trusted to `-i`". All eight are gone, and the third
build — which narrowed CAT-347's opener, restated both search paragraphs, added
the CAT-346 patch and put the manatee in CAT-326's claim — added no new
reviewer-prose span and no source span.

Residue left deliberately:

- **The bar, verbatim:** "no chapter sentence may state a count of results on
  this question". It appears in the dispatch, in `rulings/REPORT.md`,
  in both note audits and already in CAT-346's note. Keeping one wording across
  all four records is the point; a paraphrased bar reads as a different rule.
- **Record-id runs** ("CAT-346, CAT-347, CAT-353 and") and line labels.
- **"on the isoform-count question and"** in CAT-482's note, which is the
  chapter's own name for the question.
- **"paper's own lines rather than from"** in CAT-391's note — pre-existing
  project wording that `NOTE-AUDIT-SUMMARY.md` quoted back.
- **Two carried-over spans that touch source text**, both pre-existing and
  neither introduced here: "intron signal and non-uniform coverage" in
  CAT-347's note, a technical description of the simulation; and "single-exon
  transcripts, 621 of 1,322" in CAT-391's claim, a numeral and the nouns it
  counts, which is the family `check_claim_echo.py` documents as unrestatable.
