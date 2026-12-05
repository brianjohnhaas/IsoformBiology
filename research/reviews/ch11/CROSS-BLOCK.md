# What no single-block reviewer could see

Four of chapter 11's eight passes are in. Each of these findings has its two
sides in different review blocks, which is why the eighth pass exists at all.
Recorded here so the corrections pass acts on them once, rather than each block
fixing its own half.

## 1. A real double count, and it is also a dropped qualifier

**PRO-218 and PRO-352 cite the same document and the same line, and PRO-218's
quote is a strict prefix of PRO-352's.** Both state the same finding. I verified
this rather than taking the report's word for it.

Under SCHEMA this is not a legitimate shared anchor. The widened rule permits two
records on one line when their quotes do not overlap and they state different
findings; these fail both halves.

It compounds: PRO-352's quote carries the source's own scope, "for the vast
majority of the protein-coding genes **in these experiments**", and PRO-218's
stops just before it. So PRO-218 is simultaneously the double count and the
record that drops the qualifier, and its claim says "the great majority of
protein-coding genes" with no denominator.

**Recommendation for the corrections pass:** PRO-352 is the better record and
should stand. PRO-218 either goes, or is rewritten onto a genuinely different
finding with a non-overlapping span. Do not simply add a cross-declaration,
which would bless a double count.

## 2. One human result recorded at two strengths, in two blocks

**PRO-060 is taken from an abstract line and says a finding was "confirmed in
human post-mortem brain from three different neurodegenerative diseases".
PRO-283 is taken from the results line of the same paper and says every section
of two diseases was positive and two of three sections of the third.**

Neither record mentions the other. **So a writer's digest that happens to carry
PRO-060 and not PRO-283 states the stronger version of a result the paper
qualifies**, and nothing in the file warns it.

That is a defect class this project has not named before: not a claim that
exceeds its source, but two claims that are each faithful to a different line of
one paper, at different strengths, with no relation declared. The abstract is
the weaker evidence and the stronger sentence.

A third record, PRO-284, exists to say the denominator for the third disease
cannot be settled from that source at all, having checked two method sections
and the supplement. PRO-283 and PRO-284 declare their relationship on both
sides, which is the pattern the undeclared groups below should copy.

## 3. Undeclared shared anchors whose sides span blocks

- **One line carries six records**: three in block A and three in block F. Each
  of the block F three declares the sharing and names only the other two of its
  own trio; the block A three say nothing. Twelve of the fifteen pairs are
  undeclared. Every span is disjoint, so all fifteen are legitimate; they need
  declaring, not fixing.
- **Three more groups on that same document** are undeclared on every side, one
  of them spanning blocks A and B.
- One record's note says it "shares document with PRO-062 but not its line",
  and its own `lines:` includes exactly PRO-062's line. The relationship is
  still legitimate; the note is wrong about it.

## 4. Author relations that only cross-block reading finds

- **Three works the records treat as independent share authors.** One record's
  claim calls a 2017 paper "a later group that reanalysed" a 2016 one; the 2017
  byline carries the 2016 paper's last and penultimate authors. A 2025 paper
  shares at least seven names with the 2016 one. Together these undermine four
  other records' notes and one tier, which currently reads as independent
  validation of a method against a dataset two of its four authors produced.
- **Two records offered as two statements of the sceptical case share two
  authors**, including the last author of each, and one of their notes says the
  overlap "was not established". It is now, from the bylines.
- One note calls two records "same laboratory" when they are **the same paper**.
- A four-paper cluster from one group spans blocks A and F, and one author
  bridges it to the chapter's polyadenylation strand.

## 5. The registry was wrong, not the records

`ALLOCATION.md` listed fifteen sources as read in one version and cited as
another. **The real number is 58.** Two reviewers found it independently: one
spotted a source in the preprint-only list whose records carry a journal DOI and
whose bibliography entry is an `@article`, so the file was telling writers not to
call published work published; the other found four more missing entirely.

The list is now generated from the records rather than kept by hand, because a
hand list of fifteen against a real 58 is worse than none: it implies the other
43 are clean.


# CORRECTION: the contradiction in section 4 is not one

A later reviewer held both sides and established that **PRO-045 and PRO-288 do
not contradict each other.** They are tissue and assay stratification:

- PRO-045 is the fragment-analysis arm, ten lung lines, where the form is
  consistently absent.
- PRO-044 is **the same paper's** RNA-seq arm, 135 lines, where it is present in
  exactly one.
- PRO-288 is prostate tumour cDNA, where it is a major amplicon.
- PRO-287 is breast cancer lines, where it is absent.

So the records are right and the earlier framing of a file-internal
contradiction was wrong. **What survives is narrower and still worth fixing:**
PRO-045's claim carries neither its tissue, nor which arm of its paper it comes
from, nor its own paper's other result. A chapter sentence written from PRO-045
alone would therefore deny something another record measures, not because the
records disagree but because one of them is unscoped.

