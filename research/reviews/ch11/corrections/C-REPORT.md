# Block C corrections: decisions and what was verified first

Corrections agent, block C (PRO-138 to PRO-184, 46 records; PRO-160 does not
exist). Worklist: `research/reviews/ch11/C.md`. Output:
`research/reviews/ch11/corrections/C.yml`, 27 entries — 4 whole records and 23
patches. `research/11-transcript-to-protein.yml` was not edited.

Every corpus line this report or the corrections rest on was dumped whole to its
own file, once, under my block subdirectory, and read from there. No corpus read
was piped through `head`, `cut` or a truncating `sed`.

**One truncation to disclose, on a local display rather than a corpus read.**
When displaying twelve already-dumped files in one go I piped the *display*
through `cut -c1-520`. The dumps themselves were whole, but three of the lines
are longer than that and a figure I needed could have sat past the cut:
PMC7156646 L30, PMC11014633 L50 and PMC6114036 L118. I re-read all three whole
from the same dumps before writing anything that rests on them, and all three
held — L30 carries 29,447 and the 56-80 per cent beyond the cut, which is
exactly the kind of figure this project has lost to a `cut` before. Nothing in
this report or in `C.yml` rests on a truncated view.

## 1. The two-revisions problem: verified, then acted on

**The reviewer's chain holds, and I rebuilt it from the corpus before touching
anything.**

- `bio_68c4bad06c08` meta.json: title "SaTAnn quantifies translation on the
  functionally heterogeneous transcriptome", `doi 10.1101/608794`,
  `pub_date 2019-04-13`, abstract repository link `lcalviell/SaTAnn`.
- `bio_0a6fb81b6bfc` meta.json: title "Quantification of translation uncovers
  the functions of the alternative transcriptome", the **same**
  `doi 10.1101/608794`, the **same** `pub_date 2019-04-13`, abstract repository
  link `lcalviell/ORFquant`.
- **Neither meta.json carries a version field.** I looked. The metadata cannot
  order them, exactly as the review says.
- `20285955` meta.json and L1: title identical to the retitled preprint's,
  `doi 10.1038/s41594-020-0450-4`, `pmid 32601440`, `pub_year 2020`,
  `text_access abstract_only`, abstract names ORFquant. That is the exact DOI
  all three records cite.
- `PMC7156646` L124, read whole: reference 38 cites the retitled title as
  bioRxiv 608794, preprint at 10.1101/608794 (2019).
- `PMC11155197` L119, read whole: reference 23 cites the same title as Nat
  Struct Mol Biol 2020; 27: 717-25, 32601440.

So the retitled copy converges on the version of record and the SaTAnn-titled
copy does not. **That is an inference from converging titles plus two citation
entries, not a version stamp**, and each re-pointed record now says so in its
note rather than asserting a revision order the corpus does not stamp.

**What I did.** PRO-169, PRO-171 and PRO-177 are re-pointed to
`bio_0a6fb81b6bfc` as whole records: `doc_id`, `title`, `lines`, `anchor`,
`quote`, `claim` and `note` all changed; `doi`, `bibkey`,
`journal`, `year`, `preprint: true` and `metadata_source` kept. No other record
or chapter cites either Calviello document — I grepped all twelve research files
for both doc ids, the bibkey and "SaTAnn", and the only hits are these three
records plus two `leads` entries in the same file. Quotes were re-sliced from my
own dumps, not retyped.

New anchors (each line opened with `cat --lines` before use; for L24 and L71 I
also checked that `cat` addressing agrees with `grep -n`, since the two can
drift):

| record | was | now | quote sliced from |
|---|---|---|---|
| PRO-169 | `bio_68c4bad06c08` L22,L68 | `bio_0a6fb81b6bfc` L24,L28,L71 | L71 |
| PRO-171 | `bio_68c4bad06c08` L38,L47 | `bio_0a6fb81b6bfc` L40,L47,L49,L50 | L49 |
| PRO-177 | `bio_68c4bad06c08` L27,L38,L40,L43 | `bio_0a6fb81b6bfc` L29,L40,L42,L45 | L29 |

