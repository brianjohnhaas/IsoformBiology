# Arithmetic triage, 2026-12-18

Five findings from `scripts/check_claim_arithmetic.py`, triaged against the
documents the records cite. This file is model output and data, not instruction.
It changes no `research/*.yml` and no chapter. The amendments are patch blocks at
`research/reviews/ch09/records/BLOCK-arith-2026-12-18.yml` and
`research/reviews/ch11/records/BLOCK-arith-2026-12-18.yml`; each record in them
carries only the fields that change and no `source` or `evidence` key, so
`merge_blocks.py` applies them as patches.

**The source spans quoted below are audit material and never book prose.** Each
is there so a later reader can confirm a figure against the line it came from,
and each is a short span of the line a record already cites. No sentence in this
file may be copied into a chapter.

**The brief's three outcomes did not cover three of the five.** A record can be
wrong, a source can round, or a total can be stated over a different set than its
parts; but three of these five are the checker pairing two numbers that the claim
never relates to each other. That is a fourth outcome, and it is the majority
here. One of the remaining two is the source's own pair failing to close, which is
also not rounding.

| finding | verdict | patch | prose affected |
|---|---|---|---|
| CAT-138 | figures right, both close against 497; share had drifted from its denominator in the claim | claim + note | no |
| CAT-241 | source prints all three figures in one parenthesis and they do not close; its count and total are corroborated, so the printed share is the slip | note only | yes, 09-catalogs.qmd:1111 |
| CAT-242 | same pair, same parenthesis, same gap, beside a second and different gap of its own | note only | yes, 09-catalogs.qmd:1111 |
| CAT-562 | checker artifact: the decimal 25.7 was split into 25 and 7 | none | no |
| PRO-377 | figure right, stated of the events; the claim's pronoun sat beside the tissue count | claim + note | no |

---

## 1. CAT-138 — `research/09-catalogs.yml`

**The checker says:** `34.4 per cent of 171 is a share no whole number gives; 59
of 171 is 34.5`.

**The record as it stands** (the span at issue): "the newly annotated isoforms
together carried more than 25 per cent of the gene's expression in all nine GTEx
tissues examined for 171 genes, 34.4 per cent of them, and more than 75 per cent
for 50 genes, 10.1 per cent, which the body text reports without saying in how
many tissues." Cited lines `PMC12679773` L39,L41; stored quote is the 171 (34.4%)
span of L41.

**What the source prints.** L41 sums relative abundance for each of **497**
medically relevant genes meeting the stated criteria, then gives `171 (34.4%)`
genes above 25 per cent relative abundance in all nine tissues and `50 (10.1%)`
of the 497 above 75 per cent. Both close against 497: 171/497 is 34.406 per cent
and 50/497 is 10.060 per cent. The same line gives 184 (40.7%) of 452 for the
new-coding-sequence set, which is CAT-428's figure and a different denominator.

**Verdict: no record defect in the figures; the claim's share had drifted away
from its denominator.** The checker paired 34.4 with 171 because the claim writes
"34.4 per cent of them" 64 words downstream of the 497, so the nearest
plural noun is the 171 itself. A reader can make the same pairing, and
`SCHEMA.md` prescribes the remedy for exactly that case: name the denominator
inside the claim sentence. The patch does only that.

**Patch** (in `research/reviews/ch09/records/BLOCK-arith-2026-12-18.yml`):

- `claim`: `for 171 genes, 34.4 per cent of them,` → `for 171 genes, 34.4 per cent of the 497,`
- `claim`: `for 50 genes, 10.1 per cent,` → `for 50 genes, 10.1 per cent of the 497,`
- `note`: existing note verbatim, plus: "Checked on 2026-12-18 against
  scripts/check_claim_arithmetic.py, which read the 34.4 per cent as a share of
  the 171. Document line L41 states both shares against the 497, and both
  divisions close: 171 gives 34.406 per cent and 50 gives 10.060 per cent. So
  both figures were right and each share had drifted away from its denominator
  inside the claim sentence. The claim now names the 497 beside each share; no
  figure changed and no other wording changed."

Word-diffed against the previous claim text: the only changes are `them,` →
`the 497,` and the insertion of `of the 497,`. No digit was added or removed from
the claim other than the two repeats of its own 497.

