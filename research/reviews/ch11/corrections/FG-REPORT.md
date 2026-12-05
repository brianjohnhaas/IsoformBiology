# Corrections to blocks F and G (PRO-278 to PRO-386), decisions

Deliverable: `research/reviews/ch11/corrections/FG.yml`, one top-level `claims:`
list, **65 entries over 86 records**. 19 are whole records, because each changes a
`source` or an `evidence` field; 46 are patches carrying `id` plus only the keys
that changed, with no `source` and no `evidence`.
`research/11-transcript-to-protein.yml` was not edited.

---

# 1. MERGE ORDER: resolved, and the order is the only remaining constraint

**Merge `FG.yml` before `MATRIX.yml`.** Verified by running the merge, not by
reading the script:

| order | result |
|---|---|
| base + A + B + C + DE + **FG** + **MATRIX** | **9 added, 253 replaced, 325 claims, 0 problems** |
| base + FG + MATRIX | 9 added, 104 replaced, 325 claims, 0 problems |
| base + MATRIX + FG | **REFUSES on PRO-285.note** |

### What happened, because it is a useful record of two blocks converging

`MATRIX.yml` patches ten records in my range, nine of them on `note:` alone and
PRO-385 as a whole record. `merge_blocks.py` was tightened mid-pass so that a
whole record is no longer licence to drop another block's work: it now refuses
unless the later value **contains the earlier one as an exact
whitespace-normalised substring**.

That guard refused on **PRO-385 and nothing else**, because my patch carried the
only tier that record had, inside its note, and MATRIX's whole record replaced
the claim without it. I did not edit `MATRIX.yml` — another agent's block is not
mine to write — and the two options open to me were both lossy: withdrawing my
patch would drop the tier, and keeping it would drop MATRIX's resolution.

**The MATRIX pass resolved it before I had to choose.** Its current file folds my
note in whole as the first paragraph of PRO-385's note and appends a passage
headed "SUPERSEDED IN PART, AND WHAT SURVIVES IS SAID HERE", which names the
three sentences of mine that are now spent and why, supplies a tier written for
the claim that now stands, and states the merge hazard itself. So the containment
test is satisfied and the refusal is gone. I verified the containment directly:
my 1,986-character note is a verbatim substring of MATRIX's 4,753-character one.

**One mechanical finding worth keeping, because it nearly cost this.** The guard
is satisfied only by *verbatim* containment. A reconciliation that merges two
tier sentences into one — the natural editorial instinct, and what a coordinator
message asked for — would **not** satisfy it, and the merge would still refuse.
Folding the earlier note in whole and annotating what is spent, which is what the
MATRIX pass did, is the shape that both preserves the work and passes the gate.

**Three further notes on the ten collisions.** For the nine note-only records
MATRIX's note is a superset of mine, carrying my text plus its "DECLARED
2026-12-05" author-overlap appendix, so FG-then-MATRIX loses nothing there.
PRO-285 is the record that fixes the order: mine is a whole record and MATRIX's a
patch, so only FG-then-MATRIX keeps both my new `lines: L35,L37,L38` and its
note. And nothing of mine touches PRO-279, the eleventh record MATRIX patches in
my range.

**`A.yml`, `B.yml`, `C.yml` and `DE.yml` carry no id in PRO-278 to PRO-386**, so
there is no other collision in the directory.

**`MATRIX.yml` is a moving target.** It was rewritten twice while I was working,
at 12:16 most recently, and an earlier snapshot of its PRO-385 note did not
contain mine. Anyone re-checking these orders should re-run them rather than
trust this table's timestamps.

# 2. The coordinator's label-swap correction, confirmed independently

The coordinator's message arrived after I had already derived the mapping, and
**it matches what I derived**. For the record, the four legs, all read whole:

- `bio_ea2f2a326e66` **L242**: the transcripts containing 7, 6 or 5 exons "were
  designated as S24b, S24a, and S24c, respectively (we named these as *Rps24a*,
  *Rps24b*, and *Rps24c*, respectively)".
- `bio_ea2f2a326e66` **L41**: "*Rps24a, Rps24b, and Rps24c* encode protein
  isoforms S24-3K, S24-2K, and S24-PKE, respectively".
- `bio_ea2f2a326e66` **L42**, the Figure 3 legend, the coordinator's fourth leg,
  which I opened after the message: "RNA isoforms (*Rps24a*, *b*, *c*), and
  resulting protein variants (S24-3K, 2K, PKE)".
- **120739376 L1**, the 1994 abstract: "one of these cDNA clones (termed S24a)
  lacks the entire exon V sequence (18 nt), and the deduced amino acid sequence is
  missing a C-terminal lysine residue encoded by the other cDNA (S24b)".