PRO-287's note declares the stratification properly and is the model to copy.
PRO-288's note names only PRO-287, not the two records on the lung paper.

## A second real duplicate, and this one is byte-identical

**PRO-158 and PRO-385 cite the same document and the same line with a
byte-identical quote span, and state the same two findings.** Undeclared on both
sides, and in different blocks.

**My reading of why it is worse was wrong, and the reviewer that found the
duplicate also corrected me.** PRO-385's wording does call the paper "an earlier
and independent examination", but its note scopes "independent" to a different
paper, which shares no author with it, and three other records use the word the
same way. So the word is not the defect.

**The real consequence is worse and is already in the file.** The chapter's own
notes file uses PRO-158 in one section and PRO-385 in another as a separate
voice. **So the chapter is already set up to cite one abstract twice as
corroboration**, and because both records share a bibkey, no gate sees it.

## The label swap, written down so a corrections pass cannot reverse it

Three records touch a gene whose isoform labels changed between the 1994 naming
and the current one, and one record already has them backwards. Established by
two reviewers independently, from two documents read whole plus the 1994
abstract:

- **seven exons = the newer `a` = the older `b` = the three-lysine form**
- **six exons = the newer `b` = the older `a` = the two-lysine form**
- five exons = `c` in both = the PKE form

**CORRECTED 2026-12-05. The first two bullets were written inverted, in the file
written to stop exactly that error.** They contradicted the sentence directly
beneath them, which was right, and a corrections agent obeying the bullets
literally would have judged the defective record already correct and left it
inverted.

Four legs, each read whole by that agent and re-read by the orchestrator:

- L41 of the newer paper: the transcripts named `Rps24a`, `Rps24b`, `Rps24c`
  encode the protein isoforms S24-3K, S24-2K and S24-PKE respectively.
- L242 of the same paper: transcripts containing 7, 6 or 5 exons were designated
  `S24b`, `S24a`, `S24c` in the older scheme, and the authors renamed these
  `Rps24a`, `Rps24b`, `Rps24c`.
- The L42 legend.
- The 1994 abstract: `S24a` lacks exon V and is missing a C-terminal lysine that
  the other form encodes.

**The lesson is that writing a mapping down is not the same as writing it down
correctly**, and a cross-reference table is exactly where an inversion survives,
because every later reader treats it as settled. The prose sentence beneath
these bullets stayed right while the bullets were wrong, which is why the
contradiction was findable at all.

**The `a` and `b` labels swap between the two schemes; `c` is stable.** Anything
reading the newer `a` as the 1994 `a`, or as the lysine-poorer form, has it
backwards. This is recorded here because it is the one ordering in this
literature that cannot be safely inferred, and because a corrections agent
working from one document would reintroduce the error.

## One more for the matrix pass

A benchmark offered as a neutral third-party comparison thanks, in its
acknowledgements, the second author of the rival tool it compares against, for
advice on running one of the compared tools. Readable on the line, so promotable.


# Two illegitimate overlaps, each found independently by two reviewers

Both pairs are cross-block, which is why they survived seven single-block
reviews until two reviewers happened to hold a side each:

| records | document, line | overlap | state |
|---|---|---|---|
| PRO-158 / PRO-385 | 119260823 L1 | byte-identical, 126 bytes | undeclared on both |
| PRO-218 / PRO-352 | 67740653 L1 | one contained in the other, 79 bytes | undeclared on both |

Every other multi-record line in the file is substantively disjoint and
therefore legitimate. The defect in those is declaration, not double counting:
one trio declares on one side only, six pairs are one-sided, and one line
carries six records with twelve of fifteen pairs undeclared.

# PRO-005 is cheaper to fix than I told two reviewers

I described this as an inference needing two bylines. It is not. **The
attribution is on the record's own cited line**: the source says "similar trends
as compared to **our** GENCODE analysis", and PRO-005's claim renders that as
"the annotation-derived analysis".

One word turns a self-comparison into an outside one. So it is a kind-1 missing
fact, anchorable where the record already points, not a judgement requiring a
byline comparison.

The dependence is also stronger than the record built to declare it says: the
same paper states that the data were analysed with a pipeline the authors
previously developed, which is a shared method and not only shared people.

# What is now established about chapter 11, seven blocks in

**No claim figure is wrong anywhere in 316 records.** Every reviewer checked and
every reviewer reported the same thing. The two `number wrong` verdicts in the
last block are a correct pair of figures attached to the wrong comparison arm,
and a proportion that exists only in a note. That is the sixth chapter where
this holds.

**Six reviewers disclosed truncating a corpus read against instructions**, and
in at least three cases the truncation produced a finding that the whole line
then destroyed. One reviewer's wrong finding about a figure caption became a
better finding about a methods line once read whole. The count of wrong
conclusions from truncation in this project is now well past nine; the useful
number is that every single one was caught by the agent that made it.
