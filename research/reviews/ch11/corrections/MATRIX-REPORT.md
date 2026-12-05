# Cross-block matrix corrections: decisions

Block file: `research/reviews/ch11/corrections/MATRIX.yml`. 48 entries — 11 whole
records (2 rewrites, 9 new) and 37 note-only patches.
This pass never edited `research/11-transcript-to-protein.yml`; the orchestrator
merged the block, as the next section records.

## Status: merged, with a follow-up block outstanding

**All six blocks were merged at 12:18:34, not by this pass, while this pass was still
checking its own output.** `research/11-transcript-to-protein.yml` now holds 325 claims,
PRO-387 to PRO-395 among them, and PRO-385 and PRO-218 carry their rewritten claims. I
did not see whoever ran it or its output; the 9-added, 253-replaced, 0-problem figures
quoted below are from this pass's own dry-run of the same six blocks, which the merged
file then matched field for field.

Two consequences, both handled.

**`MATRIX.yml` has been restored to exactly the state that was merged.** Three seconds
after the merge this pass rebuilt the block, and `build.py` composes each patch on top of
the base file's note — which by then already contained this pass's appended text. Eight
records on which no sibling block writes a note were therefore double-appended. That
file was never merged, and the block on disk is now rebuilt from the merged base: a
forced dry-run re-merge reports `fields=none` on all 48 entries, so it is a faithful,
idempotent record of what was applied. **Do not merge it again** — the `.merged` marker
beside it already refuses that, and `--force` would be a no-op in any case.

**Corrections found after the merge are delivered as
`research/reviews/ch11/corrections/MATRIX-FOLLOWUP.yml`**: thirteen note-only edits over
ten records, each a targeted replacement against the note as it now stands, with the
builder failing if any rule matches nothing. It carries four factual errors a review pass
caught in the merged notes and one piece of boilerplate that contradicted itself.

- **`PMC13010147`'s byline has 48 names, not 46** (PRO-178, PRO-185, PRO-353). Counted on
  its L3. The 46 was borrowed from the 46-name Crossref list of `119260823` that MATRIX.md
  quotes a few lines away.
- **Hegyi is ninth in the `PMC3045584` L138 entry, not tenth** (PRO-388); Giorgetti is
  tenth. The claim's "ten names" is right; the note's ordinal was not.
- **A source block in this project carries no volume and no pages**, so three notes
  claiming a reference entry "matches the source block on title, journal, year, volume,
  pages and DOI" were claiming two comparisons that cannot be made (PRO-387, PRO-388,
  PRO-393). Each now states only the fields both sides carry, and PRO-393 adds that its
  entry prints no DOI either.
- **The boilerplate "this pass did not re-open them" sat on five records whose own
  document's byline this pass did open** (PRO-109, PRO-178, PRO-185, PRO-186, PRO-193),
  so PRO-186 and PRO-193 contradicted themselves. Each now says which byline was opened.
- **PRO-385's closing passage** warned the orchestrator not to let a sibling note be
  reapplied — advice the merge tool now enforces itself, and which this block had already
  satisfied by carrying that note whole. It claimed only the tier line survives, which is
  no longer true.

Dry-run: 0 added, 10 replaced, 0 problems; all three gates clean. **It was built against
base md5 `3d400b4a33ec36979a27045499964658`, and it replaces notes wholesale, so if the
base moves it must be rebuilt (`<scratch>/matrix-pass/followup.py`) rather than merged.**

## What the merge guard caught, and why merge order mattered

Thirty records in this block are ones a sibling block also writes — 29 of them patches
and one, PRO-385, a whole-record rewrite — and a patch replaces the whole `note:`. Every one of those 37 notes was therefore built as
*the note as it will stand after the sibling blocks* plus this pass's appended text, so
that the later value subsumes the earlier one, which is what made merging this block last
safe.

`merge_blocks.py` acquired a guard for exactly this while the pass was running, and **it
refused this block once, correctly**, on PRO-385: FG.yml writes that record's note, this
block replaces the whole record, and a whole record is not a licence to drop another
block's work — FG.yml holds the only tier PRO-385 has ever had. The fix was to carry
FG.yml's note whole and follow it with a paragraph naming the three sentences the rewrite
supersedes: the one explaining what "independent" means in a claim that no longer uses
the word; the instruction not to read the note as blessing the PRO-158 shared anchor, now
that the overlap is resolved rather than declared; and the statement that the Tress and
Valencia overlap "has no corpus anchor", which is no longer true now that PRO-387 and
PRO-388 anchor it. Both whole-record rewrites subsume any sibling note on the same record.

