# Where to pick up

Current as of 2026-12-13, early hours. The book's measured state is in
`research/reviews/LEDGER.md`; this file is what is open.

**Work is on hold until 2026-12-20.** Nothing is half-finished: the tree is
clean, all 11 gates pass, and everything is pushed. The first item below is the
first thing to do when it resumes.

## The chapter 2 merge: everything it needs is now decided

`research/drafts/ch02-animal-tree-2026-12-12.qmd` (39 records, 166 sentences)
and `research/drafts/ch02-worked-cases-2026-12-12.qmd` (31 records, 173
sentences) cover all seventy of chapter 2's uncited records. **They are not
merged, and the reason is time rather than readiness.** Merging them takes the
chapter from 8,463 words to about 18,900, which is the largest single change the
book has had, and it was ready at 21:00 on a day that stops at 23:40. Landing
that without an audit is the mistake this project keeps writing down.

Everything the merge needs has been settled, so it is now a mechanical job:

1. **Records.** Reviewed against their sources, 34 amended, then corrected: 21
   records amended, 12 at the claim, 3 new (`ANM-115` cephalopod independence,
   `ANM-116` a methodological caveat, `ANM-117` the chapter 2 against chapter 3
   class-balance difference). `verify_claims.py` on the file is clean at 213.
2. **Drafts against the corrected records.** `ch02/drafts-recheck-2026-12-12.md`
   names 14 sentences that were wrong and 2 understated, each with a replacement
   written from the claim. A corrections pass has applied them; see
   `ch02/drafts-corrected-2026-12-12.md` for what it did and where it departed.
3. **The opening.** Keep the phenotype test; it is not stranded. Seven of the
   worked-cases records do tie an isoform difference to a phenotype, and an
   eighth does at gene level. What fails is the claim that the test is the
   inclusion rule, which 62 of the 70 contradict, so add a clause for the two
   other kinds of evidence: surveys of how much of this biology exists across
   the tree, and measurements that stop short of the tie. The paired sentence is
   at `chapters/02-animals.qmd:961`, **not `:889` as both drafts say**, and
   narrowing it to "the worked cases" is still too strong.
4. **Landing order, and a third collision neither draft saw.** Both drafts
   target the same gap in `#sec-sexdet-fly`: the worked-cases draft puts four
   `###` sections there and the tree draft a new `##`. **The `###` sections must
   land first**, or they end up underneath the `##`. In the closing paragraph the
   worked-cases draft's stated order and its named phrase change are both right,
   and the phrase change is necessary rather than optional; keep the tree
   opener's second clause. **Every chapter line number in both drafts is stale.**
5. **The callout's `NN` is forty-two**, of 114 cited sources, and the preprint
   count becomes five. One of the three preprints already in the chapter is a
   clustered-protocadherin source, so the callout's "several Dscam1 records"
   already mis-describes it.
6. **Style.** The chapter sits near the 19.0 mean with little headroom and the
   drafts are 339 sentences. Expect the style gate to fight; the drafts were
   written short on purpose, at 17.5 and 16.4 mean.

Two things the merge must not do. The tree draft's 23-species figures at about
`:103-106` are correctly scoped and must be left alone; it is the restatement
further down that drops the floor scope. And the chapter may not say how many of
the 65 species are animals, in either direction: no line gives a subtotal, 23 is
a floor-restricted set, and the claim that the paper does not state it rests on
a grep nobody has re-run.

## Open, in order

1. **Chapter 2 against chapter 3, a live contradiction.** `ANM-037` has intron
   retention commoner than cassette exons in all but one of 65 eukaryotes,
   animals included. Chapter 3's `#sec-class-balance` has cassette exons much
   more frequent in its 13 animals. Two surveys, opposite orderings for the same
   clade. SCHEMA requires a record stating that the two surveys' inclusion rules
   differ before the counts may sit side by side. The records review was asked
   to settle what the lines support.

2. **Chapter 2's severity-2 and -3 findings**, in `ch02/prose/HANDBACK.md`.
   Severity 1 is repaired. Still open: two reviews cited for primary findings at
   five sites, with `holzmann2011fgfrigiiisplicing` the worse of the two; a
   byline overlap behind the Bcl-x disagreement that no record carries; and
   fifteen dropped qualifiers.

3. **Chapter 12's severity-2 list**, in `ch12/prose/HANDBACK.md`. Severity 1 is
   repaired. The chapter's own records pass was dispatched for the Sheynkman
   laboratory overlap, the morpholino control, the two instrument models and the
   PD-L1v178 bound.

4. **Chapter 5's section 2 and section 4.** Section 3's promotion pass has
   landed as `LR-129` to `LR-146`; section 4 is a table of every platform figure
   with whether it carries a date and a chemistry, and eight carry neither.

5. **TECH-123 needs narrowing.** It still calls its pair "an independent
   replication", wording a review removed from `TECH-125` in November and never
   carried across. Chapter 4's "An independent group reached the same
   conclusion" matches the surviving wording, so the prose is waiting on the
   record.

6. **Chapters 2 and 13 have never had a records-against-sources review**, and
   chapter 13 has never had a prose review at all.

7. **Figures, restated because the old note was wrong.** `figures/WANTED.md`
   asked for two figures that had already been drawn, and this list repeated a
   claim that four chapter 1 figures were owed. Checked: chapter 1 has no
   dangling figure reference and carries exactly one figure, in 19,913 words,
   which is the real opportunity. The book has fifteen figures against 544
   `figure_idea` fields, so there is no list worth keeping; draw one where the
   prose has a comparison a reader cannot hold in mind.

8. Longstanding: three glossary terms await sign-off; the fable-model read of
   the whole book last of all, with `Agent` and `model: "fable"` on a fresh
   subagent type and not a fork.

## One question for the user, asked three times and still open

Chapter 5 now discloses that the book's director is an author of **two** of the
methods it describes, not one, because a disclosure naming one of two reads as
partial and the research file's own lead says so in those words. The callout
keeps the distinction the records insist on: what this project records is that
its director is an author of the long-read framework, and what the two author
lists establish is that they carry the same name.

**What is still the user's call is whether to say it plainly** rather than as a
shared name string. Stating it plainly rests on this project's own record of who
directs it, not on anything a document shows. Narrowing it back to one method is
the other option, and `ALLOCATION.md` as written instructs one disclosure for
one method.

## Reviews now in the repository

| chapter | report |
|---|---|
| 01 | `ch01/prose/HANDBACK.md`, plus `ch01/disclosures-audit-2026-12-12.md` |
| 02 | `ch02/prose/HANDBACK.md` — first ever, 36 findings |
| 04 | `ch04/prose/HANDBACK.md`, plus `bylines/PASS-04-2026-12-12.md` |
| 05 | `ch05/prose/HANDBACK.md`, plus `ch05/promotions/PASS-2026-12-12.md` |
| 06 | `ch06/prose-HANDBACK.md` |
| 10 | `ch10/prose/HANDBACK.md` |
| 11 | `ch11/prose/HANDBACK.md`, plus `ch11/secondread/` |
| 12 | `ch12/prose/HANDBACK.md` — first ever, 36 findings |
| 03, 07, 08, 09 | their own directories |

Chapter 13 has none. Repair from the hand-back, never from a summary: a
hand-back quotes both sides of every finding and gives the site, and a summary
of one has produced a wrong repair on this project more than once.
