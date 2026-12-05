# Block A corrections — decisions (PRO-001 to PRO-056, 46 records)

Deliverable: `research/reviews/ch11/corrections/A.yml`, one top-level `claims:`
list, 46 entries — **35 patches** (`id` plus changed keys, no `source`, no
`evidence`) and **11 whole records** (the ones whose `evidence` changed).
`research/11-transcript-to-protein.yml` was not edited.

Every corpus line was dumped whole, once, to its own file in
`.../scratchpad/corrA/` and read from there. 13 documents, 69 lines opened with
`cat --lines` and displayed in full.

**Two local truncations to disclose.** I piped my own view of two *already
dumped* files through a truncating filter: `head -c 3000` on the Magadi
`S24-3K|S24-2K|S24-PKE` grep output, and `cut -c1-900` on the Thivierge L49-L52
dump. Both files were on disk whole. Nothing in this deliverable rests on
either: the Magadi grep was used only to find which lines carry the protein
names, and every line it pointed at (L41, L42, L242) was then dumped and read
whole; the Thivierge L50 and L51 reporter detail that reached PRO-023's note was
re-read from the untruncated file. No *corpus read* and no gate output was piped
through `head`, `cut` or a truncating `sed`.

---

## 1. The review document is wrong about the label swap, and the records are right

**`CROSS-BLOCK.md`'s bullet list contradicts its own conclusion.** Its three
bullets read:

- seven exons = the newer `b` = the older `a` = the three-lysine form
- six exons = the newer `a` = the older `b` = the two-lysine form

The sentence directly under them reads: *"Anything reading the newer `a` ... as
the lysine-poorer form, has it backwards."* Those two statements cannot both
hold: the bullets make the newer `a` the two-lysine form, which is the
lysine-poorer one.

**The documents settle it, and they agree with the prose sentence, not the
bullets.** Four independent legs, all read whole:

| leg | what it says |
|---|---|
| `bio_ea2f2a326e66` L41, body text | "transcript isoforms named as Rps24a, Rps24b, and Rps24c encode protein isoforms S24-3K, S24-2K, and S24-PKE, respectively" |
| `bio_ea2f2a326e66` L42, figure legend | the same three-by-three pairing (corroboration only, not an anchor) |
| `bio_ea2f2a326e66` L242, body text | transcripts of 7, 6 and 5 exons were "designated as S24b, S24a, and S24c ... (we named these as *Rps24a*, *Rps24b*, and *Rps24c*)" |
| `120739376` L1, the 1994 abstract | S24a "lacks the entire exon V sequence (18 nt)" and is "missing a C-terminal lysine residue encoded by the other cDNA (S24b)" |

So: **7 exons = older `b` = newer `a` = three lysines; 6 exons = older `a` =
newer `b` = two lysines; 5 exons = `c` in both = PKE.** `CROSS-BLOCK.md` has the
two letters attached to the wrong exon counts; `A.md` and PRO-291 and PRO-296
have it right.

The brief itself is not wrong here: it says only that `a` and `b` swap and that
`c` is stable, which is true. It is `CROSS-BLOCK.md`'s bullet list that is
inverted.

**This changes nothing about the fix and everything about how it was reached.**
Under either reading PRO-052's claim was inverted. But a corrections agent that
had taken the bullet list literally would have concluded the claim was already
correct and left it. PRO-052 now reads a → three-lysine, b → two-lysine, c →
PKE, anchored on L41, and its note names L42, PRO-291 and PRO-296 as the four
agreeing readings so the next pass does not have to re-derive it.

`CROSS-BLOCK.md` should be corrected at the bullet list.

## 2. PRO-045 — scoped to its arm and its tissue, not reconciled

Per `CROSS-BLOCK.md`'s own correction, this was treated as tissue and assay
stratification and **not** as a file-internal contradiction.

Read: `PMC12207440` L17, L20, L21. L20 opens the fragment-analysis arm on "ten
selected lung cancer cell lines from the CCLE database", separates by capillary
electrophoresis, and reports three of eight combinations, the 18 bp exon absent
throughout and the 3 bp exon always with the 22 bp. L17 is the separate RNA-seq
arm over 135 NSCLC lines.

