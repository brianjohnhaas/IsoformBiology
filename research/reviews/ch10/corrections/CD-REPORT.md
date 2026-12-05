# Corrections pass on chapter 10, blocks C and D

Records VAR-161 to VAR-219 and VAR-221 to VAR-274, 113 of them, 30 flagged by the
two reviewers. Output: `research/reviews/ch10/corrections/CD.yml`, one top-level
`claims:` list plus three `leads:` entries. `research/10-variants-qtl.yml` was not
touched.

48 existing records changed (30 whole records, 18 note-only or topic-only
patches), 5 records added, 3 leads added. Merge dry-run: 0 problems.

---

## 1. Read this first: the review's record count is wrong, and I did not make the edit

**`C.md` section 2 says `aguet2019gtex` sits on five records, all in this block.
It sits on ten.** VAR-161, VAR-162, VAR-184, VAR-194 and VAR-195 here, and
**VAR-004, VAR-006, VAR-007, VAR-008 and VAR-024 in block A**. The research
file's own `leads` section already says so, in the entry headed "GTEx v8
PUBLISHED VERSION FOUND": "Ten records in the merged file will cite GTEx v8, five
existing and five new." My dispatch inherited the count of five.

I made the change, measured it, and then took it out again. `check_bibkeys` over
all twelve research files, with this block merged onto a scratch copy, reported
exactly one conflict while my five carried the journal DOI:

```
  [bibkey] one key, 2 DOIs: aguet2019gtex
           dois: 10.1101/787903, 10.1126/science.aaz1776
```

**Block A's corrections pass declined the same edit, deliberately.**
`A.yml` carries VAR-004, VAR-006, VAR-007, VAR-008 and VAR-024 as whole records
with `doi: 10.1101/787903`, and `A-REPORT.md` says they "keep the GTEx preprint
DOI, as `ALLOCATION.md` requires" and that "No DOI was changed anywhere in this
pass." So the conflict survives either merge order, and the end state would be
two `references.bib` entries and two reference numbers for one work, which is
the defect `check_bibkeys` exists to prevent. Changing my half and reporting it
would have left the repository one merge away from that with no prospect of the
other half arriving. **So the five keep the preprint DOI and each note now says
why**, naming the published record, the SCHEMA rule that is not being applied and
this report.

**On the merits I think block A's reading of `ALLOCATION.md` is wrong, and the
edit should be made on all ten.** That document does not require the preprint
DOI. It lists `aguet2019gtex` among the sources that are preprint-only *as the
file currently stands*, and its separate notice on the key is descriptive: "GTEx
v8 is here only as the 2019 preprint, and chapter 10 rests a large share of its
argument on it". Its companion list, the fifteen sources "read in one version and
cited as another", is the group SCHEMA's first editorial rule puts this work in:
cite the lines you read, record the journal DOI where one exists. The published
version is in the corpus and I verified it from `meta.json`: doc `18761881`,
`10.1126/science.aaz1776`, pmid 32913098, `pub_year` 2020, abstract-only, body
not held under `PMC7737656`. The file's own lead asks for the same thing, that
"references.bib should carry it under one bibkey shared across siblings".

**The edit, for whoever owns both blocks.** Three keys, on all ten records in one
pass, with `doc_id`, `lines`, `anchor`, `quote` and `preprint: true` untouched
because the preprint is still the text that was read:

```yaml
    doi: 10.1126/science.aaz1776
    journal: RESOLVE_FROM_DOI
    year: 2020
```

**TOPMed is a different case and is done.** `orchard2025crosscohort` sits on nine
records and all nine are mine, so the change is atomic from here. VAR-166,
VAR-167, VAR-185, VAR-191, VAR-192, VAR-197, VAR-198, VAR-199 and VAR-204 now
carry `10.1126/science.adx2989`, `journal: RESOLVE_FROM_DOI` and year 2026, with
`doc_id`, `lines` and `quote` unchanged. The published record is doc `186511701`,
verified from `meta.json`, abstract-only, `pub_year` 2026, and its abstract
carries no splicing counts, so the anchors stay on the preprint.