PRO-169 gained L28 because the "scores a frame from its unique features" step is
there, not on L24 or L71. PRO-171 gained L47 and L50 because its note now rests
on them.

### What I could not settle, and say so in the records

**Whether the version of record prints 0.4 or 0.58 is unresolvable in this
corpus.** `20285955` is abstract-only and I read its abstract whole: it carries
no numbers at all. Both coefficients therefore stand as a preprint revision's,
and PRO-171's note says that in those terms.

### PRO-171: "modest" is gone, and so is a clause I found does not transfer

The review asked for the verdict word. I removed "modest" and did not substitute
another adjective. But reading the later line whole turned up something the
review did not report:

**the "five of the six human cell lines" clause in PRO-171's claim belongs to
the earlier revision alone.** Earlier L47 reads "In only one out of the six cell
lines, the correlations did not improve, likely as result of few detected
peptides (Jurkat...)". Later L49 has no such sentence; it reads "The same
pattern was observed for the other cell lines analyzed". So the claim now says
the correlation fell "in that cell line and in the others examined", which is
what the cited line supports, and the note records that the Jurkat exception is
the earlier revision's.

The note's "good agreement ... which is their interpretation of a coefficient of
0.4" sentence is also gone. I checked the closing verdict on the line I cite:
L50 calls the agreement "excellent" subject to coverage limits, and it closes a
paragraph that includes the peptide-depth correlations at L47. So it is not a
verdict on this coefficient, and the note says so.

**And the claim no longer invites the reading its own note forbids.** My first
rewrite opened "comes from the same six human cell lines on both sides" and then
gave a single coefficient, which reads as pooled over six lines — the note said
not to read it that way, and that is note-kind 2, the same defect I had just
fixed in PRO-147. The claim now says in its own words that the cited line does
not say which of the six lines the coefficient belongs to, reports only that the
others showed the same pattern, and is therefore one line's figure. The dangling
"in that cell line" that my first draft left with no antecedent is gone with it.

### A second clause that does not transfer: PRO-177's 20 per cent

Reading the later L45 against the earlier L43 whole, the *figure* is ~20 per cent
in both but **the sentence is not the same sentence**. Earlier: "for which
multiple ORFs can represent the majority of the gene translational output" — several
frames sharing one gene's output. Later: "with distinct ORFs accounting for the
majority of the gene translational output **in different cell lines**" — an
across-cell-line statement. My first rewrite carried the earlier sense forward
unexamined, exactly as the Jurkat clause had been carried. The claim now states
the later sense, and the note says the figure is common to both revisions while
the sentence is not.

### The review's revision table is incomplete — three more figures differ

The review lists six changed figures and says the rest are unchanged. Reading
both revisions' lines whole, **at least three more differ**, plus one sentence:

| | earlier (`bio_68c4bad06c08`) | later (`bio_0a6fb81b6bfc`) |
|---|---|---|
| correlation at 0-3 unique peptides | 0.57 to 0.60 (L45) | ~0.52 (L47) |
| correlation at >9 peptides and >8 features | ~0.87 (L45) | ~0.84 (L47) |
| genes with ORF translation across all lines | ~17,800 (L38) | ~17,000 (L40) |
| the Jurkat exception | present (L47) | **absent** (L49) |

None of the three figures is in any claim, so nothing was mis-stated. But the
review also describes the earlier pair as "the 0.57 to 0.87 gene-level
correlations", which reads as one reported range and is in fact two separate
bins of a peptide-depth series. **The Jurkat item is the one that mattered**,
because it is in a claim.

### The tool-name knock-on

PRO-169's claim now says ORFquant. PRO-175's claim now names ORQAS and ORFquant
explicitly — I confirmed from `PMC7156646` L40, read whole, that the line names
both and that the direction is ORQAS over ORFquant. PRO-174's L25, also read
whole, names both as well, so the "second method" label there is resolvable; I
left PRO-174 alone because the review rates it `ok` and its claim follows from
the line. Each re-pointed note states that SaTAnn and ORFquant are one tool.

