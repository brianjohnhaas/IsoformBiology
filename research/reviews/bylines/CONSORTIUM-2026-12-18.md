# Consortium bylines: what the first-author field hid, 2026-12-18

Scope: the records `resolve_metadata.py --check` reports as first-author
mismatches. Two kinds, treated differently, as the dispatch required.

## Read this correction first, because it changes what the defect is

The dispatch says 31 records "carry a consortium name there instead of a byline,
so any comparison involving one of those papers silently finds no shared name".
That is not what the records hold. **Every one of the 30 records carries the
full personal byline. The consortium credit sits at position 1**, ahead of the
people, exactly where Crossref puts it. So:

- A comparison that reads the **whole field** was never blinded. Most of the
  overlaps in part 1 were recoverable from the strings already in
  `research/*.yml`.
- A comparison that reads the **first entry** — which is what
  `resolve_metadata.py` does, at `a_rec[0] != a_true[0]` — was defeated, and so
  is any reader who glances at the field and sees a consortium where a first
  author should be.
- **No script in this repository compares bylines.** `grep` over `scripts/` and
  `tools/` finds `authors` read only by `build_bib.py` (bibliography),
  `pass/show.py` (display), `verify_claims.py` (non-empty check) and
  `resolve_metadata.py` (first entry only).

### How the comparison is actually done, and why the RGASP pair escaped it

Read from `AGENT-BRIEFS.md` 1210–1434 and `reviews/bylines/PASS-04-2026-12-12.md`:

- The instrument is a **byline record** whose `claim` states the relation, and a
  byline fact behind a citation needs a claim; in the book's own voice it may be
  stated as the book's reading of its own records, audibly. A note is not a
  third option (`AGENT-BRIEFS.md` 1423).
- **The pass is driven by a prose reviewer's finding list, not by a scan of
  `source.authors`.** PASS-04's own "Source worklist" line is: "the eight
  severity-2 findings in `research/reviews/ch04/prose/HANDBACK.md` lines 98 to
  148". All eleven of its records, TECH-301 to TECH-311, answer one of those
  eight findings.
- The preferred evidence is a document's own byline, not metadata. TECH-305
  says so explicitly: "both bylines were read from their own papers rather than
  from metadata".

**`PASS-04-2026-12-12.md` never mentions RGASP, Steijger or Engström** (grep:
no match for any of the three; the only hits on those record ids are the id-range
note at line 15). So the RGASP pair was not examined, and the reason is not that
the field was blank — it is that no prose reviewer's finding named it. The
consortium-first ordering is a real reading hazard and is fixed here, but it is
not by itself what caused the omission. Both failures need stating, and only the
first is fixed by a metadata change.

The deeper blindness is one layer down, in part 1.2: for the two RGASP papers
the recorded field is a **condensed** byline of 8 and 11 names, while the
documents' own bylines credit 67 and 47 entries (58 and 35 distinct names).

---

## Part 1. The independence statements at risk

### 1.1 Chapter 4, the two RGASP papers — the largest exposure

`steijger2013assessment` (PMC3851240, reconstruction) and
`engstrom2013systematic` (PMC4018468, spliced alignment) are two papers of one
consortium, in the same journal in the same year. They are **not** recorded as
one source: distinct `doc_id`, `doi` and `bibkey`, no shared anchor. Part 3
covers the record side.

The chapter presents them as two separate exercises and never says they are the
same consortium:

| chapters/04-technology-arc.qmd | text |
|---|---|
| L999 | "A community assessment of spliced alignment ran 26 protocols over the same data" `[@engstrom2013systematic]` |
| L1078 | "**The** community assessment of reconstruction found best-method transcript-level recovery falling…" `[@steijger2013assessment]` |

A reader meets an indefinite "a community assessment" and then a definite "the
community assessment" twelve paragraphs later, with nothing between them saying
these are the same people.

**What the two recorded fields share, on surname plus leading initials:**
Steijger T., Engström P. G., Hubbard T. J., Guigó R., Harrow J., Bertone P. —
**six names**, visible in `research/04-technology-arc.yml` today, disclosed
nowhere in the chapter. (Kahles and Rätsch are shared too, but only through the
full bylines, not the recorded fields — see 1.2.)

