# Chapter 2 severity-3 repairs — 2026-12-18

Worked from `research/reviews/ch02/fable-read-2026-12-18.md` itself, which quotes
both sides of every finding, and never from a summary of it. Every finding was
located by its quoted text, not by its line number: the report is anchored to
`d26bbff` and the chapter has moved since.

No paper was opened and `paperclip` was not run. Every ruling below is prose
against records. `chapters/02-animals.qmd` is the only file edited; record
amendments are patches in `research/reviews/ch02/records/BLOCK-sev3-2026-12-18.yml`
and `merge_blocks.py` was not run. `research/reviews/RECORDS-OWED.md` was read
and not edited.

The chapter now stands at 1,772 lines, md5 `cb1e224dc405c0e0c2a0640ca4c08c5e`,
787 sentences, mean 18.4. **That invalidates every `chapters/02-animals.qmd`
line number in `RECORDS-OWED.md`**, whose register-wide note pins them to md5
`2512b2b3f72a92c123d64d6c36d590f0` and already warns that the file had moved
twice before this pass. Twenty hunks moved it again.

## Counts

Convention: the report numbers 17 findings, and three of them (3.11, 3.13, 3.16)
carry sub-parts, so both figures are given.

- **Findings worked: 17 of 17** (22 parts, counting 3.11 as 2, 3.13 as 2 and 3.16 as 4).
- **Prose edits made: 21**, at 21 sites in 17 sections, in 20 diff hunks. They
  took 35 write operations; 4 of those changed no word (rewrapping a line this
  pass had made over-long) and 10 corrected this pass's own first attempt.
- **Findings closed outright: 15.** Fourteen are closed by prose with nothing
  owed (3.1 to 3.10, 3.12, 3.13, 3.14, 3.15) and one is closed as not-a-defect
  (3.17). **Sixteen** findings received a prose edit; the two that are repaired
  but not closed are 3.11 and 3.16, each of which also owes a record.
- **Closed as not-a-defect: 2 parts** — 3.17 whole, and 3.13's second half.
- **Records owed: 5.** All five are already listed OPEN in `RECORDS-OWED.md`.
- **Record patches written: 5** (2 claim corrections, 3 note flags).
- **Notes-checklist items ruled on: 42 of 42.**
- **Uncited-sentence list: all three categories ruled on**, 44 sites.
- Severity-1/2 residue found still standing: **3 findings**, reported below and
  not reopened.

---

## The seventeen

**3.1 — repaired in prose.** "across 65 eukaryotic transcriptomes by a single
method" was the defect; `ANM-116`'s claim says the skipping rate is counted off
the three exon-to-exon junctions of a triplet and the retention rate off the two
junctions spanning an intron's ends, which is two counting rules and not one.
The phrase is cut and the sentence now ends at "transcriptomes". Chapter 3
:93-94 uses the same phrase of the other survey and is outside this pass;
flagged to the caller rather than edited.

**3.2 — repaired in prose.** The poly(A) caveat is `ANM-116`'s whole point and a
kind 2 rule the section was breaking. Added, cited to
`graubove2018exonskipping`, which `ANM-116` anchors in that paper's Methods as
full text: "Those authors warn in their methods that comparing their retention
frequencies between species carries more of the variability of library
preparation than comparing the skipping ones, because only the retention
estimate is thought to move appreciably with poly(A) selection efficiency."

It is carried at the between-species scope `ANM-116` gives it, and the bridge to
the within-species ordering of `ANM-037` is that record's kind 3 reading, so it
is **not** asserted and not attributed to either paper. **Placement was the hard
part and the first attempt was wrong.** Put directly after the junction-counting
sentence, it stood between the ordering and "Its authors say that runs against
the received picture", so "that" pointed at the poly(A) warning instead of at
the ordering. It now closes the paragraph, after the weakly-expressed-transcript
correlation, which restores the original adjacency exactly and puts the two
detection-sensitivity points together. The word poly(A) now occurs in the
section, which it did not.

**3.3 — repaired in prose.** "and the sponges are two" claimed a sponge sample
size no claim carries; `ANM-039` licenses only that two sponges appear in the
frame-preservation test, and `ANM-036` names the sponges as a clade without a
count. Rewritten to "the ctenophore and the placozoan in that comparison are
each one named species, and the frame-preservation test above names two
sponges", which attaches the count to the test that names them.