## 2. Every record changed, and what I verified first

Whole records (4): PRO-139, PRO-169, PRO-171, PRO-177.
Patches (23): PRO-140, 145, 146, 147, 149, 150, 154, 155, 156, 161, 162, 165,
166, 167, 168, 170, 172, 173, 175, 176, 182, 183, 184.

| record | change | opened first |
|---|---|---|
| PRO-139 | claim: the score is the predictor's confidence, not the protein's folding; `lines` widened to L27,L35 because the second clause rests on L35 | PMC9812405 L35, then L27 (opened only after the label check caught it) |
| PRO-140 | claim: "cannot be used" to "not sufficient on its own"; the authors' own conclusion added. MANE fact flagged in note as promotable, not asserted in claim | PMC9812405 L64, L65, L80 |
| PRO-145 | claim: import-and-export narrowed to the nuclear localisation signal, "at all" removed, FOXP2 exception named | PMC11014633 L70 |
| PRO-146 | claim: "was not explained by" to "was not significantly associated with" | PMC11014633 L68 |
| PRO-147 | claim: the "out of" join broken; the real relation of the two numbers stated inside the claim | bio_c9befc916cc2 L11, L24, L34 |
| PRO-149 | note: the missing "Preprint, as PRO-105" declaration added | PMC11014633 L50 (record), meta.json |
| PRO-150 | note: shared-anchor declaration for PRO-151 on L28 | PMC6114036 L28 |
| PRO-154 | claim: the source's figures kept as printed, with 6.2 per cent labelled as this book's arithmetic; note flags rather than affirms | PMC6114036 L33, L84, L107 |
| PRO-155 | note: shared-anchor declaration for PRO-154 on L107 | PMC6114036 L107 |
| PRO-156 | claim: "25 of 43 genes" to "25 of 43 cases", plus that the paper does not define a case | PMC6114036 L102 |
| PRO-161 | claim: this project's judgement removed, the authors' own framing substituted; note de-staled | 66984484 L1 and meta.json; PMC4908323 L14 |
| PRO-162, 165, 166, 167, 168, 176 | note: the six-record L54 declaration, written from each record's own side | PMC7156646 L54 |
| PRO-166, PRO-167 | note: the L33 declaration as well | PMC7156646 L33, L30 via record |
| PRO-170 | note: the false "names the version of record" sentence replaced | bio_68a8e7ff6c37 L33, L156; 175536821 meta.json and L1; research/05-long-reads.yml |
| PRO-172 | claim: scoped to that reference; "even in principle" removed | bio_7cb3e4f0b587 L39 |
| PRO-173 | claim: SH-U stated as unique in the genome, with the transcript side's MAPQ threshold named | bio_7cb3e4f0b587 L1, L66, L100 |
| PRO-175 | claim: ORQAS and ORFquant named, attribution stated | PMC7156646 L40, L25 |
| PRO-176 | **tier replaced** with what the source did | PMC7156646 L10, L24, L54 (L24 and L10 opened only after the label check caught them) |
| PRO-182 | claim: RibORFv0.1 and the high-resolution arm named; RiboCode's concordance added | PMC11155197 L65 |
| PRO-183 | claim: the long-read arm named, short-read arm's similarity stated; note carries the two methods facts and the second comparator | bio_553e5edce278 L1, L34, L36 |
| PRO-184 | **tier replaced**; claim drops "only" and declines the unsupported subset relation; topic renamed | 177026896 L1 and meta.json |

### Tiers

All 46 notes still open with `tier:`. **The 44 I was told to leave are
byte-identical** — asserted mechanically against the base file after the scratch
merge. Only PRO-176 and PRO-184 changed, as instructed.

