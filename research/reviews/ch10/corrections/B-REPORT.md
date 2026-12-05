# Corrections to VAR-101..159: what needs a decision

Block B of chapter 10, applied from `research/reviews/ch10/B.md`. The amendments
are in `research/reviews/ch10/corrections/B.yml`: 25 note-only patches, 15 whole
records, one new record, covering all 40 flagged rows.
`research/10-variants-qtl.yml` was not edited and `git status` shows it clean.

| check | result |
|---|---|
| `verify_claims.py` on B.yml | 16 claims checked, 0 problems, 25 patches skipped |
| `verify_claims.py` on the merged copy | 356 claims checked, 0 problems |
| `check_claim_echo.py` on B.yml / merged | 0 at 8 words, both |
| `check_claim_digits.py` | 2 findings, both pre-existing (§7) |
| `check_stale_notes.py` on B.yml / merged | 0 new; the merged copy's 3 are out of block and pre-existing |
| `merge_blocks.py --dry-run` | 1 added, 40 replaced, 0 problems, **no number lost from any claim** |

---

## 1. The one new id

`VAR-160` is the only free id inside this block's range. It carries the published
version's colocalisation count, promoted out of VAR-143's note where it was
uncitable.

**No collision.** The sibling corrections files in this directory (`A.yml`,
`CD.yml`, `EF.yml`, `G.yml`) were read: none carries VAR-160 and none carries any
id in 101-159.

## 2. Five records across two works now carry `RESOLVE_FROM_DOI` for `journal`

VAR-118, VAR-149, VAR-150 and VAR-151 (`bio_f23419926c04`) and VAR-134
(`37076845`) now cite the published DOI. The DOI and the year come from the
published record's `meta.json` in the corpus. **The journal name does not.** An
abstract-only PubMed record carries no `journal` and no `authors` field — the key
lists of 18886770, 32525871 and 12646363 were read and neither key is there —
and `paperclip sql` does not reach those records, so "Science" and "Cell" could
only have come from memory or from reading the DOI prefix. Per SCHEMA those
fields are left as `RESOLVE_FROM_DOI`.

`resolve_metadata.py` was **not** run; filling bibliographic metadata centrally
is the orchestrator's step. Two things about it were checked in the source:

- `metadata_source: crossref` **does not cause a skip**. The fill is driven by
  the placeholder regex over `authors` and `journal`, so these five will fill.
- `--write` also **overwrites `source.authors`** for every record with a DOI. On
  these five that replaces the preprint byline with the published version's list.
  That costs nothing here: every dependence finding on this work is anchored to a
  byline *line* (`bio_f23419926c04` L2, `PMC5559603` L3, `PMC7836161` L3), not to
  the `authors` field. VAR-116's finding is the exception and is marked as resting
  on metadata rather than on a line.
- `build_bib.py` has no placeholder handling, so if the resolver is not run before
  it, `RESOLVE_FROM_DOI` reaches `references.bib`.

## 3. One bibkey now disagrees with its record's year

- `kimhellmuth2020celltype` (VAR-118/149/150/151) — now *consistent*: the year
  moved to 2020. That three-way disagreement was the defect.
- `trans2018omnigenicinheritance` (VAR-134) — now *inconsistent*: the year moved
  to 2019 and the bibkey still says 2018. **Not renamed**, because a rename
  touches `references.bib` and anything citing it. Only VAR-134 uses it and the
  bibkey is title-derived, so a rename is cheap if wanted.

`source.title` was left alone on both works. Each is the title of the document
actually read and is anchored in that document's own `meta.json`; each differs
from the published title only in case or in an en dash.

## 4. `references.bib` still carries the preprint DOIs

`references.bib:4887` has `@misc{kimhellmuth2020celltype}` with
`doi = {10.1101/806117}`, and `:9177` has `10.1101/425108`. Generated output;
both follow once the block is merged and `build_bib.py` re-run. Not edited.

## 5. An existing `leads:` entry on this work is now known to be wrong