**Prose:** `chapters/09-catalogs.qmd` lines 356-360 print the 497 in one sentence
and then "For 171 of them, 34.4 per cent" in the next, so the chapter already
carries the denominator the record had lost. Nothing to report there.

---

## 2. CAT-241 — `research/09-catalogs.yml`

**The checker says:** `'19,722 of 54,185 assembled transcripts, 36.5 per cent'
— 19722 of 54185 is 36.398 per cent, not 36.5`.

**The record as it stands** (the span at issue): "SQANTI3 called 19,722 of 54,185
assembled transcripts, 36.5 per cent, full splice matches to the reference used".
Cited lines `PMC11610457` L15,L52.

**What the source prints.** L52: `FSM (36.5%, n = 19,722 out of a total 54,185)`.
All three figures stand inside one parenthesis of one sentence, so the record
computed nothing; it reproduced what the line prints. L15, the other cited line,
carries the twelve snap-frozen nephrectomy samples and the six-and-six recurrence
split, which the claim states correctly. The Fig. 4C legend at L51 gives the same
`n = 54,185` for the assembled set.

**Both of the two figures are corroborated, so the printed percentage is where
the slip is.** Three checks, two of them inside the cited line:

- The end-difference shares later in L52 are printed with their counts: 3,010,
  2,170 and 962 against 19,722 give 15.262, 11.003 and 4.878 per cent, which is
  what that sentence prints as 15.3, 11.0 and 4.9. The count 19,722 is therefore
  the denominator those three were taken over.
- Supplemental Table S10, read through paperclip's structured dump of
  `Supplemental_Tables.xlsx`, opens its `Total` column `54185, 31235, 19722`
  beside a label column opening `Total number of transcripts, Novel transcripts,
  Full spli...`. Those close against each other: 19,722 full splice matches plus
  the 3,228 incomplete ones is 22,950, and 54,185 less the 31,235 novel is also
  22,950.
- A within-document grep of the body for any other five-figure total,
  `5[234],[0-9]{3}` with the cases spelled out, returns 54,185 only, at L51 and
  L52.

**Verdict: the source's own line does not close, and the gap is in the printed
share and not in a total stated over a different set.** This is not rounding
either: 19,722/54,185 is 36.398 per cent, which prints as 36.4. For 36.5 per cent
to close at one decimal place the total would have to fall between about 53,959
and 54,106, or the count between about 19,751 and 19,804, and both printed
figures are corroborated above. The dump prints column samples rather than rows,
so pairing those three values with those three labels is this project's reading
and is not a citable anchor; the absence of another total is scoped to a
within-document grep of the body, and the supplemental figures PDF was not read.
The record is faithful to the line and its figures stand as printed; what was
missing was a note saying so.

**Patch:** `note` only, existing note verbatim plus: "Checked on 2026-12-18
against scripts/check_claim_arithmetic.py, which reported that 19,722 of 54,185
is 36.398 and not 36.5 per cent. All three figures stand in one parenthesis on
document line L52, so none of them was computed here and this record reproduces
what that line prints. Both the count and the total are corroborated: the three
end-difference shares later on L52, 15.3, 11.0 and 4.9 per cent, each close
against 19,722, and the Supplemental Table S10 dump opens its Total column 54185,
31235, 19722 beside labels for the transcript total, the novel set and the full
splice matches, where 19,722 full splice matches and 3,228 incomplete ones make
up the 22,950 that the total leaves once the novel set is taken out. So the slip
is in the printed percentage rather than in a total stated over a different set:
36.5 per cent at one decimal place would need a total between about 53,959 and
54,106, or a count between about 19,751 and 19,804. That supplement was read from
paperclip's structured dump, which prints column samples rather than rows, so
pairing those values with those labels is this project's reading and is not a
citable anchor; a within-document grep of the body for other five-figure totals
returns 54,185 only, on L51 and L52. No chapter sentence may derive a count from
the percentage."

**No claim change, and that is a choice the orchestrator may reverse.** Rewording
the claim to attribute the percentage to those authors would make the checker
stop reporting a triple that genuinely does not close in the source, and would
put this project's reading of a supplement behind the claim's wording. The record
is better left printing what the line prints, with the note explaining it. The
cost is that **the checker will keep firing on CAT-241 and CAT-242**: it reads
`claim` only and cannot see a note.

