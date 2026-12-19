# Consortium bylines: what the first-author field hid, 2026-12-18

Scope: the records `resolve_metadata.py --check` reports as first-author
mismatches. Two kinds, treated differently, as the dispatch required.

**Read this correction first, because it changes what the defect is.** The
dispatch says 31 records "carry a consortium name there instead of a byline, so
any comparison involving one of those papers silently finds no shared name".
That is not what the records hold. Every one of the 30 records carries the full
personal byline. The consortium credit sits at **position 1**, ahead of the
people, exactly where Crossref puts it. So:

- A comparison that reads the **whole field** was never blinded. The overlaps
  below were all recoverable from the strings already in `research/*.yml`.
- A comparison that reads the **first entry** — which is what
  `resolve_metadata.py` does, at `a_rec[0] != a_true[0]` — was defeated, and so
  is any reader who glances at the field and sees a consortium where a first
  author should be.
- **No script in this repository compares bylines.** `grep` over `scripts/` and
  `tools/` finds `authors` read by `build_bib.py` (bibliography), `pass/show.py`
  (display), `verify_claims.py` (non-empty check) and `resolve_metadata.py`
  (first entry only). The comparison that decides independence is done by
  agents reading the field. So the defect is a reading hazard, not a silent
  computation, and the fix is to put the person first.

The real blinding is one layer down and is reported in part 2: for the two
RGASP papers the recorded field is a **condensed** byline of 8 and 11 names,
while the documents' own bylines credit **67 and 47 entries**. That is where
undisclosed shared names actually are.

---

## Part 1. The independence statements at risk

### 1.1 Chapter 4, the two RGASP papers — the largest exposure

`steijger2013assessment` (PMC3851240, reconstruction) and
`engstrom2013systematic` (PMC4018468, spliced alignment) are two papers of one
consortium, published in the same journal in the same year. They are **not**
recorded as one source: distinct `doc_id`, `doi` and `bibkey`, no shared
anchor. Part 3 covers the record side.

The chapter presents them as two separate exercises and never says they are the
same consortium:

| chapters/04-technology-arc.qmd | text |
|---|---|
| L999 | "A community assessment of spliced alignment ran 26 protocols over the same data" `[@engstrom2013systematic]` |
| L1078 | "**The** community assessment of reconstruction found best-method transcript-level recovery falling…" `[@steijger2013assessment]` |

A reader meets an indefinite "a community assessment" and then a definite "the
community assessment" twelve paragraphs later, with nothing between them saying
these are the same people. The eight surnames the two recorded fields share —
**Steijger, Engström, Hubbard, Harrow, Guigó, Bertone, and (via the full
bylines) Kahles and Rätsch** — are visible in `research/04-technology-arc.yml`
today and are disclosed nowhere in the chapter.

The sharpest site is L1110–L1115, one paragraph:

> "The two comparisons share no author: the event-based one carries ten names
> and begins Muller, the ten-tool evaluation carries six and begins Mehmood,
> and no name recurs between them, each byline read in its own paper
> `[@muller2021computational]`. Structure agreement does not give abundance
> agreement either, with correlations against an orthogonal platform running
> from 0.34 to 0.68 across methods `[@steijger2013assessment]`."

The chapter's **only** byline-independence statement in chapter 4 sits one
sentence before an RGASP citation, and the RGASP pair gets no equivalent
treatment. The Muller/Mehmood statement itself is sound (TECH-305, both bylines
read in their own papers); it is the asymmetry that is the finding.

### 1.2 Chapter 4, RGASP against the tools it assessed — undisclosed, and invisible from the record

The recorded fields hold the condensed byline. The documents' own L3 bylines
hold the consortium roster, and it contains the authors of tools the chapter
cites in its own voice beside the assessments' verdicts. Surname **and
initials** checked in both directions:

