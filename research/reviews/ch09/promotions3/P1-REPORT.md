# Chapter 9 promotion pass P1, third round: three facts, two promoted, one declined

Block: `research/reviews/ch09/promotions3/P1.yml`. Two new records, CAT-638 and
CAT-639, and eight note-only patches. `research/09-catalogs.yml` was not edited.

Worklist: the three facts named in `RESUME.md` section 4.

**The brief's account of where they come from holds for two of the three.** Facts
1 and 3 are in `REQUESTS.md` request 19 and are two of the five items the second
promotion pass listed under "19's promotable sub-items" as reading kind 1 and
not attempted. **Fact 2 is not among those five and is not in request 19 at
all.** It comes from the section of `REQUESTS.md` headed "Rulings the writers
asked for and did not make", which is a fair description of it and which turns
out to decide it.

## Ids: the brief's own warning was right, and the number moved

`research/09-catalogs.yml` now holds **495 claims and its highest id is CAT-637**,
not the 406 and CAT-504 that the second promotion pass recorded this morning:
two gap blocks were merged at 08:50, `gaps/TREE.yml` with CAT-540 to CAT-576 and
`gaps/BUILD.yml` with CAT-600 to CAT-637. Every block under `research/reviews/ch09/` carries a `.merged`
marker, so no unmerged block holds an id above that. New records therefore start
at CAT-638. The ids were counted by loading the YAML: `grep -c '^  - id:'`
returns **0** on this file, because its records are dumped at a different
indentation, and `grep -c 'id: CAT-'` returns 495 only by accident of there
being no other `id:` key.

## 1. CAT-484 / CAT-311, "rather than tools entered by their developers"

**SPLIT. The fact underneath it is promoted as CAT-638; the requested wording is
kind 3 and is DECLINED.**

What the document supports, read at its lines:

- L55 names the two things the classifier was scored against, a non-canonical
  splice junction filter and the tool by name, and cites neither.
- L18 is where the paper gives that filter its name and credits it to an earlier
  publication. **The claim's first clause rests on L18, not on L55.** A first
  draft cited L55 alone and left the credit on an uncited line.
- L162, the reference entry for that publication, prints four authors, surnamed
  Rogers, Thomas, Reddy and Ben-Hur.
- L3 prints this paper's own author line, nineteen names. **No one of those four
  surnames occurs anywhere in it.** Derived by script from the fetched text of
  L3, case-insensitively and as substrings, so a name inside a longer one would
  have been caught; the count of nineteen was taken from the same script, not by
  eye.

That disjointness is CAT-638, on L3, L18, L55 and L162, and it is the strongest
anchorable form of what the writer asked for: the losing side of this contest has
no one on the evaluating byline, while the winning model is the evaluating
group's own, which CAT-484's claim already carries. **The claim stops there.** It
does not call the comparator software, because none of its lines does, and it
does not say the comparators were nobody's entry.

**The requested wording itself cannot be promoted, and CAT-484's note had
already said so before this pass was dispatched.** No line says the comparators
were not entered, configured or tuned by their developers, and the search was
widened rather than taken on trust: the tool is named at L18, in the Figure 4
legend at L51, at L55 and in the reference entry at L162 **and nowhere else in
this document's corpus text**; L59, L60, L77, L78, L97 and L99 were opened whole
and none says who ran either comparator; L97, the methods line for the
classifier's own evaluation, is silent on it. So the step from two printed author
lists to a statement about who entered what is **kind 3**, this project's
reading of the comparison's shape, and the chapter owns it in its own voice or
leaves it unwritten.

**One line of this same paper is why that ruling is not a formality.** L44
credits a personal communication about the behaviour of the pipeline that
produced the transcripts, to a person whose surname is on no author line here
(tested against L3 by the same script). Absence from a byline is therefore not
absence of involvement in this very document, which is exactly the inference
"not entered by their developers" would need.

**The other comparator is not covered by CAT-638 and could not be.** L55 names
it as a non-canonical splice junction filter and cites nobody for it, and the
two lines that attribute the practice disagree: L54 gives a 2013 paper by one
group, L77 a different 2013 paper by another. No author list can be tied to it.

**A finding for a records pass, not acted on here.** L54 and L77 each list three
earlier ways of discarding artefacts and cite **different papers for them** — L54
cites Au et al. 2012, Tilgner et al. 2013 and Rogers et al. 2012, L77 cites
Sharon et al. 2013, Au et al. 2013 and Abdel-Ghany et al. 2016. CAT-484's claim
carries L54's trio. The attribution is not stable inside the document.

## 2. CAT-326 / CAT-501, seven genes against two plus six

**DECLINED, on a standing ruling first and on kind second.** Recorded as a
`leads` entry, which appends as **lead 99**.