So seven exons is the newer `a`, the older `b`, three lysines; six exons is the
newer `b`, the older `a`, two lysines; five is `c` in both.

**I found the inverted bullets before the correction arrived and did not act on
them.** The sentence under them contradicted them, which is what made it
findable. My two records on this, PRO-291's claim and PRO-296's note, were
already right and **I changed neither**. No note or claim of mine maps a letter
onto a lysine count or onto the older scheme except PRO-296's, which I re-read
against L41 and L242 and left alone.

**On PRO-390, which the coordinator asked me to check: it does not over-claim.**
Its claim names Gloria Sheynkman and Tong Hao and nobody else. Its note says
which two names are established on documents (the byline at `PMC11014633` L3 and
reference 42 at L145, which stops at ten names) and names the other five
explicitly as resting on the Crossref-resolved author field of an abstract-only
record with no byline, adding "say metadata-only wherever it matters". It also
declines to assert the Spirohn identity and declines to establish one laboratory
from the affiliation block. **No sentence in it can be read as settling the other
five**, and its two "this project's reading" statements are marked as such. I did
not edit it.

---

# 3. Where the brief and the reviews are wrong

**3.1 `CROSS-BLOCK.md`'s label-swap bullets were transposed.** Covered above; now
fixed by the coordinator.

**3.2 Three journal versions are held in full text, not two.** The brief says two.
`PMC13598158` (PNAS, PAQu), `PMC6379049` (Molecular Systems Biology, the
29-tissue atlas) and `PMC4764583` (eLife, TrIP-seq).

**3.3 The eLife full text was never missing from this corpus — only from one
record.** Neither review caught this. `PMC4764583` is already cited by **PRO-248
to PRO-252**, five records on the same bibkey `floor2016tripseq` in this same
file, all `full_text` with no preprint flag. Only PRO-354 was reading the bioRxiv
abstract. That makes PRO-354's re-anchor a correction to one record rather than a
provenance discovery, and it is the strongest reason to make it.

**3.4 `F.md` overstates PRO-342.** Its finding is that "the claim names a cell line
the source does not". The source does name it. `PMC3248187` **L13**, which I
dumped and read whole, writes **A549** for the same lung carcinoma line in the
earlier Western-blot panel this study overlaps ("cancer cell lines (A549, H1299,
293T, HeLa, MCF10a)"), while L77, L78 and L100 write **A459**. The claim keeps
A549 and L13 is now cited so both spellings are reachable.

**3.5 `G.md` understates the PRO-354 version difference.** It reports the two
abstracts as identical but for one hyphen. There are two differences: `cell
type-specific` against `cell-type-specific`, and `multiple RNA transcript
isoforms` against `multiple mRNA transcript isoforms`.

**3.6 `F.md` and `G.md` are right about all seven headline defects and both tier
lists.** The two reviewers' lists of untiered records (PRO-346; PRO-369, 370,
371, 374, 375, 381, 385) match the brief and each other.

**3.7 The brief's counts.** "24 defects" is the verdict-row total; the note, tier,
caption and declaration items in both reviews are additional, which is why the
worklist came to 65 entries. "Eight more groups are declaration defects"
undercounts what the two reviews document as touching my block; I acted on
fourteen multi-record lines.

---

# 4. The two illegitimate overlaps: my side only

Both have a side in my range. I left both alone, adding no cross-declaration,
because `CROSS-BLOCK.md` is right that a declaration would bless a double count.

- **PRO-385 / PRO-158**, doc 119260823 L1. Verified in the record file: the two
  stored quotes were the same string, byte for byte, under one shared bibkey.
  PRO-385's note as this block wrote it says the relationship exists, says it is
  not legitimate, says it is being resolved elsewhere and tells the chapter not to
  cite the two as two findings. It does not declare the pair. **`MATRIX.yml` is
  the agent resolving it, and has now done so**: it re-points PRO-385 onto the
  authors' concluding sentence, a non-overlapping span of the same line, leaving
  the evidence finding with PRO-158. Three sentences of my note are spent as a
  result and its own note says which; see section 1.
- **PRO-352 / PRO-218**, doc 67740653 L1. Verified: PRO-218's quote is a strict
  prefix of PRO-352's. PRO-352's note says so and says nothing in it should be
  read as declaring it. I did fix PRO-352's separate defect, the unsupported word
  "largest". MATRIX's PRO-352 note reports PRO-218 as having been rewritten onto
  the CCDS and APPRIS agreement, which is the resolution and is not mine.