| relation | names | where the book stacks them | disclosed? |
|---|---|---|---|
| `steijger2013assessment` ↔ `trapnell2010transcript` (Cufflinks) | **Ali Mortazavi**, **Barbara J Wold** (record: `Mortazavi, A.`, `Wold, B. J.`) | L1057–L1076: the Cufflinks authors' own account of non-determinism, then Hayer, then "Depth does not rescue the human case … `[@steijger2013assessment]`" | **no** |
| `steijger2013assessment` ↔ `mortazavi2008mapping` | **Ali Mortazavi**, **Barbara J Wold** (record: `Mortazavi, A.`, `Wold, B.`) | chapter 4 and chapter 1 | **no** |
| `engstrom2013systematic` ↔ `hayer2015benchmark` | **Gregory R Grant**, a *lead* author on Engström (4th of 11) and last author on Hayer (record: `Grant, G. R.`) | L1060–L1072, Hayer's error rates immediately before the Steijger recovery figures | **no** |
| `engstrom2013systematic` ↔ `chhangawala2015impact` | **Christopher E Mason** (record: `Mason, C. E.`) | L1040–L1055, read-length material directly after the Engström multi-mapping material | **no** |

This is the "authors judge their own tool" defect `AGENT-BRIEFS.md` names at
line 1218. The assessment scored Cufflinks; two Cufflinks authors are credited
authors of the assessment. It cannot be seen from `source.authors` at all,
because the field holds 8 names where PMC's byline holds 67.

Chapter 9 makes exactly the disclosure chapter 4 lacks, for the successor
exercise: "The exercise invited the tool developers to submit, and seven cited
tools have a developer on its author line" (09-catalogs.qmd L1567). Chapter 4
says nothing of the kind, although the RGASP roster names the developers of
programs the two papers scored.

**Checked and NOT a shared name** (surname only, initials disagree), recorded so
a later pass does not re-raise them:

- `engstrom2013systematic` ↔ `cho2014highresolution`: Carrie A Davis vs
  `Davis, J.`; Sheng Li vs `Li, X.` — different people.
- `engstrom2013systematic` ↔ `mehmood2019systematic`: Kai Wang vs `Wang, N.` —
  different people. TECH-305's "share no author" claim is about
  Muller/Mehmood and is unaffected.

### 1.3 Cross-chapter: RGASP and LRGASP

`pardopalacios2024lrgasp` shares **Julien Lagarde** (confirmed, `Lagarde, J.`)
with the Steijger roster, and surname matches on Guigó, Mortazavi, Wold and Du
against a truncated recorded field. Chapter 9 calls LRGASP "the closest thing
this chapter has to an arbitration" (09-catalogs.qmd L1416); chapter 4 presents RGASP as the
short-read reckoning. The string "RGASP" appears nowhere in `chapters/`, so the
book never tells a reader that its short-read arbitration and its long-read
arbitration are the same lineage. No in-chapter independence claim is made, so
this is a gap rather than a false statement — flagged for a byline pass, not
amended here.

### 1.4 Chapters 2, 7, 8, 10 — checked, mostly clean

- **CEL-026 / `il7r2007mssplicing`, chapter 2 L1221.** Shares
  **Garcia-Blanco, M. A.** with `galarzamunoz2022il7raso`, which the chapter
  cites in the very next sentence for the reporter-line effect sizes. The
  chapter's framing — a genetic association, then an effect "measured and then
  reversed in culture" — reads as two lines of evidence. The non-replication at
  L1230 (`il7r2014promoternotsplicing`) is a genuinely separate group and is
  properly presented as such. **One undisclosed shared author.**
