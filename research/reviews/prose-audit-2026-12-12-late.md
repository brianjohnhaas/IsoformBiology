# Audit — the prose written into eight chapters, the front matter and one figure after `b250706`, late on 2026-12-12

Reviewer pass over every change to `chapters/*.qmd`, `index.qmd` and
`figures/MANIFEST.yml` in the twenty-five commits from `b250706` (exclusive) to
`8fa8653`. Every chapter line cited below was opened at `HEAD` at the time of the
pass. Nothing was edited; nothing was staged or committed.

No source-paper text is quoted. Quotations are of the chapter, of record `claim`
sentences and of record `note` fields, all of which are this project's own prose.
Stored `evidence.quote` spans were read during the audit and appear nowhere here.

**Revision pinned: every line quoted below was re-read at `8fa8653`, which was
`HEAD` when this report was saved.** The repository moved twice under the pass.
`c3d6fee` ("chapter 1 figure: the left axis turned an efficiency into a
proportion of stops") landed early and is in scope. `8fa8653` ("chapters 1 and 4:
a fresh model's close read, and six headings that were not headings") landed
late, rewrote chapters 1 and 4 wholesale, and **fixed both of the chapter 4
defects this pass had found independently** — see §6. Line numbers in §1, §2, §4,
§5, §7, §8 and §9 are `8fa8653`'s; the chapter 1 numbers moved by about four
lines under it and are re-derived here.

**What I did not read.** `8fa8653` landed 131 edits across chapters 1 and 4 and
is in scope. I re-read it only where this pass had already cited a line, plus a
full read of chapter 4's three disclosures (§6). **Its other chapter 1 and
chapter 4 edits are unreviewed here**, and its own hand-backs are at
`research/reviews/ch01/fable-read-2026-12-12.md` and
`research/reviews/ch04/fable-read-2026-12-12.md`.

**In flight, not audited.** At the moment this report was saved,
`chapters/03-plants-fungi-other.qmd`, `05-long-reads.qmd`, `06-cancer.qmd`,
`07-neuro-mendelian.qmd`, `08-singlecell-spatial.qmd`, `09-catalogs.qmd`,
`10-variants-qtl.qmd`, `11-transcript-to-protein.qmd`,
`12-proteoforms-drugs.qmd`, `13-accounting.qmd` and `99-glossary.qmd` were all
modified and uncommitted in the working tree, by another agent. **I audited
`8fa8653` and did not read the uncommitted text**, so any finding below may
already be repaired there. Whoever works this list should diff it against the
working tree first.

**A note on the boundary.** `b250706` resolves, so the brief's primary
instruction governs and the scope is all twenty-five commits of
`b250706..8fa8653`. The brief's fallback — "everything after the commit titled
*chapters 1 and 11: four verdicts wider than the overlaps behind them*"
(`ca184d4`) — would have been a narrower set: `ca184d4` is nineteenth of
twenty-five in `git log` order, so the fallback would have dropped the seven
oldest commits in range, among them all four chapter 2 commits, both chapter 12
commits, the chapter 11 commit and the `index.qmd` commit. **Those are reviewed
here** (§6, §7, §8), and the fallback should be read as the narrower of the two.

Per file:

| file | commits in range |
|---|---|
| `chapters/01-foundations.qmd` | `c3d6fee`, `f7d66a6`, `8540b63`, `ca184d4` |
| `chapters/02-animals.qmd` | `394b352`, `c05201a`, `2737ab8`, `a42594b` |
| `chapters/04-technology-arc.qmd` | `d47c8fc` |
| `chapters/05-long-reads.qmd` | `9593ad3`, `b3bd4f3`, `0d33598`, `5d52b56`, `cbb9eb4`, `6a4822e`, `0dd7f0f`, `a228d8c` |
| `chapters/06-cancer.qmd` | `2db4f1d` |
| `chapters/11-transcript-to-protein.qmd` | `ca184d4` |
| `chapters/12-proteoforms-drugs.qmd` | `5abd9b2`, `552b62a` |
| `chapters/13-accounting.qmd` | `73016df`, `76aa128`, `028db1a`, `5abd9b2` |
| `index.qmd` | `a228d8c` |
| `figures/MANIFEST.yml` | `c3d6fee`, `f7d66a6` |

---

## Summary of what is wrong

Audited at `8fa8653`. **Eight further commits landed while this was being
written**, taking `HEAD` to `ccc2bb7`, and a parallel reviewer reached several of
the same conclusions independently — `ccc2bb7` is titled "chapter 12: I wrote a
laboratory identity both records explicitly refuse" and `4935a3c` "chapter 13
and the glossary: I added two rows tonight and recounted nothing".

So every entry carries its status, re-checked by grep at `ccc2bb7`: **STANDS**
(the sentence is still in the chapter), **GONE** (the sentence is no longer
there; I confirmed its absence, not the quality of what replaced it, so read the
replacing commit before acting), or **FIXED** (repaired in a commit I read).

**Chapter 2 was touched by none of those eight commits, and all six of its
findings stand.** That is where the unspent value of this report is.

For the full-text statuses: items 2, 3, 5, 6, 7, 9, 10, 11, 12, 13 and 17 are
GONE; items 1, 8, 14, 15, 16 and all five "smaller" items STAND; item 4 was
FIXED by `8fa8653`. All three figure findings stand.

**Wrong numbers and counts, four — one standing, two gone, one fixed.**

1. **STANDS** — `02-animals.qmd:641`, "the one full-text source is a review". The
   Bcl-x section has **three** full-text sources and all three are reviews; two
   of them were added to the section two commits earlier in this range and sit
   eight and ten lines below the sentence (§5).
2. **GONE** — `13-accounting.qmd:128-129`, "Four of the rows are cell lines or
   exogenous assays rather than tissue". At least **five** on the sentence's own
   apparent rule, and the fifth is the row added in the same commit range (§1).
3. **GONE** — `13-accounting.qmd:145-146`, "for three of the eight tagged rows a
   peer-reviewed version has since appeared". True of **one** (§1).
4. **FIXED by `8fa8653`** — `04-technology-arc.qmd`, "three names against two"
   for two papers mentioned in the opposite order. Found independently here and
   by that commit's reader (§6).

**Statements their records do not support, two, both gone.**

5. **GONE** — `05-long-reads.qmd:172-186`, "the two measurements this book holds
   were made on the same platform" and "on the same single-molecule platform".
   No record names a sequencer for the mouse study; `LR-041` gives a capture
   method and `LR-042` gives Helicos for the other. The "dispute" is also written
   from a lead, and it is a different dispute from the one that lead records (§2).
6. **GONE** — `13-accounting.qmd:67`, the 1.12 cell reading "a ratio of two
   totals", where `FND-034` and `01-foundations.qmd:2190-2192` both say "an
   average factor" (§1).

**Relations and promises wider than the evidence behind them, six — one standing.**

7. **GONE** — `12-proteoforms-drugs.qmd:161`, "one document establishes that
   they are one laboratory's", where `DRG-151` — the record written for this
   sentence — says "it does not say that the people on the other two bylines work
   in that laboratory" and that the name-to-laboratory step "stays this project's
   reading" (§4).
8. **STANDS** — `02-animals.qmd:644`, "The two sides of that argument are not two
   parties", over **one** shared printed name string. The same construction was
   struck twice in chapter 11 by the evening audit and rewritten tonight in both
   places (§5, §8).
9. **GONE** — `13-accounting.qmd:23-24`, "Six rows round a figure into words, and
   the section named in the row gives the figure those words round". The second
   half holds for **two** of the six; for the other four no record carries a
   sharper figure (§1).
10. **GONE** — `13-accounting.qmd:42` under the heading "Isoform effects with no
    gene-level signal". The new row's denominator is gene-level leads, so its
    complement runs the reverse of the table's subject, and `:44` still said "Two
    rows point the opposite way" when three did (§1).
11. **GONE** — `13-accounting.qmd:80-81`, "The ENCODE4 panel put the figure
    higher", setting `ANM-033`'s 35 per cent and `CAT-005`'s 73.0 per cent in one
    series across three differences of definition (§1).
12. **GONE** — `05-long-reads.qmd:97-98`, "most of the benchmark and
    quantification figures in this chapter come from that set", where
    `ALLOCATION.md:176-178` gives six of thirteen quantification sources (§2).

**Wrong or missing referents, three, two of them standing.**

13. **GONE** — `05-long-reads.qmd:104-107`, "the rare-disease framework of
    `@sec-gtex-lr`" names `abood2024longread`, a bone-mineral-density
    proteogenomics study; nothing in that section concerns rare disease (§2).
14. **STANDS** — `01-foundations.qmd:2019-2020`, "Those two bounds" sits after
    the figure, with "two partitions" as the nearest antecedent, and names
    neither of the two bounds the figure actually pairs (§3).
15. **STANDS** — `06-cancer.qmd:1066-1068`, the repaired TMEM14C sentence and the
    sentence beside it now rest the word "seven" on two different sets (§7).

**Facts behind a citation that only a note holds, one, standing.**

16. **STANDS** — `05-long-reads.qmd:501-508`. Nanopore, one human chromosome and
    randomly subsampled all sit behind `[@kovaka2019stringtie2]` on `LR-118`'s
    note; the claim says only "one chromosome's annotation". All three are kind 1
    and promotable (§2).

**This project's apparatus in published prose, one, gone.**

17. **GONE** — `13-accounting.qmd:129-130`, "one record says in terms that
    nothing in it is a measurement made in tissue". Third instance of a defect
    the evening audit reported twice (§1).

**Smaller, all standing:** `02-animals.qmd:711` drops `ANM-108`'s "evenly";
`02-animals.qmd:754` leaves one relayed review finding unattributed beside three
that are attributed; `05-long-reads.qmd:72-73` swaps one unanchored qualifier
("historically") for another ("widely used"); `06-cancer.qmd:581` makes a
laboratory attribution from Crossref metadata without the declaration
`index.qmd` requires; `06-cancer.qmd:263-265` trades a promotable note-sourced
mechanism for "On this book's classification".

**Figure verdict:** `figures/nmd-rule-scope.svg` passes `check_fig_text.py` with
zero failures, every one of its nine numbers reproduces exactly, the committed
SVGs are byte-identical to what the script draws apart from clip-path ids and a
timestamp, the dark variant carries identical text, and both render cleanly.
**Two things pass the gate and still mislead a reader.** Its left-panel
denominator label says "across 9,769 human tumours", which `FND-267`'s note says
is the cohort compiled and *not* the denominator of the efficiencies (2,840
stops in 1,900 genes from 1,271 patients is) — and the gate licenses the token
because it is in the claim. Its footer calls the left panel "a measured
efficiency" against the right's "model's attribution", where `FND-267`'s note
says those percentages are model-normalised too. Also, the drawn string says
"101,781 transcripts" where `FND-274` says protein-coding transcripts. **The
figure is untouched in the working tree, so all three stand.**

**A finding of the evening audit I withdraw:** `13-accounting.qmd:69` "EST-era
comparison" was reported there as asserting a method no record states.
`ANM-009`'s claim contains "the human EST record", and `git log -S` puts that
wording in the record since `b49d9d1`, well before this range. No fix is owed.

**The single sentence I would fix first, of those still standing:**
`02-animals.qmd:641`, "Five of the primary reports behind this section were read
here as abstracts, and the one full-text source is a review, which is a limit on
how finely the disagreement can be characterised." It is a disclosure whose job
is to tell a reader how much of a contested mechanism rests on reviews, it
undercounts by two in the direction that makes the chapter look better, and both
counterexamples are cited within ten lines of it. (The sentence I would have put
first, `12-proteoforms-drugs.qmd:161`, was removed by `ccc2bb7` while this report
was being written.)

## 1. Chapter 13 — the tables

Both tables now hold 24 data rows, fifteen in the first and nine in the second.
`check_accounting.py` reads only the Figure cell's digits, so the promise
sentences, the Assay column, the Home column and the closing disclosure are
unguarded by construction, and all four took changes tonight.

### DEFECT — `13-accounting.qmd:67`, the cell disagrees with its own home chapter

```
chapter says (:21-23): "Each row gives a figure in the unit its source used,
  what that figure counts, and the section where the result is stated in full.
  Nothing in it is averaged or pooled."

chapter says (:67): "| 1.12 | expressed transcripts against genes, as a ratio
  of two totals | primary tissues | @sec-scale |
  [@gonzalezporta2013dominanttranscript] |"
```

Before tonight the cell read "expressed transcripts per gene, averaged".
`028db1a`'s own body lists this as one of "three Assay cells corrected against
their records: ... a ratio of two totals rather than an average". The record it
was corrected against says the other thing:

```
FND-034: "Expressed transcripts outnumbered genes by an average factor of 1.12
  in primary tissues, barely more than one transcript for each gene."
```

And so does the home chapter the row points at:

```
01-foundations.qmd:2190-2192: "... an average factor of 1.12 in primary tissues,
  barely more than one transcript for each gene"
```

"An average factor" and "a ratio of two totals" are not the same quantity, and
the change ran away from the record rather than towards it. `ALLOCATION.md:104-105`
settles which side is the bug: "If a number in that chapter disagrees with its
home chapter, the home chapter is right and the table is the bug."

The reason the word was in the way is visible two lines up: the intro promises
"Nothing in it is averaged or pooled", which is false for this row whichever
wording the cell carries, because the figure the source reports is an average.
The honest repair is to restore "averaged" to the cell and narrow the promise to
what `ALLOCATION.md:99-102` actually forbids, which is averaging *across rows*:
"Nothing here is averaged or pooled across rows."

### DEFECT — `13-accounting.qmd:23-24`, a promise four of its six instances do not keep

```
chapter says: "Six rows round a figure into words, and the section named in the
  row gives the figure those words round."
```

Six is the right count: `:30` "roughly a quarter", `:31` "about seven in ten",
`:32` "about a third", `:33` "about half", `:34` "about a tenth", `:36` "a
fifth". **The second half holds for two of them.**

| row | words | the home section says | gives the figure those words round? |
|---|---|---|---|
| `:31` | about seven in ten | `08-singlecell-spatial.qmd` `@sec-isoform-only`: "About 71.9 per cent of genes" | **yes** |
| `:32` | about a third | same section: "28,469 showed no differential expression of the gene. That is 34.7 per cent" | **yes** |
| `:30` | roughly a quarter | `06-cancer.qmd` `@sec-invisible-switches`: "roughly a quarter of the tumour-side transcripts" | **no — the same words** |
| `:33` | about half | `@sec-isoform-only`: "only about half of the isoforms differentially expressed within a cluster" | **no — the same words** |
| `:34` | about a tenth | `08-singlecell-spatial.qmd` `@sec-sc-apa`: "Only about a tenth of differential 3' UTR events" | **no — the same words** |
| `:36` | a fifth | `10-variants-qtl.qmd` `@sec-isoform-qtl`: "A fifth of those had no significant link" | **no — the same words** |

The home chapters are not at fault; `CAN-002`, `LR-035`, `SCS-025` and `VAR-019`
each report the rounded value and no sharper one, so there is no figure to give.
This is a sentence asserting that evidence exists at a precision no record
carries — the shape both earlier audits found most of — and it is a promise a
reader can and will test by following one cross-reference. Honest form: "Six rows
round a figure into words; for two of them the home section gives a sharper
figure, and for the other four the source itself reports only the rounded one."

### DEFECT — `13-accounting.qmd:42`, a new row whose complement runs the other way, under a heading that says it does not

```
chapter says (heading, :19): "## Isoform effects with no gene-level signal"
chapter says (:42): "| 11 to 25 per cent | gene-level lead variants in linkage
  disequilibrium above r-squared 0.8 with a transcript-level lead on the same
  samples | stem-cell derived macrophages | @sec-isoform-qtl |
  [@alasoo2019promoter] |"
chapter says (:44): "Two rows point the opposite way from the rest and are easy
  to misread."
```

The Figure and What-it-counts cells are exact against `VAR-353` ("only 11 to 25
per cent of the lead variants found on gene read counts were in linkage
disequilibrium above an r-squared of 0.8 with a lead variant found at transcript
level, whichever transcript-level method was used"), and the home section
`10-variants-qtl.qmd` states it in full. The Assay cell matches `VAR-349`
("induced-pluripotent-stem-cell derived macrophages"). **Two things are wrong
around it.**

1. It is a *third* row whose figure is the share that overlaps rather than the
   share that does not, and the paragraph at `:44` still says two, naming only
   Fansler and Tzaban. The row was added in `76aa128` and the paragraph beside it
   was not touched — the under-fixed-table-beside-the-prose shape of
   `AGENT-BRIEFS.md:1385`, with the direction reversed.
2. Worse, **the complement is not the table's quantity at all.** The denominator
   is gene-level leads, so 75 to 89 per cent is *gene-level* signal with no
   transcript-level counterpart, not isoform effect with no gene-level signal.
   Under that heading a reader takes it for the latter. The row either needs its
   direction stated in the cell or it belongs outside this table.

`VAR-353`'s note also records that the replication criterion takes no account of
which way the variant pushes, and works an example in which a reversed call still
counts as replicated. In a table whose row at `:39` now carries its confound in
the Assay cell, this one carries nothing.

### DEFECT — `13-accounting.qmd:128-129`, "Four of the rows"

```
chapter says: "Four of the rows are cell lines or exogenous assays rather than
  tissue, and one record says in terms that nothing in it is a measurement made
  in tissue."
```

Counting rule applied: a row counts if the material named in its own Assay cell,
or in a claim for its bibkey, is a cell line, a stem-cell-derived culture, or an
assay run on exogenously expressed constructs. On that rule: `:35` (67
immortalised B cell lines, `VAR-016`), `:40` (`PRO-105`: "all on exogenously
expressed clones", yeast and mammalian hybrid assays), `:42` (stem-cell derived
macrophages, `VAR-349`), `:71` (one mouse cell line, `PRO-020`) and `:73`
(stem-cell derived macrophages, `VAR-349`, `VAR-350`). **That is five, not four.**

The fifth is `:42`, the row `76aa128` added in the same commit range as this
sentence — the sentence was written in `73016df`, one commit later, and still
says four. Two rows I deliberately did not count, and the sentence would need a
rule to exclude them too: `:38` (GEUVADIS), because `VAR-369`'s note records that
the document never uses the word "lymphoblastoid" and the claim does not state
the material; and `:41` (the ENCODE4 panel), whose composition I did not check
against `CAT-001`–`CAT-006`. So five is a floor, not a count.

### DEFECT — `13-accounting.qmd:129-130`, this project's apparatus in published prose

The same sentence ends "and one record says in terms that nothing in it is a
measurement made in tissue". The fact is real and is `VAR-016`'s note ("these are
immortalised cell lines from healthy donors of one ancestry, so nothing here is a
measurement made in tissue"), so the content is sound. But **"one record says" is
this project's internal apparatus**, and a reader has no records. This is a third
instance of the defect the evening audit reported twice
(`12-proteoforms-drugs.qmd:438` "is not stated in the record",
`02-animals.qmd:189` "Of the thirty records behind this section"). The publishable
form names the row: "and the B cell row is immortalised cell lines from donors of
one ancestry, so nothing in it was measured in tissue." ("says in terms" is also
not idiomatic for what is meant.)

### DEFECT — `13-accounting.qmd:141-146`, the closing disclosure

```
chapter says: "Several of the strongest figures above are preprints or
  abstracts, and the table marks each one. There is no list elsewhere in this
  project that collects them all, so the tags in the table are the record. A
  number from a preprint is not wrong. What a preprint tag means here is that
  these lines were read in a preprint, and for three of the eight tagged rows a
  peer-reviewed version has since appeared."
```

Dropping the pointer to `ALLOCATION.md` was right: that file says so itself
(`"chapter 13's closing disclosure pointed readers at this file for every source
whose provenance is weaker than its DOI suggests, which it has never been"`).
Three problems in what replaced it.

1. **"eight tagged rows" is right.** Six carry ", preprint" (`:32` mantri, `:33`
   tzaban, `:39` zheng, `:40` lambourne, `:41` reese, `:70` liu2025transcriptional)
   and two carry ", abstract only" (`:69` conservedas2005, `:72` h3b8800). The
   new `:41` preprint tag answers the evening audit's finding.
2. **"for three of the eight tagged rows a peer-reviewed version has since
   appeared" is true of one of them and is a wrong description of the other two.**
   Exactly three of the eight are `@article` in `references.bib`:
   `conservedas2005humanmouseexons`, `h3b8800phase1lrmds2025` and
   `lambourne2025tfisoforms`, and `028db1a`'s own body states the reasoning in a
   form that holds ("'not yet checked by anyone outside the group that produced
   it' is false of three of the eight tagged rows"). **The chapter's wording does not hold.** The first two of
   those three are the *abstract-only* rows — PNAS 2005 and Leukemia Research
   2025. They were never preprints, so no peer-reviewed version "has since
   appeared": they were peer-reviewed before this book read them, and the weakness
   the tag marks there is that only the abstract was read. Of the six rows the tag
   actually describes, **one** has a journal version in its records
   (`lambourne2025tfisoforms`, Molecular Cell 2025, `preprint: true` on all 28 of
   its records); the other five are bioRxiv or medRxiv in every record and `@misc`
   in the bibliography. I checked the leads and notes rather than inferring from
   the bibliography: `research/11-transcript-to-protein.yml` carries a lead
   stating `lambourne2025tfisoforms`'s journal version in full ("Molecular Cell
   85, 1445-1466.e13, 2025") and saying it "is not in this corpus"; `VAR-359`
   says of the cattle study "Read as a bioRxiv preprint; no journal version
   found"; and `VAR-233` says of `liu2025transcriptional` that "a title search, a
   full-text search ... and an abstract keyword search all found no published
   version". For `mantri2026splice`, `tzaban2025rna` and `reese2023encode4`
   nothing in `research/` claims one and `ALLOCATION.md` lists all three as
   preprint-only. The sentence
   immediately before defines the preprint tag — "What a preprint tag means here
   is that these lines were read in a preprint" — and then counts two
   non-preprint rows inside that definition's set. Honest form: "one of the six
   preprint rows has since appeared in a journal, and the two abstract rows were
   peer-reviewed all along; what the tag marks there is that only the abstract was
   read."
3. **LOW — "There is no list elsewhere in this project that collects them all"**
   is literally true of this exact set, and dropping the `ALLOCATION.md` pointer
   was right, because that file says the old pointer "has never been" accurate.
   But the sentence will be read as *this project keeps no such list*, and
   `ALLOCATION.md` carries a generated, regenerable list of the 58 sources read in
   one version and cited as another — `lambourne2025tfisoforms` is on it — plus
   the named list that holds `mantri2026splice`, `reese2023encode4`,
   `tzaban2025rna` and `liu2025transcriptional`, and the snippet that regenerates
   the abstract-only set. Five of the eight are findable there. "No single list
   collects both the preprints and the abstracts" is the accurate and equally
   short version.

### LOW — `13-accounting.qmd:54-56`, a record's note as book prose

```
chapter says: "Without the gene counts the variant counts read as touching a far
  wider part of the transcriptome than they do."

VAR-017 note: "The isoform and gene counts are now in the claim because without
  them the variant counts read as touching a far wider part of the transcriptome
  than they do."
```

The four figures in the sentences above it (1,135 variants, 661 isoforms in 254
genes, 153 variants, 75 isoforms in 22 genes) **all four reproduce exactly**
against `VAR-017`, and all four are also stated in full at
`10-variants-qtl.qmd:1157-1161`, so the opening callout's promise holds for them.
But the sentence that follows is the note's own wording, and it is a note about
the record's drafting history, not about the biology. To a reader there was never
a version "without the gene counts". The book's own voice would say what the gene
counts do, which is to confine the configuration to a small named set of genes
rather than leave it spread across the variant list.

### LOW — `13-accounting.qmd:70`, "over" where "roughly" was meant

```
chapter says: "| 13.9 against 2.8 per cent | heritability explained by the
  expression-QTL annotation, over 1.0 per cent of SNPs, against the splicing-QTL
  annotation, over 0.1 per cent | ..."
```

`VAR-014` gives 13.9 per cent from "roughly 1.0 per cent of SNPs" and 2.8 per
cent from 0.1 per cent of SNPs, so both pairs are exact and the row now answers
`VAR-014`'s note ("no chapter should read the two heritability figures on their
own as splicing mattering less") by printing the annotation sizes. **The word
"over" is doing duty for "spread across" and will be read as "more than"**, which
inverts the point the cell exists to make. "across 1.0 per cent of SNPs" costs
nothing.

### Assay column, all 24 rows

Checked every cell against a claim for that row's own bibkey.

Correct, and three of them repairs the evening audit asked for: `:28` Barrett's
progression cohort (`CAN-001`), `:29` TCGA breast subtypes (`CAN-004`,
`CAN-005`), `:30` twelve TCGA tumour types (`CAN-002`) — all three now drop the
unanchored "bulk short read"; `:31` five mouse brain regions (`SCS-017`, which
records that the human material enters neither figure); `:32`, `:33`, `:35`,
`:36`, `:37`, `:38`, `:39` (now carries the two-platform confound of `VAR-360`
and `VAR-377`, as asked), `:40`, `:41`, `:42`, `:62`/`:63`→`:67`/`:68` primary
tissues (`FND-034`, `ANM-033` — the unanchored platform dropped), `:70`, `:71`,
`:72`, `:73`, `:74`, `:75`.

**One evening-audit finding I am withdrawing.** `:69` "EST-era comparison" was
reported there as asserting a method no record states, on the ground that "the
word EST appears nowhere in" `ANM-009`. It does, in the claim itself: "...concluded
that the great majority of alternative splicing in the human EST record is not
conserved in mouse." The record has not been edited since (`git log b250706..HEAD
-- research/02-animals.yml` touches `ANM-085` and a chapter 2 correction block,
not `ANM-009`). **The cell is anchored and no fix is owed.** Whoever works the
evening list should strike that item rather than fix the row.

**Still standing from the evening audit, unfixed:**

- `:34` "3'-end single cell, 474 cell types" — `SCS-202`'s note exists to stop the
  474 being used as a cohort, and this cell uses it as one. `@sec-sc-apa` itself
  now scopes that paper's switching figure to 234 human and 82 mouse cell types
  above 200 cells, so the chapter and the row describe the cohort differently.
  (The row's own figure, the about-a-tenth, does sit on `SCS-025`, so the cell is
  not in conflict with its own record — the evening audit's reading, restated.)
- `:73` still does not disclose that the event-level phenotype is those authors'
  own method, which `VAR-349`, `VAR-350` and `VAR-353` all carry.
- New, same family: `:40`'s figure counts yeast-two-hybrid negatives as
  "not shared", which `PRO-108`'s note names as an assay negative. In a table
  whose second half exists to say how a figure should be read, that belongs in
  the row.

### Checks that pass

- Row counts: 15 and 9, 24 in all, matching the brief.
- `:75` "almost 80 per cent | expressed genes whose major transcript is at least
  twice as abundant as the next | primary tissues | @sec-dtu" — exact against
  `FND-033`, and `01-foundations.qmd:1552-1554` does state it in full under
  `@sec-dtu`. (One allocation question, not a defect: `ALLOCATION.md` homes
  major-transcript dominance at `#sec-how-functional` in chapter 2, and this
  paper's two dominance figures now point at two different homes, `:68` to
  chapter 2 and `:75` to chapter 1.)
- `:77-80` "the same 2013 study found about 35 per cent of genes switching which
  transcript dominates between tissues" — exact against `ANM-033`, stated earlier
  in the book at `02-animals.qmd:946`, and it answers the evening audit's
  comparability finding by putting the directly comparable figure beside the 85
  per cent before reaching for ENCODE4.
- The opening callout's promise at `:5-7` ("introduces no source and no number
  that is not already stated in full somewhere earlier in the book") holds for
  every number added tonight: 1,135 / 661 / 254 / 153 / 75 / 22 at
  `10-variants-qtl.qmd:1157-1161`; "about 35 per cent" at `02-animals.qmd:946`;
  1.0 and 0.1 per cent of SNPs at `10-variants-qtl.qmd:906-909`; "almost 80 per
  cent" at `01-foundations.qmd:1552-1554`; "11 to 25 per cent" and the r-squared
  0.8 criterion at `10-variants-qtl.qmd` inside `@sec-isoform-qtl`.

### DEFECT, mild — `13-accounting.qmd:80-81`, "put the figure higher"

```
chapter says: "The ENCODE4 panel put the figure higher within its own
  collection, at most protein-coding genes."
```

The two figures it sets in a series are not one quantity. `ANM-033`'s 35 per cent
counts genes switching which transcript *dominates* between *tissues*;
`CAT-005`'s 73.0 per cent counts *protein-coding* genes whose *top-expressed*
transcript differs between *samples* of one panel, and `CAT-005` states in the
claim that the line gives the denominator "only as protein-coding genes, without
saying whether that is every annotated one or only the genes where the panel
resolved a predominant transcript at all". "Put the figure higher" asserts they
are the same measurement read twice, which is the construction
`SCHEMA.md` forbids for counts from different projects ("must state each
project's inclusion rule or it will read as an error"). "within its own
collection" scopes the panel but not the quantity. "The ENCODE4 panel counted a
different thing on its own collection and found it in most protein-coding genes"
costs one clause and is true.
- `:111-113` "Two of those three are the subject of @sec-how-functional, the
  transcripts-per-gene figure belongs to @sec-scale" — correct; the rows agree
  (`:67`→`@sec-scale`, `:68` and `:69`→`@sec-how-functional`).
- `:126-128` the unit list now naming colocalizations and protein interactions —
  every unit named is on a row (`VAR-212` colocalizations, `PRO-108` interactions).

---

## 2. Chapter 5 — eight commits, and the plainest false statement of this pass

### DEFECT, second only to §4 — `05-long-reads.qmd:172-186`, a conflict written onto the wrong pair of numbers

```
chapter says: "How often it happens is disputed, and the two measurements this
  book holds were made on the same platform. A mouse 3'-end sequencing study put
  reads attributable to internal A-rich sequence or to short non-templated
  oligo(A) tails at about 60 per cent of all reads under a conventional oligo-dT
  capture. That fell to about 17 per cent with a 45-thymidine chimeric capture
  oligo [@hoque2012analysis]. That figure comes from bead capture of fragmented
  RNA and not from oligo-dT priming of full-length cDNA, which is why it is not a
  long-read rate at all. In an Arabidopsis dataset on the same single-molecule
  platform, sequenced without reverse transcription or oligo-dT priming, only 27
  of 20,972 runs of six or more genomic adenines, 0.13 per cent, had ten or more
  read ends just upstream [@sherstnev2012direct]."
```

**Three things are wrong and the second is the serious one.**

1. The figures themselves are exact. `LR-041` gives the 60 and 17 per cent;
   `LR-042` gives 27 of 20,972 and 0.13 per cent. Nothing in the arithmetic is
   out.

2. **"the two measurements this book holds were made on the same platform" is
   not what the records support, and "on the same single-molecule platform"
   attaches a platform to the first figure that no record gives it.** No record
   names a sequencer for the mouse study at all; what `LR-041` gives is a capture
   method, and `LR-042` gives a platform for the Arabidopsis study:

   ```
   LR-041 note: "This is bead capture of fragmented RNA rather than oligo-dT
     priming of full-length cDNA..."
   LR-042 note: "This is Helicos single-molecule direct RNA sequencing, not
     nanopore direct RNA sequencing. Chapter 5 has a section called Direct RNA
     sequencing that is about nanopore, and the two platforms must not be
     conflated in prose."
   ```

   So one record names Helicos and the other names a capture chemistry and no
   instrument. **Nothing in the records puts the 60-per-cent measurement on a
   single-molecule platform**, and the chapter's own next sentence describes it
   as something else ("bead capture of fragmented RNA ... which is why it is not
   a long-read rate at all"). The paragraph asserts a shared platform and then
   describes two different things.

3. **The "dispute" is a lead, and it is a different dispute.** `05-long-reads.yml`
   holds the lead the commit worked from, and it is about something else:

   ```
   lead: "Recorded conflict between two sources on the same platform. Hoque
     ... L38 states that Helicos direct RNA sequencing can still be affected by
     internal A-rich sequences because oligo(dT) is used to fill the poly(A)
     region before sequencing. Sherstnev ... L20 and L44 conclude from the same
     platform that internal priming there is rare or absent ... LR-042 and LR-044
     record Sherstnev's side; no attempt was made to reconcile them."
   ```

   The conflict is between **Hoque's remark about Helicos** (at a line nothing in
   `research/` records as a claim) and Sherstnev's Helicos result. The chapter has
   put Hoque's *3'READS 60-per-cent figure* on that side of the conflict instead,
   which is not the side the lead describes and is not on that platform. One side
   of this dispute is recorded and the other is not, so **"is disputed" is written
   from a lead**, and `SCHEMA.md` is explicit that a lead is never citable. This
   is the second instance of that defect in this chapter: the evening audit found
   the first at what is now `:533-542`, which has since been fixed.

4. The sentence it replaced was a record's claim. `LR-042` opens "Internal
   priming is a property of the chemistry and not of the sequence", which is
   almost exactly the deleted "How often it happens depends on the chemistry
   rather than on the sequence". **A claim-backed sentence was replaced with one
   nothing backs.**

The corpus absence at the end of the paragraph ("no long-read internal-priming
rate appears in this book's corpus") is the one part of the rewrite that is
fully supported: two leads record the searches that failed to find one, and
`AGENT-BRIEFS.md:656` licenses exactly that sentence in the book's own voice.
Honest form for the rest: give each figure the chemistry its own record gives it,
and say that the one conflict this corpus records is between two readings of
Helicos, only one of which is held here as a claim. Note that simply restoring
`LR-042`'s opening sentence is not available either: the lead's first line is
that Hoque's document says Helicos "can still be affected by internal A-rich
sequences", so a flat "it depends on the chemistry and not the sequence" in the
book's voice is the sentence the lead exists to warn against. The paragraph needs
both sides named, or neither generalised.

### DEFECT — `05-long-reads.qmd:93-107`, the preprint callout's fourth item is the wrong paper

```
chapter says: "The affected works are the collapse-tolerance paper of
  @sec-identification, the read-ambiguity study of @sec-quantification, the
  high-throughput protocol of @sec-sc-longread and the rare-disease framework of
  @sec-gtex-lr."
```

The first three resolve: `tung2019quantifying` (`LR-116`, `LR-144`, the
ten-base-pair collapse tolerance, cited inside `@sec-identification`),
`chen2023context` (`@sec-quantification`) and `alkhafaji2024highthroughput`
(`@sec-sc-longread`). All three are `preprint: true` with an `@article`
bibliography entry.

The fourth is `abood2024longread`, which is the only `@article`-with-preprint-records
source in `@sec-gtex-lr`. **It is not a rare-disease framework.** `LR-027` records
it as "Pairing colocalized splicing QTLs with long-read transcripts from a
bone-relevant cell model nominated 2,029 full-length protein isoforms ... as the
candidate effectors of bone mineral density associations", and the title the
record carries is a proteogenomics paper about disease-associated splicing QTLs.
Bone mineral density is a common complex trait; nothing in `@sec-gtex-lr` concerns
rare disease at all. A reader given this callout to audit the four citations
cannot find the fourth. "the splicing-QTL proteogenomics study of `@sec-gtex-lr`"
is the description that points at it.

### The callout's counts: correct, on the rule the chapter's own records set

"Seventeen ... were read in this book's corpus as preprints" and "for thirteen of
the seventeen the bibliography emits a preprint entry ... For four it does not"
both reproduce, on the rule *the records this chapter draws on carry
`preprint: true`*. I count 13 `@misc` and 4 `@article`
(`abood2024longread`, `alkhafaji2024highthroughput`, `chen2023context`,
`tung2019quantifying`).

**One caveat the sentence cannot survive being read literally.** On the wider rule
— *the works cited here have a `preprint: true` record anywhere in `research/`* —
the answer is eighteen and five, because `workman2019nanopore` is a bibkey whose
records disagree: `LR-004` to `LR-007`, the four this chapter cites, are
`preprint: false`, while `CAT-278` in `research/09-catalogs.yml` is
`preprint: true` on the same bibkey. That is the failure shape
`AGENT-BRIEFS.md:865` names ("One bibkey, two versions"). The chapter cites
`workman2019nanopore` four times, and its own words — "the works cited here were
read in this book's corpus as preprints" — invite the wider rule. Either narrow
the sentence ("seventeen of the records this chapter cites were read as
preprints") or settle the bibkey.

### DEFECT — `05-long-reads.qmd:501-508`, three facts behind a citation that only a note holds

```
chapter says: "One assembler's own authors measured it on nanopore data from a
  single human chromosome with the annotation randomly subsampled. With a fifth
  of that annotation supplied, a method reporting annotated transcripts covered
  by reads fell to 30 per cent sensitivity and 50 per cent precision, where
  assembling the same reads gave 74 and 80 per cent [@kovaka2019stringtie2].
  What that establishes is the shape of a dependence rather than a ranking of
  the two approaches."
```

The figures are exact against `LR-118`, and naming the measurement as the
assembler's authors' own is the right repair. **But the three qualifiers the
repair adds — nanopore, one human chromosome, randomly subsampled — are in
`LR-118`'s note and in no claim:**

```
LR-118 note: "The selection-based method is FLAIR and the assembly-based one
  StringTie2, and the measurement was made by StringTie2's authors on human
  chromosome 19 nanopore data with the annotation randomly subsampled from 1 to
  100 per cent, so the comparison is not independent and the prose must say
  whose it is. What it establishes is the shape of a dependence, not a ranking..."
```

The claim at `LR-118` says only "with only a fifth of one chromosome's annotation
supplied". So three factual qualifiers now sit behind `[@kovaka2019stringtie2]`
on a note's authority — the defect the evening audit reported twice and
`MEMORY`'s standing note names ("a qualifier that lives only in a record's note
needs its own claim"). These are all kind 1 — facts in the paper, with a line to
anchor them — so the remedy applies: **promote them**, as this chapter's own
note-promotion pass did for `LR-129` and `LR-144` on 2026-12-12. The closing
sentence is the note's kind-2 rule written out as prose; it is defensible in the
book's own voice but currently reads as the paper's own framing because it
follows the citation.

### DEFECT, mild — `05-long-reads.qmd:72-73`, one unanchored qualifier swapped for another

`5d52b56` removed "Annotation has historically collapsed two of them" because it
"put a word no record supports in front of one GENCODE release". What replaced it
is "**One widely used annotation release** collapses two of them". No record says
GENCODE v40 is widely used: `LR-021` and `CAT-002` name the release and nothing
more, and a grep of `research/*.yml` for "widely used" returns seven hits, none of
them about a GENCODE release. The next sentence already names v40, so the
qualifier can simply go.

### DEFECT, mild — `05-long-reads.qmd:291-294`, "two generations old"

```
chapter says: "That PacBio figure is the only cDNA accuracy measurement for the
  platform in this book's corpus. It was made on an instrument two generations
  old, and nothing here measures PacBio cDNA accuracy on current chemistry."
```

Both corpus statements are supported, and in the right form — `LR-069`'s note
("The corpus holds no equivalent primary per-base accuracy measurement for
current Revio or Kinnex cDNA reads") and a lead recording the searches that
failed, which is what `AGENT-BRIEFS.md:656` asks for. **I checked the
only-measurement half against the claims rather than taking the note's word:**
a scan of every claim in `research/*.yml` mentioning PacBio together with an
accuracy, identity, error-rate or Q-score term returns `LR-069` (genomic DNA),
`LR-070` (the 98.9 per cent on a cDNA pool) and `LR-071` (splice-site precision,
not read accuracy), plus `SCS-119`, where PacBio is the reference against which
another platform is scored rather than a measured accuracy. So `LR-070` is the
only one, and the sentence holds. **"two generations old" is
not supported by anything.** It is a fact about a vendor's product line, it is
not in `LR-070` (which names PacBio Sequel, 2018) or in the lead (which names
Revio and Kinnex as the current chemistry), and `SCHEMA.md` rule 5 applies. "It was made in 2018, on a PacBio Sequel" is anchored by `LR-070` and lets a
reader draw the generation; the corpus-absence half of the sentence already does
the rest of the work.

### LOW — `05-long-reads.qmd:319`, a direct-RNA figure widened to the platform

The chapter opens the paragraph "Nanopore accuracy moved a long way between kit
generations". `LR-077` scopes it: "Nanopore **direct-RNA** accuracy moved a long
way between the 2019 and 2024 kits". RNA002 and RNA004 are direct-RNA kits, and
the paragraph eleven lines down sets a cDNA-adjacent figure beside it, so the
dropped qualifier is doing work. One word restores it.

### DEFECT, mild — `05-long-reads.qmd:97-98`, "most ... come from that set"

```
chapter says: "Every number taken from any of them needs re-checking against a
  peer-reviewed version, and most of the benchmark and quantification figures in
  this chapter come from that set."
```

The nearest countable population this project holds runs the other way.
`ALLOCATION.md:176-178`: "six of the thirteen sources behind its quantification
records are preprints." Six of thirteen is a minority, and the callout's own
subject is a share. Figures are not sources, and nothing counts the chapter's
benchmark and quantification *figures* by provenance, so "most" is both
unsupported and contradicted by the only adjacent measurement. "A large share"
is sayable; "six of the thirteen sources behind the chapter's quantification
records are preprints" is better, is already written down, and is checkable.

### Where the brief's "shared y-scale statement" was audited

It is not in chapter 5. The only shared-y-scale statement added in this commit
range is the chapter 1 figure's, in `scripts/fig_nmd_rule_scope.py` and in its
`figures/MANIFEST.yml` entry, and `f7d66a6`'s commit body argues it. Both are
audited in §3, where the statement itself comes out correct.

### Chapter 5 checks that pass

- **RNA002 and RNA004 are anchored in the claim, not taken from memory.**
  `LR-077`: "90.65 per cent for RNA002 basecalled with Guppy v6.38 and 98.67 per
  cent for RNA004 basecalled with Dorado v1.0". The naming fix is right, and the
  chapter keeps `LR-078`'s own caution ("Device, kit and basecaller all change").
- The 98.67/93.5 pair at `:321` and `:334` **is** reconciled, explicitly and
  honestly: "That 93.5 per cent and the 98.67 per cent above are not the same
  measurement ... and this book does not reconcile them." The 98.9/98.67 pair
  `9593ad3` was written to fix now carries the same treatment.
- "Nearly half of that disagreement" for 48 per cent (`LR-062`) — correct, and
  "most" was wrong.
- The LRGASP spike-in paragraph at `:707-713`: "The long-read results arrived as
  submitted datasets. That short-read comparator was run by the organisers
  themselves as a control, with a reference annotation ... So it is a
  platform-and-tool pair, not two tools on one footing" — claim-backed by
  `CAT-491`, which exists precisely so this does not have to rest on `LR-102`'s
  note. Correct handling.
- The consensus-protocol paragraph at `:340-348`: "Those authors do offer a depth
  explanation in the same paper, but for four replicate-based reproducibility
  measures rather than for this correlation" — matches `LR-081`'s promotion note
  and the promoted claim `LR-131`. Correct, and the scope correction is the right
  one.
- `:281` "which that section already declines to charge to sequencing error
  alone" — `:239` does say "Sequencing error is also not the
  only explanation for non-canonical novel [junctions]". The cross-reference now
  describes its target.
- The length-term rewrite at `:624-630` reproduces `LR-086` and `LR-087`
  faithfully, and the sentence it replaced did not.
- The two single-cell repairs are both right and both strengthen the text:
  the CD45 ceiling at `:756-764` matches `SCS-032` including the fitted-curve
  caveat and the 15,000-read comparison; the `saferali2026framework` paragraph at
  `:765-773` matches `SCS-034` on 71.4, 80.2 and 14.4 per cent and carries the
  cohort scope the note insists on. The droplet/plate pair at `:752-757` now
  matches `SCS-031`'s "the two figures must not be presented as matched".
- The `@sec-identification` disclosure rewrite at `:533-544` is correct and is a
  genuine improvement: `grabherr2011trinity`'s records carry
  `metadata_source: crossref`, Haas, B. J. is second on that recorded list, and
  `LR-121`'s note says in terms that the identification "was not established from
  any source read here". The callout now states each half at its own strength.
- "Most of the long-read methods above identify an isoform by its splice chain
  ... Two of the methods above do not" at `:585-589` — both counterexamples
  check out: `sahlin2018isocon` (tested "at the positions where the candidates
  differ", `:481-489`) and `LR-119`'s splice graph "whose nodes include exon
  segments, junctions and inferred start and end sites".
- "In one head-to-head test of class size" for the former "the one" — correct,
  and the file's lead contradicted the count.

---

## 3. `figures/nmd-rule-scope.svg` — verdict: the figure passes its gate and misstates its own denominator

The figure is drawn by `scripts/fig_nmd_rule_scope.py` from `FND-267` (left) and
`FND-274` (right). Its published text is glyph paths, not `<text>` elements, so
nothing in the published SVG is machine-readable and the script is the only
readable source of its words — the gate reads the script, and so did I.

Three things verified rather than assumed, by copying the script into a scratch
tree outside the repository and running it there:

- **The committed SVGs are what the script draws.** Both files reproduce
  byte-for-byte apart from matplotlib's randomly generated `clip-path` ids and
  the embedded timestamp.
- **The dark variant carries the same text.** Stripping colour values and the
  timestamp, the two files differ in nine places and every one of them is a
  `clip-path` id, so the glyph geometry — every word and number — is identical.
- **The rendering is clean.** I rendered both variants to PNG and looked at
  them: no clipped, overlapping or overflowing text, direct labels above every
  bar, and the two panels visibly separated despite sharing a scale and a hue.
  The 1.7 and 2.2 per cent bars render as slivers against the 84.7, which is the
  left panel's point.

`python3 scripts/check_fig_text.py` returns **16 figure scripts, 0 failures, 0
warnings**, and a negative-control check of the figure-reference gate is recorded
in `f7d66a6`'s body.

### Every number drawn inside it

| drawn | licensed by | verdict |
|---|---|---|
| 1.7% "in the last exon" | `FND-267` | exact |
| 2.2% "within the final 50 nucleotides" | `FND-267` | exact |
| 84.7% "further upstream" | `FND-267` | exact |
| 9,769 human tumours | `FND-267` claim | present in the claim; **see the defect below** |
| 18% "the last exon" | `FND-274` | exact |
| 12% "start proximity" | `FND-274` | exact |
| 12% "long exons" | `FND-274` | exact |
| 3% "the 50-nucleotide window" | `FND-274` | exact |
| 101,781 transcripts | `FND-274` | exact as a count, but **the drawn string says "101,781 transcripts"** — `ATTRIBUTED_DENOM` drops `FND-274`'s "protein-coding", as the chapter does at `:2002`. Only the script's docstring keeps it. A denominator caption is the wrong place to drop a denominator's qualifier |

"no decay inhibited" is in `FND-267`'s claim verbatim in substance ("with no
decay inhibited anywhere in the design"). "charged with the smallest share of
escapes" is `FND-274`'s own framing ("the 50-nucleotide window accounts for the
smallest part of the escapes"). "nearly absolute where it applies" is `FND-273`
("highly accurate wherever it applies"). The MANIFEST's "four shares do not sum
to the whole, because the remainder is the 55 per cent of stops the same model
puts as seen by decay" is arithmetically right and agrees with `FND-274`'s note
(18+3+12+12 = 45 = 100−55).

### DEFECT — the left panel's denominator label states the one thing its record says it is not

```
figure draws (left panel subtitle): "decay efficiency for stop codons of that
  class, across 9,769 human tumours, no decay inhibited"

script comment at that line: "# Each panel states the denominator it is taken
  over. The two differ."
```

```
FND-267 note: "The 9,769 is the cohort compiled, NOT the denominator of the
  efficiencies: L16 of the same document, which this record does not cite, says
  stringent filters left 2,840 high-confidence nonsense mutations with
  efficiency estimates in 1,900 genes from 1,271 patients, and six other records
  take the cohort size from this one."
```

**This is the answer to the brief's question about the gate.** `check_fig_text.py`
licenses tokens against `claim`, `topic` and `source.title` and deliberately
refuses the `note` haystack, which is the right design. `9,769` is in `FND-267`'s
claim, so the token passes. But the figure does not merely mention the number —
it puts it in the slot the script's own comment designates as the denominator,
under a subtitle whose grammar reads "taken over 9,769 human tumours", in a
figure whose entire stated purpose is that **each panel states its own
denominator**. The 2,840 stops in 1,900 genes from 1,271 patients is the
denominator, and it is nowhere on the figure. A reader comes away believing the
1.7 / 2.2 / 84.7 split was measured over 9,769 tumours.

No gate can catch this, and `FND-267`'s note says six other records inherit the
same confusion, so this is worth fixing at the record as well as in the figure.
The honest subtitle: "decay efficiency for stop codons of that class, over 2,840
high-confidence stops in 1,900 genes, no decay inhibited" — which is a kind-1
fact and promotable, since `FND-267`'s note names the line it sits on.

### DEFECT — "a measured efficiency against a model's attribution" overstates the contrast

The figure's footer, the chapter's caption and the MANIFEST note all turn on one
distinction:

```
figure draws (footer): "The panels do not share a denominator: a measured
  efficiency against a model's attribution."
chapter caption (:2012-2017): "The left panel is a measured decay efficiency per
  class of stop codon ... the right is a model's attribution of escapes ... The
  two are not the same kind of number."
```

The distinction is real and the figure is right to make it. But the left panel's
numbers are not raw measurements either:

```
FND-267 note: "...the measured quantity is each PTC-bearing transcript's
  abundance against the same transcript in similar tumours without the PTC,
  expressed by the authors as observed over maximum observable efficiency from
  their own model, so the percentages are model-normalised and not raw fold
  changes."
```

So the figure tells a reader that the left is measurement and the right is model,
when both are model-dependent and only the *right* is an in-silico application.
The contrast that survives the records is between a quantity **estimated from
observed transcripts** and a quantity **predicted for stop codons never
observed** — which is also the sharper and more interesting contrast. The present
wording is a smaller version of exactly the defect the figure was drawn to
prevent.

### LOW — the right panel's model was trained on the left panel's numbers, and the figure does not say so

`FND-274` records the model as "trained on tumour decay efficiencies", and its
note adds "Three of the four authors are shared with `FND-267` to `FND-273`, so
this is the same group revisiting its own data and not an independent
replication". The chapter discloses this in the paragraph immediately above the
figure ("Two models from one paper, two partitions, and not an independent test
of the cohort they were trained on"), which is the right place and is already
done. **The figure itself does not**, and an SVG with a dark variant and a
MANIFEST entry is the most portable object in this repository: lifted out of its
page, it reads as two independent results agreeing. One clause in the right
panel's subtitle — "a model trained on the left panel's efficiencies" — closes
it, and is licensed by `FND-274`'s claim.

### DEFECT, mild — `01-foundations.qmd:2019-2020`, "Those two bounds" has no clear antecedent

```
chapter says: "Those two bounds are the pair worth holding together, which is
  what @fig-nmd-rule-scope is for."
```

The sentence sits *after* the figure, and the nearest "two" before it is the
sentence closing the previous bound: "Two models from one paper, **two
partitions**, and not an independent test of the cohort they were trained on."
A reader takes "those two bounds" for those two partitions. The figure in fact
pairs the **first** bold-led bound (`:1986`, "It holds where it applies") with
the **third** (`:2000`, "Applied across the genome it accounts for the smallest
share of escapes"), skipping the second, and nothing in the sentence says which
two. Naming them costs a clause: "The first and third of those bounds are the
pair worth holding together."

This is the same wrong-referent shape the afternoon and evening audits each
found, and the section is the one where a count already went wrong once. The
twelve bold-led bounds and the "six of the twelve" count at `:1977` both still
hold — the figure adds no bold lead, so neither count is disturbed.

### `figures/MANIFEST.yml` — its claims about itself

The entry's `data_source`, `script`, `chapter`, `path` and `dark` all resolve.
`route: generated` is right. `palette: dataviz reference instance, categorical
slot 1 only` matches the script (one series colour per surface, no legend, direct
labels). `palette_validated` claims "lightness band, chroma floor and contrast
all pass, CVD separation not applicable with one hue"; I did not re-run a
validator, and with one hue per panel the CVD clause is correct by construction.
`note: Original. Not traced from or redrawn after any published figure` —
consistent with `SCHEMA.md` rule 4, and nothing in `FND-267` or `FND-274` records
a figure panel.

**The one thing the MANIFEST entry asserts that its own record contradicts** is
the same sentence as the figure's: "the left is a measured decay efficiency per
class of stop codon, how completely such transcripts are degraded". See the
second defect above. The y-scale statement is accurate and well reasoned: the two
panels do share 0-to-100, do not share a denominator, and the reason given for
sharing the scale (that an independent right-hand scale would let 18 per cent
read as comparable to 84.7) is the correct call.

### Other chapter 1 changes — both correct

- `:463` "Two of the three pairs share names, and for the third **the printed
  names do not meet**" — this answers the evening audit's finding, and it is
  exactly what `FND-359` licenses: "what two documents establish is that no
  printed name is shared, not that the two author lists are disjoint in full."
- `:2111-2113` "It is the polysome readout whose three authors all stand on the
  decay survey's byline, as set out above" — exact against `FND-358` ("All three
  names on the byline of the polysome-fractionation reanalysis stand on the
  byline of the alternative-splicing-coupled decay survey"). This closes the
  evening audit's open item about the disclosure sitting 135 lines upstream.

---

## 4. Chapter 12 — a sentence the record written for it forbids in capital letters

### DEFECT, the worst of this pass and the one to fix first — `12-proteoforms-drugs.qmd:161-169`, "one document establishes that they are one laboratory's"

```
chapter says: "Both results point the same way, and one document establishes
  that they are one laboratory's. The targeted paper above prints its own
  nine-name byline and, in its own reference list, the complete author lists of
  both long-read papers, sixteen names and ten [@korchak2024isprm]. All three end
  on the same name, and two further people stand on all three
  [@korchak2024isprm]. That paper also names the laboratory rather than leaving
  it to a match of names: it says the tool it used to call novel isoforms was
  developed in the Sheynkman laboratory, and records the study's grant as held by
  the same person [@korchak2024isprm]."
```

**Every count in it is exact.** `DRG-150` gives the nine-name byline, the sixteen
and the ten, all three ending on Sheynkman, and Jeffery and Jordan on all three.
`DRG-151` gives the Sheynkman-laboratory sentence and grant R35GM142647. The
evening audit asked for exactly this — a document rather than a name match — and
the records pass delivered it. **The verdict built on top of them is the one
thing `DRG-151` was written to refuse:**

```
DRG-151 note: "WHAT THIS DOES NOT SAY: it does not identify G.M.S. with any
  affiliation line, and it does not say that the people on the other two bylines
  work in that laboratory. WHAT THIS LICENSES is a sentence saying that this
  paper's isoform-calling tool and its funding belong to a laboratory it names,
  and that it credits the long-read pipeline work to a person named on the other
  two lists. It does NOT license calling all four of the chapter's measurement
  sources one laboratory: nothing read says that, and the step from a repeated
  name to a shared laboratory stays this project's reading. ... The judgement
  that an overlap of this kind makes two results something other than
  independent corroboration is kind 3, this project's own, for the chapter to
  state in its own voice or not write at all."
```

Three things follow.

1. **The document does not reach the second paper.** "Both results" is the
   targeted assay of `korchak2024isprm` (`:147-153`) and the search-database
   result of `miller2022longreadproteogenomics` (`:155-160`), and "they are one
   laboratory's" is a statement about those two. What the document says about a
   laboratory is about **the tool the targeted paper used** — `DRG-151`'s note
   warns "READ THE QUOTE CAREFULLY: the parenthesis attaches the laboratory to
   the tool this paper used". On the other paper the note is explicit: "it does
   not say that the people on the other two bylines work in that laboratory".
   So the laboratory sentence reaches `korchak2024isprm` and the byline match
   reaches `miller2022longreadproteogenomics`, and only the second of those is
   the step the record calls this project's reading.
2. **"establishes" is the wrong verb for a kind-3 judgement.** The record says
   this step is the project's reading, to be stated in the book's own voice or
   not at all. Crediting a document with it is the defect `SCHEMA.md` names as
   "the exact defect that produced a false citation on this book".
3. **It got stronger, not weaker, after being flagged.** The evening audit found
   "they are also one laboratory's" unlicensed and wrote: "If those records say
   what the diff suggests, the stronger sentence is licensed ... Worth a
   reviewer's eye on the new records rather than on the sentence." I am that
   reviewer and the records say the opposite.

`DRG-151` also tells the chapter what it *may* say, which is three sentences of
real content: that the targeted paper's isoform-calling tool and its funding
belong to a laboratory it names, that it credits the long-read pipeline work to a
person named on the other two lists, and — in the book's own voice, owned — that
this project reads the overlap as something other than independent
corroboration. The paragraph already ends on the publishable verdict: "neither
is corroboration of the other from elsewhere."

### Chapter 12 checks that pass, and there are many

- **`:9-14` "Six sources are abstract-only"** — exact. Six bibkeys in
  `research/12-proteoforms-drugs.yml` have only `abstract_only` records
  (`bivatuzumabdoseescalation2006`, `claudin18pancancertarget2008`,
  `claudin18promoters2001`, `convergence2015cd19`, `geneticmechanisms2018car19`,
  `proteoformmedicine2026`), and the five listed items map onto them one for one
  with the fourth covering two. The added sentence — "One of the BRAF deletion
  series began as an abstract and is now held as a full text, and is counted
  among the PDFs below rather than here" — is the evening audit's finding fixed
  in the audit's own suggested form, and it removes the double count.
- **`:75-81` the instrument paragraph** — "The two studies differ in three ways"
  and the three are complexity, species and instrument; "a Thermo Q-Exactive HF"
  is `DRG-155` verbatim in substance and "a Bruker maXis II quadrupole
  time-of-flight" is `DRG-156`. The evening audit's worst finding (the ceiling
  asserted as a property of the instrument) is answered, and answered with two
  records written for it.
- **`:135-142` the KRAS paragraph** — `DRG-157` supports every clause, including
  "citing a tissue survey whose printed authors include none of its own" and "No
  limit of detection for that peptide appears anywhere in the main text held
  here". The qualifier that previously lived only in `DRG-055`'s note is now a
  claim, and the chapter cites the claim.
- **`:209-212` the imaging byline paragraph** — `DRG-153` gives twelve and
  seventeen names, Kelleher last on both, four people on both, and the chapter's
  "Both bylines were read in their own documents" matches the record's own
  account of how it was built.
- **`:487-494` the morpholino control** — `DRG-154` exactly, including that the
  shift survived the normalisation. The evening audit's §8 CD20 item is closed,
  and closed by promotion rather than by hedging.
- **`:613-619` the third PD-L1 form** — `DRG-158` supports all three legs
  (barely detectable in supernatant, three of four glycosylation sites lost,
  neither stable nor secreted in half-life and pulse-chase assays).
- **`:454`** — "Which sample that was is not stated" drops "in the record",
  which was the evening audit's apparatus-in-prose finding.

---

## 5. Chapter 2 — one wrong count, one verdict wider than its overlap

### DEFECT — `02-animals.qmd:640-641`, "the one full-text source is a review"

```
chapter says: "Five of the primary reports behind this section were read here as
  abstracts, and the one full-text source is a review, which is a limit on how
  finely the disagreement can be characterised."
```

The first half is right: the Bcl-x section (`:602-655`) cites eight sources and
five are `abstract_only` primaries (`bclx1993dominantregulator`,
`bclx1996santagonizesl`, `bclx1999bh3heterodimer`, `bclx2005bakessential`,
`bclx2012vdac2bak`). **The section has three full-text sources, not one**, and
all three are reviews: `stevens2019bclxsplicing` (cited at `:628`),
`choi2025asresistance` (`:649`) and `lee2019bclxlstructure` (`:651`). The last
two were added to this section by `2737ab8`, two commits earlier in this range
than the `394b352`
wrote this sentence, and they sit nine and eleven lines below it. "Its one
full-text source is a review" is `394b352`'s own commit body, so the count was
carried forward from before the byline paragraph existed.

"the three full-text sources are all reviews" is a stronger version of the same
point and is true.

### DEFECT — `02-animals.qmd:644`, "The two sides of that argument are not two parties"

```
chapter says: "The two sides of that argument are not two parties, as far as two
  later papers can show it."
```

The evidence the paragraph then lays out is **one shared name string**.
`CEL-029` prints the 1996 report as Minn, Boise, Thompson; `CEL-030` prints the
1999 report as six names, Chang first and Thompson last. The two mechanism
reports share Thompson and nothing else, and the chapter's own next sentences say
so ("One name string stands on all three ... The two are linked here through the
1993 report rather than to each other"). A verdict that the two sides are "not
two parties" over one shared surname is the construction the evening audit struck
twice in chapter 11 (`:1409`, `:1496`), **both of which were rewritten tonight
into statements of the overlap rather than verdicts on it** — and the same move
has appeared here. The hedge "as far as two later papers can show it" bounds the
provenance, not the inference.

Both relevant notes say what to do: `CEL-029` and `CEL-030` each carry "reading
one repeated name string as one person, and two papers sharing names as one
laboratory, is this project's inference and not either document's statement: that
step is SCHEMA note kind 3, for the chapter to make in its own voice or not
make." The fix is chapter 11's: "The two sides of that argument share one printed
name string, and each is linked to the 1993 report rather than to the other."

### DEFECT, mild — `02-animals.qmd:711`, a dropped "evenly"

```
chapter says: "Two of the four are titled for this receptor and two for other
  members of the family. So the entries do not divide into the two phenotypes
  stated."

ANM-108: "...so the four entries do not divide evenly into the two phenotypes
  stated."
```

"Do not divide evenly" says the four do not split two-and-two. "Do not divide
into the two phenotypes stated" says they cannot be apportioned to the phenotypes
at all, which is more than `ANM-108` claims. One word restores it.

### LOW — the FGFR rewrite leaves one relayed finding unattributed and one sentence hanging

The rewrite is a large improvement and reproduces `ANM-106` to `ANM-109` closely:
"It measured neither of those two things", the 2005-and-1992 credit for the exon
position, the single 2006 credit for the ligand restriction, the block of four
papers cited at once for the two mouse phenotypes, and the 2006 bladder-only
entry carrying a two-cancer sentence — all exact. Two residues:

- **`:754` "Usage splits by compartment, with IIIb forms in epithelia and IIIc
  forms in mesenchyme"** carries no citation and no attribution, while the
  sentence beside it gets the full "the same review reports ... the one entry it
  attaches" treatment. Both halves come from `ANM-027`, which is the review, and
  `ANM-106` is the record saying the chapter must attribute what the review
  relays. This is the under-fixed-sentence-beside-the-fix shape of
  `AGENT-BRIEFS.md:1385`, in miniature.
- **`:702-704` "The sentence between those two carries no reference marker, and
  points at a table of the review's own"** — the rewrite removed the middle
  sentence's content from the chapter (it used to be "which sits in the
  ligand-binding site"), so a reader is told an unidentified sentence is
  unreferenced. `ANM-107` identifies it: "the one putting this loop where the
  receptor binds its ligands".

### The records disclosure, re-derived from the repository

```
chapter says (:194-198): "Of the twenty sources this section cites, seven share
  one last-author name string, and twenty-one of its thirty-eight records sit on
  those seven. Over the subsections about isoform bias it is nine records of ten."
```

I re-derived all four by script over `@sec-dscam` (`:29-267`):

- **twenty sources** — exact.
- **seven share one last-author name string** — exact: `dong2022dscambalancer`,
  `dong2022selfavoidance`, `dong2023dscamscreen`, `dong2025dscamfitness`,
  `dong2026dscamrnastructures`, `dscam2021splicingbias` and `wang2012dscamlcr`
  all end on "Jin, Y.".
- **twenty-one of thirty-eight** — exact *on one rule*. 38 is the number of
  records in `research/02-animals.yml` on those twenty bibkeys, and 21 sit on the
  seven (2+4+2+1+2+9+1). **On the other available rule — records anywhere in
  `research/` on those bibkeys — it is 21 of 40**, because
  `hirano2012pcdhbetasingleneuron` carries two more in
  `research/08-singlecell-spatial.yml`.

So the repair is right and this is not a defect. But `c05201a`'s own commit body
says the sentence it replaced was being rewritten "for failing to name its
unit", and **the unit is still not named**: "its thirty-eight records" does not
say whose file they are counted in. "thirty-eight of this chapter's records" is
two words and makes the figure checkable.

### Chapter 2 checks that pass

- **`:91-101` the Dscam byline paragraph** — sixteen, nineteen and eighteen names
  map correctly onto the minigene study, the genome-mutation study and the timing
  paper (`DSC-029` plus `DSC-012`, which is the timing result and the eighteen-name
  paper); "six further full names ... including the first and second author of
  each"; "two with the minigene test"; and the one-name reference entry for the
  paper that proposed the model, standing on none of the three. All exact.
  **And the closing verdict is handled correctly**: "So the model came from
  elsewhere, the dispute that follows comes from a third group, and the
  confirmations are one group's" carries no citation, so the kind-3 step is in
  the book's voice where `DSC-029`'s note puts it. Worth contrasting with
  chapter 12 above, which made the same step and credited a document with it.
  (The one quibble: "So" invites a reader to take the whole sentence as following
  from the cited facts. "This book reads the confirmations as one group's" would
  own it outright.)
- **`:806-814` the PKM bylines** — `SWI-038` and `SWI-039` support every figure:
  five of seven on the colon paper's eleven, Hillis first and seventh, Lau second
  and first, Vander Heiden last on both, the reference entry establishing two of
  the five inside one document, and the third experiment's twelve names sharing
  none. **"Both bylines were read in their own documents" is now true**, which is
  how the evening audit's wording problem was fixed — by making the stronger word
  accurate rather than by downgrading it.
- **`:684-690` the titin stiffness callout** — now says in terms that the
  mechanical account "is a reader's model rather than a measured one" and keeps
  only which elements each isoform retains. This closes the evening audit's §3.
- **`:979-983` the 95-per-cent callout opening** — "only one of them states it as
  95" is right (`pan2008deepsurveying` gives 95; `ANM-028` gives
  `wang2008alternative` 98, 100, 92 and 86 and never 95), and the four figures do
  sit under three varying conditions: sample set, the 15-per-cent minor-isoform
  threshold, and the multi-exon-against-all-genes denominator.

---

## 6. Chapter 4 — both defects found, and both already fixed at `8fa8653`

Chapter 4's three new disclosures came in with `d47c8fc`, against `TECH-309`,
`TECH-310` and `TECH-311`. I audited them at `c3d6fee` and found two defects.
`8fa8653`, which landed while this report was being written, **fixed both**, so
nothing here is outstanding. Recorded because the agreement is itself a check:
two independent reads found the same two sentences.

### Found, and fixed since — the plant-intron counts ran backwards

At `c3d6fee` the passage read:

```
"A plant precursor carrying both its introns was processed in a HeLa extract ...
  [@hartmuth1986plantpremrna]. A second group reached the same conclusion with
  two further plant introns [@brown1986plantintrons]. Those two have no author
  in common either, both lists printed as consecutive entries in a later methods
  paper, three names against two [@albaqami2018plantextractassay]."
```

```
TECH-311: "...three names, Brown JW, Feix G and Frendewey D, for the study of two
  introns from a wheat and a pea gene, and two, Hartmuth K and Barta A, for the
  study of the single precursor carrying both its introns."
```

The single-precursor paper is mentioned first and has **two** names; the
two-introns paper is mentioned second and has **three**. "Three names against
two" inverted the order a reader will map it onto, in a disclosure three
paragraphs below the ovalbumin one that anchors its order explicitly ("five
names for the first and six for the second"). **Fixed at `8fa8653`**, now
`04-technology-arc.qmd:156-158`: "The two papers have no author in common
either. A later methods paper prints both lists as consecutive entries, two
names for the first and three for the second."

### Found, and largely fixed since — the EST disclosure's provenance

At `c3d6fee`: "The paper reporting that factor carries seven names, and a later
clustering-tool paper that cites it for the same system shares none of them,
which is as far as two documents here reach on the question
[@picardi2009easycluster]." The counts are exact against `TECH-309`, but unlike
its two siblings this disclosure did not say that the seven names were read from
the later paper's reference list, which is the only place `TECH-309` establishes
them. **Mostly fixed at `8fa8653`**, now `:584-588`: "Who made that comparison is
only partly established here. The paper reporting the factor carries seven names.
A later clustering-tool paper sharing none of them cites it as the reference for
one clustering system [@picardi2009easycluster]. That is as far as the documents
read here reach on who built that system."

**One residue stands.** "The paper reporting the factor carries seven names" is
still stated as a fact about the 1999 paper with no provenance, where `TECH-309`
establishes it only from `picardi2009easycluster`'s reference list. The ovalbumin
disclosure at `:96-99` says "read from a later paper's reference list" and the
plant one says "A later methods paper prints both lists"; this one does not. Five
words close the last gap in the set.

### Chapter 4 checks that pass

- **`:90-99` the ovalbumin disclosure** — exact against `TECH-310`: five names
  for the boundary-sequencing paper and six for the junction survey, in the order
  the chapter mentions them, printed as consecutive reference entries, no name
  recurring, and the provenance declared. "An independent survey" correctly
  becomes "A separate survey", which is what two reference entries support and no
  more; "An independent group" likewise becomes "A second group".

---

## 7. Chapter 6 — the lost review applied, and two repairs that stopped one sentence short

Spot-checked against `research/06-cancer.yml` rather than against
`research/reviews/ch06/APPLIED-2026-12-12.md`.

### DEFECT, mild — `06-cancer.qmd:1064-1069` (anchor `:1066`), the repaired sentence and the sentence beside it now use two different sevens

```
chapter says: "Across the MDS patients with pre-treatment expression data, a
  criterion on the pre-treatment ratio of aberrant to canonical junctions in the
  heme transporter TMEM14C picked out seven, five of whom went on to have an
  interval free of red-cell transfusion [@steensma2021h3b8800]. Seven patients
  and no validation cohort make that a hypothesis the trial generated rather than
  a biomarker."
```

**The first sentence is a real and valuable fix.** `CAN-504`'s correction note
records that its own earlier claim "fused two different sevens on L152", and the
chapter's old text had the wrong one ("Among the seven transfusion-free patients
with expression data"). The new sentence matches `CAN-504` exactly: the criterion
picked out seven MDS patients, five of whom responded.

**The second sentence was not moved with it.** "Seven patients and no validation
cohort" now reads as the size of the analysis population, which is what the old
seven was. The analysis population is "the MDS patients with pre-treatment
expression data", a number the chapter does not give and `CAN-504` does not
state. As written, the repaired sentence and the sentence after it rest the same
word on two different sets — a smaller version of the fault that was repaired.
"Five responders among seven selected, and no validation cohort" says it without
the ambiguity.

### LOW — `06-cancer.qmd:581`, a laboratory attribution the front matter says must declare itself

```
chapter says: "The same laboratory then moved the question into human cells."
index.qmd says: "Where a comparison of two papers' author lists rests on
  [this project's metadata] rather than on an author line read in a document,
  the text says so, because a match of name strings is weaker evidence than a
  byline."
```

The relation is real — `CAN-203`'s note says "Same laboratory as
CAN-201/CAN-202 (Krainer); this is the follow-up in epithelial cells, not an
independent replication" — but it lives in a note and in no claim, and
`karni2007sf2asf` is an `abstract_only` source whose author list is
Crossref-filled (`CAN-201`'s note records that it was `RESOLVE_FROM_DOI` and
later resolved). So the match on the earlier side is a metadata match, the
chapter does not say so, and the front-matter callout rewritten tonight says it
should. Chapters 2, 4, 11 and 12 all declare this distinction now; chapter 6 is
the one that does not. The same applies, more weakly, to `:712-713` "The first two
share four authors and an assay platform" — the count is right against `CAN-311`'s
note (Fairbrother plus three others) but the note is the only source for it, and
both documents are full text, so a byline reading is available and promotable.

### LOW — `06-cancer.qmd:263-265`, a note-sourced mechanism traded for a vaguer sentence

```
before: "It arises from an alternative promoter inside intron 4 rather than from
  an alternative splice..."
now: "On this book's classification it is an alternative transcript rather than
  an alternative splice..."
```

Removing an uncitable fact was right — the alternative-promoter mechanism is in
`CAN-123`'s **note**, not in its claim. But the note also says the paper states
it ("The paper states this at L10 of the companion record CAN-124's source and in
its own introduction"), which makes it kind 1 and promotable, and the replacement
attributes to "this book's classification" something the source itself asserts.
Promote it and the original sentence comes back with a citation.

### LOW — one note-only caveat the record asks for and the chapter still omits

`CAN-308`'s note: "Tumour growth was measured in HGF-humanised mice, which the
chapter should state, because mouse HGF does not activate human MET." `:810-818`
reports the suppression of tumour formation without it. The new sentence added in
the same place — "Those results are reported in a preprint rather than in a
journal" — is correct (`CAN-308` is `preprint: true`, bioRxiv, no journal
version), so the paragraph was open on the editor's screen when the caveat was
left out.

### Chapter 6 checks that pass, including three substantive fixes

- **`:352` the MDM2-ALT1 table cell** — "no cellular phenotype in an independent
  laboratory" was wrong against `CAN-103`, which reports three positive cellular
  changes; "no change in apoptosis or senescence" is `CAN-103`'s own wording in
  substance, and "independent laboratory" is supported ("Bergen group, no shared
  authors with the Chandler laboratory").
- **`:69-70`** "That design is rare in **the literature behind this chapter**"
  replaces an absence about the literature at large, and **`:1017-1018`** "the **only
  randomised answer in this chapter** is no" replaces "the largest randomised
  answer so far". Both are the `AGENT-BRIEFS.md:656` move, applied correctly.
- **`:1017-1018` "the only randomised answer in this chapter is no"** —
  **checked, and it holds, but only because of its first three words.** The
  chapter carries a second randomised trial eighty-six lines below, at `:1103`
  ("A randomised second-line test in 44 patients with platinum-treated
  non-small cell lung cancer"), so "the only randomised answer in this chapter"
  is false unscoped. "On that question" — whether a recurrent, shareable,
  tumour-restricted epitope is worth vaccinating against — makes it true, since
  the indisulam trial does not bear on it. Worth knowing that the repair rests
  entirely on that clause.
- **`:62-63` "Nearly four in five of those pairs did not survive that adjustment"**
  — 1,640 of 2,110 is 77.7 per cent, and the same sentence now reads identically
  in `06-cancer.qmd` and in chapter 13's home section, so the repair reached both
  instances.
- **`:169-170` "Whether that line is independent of the knock-in above is not settled
  by the author lists"** — exactly what `CAN-116`'s note supports, and the
  chapter correctly does **not** publish the note's "known collaborators in this
  field", which is outside knowledge.
- **`:729-730` "a functional measurement with a position attached"** and the four
  `findlay2018brca1` percentages (89.5, 22.9, 1.8, 1.3) — unchanged and correct.

---

## 8. Chapter 11 — four verdicts narrowed to their overlaps, all four correctly

`ca184d4` rewrote the four sentences the afternoon and evening audits flagged.
All four now state the overlap instead of a verdict on it, and all four check out:

| line | now reads | checks against |
|---|---|---|
| `:909` | "A bound set by an author of the work it bounds counts in that direction" | one shared author (Mayr) — the claim no longer spreads to "a group" |
| `:1408` | "The catalogue shares two names with that peptide work" | Kok sixth and Deutsch eighth of forty-eight, both named in the next sentence |
| `:1496` | "The warning is signed by two of the assessment's own authors" | the warning has exactly two authors and both stand on the assessment's forty-three-name byline |
| `:2588` | "The next paper claims the earlier result as its own authors' work" | the following sentence's first-person abstract statement; "the same authors" is gone |

`:1496` is the model repair of this whole family: the overlap is two of
forty-three in one direction and two of two in the other, and the new sentence
states the direction that is complete rather than the one that is thin.

---

## 9. `index.qmd` — the corpus definition is fixed, and one evening item is still open

```
index now says: "This book's corpus is the searchable collection of documents
  this project works from. An absence stated about the corpus is a statement
  about what was searched there, not about the literature. A few sources were
  read as uploaded files instead, and the chapters using them say so."
```

This answers the evening audit's §7 defect. The definition is now the searchable
collection rather than the set written from, so every corpus-absence sentence in
the book means something, and the uploaded-PDF contradiction is resolved in the
direction the two chapters already took — `12-proteoforms-drugs.qmd:15` and
`06-cancer.qmd:10` both say sources "reached this book as PDFs rather than
through the corpus", and the index now says the same. (The evening audit had
suggested putting the PDFs inside the corpus instead; the resolution chosen is
the one that leaves the chapters alone, and it is consistent.)

**Still open from the evening audit:** its §7 LOW on "this project's metadata",
whose one clause misdescribes the common case. That paragraph is untouched in
this commit range.