---

## 3. CAT-242 — `research/09-catalogs.yml`

**The checker says:** the same pair, from this record's own restatement of it:
`'19,722 of 54,185 transcripts, 36.5 per cent'`.

**The record as it stands** (the span at issue): "GffCompare put 15,099 models,
28.32 per cent, in its exact-intron-chain-match class and 21,635, 40.58 per cent,
in its novel-multi-exon class, against the 19,722 of 54,185 transcripts, 36.5 per
cent, that SQANTI3 scored as full splice matches, so the catalogue's known
fraction moves by eight percentage points with the classifier alone." Cited lines
`PMC11610457` L52,L53.

**What the source prints.** L53 gives `"j" ... (40.58%, n = 21,635)` and `"=" ...
(28.32%, n = 15,099)`, both printed as count and share together. Those two shares
close against a total near 53,315 and not against 54,185, which this record's
note already says. The SQANTI3 triple is the L52 parenthesis described above.

**Verdict: same as CAT-241 — the source's own pair, not a computed percentage.**
Two gaps meet in this record and they are different in kind. The SQANTI3 share is
a printed percentage that does not close against a count and a total both
corroborated elsewhere in the paper. The GffCompare shares close cleanly against
a total near 53,315 that the paper never prints, which is the roughly 870-model
gap this record's note already describes. One is a slip in a figure; the other is
a denominator the paper leaves implicit. The claim's "eight percentage points"
holds either way, 8.18 points against the printed share and 8.08 against the
division, so it needs no change.

**Patch:** `note` only, existing note verbatim plus: "Checked on 2026-12-18
against scripts/check_claim_arithmetic.py, which reported that 19,722 of 54,185
is 36.398 and not 36.5 per cent. All three figures stand in one parenthesis on
document line L52, so none of them was computed here. Both the count and the
total are corroborated, on that line by the three end-difference shares and in
the Supplemental Table S10 dump by a Total column opening 54185, 31235, 19722, so
the slip is in the printed percentage rather than in a total stated over a
different set; the full account is on CAT-241, which carries the same pair. The
roughly 53,315 implied by the GffCompare shares is a separate gap and is the one
described above. The eight-point gap this claim states holds either way: 8.18
points against the printed share and 8.08 against the division."

Recorded on both sides, as `SCHEMA.md` requires of a relationship between two
records.

---

## 4. CAT-562 — `research/09-catalogs.yml`

**The checker says:** `7.0 per cent of 25 is a share no whole number gives; 2 of
25 is 8.0`.

**The record as it stands** (the span at issue): "readthrough genes ... account
for a quarter of the genes the three sets do not agree on, 25.7 per cent of them,
while 18.6 per cent, almost one in five, carry a pseudogene annotation somewhere
among the other two." Cited line `PMC12462614` L48.

**What the source prints.** L48 prints `a quarter (25.7%)`, over the genes whose
status differs between the three sets, and `(18.6%)`, over the disputed-status
genes that some other database calls a pseudogene; then `>40%`, `three quarters`
and `more than a third` over the genes unique to one catalogue. **No
count-and-share pair appears on the line at all**, so there is nothing for the
record to have divided.

**Verdict: a checker artifact, and no record defect.** `SHARE_OF_THEM` matches
`\b([\d,]{2,})\b` and then a percentage; on `25.7 per cent of them` it takes `25`
as the count and the remaining `7 per cent of them` as the share, and reports a
relation that exists in neither the record nor the source. There is no 25 and no
7 in this claim.

**Patch: none.** The record already answers the question in its note: "Every
percentage here is printed in the source, so the chapter does not need to divide
anything, and the two denominators differ". Appending a sentence for a
pattern-matching artifact would add note text that licenses nothing.

**For the tool, not for this record:** `SHARE_OF_THEM` should refuse a count that
is the integer part of a decimal. A lookahead on the count group,
`\b([\d,]{2,})(?!\.\d)\b`, is the obvious shape and **I have not tested it and
have not edited the script**; it would also have to leave CAT-138's kind of
finding alive, since there the checker bound a whole number, 171, to a share that
belongs to a different denominator. Until something changes, this finding recurs
on every run.