Around L12215 of `research/10-variants-qtl.yml` a lead says the published version
of `bio_f23419926c04` was searched for by `lookup title`, by a grep of the
abstract-only corpus and by `sql ... ILIKE`, "all of which returned only the two
bioRxiv records", and a second lead says 37076845's published version "was not
located". **Both negatives are wrong**: `search -s abstracts` on each exact
title, run here, returns the published record as its first hit. That lead sits
outside the `claims:` list and was not edited; it should be amended or deleted or
a later pass will inherit the same false negative. The same lead names a
**second bioRxiv record of this work at `bio_97be931e6c15`**, which was not read.

## 6. Version drift still unchecked on two preprints

Both already carry journal DOIs, so no note asserts an absence — but VAR-143
shows a journal DOI is no protection against a claim carrying the preprint's
counts.

- `bio_1d53487c6cf7` (VAR-108..111). Not checked. Each of the four notes now
  says so.
- `bio_77ddc50f6e7d` (VAR-125..130). Not checked, and `source.title` is the
  **preprint title** against a 2023 Nature Genetics DOI. The published title was
  read here, in Chen et al.'s reference list at `PMC13754615` L150: "Systematic
  differences in discovery of genetic effects on gene expression and complex
  traits", Nat. Genet. 55, 1866-1875 (2023), doi 10.1038/s41588-023-01529-1,
  matching the DOI already recorded. `source.title` was not changed.

## 7. `check_claim_digits` reports "8" on VAR-118 and VAR-158

Both are `v8` in "GTEx v8" read as the number 8. **Both pre-exist**: the same two
findings come back from the unmodified base file. No action.

## 8. Rows marked `ok` that still carry a defect, not fixed here

Outside the 40 flagged rows, left alone so the pass stays auditable. Each is a
note-level defect of the "claims about the evidence" kind.

- **VAR-152** — its note says the direction of its constraint result "agrees with
  VAR-125 and VAR-156". VAR-125 contrasts eQTL genes against matched control
  variants; VAR-152 and VAR-156 contrast cell-type level against tissue level.
  Compatible, not the same measurement, and the note reads as if it were.
- **VAR-124** — anchored on a row of Table 3 whose caption is at L64. Its note
  does not say the anchor is a table, where VAR-123's now does, and the substance
  is also in the body at L63. One patch adding L63 would settle it.
- **VAR-120** and **VAR-141** — each has a note supported away from its anchor
  (L104 and L64 respectively, per `B.md`). Not opened here.

## 9. Out of block, for whoever owns those blocks

- **VAR-001, VAR-002 and VAR-012 have no `note:` field at all** — printed and
  confirmed. VAR-001 and VAR-002 share `PMC9842386` L41 with VAR-101 and VAR-102;
  VAR-012 shares `PMC7851174` L27 with VAR-178. SCHEMA requires the declaration
  on both sides. VAR-101's note now names all three of the others; VAR-102's
  already did.
- **Four records on one line.** The amended rule says "**two** records may share
  an anchor". `PMC9842386` L41 now carries four, each with a non-overlapping span
  and a distinct finding on a long results paragraph: within the rule's spirit,
  past its wording. **A ruling would settle it**, and the same question arises at
  `PMC9470536` L9/L26 and `PMC6349408` L19/L25 elsewhere in this file.
- `merge_blocks.py` also reports `PMC9842386` L67 shared by VAR-015 and VAR-124,
  and `PMC6459842` L5 by VAR-140 and VAR-216. Not checked for declaration.
- The out-of-block items `B.md` reports as **not holding** in `notes-ch10.md` —
  the VAR-125 "26 against 12 per cent" collapse that drops both control arms, the
  VAR-129 "43 against 22 per cent" collapse, VAR-139's dropped denominator,
  VAR-109's dropped scope, the VAR-177 58/34 reading as a partition, and the
  three loose id pairings — are statements about `notes-ch10.md` and the chapter,
  not about records in this block. Not amended here. The claims themselves are
  right in every case, which is why no record needed changing for them.

## 10. Where `B.md` is itself wrong

- **VAR-101's declaration was not complete.** `B.md` says "VAR-101 and VAR-102
  both name the others". VAR-101's note named VAR-001 and VAR-002 only, not
  VAR-102. Fixed while patching it.
- **The PhenomeXcan sub-chain does not hold as described.** `B.md` says Hukku's
  reference [6] at L115 has an author list that "includes Pividori, Wen and Im".
  L115, read whole, is `[6] Pividori, M. et al. Phenomexcan: ... BioRxiv 833210
  (2019).` — an *et al.* reference naming one author. Wen and Im are not on that
  line. That strand is dropped from the D1 notes; the two chains that do close
  (L138 and L147) are anchored in VAR-158's claim.