**What the two documents' own bylines share: 17 identical full-name strings** —
Tamara Steijger, Pär G Engström, Tim J Hubbard, Jennifer Harrow, Roderic Guigó,
Paul Bertone, André Kahles, Gunnar Rätsch, Jonas Behr, Regina Bohnert, Georg
Zeller, Géraldine Jean, Paolo Ribeca, Thomas D Wu, Thomas R Gingeras, Tyler
Alioto, Victor Solovyev.

The sharpest site is L1110–L1115, one paragraph:

> "The two comparisons share no author: the event-based one carries ten names
> and begins Muller, the ten-tool evaluation carries six and begins Mehmood,
> and no name recurs between them, each byline read in its own paper
> `[@muller2021computational]`. Structure agreement does not give abundance
> agreement either, with correlations against an orthogonal platform running
> from 0.34 to 0.68 across methods `[@steijger2013assessment]`."

The chapter's **only** byline-independence statement sits one sentence before an
RGASP citation, and the RGASP pair gets no equivalent treatment. The
Muller/Mehmood statement itself is sound (TECH-305, both bylines read in their
own papers, and an initials check confirms Kai Wang ≠ `Wang, N.`); it is the
asymmetry that is the finding.

### 1.2 Chapter 4, RGASP against the tools it assessed

All four relations below are confirmed on **surname plus leading initials** in
both directions, not on surname alone. Two are visible in the recorded fields
and two only in the documents' bylines.

**Visible in `source.authors` today, and undisclosed:**

| relation | name | where the book stacks them |
|---|---|---|
| `engstrom2013systematic` ↔ `hayer2015benchmark` | **Gregory R Grant** / `Grant, G. R.` — 4th of the 11 recorded names on Engström, last author on Hayer | L1060–L1072: Hayer's false-transcript and miss rates, then "Depth does not rescue the human case … `[@steijger2013assessment]`" |

**Visible only in the documents' bylines, not in the recorded field:**

| relation | name | where the book stacks them |
|---|---|---|
| `steijger2013assessment` ↔ `trapnell2010transcript` (Cufflinks) | **Ali Mortazavi** / `Mortazavi, A.`; **Barbara J Wold** / `Wold, B. J.` | L1057–L1076: the Cufflinks authors' own account of assembly non-determinism, then Hayer, then the Steijger recovery figures |
| `steijger2013assessment` ↔ `mortazavi2008mapping` | **Ali Mortazavi** / `Mortazavi, A.`; **Barbara J Wold** / `Wold, B.` | chapters 4 and 1 |
| `engstrom2013systematic` ↔ `chhangawala2015impact` | **Christopher E Mason** / `Mason, C. E.` | L1040–L1055, read-length material directly after the Engström multi-mapping material |

**The assessment did score Cufflinks**, read from the document rather than from
memory: PMC3851240 L88 is headed "Data processing for Cufflinks, iReckon and
SLIDE" and L90 gives the parameters it was run with. So two authors of the
assessed tool are credited authors of the assessment. That is the "benchmarks
presented as outside verdicts where the authors judge their own tool" defect
`AGENT-BRIEFS.md` names at line 1218, and it cannot be seen from
`source.authors` at all — the field holds 8 names where PMC's byline holds 67.

Chapter 9 makes exactly the disclosure chapter 4 lacks, for the successor
exercise: "The exercise invited the tool developers to submit, and seven cited
tools have a developer on its author line" (09-catalogs.qmd L1567). Chapter 4
says nothing of the kind.

**Checked and rejected** (surname matches, initials disagree), recorded so a
later pass does not re-raise them:

- `engstrom2013systematic` / `steijger2013assessment` ↔ `tang2007alternatesplicing`:
  Tim J Hubbard vs `Hubbard, S.`
- `engstrom2013systematic` ↔ `cho2014highresolution`: Carrie A Davis vs
  `Davis, J.`; Sheng Li vs `Li, X.`
- `engstrom2013systematic` ↔ `mehmood2019systematic`: Kai Wang vs `Wang, N.`

### 1.3 Cross-chapter: RGASP and LRGASP

Against the full `pardopalacios2024lrgasp` author field, four names are
confirmed on initials against the Steijger roster: **Julien Lagarde** /
`Lagarde, J.`, **Roderic Guigó** / `Guigó, R.`, **Barbara J Wold** /
`Wold, B. J.`, **Ali Mortazavi** / `Mortazavi, A.` (Jiang Du vs `Du, M. R. M.`
is rejected; my earlier surname hit on Du came from a truncated printout of the
LRGASP field and does not survive.)