**The ruling decides it, and it is not this pass's judgement.** The second
rulings pass settled this discrepancy in
`research/reviews/ch09/rulings2/REPORT.md` sections 4 and 5: the relation between
L143 and L235-L236 "cannot be established", the discrepancy is unresolved in the
source, and the ruling it recorded on CAT-501's note is that **no record may
relate the two sets.** A record whose entire content is those two passages set
against each other does exactly that. A promotion pass does not relax another
pass's ruling, so the question of whether to lift it belongs to the
orchestrator, and that is said in the lead rather than decided here.

**The kind argument holds independently.** The requested fact — that nothing in
the body reconciles the two — is an absence stated of the **document**, not of
any line. No line says it, so there is no span to quote and nothing to anchor,
which makes it **kind 3**, with the bar on merging the two "two genes" pairs
attached to it **kind 2**. The brief's "document-scoped, so promotable" does not
follow: being able to read a whole document does not create a line that says
what the document omits. The brief's own requirements make the point, since it
asks every record for a byte-exact quote of at most 25 words and an absence has
none. The second promotion pass predicted this, filing requests 2 and 32 — "the
caption states no rule", "the paper states no reason" — as likely kind 2 or kind
3 and saying they should be sorted before anyone was dispatched.

**What a promotable version would look like, if the ruling is ever lifted.** It
is line-scoped rather than document-scoped, and it is kind 1: **L143 gives the
count and names none of the seven, while L235 and L236 name the genes and give
no total.** That is why no reading of the two can be reconciled, and it is the
form to write if the orchestrator relaxes the bar. It is recorded in the lead
and on both notes so nobody re-derives it. This pass did not write it, because
writing it would be the relation the ruling forbids.

**What this pass verified at the lines anyway, re-counted from the dumps rather
than from either note:** L137, L142, L143 and L233 to L244 were opened whole.
L143 says seven genes, with 22 primers against 26 transcript predictions, and
names none of them. The Fig. 5l legend at L137 also says seven, and is a
caption. L235 names two genes, SPP1 and GZMK; L236 names six, IL2, IL7, IL1B,
PTX3, TAP1 and TNFAIP3 — **eight names across the two methods lines**, neither of
which gives a total. **No line in the document prints eight**, so any sum is the
book's own. The exhaustive searches behind the absence are already recorded on
both notes and in sections 4 and 5 of that rulings report, and were not re-run.

**Nothing factual is missing from the chapter.** Both printed counts are already
claims on body lines, CAT-326 for the seven and CAT-501 for the two and the six,
and `sec-validation` already prints them against each other under one citation.
What it needs is one sentence in the book's voice saying the paper accounts for
the difference nowhere — and the chapter already owns a step of exactly this kind
**in the paragraph immediately before**, where four class sizes that do not sum
to their stated total of 67 are flagged as the book's own arithmetic. That
device is the right home for this one.

## 3. CAT-319, the threshold and the withheld chromosome

**PROMOTED as CAT-639, kind 1, with one correction to the request.**

Body lines, not captions. L36 is the results paragraph: discovery was run on a
human annotation with chromosome 1 left out, the withheld chromosome 1
annotation was used as the standard for scoring the calls there, and the
precision observed across settings of the rate is reported as confirming that it
is well calibrated. L169 is the methods line for the same exercise and adds that
it ran over all samples of the series. L30, the Figure 2 legend, is **not** cited.

**The correction: "calibrated by withholding" is wrong, and three documents say
it.** `RESUME.md` section 4, lead 81 and the dispatch for this pass all say the
threshold **was calibrated by** withholding one chromosome's annotation. L36
presents the withholding as a **check** that confirms the rate is well
calibrated. CAT-319's own note has the right word — "checked" — so the note was
right and the three summaries of it drifted. What L36 gives as the mechanism
behind the default value is a different thing, the tool's own estimate of the
fraction of transcripts the annotation is missing, overridable by the user;
CAT-639 carries both, so a writer is not left to infer one from the other.

**Three chromosome 1 exercises in this document must not be merged, and two of
them withhold annotation**, so the distinction is in what each measures:

- L32 with L168: the underlying classifier, trained on read classes from the
  other chromosomes and tested on chromosome 1 and the spike-in chromosome
  against baseline statistics.
- L36 with L169: where the rate's own interpretability is measured. **This
  record's.**
- L38 with L170: a random half of the chromosome 1 annotation held back, the
  benchmark against three named tools.

An earlier draft of CAT-639's note said the first of these did not withhold
annotation. L32, opened whole, says the annotations were removed there too. The
note was rewritten rather than softened.