**The siblings moved throughout.** DE.yml and FG.yml were each rewritten twice during
the pass and FG.yml appeared only after the first build; a prefix check caught the drift
every time and the block was rebuilt against the current text. The block is reproducible
from `<scratch>/matrix-pass/build.py` plus `deslop.py` (63 text rules, failing if any
rule matches nothing), with `<scratch>` =
`/tmp/claude-4108/-home-unix-bhaas-projects-GITHUB-MDL-IsoformBiology/4f6be56d-8db6-4eb1-8900-d1eca34f3bc6/scratchpad`.
Those scripts now compose against a merged base, so a rebuild would need the pre-merge
base; the merged file is the authority from here.

## Job 1: the two illegitimate overlaps

Verified by byte offset in the line, not taken from the report.

| pair | document, line | offsets before | overlap | after |
|---|---|---|---|---|
| PRO-158 / PRO-385 | `119260823` L1 (1,075 bytes) | both 798–924 | 126 bytes, byte-identical | 798–924 / 930–1,074, **0** |
| PRO-218 / PRO-352 | `67740653` L1 (1,289 bytes) | 623–702 / 623–774 | 79 bytes, strict prefix | 941–1,039 / 623–774, **0** |

Both fail both halves of SCHEMA's test — overlapping spans *and* the same finding — so
neither could take a cross-declaration. Neither record was deleted: `merge_blocks.py`
has no delete, and in both cases the line holds a further finding the duplicate records
were already carrying in a `note:` and nobody had anchored.

**PRO-158 kept, PRO-385 rewritten.** PRO-158 is the better record: its note states the
scope, the absence of denominators and the abstract-only limit, and its claim restates
rather than lightly rewords, where PRO-385's tracked the source's wording closely. The
chapter's use settles it: `research/reviews/notes-ch11.md` L139 already cites PRO-158 as
"the 2007 sceptical conclusion", while L68 uses PRO-385 as a second voice against
PRO-352 — and that second section is the stale one this pass closes. PRO-385 now carries
the authors' own concluding prediction, that splicing is unlikely to extend the
conventional functional repertoire much, on a disjoint span later in the same line. Its
confidence went from `high` to `medium`, which is what an abstract-only line with no
counts supports and what PRO-158 already carried. "Independent" and "opposite pole" are
gone from it, because the three sceptical sources are one group.

**PRO-352 kept, PRO-218 rewritten.** PRO-352's quote runs far enough to carry the
source's own denominator, which PRO-218's stopped just short of. PRO-218 now carries the
paper's agreement with CCDS and APPRIS — already the second half of its own claim
sentence, and not covered by its quote — on a disjoint span. That is where finding 2
bites, so the rewritten claim attributes the word "orthogonal" to those authors instead
of adopting it.

**The consequence is handled.** The chapter was set up to cite one abstract twice as
corroboration. PRO-158 is now the single citation for the 2007 sceptical conclusion, and
PRO-385 is explicitly an attributed interpretation; the notes-ch11.md section that used
PRO-385 as a separate voice is superseded and flagged for retirement.

**PRO-385 and FG.yml.** FG.yml's block reached the same two conclusions about this
record independently — the byte-identical overlap with PRO-158, and that calling it the
opposite pole from PRO-352 claims more distance than the evidence allows — which is the
useful kind of agreement. Its note is carried whole inside the rewritten record, with
the parts the rewrite supersedes named rather than deleted, as described at the top of
this report.

## Job 2: 36 undeclared real overlaps

The count was re-derived from MATRIX.md's own table rather than taken on trust: 65 rows,
12 declined, 53 real; 33 marked silent, plus `119260823`/`67740653` marked silent on
authorship, plus the 2 cross-referenced pairs = **36**. That matches the brief and the
matrix's own tally, with 55651774/67740653 counted separately as the logged open
question.

