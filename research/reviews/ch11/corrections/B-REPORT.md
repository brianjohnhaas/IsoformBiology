# Block B corrections — PRO-057 to PRO-065, PRO-101 to PRO-137

Deliverable: `research/reviews/ch11/corrections/B.yml`, 34 entries — **31 patches**
(`id` plus changed keys, no `source`, no `evidence`) and **3 whole records**
(PRO-057, PRO-059, PRO-065), which are whole only because their `lines:` widened
and `merge_blocks.py` treats any entry carrying `evidence` as a replacement.
`research/11-transcript-to-protein.yml` was not touched.

All three whole records were built by deep-copying the base record and changing
only `claim`, `evidence.lines`, `evidence.anchor` and `note`, so no `source`
field was retyped. The dry-run confirms it: each of the three reports
`fields=claim,evidence,note` and nothing else.

## What was read

**82 distinct lines across 10 documents**, each dumped whole to its own file in a
block-specific scratch subdirectory and read from the file.

| document | lines opened |
|---|---|
| `bio_ea2f2a326e66` (Magadi, preprint) | L2, L3, L24, L28, L41, L44, L46, L48, L51, L52, L53, L59, L66, L67, L147, L161 |
| `PMC8563012` (Olivieri) | L234, L236, L243, L245, L247 |
| `PMC11014633` (Lambourne, preprint) | L3, L4, L33, L34, L35, L43, L44, L58, L62, L73, L74, L76, L81, L84, L86, L93, L145 |
| `PMC5591010` (Ghadie) | L3, L4, L5, L6, L8, L18, L31, L39, L44, L46, L59 |
| `bio_c9befc916cc2` (SPLISOFORMS, preprint) | L5, L8, L10, L11, L14, L21, L24, L33, L34, L42 |
| `PMC3045584` (Hegyi) | L18, L19, L103 |
| `PMC9812405` (Sommer) | L25, L75, L91, plus 14 further lines returned whole by one grep |
| `62346183` (Yang 2016) | L1 + meta.json |
| `112965468` (Lambourne, published) | L1 + meta.json |
| `PMC6122978` (Kang 2018) | L3 |

**Truncation disclosure, and it is a real one.** No corpus read was *written to
disk* truncated, but one command piped four of those dumps through `cut -c1-400`
**for display**: `bio_ea2f2a326e66` L52, L53, L66 and L67. L67 is long enough
that the displayed text stopped mid-sentence, and PRO-060's note sentence saying
the methods give no case counts was first written from that cut view. I went
back and read the L67 dump whole: it ends "...with appropriate ethical approvals
and informed consent", with no case count anywhere in it, so the sentence holds —
but it held by luck, not by method, and the project's own ledger of nine wrong
conclusions from truncated reads is why this is recorded rather than quietly
fixed. Three `paperclip search`/corpus-`grep` **result listings** were also
piped through `head` while hunting for documents; no gate output was truncated at
any point.

**Label audit.** Every document-and-line label in every field I changed, and in
this report's read table, was extracted and diffed against those dumps: **0
unopened**, for 77 labels in the YAML and 66 in the report. Six lines were opened
only because that audit demanded them — `bio_ea2f2a326e66` L147, `PMC5591010`
L31 and L46, `PMC3045584` L18, `PMC11014633` L86 and `bio_c9befc916cc2` L42 —
five of them carried over from pre-existing note text I was reissuing under my
own name, and one (L86, L42) because I had claimed in this report to have read
the lines behind PRO-115 and PRO-135 when I had not. All six held what was said
of them.

## The three that mattered most

### 1. The author overlap: the brief overstates it, and MATRIX.md says so

The brief says the matrix "established these from the bylines" and that I should
not re-derive them from metadata. The matrix's own verdict column says something
narrower, and I have followed the matrix:

- **`62346183` ∩ `PMC5591010` (MATRIX.md:161)** — verdict "surname + initial vs
  byline; `62346183` list not corroborated for these two". Vidal and Xia are on
  the Ghadie byline, which I read at L3. Their **last and penultimate positions
  on the Yang author list are Crossref metadata only**: that document is held as
  an abstract and prints no byline (its `meta.json`, which I grepped, carries
  `pub_year`, `title`, `doi`, `pmid` and `pmcid`, and no authors and no journal).
- **`62346183` ∩ `PMC11014633` (MATRIX.md:140)** — only **Sheynkman and Hao** are
  corpus-anchored, via `PMC11014633`'s own reference entry at L145, which I
  opened and which stops at ten names. I recomputed the overlap myself from the
  L3 byline against PRO-101's author field and get **seven exact surname+initial
  matches** — Sheynkman, Hao, Sahni, Balcha, Calderwood, Hill, Vidal — plus
  Spirohn / Spirohn-Fitzgerald as a hyphenated-surname variant, which reproduces
  the matrix's eight. The two Yang/Yang pairings are different initials and are
  excluded. So the brief's "at least seven names" is seven names **in a metadata
  field**, two of which a document corroborates.
- **`PMC11014633` ∩ `PMC5591010`** — the strong one. Lambourne and Vidal are on
  **both bylines**, read at L3 of each, and both affiliation blocks carry the CCSB
  block at Dana-Farber (`PMC5591010` L5, `PMC11014633` L4).

**Nothing about the Yang-side authorship went into any claim sentence.** The
claim fix on PRO-104 removes the signal of independence rather than asserting the
overlap: "A later group that reanalysed" became "A later study that used the
experimental isoform interaction data to assess its own prediction method", which
is what L59 says it did. The overlap lives in the notes of PRO-103, PRO-104,
PRO-116, PRO-119, PRO-120 and PRO-122, each naming per name whether it is
byline-read or metadata-only, and each saying that calling the two one line of
work is **this project's reading, stated in neither paper** — SCHEMA kind 3,
which is why it is not promoted.

None of the three metadata-contradicted pairs the matrix reports
(MATRIX.md:99-110: Baranov, Kellis, Wang, all on `bio_dd6f4fc16e2a`) touches a
block-B document.

The tier that read as independent validation is PRO-119's, with PRO-120's
alongside. Both now name the overlap in the tier string and set out its
provenance in the note. **Neither lost any existing text:** PRO-119 kept "method
assessment against an experimental isoform-interaction dataset" and PRO-120 kept
its trailing "reported in the authors' own terms".

### 2. The count married to the wrong denominator, twice — fixed in the claim

**PRO-123.** L35 gives "1,707 alternative TF isoforms (74%)". L33 gives 4,144
high-confidence protein-coding transcripts for 1,635 TF genes as the whole
annotation, reference isoforms included, and L34 establishes that the comparison
is each alternative isoform against its cognate MANE reference. The old claim
joined them with "out of", inviting 1,707/4,144 ≈ 41 per cent — roughly half the
figure the paper reports. The claim now ends: "The surrounding annotation holds
4,144 high-confidence protein-coding transcripts across 1,635 such genes,
reference isoforms included, **which is not the denominator of that 74 per
cent**." The note records the 41 per cent explicitly as a figure the paper does
not report, so a later pass cannot arrive at it by accident.

**PRO-128.** Identical shape. L34: "Across the non-canonical isoforms ... the
loss of a Pfam domain (49,856)". L11: 131,507 unique isoforms at 22,054 genes,
the whole catalogue. The claim now names the catalogue total as a total and says
the non-canonical count "is printed on neither cited line".

Both `note:` fields had carried the prohibition — a SCHEMA kind-2 rule for the
prose, unwritable by construction and defeated by the claim's own wording. Both
notes now say so and why the remedy had to be in the claim. Precisely: PRO-123's
note said "state the count rather than reconstruct the denominator" and
PRO-128's said the counts "should be quoted and not converted into percentages".
Neither forbade printing the *wrong* denominator; both forbade the division. The
claim printed the denominator anyway, which is the defect.