The claim now carries the arm, the method and the ten lines, and "never used" is
gone. The note states the stratification across PRO-044 (one of 135 lung lines),
PRO-287 (absent across 51 breast lines) and PRO-288 (abundant in prostate
tissue), says in terms that no chapter sentence may assert the form does not
exist, and points at PRO-287's note as the model. It does **not** frame any of
this as a disagreement between sources.

Note for the matrix pass: the brief says L17 "detects a fourth". L17 detects a
fourth **junction**; L20 counts **isoforms**. Those are different units and the
claim does not mix them.

---

## 3. Every record changed, and what was verified first

All 46 records carry a tier. **A.md's claim that no record in block A has one
was checked and is correct**: `grep -c tier` over the raw YAML of PRO-001 to
PRO-056 returns 0, and only 10 of the 46 carry a `note:` at all (PRO-034,
PRO-048 to PRO-056). Nothing was overwritten. Each of those 10 existing notes is
carried forward verbatim inside the new note, because a patch's `note:` replaces
the whole field.

### Claims rewritten (24)

| id | what changed | read first |
|---|---|---|
| PRO-002 | kind-3 clause removed ("a property of what is annotated") | PMC12047184 L15, L63-L65 |
| PRO-005 | the comparison is with the authors' **own** GENCODE analysis; quote widened to reach "our" | L15, L58, L59, L60 |
| PRO-021 | "strongest single element" → greatest **implied** influence; coefficients, not per-element measurements | PMC3847777 L7 |
| PRO-022 | "alternative" restored as the subject; the ground (correlated rates) stated | PMC3847777 L7 |
| PRO-023 | mouse *Pten*, mouse cells, "longer" not longest, the three half-lives | PMC6212768 L6, L13, L14, L49-L54 |
| PRO-025 | kind-3 opener removed; system, dose, duration, recovery window added | PMC5995920 L7, L15 |
| PRO-026 | "preferentially" restored to the binding, off the motifs' location | PMC5995920 L7 |
| PRO-030 | input list added; the human arm is glia and glioma alone | PMC7156646 L10, L21, L22 |
| PRO-031 | denominators added (363/856 human, 179/471 mouse) | PMC7156646 L10, L34-L37 |
| PRO-032 | enrichment re-attached to orthologous cassette exons and to one comparison | PMC7156646 L10 |
| PRO-035 | the ~20 % denominator named inside the claim | PMC10713452 L21 |
| PRO-036 | "read end to end" → the paper's log2 RPKM floor of 7 | PMC10713452 L21 |
| PRO-037 | claim restated as the observation; kind-3 "load-bearing" removed; **quote re-pointed** | PMC10713452 L14, L21 |
| PRO-038 | two explanations, not one; L38's measurement reason added | PMC10713452 L38, L39 |
| PRO-041 | narrowed to what L39 carries: the exons' position in the gene | PMC11162997 L39 |
| PRO-044 | panel named, 2 % floor named, junctions named | PMC12207440 L17 |
| PRO-045 | see §2 | PMC12207440 L17, L20, L21 |
| PRO-047 | 1 bp is a claimed advantage; the 3 bp the paper actually struggled with added | PMC12207440 L21, L29 |
| PRO-049 | tagged ectopic constructs, U87MG, the antibody limitation, the time points | bio_0dd5ca6372bc L39, L40, L42, L49 |
| PRO-050 | overexpression not a splice shift; kind-3 clause removed; the fold-changes and the phenotype added | bio_0dd5ca6372bc L42, L44, L49 |
| PRO-052 | see §1 | bio_ea2f2a326e66 L41, L42, L242; 120739376 L1 |
| PRO-053 | the authors' hedge "essentially" restored | bio_ea2f2a326e66 L242 |
| PRO-054 | one database as example, certain exons only, plus the cross-species point | bio_ea2f2a326e66 L242 |
| PRO-056 | ddPCR; L41's distribution and L75's material stated separately; "the solid organs" removed | bio_ea2f2a326e66 L41, L75 |