The same defect had a second instance in the frame-preservation section, which
the report did not list and the under-fixing lesson in `AGENT-BRIEFS.md` says to
grep for: "In **the** two sponges the signal shows up only in..." presupposes a
definite pair where `ANM-039`'s claim says "In two sponges". The article is
dropped.

**3.4 — repaired in prose.** "isoform counts were not measured" asserted an
absence about a paper from `ANM-065`'s note. Rewritten to "The measurement there
is completeness of recovery rather than a count of isoforms", which reads off
`ANM-065`'s claim (single-copy-orthologue completeness) instead of stating what
the paper did not do.

**3.5 — repaired in prose.** "inferred junctions in one dataset" was the note's
wording; the claim has "estimated" and "the exon junctions in their RNA-seq
data". Rewritten to "The estimate counts exon junctions rather than transcript
molecules". The following sentence already carries the inference, and "estimate"
keeps `ANM-093`'s kind 2 rule.

**3.6 — repaired in prose.** `ANM-102`'s kind 2 rule forbids writing the result
as a property of high-altitude flies in general; the body obeyed and the heading
did not. The heading now reads **"The splicing tracks altitude within one
variant class and the allele does not"**, which matches the body's own scoping
sentence. It opens on an article, so the heading budget is untouched.

**3.7 — repaired in prose.** The painted turtle is a second non-experimental
case, and the chapter's own turtle section opens by saying so. The first attempt
here wrote "Two are measurements instead", which is a count this pass never
enumerated and which the report does not claim either. Now: "This one is a
measurement made on flies caught in the wild, and the painted turtle below is
another." No number, and the pointer runs in the right direction.

**3.8 — repaired in prose.** Nothing in `ANM-099`, `ANM-100` or `ANM-101` names
a neural tissue; the three *tardbpl* claims give a curved tail, death by 10 days
and a reduced escape response. The spastin and *neflb* records do name neural
readouts, so the generalisation fails on exactly one of the three. Replaced with
a statement about this book's own selection: "All three were taken as
isoform-resolved cases rather than as a sample of zebrafish biology", which keeps
the point the sentence was there to make.

**3.9 — repaired in prose.** `ANM-077`'s claim is about whether the transcript
"was seen at all", and the junction-specific qPCR inside the same claim placed it
at stages 19 and 22, so it was never absent. The heading now reads **"The
reference decided whether it was seen"**, which is the claim's own word and
matches the body sentence directly beneath it.

**3.10 — repaired in prose.** `CEL-010` is `abstract_only`, and its note says
the abstract does not give the matching figures for the CD45RB and CD45RABC
lines. The chapter stated the absence flatly. Now: "The abstract this book holds
does not give the three expression levels together, so that is three dose effects
rather than one comparison at matched dose." The absence is scoped to the
document this book has, which the briefs allow in the book's own voice.

**3.11 — two parts, both closed.**

- *First part, repaired by deletion, with a record owed.* "The allele is not the
  only variable in it" is `DSC-028`'s note. The facts under it, that overall
  gamma-protocadherin protein is reduced in this allele and that a
  high-expressing gamma-C4 transgene rescued only incompletely, are kind 1 and
  promotable; no claim in the file carries either, checked by grep over all 213.
  **The first attempt replaced the clause with "The result rests on one allele",
  and that was wrong**: the note itself records a transgene experiment as well,
  so the result does not rest on one allele, and no field of this record states
  what it does rest on. The ranking went with it, because nothing in the record
  supports a tier either. The sentence is deleted outright. **What happens to the
  note's fact meanwhile:** the chapter reports the gamma-C4 exception with its
  preprint status and without a caveat, which understates the confound until the
  promotion lands. That is the safe direction, and the flag on the record says so.
- *Second part, repaired in prose.* "Nothing in that paper mentions Dscam1 at
  all" is a wider absence than `DSC-027`'s note, which says only that the
  contrast "is not stated in this paper". Deleted. The next sentence already owns
  the comparison as this book's, so nothing is lost.

**3.12 — repaired in prose.** "One distinction runs through every case in this
chapter" is false of the surveys, the spliced leaders and the recoding sections.
Now "runs through many of the cases in this chapter", which the next sentence
("Several of the examples above") already matched.

**3.13 — two parts, one repaired and one closed.**

