# Corrections to VAR-101..159: what needs a decision

Block B of chapter 10, applied from `research/reviews/ch10/B.md`. The amendments
are in `research/reviews/ch10/corrections/B.yml`: 25 note-only patches, 15 whole
records, one new record. `research/10-variants-qtl.yml` was not edited.

All five checks run on the block, then the block merged onto a scratch copy of
the research file and the stale-note and echo checks re-run there:

| check | result |
|---|---|
| `verify_claims.py` on B.yml | 16 claims checked, 0 problems, 25 patches skipped |
| `verify_claims.py` on the merged copy | 356 claims checked, 0 problems |
| `check_claim_echo.py` on B.yml / merged | 0 at 8 words, both |
| `check_claim_digits.py` | 2 findings, both pre-existing (see below) |
| `check_stale_notes.py` on B.yml / merged | 0 new; the merged copy's 3 are all out of block and pre-existing |
| `merge_blocks.py --dry-run` | 1 added, 40 replaced, 0 problems, **no number lost from any claim** |

---

## 1. The one new id, and whether it should be VAR-160

`VAR-160` is the only free id inside this block's range and nothing in the repo
referenced it. It carries the published version's own colocalisation count,
promoted out of VAR-143's note where it was uncitable.

**Sibling corrections agents are writing into the same directory** (`A.yml`,
`CD.yml`, `EF.yml`, `G.yml` appeared beside `B.yml` during this pass). If any of
them also minted VAR-160, the merge will report a duplicate id. Nothing here can
see their files' contents.

## 2. Three source blocks now carry `RESOLVE_FROM_DOI` for `journal`

VAR-118, VAR-149, VAR-150, VAR-151 (one work) and VAR-134 (another) now cite the
published DOI. The DOI and the year are taken from the published record's
`meta.json` in the corpus. **The journal name is not.** An abstract-only
PubMed record carries no `journal` and no `authors` field — confirmed by reading
the key list of 18886770, 32525871 and 12646363 — and `paperclip sql` does not
reach those records, so "Science" and "Cell" could only have come from memory or
from the DOI prefix. Per SCHEMA those fields are left as `RESOLVE_FROM_DOI` for
`resolve_metadata.py --write`.

`resolve_metadata.py` was **not** run. It is read-only in `--check` mode and its
User-Agent carries no personal detail, but filling bibliographic metadata
centrally is the orchestrator's step, not a corrections agent's.

## 3. Two bibkeys now disagree with their record's year

- `kimhellmuth2020celltype` on VAR-118/149/150/151 — now *consistent*, since the
  year moved to 2020. This was the defect.
- `trans2018omnigenicinheritance` on VAR-134 — now *inconsistent*: the year moved
  to 2019 and the bibkey still says 2018. **Not renamed**, because a rename
  touches `references.bib` and any chapter citing it. Only VAR-134 uses it, and
  the DOI prefix in it is title-derived, so a rename is cheap if wanted.

`source.title` was left alone on both works. Each is the title of the document
actually read and is anchored in that document's `meta.json`; each differs from
the published title only in case or in an en dash. `build_bib.py` /
`resolve_metadata.py` can normalise them against the new DOIs.

## 4. `references.bib` still carries the preprint DOI

`references.bib:4887` has `@misc{kimhellmuth2020celltype}` with
`doi = {10.1101/806117}`, and `:9177` has `10.1101/425108`. Both are generated
output; they will follow once the block is merged and `build_bib.py` re-run. Not
edited here.

## 5. The existing `leads:` block on this work is now partly wrong

`research/10-variants-qtl.yml` around L12215 carries a lead saying the published
version of `bio_f23419926c04` was searched for by `lookup title`, by a grep of
the abstract-only corpus and by `sql ... ILIKE`, "all of which returned only the
two bioRxiv records", and a second lead saying 37076845's published version "was
not located". **Both negatives are wrong**: `search -s abstracts` on each exact
title returns the published record first. That lead is outside the `claims:`
list and was not edited. Someone should amend or delete it, or a later pass will
re-inherit the same false negative. The same lead also names a **second bioRxiv
record of the same work at `bio_97be931e6c15`**, which was not read here.

## 6. Version drift still unchecked on two preprints

Both already carry journal DOIs, so no note asserts an absence — but VAR-143
shows that a journal DOI is no protection against the claim carrying the
preprint's counts.

- `bio_1d53487c6cf7` (VAR-108..111). Not checked. Each note now says so.
- `bio_77ddc50f6e7d` (VAR-125..130). Not checked, and it additionally carries the
  **preprint title** against a journal DOI. The published title, as read in
  Barbeira et al.'s reference list, is reported in `B.md`; it was not verified
  here and `source.title` was not touched.