**Six pairs carry consequence.** Each got a byline- or document-anchored claim, with the
inference in a note marked as this project's reading. Findings 2 and 4 are not author
pairs at all — a standard and a dataset belonging to the judged group — and are recorded
the same way.

| new id | fact, and the lines it is anchored to | finding |
|---|---|---|
| PRO-387 | `PMC5836368` L69 + L73: one reference list prints both sceptical author lists; Valencia and Tress in each | 1 |
| PRO-388 | `PMC3045584` L138: the 2007 paper's authors, Tress at the head, the entry stopping before Valencia | 1 |
| PRO-389 | `PMC12047184` L177: the APPRIS author list, with Ezkurdia, Valencia and Tress in it | 2 |
| PRO-390 | `PMC11014633` L3 + L145: Sheynkman and Hao on the 2025 byline and in its entry for the 2016 paper | 3 |
| PRO-391 | `PMC11155197` L3 + L18 + L108: the benchmark's libraries came from its authors' own earlier study | 4 |
| PRO-392 | `PMC11155197` L22: the oldest compared tool is the authors' own, by their statement | 4 |
| PRO-393 | `bio_68a8e7ff6c37` L33 + L62 + L98: who supplied and analysed the validating proteome | 5 |
| PRO-394 | `PMC13010147` L95 + L179: the catalogue added two later datasets, one of them PRO-184's | 6 |
| PRO-395 | `PMC13010147` L92: the Primary-set metric had already been used in that project | 6 |