Chapter 9 calls LRGASP "the closest thing this chapter has to an arbitration"
(09-catalogs.qmd L1416); chapter 4 presents RGASP as the short-read reckoning.
The string "RGASP" appears nowhere in `chapters/`, so the book never tells a
reader that its short-read arbitration and its long-read arbitration are the
same lineage. No in-chapter independence claim is made, so this is a gap, not a
false statement. Flagged for a byline pass, not amended here.

### 1.4 Chapters 2, 7, 10 — the initials-level result

Every co-cited source in each paper's own chapter was compared name by name,
surname plus leading initials, against the Crossref personal list. Output below
is that script's, not a reading.

**Chapter 2, CEL-026 / `il7r2007mssplicing` (L1221).** One confirmed relation:
**Mariano A Garcia-Blanco** / `Garcia-Blanco, M. A.` on
`galarzamunoz2022il7raso`, which the chapter cites in the very next sentence for
the reporter-line effect sizes. The chapter's framing — a genetic association,
then an effect "measured and then reversed in culture" — reads as two lines of
evidence. **One undisclosed shared author.** No rejected candidates.

The non-replication at L1230 **is** a separate group, now checked rather than
assumed: `il7r2014promoternotsplicing` is "Ibayyan, L.; Zaza, R.; Dahbour, S.;
El-Omar, A.; Samhouri, B.; El-Khateeb, M.; Ahram, M." — no name in common with
Gregory's eighteen.

**Chapter 7, NEU-274/275/276/284/292 / `fresard2019blood` (L1181, L1199).**
Thirty-seven surname hits, **thirty-six rejected on initials**, including every
one I would otherwise have carried forward: Stephen B. Montgomery vs
`Montgomery, K. A.`, Jean M. Davidson vs `Davidson, A. E.` / `Davidson, B. L.`,
Chloe M. Reuter vs `Reuter, M.`, Nicole M. Ferraro vs `Ferraro, F.` (twice), Joe
R. Davis vs `Davis, M. R.` and Ruchi Joshi vs `Joshi, H.` on
`cummings2016musclernaseq`, Kevin S. Smith vs `Smith, N. H.` on
`yepez2022rnaseqclinical`.