One near-miss worth recording: my first draft also rewrote **PRO-175's** tier,
to name ORQAS inside it. The check caught it and I restored the tier byte-exact,
putting the method name in the note body instead. The review rates that tier
correct, and "fix two, leave 44" means 44.

### Stale notes

PRO-161, PRO-169 and PRO-184 each said authors or journal stand at
`RESOLVE_FROM_DOI`. I checked all three meta.json files: the absence is real
(none carries an `authors` or `journal` field) but every record's fields are now
filled with `metadata_source: crossref`, so the sentence described a state that
no longer exists. Fixed in all three, since I was rewriting those notes anyway.
**PRO-158's stale note was left alone** — see below.

## 3. Shared anchors

I rebuilt the whole-file anchor map myself, keyed on each individual line label,
before reading the review's table. **My 13 rows are identical to the review's.**

Declarations added, my side only:

| line | records | what I did |
|---|---|---|
| PMC6114036 L28 | PRO-150, PRO-151 | declared on PRO-150; PRO-151 already declared |
| PMC6114036 L107 | PRO-154, PRO-155 | declared on both |
| PMC7156646 L33 | PRO-166, PRO-167 | declared on both |
| PMC7156646 L54 | PRO-162, 165, 166, 167, 168, 176 | declared on all six |
| `bio_0a6fb81b6bfc` L40 | PRO-171, PRO-177 | declared on both (this replaces the old `bio_68c4bad06c08` L38 pair) |
| `bio_c9befc916cc2` L11 | PRO-128, PRO-132, PRO-147 | PRO-147 now names both others; PRO-128 and PRO-132 are not mine |
| `bio_c9befc916cc2` L34 | PRO-128, PRO-147 | declared on PRO-147; PRO-128 already declared |

**`119260823` L1, PRO-158 / PRO-385: not acted on.** My side is PRO-158. The
brief says a separate agent is resolving the two illegitimate overlaps, so
PRO-158 appears nowhere in `C.yml` — not even to fix its stale `RESOLVE_FROM_DOI`
note, because a second patch to the same note would collide with that agent's.
**Reporting my side:** PRO-158 is abstract-only on `119260823` L1 with
`bibkey encode2007proteincomplement`; the review and CROSS-BLOCK agree the two
quotes are byte-identical and both records state the same two findings, and
CROSS-BLOCK's correction notes the chapter's own notes file already uses the two
in separate sections. Nothing in PRO-158 declares PRO-385. If the resolving
agent keeps PRO-385 and retires PRO-158, nothing of mine depends on PRO-158.

The five remaining lines in the review's table (PMC11014633 L58, L68, L70;
PMC9812405 L27; PMC6114036 L37) are declared on every side already and were left
untouched. One, two, three: one illegitimate line, five already declared, seven
needing work — which is the arithmetic behind finding 1 below.

## 4. Where the review or my brief is wrong

1. **"Eight more are undeclared or one-sided but legitimate" — it is seven.**
   The review's own 13-row table breaks down as one illegitimate line, five
   fully declared lines, and **seven** needing declaration. I counted both from
   the table and from my own anchor map. The brief repeats the figure. Nothing
   turns on it; all seven are handled.
2. **The revision table is incomplete** — three further figures and one sentence
   differ between the Calviello revisions, section 1 above. The sentence is in a
   claim, so this one had consequences.
3. **"0.57 to 0.87 gene-level correlations"** is not a reported range; it is two
   bins of a peptide-depth series (earlier L45), and both bins moved in the later
   revision.
4. **The brief's "two records in chapter 5" is exactly right, and I checked it
   rather than believing it.** I audited the sentence "the citation names the
   version of record" across all twelve research files: **26 records carry it and
   it is false on exactly three** — PRO-170 (mine), LR-023 and LR-024
   (`research/05-long-reads.yml`), all three on `bio_68a8e7ff6c37` with
   `journal: bioRxiv` and the bioRxiv DOI. The other 23 (19 in chapter 11, all on
   `bio_ea2f2a326e66`; four in chapter 10) sit on records whose source block
   carries a real journal DOI, so the sentence is true there and must not be
   "fixed". **LR-023 and LR-024 are not mine and were not touched; they need a
   chapter 5 pass.**