- **NEU-274/275/276/284/292 / `fresard2019blood`, chapter 7 L1181, L1199.** No
  undisclosed in-chapter relation found. The chapter is careful here: it
  discloses the Kremer→Yépez continuation, the shared model in
  Rowlands→Nicolás-Martínez ("one method applied twice rather than two
  independent estimates"), and the differing denominators. Surname hits against
  co-cited chapter-7 sources are Li, Liu, Smith, Davis, Davidson, Joshi,
  Ferraro, Reuter — none survives an initials check as a confirmed relation,
  and none is load-bearing for a stated independence claim. Frésard's
  Montgomery/Battle/Ferraro do recur in chapter 10 (`aguet2019gtex`,
  `degorter2023transcriptomics`, `kukurba2014allelic`), but no chapter sets
  Frésard beside those.
- **VAR-383/384/385 / `lappalainen2013transcriptome`, chapter 10 L1391, L1398,
  L1615.** Shares **Lappalainen, Dermitzakis, MacArthur, Montgomery** with
  `aguet2019gtex`, **Dermitzakis, Guigó, Lappalainen** with
  `kimhellmuth2020celltype`, and **seven names** with `chen2016genetic`
  (Amstislavskiy, Antonarakis, Dermitzakis, Flicek, Lehrach, Stegle, Sultan).
  The chapter's existing byline records cover the GTEx side (VAR-275, VAR-276,
  VAR-277, VAR-458) but none names Geuvadis. The chapter calls Geuvadis "the
  plainest counterweight" (L1384) to the isoform-level maps it sets it against,
  and at L1615 puts two Geuvadis rates side by side within one paper, which is
  not an independence claim. **The Geuvadis↔GTEx↔Kim-Hellmuth overlap needs a
  byline record**; it is not currently asserted as independent in prose.
- **VAR-139 / `shared2018enhancerpriming`, chapter 10 L251.** Shares **Alasoo,
  Gaffney, Rodrigues** with `alasoo2019promoter` and **Alasoo** with
  `kerimov2021compendium`. Cited once, as an abstract, with no comparison
  attached. Low risk, but the record is the same author's follow-on work and
  carries no note saying so.
- **SCS-235/236/237/259/304 / `mcandrew2026imaging`, chapter 8.** Record is
  correct (part 4), and the chapter already discloses the relation that
  matters: "The imaging preprint of @sec-imaging is a different case, because
  it presents the spot-based method as its own authors' earlier work"
  (08-singlecell-spatial.qmd L925). The preprint's own reference 12 is
  "Lebrigand, K. et al.", and Lebrigand and Barbry stand on its byline.
  **Correctly disclosed; no action.**
- **PFO-450 / `roy2017diplomonadtranssplicing`, chapter 3 L321.** Single-author
  paper, cited once for a negative result. No independence statement rests on
  it.

### 1.5 Two records the `--check` report does NOT flag, and should

`FND-256` (`seqc2014assessment`, 10.1038/nbt.2957) and `FND-312`
(`promoterlevel2014expressionatlas`, 10.1038/nature13182) carry a consortium
name as the **only** entry in `authors` — "SEQC/MAQC-III Consortium" and "The
FANTOM Consortium and the RIKEN PMI and CLST (DGT)". Crossref agrees, so no
mismatch is printed, and for these two the dispatch's premise is literally
true: a name comparison involving them finds no name, because there is no
personal name to find. `FND-256` is cited at 01-foundations.qmd L1747 as "An
earlier multi-site, multi-platform study" set against `wang2026benchmarking`
(L1735), a comparison across which no byline check is possible.