**Why `journal: RESOLVE_FROM_DOI` and not a journal name.** Neither published
record's `meta.json` carries a journal field; both hold title, DOI, PMID and
abstract only. `SCHEMA.md` is explicit that a field `meta.json` does not carry is
not to be written, so the placeholder goes in and `scripts/resolve_metadata.py
--check` then `--write` fills journal, author list and year authoritatively from
the DOI. **That run is a required follow-up for the nine**: until it happens,
`build_bib.py` emits `RESOLVE_FROM_DOI` as the journal on those nine records, and
their recorded author lists are still the preprint's.

---

## 2. Where a review is itself wrong

1. **`C.md` section 2, the bibkey count.** Five against ten; section 1 above.
   This is the most consequential of the five, because acting on the stated count
   produces the gate failure the same section warns about.
2. **`C.md` section 7 on VAR-166.** It places "six tissues and cell types" at
   L61. L61 is the genetically-inferred-ancestry paragraph and does not contain
   the figure; the phrase is in the discussion at **L94** (and in the abstract
   line L51). I cited L94. The rest of that item holds: L63 does carry the two
   ranges exactly.
3. **`D.md` section 4 on VAR-262 overreaches, and the note it calls wrong was
   closer to right.** L74 does state that the analysis returned heritability,
   mediated heritability and their ratio each with a standard error and a test
   against a no-heritability null. But the 19.2 and 11.8 at L36 are introduced
   with the word "Overall" and share that line with per-outcome estimates for
   five of the twelve cancers, so the plus-or-minus printed beside them is a
   summary across outcomes that the line never labels. Flipping the note to "the
   source says they are standard errors" would have let a writer attach a
   standard error to a pooled figure. The amended note records both halves. The
   cattle paper behind VAR-267, a different paper by different authors, shows
   why this matters: its L15 gives 69.2 per cent with one kind of uncertainty and
   its L45 the same 69.2 per cent with a different and much wider one.
4. **`D.md` section 4 on VAR-250 mis-describes L79.** It says L79 "carries only
   the no-type-I-inflation half". L79 carries the error-in-variables argument in
   full, including the independence condition on the prediction error, which is
   what the record's note said it carried. What is genuinely off-anchor is the
   power cost and the disagreement with the earlier paper; both are at **L12**,
   now cited. So the fix was a short anchor, not a wrong note.
5. **Neither reviewer intersected block C's documents with block D's**, and two
   real overlaps fall in the gap. The GTEx v8 byline carries **Farhad
   Hormozdiari**, who stands first on PMC6030458, the source behind VAR-227 to
   VAR-232; and **Matthew Stephens**, who is on PMC10864181 (VAR-246 to VAR-248,
   VAR-270) and on bio_26c83eb86c4f (VAR-240 to VAR-245). Neither bears on a
   claim I changed, and `D.md`'s negatives stay correct because they are scoped
   to the pairs actually compared — PMC6030458 against bio_26c83eb86c4f shares
   nobody, and PMC10599978 against PMC7276299 shares nobody. Recorded here so the
   promotion pass does not treat the GTEx records and the heritability-partition
   records as unrelated voices. The GTEx byline also carries **Alexis Battle**,
   shared with MAGE, which no record declares.
6. Everything else both reviewers reported and that I could check, held. In
   particular `C.md`'s central finding on VAR-200 is correct and understated, and
   `C.md`'s self-correction in its section 5 item 8 — that the Blueprint paper is
   a different 2016 paper from the keystone one and is held in full text — is
   right.

---

## 3. The five findings the dispatch named, and what I verified