Of the 46, **13 are patches that rewrite a claim** (PRO-002, 021, 022, 026, 032,
035, 036, 041, 044, 045, 052, 053, 054), **11 are whole records** (below), and
**22 are note-only patches** that add a tier and the declarations and change no
claim: PRO-001, 003, 004, 010, 011, 012, 013, 014, 015, 016, 020, 024, 027, 033,
034, 040, 042, 043, 046, 048, 051, 055.

### Evidence widened (11 whole records)

PRO-005 (quote), PRO-023 → `L6,L14,L53`, PRO-025 → `L7,L15`, PRO-030 →
`L10,L22`, PRO-031 → `L10,L37`, PRO-037 (quote), PRO-038 → `L38,L39`, PRO-047 →
`L21,L29`, PRO-049 → `L40,L42,L49`, PRO-050 → `L42,L44,L49`, PRO-056 →
`L41,L75`. Each widening exists so a fact the claim now states is citable rather
than stranded in a note.

### Shared anchors

57 pairs across 12 lines, of which 54 were undeclared — the count in the brief
is right. Every quote was located byte-exact by offset in the dumped line text,
independently of `verify_claims.py`, and **every pair's spans are disjoint**, so
all 57 are legitimate and the work was declaration only. My side is declared on
all 46; the other blocks' records were not touched.

Cross-block, named from my side and left alone on theirs:
`bio_ea2f2a326e66` L242 (my PRO-053/054/055 with PRO-291/292/293) and L41 (my
PRO-052/056 with PRO-057).

**Two new sharings this pass creates, both declared:** `PMC7156646` L22
(PRO-030 with PRO-164) and `bio_0dd5ca6372bc` L42 (PRO-049 with PRO-050). Both
arise from widening; in each the two records' quotes sit on different lines, so
nothing is double counted. The before/after `shared anchor` lists were diffed to
find them.

### Evidence relations declared

- PRO-005 ← PRO-386 (the long-read proteome's byline shares this paper's last
  author); plus L60, which says the pipeline was the same authors' own.
- PRO-051 ← PRO-302 (same proposal, same laboratory, four years earlier), and
  PRO-048 to PRO-051 placed in the one hypoxia strand with PRO-302/304/307/308/
  316/317.
- PRO-040 to PRO-043 and PRO-044 to PRO-047 declared as one group, on both
  sides, from the bylines I read at L3 of each paper. Both sides are in block A,
  so this one was mine to close.

---

## 4. Flagged items left alone, and why

- **Bin Tian across PMC5995920 and PMC12207440.** Recorded as an open question
  in the notes of PRO-025 to PRO-027 and PRO-044 to PRO-047, **not** promoted.
  It is a surname-plus-initial match beside two different affiliation blocks
  (Rutgers; Wistar), which is this project's inference and SCHEMA kind 3. The
  note says so.
- **PRO-056's liver.** L41 names liver among the tissues where form c leads;
  the methods at L75 list no liver sample for either species. Left as an open
  question in the note, per `A.md`: a tissue missing from a methods list is not
  evidence it was not assayed.
- **PRO-011's prior art** (leaky scanning below 30 nt is Kozak's, cited at L11).
  Recorded in the note and flagged as promotable at L11. Not promoted: this pass
  was not asked to add records, and a new id needs its own source and quote.
- **PRO-002's and PRO-034's internal discrepancies** (35,082 vs 35,083; protein
  groups vs unique proteins). Both records are correctly anchored on the lines
  they cite; the discrepancy is each paper's own. Recorded as kind-1 notes, no
  claim figure touched.
- **PRO-218/PRO-352 and PRO-158/PRO-385**, the two real duplicates in
  `CROSS-BLOCK.md`. Outside PRO-001 to PRO-056; untouched.