## 7. `check_claim_digits` reports "8" on VAR-118 and VAR-158

Both are the string `v8` in "GTEx v8" being read as the number 8. **Both
pre-exist**: the same two findings come back from the unmodified base file. No
action.

## 8. Rows marked `ok` that still carry a defect, not fixed here

These are outside the 40 flagged rows and were left alone so the pass stays
auditable. Each is a note-level defect of the "claims about the evidence" kind.

- **VAR-152** — its note says the direction of its constraint result "agrees with
  VAR-125 and VAR-156". VAR-125 contrasts eQTL genes against matched control
  variants; VAR-152 and VAR-156 contrast cell-type level against tissue level.
  Compatible, but not the same measurement, and the note reads as if it were.
- **VAR-124** — anchored on a row of Table 3 whose caption is at L64. The note
  does not say the anchor is a table, where VAR-123's now does, and the substance
  is also in the body at L63. Worth one patch adding L63.
- **VAR-109's** definition of "well-powered" and **VAR-120's** and **VAR-141's**
  support lines sitting away from the anchor: VAR-109's is now in its note; the
  other two were not touched.

## 9. Out-of-block, for whoever owns those blocks

- **VAR-001 and VAR-002 have no `note:` field at all** while sharing PMC9842386
  L41 with VAR-101 and VAR-102. SCHEMA requires the declaration on both sides.
  VAR-101's note now names all three others; VAR-102's already did.
- **Four records on one line.** The amended rule says "**two** records may share
  an anchor". PMC9842386 L41 now carries four (VAR-001, VAR-002, VAR-101,
  VAR-102), each with a non-overlapping span and a distinct finding on a long
  results paragraph. Within the rule's spirit, past its wording. **A ruling would
  settle it**, and the same question arises for PMC9470536 L9/L26 and
  PMC6349408 L19/L25 elsewhere in this file.
- **VAR-012 has no `note:`** while sharing PMC7851174 L27 with VAR-178.
- `merge_blocks.py` also reports PMC9842386 L67 shared by VAR-015 and VAR-124,
  and PMC6459842 L5 by VAR-140 and VAR-216. Not checked for declaration.

## 10. Where `B.md` is itself wrong

- **VAR-101's declaration was not complete.** `B.md` says "VAR-101 and VAR-102
  both name the others". VAR-101's note named VAR-001 and VAR-002 only, not
  VAR-102. Fixed while patching it.
- **The PhenomeXcan sub-chain does not hold as described.** `B.md` says
  Hukku's reference [6] at L115 "includes Pividori, Wen and Im". L115, read
  whole, is `[6] Pividori, M. et al. Phenomexcan: ... BioRxiv 833210 (2019).` —
  an *et al.* reference naming one author. Wen and Im are not on that line. That
  strand is dropped from the D1 notes; the two chains that do close (L138 and
  L147) are anchored in VAR-158's claim.
- **A seventh and eighth "no journal version" note exist**, on VAR-147 and
  VAR-148, which `B.md` does not count. Checked: `search -s abstracts` on that
  title returns only the medRxiv record (posted 2026), so **those two notes are
  right**, and each now says the check was re-run.

Everything else in `B.md` that this pass tested held, including all 59 claims'
arithmetic, the whole author-overlap matrix (recomputed independently from the
records' own `authors:` fields — it reproduces `B.md`'s exactly), and the three
unconnected islands.

## 11. Method disclosure

I piped one corpus read through `cut -c1-400`, which brief 1 forbids, while
comparing the preprint and published abstracts of the omnigenic paper. I caught
it immediately, re-read both lines whole, and the conclusion drawn from the
truncated read turned out to be **right for the wrong reason**: the published
abstract really does reword the quoted span, which I then confirmed by testing
the stored quote for containment against both whole lines. No finding in this
pass rests on a truncated read.

The six-word shingle check against the lines opened, every stored quote in the
file and `B.md` found reviewer phrasing in roughly two dozen of my first draft's
notes and source phrasing in four more. All of it was restated. The only residue
left is the author-name list `Hukku, A.; Luca, F.; Pique-Regi, R.; Wen X.` in
VAR-116's note, which is the finding itself.

Checking each shared note fragment for orientation then caught three more of my
own errors: the D5, D2 and D6 wordings had been written from one side of their
pair and applied to both, so on three records they named the wrong document as
"this" one. All three now read correctly from each side.