5. **The review's two findings against `ALLOCATION.md` are both stale, and I
   found that by opening the file rather than repeating the review.** My first
   draft of PRO-170's note and of this report repeated the review's "ALLOCATION
   is wrong" on its word. It is not wrong any more:
   - ALLOCATION already states, in its own words, that two sources it had
     described as having no published version in the corpus do have one, and it
     names `glinos2021transcriptome`'s Nature 2022 version as doc `175536821` —
     the record I had confirmed independently with `grep --source abstracts`
     (`doi 10.1038/s41586-022-05035-y`, `pmid 35922509`). It also says that doc
     was used on 2026-12-05 to split that bibkey in two, and **it was**: both
     `glinos2021transcriptome` (`@misc`) and `glinos2022transcriptome`
     (`@article`) exist, chapter 9 cites the journal one, and PRO-170 correctly
     keeps the preprint bibkey because it read the preprint. PRO-170's note now
     names the journal bibkey as the route for the outstanding re-check instead
     of saying ALLOCATION is wrong.
   - The review's second ALLOCATION finding — that seven of nine preprint-read
     bibkeys are absent from the list, `calviello2020orfquant` and
     `lambourne2025tfisoforms` among them — is also stale. The list is now
     generated, says so, gives 58 sources, and contains all nine the review
     named, including `floor2016tripseq` and `navid2026nagnagvariants`. The one
     part that stands is the `bio_`-prefix defect in the snippet, which is a
     tooling point and not a record defect.
   - Its one stale line is the per-bibkey table at line 141, which still reads
     `glinos2021transcriptome   05, 09   preprint only in this corpus` while the
     prose below it says the published version is held. I did not edit
     ALLOCATION.md.
6. **The review's PRO-154 "4+9" hypothesis is kept out of the record**, as it
   asked. PRO-154's note now says only that the paper shows no working for the 12
   to 13 per cent and that the chapter must take it as printed.

## 5. Flagged items deliberately left alone

- **PRO-158** — the other agent's, above.
- **PRO-128, PRO-132, PRO-385, PRO-218, PRO-352** — outside my block. PRO-128
  carries the same denominator defect as PRO-147 (the review's finding 5) and the
  same "out of a catalogue of 131,507" construction; **it needs the same fix and
  did not get it from me.** PRO-147 now declares the L11 and L34 sharing from its
  side, so whoever fixes PRO-128 has the relation in front of them.
- **LR-023, LR-024** (`research/05-long-reads.yml`) — different chapter.
- **The promotable facts.** I minted no new ids. These are all kind 1 (readable
  on a line, promotable) and are recorded in the relevant notes so a promotion
  pass can find them: the MANE identity of the 69.5 VEGFB isoform (PMC9812405
  L65); the published third-party provenance of the protein abundances
  (`bio_0a6fb81b6bfc` L47); ORQAS's authorship of the comparison (PMC7156646 L25,
  L40); the acknowledgement of a rival tool's author in the third-party benchmark
  (PMC11155197 L88, which I did **not** open — the review's finding, reported as
  such); RiboMap's `footprint_generator` as the source of the simulated truth and
  the whole-workflow scope of the comparison (`bio_553e5edce278` L34, L36, both
  opened); and the quantitative form of PRO-161's point (PMC4908323 L14, opened).
- **PRO-161's re-anchoring to the peer-reviewed PMC4908323.** The published text
  is held with full text and carries better evidence (L14: 14 per cent of mapped
  reads unique to one location of one isoform, 64 per cent ambiguous through
  splicing, 50 per cent mapping rate against 7 per cent). Re-anchoring changes
  which document the chapter cites for a method the whole ORQAS strand rests on,
  so I cut the judgement clause and left the anchor, naming the published
  document in the note for the orchestrator to decide.