- **PRO-164's note says "Same laboratory as PRO-030 to PRO-032" when it is the
  same paper** (both cite PMC7156646). That is the defect `CROSS-BLOCK.md` names
  in §4. It is block C's record, so it is reported and not edited.
- **`ALLOCATION.md` has `magadi2025rps24` on the preprint-only list** while
  `references.bib` emits `@article` with `journal = {Brain}`. `A.md` establishes
  this; it is a registry file, not a record, and outside this deliverable.
- **The Floor & Doudna dispute at PMC4965872 L12** — that paper reached the
  opposite ordering of 5′ against 3′ UTR influence, and Wang and colleagues
  dispute its method. No record in block A holds it, the chapter will put the two
  results side by side, and the brief asked for one `claims:` list, so it is
  reported here as a `leads` candidate rather than written.

---

## 5. Where the brief or the review is itself wrong

1. **`CROSS-BLOCK.md`'s label-swap bullet list is inverted** against its own
   following sentence and against three documents. §1. The brief repeats the
   bullet list, so a literal reading of the brief would have left PRO-052
   inverted.
2. **The brief's "RNA-seq arm ... detects a fourth"** is a fourth *junction*
   (L17), not a fourth isoform (L20). Different units; the claim keeps them
   apart.
3. **Everything else in the brief that I checked held.** 46 records, 46
   genuinely untiered, 54 undeclared pairs all legitimate and all spans disjoint,
   the one line carrying six records with twelve of fifteen pairs undeclared, and
   the four honest "abstract and introduction only" tiers (PRO-010 to PRO-013) —
   each confirmed independently before being acted on.

---

## 5a. A second review round caught nine more defects of its own

A review of the first draft of this deliverable found nine things the gates
cannot see, and all nine were checked against the lines before being fixed:

- **A note was wrong about a byline I had myself transcribed.** The TIAN note,
  on seven records, said Bin Tian "stands fourth" at PMC12207440 L3. My own
  transcription two sentences later has him second. Corrected.
- **PARK_GROUP called Nam "the first author".** Nam is first on the 2025 byline
  and second on the 2024 one. The note now names the position on each list.
- **"The 2025 work extends the splicing database the 2024 work reports" was
  false twice over, and was `A.md`'s characterisation rather than mine.**
  `paperclip grep -nE "AS-CMC|AS_CMC|as-cmc"` inside PMC12207440 returns no
  matches, and PMC11162997 L14 and L17 say the database was developed in earlier
  work (its ref 14) rather than reported there. The clause is gone from
  PARK_GROUP and NAM_GROUP.
- **KERRY_STRAND forbade treating PRO-307, PRO-308, PRO-316 and PRO-317 as
  separate voices without my having opened any of them.** I looked up their
  source fields: PRO-302, 304, 307, 316 and 317 all cite PMC7025504, bibkey
  `brumwell2020rps12splicing`, which is checkable. PRO-308 cites a different
  document I never opened and is now named as unchecked.
- **PRO-022 had turned "highly correlated" into "closely matching rates".**
  Those are not the same, and PRO-020 on the same line reports the distal
  isoforms differing slightly but significantly. Restored to correlation.
- **PRO-047 was still a wrong-arm defect.** L29's single-base-pair advantage is
  claimed for fragment analysis *against isoform-specific PCR*; L21's difficulty
  belongs to the qPCR arm, and the authors report overcoming it with primers
  they designed and validated by Sanger sequencing. The claim had set the two
  arms against each other as if one method.
- **PRO-044 applied the 2 per cent floor to all four junctions.** L17 states it
  inside the parenthesis carrying the 89 and the 66 per cent, and states no
  floor for the other three.
- **PRO-056 bound L41's distribution to a mouse panel.** L41 attaches no species
  to that sentence, and the inference created a contradiction of its own, since
  L41 names liver and L75's mouse list does not. The claim now states each line's
  content without welding them.
- **PRO-031 asserted that the 40 per cent derives from 363/856 and 179/471.** No
  line says so. The claim now reports the abstract's figure and L37's counts
  without arithmetic between them.