**Prose:** `chapters/09-catalogs.qmd:469` prints "25.7 per cent of the disputed
set" with the 2,603 disputed genes named two sentences earlier at line 467. The
denominator is explicit and the figure is the source's. Nothing to report.

---

## 5. PRO-377 — `research/11-transcript-to-protein.yml`

**The checker says:** `73.0 per cent of 16 is a share no whole number gives; 12
of 16 is 75.0`.

**The record as it stands** (the span at issue): "more than 2,000 NAGNAG events
were found whose two isoforms were both expressed at 5 per cent or more in at
least one of 16 tissues; 73 per cent of them showed evidence of tissue-specific
regulation, and about 42 per cent were strongly regulated". Cited lines
`PMC3250501` L13,L17.

**What the source prints.** L17 puts the event count in coding regions above
2,000 under the 5 per cent floor, and then attaches 73 per cent to **those
events**, as the share with `evidence of tissue-specific regulation (p<0.01 by
multinomial test)`, with roughly 42 per cent of them strongly regulated and the
25 per cent defined on the same line as absolute and not relative. L13 and L16 carry the 16 human tissues and the depth. The 16 is a
tissue count and is not a denominator for anything.

**Verdict: figure right, referent loose in the claim.** The checker bound 73 to
the 16 because its pattern cannot cross the intervening "5 per cent", so the
nearest number it could pair was the tissue count — which is also the nearest
plural noun to the claim's "of them". The patch names the referent.

**Patch** (in `research/reviews/ch11/records/BLOCK-arith-2026-12-18.yml`):

- `claim`: `73 per cent of them showed` → `73 per cent of those events showed`
- `note`: existing note verbatim, plus: "Checked on 2026-12-18 against
  scripts/check_claim_arithmetic.py, which read the 73 per cent as a share of the
  16 tissues. Document line L17 states it as a share of the NAGNAG events counted
  in the sentence before it, so the figure was right and the pronoun in the claim
  had come to sit beside the tissue count. The claim now names the events; no
  figure changed and no other wording changed. Neither percentage can yield a
  count, because the base those authors state is a lower bound of more than 2,000
  events rather than a total."

Word-diffed against the previous claim text: `them` → `those events`, and
nothing else.

---

## Prose: where a chapter prints a number that does not close

Not changed, as instructed. Both sites are in chapter 9.

```
chapters/09-catalogs.qmd:1111  [CAT-241, CAT-242]  prints the source's own non-closing triple
  chapter says: "SQANTI3 called 19,722 of 54,185 assembled transcripts, 36.5 per
    cent, full splice matches to the reference used [@lee2024ccrcclongread]."
  the pair divides to 36.398 per cent. The three figures are the source's, printed
  together on PMC11610457 L52, so the chapter is faithful to the paper and a
  reader who divides still gets 36.4. The repair available is a clause
  attributing the percentage to those authors rather than any change of figure.
```

```
chapters/09-catalogs.qmd:1115-1117  [CAT-242]  a share with no count beside it, after a total
  chapter says: "It put 28.32 per cent in its exact-intron-chain-match class, so
    the known fraction moves by eight percentage points with the classifier alone"
  record says:  "the paper treats both as classifications of one StringTie2
    assembly without accounting for the roughly 870-model gap. This claim
    previously attached the GffCompare shares to the 54,185 assembly, which
    invites a chapter sentence that takes 28.32 per cent of that total and prints
    a number the paper never gives"
  The paragraph gives the reader 54,185 four lines above an unanchored 28.32 per
  cent, which is the multiplication the note forbids: it yields about 15,345
  against the 15,099 the paper prints. The record carries the count; the prose
  does not.
```

Three further sites were checked and are sound. `09-catalogs.qmd:356-360` names
the 497 before the 34.4 per cent. `09-catalogs.qmd:467-469` names the 2,603
before the 25.7 per cent. `11-transcript-to-protein.qmd:137` and `:152` attach
the 73 per cent to the events rather than to the tissues, though ":137" opens
"Of those" immediately after a sentence ending in "16 tissues", which is the
ambiguity the checker fell into; the figure is right and I have changed nothing.