- **PRO-183's tier.** The review offers a better form ("read from the abstract
  only") but does not call it a defect, and the brief says fix two and leave 44.
  Left byte-identical; the abstract-only scope is now stated in the note body.
- **PRO-157's table-row note** (four human and four mouse genes at L91). The
  review is right that no body line carries that count. It is a note, not a
  claim, and removing it is a judgement about what a later pass may use, so I
  left it and report it.
- **PRO-143, PRO-159 digits findings** — pre-existing, outside my defect list;
  confirmed pre-existing by running the digits check on the untouched base.
- **ALLOCATION.md's `bio_`-prefix filter**, which cannot see PMC-deposited
  preprints. Not a record defect and not mine to edit.

## 6. Gates

All run against a scratch copy of the research file with `C.yml` merged into it,
never against the repository file. `references.bib` md5 is unchanged before and
after (`8b45790516e515d2cf601f73d4304ce3`), and no `.merged` marker exists beside
the delivered `C.yml` — the markers are on the scratch copies.

| gate | result |
|---|---|
| `merge_blocks.py --dry-run` | 0 problems, 27 replaced, 0 added, 316 claims total |
| scratch merge, then re-run | identical; no duplicate ids |
| `verify_claims.py` (merged) | **316 claims checked, 0 with problems** |
| `check_claim_echo.py` (merged) | 316 checked, **0** reusing a stored quote at 8 words |
| `check_claim_digits.py` (merged, my 46 ids) | 4 findings: 2 pre-existing (PRO-143, PRO-159), 2 mine and deliberate |

The two deliberate digits findings:

- **PRO-154, "6.2"** — the book's own arithmetic, labelled as such inside the
  claim sentence. That is the resolution the check's own documentation names.
- **PRO-171, "0.4"** — the earlier revision's coefficient, which by construction
  cannot sit on the later revision's lines. The claim says it is the earlier
  revision's, and the note gives its anchor (`bio_68c4bad06c08` L47). Splitting
  it into its own record would mean minting an id and citing a superseded
  revision as a finding, which seemed worse than a labelled, explained gate hit.
  **Flagging it for the orchestrator** as the one place where a figure in a claim
  is not on that record's own lines by design.

### Contamination check, and what it found