---

# 5. The three held journal versions, and what I did with each

**Re-anchored: PRO-345 and PRO-346 onto `PMC13598158`.** Every figure in both
claims survives in the published text: L44 carries 7,107, 0.067, 417, 5.9%, 19,
0.3%, 4,056, 0.087, 316, 7.8%, 3,051, 0.041, 101 and 3.3%. `preprint: true` is
dropped. **Only `doc_id` changed in the source block.** I briefly also changed
`journal` to the long form in the PMC `meta.json`; that was wrong and is reverted,
because the DOI never changed, the Crossref block was already right, and PRO-347
to PRO-351 share the bibkey and would have carried a different journal string
under one key. Two gains the records did not have: L35 supplies the cohort (103
subjects, 53 affected, dorsal anterior cingulate cortex gray matter, TMT
proteomics), now in PRO-345's claim; L106 names the statistic as a Pearson
correlation, also now in the claim.

**Both stored quotes had to be re-sliced, and this is the check the brief asked
for.** Neither preprint quote is a substring of the published line:

| record | preprint | published |
|---|---|---|
| PRO-345 | `correlations > 0.3, 5.9%` | `correlations >0.3 , 5.9%` |
| PRO-346 | `4056 unique transcripts /isoforms` | `4,056 unique transcript/isoform pairs` |

PRO-346 is exactly the thousands-separator failure the brief named. Both new
quotes were sliced out of the dumped line by script and tested as
whitespace-normalised substrings before being written.

**Re-anchored: PRO-354 onto `PMC4764583` L10.** Same DOI, same bibkey, and five
sibling records already on that document. `abstract_only` becomes `full_text` and
`preprint: true` goes; the preprint's doc_id and DOI stay named in the note so the
provenance trail survives. The quote was re-sliced for the hyphen. The claim also
regained the restriction it had dropped, "a selected subset of the five-prime
regions".