Four words were also taken out as coming from a caption or from memory rather
than from a cited line: "mouse mammary" for NMuMG (L14 attaches that phrase to
the MEFs, not to NMuMG), "fibroblasts" for NIH3T3 (L15 says "mouse NIH3T3
cells"), "glioblastoma" for U87MG (only the L39 figure caption says it), and
"matched"/"same six cell lines" for the RNA comparison in PRO-035 (L21 says
"quantitative RNA-seq data").

PRO-036 now names PRO-037 back, so the restriction and the unconditioned
statement of the same equality are declared from both sides.

## 6. Gates

On the block file `A.yml`:

| gate | result |
|---|---|
| `verify_claims.py` | 11 claims checked, **0 problems**; 35 patches skipped as note-only |
| `check_claim_echo.py` | 46 claims, **0 reusing a stored quote at 8 words** |
| `check_claim_digits.py` | 6 claims with a number, **0 off their cited lines** |
| `merge_blocks.py --dry-run` | 46 replaced, **0 problems** |

Merged onto a scratch copy of the research file and re-run, which is what
exercises the 35 patched claims that have no `source` of their own:

| gate | result |
|---|---|
| `verify_claims.py` (316 records) | **0 problems** |
| `check_claim_echo.py` (316 records) | **0 reusing a stored quote at 8 words** |
| `check_claim_digits.py --ids` (my 46) | 19 claims with a number, **0 off their cited lines** |

`merge_blocks.py` rebuilds `references.bib` on a real merge. The repository copy
was checksummed before and after and is byte-identical; it was backed up first
in case it were not.

## 7. Contamination check, and the residue left

Six-word shingles over **every field this pass changed**, against three separate
corpora: the 102 corpus lines I dumped, all 316 stored audit quotes in chapter
11, and `A.md` + `SUMMARY.md` + `CROSS-BLOCK.md`.

**The first draft failed it: 187 shared runs, 22 of them in `claim` fields.** I
had been tracking `A.md`'s sentence shapes rather than writing from the lines —
PRO-034's note reproduced 25 words of the report and 14 of the source's methods
sentence, PRO-052's note lifted PRO-291's and PRO-294's notes nearly whole, and
PRO-022's, PRO-030's, PRO-049's, PRO-054's and PRO-056's claims carried reviewer
or source phrasing. Every explanatory sentence was then rewritten from the
dumped lines. Second pass: **78 runs, none in any `claim` field.**

What is left, and why each kind stays:

- **tier strings** — `AGENT-BRIEFS.md` names these as legitimate residue, and
  the project's tier vocabulary is meant to be shared.
- **record id runs** (`PRO-302, PRO-304, PRO-307 ...`) and **numbers**
  (`17,717`, `79.2 per cent`, `4, 8, 12 and 24`) — both named as legitimate.
- **two bylines**, transcribed as read from L3 of PMC11162997 and PMC12207440.
  The names *are* the evidence for the group claim, and restating a byline would
  destroy it. Each is introduced as a transcription ("L3 of ... reads").
- **verbatim quotation of each record's own superseded claim**, where a note has
  to say what was removed. That is this project's prior prose, not any source's;
  it matches the report only because `A.md` quotes the same sentences.

Also run, as `AGENT-BRIEFS.md` asks:

- **Word-diff of all 24 rewritten claims** against their previous text. One real
  catch: PRO-005's first draft said the long-read re-run "reproduced the trends",
  where L15 says "similar trends". Softened to "showed trends similar to". No
  dropped words elsewhere; no claim lost a number (`merge_blocks.py` reports
  `lost []` for all 46).
- **Every document-and-line label in my output diffed against the reads I
  actually made.** 98 label assertions across the 46 records, resolving to 69
  distinct lines, every one of which I dumped with `cat --lines` and displayed.
  The three `paperclip grep` output files in my scratch directory were
  **excluded** from the read set for this test, because a grep hit is not a line
  I looked at; the diff passes without them. Zero exceptions.
- Scanned for lost spaces at string joins (full stop followed immediately by a
  capital): none.