- *First part, repaired in prose.* "not yet reviewed by a second reader" is no
  longer true: `prose/HANDBACK.md` read the older material on 2026-12-12 and
  `fable-read-2026-12-18.md` read the merged chapter today. The first attempt
  said "read against those records twice", which overstates, because today's read
  says about a hundred sentences were read as prose without their records. The
  callout now says what each pass covered rather than counting reads: "Its prose
  has been read against those records in two passes, the first over the chapter
  as it then stood and the second over the chapter after it roughly doubled in
  size, and most of what they found is applied. No subject-matter expert has read
  it." That is the pattern chapters 6 and 8 use in the same callout, and "most"
  rather than "all" is the three residual severity-2 sites below.
- *Second part, closed as not-a-defect.* The reviewer calls the benchmark
  omission harmless and the sentence otherwise accurate, and it is: the sentence
  is about taxon sampling of the animal tree, and the long-read benchmark is a
  method result, named three paragraphs later. Not worth the churn in a callout
  whose other sentences carry the `own-count` marker.

**3.14 — repaired in prose.** "The mechanism is therefore well established for
exon 6" sat fourteen lines after the chapter's own disclosure that the
confirmations are one group's, which `DSC-029` establishes inside one document.
**The first attempt wrote "On that group's own evidence", which was worse than
the defect**: the sentence immediately before it is "The same group disputes the
pairing model for that cluster", so "that group" read as the disputing Srrm234
group rather than the confirming one. Now: "The mechanism for exon 6 therefore
rests on one group's confirmations, and the exon 9 account is argued over." The
dispute is a second group's (`DSC-014`), so the contrast still reads and neither
group is misnamed.

**3.15 — repaired in prose.** The sentence appeared twice. The first copy, in
the paragraph before `SWI-034`'s experiment, is deleted along with its "so both
readings hold at different levels and the section carries both", whose two
readings had not been introduced there. `SWI-034`'s note requires the chapter to
say that both readings hold, so the clause is not dropped but moved to the end of
the `SWI-034` paragraph with the two readings named: "Both readings hold at
different levels, since the dose of one isoform does the work and a splice choice
sets that dose, so this section carries both." The dose reading is `SWI-034` and
the composition reading is the `SWI-033` paragraph immediately above, so both are
introduced before the sentence now lands.

**3.16 — four parts, three repaired and one owed.** The three correction files of
2026-12-12 and the merge audit were searched first: none of these four had been
ruled on since, so all four were open.

- *HANDBACK 15, repaired in prose, with a record owed.* "So the cycle closes,
  which the fly cascade's does not" carried two defects: an absence about the fly
  cascade that no record tests, and a degree of closure that lives only in
  `CEL-008`'s note (the returning epitopes reaching about 60 to 70 per cent of
  naive levels). Replaced with "So this switch has been watched running in both
  directions", which `CEL-007` and `CEL-008` support and which states no degree,
  no figure, and nothing about the fly. No claim in the file contains "60 to 70",
  checked by grep; the note names a line for it, so it is promotable.
- *HANDBACK 29, repaired in prose.* `SWI-023`'s claim scopes the skin-barrier
  failure to the epidermal deletion, in those words. The chapter now reads
  "widespread developmental defects, including failure to build a skin barrier
  when the pair was deleted in epidermis". `SWI-023` is the only claim in the file
  containing either "skin barrier" or "epidermis", so the scope is its own.
- *HANDBACK 26, record owed.* `DSC-012`'s system (Drosophila S2 cells, not brain
  tissue) is kind 1 and promotable, and no claim in the file carries it: a grep
  of all 213 claims for "S2 cell" and for "thiouridine" returns none. This pass
  opened no line and cannot say which line names the cells, so it cannot be
  written from the note and cannot be added to the claim. The prose is left as it
  stands and the record is flagged. The report listed four other sites under
  HANDBACK 26; the fable read re-derived only this one, and neither did this pass.
- *HANDBACK 18, repaired in prose.* `DSC-019`'s "does not separate an immune role
  from a neuronal one" is this project's reading of a whole-animal deletion,
  which makes it kind 3, so the chapter may state it in its own voice. Added
  after the infection result: "The deletion is carried by the whole animal, so
  this book cannot separate an immune role from a neuronal one here." The
  paragraph is framed "outside the nervous system", which is why this mattered.

**3.17 — closed as not-a-defect.** The reviewer reports it as a judgement to own
rather than a defect, and that is right: "a grade below an isoform-restricted
intervention" is this book's own tiering, it is in the book's voice, and the
report's own uncited-sentence list files it under judgement audibly owned. No
edit.