**Not fixable from Crossref, and not fillable from memory** (`SCHEMA.md`: "if
`meta.json` does not carry it, do not write it"). The route is a byline record
reading the personal byline from the documents themselves. Not amended here.

---

## Part 2. The patch plan

### 2.1 A patch cannot express this, so these are whole records

`scripts/merge_blocks.py` decides patch-vs-replacement with one line:

```python
patch = not (c.get("source") or c.get("evidence"))
```

An entry carrying `source` is **not** a patch, whatever it contains. It goes
down `incoming = c`, so a two-line entry of `id` plus `source: {authors: ...}`
would replace the record wholesale and delete its `claim`, `topic`,
`evidence` and `confidence` — the chapter-8 near-miss the script's own comment
describes. And the patch path itself is `{**old, **c}`, a shallow merge: a
patch carrying `source` cannot exist, and if it could it would still replace
the whole `source` dict rather than one key inside it.

**So the dispatch's "write patch blocks" cannot be honoured for a change inside
`source`, and this is the flagged exception.** Four files hold whole records,
one per chapter:

| file | records |
|---|---|
| `research/reviews/ch02/records/BLOCK-bylines-2026-12-18.yml` | 1 |
| `research/reviews/ch04/records/BLOCK-bylines-2026-12-18.yml` | 20 |
| `research/reviews/ch07/records/BLOCK-bylines-2026-12-18.yml` | 5 |
| `research/reviews/ch10/records/BLOCK-bylines-2026-12-18.yml` | 4 |

Each was generated by loading the base record, rewriting one string and
re-emitting every other key unchanged, then verified in memory against the
base: **only `source.authors` differs, on all 30, with key order preserved in
both the record and its `source`.** Nothing was retyped.

### 2.2 Merge order matters, and four records collide

Four of the 30 ids are also written by unmerged blocks that are waiting:

| id | also written by | fields |
|---|---|---|
| `TECH-263` | `research/reviews/ch04/records/BLOCK-arith-2026-12-18.yml` | `note` |
| `NEU-275` | `research/reviews/ch07/records/BLOCK-arith-2026-12-18.yml` | `claim`, `note` |
| `NEU-274` | `research/reviews/ch07/corrections/p5.yml` | `claim`, `note` |
| `NEU-284` | `research/reviews/ch07/corrections/p5.yml` | `claim`, `note` |

A whole record built from today's base carries today's `claim` and `note`, so
merging it **after** those blocks reverts them.

**Merge these byline blocks FIRST, each in its own invocation**, then the arith
and corrections blocks. In that order the later patches apply on top
(`{**old, **c}`) and keep their own fields while the amended `authors`
survives. The cross-block guard only inspects blocks named in one command, so
the byline block and the arith block must not be passed together or the merge
will refuse on `TECH-263.note` and `NEU-274/275/284.claim`.

I did not run `merge_blocks.py`, per the dispatch.

### 2.3 The shape chosen, and why

**Keep both credits. Move the consortium off position 1 to the position the
byline prints it at.** No name is added or dropped; every amendment is a
re-ordering of the strings already present, which the generator asserts
(multiset of entries identical before and after).

Why this shape and not another:

1. **It is already the repository's convention.** 26 sources across six research
   files carry a corporate credit at a non-first position: `aguet2019gtex` has
   "The GTEx Consortium" at 41 of 53, `jerber2021populationscale` has "HipSci
   Consortium" at 14 of 18 — the same consortium as VAR-139, placed correctly —
   and `lord2019splicesites` (29/29), `nurture2023fiveyear` (26/26),
   `synofzik2022nof1europe` (8/8) and `smith2021proteoformproject` (10/10) put
   a trailing group credit last. Only the 30 records here, plus FND-256 and
   FND-312, put one first.
2. **For the RGASP pair the position is read from the document, not chosen.**
   PMC3851240's byline at L3 runs Steijger, Abril, Engström, Kokocinski, then
   the alphabetical consortium roster, then Hubbard, Guigó, Harrow, Bertone —
   so the group marker belongs at **position 5 of 9**. PMC4018468 runs
   Engström, Steijger, Sipos, Grant, Kahles, roster, Rätsch, Goldman, Hubbard,
   Harrow, Guigó, Bertone — **position 6 of 12**. Both read from
   `content.lines` L3 and `meta.json`.
3. **For the other four the documents carry no group entry**, so last is the
   defensible place: it is where the publisher prints "& <Group>", and it is
   the repository's convention for a trailing credit. CEL-026 and VAR-139 are
   abstract-only documents whose `meta.json` carries **no** author list at all,
   so their strings came from Crossref via `resolve_metadata.py` in the first
   place — which is exactly why the consortium leads them.

Verified against the repository's own gates, offline:

- `build_bib.author_format_problems` on all 30 amended sources: **no problems**.
  `authors_to_bibtex` still brace-wraps the credit —
  `… Kokocinski, F. and {The RGASP Consortium} and Hubbard, T. J. …` — so the
  corporate name stays one literal BibTeX name.
- `resolve_metadata.norm_surnames(authors)[0]` now equals Crossref's first
  **personal** surname for **every one of the 30**: `steijger`, `engström`,
  `frésard`, `lappalainen`, `alasoo`, `gregory`. The mismatch report goes to
  zero for these without changing a single name.

Two consequences to state rather than hide:

- It moves one element in the rendered bibliography entry. Nature CSL truncates
  to "Steijger, T. *et al.*", so the visible change is nil for the long lists
  and is the credit's position for the short ones.
- **`resolve_metadata.py --write` would undo it**, because `fmt_authors` writes
  Crossref's order verbatim and Crossref puts the credit first. Do not run it
  across these files. (It would also drop the credit from nothing and overwrite
  the six kind-2 records with Crossref's inverted names — the dispatch is right
  about that.)

### 2.4 What the amendment still cannot see

For the two RGASP papers the amended field is the **condensed** byline of 9 and
12 entries. The documents credit **67 and 47** byline entries. The condensed
form is what the publisher prints and what the repository's convention records,
so I did not inflate it — but it means the Mortazavi/Wold/Grant/Mason relations
in part 1.2 remain invisible to anyone comparing `source.authors`. Those need
byline **records**, written from `PMC3851240` L3 and `PMC4018468` L3, not a
wider `authors` field.

---

## Part 3. Are the two RGASP papers ever treated as one source or one result?

**No record merges them, and two records already declare the relation.**

- Distinct `doc_id` (PMC3851240 / PMC4018468), `doi` (10.1038/nmeth.2714 /
  10.1038/nmeth.2722) and `bibkey`. No shared `(doc_id, lines)` anchor.
  `build_bib.one_work_one_key_problems` has nothing to find.
- **`TECH-261`'s note already says it**: "Companion to the RGASP transcript
  assessment already cited as TECH-030 and TECH-031; same consortium,
  overlapping author list, so the two are not independent."
- **`TECH-271`'s note says it in passing**: "the transcript-level figures for
  the same consortium's assembly assessment are TECH-030".

That is the documented failure mode, twice over. The digest hides record notes
from writers, and a byline relation that lives in a note is unwritable by
construction, so the chapter was written from records whose notes knew the two
papers were one consortium and said so nowhere in the prose. Sorting
`TECH-261`'s note by `SCHEMA.md`'s three kinds:

- "same consortium, overlapping author list" is a **missing fact** (kind 1). It
  is in both documents' bylines at L3 and can be read and anchored. **Promote
  it to a claim.**
- "so the two are not independent" is **this project's own judgement** (kind 3).
  It can never be a claim. The chapter either says it in the book's own voice
  and owns it, or does not say it.

Loose wording to watch, not a conflation: `TECH-296` and `TECH-300` say "the
RGASP assessment" and "that community assessment", and the prose at L999 and
L1078 says "a community assessment" then "**the** community assessment". The
definite article invites a reader to think one exercise has been named.

**Owed work, by id** (not done here; this pass amends metadata only):

1. A byline record on `steijger2013assessment` ↔ `engstrom2013systematic`,
   anchored to both L3 bylines, stating the shared names.
2. A byline record on the RGASP roster against the tools the assessments
   scored — at minimum Mortazavi and Wold on `trapnell2010transcript`,
   Grant on `hayer2015benchmark`, Mason on `chhangawala2015impact`.
3. A byline record for CEL-026 ↔ `galarzamunoz2022il7raso` (Garcia-Blanco).
4. A byline record for Geuvadis ↔ GTEx ↔ `chen2016genetic`.
5. Personal bylines for `FND-256` and `FND-312`, read from their documents.
6. Chapter-4 prose: a disclosure at the Engström/Steijger sites, alongside the
   Muller/Mehmood one already there.

---

## Part 4. Kind 2 — the five (six) records the repository already has right

The dispatch names five and says "verify each before concluding that". All
confirmed, **from the documents rather than from Crossref or memory**, and the
sixth, PFO-450, is the same fault.

**`bio_c5d1158a6fe7` (SCS-235, SCS-236, SCS-237, SCS-259, SCS-304).** Crossref
reports `given='McAndrew' family='Eamon'`. Three independent reads say the
record is right:

1. The corpus `meta.json` stores `"authors": "McAndrew Eamon; Fierville
   Morgane; … Barbry Pascal; Lebrigand Kevin"` — surname first, given name
   second, for all ten.
2. **The inversion is uniform across all ten entries**, and the "given names"
   it produces — Fierville, Gautier-Isola, Arguel, Barrès, Lebrigand — are
   French surnames, not given names. One swapped name is a typo; ten is a
   systematic deposit error by the preprint server.
3. **The authors name themselves in their own reference list.** Reference 9 of
   this preprint reads "Lebrigand, K., Magnone, V., Barbry, P. & Waldmann, R."
   and reference 12 "Lebrigand, K. et al." (L39). Lebrigand and Barbry are the
   surnames, written that way by the people they belong to.

Crossref is wrong; `McAndrew, E.; … Barbry, P.; Lebrigand, K.` is right.
**5 of 5 confirmed, no change.**

**`PMC5224939` (PFO-450).** Crossref reports `given='Scott' family='William
Roy'`. The document's own byline at **L3 reads "Scott William Roy"**, with L4
giving "Department of Biology, San Francisco State University". A single author
whose given names are Scott William and whose surname is Roy; Crossref has
swallowed the middle name into the family name. `Roy, S. W.` is right.
**Confirmed from the document, no change.**

Neither was touched. Running `resolve_metadata.py --write` would overwrite all
six with Crossref's inverted names, which is the second reason the dispatch
forbids it.

---

## Counts

| | |
|---|---|
| Records amended | **30** (ch02: 1, ch04: 20, ch07: 5, ch10: 4) |
| Papers resolved | **6** (2 RGASP, Frésard, Geuvadis, HIPSCI/Alasoo, Gregory) |
| Kind-2 records confirmed already correct | **6 of 6** (the 5 SCS named, plus PFO-450) |
| Citation sites inspected | **30** for the six papers (ch04: 15, ch08: 5, ch10: 4, ch07: 2, ch02: 1, ch03: 1, plus ch09/ch05 LRGASP and ch01 FND-256/FND-312 sites) |
| Independence / disclosure statements checked | **9** (4 in ch04, 1 ch02, 3 ch07, 1 ch08) |
| Undisclosed shared-author relations found | **6** (5 confirmed on initials, 1 cross-chapter) |
| Surname-only candidates checked and rejected | **3** |
| Records treating the two RGASP papers as one | **0** |
| Additional records with the same blindness, not in the dispatch's list | **2** (FND-256, FND-312) |

**The dispatch's own counts do not reconcile** and are corrected here. It says
22 RGASP records but lists 20 ids (TECH-030, TECH-031, TECH-261–274, TECH-292,
TECH-293, TECH-296, TECH-300); the file holds exactly those 20, six on
`steijger2013assessment` and fourteen on `engstrom2013systematic`. It says 31
consortium records; the listed ids total 30. It says 36 mismatches, which is
30 + 6 kind-2, so the kind-2 side is 6 and not 5 — PFO-450 is listed in the
dispatch's own prose but not in its count of five.

## Provenance

- Crossref queried for 10 DOIs with the script's own generic User-Agent, no
  personal information sent; raw responses kept out of tree.
- Bylines read from `paperclip cat` on `PMC3851240`, `PMC4018468`,
  `PMC6634302`, `PMC3918453`, `PMC5224939`, `bio_c5d1158a6fe7`, `116823055`
  and `45445921`.
- `research/*.yml` not edited. `chapters/*.qmd` not edited. `merge_blocks.py`
  not run. `resolve_metadata.py --write` not run. No git.