I shingled every field I wrote in `C.yml` at six words against 160 documents:
every corpus line dumped under my block directory (155 files, mine and the block
C reviewer's, which were already there), all 316 stored quotes in the chapter 11
file, and `C.md`, `SUMMARY.md` and `CROSS-BLOCK.md`.

**The first draft returned 258 matches; the delivered version returns 131
across 173 source documents.** Nineteen of the 131 are against corpus dumps,
and I listed them unfiltered rather than filtering out the metadata files, which
an earlier pass of this check did and which hid two of them. All nineteen are a
DOI or PMID string (sixteen, in the three Calviello notes and PRO-170's),
PRO-183's numeral run "17.22 and 19.61 percentage points" — pre-existing claim
text that also matches that record's own stored quote, and numerals besides —
or PRO-173's "a protein-coding gene and a", six function words that cannot be
said another way around a pseudogene comparison. The rest are against the
review, the stored quotes, or both.

What the first pass caught, and it is the reason to run it:

- **Source wording I had introduced myself**, in four places: PRO-161's claim had
  "a more accurate estimate of ribosome profiles" straight off the Ribomap
  abstract; PRO-172's claim had a ten-word run of `bio_7cb3e4f0b587` L39 because
  I changed "intact" to "valid" and landed on the paper's phrase; PRO-175's claim
  had seven words of PMC7156646 L40; PRO-140's note had "incorporate multiple
  sources of information" from L65.
- **Source wording already in the records**, which I was carrying forward:
  PRO-145, PRO-147, PRO-155, PRO-156, PRO-166, PRO-168, PRO-173 and PRO-184. All
  restated. **No gate sees these** — `check_claim_echo` compares claims against
  stored *quotes*, not against source lines, and PRO-184's claim held a nine-word
  run of its own source's abstract while passing that gate.
- **The reviewer's prose**, in about twenty note fragments, longest around twenty
  words: PRO-170's published-abstract sentence, PRO-171's four Tiers-section
  sentences, PRO-183's two methods sentences, PRO-182's five-tools sentence, the
  shared provenance paragraph's `pub_date` sentence, and PRO-184's suggested tier
  wording. All restated from my own reading of the lines. For PRO-183 that meant
  opening `bio_553e5edce278` L34 and L36 myself rather than paraphrasing the
  review's description of them.

**Residue I deliberately left**, all of it legitimate: the 44 unchanged tier
strings and the two new ones; record ids and the L54 declaration boilerplate;
DOIs, PMIDs and document ids; numbers with the nouns they count; and the
withdrawn claim wording I quote on purpose in seven notes so a later pass can see
what was changed and why. Those last are the record's own prior prose, not the
source's.

### Word-diff and label diff

**Every rewritten claim was word-diffed against its previous text** and the
diff read line by line. 17 claims changed. One finding came out of reading the
diffs rather than from any gate: **PRO-139's first rewrite had added "in the
data"**, a gloss no cited line supports, and I removed it. One thing the diff
showed and I then decided was fine rather than a defect: PRO-154's rewrite
drops "of those curated" from beside the 9 per cent, because the replacement
sentence names both denominators explicitly a few words earlier. No word was
found silently dropped in a way that changed a claim's meaning.

**Every document-and-line label in my output was diffed against the lines I
opened — and the first version of that check was measuring the wrong thing.**
`blockC/dumps` already held the block C reviewer's own 100-plus dumps when I
started, and my checker counted any file in that directory as a line *I* had
opened. Restricting it to files I created myself (mtime after my run began, 71
files, 162 distinct lines) changed the answer from 11 unmatched references to
**25**, and the 14 it had been hiding were real:

- **PMC9812405 L27 — PRO-139's own cited line.** I widened that record's
  `lines` to L27,L35 having read only L35 and the stored quote. Opened: it
  carries 22,644, 9.7, 940, 632, 3.4, over 96 per cent and the 35-per-cent
  sentence, and it ends "suggesting that intrinsic disorder may be an important
  feature of proteins at these loci", which is the authors' preference my note
  attributes to them.
- **PMC7156646 L24 — the line PRO-176's new note sentence rests on.** Opened:
  all three proportions and all three denominators are there, 52.3-54.9 per cent
  of expressed protein-coding genes, 3,471-3,570 at 52.6-55.5 per cent of genes
  with several isoforms expressed, 47.3-49.2 per cent of translated isoforms.
- **PMC7156646 L23, L30, L32, L66** (cited lines of PRO-165, PRO-167, PRO-168),
  **PMC6114036 L20, L37, L114, L118, L136, L141** (lines my rewritten notes
  name), **PMC11014633 L50** (PRO-149's cited line), and
  **`bio_68a8e7ff6c37` L43 and L47** (chapter 5's lines).

I opened all fourteen. **All fourteen held**, which is luck and not a method.
Two did more than hold: PMC7156646 L10, which the earlier run had already
caught, confirms PRO-176's point about the abstract's "of the expressed genes"
wording that I had asserted on the review's word alone; and PMC6114036 L118
turns out to give the UniProt failure as about 20 per cent of genes, which is
consistent with the eight genes of L102 over 43.

After that the check leaves **one** unmatched reference, and it is an artefact of
the checker's "nearest document id named before the label" heuristic: PMC4908323
L14 appears in PRO-161's note just after the PMID 27153676, so it is attributed
to a document id that is really a PMID. I opened PMC4908323 L14 (14 per cent of
mapped reads unique to one location of one isoform, 64 per cent ambiguous through
splicing, 50 per cent mapping rate against 7 per cent).

One statement in my output is not anchored in the corpus at all and should be
read that way: PRO-170's note says this record does not reuse chapter 5's L43 and
L47. I verified that from `research/05-long-reads.yml`, where LR-023 cites L43
and LR-024 cites L47, and then opened both lines to confirm they carry sQTL and
rare-variant findings rather than the peptide validation.

## 8. Merge-order hazard, and two consequences for the orchestrator

### `MATRIX.yml` and `C.yml` both patch PRO-170 and PRO-184, and order decides

I checked every sibling block file in this directory for my 27 ids rather than
assuming they were disjoint. `A.yml`, `B.yml`, `DE.yml` and `FG.yml` **do not
touch any of my ids.** `MATRIX.yml` carries seven ids from my block —
PRO-158, PRO-164, PRO-170, PRO-178, PRO-179, PRO-180, PRO-184 — of which
**PRO-170 and PRO-184 are also in `C.yml`.**

Both files patch only `note`, and a patch replaces `note` wholesale, so the
later merge wins outright. Reading both: **`MATRIX.yml` has built on my text.**
Its PRO-170 and PRO-184 notes contain my rewritten versions, including the
ALLOCATION correction I made at 11:47, with a "DECLARED 2026-12-05, cross-block
matrix corrections pass" paragraph appended — the proteome-provided-by-four-of-
its-own-authors finding on PRO-170, and the Chothani/Rackham byline overlap on
PRO-184.

**So merge `C.yml` before `MATRIX.yml`.** In that order nothing is lost. In the
reverse order my notes silently delete the matrix pass's two independence
paragraphs, and no gate would see it. I have made no further change to either
record since 11:47, so `MATRIX.yml`'s copies are current.

PRO-158, PRO-164, PRO-178, PRO-179 and PRO-180 are in `MATRIX.yml` and not in
`C.yml`, so there is nothing to reconcile on those; PRO-158 is the duplicate the
matrix pass owns.

### Two things the real merge will do that my scratch merges could not show

1. **`references.bib` will retitle `calviello2020orfquant`.** `build_bib.py`
   takes `title` from `source.title`, and the entry currently reads
   `title = {SaTAnn quantifies translation on the functionally heterogeneous
   transcriptome}`. After my three records are merged it will read
   `Quantification of translation uncovers the functions of the alternative
   transcriptome`, which is the title of the paper at the DOI the entry already
   carries, so this is the entry becoming correct rather than drifting. My
   scratch runs could not show it, because `merge_blocks.py` writes the scratch
   file and then runs `build_bib.py` over the unmerged repository files — which
   is also why the `references.bib` md5 was unchanged by every run I report
   above. **Expect one changed line in `references.bib` on the real merge, and
   re-run `build_bib.py --check` after it.**
2. **One lead in the same file still names the superseded revision.** Around
   line 10050 of `research/11-transcript-to-protein.yml` a `leads` entry says
   "PRO-169, PRO-177 and PRO-171 come from the SaTAnn preprint
   (bio_68c4bad06c08) whose journal version is the ORFquant paper", and another
   near line 10015 records a grep run against `bio_68c4bad06c08`. Both are now
   out of date as descriptions of those records, and `merge_blocks.py` can only
   append leads, never amend one, so **this cannot be fixed from a block file**
   and needs a hand edit after the merge. The same entry also says the journal
   name for the SaTAnn record is left as `RESOLVE_FROM_DOI`, which is no longer
   true.

## 9. One process note

The session scratchpad is shared, and `blockC/dumps` already held the block C
reviewer's own 100-plus dump files when I created it. Sibling corrections agents
wrote `A.yml`, `B.yml`, `DE.yml` and `MATRIX.yml` into
`research/reviews/ch11/corrections/` while I worked. My own intermediate files
are under `blockC/mine/` and my dumps are named by full `<doc_id>-L<n>.txt`, so
nothing of mine depends on a file another agent may rewrite. The reviewer's dumps
being present also means its claim to have dumped 132 lines whole is checkable,
and I used them as extra shingle corpus, which only makes that check stricter.