**The bibliography does not move.** After merging all 65 entries onto a scratch
copy, `build_bib.py` writes 1,190 entries from 12 research files and the result is
**byte-identical to the repository's `references.bib`** under `sort`. `navid2026nagnagvariants
journal` is on its pre-existing unresolved-and-omitted list, which is PRO-375 and
is what that record's note says.

**Not re-anchored, and why.** Each was tested, not assumed:

- **PRO-355, PRO-356** onto `PMC6379049`. PRO-355's quote is not a substring of
  the published abstract — that abstract reports 238 of 9,848 variants instead of
  the preprint's `~2%` and `~7%` — and the published gene counts differ (18,072
  and 13,640 against 17,615 and 13,664), so both counts in PRO-355's claim are
  preprint-only figures. The two records share a bibkey, so moving one without the
  other would give `build_bib.py` one key with two DOIs. Both stay on the preprint
  with the published scope recorded in their notes.
- **PRO-347 to PRO-351** onto `PMC13598158`. PRO-349's quote fails on
  `capture`/`captures`; PRO-350's fails on the spacing before the figure in the
  published L63; PRO-348's sentence is rewritten in the published L35 so its quote
  is not there at all. The published text also drops the preprint's "for the first
  time" from PRO-349's sentence and softens "the model is significant" to "the
  model has low predictive value" at the same R-squared in PRO-347's — I read both
  versions of both lines. All five instead got a self-contained preprint
  declaration, because "preprint: true, as PRO-345" stops meaning anything once
  PRO-345 is no longer a preprint.

**`research/ALLOCATION.md` is out of date on all three** and I did not edit it:
`testa2026paqu` and `floor2016tripseq` belong in its "read in one version, cited
as another" list, and `magadi2025rps24` is in its preprint-only list while every
magadi record now carries the Brain DOI.

---

# 6. Records changed, and what I verified first

### Whole records (19): a `source` or `evidence` field changed

| record | change | lines opened |
|---|---|---|
| PRO-285 | lines L35,L38 → L35,L37,L38, because the claim's exon content is L37's | L34-L38 |
| PRO-288 | lines L32 → L32,L50; commercial-panel provenance into the claim | L32, L33, L50 |
| PRO-307 | **caption anchor replaced**: L27 → L25,L54, new quote from L25 | L25, L27, L37, L44, L50-L54 |
| PRO-311 | lines L67 → L65,L67; legend-only replicate count out of the claim | L65, L66, L67 |
| PRO-314 | lines L51 → L3,L51,L290; **false byline corrected** | L3, L51, L290 |
| PRO-316 | lines L37 → L21,L37; **threshold/complement corrected, twice** | L21, L22, L25, L37, L50 |
| PRO-317 | lines L29 → L29,L30, so the legend the note quotes is cited | L29, L30 |
| PRO-341 | lines L101 → L7,L101; abstract-rounding fact; both shared lines declared | L7, L101 |
| PRO-342 | lines L100 → L13,L100,L101; **the A549/A459 spelling** | L13, L77, L78, L100, L101 |
| PRO-344 | lines L101 → L7,L97,L101; both shared lines declared | L7, L97, L101 |
| PRO-345 | **re-anchored** to PMC13598158 L35,L44,L106 | all three |
| PRO-346 | **re-anchored** to PMC13598158 L44; **tier written** | L44 |
| PRO-354 | **re-anchored** to PMC4764583 L10; "Select" restored | L10, L49 |
| PRO-358 | lines L97 → L97,L98; inverted lead clause removed | L97, L98 |
| PRO-360 | lines L24,L25 → L24,L69; caption denominator out, release in | L24, L25, L69 |
| PRO-367 | lines L31,L33 → L31,L33,L66; **comparator corrected** | L31, L33, L66 |
| PRO-368 | lines L21,L27 → L21,L26; new quote; four figures a note forbade | L21, L26, L27 |
| PRO-382 | lines L74,L78 → L73,L78; "both forms" was legend-only | L73, L74, L78, L79 |
| PRO-383 | lines L82 → L81,L82; retention threshold and genotypes into the claim | L81, L82 |

### The seven headline defects

1. **PRO-314, the false byline.** `PMC13676984` L51 attaches **both** statements —
   the interior insertion and the trimerisation effect — to one reference mark,
   47. L290 gives reference 47 as Moulay and colleagues, Journal of Cell Biology
   2020. L3 gives this paper's own byline whole; no name is shared. So the note's
   "a prior study of theirs" was false, and its split of the two statements across
   two sources was also wrong: they share one citation. The note now says so and
   cites L3 and L290 so the byline comparison is anchored rather than asserted.
2. **PRO-315, the pooled replicates.** L34 gives three pooled replicates at E17.5
   and three at P4-5, then, for P14, P21, P28, P90 and P120, three replicates each
   taken from one gastrocnemius muscle of one animal. The claim's two figures, 69
   at P90 and 66 at P120, come from the unpooled ages. The replicate structure is
   also legend-only, so it came **out of the claim** rather than being corrected
   inside it, and the true structure is in the note with L34 cited. L33 further
   shows the included band in neonatal mouse and rat at percent-spliced-in under
   ten, so the claim now calls the early inclusion weak instead of absent.
3. **PRO-355, the two percentages.** `PMC6379049` L40: the exome, RNA-seq and
   ultra-deep proteomics behind the variant work "were generated for tonsil
   tissue". L42 gives 2.4 per cent at the exome level and 6.7 per cent at the mRNA
   level, with 238 validated out of 9,848 called across 5,527 genes and 3,524
   genotypable from RNA. The claim no longer hangs the rates on the 29 tissues.
   **The cross-cutting note is fixed on my side**: PRO-355's own note reconciled
   this record against PRO-034 by calling its denominator "all variants called
   from exome or mRNA across many tissues", which is the wrong reading; it now
   says one tissue, and it names the matching item in
   `research/reviews/notes-ch11.md` as carrying the same error, because that file
   is not mine to edit.
4. **PRO-343, the conclusion on the wrong evidence.** `PMC3248187` L105 draws the
   tissue-matched-controls requirement from the lung-against-colon spread, and the
   prime-determinant conclusion from fibroblasts holding more PKM1 whether
   transformed or not. The claim's "on that basis" is gone and both conclusions
   now sit on their own evidence, which is what the record's own note already
   said. The "about five-fold" is declared in the note as this project's
   arithmetic on the two ranges.
5. **PRO-316, the threshold read as a flag — and my own first correction of it was
   also wrong.** L21: six of 68 events cleared the authors' ten per cent threshold
   and 40 of 68 moved not at all; L22's legend splits the rest; L37 calls 63 of 68
   "conserved". **63 is 68 less the five investigated**, which means it takes in
   RPLP0, an event that cleared the threshold and was dropped for weak detection,
   as well as the events below the threshold and the three whose difference could
   not be calculated. So "conserved" is neither "unchanged" nor "below the
   threshold". My first fix called all 63 below the threshold, which makes 69 of
   68 when the six are added; the claim now gives the 63, the 6 and the 40
   separately and says what the 63 is the complement of. The legend-only 19 and 3
   are named in the note as unstatable.
6. **PRO-307, the caption as sole anchor.** The sole cited line was the Figure 5
   legend. The body states the result twice, at L25 and L37. The anchor moved to
   L25 with the construct methods at L54, and the quote was re-sliced from L25.
   **The claim also had to shrink**, because the EDTA control, the beta-actin
   control and the twenty-one per cent oxygen exist only in that legend; they are
   now in the note with L27 named, and the 20 millimolar EDTA is anchored at L44.
   The claim now keeps the polysome result and the constructs in **separate
   sentences**, because that the tagged forms in particular were found in
   polysomes is stated only in the legend at L27 and in the discussion at L37,
   neither of which this record cites. L25 was chosen over L37 deliberately, to
   avoid joining the three-record group on L37.
7. **PRO-342, the renamed cell line.** Handled in 3.4; the review's finding was too
   strong and the fix is better for it. L101 is now cited too, because the bladder
   range behind the second half of the claim is there and nowhere else.

### Tiers

**Written where there was none (8).** PRO-346, and PRO-369, 370, 371, 374, 375,
381, 385. Each was drafted from the abstract or the line itself, then checked
against the source, and **I opened all four abstracts I had only dumped** before
finalising. That check changed two of them:

- **PRO-281**'s first draft said "a primary study of how this gene's splicing is
  controlled, by two opposed routes", which understates 155221195: the abstract
  also reports a more stable protein isoform aiding hypoxic survival. Widened.
- **PRO-282**'s first draft said "a primary study of how this gene's isoform
  mixture varies from tissue to tissue". That is the **background sentence** of
  186119947's abstract, not what the study did. The study did cell-type-resolved
  transcript measurement across brain regions and raised an antibody to one
  protein variant, then looked in mouse models and human post-mortem brain. The
  tier now says that, **and the note now warns that the sentence this record
  quotes is the abstract's background framing** while the paper's own finding of
  strikingly cell-type-specific isoform expression is a different sentence in the
  same abstract. Neither review caught this.

**PRO-385's tier string. The MATRIX pass has since folded this into its own
rewrite of the record (see section 1), so it is kept here only as the record of
what this block contributed:**

```
tier: read from the abstract only; an appraisal of how much structural change,
and how much supporting evidence, the alternative products of one pilot
annotation carry, with no counts in the text held here. The record exists to give
the chapter a sceptical reading of the same annotated material its partition is
computed over.
```

**One wrong tier corrected.** PRO-363 called the work "re-analysis of another
group's comparison with the control changed". `PMC12976096` L14 is a Results
heading and L15 is the section under it, reporting measurements these authors
made: a GPS readout of GFP carrying the last 20 residues of wild-type proteins,
plus a screen of 58-residue termini in HEK293T cells. Nothing of the earlier study
was re-processed. The new tier says what was run and against what control. The
rewrite had dropped the four gene names and their directions from the note; they
are restored, with a sentence saying the claim does not name them.

**Five tiers that described the researcher rather than the study.** PRO-281 and
PRO-282 ("provenance check against the published version"), PRO-306 and PRO-318
("scoping a source that cannot be checked further here"), PRO-305 ("provenance of
a cited statement"). Four take "read from the abstract only" plus what the study
did. **PRO-305 does not**, because it is a full-text record; its tier now
describes what the source does, which is to make a positional statement carrying
one citation to another group's proximity-labelling work.

**One incomplete tier.** PRO-310's named the targeted mass spectrometry, which is
real and on L20, but omitted the decay-inhibitor experiment and added a tissue
distribution the claim does not make. Corrected, with the uncited L51-L53 named.

### Shared anchors and declarations

Declared from my side on fourteen lines: `bio_ea2f2a326e66` L242 (PRO-291, 292,
293 now name all six records including PRO-053 to PRO-055), `bio_ea2f2a326e66`
L28 (PRO-305), `PMC7025504` L37 (PRO-302, PRO-304, PRO-316), `PMC12686416` L37
(PRO-285 and PRO-286, declared on **both** sides because both are mine),
`PMC3248187` L7 (PRO-341 and PRO-344, both sides) and L101 (PRO-341, PRO-342 and
PRO-344, a three-way group my own changes created by citing L101 on PRO-342, and
declared on all three sides because all three are mine), `PMC13598158` L44
(PRO-345, PRO-346, both sides), `bio_0f3300f277ba` L37 (PRO-349), `39616461` L1
(PRO-355), `103387344` L1 (PRO-369), `PMC12976096` L24 (PRO-360, PRO-362),
`PMC7392665` L24 (PRO-364), `PMC7392665` L33 (PRO-366, PRO-367), `PMC3250501`
L13 and L17 (PRO-376).

**Two records naming the wrong third sharer.** PRO-302 and PRO-304 both named
PRO-305 as the third record on `PMC7025504` L37. PRO-305 is on
`bio_ea2f2a326e66` and shares no line with either. The third record is PRO-316,
which declared both of them and was declared by neither. All three now name each
other.

**One note falsely denying a shared line.** PRO-305's said it "shares document
with PRO-062 but not its line". Its own `lines:` is `L28,L147` and both PRO-061
and PRO-062 cite L28. Verified against the record file. The pair is legitimate,
because PRO-305's quote is sliced from L147 and holds no span on L28, and the note
now says that instead of denying it.

**One mis-numbered duplicate.** PRO-291's note said L242 is duplicated as L311. I
dumped L242-L243 and L310-L311 and diffed them: the files are identical but for
the timing line, so L310 duplicates L242 and L311 duplicates L243, which is
PRO-294's line. Corrected.

### The rest, by kind

- **Notes wrong about the study they name (four).** PRO-314 (byline, above),
  PRO-365 (two thirds borrowed from the skipped fraction's denominator — matched
  units give just over half, and the note now names which denominator each figure
  belongs to), PRO-360 ("those authors do not say which release they used" — L69
  names `Homo_sapiens.GRCh38.pep.all.fa`, December 2022), PRO-368 (forbade four
  figures sitting on L26, one line above where the record stopped).
- **Notes that forbade a true statement.** PRO-285's "the direction must not be
  asserted" and PRO-318's "unestablished by any source that can be read". Neither
  was promoted and neither was simply deleted: under SCHEMA a rule in a note
  cannot become a claim, so **the claims were rewritten so the rule is not
  needed**. PRO-285's claim now names which form carries which exons — which is
  why that record had to start citing L37 — and PRO-318's note is brought down to
  PRO-303's wording rather than removed.
- **Project judgement taken out of claims.** PRO-305 (the two-document
  synthesis), PRO-349 (the model-estimate inference), PRO-350 (plural
  generalisation from one method), PRO-352 ("largest"), PRO-361 ("Most"), PRO-384
  ("very few"). Each is now in the note, marked as this project's.
- **Qualifiers restored to claims from notes.** PRO-359, PRO-365, PRO-367,
  PRO-383, PRO-384, PRO-353, PRO-288.
- **Qualifiers restored by narrowing a claim.** PRO-290, PRO-308, PRO-353,
  PRO-354, PRO-357, PRO-358, PRO-366 (note only), PRO-378, PRO-382.
- **Five stale `RESOLVE_FROM_DOI` notes.** PRO-282, 296, 306, 308, 318 each said
  authors and journal are unresolved. All five source blocks are filled and marked
  `metadata_source: crossref`. **The literal string is removed from all five**
  rather than narrated, keeping only the true residue: the abstract-only
  `meta.json` holds neither key. The one note that still contains the literal is
  PRO-375's, correctly, because that record's `journal` field genuinely is that
  literal and should stay. PRO-282's "ACTION FOR THE ORCHESTRATOR" is also done:
  PRO-052 to PRO-062 all carry `10.1093/brain/awag166`, verified in the record
  file.
- **Inter-note inconsistencies.** PRO-304 said the 2015 structure "was not
  retrieved here"; PRO-318 cites it as 66160739. PRO-304 also described the
  surface-accessibility clause as attributed in text to that structure; L37 read
  whole shows the clause carries no reference mark and the citation closes the
  next sentence. Both notes now agree and PRO-318's claim asserts neither reading.
- **PRO-362 and PRO-366.** The pairing built an inter-laboratory contradiction out
  of PRO-366 being single-direction. `PMC7392665` L33 closes with those authors
  saying not all extended carboxy-termini reduce stability, and attributing part of
  the reduced basal expression to codon use. Both notes now report what each study
  measured rather than a dispute.

---

# 7. Flagged and left alone

| item | why |
|---|---|
| PRO-158/PRO-385 and PRO-218/PRO-352 overlaps | a separate agent is resolving them, and it is `MATRIX.yml`; adding a declaration would bless a double count |
| PRO-279, and MATRIX.yml's other entries | another agent's block; reported, not edited |
| PRO-390 | checked at the coordinator's request and sound; not edited |
| PRO-298 to PRO-301, `papers/` path on a protein entry | `F.md` is right that paperclip's citation-URL form names no protein kind, so there may be no correct form; I could not test whether the URLs resolve, and this is probably the project's convention |
| PRO-298's `build_bib.py` note | the entry type keys off the journal string rather than `source_type`; an orchestrator fix |
| PRO-375's literal `RESOLVE_FROM_DOI` journal | correct process: Crossref has no container title for an SSRN identifier, and `build_bib.py` confirms it omits the field. The note says the placeholder will still reach the bibliography |
| PRO-303 | its note is right, including its reason for keeping the deposited-structure observation in `leads`; PRO-318's stronger prohibition was brought down to it instead |
| `research/reviews/notes-ch11.md`, `research/ALLOCATION.md` | not in my deliverable; both named in the notes that depend on them |
| PRO-005, PRO-034, PRO-044, PRO-045, PRO-053 to PRO-055, PRO-061, PRO-062, PRO-158, PRO-218, PRO-248 to PRO-252 | outside my range; each is named in the note of the record of mine that depends on it |
| `leads` entries | `FG.yml` has no `leads:` list, so the caption-only facts taken out of claims are recorded in the notes with their legend lines named: PRO-315 L34, PRO-311 L66, PRO-316 L22, PRO-360 L25, PRO-368 L27, PRO-382 L74, PRO-307 L27 |

### Records I did not verify against their lines

**PRO-283, PRO-284, PRO-295, PRO-297, PRO-312, PRO-313, PRO-372, PRO-373 and
PRO-379 carry no entry in `FG.yml` and I took the reviewers' `ok` verdicts for
them.** I did not open their cited lines. An earlier draft of this report said
they were verified; that was false. The records I did read against their lines are
the 65 in the deliverable plus PRO-286, PRO-287, PRO-289, PRO-290, PRO-291 to
PRO-294, PRO-296, PRO-302 to PRO-305 and the out-of-range lines listed in
section 8.

### Two open items that need their own records

Both are kind-1 facts that now sit in a note on a **different document** from the
one the record cites, which is the one shape a note cannot fix:

- **PRO-355's tonsil scope** rests on `PMC6379049` L40 and L42, while the record
  cites `39616461` L1. A record citing the published document is the only way to
  make the scope citable.
- **PRO-386's shared pipeline** rests on `PMC12047184` L60, while the record cites
  `PMC8892804` L3. Same shape. `CROSS-BLOCK.md` makes the related point about
  PRO-005, whose own cited line carries the attribution.

---

# 8. Gates

Run on the real base for the dry run, then merged onto a scratch copy of the
repository tree and re-run there, so that no `.merged` marker was left beside the
real `FG.yml` and the real `references.bib` was never rewritten. Gate output was
redirected to files and grepped, never piped through `tail` or `head`.

| gate | result |
|---|---|
| `merge_blocks.py --dry-run` | 0 added, 65 replaced, 316 claims total, **0 problems**; 19 replaced, 46 patched |
| `merge_blocks.py` on scratch tree | same, plus `references.bib: 1190 entries from 12 research files` |
| `build_bib.py` run separately, full output | 1,190 entries; the 12 unresolved fields are all pre-existing; `references.bib` **byte-identical to the repository's** under `sort` |
| `verify_claims.py` after merge | **316 claims checked, 0 with problems** |
| `check_claim_echo.py` after merge | **316 claims checked, 0 reusing a stored quote at 8 words** |
| `check_claim_digits.py` after merge | 187 claims with a number; 8 carrying a figure not on the cited lines |
| `check_stale_notes.py` after merge | 3 sentences, 2 of them on my ids, **both false positives** of the kinds the script documents: PRO-289's note names PRO-296 and the year 1994 in one breath, and PRO-378's note names PRO-377 beside this record's own 28 per cent |

**The digits findings, which the gate itself calls questions rather than
verdicts.** Six of the eight are outside my block and pre-existing. My changes
**cleared two pre-existing flags** — PRO-344's `25`, now that L7 and L97 are
cited, and PRO-346's `0.3`, now that it is anchored on the published line — and
introduced two, both in the gate's own documented benign classes:

- **PRO-368's `461`.** `PMC7392665` L26 writes that count in words, "Four hundred
  sixty-one", not in digits. Said so in the note.
- **PRO-384's `22,479`.** `PMC13136898` L70 prints its thousands with spaces,
  `22 479` and `471 196`, which the gate's comma/no-comma variants cannot reach.
  Said so in the note. Its `32,110` and `471,196` were already flagged for the
  same reason before this pass.

PRO-348's `79,040` remains flagged and is not mine to fix by re-anchoring, since
its quote is not in the published L35.

---

# 9. Self-checks beyond the gates, including where they caught me

**Shingled every changed field at six words** against the dumped source lines,
every stored quote in the chapter file, and both review reports.

**The first draft was contaminated and had to be reworked.** It carried **117
newly introduced six-word runs of source wording** and **565 of reviewer
phrasing**. Claims were among them: PRO-353's carried a nineteen-word run of its
own abstract, and PRO-355, PRO-358, PRO-367, PRO-368, PRO-378, PRO-383 and
PRO-384 each carried shorter ones. I rewrote 108 passages across 60 records in
four passes and re-shingled after each.

**Residue left, and it is all declared.** Source-line: three phrases kept inside
quotation marks because the note is about the authors' wording (PRO-285's "three
additional amino acids (PKE)", PRO-354's "at least for the panel tested here",
PRO-376's "comparable power to detect each of the major types of alternative
splicing events"); one anatomical name (PRO-345's dorsal anterior cingulate cortex
gray matter); one standard technique name (PRO-318's single-particle
cryo-electron microscopy and atomic model building); one number pair (PRO-355's
18,072 and 13,640). Reviewer-only: record-id lists, one DOI, numbers, two author
names, PRO-310's quotation of its own claim, and the string
`tier: read from the abstract only`, which the brief itself prescribes.
**Stored-quote overlap: zero**, consistent with `check_claim_echo.py`.

**Word-diffed every rewritten claim and every rewritten note** against its
previous text — 36 claims and all 65 notes. The claim diffs were clean. **The note
diffs found three load-bearing sentences dropped without replacement** and all
three are restored: PRO-318's statement that this is the only thing in the corpus
cutting against PRO-303, PRO-354's preprint doc_id and DOI, and PRO-385's
statement of why the record exists. PRO-363's four gene names were a fourth, found
the same way. I had diffed only the claims in the first instance, which is how all
four survived to be found.

**Diffed every document-and-line label in the output against the reads I made.**
This check earned its place twice.

- The first run found **eight labels I had not opened**: `PMC4764583` L49,
  `PMC4066770` L6, `PMC13136898` L14, `PMC12047184` L3 and L60, `PMC8892804` L3,
  and two false positives where a sentence said "the same document" instead of
  naming it. I opened all six lines. All six held, and two improved what I wrote:
  `PMC12047184` L60 says the WTC-11 data went through a pipeline those authors had
  previously published and cites Miller and colleagues 2022 for it, which is the
  very paper PRO-386 quotes — so the dependence PRO-386 records rests on a line
  rather than on a byline comparison. `PMC4764583` L49 carries the restriction
  "at least for the panel tested here", now in PRO-354's note.
- **The check was itself too weak**, because it counted a line as opened if I had
  dumped it to a file, and a dump is not a read. Six more lines were dumped and
  never displayed, or seen only through a truncating grep: `PMC3248187` L13,
  `PMC7025504` L44, `PMC7392665` L31, `bio_0f3300f277ba` L28, and the abstracts
  155221195, 186119947, 29785618, 66160739 and 120739376. **I opened every one of
  them.** Two findings changed as a result, both tiers, and they are in section 6:
  PRO-281's was too narrow and PRO-282's was written off the abstract's background
  sentence. `PMC7392665` L31 settled which group is the 80 and which the 36
  (P-rich n = 80, P-decreased n = 36), confirming PRO-367's claim.

After the fixes, **every line label in the output is a line I opened**, 140
(document, line) pairs in all.

---

# 10. Method, including where I broke it

Reads were dumped once each to `scratchpad/corrFG/lines/`, a subdirectory named
for my own block, and read from the dumps; those files were then the corpus for
the shingle check. New quotes were sliced out of the dumped lines by a script and
tested as whitespace-normalised substrings before being written, and `FG.yml` was
generated and amended by script rather than hand-edited, so no quote was retyped.

**I must disclose two truncated reads, because an earlier draft of this report
said there were none.** Two within-document greps were piped through `cut`: `cut
-c1-160` on `grep -nE "A549|A459"` over `PMC3248187`, and `cut -c1-200` on `grep
-nE "EDTA|cycloheximide"` over `PMC7025504`. **One finding rested on the first
of them** — the A549 spelling at L13, which is the basis for calling `F.md`'s
PRO-342 verdict too strong, and which is now a cited line on that record. I
re-read L13 and L44 whole before finalising and both held. Nothing else in this
report or in `FG.yml` depends on a truncated read.

Within-document greps were written with the case spelled out rather than relying
on `-i`: `A549|A459`, `EDTA|cycloheximide`, `regress|Regress`. The last of those
is why PRO-345's note no longer says that neither version of the PAQu paper
describes its first layer as a regression: the token is present in both
documents, so the statement is scoped to the lines the record cites instead.