**I reconstructed neither denominator**, which is the move the review itself
faults at PRO-111. For PRO-123 the implied figure is about 2,307; it appears
nowhere in the record.

### 3. PRO-106's "already known"

L44 is the screen design: each TF isoform against the human ORFeome v9.1 of
17,408 protein-coding genes, then pairwise retesting against every partner found
for that gene. L58 carries the inclusion rule in the present tense — a pair was
tested where some isoform of the gene interacts with the partner — and that
interaction is the screen's own output. The claim now reads "...bound the partner
**in this screen rather than in the earlier literature**", wordable from L58
alone, so the record did not need widening.

## Every record changed

Nine new tiers (PRO-057 to PRO-065, the only untiered records in the block),
seven tier qualifications, the 19 claim-level defects, and the stale notes.

| record | what changed | verified first |
|---|---|---|
| PRO-057 | claim rewritten with the three paired percentages and the authors' own hedge; `lines` L41→L41,L59; new tier | L41 (ddPCR, recombinant-RNA check, 11.8/13.5, 85.4/85.3, 2.8/1.2, mouse figure first) and L59 ("suggest strong evolutionary pressure"), which the record did not cite for the inference |
| PRO-058 | new tier only; claim was `ok` | L46: two species immunised, clone and serum screen on -PKE against lysine-ending peptides, V5-tagged western validation |
| PRO-059 | claim scoped to brain and its direction corrected, ageing and tauopathy figures added, APP/PS1 null named, reanalysis flagged; `lines` L24→L24,L44; new tier | L24 (abstract, "in brain"), L44 (22.7-29.5→36.0-39.0; APP/PS1 no significant change; tauopathy 29.3→37.0; "data from a study ... 66"), L161 (ref 66 = Kang, J Exp Med 2018), PMC6122978 L3 (nine names, no overlap with Magadi's byline L2 or the record's 23-name list) |
| PRO-060 | "was confirmed" → attributed to the abstract; new tier; cross-references PRO-283 and PRO-284 | L24 ("We verify increased expression"), L48 (mouse models), L51 (all HD and PD, two of three AD, "further studies will be needed"), L52/L53 (legends), L66/L67 (methods, brain banks, no case counts — L67 re-read whole) |
| PRO-061 | "cause" → the paper's own "linked to"; "independent link" removed as project framing; new tier | L28: an introduction sentence carrying references 50 and 51 |
| PRO-062 | the position is no longer "the reason" terminal residues matter; now those authors' suggestion about transcript selection on one reference; new tier | L28 (one reference, attached to transcript selection and not to the variants), L147 (that reference is the Padron/Iwasaki/Ingolia APEX-Seq study) |
| PRO-063 | denominator and donor count added; new tier | L234: 22 of 1,353 genes with computable scores, 12 tissues, one donor, effect size defined, scores not tracking expression |
| PRO-064 | all six accuracies, three compartments, endothelial exclusion; new tier | L236: 78/84/95 and 70/100/49, k=3, endothelial 3.7 and 4.5 per cent, "a third as many cells" |
| PRO-065 | the cross-species qualification written into the claim; `lines` L236→L236,L245,L247; first note this record has had | L236 (conserved for RPS24 and MYL6), L234 (all three genes), L243 (human and mouse lemur), L245 (+a-b+c at very low levels in both), L247 (Bowtie2 confirms) |
| PRO-101 | tier gains "read from the abstract only"; the stale `RESOLVE_FROM_DOI` clause corrected | 62346183 L1 and meta.json: no authors, no journal; the record now carries both from Crossref |
| PRO-102 | tier gains "read from the abstract only"; points at PRO-103 for the overlap | 62346183 L1 |
| PRO-103 | tier gains "read from the abstract only"; the "later experiment partly disagrees" sentence now says the two are not an outside correction, name by name | PMC11014633 L3 and L145; 62346183 L1 and meta.json; the overlap recomputed from the byline |
| PRO-104 | "A later group that reanalysed" → what L59 says the study did; overlap and its provenance in the note | PMC5591010 L59, L3, L5; PMC11014633 L3, L4 |
| PRO-105 | tier qualified descriptively; the open metadata question closed from the corpus; PPI-arm scope added | 112965468 L1 and meta.json (pub_year 2025, same DOI, pmid 40147441, pmcid PMC12121496, figures unchanged); PMC11014633 L81 (panel), L44 (253 isoforms of 87 genes) |
| PRO-106 | "already known to bind" → bound in this screen | PMC11014633 L58, L44 |
| PRO-107 | stale note: it explained an "about a third" that is not in the claim | PMC11014633 L44 |
| PRO-109 | note adds that its disagreement with PRO-103 is not between independent groups | PMC11014633 L62, L3 |
| PRO-111 | claim says the paper gives the figure as a fraction with no count on that line; note stops asserting a denominator no line states | L84 (no denominator), L74 (91 per cent over 174), L76 (183/446 is the set's size, not this denominator), 112965468 L1 |
| PRO-113 | the rewirer class widened to what L73 defines; "indistinguishable" → the study's definition of similar; the paper's own 91 per cent added | L73 (all three definitions, PPARG set aside), L74 (103/56/15 and the 91 per cent) |
| PRO-116 | claim: the input is interactions measured experimentally between reference proteins, not gene-level ones; note re-anchors the overlap on the two bylines | L18, L8; L3 of both documents |
| PRO-119 | tier names whose dataset; note gives the provenance of each half | L39 (TPR 0.31, 53/171, 34→260, "the only genome-wide ... available so far"), L3 |
| PRO-120 | same qualification, existing clause kept | L39 (FPR 0.10, 12/117, p = 2.6 × 10⁻⁵, the earlier 9/27 and 3/15 at p = 0.48) |
| PRO-121 | claim now carries the hub-removal result with its threshold, and the authors' disclaimer | L44, read whole: 6.1 and 5.2 per cent after removing hubs above vertex degree 5; "does not significantly bias"; 8.2/8.6 and 14.2/15.3; 3.4× for hubs above degree 23 against 1.6× for average proteins |
| PRO-122 | note's pointer corrected: PRO-116 names a different pair | L8, L31 (n = 62 against 1,182, p = 5.5 × 10⁻³), L46 (~4× the gene space, ~19% and ~8% shared), L3 |
| PRO-123 | the "out of" denominator removed; total named as the annotation | L33, L34, L35 |
| PRO-124 | "about as often as chance" → no such statistically significant effect | L35; L93 (the ≥10 per cent threshold and the null model are caption-only) |
| PRO-126 | "could both be identified" → inferred from a database of domain-domain pairings; reference-isoform restriction added | L58 |
| PRO-128 | the "out of" denominator removed | L34, L11; L14 and L21 for carried-over note content; L24 for PRO-147's quote |
| PRO-130 | "crystallography" → determined by experiment | L43: "Experimentally solved 3D structures", which also covers cryo-EM and NMR |
| PRO-131 | the plural generalisation removed; both databases named as L5 faults them | L5 |
| PRO-132 | declares the L11 sharing; note adds the asymmetric admission rule behind PRO-134 | L11, L8, L10 |
| PRO-134 | "penalty ... is six percentage points" removed | L33 (45 and 39 per cent, with no difference printed); the non-comparability stays in the note, because it rests on L8 and L10, which this record does not cite |
| PRO-136 | the criterion behind the 505 added from L19; the "seventeen years" arithmetic withdrawn | L103, L19, L18 |
| PRO-137 | "under 1,000 residues" → "of 1,000 residues or fewer" | L25 ("1000aa or less"); L75 for the GTEx attribution, L91 for its scope |

## Shared anchors — the declaration work

Every pair below was confirmed disjoint by locating both quoted spans on the line
itself, not by taking the review's byte offsets.

| doc and line | records | my side | the other side |
|---|---|---|---|
| `bio_ea2f2a326e66` L41 | PRO-052, PRO-056, **PRO-057** | declared on PRO-057 | PRO-052, PRO-056 — block A |
| `bio_ea2f2a326e66` L24 | **PRO-059, PRO-060** | declared on both | — |
| `bio_ea2f2a326e66` L28 | **PRO-061, PRO-062**, PRO-305 | declared on both, each naming PRO-305 | PRO-305 — block F |
| `PMC8563012` L236 | **PRO-064, PRO-065** | declared on both | — |
| `bio_c9befc916cc2` L11 | **PRO-128, PRO-132**, PRO-147 | declared on both | PRO-147 — block C |
| `bio_c9befc916cc2` L34 | **PRO-128**, PRO-147 | PRO-128 already declared it; kept | PRO-147 — block C |

Four lines entered the file's anchor map that were not in it before —
`bio_ea2f2a326e66` L59 and L44, `PMC8563012` L245 and L247. **Checked by diffing
the merge tool's own shared-anchor report**, produced by merging a no-op copy of
the block's 46 base records and then the real block: the two reports are
**byte-identical at 58 groups**, so no shared-anchor group was added, removed or
altered. All four widened lines are cited by no other record in the file.

## Left alone, and why

- **The 12 records the review marked `ok` with nothing attached** — PRO-108,
  PRO-110, PRO-112, PRO-114, PRO-115, PRO-117, PRO-118, PRO-125, PRO-127,
  PRO-129, PRO-133, PRO-135. The cited lines behind eleven of them were opened in
  the course of the work above (PRO-108 and PRO-126 share L58; PRO-110 and
  PRO-112 share L62 and L84; PRO-114 L73; PRO-115 L86; PRO-117 and PRO-118 L18;
  PRO-125 L34; PRO-127 L76; PRO-129 L43; PRO-133 L33; PRO-135 L42). Nothing in
  them needed changing.
- **PRO-137's GTEx note sentence — kept, because the review is wrong about it,
  but rescoped.** B.md reports that "the assembly input is not attributed to GTEx
  on the cited line" and treats the note's sentence as unsupported. The first
  half is true of L25 and the conclusion is not: a whole-line grep of
  `PMC9812405` for GTEx returns **L75** — "they were assembled from the large
  GTEx collection ... a very small number of MANE proteins were not assembled
  from GTEx data" — which is the anchor. **L91 is not**, and my first draft of
  this fix wrongly made it one: L91's "approximately 10,000 GTEx RNA-seq
  experiments across 31 tissues using StringTie2" describes an **additional
  unpublished set of assemblies** made during the CHESS v3.0 build, not the
  catalogue as a whole. The note now anchors the attribution at L75 and gives
  L91 with its real scope.
- **PRO-052's apparent label inversion — not mine to fix.** L41 maps this paper's
  own scheme as Rps24a → S24-3K, Rps24b → S24-2K, Rps24c → S24-PKE. PRO-052's
  claim lists the transcripts "a, b and c" and the proteins "two lysines, three
  lysines, or proline-lysine-glutamate", which read as parallel lists is the
  wrong way round for a and b. That is consistent with CROSS-BLOCK's label-swap
  table if this paper's scheme is the older one; either way the record is block
  A's. **I mapped no letter onto a lysine count in any field I wrote**, and
  PRO-057's and PRO-065's notes now warn against reading these letters across
  into another paper's.
- **Leads not written.** The deliverable is a single `claims:` list, so the two
  `leads` entries this block wants are recorded here instead: (i) PRO-124's ≥10
  per cent domain-removal threshold and its null model, present only in the
  Figure 1 legend at `PMC11014633` L93 and load-bearing because it differs from
  PRO-123's one-amino-acid criterion; (ii) PRO-060's per-disease case counts,
  present only in the legends at `bio_ea2f2a326e66` L52 and L53, with none in the
  methods at L66-L67. Both notes say they belong in a lead and that no chapter
  sentence may rest on them.
- **Nothing outside PRO-057..065 and PRO-101..137 was patched.** A patch carries
  the whole `note`, so writing one for another agent's record would overwrite its
  work; five sibling corrections files were being written while this one ran.

## Handed back, outside this block

Checked against the sibling files actually present, so each item says who owns it.

1. **PRO-305's false denial — owned by `FG.yml`.** Its note says "Shares document
   with PRO-062 but not its line"; its own `lines:` is `L28,L147`, and L28 is
   exactly PRO-062's line. The pair is legitimate — PRO-305's quote sits on L147,
   which I opened — but the note states the opposite of the record's own anchor.
   I declared the relationship from PRO-061 and PRO-062 and said in both notes
   that the denial is false. `FG.yml` does patch PRO-305; **confirm its patch
   removes the denial.**
2. **PRO-147's "out of" — owned by `C.yml`.** PRO-147 carries the same
   construction for 82,343: "out of 131,507 isoform sequences at 22,054 genes",
   where L34 counts the 82,343 across the non-canonical isoforms. It needs the
   fix applied here to PRO-128. I separately confirmed, by opening L24, that
   PRO-147's quote sits there and not on L11 or L34, so the PRO-128/PRO-147 pair
   is disjoint and legitimate.
3. **PRO-052 and PRO-056 — owned by `A.yml`.** They need the L41 sharing declared
   from their side, and PRO-052's letter-to-lysine mapping needs checking against
   L41.
4. **PRO-283 and PRO-284 — patched by no sibling file.** PRO-060 now points at
   both; the relation is one-sided until they point back. `FG.yml` exists and
   left them alone, so this one needs routing rather than assuming.
5. **The ALLOCATION.md preprint registry** — the orchestrator's. B.md's finding
   that six of eight preprint-read-with-journal-DOI bibkeys are missing from
   `ALLOCATION.md`, and that `magadi2025rps24` sits in the wrong list, is
   untouched here; I changed no `source` field, so nothing in this block file
   bears on it.

## Where the brief or the review is itself wrong

1. **The brief on the bylines** overstates two of the three pairs; MATRIX.md's own
   verdict column makes the Yang side metadata-only for Vidal and Xia and
   corroborates only two of the seven names shared with the 2025 paper. Believing
   the brief would have put a metadata inference into a claim sentence.
2. **B.md on PRO-137's GTEx attribution** — wrong about the study, right about
   L25. Set out above, together with my own error in anchoring it at L91.
3. **B.md on PRO-121's neighbours.** It says PRO-117's 22.4 per cent and
   PRO-118's 18.8 per cent "are the measures that agree across datasets". They
   are not the same quantities as L44's concordant pairs: L44 gives per-gene
   fractions (8.2/8.6 and 14.2/15.3) while PRO-117 gives a fraction of genes and
   PRO-118 a fraction of isoform pairs. PRO-121's note now carries all four
   figures **and** the warning not to line them up as one measure.
4. **PRO-104's existing tier carried the defect**, so it is the one tier in the
   block whose wording I changed rather than only extended: "by the group that
   reanalysed it" is the same framing the claim was faulted for. The experiment
   it names — a secondhand statement of a dataset's composition — is unchanged.
   Flagged because the brief said not to replace a sound tier, and this is the one
   case where I judged the existing text not sound.

## Findings I did not re-raise

B.md reversed 13 of its own findings and I read the list before working. None was
re-opened: PRO-057's inference is mis-anchored rather than fabricated and I
applied the corrected remedy (cite L59, keep "suggest"); PRO-105's metadata is
verifiable in-corpus and I closed the note's open question; PRO-128/PRO-147 is a
legitimate pair, declared rather than flagged as a double count; PRO-136's "2008"
is a database release and not a second date for the work; the ALLOCATION count is
eight, not nine; PRO-060's caption conflict is PRO-284's subject and I
cross-referenced rather than restated it; L76's 183/446 was **not** treated as
PRO-111's denominator; PRO-065 has real support on L234 and needed a
qualification, not a source; PRO-121 is incomplete rather than inverted; PRO-106
is an ambiguity rather than a self-contradiction.

## Gates

Run on the block file and then on a scratch copy of
`11-transcript-to-protein.yml` with this block merged onto it. The `.merged`
marker landed in the scratch directory, so the real block file is still
mergeable.

| check | result |
|---|---|
| `verify_claims.py` on `B.yml` | 3 claims checked, 0 problems; 31 patches skipped |
| `merge_blocks.py --dry-run` | 0 added, 34 replaced, 316 total, **0 problems**; the three whole records report `fields=claim,evidence,note` |
| `merge_blocks.py` onto the scratch copy | same, written; `references.bib` md5 identical before and after |
| `verify_claims.py` on the merged file, **all 316, run to completion in the foreground** | 316 claims checked, **0 with problems**, 0 `[X]` lines |
| `verify_claims.py` on the merged block-B 46 | 46 checked, 0 problems |
| `check_claim_echo.py` on the merged file | 316 claims, 0 reusing a stored quote at 8 words |
| `check_claim_digits.py` on all 46 ids | 30 claims carry a number, **0 with a figure off its cited lines** |

An earlier draft of this report claimed the 316-record run was clean when I had
grepped its output file while the process was still writing and found it empty.
That is the project's own "a failed read is not a finding" error, committed
inside a verification. The run above was executed in the foreground and waited
for.

## The checks no gate performs

**Shingle, six words, every field I changed** against the 82 dumped corpus lines,
every stored quote in the research file, all eight ch11 review reports, and the
orchestrator's brief.

The first run found **35 spans of my own new wording sitting on a corpus line or
a stored quote**, plus about 185 matching reviewer prose. The worst was PRO-131's
claim, which had lifted seven consecutive words from `bio_c9befc916cc2` L5
("models metagenomic rather than human transcript diversity"). **My first version
of the check mislabelled it:** I built the haystack with `dict.update()` after a
per-source `setdefault`, so the REVIEW label overwrote the LINE label and the lift
read as reviewer paraphrase rather than as source text. Rebuilt to keep every
label per shingle, which is how it surfaced.

I then reworded 43 spans in response to it, including all five tiers I had
written close to B.md's proposed wording, PRO-121's two per-gene measures,
PRO-137's two GTEx sentences, PRO-106's inclusion rule, PRO-116's claim opening,
PRO-119's "only genome-wide" phrase and PRO-060's legend numbers. Counting the
word-diff and reviewer fixes below as well, **27 of the 34 entries changed text
after their first draft** — 10 claims and 26 notes — which is measured by
regenerating the pre-rewording version and diffing it field by field, not
estimated.

**Residue left, deliberately:** one span — PRO-059's "from 29.3 to 37.0", a
numeral run and its preposition. Fourteen short non-numeric spans still match a
review report: citation strings ("Kang et al., J Exp Med"), tier boilerplate, and
house-register phrases recurring across several blocks' reports ("which this
record does not cite", "before any chapter sentence rests on"). None carries a
finding. Everything else legitimately shared is numbers, record ids, gene and
dataset names, line labels, and the boilerplate this project requires.

**Word-diff of all 22 rewritten claims** against their previous text. No word was
dropped that changes a meaning; no digit was lost. The diff caught two accuracy
faults of my own that every gate had passed:

- **PRO-131** had become "The largest public predicted-structure database". L5
  says the two databases "together hold hundreds of millions of predicted
  structures" and does not rank them. The superlative was mine. Replaced, and the
  note now says the line does not rank them by size.
- **PRO-121** said the gap closes "once protein hubs are removed" without the
  threshold. L44 removes hubs above vertex degree 5. The claim says so now.

**Four more faults were caught by a reviewer of this pass, after the gates were
clean, and all four are fixed:**

- **PRO-059's direction was reversed.** L24 and L59 say Rps24c is predominantly
  expressed *in* microglia. My claim said it was "the one microglia carry", which
  asserts the converse — that c is microglia's isoform — in a sentence that then
  gives it 22.7 to 29.5 per cent of something at baseline. Now: "the form whose
  expression sits mostly in microglia".
- **PRO-103's name count was wrong.** After naming Sheynkman, Hao and Vidal the
  note said "five further" and "a sixth". The byline recount gives seven exact
  matches plus the Spirohn variant, so it is **four further — Sahni, Balcha,
  Calderwood, Hill — and a fifth** being the variant. Now named individually so
  the arithmetic is checkable.
- **PRO-134's claim carried a fact from uncited lines.** "Not assembled
  comparably" rests on L8 and L10, which this record does not cite, plus this
  project's judgement. Moved to the note, where it already was; the claim now
  says only that the line gives two proportions and no difference between them.
- **PRO-124's claim presupposed a shortfall.** L35 says of NLS/NES motifs and
  other Pfam domains only that they "are not" significantly affected less than
  chance. "The shortfall was not significant" assumes the shortfall; the claim now
  says those classes "showed no such statistically significant effect".

**Tier preservation, checked programmatically** across all 37 already-tiered
records in the block: **7 qualified with their existing text intact** (PRO-101,
PRO-102, PRO-103, PRO-105, PRO-119, PRO-120 — the six the review asked for — plus
PRO-121 on my own initiative), **1 reworded on purpose** (PRO-104, above), and
**29 untouched**. Nine new tiers were written where none existed. **No sound tier
was replaced.**

## Merge-order warning: `MATRIX.yml` patches six of my records

`research/reviews/ch11/corrections/MATRIX.yml`, from the concurrent cross-block
matrix corrections pass, carries note-only patches for **PRO-102, PRO-103,
PRO-109, PRO-111, PRO-113 and PRO-136**. A patch carries the whole `note`, so the
two files collide on those six and the later merge wins outright.

**Checked, and benign in one order only.** For all six, that pass built on this
block's text: its note contains the note in `B.yml` **verbatim as a prefix** and
then appends its own "DECLARED 2026-12-05, cross-block matrix corrections pass"
paragraph. I verified the prefix relation character by character, re-verified it
after my last round of fixes, and found that pass had already picked up my
latest wording — including the corrected "Four further shared names", written one
second before its file was re-emitted. It is tracking this file.

- **Merge `B.yml` before `MATRIX.yml`.** Nothing is lost; the matrix version is a
  superset.
- **Do not merge `B.yml` after `MATRIX.yml`.** That strips the matrix pass's
  declaration paragraphs from all six and silently undoes its work.
- **Re-check the prefix at merge time**, since both files were still being
  written when this was checked.

No other sibling file touches an id in PRO-057..065 or PRO-101..137: `A.yml` 0,
`C.yml` 0, `DE.yml` 0, `FG.yml` 0 overlapping entries.

One consequence worth flagging: that pass promotes the byline evidence to a
record of its own, **PRO-390**. My notes deliberately did not promote it, because
MATRIX.md's verdict column makes the Yang-side names metadata-only and SCHEMA
kind 3 forbids attributing this project's "not independent" reading to a paper.
If PRO-390 is anchored at `PMC11014633` L3 and L145, as those notes say, it can
establish only the two names a document corroborates — Sheynkman and Hao — and a
reader should not take it as settling the other five.