---

## The two records-side matters

**`ANM-039` — the claim's superlative is unsupported, and the record contradicts
itself.** The claim said the frame-preserving signal appears only once "the most
frequently skipped exons" are looked at on their own. Its note opens by defining
the subset as exons skipped at 30 to 70 per cent, and then says two sentences
later "which is why the claim is scoped to the highly alternative exons" — which
the claim then was not. Those are not one set, and the difference runs the wrong
way: a 30-to-70-per-cent band *excludes* the exons skipped most often of all, so
the superlative described a different subset from the one the note defines.

Ruled: the superlative goes. In the patch block the claim now reads "the highly
alternative skipped exons", which is the note's own term and the term the stored
quote carries; the word-diff is two words for two and no figure changes.
**"The note was right" is not claimed and was not available**: this pass opened
no paper and cannot say what L37 states. The correction is made from the
disagreement inside the record and from the stored quote.

The **30-to-70 band stays note-only and is owed.** Nothing here establishes
which line defines it, and a grep of all 213 claims for "30 to 70" returns none,
so no claim and no chapter sentence may state the band until a reader anchors it.

The chapter followed the claim at one site and was corrected in the same pass:
"In two sponges the signal shows up only in the highly alternative skipped
exons." The paragraph beneath it already used that term for the same subset, so
the two now agree.

**`ANM-105` — the claim asserts on its anchor something that anchor cannot
carry.** The claim opened "The dung-beetle horn result that the citing
literature turns into an isoform story is, in the primary's own abstract, a
whole-gene one". The evidence block gives one anchor, L1, which the record's own
`text_access` declares to be the primary's abstract. Whatever that abstract
says, it cannot state how papers published later cite it, which is a ruling about
the kind of anchor and needs no reading of the line. The support for that half
was never L1: it is the three documents in this corpus that the note names.

Ruled: the relative clause is removed in the patch block, leaving the claim
stating only what it attributes to the abstract. The word-diff is a pure deletion
of nine words with no digit either side. The citing-literature half is a kind 1
fact about documents this corpus holds and **needs its own record, anchored in
those three documents**, before any chapter sentence may cite it. `ANM-105` is
the only claim in the file containing "citing literature".

**Consequence this pass did not act on.** `chapters/02-animals.qmd` still says
"The citing literature turns this into an isoform story", uncited at the
sentence. Today that sentence has `ANM-105`'s claim behind it; when this patch
merges it will not. The sentence is the unrepaired half of severity-2 finding
2.7, outside this pass, and rewriting it now would leave it less supported than
it is. It is left standing and the record's note says what has to happen next:
either it cites the owed record, or it is rewritten in the book's own voice as a
statement about what this corpus holds.

---

## Notes checklist, 42 rows

All 42 ruled on. Three bear on severity 3 and are repaired above:
**`ANM-116`** (poly(A) caveat, 3.2, now carried), **`ANM-065`** (absence from a
note, 3.4, now stated as what was measured), **`ANM-102`** (heading unscoped,
3.6, heading rewritten).