**One of the thirty-six survives:** `ren2026phac` carries `Li, X.` and Frésard carries Xin Li.
Initials agree; **identity does not follow**, because Li, X. is among the most
common name strings in this corpus and `ren2026phac` is an unrelated cohort.
The chapter puts the two in the same gradient argument ("A second cohort
reproduced the direction of that gradient", L1193), so it should be
checked against both documents' bylines before anything is written. **Recorded
as unresolved, not as a relation.**

The chapter is otherwise careful here: it discloses the Kremer→Yépez
continuation, the one-model-twice relation in Rowlands→Nicolás-Martínez ("not
two independent estimates"), and the differing denominators throughout.

**Chapter 10, VAR-383/384/385 / `lappalainen2013transcriptome` (L1391, L1398,
L1615).** Confirmed on initials: **Lappalainen, MacArthur, Montgomery,
Dermitzakis** with `aguet2019gtex`; **Lappalainen, Montgomery, McCarthy** with
`barbeira2021exploiting`; **seven names** with `chen2016genetic` (Sultan,
Amstislavskiy, Stegle, Flicek, Lehrach, Antonarakis, Dermitzakis);
**Montgomery, Flicek** with `degorter2023transcriptomics`; **Lappalainen,
Guigó, Dermitzakis** with `kimhellmuth2020celltype`; **Lappalainen** with
`kimhellmuth2017genetic`; **MacArthur, Lek, Montgomery** with
`kukurba2014allelic`; **van Iterson, Stegle, Dermitzakis** with
`vosa2021largescale`; plus Guigó with `garridomartin2021identification`, Stegle
with `jerber2021populationscale`, MacArthur with `liu2026scalable`, Dermitzakis
with `directlongread2024trqtl`, Rivas with `twas2019opportunities`. Rejected:
McCarthy/Strom/Schreiber on `standardized2022rnadiagnostics`, Montgomery G. W.
on `vosa2021largescale`, Montgomery K. S. on `wen2024crossancestry`.

The chapter's existing byline records cover the GTEx side (VAR-275, VAR-276,
VAR-277, VAR-458) and name Lappalainen only as a half-claim in VAR-458's note.
No prose independence claim rests on Geuvadis: L1383 calls it "the plainest
counterweight", but the thing it counterweighs is `vanburen2020compdtu` and
`zheng2026cattle`, with which it shares no name, and L1615 compares two rates
inside one paper. **So this is an owed byline record, not a false statement.**

**Chapter 10, VAR-139 / `shared2018enhancerpriming` (L251).** Confirmed:
**Alasoo, Rodrigues, Gaffney** with `alasoo2019promoter`; **Mann, Kundu** with
`chen2016genetic`; **Gaffney** with `jerber2021populationscale`; **Alasoo** with
`kerimov2021compendium`. Rejected: Rodrigues and Kundu on
`degorter2023transcriptomics`, `standardized2022rnadiagnostics`,
`wen2024crossancestry`. It is cited once, as an abstract, with no comparison
attached; `kimhellmuth2017genetic` sits immediately before it at L228–L247 and
shares no name with it. Low risk, but the record is the same author's follow-on
work and carries no note saying so.

**Untestable, not clean.** Co-cited sources whose `authors` field cannot support
any comparison, listed so that "no shared name" is not read as a result:

- chapter 2: `beetlehorns2012doublesexdiversification`,
  `cephalopods2017transcriptomeplasticity`, `mammals2012isoformregulation`,
  `vertebrates2012splicinglandscape` — all `RESOLVE_FROM_DOI`.
- chapter 7: `essence2026topline` (`RESOLVE_FROM_DOI`), plus 18
  corporate-only FDA and trial-registry sources.
- chapter 10: `transcriptome2021directed` (`RESOLVE_FROM_DOI`), plus 5
  corporate-only FDA sources.

### 1.5 Chapters 3 and 8 — checked, correctly handled

- **SCS-235/236/237/259/304 / `mcandrew2026imaging`.** Record is correct (part
  4), and the chapter already discloses the relation that matters: "The imaging
  preprint of @sec-imaging is a different case, because it presents the
  spot-based method as its own authors' earlier work"
  (08-singlecell-spatial.qmd L925). The preprint's own reference 12 is
  "Lebrigand, K. et al." (L39), and Lebrigand and Barbry stand on its byline.
  **Correctly disclosed; no action.**
- **PFO-450 / `roy2017diplomonadtranssplicing` (03-plants-fungi-other.qmd
  L321).** Single-author paper, cited once for a negative result. No
  independence statement rests on it.

### 1.6 Two records the `--check` report does NOT flag, and should

`FND-256` (`seqc2014assessment`, 10.1038/nbt.2957) and `FND-312`
(`promoterlevel2014expressionatlas`, 10.1038/nature13182) carry a consortium
name as the **only** entry in `authors` — "SEQC/MAQC-III Consortium" and "The
FANTOM Consortium and the RIKEN PMI and CLST (DGT)". Crossref agrees, so no
mismatch is printed, and for these two the dispatch's premise is literally
true: a name comparison involving them finds no name, because there is no
personal name to find. `FND-256` is cited at 01-foundations.qmd L1747 as "An
earlier multi-site, multi-platform study" set against `wang2026benchmarking`
(L1735) — a comparison across which no byline check is possible.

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
would replace the record wholesale and delete its `claim`, `topic`, `evidence`
and `confidence` — the chapter-8 near-miss the script's own comment describes.
And the patch path itself is `{**old, **c}`, a shallow merge: a patch carrying
`source` cannot exist, and if it could it would still replace the whole `source`
dict rather than one key inside it.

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
re-emitting every other key unchanged, then verified in memory against the base:
**only `source.authors` differs, on all 30, with key order preserved in both the
record and its `source`.** Nothing was retyped.

Record counts per bibkey across the whole repository are 6 / 14 / 5 / 3 / 1 / 1
for `steijger2013assessment`, `engstrom2013systematic`, `fresard2019blood`,
`lappalainen2013transcriptome`, `shared2018enhancerpriming` and
`il7r2007mssplicing` — exactly the 30 amended here, so no record of these six
papers is left holding a different byline order.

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
(`{**old, **c}`) and keep their own fields while the amended `authors` survives.
The cross-block guard only inspects blocks named in one command, so the byline
block and the arith block must not be passed together or the merge will refuse
on `TECH-263.note` and `NEU-274/275/284.claim`.

If the base changes for any of these ids before the merge, **regenerate the
block from the new base** rather than editing it; the six strings below are all
that the amendment contributes, and they can be reapplied by hand.

I did not run `merge_blocks.py`, per the dispatch.

### 2.3 The shape chosen, and why

**Keep both credits. Move the consortium off position 1.** No name is added or
dropped; every amendment is a re-ordering of strings already present, which the
generator asserts (multiset of entries identical before and after).

The six new values, one per paper:

```
steijger2013assessment (TECH-030, -031, -292, -293, -296, -300)
  Steijger, T.; Abril, J. F.; Engström, P. G.; Kokocinski, F.;
  The RGASP Consortium; Hubbard, T. J.; Guigó, R.; Harrow, J.; Bertone, P.

engstrom2013systematic (TECH-261 … TECH-274)
  Engström, P. G.; Steijger, T.; Sipos, B.; Grant, G. R.; Kahles, A.;
  The RGASP Consortium; Rätsch, G.; Goldman, N.; Hubbard, T. J.; Harrow, J.;
  Guigó, R.; Bertone, P.

fresard2019blood (NEU-274, -275, -276, -284, -292)
  … unchanged personal order …; Montgomery, S. B.;
  Undiagnosed Diseases Network; Care4Rare Canada Consortium
     (both group credits moved to the end, from positions 1 and 3)

lappalainen2013transcriptome (VAR-383, -384, -385)
  … unchanged personal order …; Dermitzakis, E. T.; The Geuvadis Consortium

shared2018enhancerpriming (VAR-139)
  Alasoo, K.; Rodrigues, J.; Mukhopadhyay, S.; Knights, A. J.; Mann, A. L.;
  Kundu, K.; Hale, C.; Dougan, G.; Gaffney, D. J.; HIPSCI Consortium

il7r2007mssplicing (CEL-026)
  Gregory, S. G.; … ; Pericak-Vance, M. A.;
  for the Multiple Sclerosis Genetics Group
```

Why this shape and not another:

1. **It is already the repository's convention.** 26 sources across six research
   files carry a corporate credit at a non-first position: `aguet2019gtex` has
   "The GTEx Consortium" at 41 of 53, `jerber2021populationscale` has "HipSci
   Consortium" at 14 of 18 — the same consortium as VAR-139, placed correctly —
   and `lord2019splicesites` (29/29), `nurture2023fiveyear` (26/26),
   `synofzik2022nof1europe` (8/8) and `smith2021proteoformproject` (10/10) put a
   trailing group credit last. Only the 30 records here, plus FND-256 and
   FND-312, put one first.
2. **For the RGASP pair the interior position is inferred from the deposit
   order, not read as a literal marker.** `paperclip grep -nE "RGASP Consortium"`
   on PMC3851240 returns **no match**, so the document's text does not print the
   credit anywhere I could anchor. What the byline at L3 and `meta.json` do show
   is the structure: four lead names, then the consortium roster in alphabetical
   order (with Abril, Engström, Kokocinski and the senior four appearing a
   second time inside it), then Hubbard, Guigó, Harrow, Bertone. The group
   marker therefore belongs between the lead block and the senior block —
   **position 5 of 9** for Steijger, and **position 6 of 12** for Engström,
   whose L3 runs Engström, Steijger, Sipos, Grant, Kahles, roster, Rätsch,
   Goldman, Hubbard, Harrow, Guigó, Bertone. That is an inference from the
   deposit, and it is stated as one in the block file's own header.
3. **For the other four the documents carry no group entry at all**, so last is
   the defensible place: it is where the publisher prints "& <Group>", and it is
   the repository's convention for a trailing credit. CEL-026 and VAR-139 are
   abstract-only documents whose `meta.json` carries **no** author list, so
   their strings came from Crossref via `resolve_metadata.py` in the first place
   — which is exactly why the consortium leads them.

Verified against the repository's own gates, offline:

- `build_bib.author_format_problems` on all 30 amended sources: **no problems.**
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
  across these files. It would also overwrite the six kind-2 records with
  Crossref's inverted names.

### 2.4 What the amendment still cannot see

For the two RGASP papers the amended field is the **condensed** byline of 9 and
12 entries. The documents credit 67 and 47 entries, 58 and 35 distinct names.
The condensed form is what the publisher prints and what the repository's
convention records, so I did not inflate it — but it means the
Mortazavi/Wold/Mason relations in 1.2 remain invisible to anyone comparing
`source.authors`. Those need byline **records**, written from PMC3851240 L3 and
PMC4018468 L3, not a wider `authors` field.

---

## Part 3. Are the two RGASP papers ever treated as one source or one result?

**No record merges them, and two records already declare the relation.**

- Distinct `doc_id` (PMC3851240 / PMC4018468), `doi` (10.1038/nmeth.2714 /
  10.1038/nmeth.2722) and `bibkey`. No shared `(doc_id, lines)` anchor.
  `build_bib.one_work_one_key_problems` has nothing to find.
- **`TECH-261`'s note already says it:** "Companion to the RGASP transcript
  assessment already cited as TECH-030 and TECH-031; same consortium,
  overlapping author list, so the two are not independent."
- **`TECH-271`'s note says it in passing:** "the transcript-level figures for
  the same consortium's assembly assessment are TECH-030".

That is the documented failure mode, twice over. The digest hides record notes
from writers, and a byline relation that lives in a note is unwritable by
construction, so the chapter was written from records whose notes knew the two
papers were one consortium and said so nowhere in the prose. Sorting
`TECH-261`'s note by `SCHEMA.md`'s three kinds:

- "same consortium, overlapping author list" is a **missing fact** (kind 1),
  anchorable in both documents' bylines at L3. **Promote it to a claim.**
  `AGENT-BRIEFS.md` 1423 says exactly this of the `CAN-120`/`CAN-121` pair.
- "so the two are not independent" is **this project's own judgement** (kind 3).
  It can never be a claim. The chapter either says it in the book's own voice
  and owns it, or does not say it.

Loose wording to watch, not a conflation: `TECH-296` and `TECH-300` say "the
RGASP assessment" and "that community assessment", and the prose at L999 and
L1078 says "a community assessment" then "**the** community assessment". The
definite article invites a reader to think one exercise has been named.

**Owed work, by id** (not done here; this pass amends metadata only). Per
PASS-04's own rule, close the loop by id and not by finding, since
`uncited_records.py` matches bibkeys and will report these clean:

1. A byline record on `steijger2013assessment` ↔ `engstrom2013systematic`,
   anchored to both L3 bylines — six shared names in the condensed form,
   seventeen in the full.
2. A byline record on the RGASP roster against the tools the assessments
   scored: Mortazavi and Wold on `trapnell2010transcript` (with PMC3851240 L88
   and L90 for the fact that Cufflinks was among the assessed protocols), Grant
   on `hayer2015benchmark`, Mason on `chhangawala2015impact`.
3. A byline record for CEL-026 ↔ `galarzamunoz2022il7raso` (Garcia-Blanco).
4. A byline record for Geuvadis ↔ GTEx ↔ `chen2016genetic` ↔ Kim-Hellmuth.
5. Personal bylines for `FND-256` and `FND-312`, read from their documents.
6. Resolve the `ren2026phac` / Xin Li candidate against both bylines.
7. Chapter-4 prose: a disclosure at the Engström/Steijger sites, alongside the
   Muller/Mehmood one already there.

---

## Part 4. Kind 2 — the five (six) records the repository already has right

The dispatch names five and says "verify each before concluding that". All
confirmed, **from the documents rather than from Crossref or memory**, and the
sixth, PFO-450, is the same fault.

**`bio_c5d1158a6fe7` (SCS-235, SCS-236, SCS-237, SCS-259, SCS-304).** Crossref
reports `given='McAndrew' family='Eamon'`, and the same inversion for all ten
authors. Two independent reads say the record is right:

1. **The inversion is uniform across all ten entries**, and the "given names" it
   produces — Fierville, Gautier-Isola, Arguel, Barrès, Lebrigand — are French
   surnames, not given names. One swapped name is a typo; ten is a systematic
   deposit error by the preprint server.
2. **The authors name themselves in their own reference list.** Reference 9 of
   this preprint reads "Lebrigand, K., Magnone, V., Barbry, P. & Waldmann, R."
   and reference 12 "Lebrigand, K. et al." (L39). Lebrigand and Barbry are the
   surnames, written that way by the people they belong to.

The corpus `meta.json` string, `"McAndrew Eamon; Fierville Morgane; … Barbry
Pascal; Lebrigand Kevin"`, is **not** independent evidence: it is the same
given-first rendering Crossref's fields produce, so it is consistent with the
record but does not confirm it. The two reads above are what settle it.

Crossref is wrong; `McAndrew, E.; … Barbry, P.; Lebrigand, K.` is right.
**5 of 5 confirmed, no change.**

**`PMC5224939` (PFO-450).** Crossref reports `given='Scott' family='William
Roy'`. The document's byline at L3 reads "Scott William Roy" with L4 giving
"Department of Biology, San Francisco State University" — which, as written,
parses either way. **The document's own reference list settles it**: L78, L79
and L80 carry three self-citations, printed "Roy SW Hudson AJ Joseph J Yee J
Russell AG 2012 …", "Roy SW Irimia M 2008 …" and "Roy SW Irimia M 2014 …". The
author's own initialisation of himself is Roy, S. W. `Roy, S. W.` is right.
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
| Citation sites inspected | **30** for the six papers (ch04: 15, ch08: 5, ch10: 4, ch07: 2, ch02: 1, ch03: 1), plus the LRGASP sites in ch05/ch09 and the FND-256/FND-312 sites in ch01 |
| Independence / disclosure statements checked | **9**, by line: ch04 L1110 (Muller/Mehmood), ch04 L999+L1078 (the two assessments), ch04 L1072 (Hayer→Steijger), ch02 L1221–L1234 (IL7R association, reversal, non-replication), ch07 L1169 ("not two independent estimates"), ch07 L1187 ("the two cohorts overlap"), ch07 L1193 ("not one gradient measured twice"), ch08 L925 ("its own authors' earlier work"), ch09 L1567 ("a developer on its author line") |
| Undisclosed shared-author relations, confirmed on initials | **6** (4 in ch04, 1 in ch02, 1 RGASP↔LRGASP cross-chapter) |
| Shared-name relations needing a record but asserted nowhere in prose | **2** sets (Geuvadis↔GTEx↔chen2016↔Kim-Hellmuth; Alasoo↔alasoo2019↔kerimov2021) |
| Surname-only candidates checked and rejected | **50** (47 against the six Crossref personal lists, 3 against the RGASP rosters: `cho2014highresolution` ×2, `mehmood2019systematic` ×1) |
| Candidates unresolved | **1** (`ren2026phac` / Xin Li) |
| Co-cited sources untestable (blank, placeholder or corporate-only) | **29** |
| Records treating the two RGASP papers as one | **0** |
| Additional records with the same blindness, not in the dispatch's list | **2** (FND-256, FND-312) |

**The dispatch's own counts do not reconcile** and are corrected here. It says
22 RGASP records but lists 20 ids (TECH-030, TECH-031, TECH-261–274, TECH-292,
TECH-293, TECH-296, TECH-300); the file holds exactly those 20, six on
`steijger2013assessment` and fourteen on `engstrom2013systematic`. It says 31
consortium records; the listed ids total 30. It says 36 mismatches, which is
30 + 6 kind-2, so the kind-2 side is 6 and not 5 — PFO-450 is named in the
dispatch's own prose but not in its count of five.

## Provenance

- Crossref queried for 10 DOIs with the script's own generic User-Agent, no
  personal information sent; raw responses kept out of tree.
- Bylines read from `paperclip cat` on `PMC3851240`, `PMC4018468`,
  `PMC6634302`, `PMC3918453`, `PMC5224939`, `bio_c5d1158a6fe7`, `116823055`
  and `45445921`. The last two carry no author list, which is why their records'
  bylines are Crossref-derived.
- Every name relation in part 1 was computed on surname plus leading initials in
  both directions, with both strings printed; surname-only hits are listed as
  rejected rather than dropped.
- `research/*.yml` not edited. `chapters/*.qmd` not edited. `merge_blocks.py`
  not run. `resolve_metadata.py --write` not run. No git.