**Every claim states only what its cited lines print; every inference sits in the note
under "This project's reading, which no document states".** That split was wrong in the
first draft — the claims asserted identity ("the work of the same people"), role ("led
by the same author") and verdict ("was not a check by an outside party") — and was
corrected. Two records gained a cited line in the process: PRO-391 now cites L3, because
its claim names a byline position, and PRO-393 now cites L33, because that is the line
tying the validation to its reference. PRO-393 therefore shares L33 with PRO-170, with
disjoint spans and different findings, declared on both sides.

Pointers were placed on the records the matrix names as exposed, not only on the first
record of each document: PRO-102, PRO-111 and PRO-113 as well as PRO-103 and PRO-109;
PRO-179 and PRO-180 as well as PRO-178; PRO-170 and PRO-357; PRO-184, PRO-185, PRO-189.

**Thirty pairs were judged to carry no consequence** and got a declaration graded by
what the evidence actually is — both bylines read, a reference entry, or a
surname-plus-initial match against a byline, which is marked as exactly that and
nothing stronger. Each names the other document explicitly, and each attributes the
byline reads to MATRIX.md rather than to this pass, which opened five bylines of its own
and none of the rest; the follow-up block corrects five notes where that attribution was
written too broadly.

Coverage over the 36, counted from the final file rather than asserted:

| | pairs |
|---|---|
| ranked: new claim plus a note on both sides | 6 |
| declared on both sides by this block | 25 |
| declared on one side by this block, the other side held by a sibling or gone | 4 |
| no side in this block, because a sibling declares both | 1 |

The four one-sided ones: `61477312`/`PMC4764583` and
`bio_68c4bad06c08`/`bio_dd6f4fc16e2a`, where one side's document is about to be cited by
no record at all (see below), so there is no other side to declare on; and
`PMC12207440`/`PMC5995920` and `PMC4697748`/`PMC8137139`, where A.yml's PRO-044 and
DE.yml's PRO-274 already hold the other side. The one with no side here is
`PMC11162997`/`PMC12207440`, which A.yml declares from both.

Four declarations were dropped during the pass because a sibling had already made them,
with better evidence in three cases: PRO-040 and PRO-044 (A.yml declares the Chung pair
from both bylines, quoting each, and raises the Bin Tian question), PRO-274 (DE.yml
declares the Mayr laboratory via `PMC8137139` L214), and PRO-177 (below). The PRO-262
addition was cut back to the one Mayr leg DE.yml does not cover, the abstract-only
`33834255`.

The twelve declined pairs were left untouched, including PRO-383's Shrestha pair: three
of those are different people sharing a surname and nothing here reverses them.

## Job 3: the stale notes

**PRO-219 is the only one of the 316 claim notes that holds this question**, and its "was
not established" sentence is now closed from documents: one reference list carries both
bylines at `PMC5836368` L69 and L73, with four further entries corroborating
(`PMC8563012` L371, `PMC6886501` L97, `PMC10713452` L160, `PMC6114036` L157 — the five
the brief refers to, all opened), and the overlap reaching a third chapter source via
`PMC3045584` L138. The byline facts are PRO-387 and PRO-388; the reading that this makes
the sceptical pole one group restating itself is marked as this project's own.

**The brief is wrong that there are two such claim notes, and the second cannot be
delivered through a claims list.** The other stale texts are:

- **LEAD 64**, "The dominant-isoform paper (PRO-352) and the ENCODE protein complement
  paper (PRO-385) are both abstract-only here…", which MATRIX.md calls "LEAD 63".
- **LEAD 16**, "The three sources behind the interactome argument are not three
  independent groups…", whose unanswerable half PRO-390 now answers. MATRIX.md calls
  this "LEAD 15".
- **`research/reviews/notes-ch11.md` L66-71**, "A possible shared laboratory the chapter
  must not assume away", ending "Do not present them as two independent readings until
  it is checked."

`merge_blocks.py` only *appends* leads, so a claims-only block cannot amend any of them,
and appending a new lead would leave the stale one in place beside it. All three are
answered by PRO-387, PRO-388 and PRO-390 and need an orchestrator edit.

**A second, independent closure.** DE.yml closed PRO-219 from the same two reference
entries, derived separately. This block's patch adds only what that closure lacks — the
single document carrying both lists, the four corroborating entries, the 2007 leg — and
says the two agree.

## Where the matrix or the brief is itself wrong

1. **`PMC8892804` L172 does not carry the names finding 2 rests on.** MATRIX.md lists it
   beside `PMC12047184` L177 and `PMC6961840` L207 as all carrying "Rodriguez JM, Maietta
   P, Ezkurdia I, Pietrelli A, Wesselink J-J, Lopez G, Valencia A, and Tress ML". Read
   whole, that entry stops at "Lopez G": it has Ezkurdia but **not** Valencia or Tress.
   The other two do carry all three, so the finding stands; PRO-389 is anchored at
   `PMC12047184` L177 and records the correction.
2. **A sixth reference entry the matrix did not find, and it is the better one.**
   `PMC5836368` L69 carries the 2017 review's author list, so one document carries both
   sceptical lists (L69 and L73). The matrix routed the review through `PMC10713452` L160
   and `PMC6114036` L157, needing two documents for what one holds. A caution travels
   with it: `PMC5836368` L68 carries a *different* Tress, Abascal and Valencia paper of
   the same year, which is not a chapter document and must not be mistaken for L69.
3. **The matrix numbers leads from zero and the research file from one.** Its LEAD 63, 15
   and 21 are LEAD 64, 16 and 22.
4. **`bio_68c4bad06c08` is about to be cited by no record at all.** C.yml re-identifies
   PRO-169, PRO-171 and PRO-177 as reading a different bioRxiv revision,
   `bio_0a6fb81b6bfc`. The matrix's `bio_68c4bad06c08`/`bio_dd6f4fc16e2a` pair (Calviello,
   Ohler) therefore loses its side in the file, and the byline it was matched on is not
   the byline of the document the chapter cites. That declaration was not written; PRO-186
   and PRO-164 carry the caution, and PRO-186 records that this pass did confirm both
   names on `bio_dd6f4fc16e2a` L2, read whole. **PRO-177's negative declaration that its
   paper shares no authors with `PMC7156646` was also confirmed by the matrix against the
   old doc_id and should be re-checked against the revision now cited.**
5. **`61477312`/`PMC4764583` is no longer a two-doc_id pair.** FG.yml re-anchors PRO-354
   onto `PMC4764583` L10, resolving the same-work duplication at the root instead of by
   declaration and leaving `61477312` uncited. L10 carries no other record, so the anchors
   stay disjoint. The PRO-354 declaration was dropped; PRO-248 records the history and the
   rule that survives it.