### VAR-219 — the record bounded the chapter one way only
Read `PMC6459842` L38 to L40 whole. L40 continues past the 57 per cent:
extending the same model comparison to the 513 splicing QTLs that associate only
marginally with expression and do not overlap an expression QTL, the causal share
rises to 34 per cent and the reactive share falls to about 5 per cent, which the
authors read as causal splicing QTLs mostly having a moderate effect on
expression. The record already cited L39 and L40, so no re-anchoring was needed —
the second half of the cited line had simply not been recorded.
Changed: `claim` (both sets, with the reversal named), `topic` (was
"putting most splicing-expression links from expression to splicing"),
`figure_idea` (was a one-way funnel; now two bars for the two sets), `note` (adds
that a chapter sentence must name which set, and that no counts may be computed
from the 513 set's percentages, which is all L40 gives).

### VAR-200 — "two independently generated datasets" is wrong on authorship
Resolved the reference myself: `PMC7851174` L161 gives reference 27 as Chen,
*Cell* 2016, pmid 27863251, which is `PMC5119954`, held in full text. Its byline
at L3 carries **Diego Garrido-Martín** and **Roderic Guigo** — the names standing
first and last on `PMC7851174`'s own byline at L3. Its methods at L191 name
sQTLseekeR v2.0 and Cufflinks v2.2.1, against sQTLseekeR2 on the GTEx side, so
the note's software point was right as far as it went and silent on the part that
matters.
Changed: `claim` no longer calls the two datasets independently generated and no
longer resolves the lookup direction — L25 and the methods heading read as GTEx
pairs looked up in Blueprint, L87's sentence reads at least as naturally in
reverse, and the claim now states only that the two were compared. The claim also
now carries the averaging over three cell types, which is at L87 and was in a
note; `lines` widened to `L25,L87`, which makes a shared anchor with VAR-201,
declared on both. `topic` changed. The dependence conclusion is in the note and
marked as this project's reading. **The byline fact is promoted to its own record,
VAR-220**, anchored on `PMC5119954` L3 and L191.

### The undeclared, consortium-centred author cluster
I read every byline myself, from `content.lines` L2 or L3, and confirmed all eight
overlaps `C.md` lists, plus the two surname collisions it rejected:

| pair | shared, as the bylines print them | confirmed |
|---|---|---|
| GTEx v8 ↔ Garrido-Martín 2021 | Diego Garrido-Martín; Roderic Guigo / Guigó | yes |
| GTEx v8 ↔ LeafCutter | Alvaro N Barbeira; Hae Kyung Im | yes |
| GTEx v8 ↔ TOPMed | François Aguet; Kristin (G) Ardlie | yes |
| GTEx v8 ↔ MAGE | Alexis Battle | yes |
| GTEx v8 ↔ DeGorter | Stephen B Montgomery | yes |
| MAGE ↔ DeGorter | Rajiv C McCoy; Stephanie M Yan | yes |
| LeafCutter ↔ Fair 2024 | Yang I Li | yes, already declared at VAR-205 |
| Blueprint 2016 ↔ Garrido-Martín 2021 | Diego Garrido-Martín; Roderic Guigo | yes |

Rejected: GTEx's Xiao Li against TOPMed's Xingnan Li; TOPMed's Jiongming Wang
against Fair's Jingxin Wang. Note TOPMed also carries a Mingqiang Wang, so three
Wangs across the block and no overlap among them.

Only name strings and byline positions are stated in the claims. Affiliations
begin at L4 and no document maps an author to one, so the "same person" step is
this project's inference and every new record says so.

- **VAR-175** (and VAR-176, VAR-178 by note). `PMC7851174` L18 describes running
  sqtlseeker2-nf on GTEx V8 and comparing the output against the consortium's
  already-published splicing QTLs — not two pipelines run side by side. The claim
  is rewritten to say that, and the membership is in the note with the byline fact
  promoted to **VAR-275**. L59 and L27, which VAR-176 and VAR-178 rest on, carry
  the same relation, so both got the declaration as patches.
- **VAR-204**. L96 verified: the two-of-three figure, both expression-side
  percentages and both reverse-direction proportions are exactly as recorded.
  What was missing is that `PMC11875316` L3 carries Aguet and Ardlie; promoted to
  **VAR-276**, which also carries VAR-192's "who is speaking" point.
- **VAR-214 and VAR-215 against VAR-183 and VAR-187 to VAR-190**. `bio_523946b16c12`
  L2 carries McCoy and Yan from `PMC11291278` L3; promoted to **VAR-277**, and
  declared on VAR-213, VAR-214 and VAR-215. The notes file leans on VAR-215 and
  VAR-190 as two supports for one conclusion; they are not.

### VAR-189 — the stated absence is false
Read `PMC11291278` L11 and L49. L49 does end "Qualitatively similar patterns were
also apparent for sQTLs", but L11 — the line **VAR-187 already cites** — gives
1,657 splicing QTLs in a category it labels private to underrepresented
populations, stated beside 1,310 expression QTLs. So "the paper says only" is
false on a line this block was already using.
Changed: `claim`, `topic`, `lines` to `L11,L49`, `quote` re-sliced from L11,
`figure_idea`, `note`. I did **not** equate the abstract's 1,657 with the body's
European-unobserved category: the claim reports
the 1,657 as the paper's own summary figure, and the note records that the body
defines that category for expression QTLs only, that a within-document search with
both capitalisations finds the splicing figure at L11 and nowhere else, and that
the chapter may not present it as a breakdown by continental group. The L11 shared
anchor is declared on VAR-187 and VAR-189.

### The fourteen preprint DOIs
**Nine done** (TOPMed: VAR-166, VAR-167, VAR-185, VAR-191, VAR-192, VAR-197,
VAR-198, VAR-199, VAR-204). **Five not done** (GTEx: VAR-161, VAR-162, VAR-184,
VAR-194, VAR-195), because the key sits on ten records and block A holds the
other five and declined. Section 1 has the reasoning and the exact edit.

Not done as a blanket update in either case. `doc_id`, `lines` and `quote` are
untouched on all fourteen, so no quote needed re-slicing and `verify_claims.py`
re-reads all 35 non-patch records with 0 problems. The thousands-separator trap
the summary warns about bites only on re-anchoring to a published version, which
nothing here does. Confirmed by script that no `claim` or `topic` among the
fourteen contains a four-digit year, so the new `source.year` on the nine cannot
disagree with one.

**VAR-161's note additionally said the bioRxiv preprint is the only version of
the work in the corpus. That is false** — `18761881` is the published record,
and the research file's own lead has said so since it was written — and the note
now says so, and says where the published record is, on all five GTEx records.

---

## 4. Block D's named items

- **VAR-274, "a group unconnected to the one that built the method".** L55 is one
  results sentence and carries no authorship statement; L119 says the TWAS
  followed FUSION's own documentation with per-cell-type isoform prediction
  models, so the design was reproduced and not the isoTWAS program. The byline at
  L3 carries **Nicholas Mancuso** and **Steven Gazal**; I confirmed Gazal on
  PMC6030458 L3 and confirmed that no name on this byline appears on PMC10703692
  L3 or PMC12449480 L3 (Yoon Soo Chang against Yung-Han Chang, and Eun Young Kim
  against Minsoo Kim, are not matches). Claim rewritten to the design and the
  result, `lines` widened to `L55,L119`, byline promoted to **VAR-278** at medium
  confidence because VAR-253's list is Crossref-resolved and unverifiable in the
  corpus. VAR-264's note updated to match.
- **VAR-262, the note denying what its cited line says.** Section 2, item 3.
  Claim also corrected from a rounded 63 to the source's 62.7 per cent.
- **VAR-264, the `topic` calling it the second of its kind.** Patched to the
  first, matching claim and note.
- **VAR-224 and VAR-245, undercounted overlap.** VAR-224: three shared, Gusev,
  Price and O'Connor, read off PMC7276299 L3 and PMC6030458 L3. The note now also
  records that the Liu on `med_c1a89028787d` L2 is Shouye and the one on
  PMC10589627 L3 is Shuli, two people, which I checked at both lines. VAR-245: all
  six authors of PMC10864181 appear on bio_26c83eb86c4f's nine-name `meta.json`
  list, so Qian and Luo are shared too.
- **VAR-240, the note contradicting its own record.** Rewritten to record both
  readings — corpus `meta.json` says biorxiv, the record says medRxiv, the body
  has no server line — and to flip nothing.
- **VAR-250.** `lines` widened to `L12,L79,L90`.
- **VAR-255, VAR-272.** Claims corrected: VAR-255 now carries the condition on
  the first scenario that L39's own sentence states; VAR-272 drops the comparison
  with GTEx panel sizes, which is nowhere on L96, and gains the non-mediated
  result that is.
- **VAR-233, VAR-268, VAR-269.** Shared-anchor declarations written explicitly on
  the sides that lacked them. On the ruling `D.md` asks for: naming the other
  record by id is not the same as declaring a shared anchor, so I wrote both
  sides explicitly rather than relying on the cross-reference.
- **VAR-252, VAR-253, VAR-260, VAR-267.** Stale notes corrected.

---

## 5. Captions, handled with `leads` rather than anchors

Three `leads` entries, since `SCHEMA.md` bars a caption as a sole anchor:

1. `PMC8423625` L107, the extended-data legend that lists Leafcutter among the
   eQTL Catalogue's quantification methods and defers its junction QTLs. VAR-165's
   absence stays on the body enumeration at L61; the lead exists because a reader
   glancing at that figure will think the record wrong.
2. `PMC12381304` L38, the Fig. 3 legend's third split of the 677
   condition-specific genes. VAR-169 now carries the two body-line figures
   instead, from L12 and L42.
3. `/papers/PMC7851174/supplements/`, which renders readably and holds the
   per-tissue table behind the word "moderate" in VAR-175 and VAR-176. Not read on
   this pass.

---

## 6. Flagged items left alone, and why

| item | why |
|---|---|
| **the GTEx DOI, all ten records** | not changed. Block A declined its five, so changing mine would put two DOIs under one bibkey. Section 1 has the edit and the reasoning. |
| **VAR-012** | owes the other half of the `PMC7851174` L27 declaration. Block A's. VAR-178's side is already complete. |
| **VAR-009** | owes the other half of the `PMC9470536` L26 declaration. Block A's; written on VAR-170. |
| **VAR-140** | owes the other half of the `PMC6459842` L5 declaration. Block B's; written on VAR-216. |
| **VAR-184's 39.4 and 54.9** | `check_claim_digits` reports both off-anchor at L471-L472. Finding the line that carries the range means reading the GTEx supplement, which this pass did not do. Record otherwise metadata-only. |
| **VAR-161's "8"** | the digits check flags the `v8` version label. Not a figure. Same noise on several pre-existing claims. |
| **VAR-248** | `D.md` says keep it flagged and the note already does what the brief asks. Nothing to change. |
| **VAR-186, VAR-182, VAR-211, VAR-213, VAR-194's 49 tissues** | `C.md` section 7 off-anchor figures on records graded `ok`. I fixed the two where the carrying line was identifiable in one read — VAR-194 (`L320`) and VAR-166 (`L94`) — and VAR-185 (`L98`). The rest need a line hunt per record and are listed here for a follow-up. |
| **VAR-190** | "did not differ significantly" asserts a test the line does not describe. A real defect, but it needs the claim rewritten against PMC11291278's own wording and `C.md` graded it `ok`; left for the note audit, with the dependence on VAR-215 now declared. |
| **VAR-193, VAR-202, VAR-206, VAR-209, VAR-212, VAR-177, VAR-181, VAR-205** | `C.md` section 6 and 7 items that are promotions, not corrections: a fact that exists in the source and needs its own record. `RESUME.md` sequences the promotion pass after this one. |
| **every tier string in the block** | not re-checked against the sources. Both reviewers did check them and both found no mismatch, and nothing I read contradicted that, but this is their finding and not mine. |

---

## 7. Checks run

| check | result |
|---|---|
| `verify_claims.py` on the block | 35 claims checked, **0 problems**, 18 note-only patches skipped |
| `check_claim_echo.py` | 53 claims, **0** reusing a stored quote at 8 words |
| `check_claim_digits.py` | 2 hits, both pre-existing: VAR-161's is the `8` of "GTEx v8", a release label and not a measurement; VAR-184's is a range this pass could not locate. One hit I introduced and removed, VAR-220's `2.2`: the Cufflinks version at `PMC5119954` L191 is bracketed as `(v2.2.1.)` and does not resolve under the check, so the claim names the tool and the note carries the version. |
| `check_stale_notes.py` on the block | **0** |
| `merge_blocks.py --dry-run` | width 105, round-trip differs on 0 lines, 5 added, 48 replaced, **0 problems** |
| merged onto a scratch copy, then `check_stale_notes.py` there | 2 hits, VAR-314 and VAR-449, both out of block and both present in the base before this pass. The base had **three**; the third was VAR-272, which this pass fixed. |
| `check_bibkeys` over all twelve files with the scratch merge | **0 conflicts.** 1146 distinct sources, every DOI one key and every key one DOI. With my GTEx five re-pointed it was 1, which is why they are not. |

Two things caught by reading rather than by a gate. A late edit to VAR-200's
claim replaced a relative pronoun and left the sentence ungrammatical; every
rewritten claim was then read back as a sentence, and that was the only one. And
VAR-220's claim had said that sQTLseekeR v2.0 and Cufflinks are "direct
predecessors of the software used on the other side", which is false of Cufflinks:
`PMC7851174` L59 names RSEM on that side and L87 says the two studies' transcript
quantification software differed. Only the caller is a lineage. The claim now
names the two tools and the lineage reading sits in the note as this project's.

**Quote offsets, computed rather than assumed.** Every shared-anchor declaration
in this block asserts that two quotes do not overlap, so I located each quote in
its line by character offset instead of taking disjointness on trust. All six
pairs are clean: `PMC11291278` L11, VAR-187 at 547-702 against VAR-189 at
1043-1142; `PMC10589627` L48, VAR-268 at 226-308 against VAR-269 at 417-507;
`med_c1a89028787d` L46, VAR-233 at 191-279 with VAR-237's quote drawn from L44;
`PMC6459842` L5, VAR-140 at 472-628 with VAR-216's drawn from L34; `PMC7851174`
L87, VAR-201 at 254-370 with VAR-200's drawn from L25; `PMC9470536` L26, VAR-009
at 1239-1360 with VAR-170's drawn from L24. The offsets are written into the
notes so the next reader does not have to redo it.

**A method slip to disclose.** I piped two `paperclip grep` results through
`cut -c`, which the brief forbids, while locating the lines that carry "six
tissues and cell types" and the whole-blood sample count in `PMC11875316`. Both
became anchors on VAR-166 and VAR-185 off truncated reads. I re-read L94 and L98
whole afterwards; both carry what the records now say, L94 the count of tissues
and cell types and L98 the 6,454 samples, so neither anchor was wrong. One piece
of wording was: the note had called L94 "the discussion", which the truncated read
did not establish, and it now says a summary paragraph. No other anchor in this
block rests on a truncated read.

**Four things stated as mine that were not, until I checked them.** The first
draft of this block reported, in records and leads, a search result and a file
listing that reviewer C had done and I had not. Each is now mine:
the within-document search of `PMC8423625` for intron excision and for Leafcutter,
with every capitalisation spelled out rather than left to `-i`, returns L107 and
nothing else, so VAR-165's absence holds in the body; `PMC8423625` L107 was read
and says what the lead now quotes it as saying; the search of `PMC11291278` for
1,657 returns L11 only; and `/papers/PMC7851174/supplements/` was listed and the
Supplementary Data 7 rendering opened, one table of 49 rows and seven columns,
which is what VAR-175's note and the third lead now describe.

### Six-word shingle, every field changed

Shingled each changed `claim`, `topic`, `note` and `figure_idea` at six words
against (a) the 54 source line ranges opened on this pass, saved to disk, (b)
every stored audit quote in the chapter file and in this block, and (c) `C.md`
and `D.md`, discounting tier strings, schema boilerplate and each record's own
previous text.

**The first run found 326 shared spans across 39 records, and most were real.**
The pattern was the one the brief warns about: writing a fix beside a reviewer's
"source says" sentence reproduces the reviewer's construction even when the fact
was checked at the line. Examples that were in **claims**, not just notes:
VAR-167 had reproduced `C.md`'s "the number of genes with a QTL barely moved ...
while the number of distinct signals rose by about 9 per cent"; VAR-171 its "the
twofold gap is a property of one stringent threshold rather than of the two
tests"; VAR-173 its "then lists four individual values of which the lowest is";
VAR-214 its "a replication estimate reflect power rather than biology"; VAR-219
its "which the authors read as most causal splicing QTLs having only a moderate
effect on expression"; VAR-175 its "comparing the result against the splicing
QTLs the GTEx Consortium had already published". Notes carried more, including
VAR-267 and VAR-274 almost sentence for sentence.

All 39 were reworked from the saved lines. The run, re-run after the revert and over the full 54 ranges, now reports
**five** spans in two records: `"and are kept out of the"` in VAR-162's note,
which is six function words, and four overlapping windows of
`"CD14+ monocytes, CD16+ neutrophils and naive CD4+ T cells"` in VAR-200's claim,
which is the source's own list of three cell types and is the kind of residue the
brief calls legitimate. An earlier draft had paraphrased those names as "naive
helper T cells", which is not what the paper calls them; the source's terms are
restored.

Residue I left deliberately: numbers and number-plus-unit runs; record ids and
document ids; DOIs; `tier:` strings and `preprint: true`; the boilerplate
`SCHEMA.md` asks for; gene, software, cell-type and population names
(`sQTLseekeR`, `Cufflinks`, `LeafCutter`, `QKI`, `RBM6`, `SNRNP70`, `Altrans`,
`FUSION`, the three Blueprint cell types, `East Asian lung adenocarcinoma`); and
the names on the bylines, which are the subject of five of these records. One
quotation of a record's own earlier wrong wording survives on purpose, in
VAR-161's and VAR-274's notes, because saying what a note used to claim is how a
later reader knows not to reinstate it.

### Word-diff, every claim rewritten

18 claims were rewritten and each was word-diffed against its previous text; the
diff is at `claim-worddiff.txt` in this pass's scratch directory. Deletions were
all intended, and there are exactly three: VAR-214 loses `599`, which is
off-anchor at L54 and which VAR-213 carries; VAR-262 loses `63` for the source's
`62.7`; VAR-272 loses `11` with the GTEx comparison clause. `merge_blocks.py`
prints the same per-record gains and losses and they match. One unintended loss
was caught this way and put back: an intermediate draft of VAR-173 had replaced
"Storey's pi1" with "Storey's estimator", which dropped the name of the statistic
and showed up in the ledger as a lost `1`.

---

## 8. Five records added

Promoted on the precedent of DRG-148 in chapter 12, whose note says it plainly:
the quote is a byline, which is unusual but is the right anchor, because the claim
is about who wrote the paper. Each claim states name strings and byline positions
only; each note marks the one-name-one-person step as this project's inference,
names what the record licenses the chapter to say, and names what it forbids.

| id | source | anchor | what it anchors |
|---|---|---|---|
| VAR-220 | PMC5119954 (*Cell* 2016, new bibkey `chen2016genetic`) | L3,L191 | the Blueprint byline behind VAR-200, and its splicing-QTL caller and isoform quantifier |
| VAR-275 | bio_f292f4666c1a | L2,L104 | the GTEx v8 byline behind VAR-175, VAR-176 and VAR-178 |
| VAR-276 | PMC11875316 | L3 | the TOPMed byline behind VAR-192 and VAR-204 |
| VAR-277 | bio_523946b16c12 | L2 | the DeGorter byline behind VAR-213 to VAR-215 |
| VAR-278 | PMC13107204 | L3 | the lung-TWAS byline behind VAR-264 and VAR-274 |

VAR-220 is the only one needing new bibliographic metadata; it came from that
document's `meta.json` (DOI, title, journal *Cell*, `pub_year` 2016, 76-author
list), `metadata_source: paperclip meta.json`, and its DOI is on no other record
in the book. All five anchor lines were unused before this pass, so none creates a
shared anchor. Ids VAR-220 and VAR-275 to VAR-278 were free in the base file and
sit in the gaps inside and immediately after this block.