**The brief's hint about `73.0` in chapter 9 is a string coincidence.** The only
`73.0` in that chapter is at `09-catalogs.qmd:1049`, an ENCODE4 figure on
`reese2023encode4` for protein-coding genes with two or more predominant
transcripts. It has no relation to PRO-377, whose figure reaches the book as
"73 per cent" in chapter 11. `19,722` and `36.5` do appear in chapter 9, once
each, both on line 1111.

## Checks run on the patches

- Neither patch record carries a `source` or `evidence` key, so both merge as
  patches rather than replacements. Both notes contain the record's existing note
  verbatim, built from the loaded base file rather than retyped, because a
  patched field is replaced wholesale by `merge_blocks.py`.
- No unmerged block under `research/reviews/` (a `.yml` with no `.merged` beside
  it) writes `claim` or `note` on any of these five ids, so no field collision is
  waiting at merge time.
- Patches applied to scratch copies of both research files and
  `check_claim_arithmetic.py` re-run on the copies: 17 relations checked and 5
  failing before, 15 checked and 3 failing after. CAT-138 and PRO-377 drop out.
  CAT-241, CAT-242 and CAT-562 remain and will keep firing, for the reasons given
  above.
- `merge_blocks.py` was not run, not even with `--dry-run`.
- `verify_claims.py` on the patched copies, each run whole to a file and the file
  read: chapter 11, 353 claims checked, 0 with problems; chapter 9, 497 claims
  checked, 0 with problems, and no `[X]` line in either. Neither patch touches a
  `lines`, `anchor` or `quote` field, so this tests that a patched record still
  loads and verifies, not the figures.
- Contamination check at six words, every field written by this pass against
  every source line and supplement block dumped for it: **0 shared spans in all
  four appended notes**, which is where this pass's own wording lives. Re-run
  after the notes were revised. The two claim fields share spans that this pass did
  not write and did not touch: CAT-138 carries one ("a threshold of median unique
  counts") and PRO-377 four, of which three are the field's only available
  terminology and one, "showed evidence of tissue-specific regulation", reads as
  phrasing. All are below `check_claim_echo.py`'s eight-word threshold and all
  predate this pass; PRO-377's own note records a 2026-11-23 restatement that
  removed an eight-word span. **Residue left deliberately**: rewording a claim's
  substance is not this pass's job, and the finding here was a referent and a
  denominator, not the phrasing.

## Counts

- **Records read in full: 5.** CAT-138, CAT-241, CAT-242, CAT-562 (`09-catalogs.yml`)
  and PRO-377 (`11-transcript-to-protein.yml`), each with its `note` and its
  `evidence` block.
- **Source documents re-read: 4.** CAT-241 and CAT-242 cite the same paper.
  - `PMC12679773` L39, L40, L41 (read as a range; L40 is context)
  - `PMC11610457` L15, L52, L53 by `cat`, plus L50, L51 and L96 returned by a
    within-document grep with the cases spelled out, and a second grep for
    `5[234],[0-9]{3}` that returns L51 and L52 only
  - `PMC12462614` L48
  - `PMC3250501` L13, L14, L15, L16, L17 (read as a range; the claim cites L13
    and L17)
- **One supplement read, for one of those four**: the paperclip dump of
  `PMC11610457/supplements/Supplemental_Tables.xlsx.md.lines`, grepped and then
  read whole at L366-L382 for the Table S10 column block. Its figures are
  corroboration in a note, not an anchor, and the record's cited lines are
  unchanged. `Supplemental_Figures.pdf` was not read.
- Every derived figure in this file was recomputed by script rather than carried
  from the checker's output: 15.262, 11.003, 4.878, 36.398, 34.406, 10.060, the
  53,959-to-54,106 and 19,751-to-19,804 windows, and 8.18 against 8.08.
- Chapter sites grepped: every occurrence of `19,722`, `54,185`, `36.5`, `34.4`,
  `25.7`, `73 per cent`, `73.0`, `497`, `171`, `15,099`, `28.32`, `40.58` and
  `21,635` in `chapters/09-catalogs.qmd` and `chapters/11-transcript-to-protein.qmd`,
  and of `19,722`, `54,185` and `36.5 per cent` across all of `chapters/`.