6. **A containment claim the matrix invites and the document does not support.** An early
   draft here said PRO-185's Comprehensive set *contains* PRO-184's call set.
   `PMC13010147` L96 says the pooled frames were collapsed for duplicates and dropped
   where they did not map to GENCODE v45 or hit pseudogenes, and DE.yml reports from L98
   that the larger set does not carry all of the earlier one. Reworded to pooling, with
   the survival rate stated as unestablished.
7. **Finding 5's four names are an inference, not a read.** `bio_68a8e7ff6c37` L62 gives
   initials only, "LJ, RJ, HT and MS". The mapping onto Lihua Jiang, Ruiqi Jian, Hua Tang
   and Michael Snyder is this project's reading — a strong one, since no other byline name
   matches any of those initial pairs — and PRO-393 says so rather than asserting it.
8. **A near-miss worth recording as a near-miss: MATRIX.md's statement about identical
   source metadata holds.** A draft of this report accused it of being wrong, because a
   whole-source-dict comparison on the merged file found `P62847` carrying two different
   source blocks across PRO-298, PRO-300 and PRO-301. Printing the differing key shows it
   is `url`, which anchors each record to its own line (`#L1`, `#L5`, `#L7`) and is
   exactly what it should be. The matrix's claim was about `source.authors`, which is
   identical on all three. The accusation was an artefact of comparing more fields than
   the claim covers, and it is withdrawn.
9. **One anchorable fact the matrix found that nothing records.** Finding 8's shared
   download: `PMC12207440` L35 and `PMC12686416` L19 each name SRA project PRJNA523380.
   Both lines were opened here and both confirm it, so PRO-285's note states it as
   verified — but it is a kind-1 missing fact and belongs in a claim. Recommended for
   promotion; outside this brief's six.

## Gates

**Block.** `verify_claims.py`: 11 claims, 0 problems, 37 note-only patches correctly
skipped. `check_claim_echo.py`: 0 of 48. `check_claim_digits.py`: 6 numeric claims, 0
carrying a figure off its cited lines. The echo and digits gates each caught one real
defect on the way: PRO-395's claim shared an 8-word run with its own quote, and PRO-389's
claim named PRO-387, whose "387" the digits gate reads as a figure that is not on the
cited line — a record id belongs in a note, so it moved there.

**`merge_blocks.py --dry-run`**, all six blocks with MATRIX last: 9 added, 253 replaced,
325 claims total, **0 problems**, no duplicate ids. No sibling block created an id above
PRO-386, so PRO-387 to PRO-395 did not collide.

**Merged onto a scratch copy of the base, all six blocks, and re-run:**
`verify_claims.py` **325 claims, 0 problems**; `check_claim_echo.py` **0 of 325**;
`check_claim_digits.py` 202 numeric claims with **10 carrying a figure not on their cited
lines — PRO-143, PRO-154, PRO-159, PRO-171, PRO-185, PRO-190, PRO-210, PRO-348, PRO-368
and PRO-384, none of them this pass's.** They are pre-existing or sibling-introduced and
are reported, not fixed.

**The same three gates were then run against the real merged
`research/11-transcript-to-protein.yml` and returned the same results**: 325 claims and 0
problems, 0 of 325 on echo, and the identical ten digits findings. That is not a
coincidence to be assumed: the gated scratch merge and the real merged file were compared
claim by claim and field by field, and **differ in nothing** — same 325 ids, zero
differing fields — so neither run is standing in for the other.

**The follow-up block**: dry-run 0 added, 10 replaced, 0 problems; `verify_claims.py` 10
patches correctly skipped; `check_claim_echo.py` 0 of 10; `check_claim_digits.py` no
numeric claims.

Every scratch merge ran on copies inside the scratchpad, so no `.merged` marker landed
beside the real blocks before the orchestrator's own merge, and none refused it.
`references.bib` was byte-identical before and after every one (the merge rebuilds it;
each rebuild was a no-op).

Three shared-anchor warnings involve records this pass wrote, and all three were checked
by offset in the real merged file: `PMC13010147` L92 holds PRO-185 at 1,534-1,594 and
PRO-395 at 1,432-1,498; `PMC13010147` L95 holds PRO-394 alone, PRO-185's quote verifying
on L92; and `bio_68a8e7ff6c37` L33 holds PRO-170's quote at 605-681, PRO-393's being on
L62. All three are declared on both sides. The two resolved duplicates verify in the
merged file at 798-924 against 930-1,074 and at 941-1,039 against 623-774 — zero overlap
in both.