**One trap recorded in the note, with no verdict on either wording.** L169, the
methods line, measures the precision of chromosome 1 read classes **below** the
varying thresholds. L30, the figure legend, has **one sentence covering its
panels d, e and f together** and describes the read classes **above** the
threshold. Those three panels are this rate, read count and gene proportion in
turn; for the two count-like parameters above is the passing side and for this
rate below is, so one sentence cannot be right for all three, and which of the
two wordings is the loose one is not something either line settles. **A writer
takes the direction from L169**, which is the methods line and the one this
record cites. Whether this is the chapter 9 case SCHEMA's caption rule alludes
to was not checked and is not asserted.

The reading that the check inherits the completeness assumption the rate is read
under — a withheld annotation is still an annotation — is this project's and is
**kind 3**. The chapter already states that circularity in its own voice at
`sec-filtering` and should keep it there.

## Should the chapter's writer be told the withdrawn sentence is citable?

**Partly, and the exact scope matters, because this is the mistake AGENT-BRIEFS
records the orchestrator making after the last split.**

- **`sec-filtering`, the withdrawn clause.** It is **not** citable as it stood.
  The chapter's present sentence — the two rules "both drawn from the earlier
  literature, the winner being the evaluating group's own" — is correct and is
  CAT-484. What is newly citable is CAT-638: one of the two filters is
  credited by name to an earlier publication whose four authors are none of them
  on this paper's nineteen-name byline. A sentence may say that. A sentence saying the comparators were nobody's
  entry, or were not tuned or configured by their developers, may not be hung on
  a citation; it is the book's own and L44 of the same paper shows why. The
  contrast the section wants is available in full by citing CAT-638 beside
  CAT-490, which has the consortium inviting developers to submit and seven cited
  tools' developers on its author line.
- **`sec-filtering`, the dial.** CAT-639 is new and citable, and the paragraph
  can now say both how the default rate is set and that the reading of the rate
  was tested on a withheld chromosome. It must not say the threshold was
  *calibrated* by that withholding.
- **`sec-validation`, the manatee counts.** Nothing new is citable, and the
  reason is a ruling rather than a reading: no record may relate the two
  selections. The sentence the section needs is the author's, on the model of
  its own "by this book's own arithmetic" in the paragraph immediately before.

## Two hand edits only the orchestrator can make

`merge_blocks.py` appends leads and has no patch syntax for them, so neither of
these is in the block.

- **Lead 81 still says the threshold was "calibrated" by holding back one
  chromosome's annotation.** L36 says it was checked that way. Lead 81 also says
  the line carrying the statement "was not identified in this pass"; it is L36,
  with L169 in the methods, and CAT-639 now cites both. The lead should be
  amended or marked spent.
- **`RESUME.md` section 4 carries the same "calibrated by" wording**, and its
  second bullet describes fact 2 as promotable, which this pass has declined on
  a standing ruling. Both are worth correcting before the next dispatch reads
  them.

## One thing the orchestrator needs to know about the repository

**A sibling agent committed an intermediate version of this block while the pass
was still running.** Commit `0216fc3`, a chapter 2 records commit, carries
`research/reviews/ch09/promotions3/P1.yml` and `P1-REPORT.md` as they stood
mid-pass; the finished versions are the ones in the working tree, and they differ
from the committed copies. **Merge from the working tree, not from that commit.**
Nothing was committed from here. The same thing happened to the second promotion
pass this morning, so it is worth saying out loud twice.

## Gates and self-checks

Every gate reported here was redirected to a file in the scratch subdirectory and
that file read whole; nothing in these runs was piped through `head` or `tail`,
and earlier iterating rounds that did are disclosed at the end of this section.
All of these ran on the block as it now stands, after the last edit rather than
before it.

- `verify_claims.py` on the block: **2 claims checked, 0 problems**; 8 note-only
  patches correctly recognised as carrying no source or evidence and skipped.
  Both quotes verify byte-exact.
- `check_claim_echo.py` on the block: **10 entries, 0 reusing a stored quote at
  eight words.**
- `check_claim_digits.py` on the block: **0 claims with a checkable number.** The
  only digit in either claim is the 1 of chromosome 1, which the gate skips by
  design and which is on L36 regardless.
- `merge_blocks.py --dry-run`: **2 added, 8 replaced, 497 claims, 0 problems.**
- **Merged onto a scratch copy of the base and re-run in full**: 2 added, 8
  replaced, 497 claims, 0 problems; `verify_claims.py` over all **497 claims of
  the merged file reports 0 with problems**, and the echo gate over all 497
  reports nothing. `research/09-catalogs.yml` is untouched, and `references.bib`
  came back unchanged in the working tree, as both new records reuse bibkeys the
  file already has. Three earlier full-file verifications were run on earlier
  merges of this block as it was corrected, and each returned 497 and 0; the one
  reported here is the run on the final block.

Beyond the gates:

- **Shared anchors, with offsets computed in the fetched text, not assumed.**
  CAT-638 cites L3, L18, L55 and L162 of PMC5848618 and meets a record on three
  of the four. On L3 it meets CAT-486, whose span begins at character 243 of 351.
  On L18 it meets CAT-308, whose span begins at character 1898 of 2318, and
  CAT-484, whose own quote is not on L18 but on L55; the sentence CAT-638 rests
  on sits at character 1000 of L18. On L55 it meets CAT-310, CAT-311 and
  CAT-484, whose spans begin at characters 477, 1197 and 1672 of 2408. CAT-638's
  own quote is on L162, at character 4 of 241, so it overlaps no span on any
  shared line. **Declared on all sides**: patches to CAT-308, CAT-310, CAT-311,
  CAT-484 and CAT-486 say so, and CAT-638's note names each. CAT-639 shares
  nothing — no record in the file cites L36 or L169, which the merge confirms.
- **Both quotes are slices, never retyped**, cut out of a dumped line file
  between two ASCII anchors by script. Both source blocks were copied out of the
  base file by the same script, so no bibkey, DOI, author list or `preprint:`
  flag was retyped.
- **Both new notes carry the tier inside the note**, which is where this project
  keeps it; there is no top-level `tier:` key here or anywhere in the file.
- **Every caveat is marked by kind.** Both new notes mark their kind-2 rules as
  rules for the prose and their kind-3 steps as this project's reading, and the
  declines name the kind in the patch.
- **All eight patches are append-only.** Each was built by appending to the
  stored note string read out of the base YAML, with whitespace-normalised
  containment asserted before writing. No note lost a word.
- **Shingled every field written at six words** against the 42 dumped line files,
  the within-document grep outputs, REQUESTS.md, P1-REPORT.md and RESUME.md.
  **Zero hits against any corpus line.** Eighteen hits remain against the
  internal documents, and each is deliberate: the "calibrated by withholding one
  chromosome's annotation" wording, quoted four ways in CAT-639's note because
  that is the sentence being corrected; CAT-311's own "earlier published practice
  rather than tools entered by their developers", quoted because that is the
  sentence being split; the title of REQUESTS.md's "rulings the writers asked for
  and did not make" section, quoted in the lead because the lead says fact 2 came
  from there; and SCHEMA's vocabulary, "in the book's own voice" and "kind 3 and
  was declined". Two avoidable echoes were rewritten, one from REQUESTS.md and
  one piece of house phrasing.
- **Extracted every document-and-line label from what was written and diffed it
  against the reads actually made.** First round found four lines named in
  CAT-639's note that had been read only inside a within-document grep's output
  and not dumped to their own files (bio_b55d14c66e9f L30, L32, L38, L170) and
  one in CAT-638's and CAT-484's notes (PMC5848618 L44). All five were then
  dumped and read, and **two of the five did not hold what the sentence said**:
  L32 does withhold the chromosome 1 annotation, where a draft had said only the
  second exercise did, and L44 names no affiliation for the person it credits,
  where a draft had placed him at a company. Both sentences were rewritten. After
  that, every label in the output is a line dumped to its own file.
- **Re-counted every ordinal and count from the dumped line**, not from any
  report: nineteen names on PMC5848618 L3, four in its L162 entry, seven at
  PMC11543605 L143 and L137, two at L235 and six at L236. The
  four-against-nineteen disjointness and the nineteen were computed by script,
  case-insensitively and substring-wise.
- **Re-read both final claims against the dumped lines after the rewrites**, which
  caught four things no gate sees: a clause in CAT-638 asserting which model won,
  which rests on L55 and which the record did not then cite; a later round found
  two more clauses of that claim resting on lines it still did not cite — "an
  existing piece of software", which none of L3, L55 and L162 states, and the
  citation of the tool to its authors, which is on L18 and not L55, so **L18 was
  added and its offsets computed** and the claim now says only that the filter is
  credited by name to an earlier publication; a claim opening that called the dial
  "neither chosen by hand nor left unexamined", which L36 contradicts because the
  default can be overridden; and a descriptor, "long-read series", that neither
  L36 nor L169 states.
- **One verdict withdrawn from a note.** CAT-639's note had said the figure
  legend has the inequality the wrong way round. L30's sentence covers three
  panels and is right for two of them, so the note now records both wordings and
  reaches no verdict, and the rule it states is to take the direction from the
  methods line.
- **Disclosure on truncated views.** No corpus read was piped through `head` or
  `cut`; every read went whole to its own file in the scratch subdirectory. One
  printed view was shortened to screen, bio_b55d14c66e9f L38, and every sentence
  resting on it was then checked against the whole dump file. **Earlier rounds of
  this pass did pipe the block gates through `tail` while iterating**, which is
  the half of the rule the orchestrator broke on 2026-12-05; the final runs
  reported above were redirected to files and read whole, and the two full-file
  verifications were run in the background and their output files read whole.