## 9. Follow-ups this pass could not close

1. **The GTEx DOI, on all ten records in one pass.** Needs whoever owns both
   this block and block A, and a ruling on `ALLOCATION.md`, which block A read as
   forbidding the change and I read as describing the status quo. Section 1.
2. `scripts/resolve_metadata.py --check` then `--write`, for the nine TOPMed
   records now carrying `journal: RESOLVE_FROM_DOI` and preprint-resolved author
   lists.
3. VAR-012, VAR-009 and VAR-140 owe the other half of three anchor declarations.
4. VAR-184's 39.4-to-54.9 range, and the off-anchor figures on VAR-186, VAR-182,
   VAR-211 and VAR-213.
5. VAR-190's claim asserts a significance test its line does not describe.
6. The GTEx-centred cluster's two cross-block edges, Hormozdiari and Stephens,
   and the Battle edge to MAGE: none is declared on any record.
7. Whether DeGorter 2023 has a journal version is still open; one route returned
   nothing and that is not absence.
8. `ALLOCATION.md` needs updating for `orchard2025crosscohort`: it now belongs in
   the list of sources read in one version and cited as another, not wherever it
   currently sits. If the GTEx edit is made, `aguet2019gtex` moves out of the
   preprint-only list into the same one, and the separate notice on it needs
   rewriting.