## Self-checks the gates cannot do

**Shingled every field this pass wrote, at six words, against the 42 corpus lines it
opened and against MATRIX.md and CROSS-BLOCK.md.** Scoped to the text actually authored —
for a patch, the delta above the carried-forward note — because the first run scored the
inherited sibling text as contamination. The first honest run found 38 runs of 9+ words
in ~9,300 authored words: three reference entries reproduced verbatim from the lines, the
source's own scope phrase (already in the record's own quote), and about thirty passages
of reviewer paraphrase from MATRIX.md. All were reworked. `deslop.py` holds the 62 rules
and fails if any matches nothing.

**Residue after the rework, in 9,637 authored words: 9 runs of 8+ words, 27 at 7, 27 at
6, and every one of the long ones is legitimate** — record ids and bibkeys (PRO-261,
PRO-394, PRO-376), an institution name twice (PRO-014, PRO-366), four author names
(PRO-393), a reference-entry identifier (PRO-136), and PRO-376's own declaration being
affirmed (PRO-376, PRO-254). **Only four runs touch a corpus line at all, and all are
under eight words:** a DOI string in PRO-394 (7); the title "Most Alternative Isoforms
Are Not Functionally Important" in PRO-387, twice, where naming that paper is the point,
because it is the entry that must not be mistaken for PRO-219's (7); and six words of
PRO-218's claim, "curation teams and the principal isoforms", which is unavoidable when
the claim names CCDS and APPRIS (6).

**Word-diffed both rewritten claims** against their previous text. Both are deliberate
whole reframings onto different findings; both source blocks are byte-identical to the
base; neither old nor new claim contains a digit, so no figure could be lost silently.

**Audited every `L\d+` token in the authored text**, not only labels sitting next to a
doc id — the first version of this check used that narrower pattern and passed while
several labels went unexamined. The full sweep flagged 12; all 12 were resolved by hand.
Seven resolve to lines this pass opened once the nearest-doc-id heuristic is corrected.
The other five are not corpus assertions: `PMC12047184` L15 and `PMC4764583` L10 are
values read out of the YAML, `PMC13010147` L98 is attributed to the sibling block that
read it, and the GWIPS-viz footprint provenance and the eight pooled studies are both
now attributed to MATRIX.md in words, as facts this pass did not open. **Five lines were
opened rather than reworded** as a result of the audit: `PMC11155197` L76,
`PMC11014633` L4, `PMC13010147` L100, `bio_dd6f4fc16e2a` L2 and L299. Two more,
`PMC12207440` L35 and `PMC12686416` L19, were opened in an earlier round of the same
check. 42 corpus lines opened in all.

**Counted and re-counted the things the notes assert counts of, after the merge.** Four
factual errors survived every gate and every check above, because none of them can see a
count: a byline said to hold 46 names holds 48, an author said to be tenth in a
reference entry is ninth, three notes claimed a match on `volume` and `pages` fields that
a source block in this project does not have, and a boilerplate disclaimer about not
re-opening bylines sat on five records whose own byline had been opened. All four are in
the follow-up block. The lesson is narrow and repeatable: **every ordinal and every count
in a note has to be counted again from the dumped line, not carried from the document
that quoted it** — the 46 came from a 46-name list sitting a few lines away in MATRIX.md,
and the volume and pages came from the reference entry rather than from the field list
they were being compared against.

**No corpus read was piped through `head`, `cut` or a truncating `sed`.** Every line was
dumped whole to its own file in a per-pass scratch subdirectory and read from there, and
those files are the shingle corpus above. Gate output went to files and was grepped,
never truncated.

## CROSS-BLOCK items this pass did not act on

Named so they are not orphaned: PRO-060 against PRO-283 (one result at two strengths, no
relation declared); the line carrying six records across blocks A and F, twelve of
fifteen pairs undeclared and all legitimate; PRO-104's claim calling a 2017 paper "a
later group that reanalysed" a 2016 one; PRO-005's "annotation-derived analysis" for the
source's own "our GENCODE analysis"; PRO-045's unscoped claim; and the 1994-versus-current
`a`/`b` isoform label swap. The id-block agents own these.