- **A sixth and seventh "no journal version" note exist**, on VAR-147 and
  VAR-148, which `B.md` does not count. Checked: a search of the abstracts index
  for that title returns only the medRxiv record, posted 2026, so **those two
  notes are right**, and each now says the check was re-run.
- **`notes-ch10.md` does not group what `B.md` says it groups.** `B.md` has that
  file using VAR-139 "against the context records, VAR-143/144 among them", and
  has VAR-142 grouped with VAR-145 and VAR-146 in its context-dependence section.
  The file was read: its context-dependence section names VAR-135, VAR-136,
  VAR-138, VAR-140, VAR-141, VAR-145, VAR-146, VAR-147, VAR-148 and VAR-139, and
  it names VAR-142, VAR-143 and VAR-144 nowhere at all. The D5 and D6 notes now
  say the pairing is this project's rather than the notes'.

Everything else in `B.md` that this pass tested held: all 59 claims' arithmetic,
the whole author-overlap matrix (recomputed independently from the records' own
`authors:` fields, reproducing `B.md`'s exactly), the three unconnected islands,
and every claim-level defect it reported.

## 11. Method disclosure, and my own errors

**A forbidden truncation.** I piped one corpus read through `cut -c1-400` while
comparing the preprint and published abstracts of the omnigenic paper. I caught
it at once, re-read both lines whole, and the conclusion drawn from the truncated
read proved **right for the wrong reason**: the published abstract does reword
the quoted span, which I then confirmed by testing the stored quote for
containment against both whole lines. No finding in this pass rests on a
truncated read.

**Reviewer and source phrasing in my first draft.** The six-word shingle check,
against every corpus line opened for this pass, every stored quote in the
research file and `B.md`, found the reviewer's phrasing in roughly two dozen of
my notes and the source's in four more. All of it was restated. The only residue
is the author-name list `Hukku, A.; Luca, F.; Pique-Regi, R.; Wen X.` in
VAR-116's note, which is the finding itself.

**Three mis-oriented note fragments.** D5, D2 and D6 were written from one side
of their pair and then applied to both, so on several records they named the
wrong document as "this" one. All three now read correctly from each side, D5 via
a second, Jerber-side version.

**Five lost spaces** at string joins (`line.The`, `judgement.This`), found by
scanning every field for a full stop followed by a capital.

**Six claim or note sentences stating facts from lines I had not opened**, found
by extracting every doc-and-line label from my changed fields and diffing it
against the files of saved reads. All six are now opened, read whole and saved:
`bio_1d53487c6cf7` L66 (the "above 50 expected sites" definition — holds),
`PMC5559603` L24/L27/L33/L34 (the two time points, body text at L27, and the 3-18,
13-51 and 32-64 per cent ranges — all hold), `PMC8432599` L236 and L3 (reference 5
is Westra et al. 2013 and Westra stands third on the byline — holds),
`bio_f23419926c04` L129 (the prior-sensitivity sentence and the 49 tissues and 87
traits — holds), `med_681f0a9e6da7` L2 (the body does begin at the introduction —
holds), and `PMC9842386`, where the ranking grep VAR-123's note relies on was
actually run, over six phrases each spelled in both cases, and returns nothing.

**Three claims that drifted while being reworded** out of reviewer phrasing, all
caught by re-reading them against the saved lines rather than by any gate:
VAR-151 had strengthened the authors' "essential for characterizing" into
"nothing can be said unless"; VAR-116 had added a locus-against-variant contrast
the abstract does not draw, on a record whose own note forbids going beyond the
abstract; and VAR-138 had a posterior ratio with no direction and an absence
statement that could be read backwards. VAR-116's `topic` still asserted the
unhedged disagreement and now matches the hedged claim.

**One identity asserted on initials.** VAR-158's claim named the deferred-to
paper's authors as though the reference list spelled them out. L138 and L147
print surnames with initials; only L3 spells names out. The claim now says what
the reference list prints, and the note names `bio_1d53487c6cf7` L2 as the line
that spells the three names out, with the identification marked as this
project's.