**Twelve rows point at severity-1 or severity-2 findings.** Nine are repaired in
the current text, confirmed by locating each quoted defect and finding it gone or
scoped: `ANM-070` (1.1), `ANM-086` to `ANM-088` (1.2), `ANM-090` (1.4),
`ANM-087` (2.2), `ANM-055` (2.6, the heading is now "Recoding in one hemipteran,
as its authors read it"), `ANM-060` (2.8, "a figure those authors carry in from
earlier work"), `ANM-092`/`ANM-094` (2.10), `ANM-063` (2.14, the four-name link
now disclosed at the Dscam1 confirmations), and
`ANM-049`/`ANM-052`/`ANM-053`/`ANM-115` (2.12, the third leg now stated from the
adaptive paper's own reference list).

**Three are not repaired, so the brief's "severity 1 and 2 are already repaired"
overstates the chapter by that much.** None was reopened here.

- **`ANM-117` row, finding 2.4, half repaired.** The slide from the sponge
  authors' comparator to `@sec-class-balance` is fixed: the chapter now says the
  survey "cites the expressed-sequence work behind @sec-class-balance as an
  instance of the evidence type its detection argument is about". The other half
  stands verbatim: "The comparator half of that reading is that skipping leads
  the mix in bilaterians" is still uncited and still without the note's "usually"
  or its attribution to earlier work. `RECORDS-OWED.md` carries this site twice.
- **`ANM-043` row, finding 2.5, not repaired.** Both sentences stand verbatim as
  the report quoted them. A record is owed before this can be written at all: the
  relation is read from the paper's own Table 1 rather than from this project's
  author lists, so the own-voice formula used elsewhere in the chapter would not
  be true of it, and the 2026-12-12 byline ruling makes a note-borne byline
  relation promotable rather than writable.
- **`ANM-105` row, finding 2.7, half repaired.** Heading and body are scoped; the
  "citing literature" sentence stands. See the records-side ruling above.

**The twenty-seven rows the reviewer found clean needed no action, and here is
exactly how far they were checked.** This pass's twenty hunks fall in seventeen
sections, listed by the heading preceding each hunk's start: the front callout,
"Splicing across the animal tree", "Frame preservation and its one exception",
"Sampling bounds what the tree can say", "One exon from each cluster",
"Dscam1 diversity and surviving infection", "Clustered protocadherins reach the
same end by other means", "A mite trans-splices one Dscam locus", "The mouse
experiments locate the active ingredient", "The ectodomain's effect on signalling
is disputed", "The switch runs backwards as well", "Period's thermosensitive
intron in the wild", "Zebrafish supplies three worked cases", "The ratio moved at
stage 15", "Splicing regulators as developmental switches", and the ends of the
*fruitless* and turtle sections where two hunks begin in context lines.

For each clean row whose section is in that set, the row's own site was re-read
in the current text and still obeys: `ANM-038` (23 given, threshold not stated,
untouched at the head of its subsection), `ANM-039`/`ANM-046`/`ANM-048` (the "one
species counted twice" passage, in the adjacent untouched subsection),
`ANM-044`, `ANM-071` and `ANM-072` (the detection argument and the mirror-image
paragraph, both untouched; the sentence this pass added is the authors' own
methodological warning, correctly attributed), `ANM-093` (the word "estimate"
kept, and the mite work still not filed with the spliced leaders), `ANM-095` (the
two penetrances still not levelled), `ANM-097`, `ANM-099`, `ANM-100`, `ANM-103`,
`ANM-104`, `ANM-075`, `ANM-076` (temperature not sex, untouched; the heading
change does not bear on it), `ANM-078` and `ANM-080`.

For the remaining clean rows — `ANM-061`, `ANM-062`, `ANM-064`, `ANM-050`,
`ANM-074`, `ANM-052`, `ANM-058`, `ANM-081`, `ANM-083`, `ANM-085`, `ANM-089`,
`ANM-091` — the diff shows this pass changed nothing in their sections, and they
are taken as the reviewer found them. That is the whole of the check: no
independent re-derivation of a clean row was attempted.

## Uncited factual sentences, all three categories

- **Judgement audibly owned, 21 sites: no action**, which is the reviewer's own
  disposition and holds after re-reading them. 3.17 is one of these.
- **Statements about this book's own corpus or records, 13 sites: no action.**
  The form at :707-708 is the one this pass leans on, and 3.10 and 3.16d are
  written to the same pattern.
- **Defects, 10 sites.** The three severity-3 members are repaired: :191-192
  (3.4), :1278-1279 (3.7), :1324-1325 (3.8). Of the seven severity-1/2 members,
  four are repaired in the current text (:1467-1469, :1641-1642, :1657-1660,
  :1683-1685) and three are the residue listed above: :158-159 (2.4), :709-710
  (2.7) and :1716-1719 (2.5).
- **Two uncited sentences added by this pass**, both in the first category and
  both audibly the book's: "The deletion is carried by the whole animal, so this
  book cannot separate an immune role from a neuronal one here" (3.16d, `DSC-019`
  kind 3) and "Both readings hold at different levels, since the dose of one
  isoform does the work and a splice choice sets that dose, so this section
  carries both" (3.15, `SWI-034` kind 3).

## Records owed, five

1. **`DSC-028`** — overall gamma-protocadherin protein reduced in the gamma-C4
   allele, and the incomplete transgene rescue. Kind 1; no claim carries either.
2. **`DSC-012`** — the measurement system, Drosophila S2 cells rather than brain
   tissue. Kind 1; no claim carries it.
3. **`CEL-008`** — the returning epitope levels reaching about 60 to 70 per cent
   of naive levels. Kind 1, with a line named in the note.
4. **`ANM-105`** — what the citing literature does with the horn result, anchored
   in the three corpus documents rather than in the primary.
5. **`ANM-039`** — the 30-to-70-per-cent subset definition, anchored where it is
   actually stated.

**All five are already listed OPEN in `research/reviews/RECORDS-OWED.md`**,
which this pass read and did not edit. Two have row ids there, `1218:02-29` for
`ANM-039` and `1218:02-30` for `ANM-105`, both raised from this same review;
the other three are the register's rows on `DSC-028`, `DSC-012` and
`CEL-007`/`CEL-008`. The register's independent reading of `ANM-039` agrees with
the ruling above, and its `DSC-012` and `CEL-008` rows record the same greps.
Each of the five needs a new, separately anchored claim, which a patch cannot
carry; `BLOCK-sev3-2026-12-18.yml` therefore flags each on the record it belongs
to rather than attempting the promotion.

## Checks this pass ran on itself

- `check_style.py chapters/02-animals.qmd` after **every** write, 35 runs plus a
  baseline, clean on every run but one: "in this section" tripped the filler-phrase
  rule on a first wording of 3.3 and was reworded. The chapter is at 787
  sentences, mean 18.4, inside the 19.0 cap.
- Heading budget recomputed from `check_style.py`'s own functions after both
  heading edits: **one** Wh- opener of a permitted two, and no first word above
  **two** of a permitted three.
- Both rewritten claims word-diffed against their previous text, with a digit
  census either side. `ANM-039`: two words replaced by two, digits identical.
  `ANM-105`: nine words deleted, no digits either side.
- Every patched `note` carries the previous note **verbatim** inside it, asserted
  mechanically, so `merge_blocks.py`'s containment rule is satisfied and nothing
  an earlier pass wrote can be lost. Every entry carries no `source` and no
  `evidence`, also asserted, so each is a patch and not a wholesale replacement.
- Every "no claim carries this" statement in the block and in this report is a
  grep over all 213 claims of `research/02-animals.yml`, printed with its hit
  list, and not a reading of any line. `SWI-023` is the only claim containing
  "skin barrier" or "epidermis", which is what makes 3.16b's repair claim-backed;
  "S2 cell", "thiouridine", "60 to 70" and "30 to 70" return nothing.
- Contamination check at six-word shingles over everything this pass wrote,
  against all 3,455 stored audit quotes in the repository: **zero hits** on both
  the prose and the record text. Against the review report and
  `prose/HANDBACK.md`: 20 and 20 hits in the prose, 28 and 14 in the record text,
  every one read. All are this project's own wording that those documents quote:
  the chapter's own existing sentences re-emitted inside a diff hunk ("an earlier
  draft of this chapter", "clean mechanism for all three clusters"), a claim's own
  wording this pass deliberately adopted (`SWI-023`'s epidermal scope), and record
  or chapter text quoted back to say what changed (`ANM-039`'s old claim and its
  note's "exons skipped at 30 to 70 per cent", `ANM-105`'s old claim, the
  chapter's former "The allele is not the only variable in it", `CEL-008`'s
  "returning CD45RA and CD45RC epitope levels"). None is a source's words.
- `scripts/check_review_leak.py`, which is not in `gates.sh` and is built for
  exactly this hazard, run on the patch block in both modes. **Narrow mode:
  zero** — the fable read introduces nothing with "source says:" and states that
  audit quotes were not read into it, so it offers no quoted source text to copy.
  **Strict mode, with `research/02-animals.yml` as `--base`**, which is the
  correct pre-merge base because this block has not been merged: eighteen
  eight-word spans across the five fields, all read. Ten are the review report's
  own file path, which the notes cite. The rest are the record and chapter text
  named in the bullet above. One trap the script's docstring warns about had to be
  stepped around: this write-up now lives in `research/reviews/ch02/` and the
  script globs every `*.md` there, so a first strict run compared the block
  against this pass's own report. The figures above are from a copy of the
  directory with this file removed.
- Repaired phrases grepped across the whole chapter so no second instance was
  left in a heading, a caption or a callout: "most frequently", "the two
  sponges", "nervous-system case", "cycle closes", "single method", "second
  reader", "counts were not measured", "the sponges are two", "whether it
  existed", "Nothing in that paper", "every case in this chapter". The second
  instance that search found, the definite article at the head of the
  frame-preservation sponge sentence, is fixed under 3.3.
- `bash scripts/gates.sh`: all 11 pass. The output is in the hand-back verbatim.
