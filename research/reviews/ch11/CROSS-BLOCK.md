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
