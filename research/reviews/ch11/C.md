# Block C records review: PRO-138 to PRO-184 (46 records)

Reviewer: records-against-sources, block C. Read-only on the repository; no
record was edited. `research/11-transcript-to-protein.yml` untouched. PRO-160
does not exist, which is why 47 ids give 46 records.

## On the tier instruction

My dispatch said no record in this file declares a tier. That is not true of this
block: **all 46 of my records carry a note, and all 46 notes open with `tier:
<description>`.** I said so in my first message to the orchestrator, judged the
existing tiers against what each source did, and **wrote no new tier over an
existing one — none was overwritten.** The correction that arrived mid-review
matches what I found. Two existing tiers are wrong (PRO-176, PRO-184); the other
44 fit what the source did, including the descriptive forms the methods
literature needs.

## Verdict table

| id | verdict | one line |
|---|---|---|
| PRO-138 | ok | 22,644 / 9.7% / 940 / 632 / 3.4% all on L27 with the right denominators |
| PRO-139 | qualifier lost | "did not fold confidently at all" states a prediction-confidence score as a property of the protein |
| PRO-140 | qualifier lost | source warns against the scores as the *sole* criterion; claim says they "cannot be used" |
| PRO-141 | ok | on L80, including the direction of the error |
| PRO-142 | ok | 189 isoforms / 60 genes / two cell lines on L66; selection bias stated |
| PRO-143 | ok | "approximately 50%", both cell lines, cognate-reference comparison all on L68 |
| PRO-144 | ok | both halves on L70; the mouse Purkinje precedent correctly attributed to others |
| PRO-145 | scope too wide | widens NLS to "import and export signals", and "at all" contradicts the FOXP2 exception on the same line |
| PRO-146 | qualifier lost | "was not explained by" asserts absence where L68 reports no *significant* association |
| PRO-147 | qualifier lost | a non-canonical count paired with the whole-catalogue denominator in one sentence |
| PRO-148 | ok | motifs, both lost partners, reduced activity, and the authors' hedge all on L58 |
| PRO-149 | ok | every element on L50, including the PBM-vs-Y1H contrast; note never says preprint (only such record here) |
| PRO-150 | ok | 1,127 / 903 / 555 / 272 / 227 on L28; L136 and L141 confirm the note |
| PRO-151 | ok | 4% and 9% over 555 and 227; 23 and 20 are also on cited L37, not only L35/L112 |
| PRO-152 | ok | 138 studies on L37; the "absence of evidence" distinction is on L20 as the note says |
| PRO-153 | ok | PML and DPF3, 2 of 100, on L83 |
| PRO-154 | number wrong | mouse "about 4 per cent" cannot be 14 of 227 (= 6.2%); the source prints it and the note affirms the denominator |
| PRO-155 | ok | one-third estimate and both companion restrictions on L107 |
| PRO-156 | qualifier lost | claim says "25 of 43 genes"; L102 says "cases", and the record's own note says the claim says "cases" |
| PRO-157 | ok | 27/43, 17 genes, 12/31 verified; the 31 appears only at L99 and is never reconciled (grepped) |
| PRO-158 | ok | supported by L1 — but see shared-anchor finding 2: duplicate of PRO-385 |
| PRO-159 | ok | exemplary: all three figures carry their own denominator and the unit change to "domains" is stated |
| PRO-161 | scope too wide | "an assumption about abundance rather than a measurement of translation" is this project's critique, not the source's |
| PRO-162 | ok | L54 states "Ensembl annotation v85 for human (hg19) (GRCh37.85)" as recorded |
| PRO-163 | ok | ten reads after pooling, 0.1 TPM, uniformity and 3-nt periodicity all on L20 |
| PRO-164 | ok | 929 / 37 tissues / 802 orthologues / 90% on L22 |
| PRO-165 | ok | 0.7–0.9% and 0.1–1.5% on L23; release on L54 |
| PRO-166 | ok | 84,024 / 48,928 / 58–59% / 63–65% / ~40% / 41–54% / ~10% all on L33; the abstract-vs-results discrepancy in the note is real (L10 vs L33) |
| PRO-167 | ok | 34,554 / 29,447 / 56–80% on L30 and L33 |
| PRO-168 | ok | 44,299 / 34,329 / 48–73% / 328,200 / seven datasets verified; the note's direction question is answered below |
| PRO-169 | source metadata wrong | `source.title` is a superseded preprint revision's; the paper at the cited DOI carries a different title and renames the tool ORFquant |
| PRO-170 | source metadata wrong | note says "the citation names the version of record"; the citation is the bioRxiv preprint |
| PRO-171 | source metadata wrong | figures verify on the cited lines but come from the earlier of two preprint revisions held here; the later one gives 0.58 for the same comparison |
| PRO-172 | scope too wide | opening generalises to any transcript-set pipeline while the note says the claim is scoped to one reference |
| PRO-173 | qualifier lost | SH-U means shared between routes *and* unique in the genome, not "placed uniquely by both routes" |
| PRO-174 | ok | both halves on L25; the independence caveat is correctly recorded |
| PRO-175 | qualifier lost | names neither method; the direction is ORQAS over ORFquant, reported by ORQAS's own authors |
| PRO-176 | tier wrong | tier names the project's act ("identification of a denominator ambiguity"), not what the source did |
| PRO-177 | source metadata wrong | five figures verify on the cited lines and all five differ in the later revision of the same preprint |
| PRO-178 | ok | 8,781 / 74.1% / 235 / 2.3% / 1,549 / 15.4% / 2.3–4.8× on L52; "authored none of the five" verified from the paper's own reference list |
| PRO-179 | ok | 2,104 / 19% / 3,525 / 5,894 / 203 / 13 on L54, and the respectively-chain is correctly paired |
| PRO-180 | ok | 87–91% / 32–53% / 17–25% / ~5% / three hits on L57; per-tool reproducibility denominators right |
| PRO-181 | ok | >70% and ~50% in-frame, uniquely mapping reads only, on L49 |
| PRO-182 | qualifier lost | the 241 / 169 / ~89% are RibORFv0.1's output on the high-resolution set; no tool named |
| PRO-183 | qualifier lost | the arm (long-read-RNA-seq reference) is not named, and two bounding facts sit unread in the full text |
| PRO-184 | tier wrong | tier says "matched peptide search" where its own note and the abstract say independent datasets |

**Counts: ok 27, qualifier lost 9, scope too wide 3, source metadata wrong 4,
tier wrong 2, number wrong 1, direction reversed 0, cannot check 0.**

Arithmetic held, as five chapters predicted. Every figure in all 46 claims sits
on a cited line with the right denominator, unit, cohort and arm. There is
exactly **one** arithmetic defect (PRO-154), and it is the source's own error
reproduced. The Calviello figures (PRO-171, PRO-177) are *not* misreads — they
verify byte-exactly on the lines cited — so they are filed as provenance, not
arithmetic. No claim sentence in this block contains a year at all, so no year
can disagree with `source.year`; checked mechanically over all 46 claims and
topics.

---

## The defects that would most change what the chapter says

### 1. PRO-171 and PRO-177 report the earlier of two preprint revisions, under a DOI whose paper renames the tool

`bio_68c4bad06c08` is a bioRxiv revision of Calviello, Hirsekorn and Ohler
titled "SaTAnn quantifies translation on the functionally heterogeneous
transcriptome". Its `meta.json` gives `doi: 10.1101/608794`. The three records
carry `doi: 10.1038/s41594-020-0450-4` with `preprint: true`, which is the
declaration SCHEMA asks for and it is correctly made.

**This corpus also holds a second revision of the same preprint DOI**, as
`bio_0a6fb81b6bfc`, retitled "Quantification of translation uncovers the
functions of the alternative transcriptome" with the tool renamed **ORFquant**
(its abstract's repository link changes from `lcalviell/SaTAnn` to
`lcalviell/ORFquant`). Its figures differ from the ones the records state:

| figure in PRO-177 / PRO-171 | bio_68c4bad06c08 (read) | bio_0a6fb81b6bfc |
|---|---|---|
| ORFs quantified in HEK293 | ~24,000 (L27) | **~20,800** (L29) |
| genes | ~15,000 (L27) | **~12,300** (L29) |
| genes with one translated ORF | 9,183 (L27) | **7,732** (L29) |
| genes with several | >5,800 (L27) | **>5,000** (L29) |
| genes where the major ORF is <50% of output | 554 (L27) | **444** (L29) |
| translation share vs protein share | correlation 0.4 (L47) | **0.58** (L49) |

Verified unchanged between the two: ~80% of genes with the major ORF above 80%
of output (L27 / L29), ~77% consistency across cell lines (L40 / L42), ~20% of
translated genes with several frames (L43 / L45), and the direction of the
scaling-step result (L47 / L49).

**Which revision is later, established from this corpus rather than from
recall.** Both copies carry `pub_date: 2019-04-13`, so the metadata date does
not order them. Two in-corpus citations do:
- `PMC7156646` L124, the ORQAS paper's reference 38, cites "Calviello, L.,
  Hirsekorn, A. & Ohler, U. Quantification of translation uncovers the functions
  of the alternative transcriptome. bioRxiv 608794, Preprint at 10.1101/608794
  (2019)" — the retitled version, under the same preprint DOI.
- `PMC11155197` L119, reference 23, cites the same authors and title as **Nat
  Struct Mol Biol 2020; 27: 717–25, PMID 32601440**.
And the corpus holds that journal paper: **document `20285955`**, `doi
10.1038/s41594-020-0450-4`, `pmid 32601440`, title "Quantification of
translation uncovers the functions of the alternative transcriptome". That is
the exact DOI these three records cite, and its title is not the title in their
`source.title` field.

**What this does and does not settle.** It settles that PRO-169's
`source.title`, and its claim's use of the name "SaTAnn", belong to a
superseded revision while the cited DOI names the ORFquant paper. It does **not**
settle whether the published paper prints 0.4 or 0.58: document `20285955` is
abstract-only here and its abstract carries no numbers. So the honest statement
is that the records' figures come from the earlier of two revisions held here,
the later revision disagrees on six figures, and the version of record cannot be
read in this corpus.

Why it matters most: **PRO-171 is the only measurement in this block of how far
isoform-level translation estimates agree with protein at isoform level**, and
its claim calls the agreement "modest". At 0.58 rather than 0.4 that verdict
weakens. PRO-177 is the rival method's headline, which the chapter sets against
ORQAS's 53 per cent.

Second consequence: PRO-169's claim calls the tool **SaTAnn** while PRO-175's
quote (from the ORQAS paper) names **ORFquant**, and the bibkey is
`calviello2020orfquant`. One tool under two names across four records in one
chapter, with nothing saying they are the same tool. A chapter built from these
records can read SaTAnn and ORFquant as two methods.

### 2. PRO-158 duplicates PRO-385: same document, same line, byte-identical quote, same finding

Both records cite `119260823` L1 (abstract-only, the 2007 PNAS ENCODE protein
complement paper) and both quote **the identical span**, bytes 802–928 of that
line, computed by offset and not assumed. The two claims state the same two
findings in different words — markedly different structure and function, and
little evidence of a protein role. Neither note mentions the other record.

This is the case SCHEMA forbids outright: one line, overlapping quotes, one
finding. It is also the cross-block case the eighth pass exists for (C and G).

The sharpest risk is in PRO-385's own wording, which calls the paper "An earlier
and **independent** examination" and its note calls it "the dissenting
independent voice". If the chapter cites PRO-158 and PRO-385 in one passage it
will present a single 2007 paper as two assessments, one of them labelled
independent — the chapter-6 defect exactly.

### 3. PRO-154 reproduces an arithmetic error in its source and the note endorses the denominator

claim says: "14 mouse genes, about 4 per cent"
source says: L84 pairs 50 human and 14 mouse genes with denominators of 555
curated human and 227 curated mouse genes, and prints the two percentages as ~9
and ~4. For human, 50/555 is 9.0 per cent, correct. **For mouse, 14/227 is 6.2
per cent, not 4.** L33's table row independently confirms 227 as the mouse gene
count. The source's figure is wrong; the record reproduces it, and the note
states that both denominators are "named on the quoted line", which affirms the
pairing that makes the claim false instead of flagging it.
lines read: PMC6114036 L28, L33, L83, L84, L107

A chapter sentence of the form "14 of 227 mouse genes, about 4 per cent" states
something arithmetically false under its own citation. **My own reconstruction,
not the paper's:** the 12–13 per cent at L107 looks like 4+9 for human and 9+4
for mouse, which would mean it inherits the bad mouse figure. The paper does not
show its working for the 12–13 per cent anywhere I found, so treat that as a
hypothesis for the corrections pass, not a finding.

### 4. PRO-140 drops the qualifier that makes the source's warning true

claim says: "Confidence scores cannot be used to pick the real isoform"
source says: L65 warns only against using folding scores as the "sole oracle of
protein function", and closes by telling the reader to bring in several sources
of information. L80 names the two: expression and cross-species conservation.
The authors' position is that the score is insufficient alone, not that it
cannot be used.
lines read: PMC9812405 L64, L65, L80

The VEGFB figures are right (81.7 and 69.5 on L65). A detail the record does not
use and the chapter may want: the lower-scoring isoform, VEGFB-186 at 69.5, is
the **MANE** isoform, which makes the warning sharper.

### 5. PRO-147 and PRO-128 both pair a non-canonical count with the whole-catalogue denominator

claim says (PRO-147): "82,343 non-canonical isoforms ... carried a change in how
accessible a known post-translational modification site was, out of 131,507
isoform sequences at 22,054 genes"
source says: L34 gives 82,343 as a count across the non-canonical isoforms; L11
gives 131,507 isoforms at 22,054 genes as the **whole** catalogue, canonical
included. The two are not numerator and denominator of one fraction.
lines read: bio_c9befc916cc2 L11, L24, L34

Both records' notes forbid the division (PRO-147: "the count must not be
converted to a percentage"; PRO-128: "should be quoted and not converted into
percentages"), and both claims then put the two numbers in one sentence joined
by "out of". This is SCHEMA's note-kind 2 exactly: a prohibition living in a
note nobody reads, where the fix is to name the real denominator inside the
claim. 82,343/131,507 reads as 63 per cent and nothing downstream would stop it.
PRO-128 has the same shape and is not my record.

### 6. PRO-170's note says the opposite of its own source block

claim's note says: "The lines read were the preprint's (bio_68a8e7ff6c37); the
citation names the version of record."
The source block says `journal: bioRxiv`, `doi: 10.1101/2021.01.22.427687`,
`year: 2021`, `preprint: true`. That is the preprint, not the version of record.
`research/ALLOCATION.md` line 141 lists `glinos2021transcriptome` as "preprint
only in this corpus", and line 195 states the version of record appeared in
Nature in 2022.

The same false sentence appears verbatim on **LR-023 and LR-024** in
`research/05-long-reads.yml`, whose source blocks also carry the bioRxiv DOI —
one boilerplate note fragment, three records, two chapters, wrong in all three.
This is the dangerous direction of note error: it reassures a later pass that no
re-check against a published version is needed, when ALLOCATION requires exactly
that for every number from a preprint-only source. All of PRO-170's own figures
verify on L33 and L156, and it does not reuse chapter 5's L43/L47 or chapter 9's
L23/L31/L34/L47/L51, as its note says.

**And the version of record is in this corpus after all** — see the provenance
section. ALLOCATION is wrong to list it among the published versions the corpus
does not hold.

### 7. PRO-184's tier contradicts its own note, and "only 603" inverts the authors' sentence

tier says: "transcriptome-wide count with a matched peptide search"
the same note says: "measured against independent datasets rather than matched
samples". Both cannot hold. The abstract (L1) presents the 603 peptides as a
confirmation from integrating 456 mass-spectrometry datasets.
claim says: "**only** 603 of the encoded small peptides were seen at the protein
level", and the topic line calls it a "peptide shortfall". Neither "only" nor
the 603-of-7,767 subset relation is in the abstract, and the document is
abstract-only, so the subset relation cannot be checked here at all.
lines read: 177026896 L1 (whole abstract); meta.json

### 8. PRO-145 widens one signal class into two and drops the exception on its own line

claim says: "localisation could not be predicted from annotated nuclear import
and export signals **at all**"
source says: L70 reports no clear association between localisation and the
presence of an **NLS**. NES appears on that line only in a remark about the
incompleteness of NLS/NES annotation databases, not in the tested association.
The same line also says FOXP2 isoform localisation **can** be explained by the
annotated NLS, which is the exception "at all" denies.
lines read: PMC11014633 L70

---

## Smaller defects, with evidence

**PRO-139** `qualifier lost`. claim says the most commonly observed isoform "did
not fold confidently at all". pLDDT is the predictor's confidence, not the
protein's folding, and L35 states that a score below 70 may indicate either
prediction failure **or** intrinsic disorder. The claim's second clause states
the threshold correctly and the note keeps both readings, so this is phrasing
rather than arithmetic — but as written a chapter can say that at a third of
human genes the main protein does not fold. L27 and L35.

**PRO-146** `qualifier lost`. claim says localisation "was not explained by
which partners it binds". L68 reports no *significant* association, then gives
three reasons it might be absent — masking by unrelated interactions,
unmeasured protein–RNA interactions, and limited numbers tested. All three are
in the note and none in the claim.

**PRO-156** `qualifier lost`. claim says "for only 25 of 43 **genes**". L102
reports 25 of 43 **cases** and never says whether a case is a gene or an
isoform. The record's own note says "The claim uses the paper's own word, cases"
— the claim does not. One of the two has to give. The note's reconciliation
arithmetic is otherwise correct against L102 and L118: the breakdown accounts
for four of sixteen failures while 25/43 implies eighteen, and L118 puts the
failure rate at one-third, which matches neither.

**PRO-161** `scope too wide`. claim says the proportional split "is an assumption
about abundance rather than a measurement of translation". The abstract (L1 of
66984484) presents the method as yielding a more accurate estimate than naive
mapping — the authors' framing is a gain, not an assumption to be discounted.
The mechanism half of the claim is supported; the judgement half is this
project's and is attributed to the paper by citation. SCHEMA note-kind 3: the
chapter can say it in its own voice or not at all.

**PRO-172** `scope too wide`. claim opens "A ribosome-profiling pipeline that
aligns to a chosen transcript set cannot assign a footprint to an isoform even
in principle" — a statement about any such pipeline. The note says "the claim is
scoped to that reference and not to ribosome profiling in general". It is not.
Everything after the colon verifies exactly on L39 (GENCODE v34, GRCh38.p13,
APPRIS principal, longest retained, 27,315 − 7,579 = 19,736).

**PRO-173** `qualifier lost`. claim says 75.4 per cent is the share "that both the
genome and the transcript-set route place uniquely". L66 defines SH-U as reads
found by **both** routes and classified as uniquely mapped **to the genome**; the
transcriptome side carries a MAPQ≥10 filter, which is a threshold, not a
uniqueness call. Reading the label as "unique by both routes" is the
threshold-as-flag substitution. I report this with lower confidence than the
others — MAPQ≥10 is near-uniqueness, so the gap is small — but the claim states
more than the definition does. All seven percentages verify on L100.

**PRO-175** `qualifier lost`. claim says "the isoforms called translated by **one
method** ... than **the other method's** did". L40 names them: ORQAS included
more short- and very-short-region cases than ORFquant, and ORQAS identified more
microexons in all tested samples. The method that wins is the one whose authors
wrote the paper. The note says "reported by one method's authors" without saying
which, and PRO-174 uses "the second method" for ORFquant, so the two records'
anonymous labels do not agree with each other.

**PRO-176** `tier wrong`. tier reads "identification of a denominator ambiguity
inside one source". That is what the record does, not what the source did; the
source computed transcriptome-wide proportions over Ensembl v85. A tier is
checked against the source's method, so this one reads as an error to the next
reviewer. The claim itself is excellent — all nine figures verify on L24 with
their three distinct denominators, and L10 confirms the note's point that the
abstract's "of the expressed genes" matches the first of them.

**PRO-182** `qualifier lost`. claim says the merge "yielded 241 translated small
frames found only with the long-read assembly and 169 only with the short-read
one, on an overall overlap of about 89 per cent". L65 attributes all three
figures to **RibORFv0.1** on the **high-resolution** HeLa-S3 data, with RiboCode
giving similar results. In a paper whose finding is that five tools differ by
2.3–4.8× (L52), an unattributed count is an unattributed arm. The 141, the
1,106 and the authors' "marginal" verdict all verify.

**PRO-183** `qualifier lost`, plus two facts left unread. claim says "a reference
built from the sample's own RNA sequencing placed 98.70 per cent ...". The
abstract scopes that to the **long-read** RNA-seq reference arm and says
short-read references gave similar primary placement accuracy — the arm is not
named in the claim. The record declares `text_access: full_text` but anchors
every number to L1, the abstract, while the document has 100 lines. Two
qualifiers sit in the unread methods and bear directly on the note's own
"benchmark was run by the authors of the winning method" caveat:
- **L34**: the simulated Ribo-seq footprints were generated with RiboMap's own
  `footprint_generator` utility — the ground truth came from the comparator's
  own simulator.
- **L36**: the comparison evaluated complete workflows, references and
  allocation rules together, so the margin cannot be attributed to the
  assignment step alone, which is the use PRO-161's note invites.
Both are missing facts, SCHEMA note-kind 1, and promotable to claims.

**PRO-149** declaration gap. It is the only record in this block with
`preprint: true` whose note never says so. Block C holds **seven** Lambourne
records (PRO-142, 143, 144, 145, 146, 148, 149) and **six** of their notes
declare it ("Preprint, as PRO-105"). AGENT-BRIEFS makes saying it in the note a
hard constraint. Every element of PRO-149's claim verifies on L50.

---

## Questions my dispatch asked me to settle

**PRO-168's note asks a reviewer to check the direction of the validation trend
before it is used.** Answered from text, without opening the figure: L32 states
that the rate of validation decreased with the region length and calls that
expected for mass spectrometry. The note's reading is the source's own sentence.
The claim does not use the direction, which is the right call — the figure would
be needed to go further and SCHEMA rule 4 bars building on it.

**PRO-157's note says the 12/31 and 27/43 denominators are never reconciled.**
Confirmed by grepping the whole document for "31 genes", "/31" and
"biochemically distinct": the 31 appears once, at L99, and nowhere else.

**PRO-178's note says the benchmark came from "a group that authored none of the
five" tools.** Verified from the paper's own reference list rather than from
recall: L117 attributes Ribo-TISH to Zhang P et al. (Nat Commun 2017), L118
RiboCode to Xiao Z et al. (NAR 2018), L119 ORFquant to Calviello, Hirsekorn and
Ohler, and L116 RibORF to Ji Z. The authors are Tong, Hah and Martinez (L3), who
appear in the reference list only as authors of their own prior smORF biology
papers. The note holds.

**One independence detail nobody has recorded.** `PMC11155197` L88 thanks Dr
Jorge Ruiz Orera for advice on running ORFquant. Ruiz-Orera is the second author
of `PMC7156646`, the ORQAS paper that PRO-174 and PRO-175 cite and that competes
with ORFquant. So the third-party benchmark's handling of one compared tool was
advised by an author of that tool's direct rival. It is in the
acknowledgements, so it is readable and promotable (note-kind 1), and it belongs
in the cross-block matrix pass.

**Does any block-C claim rest on a caption or table cell as its sole anchor?**
No claim does. One note does: PRO-157's "subcellular localisation as the
distinguishing property for four human and four mouse genes (L91)" is the
researcher's own count of gene names in a **table row** — L91 is a row of the
classification table listing four human and four mouse gene symbols. No body
line states that count. If the chapter wants it, it needs a body anchor or a
`leads` entry, per the caption rule.

---

## Shared anchors

Computed across all 316 records of the file, keyed on each **individual** line
label rather than the `lines:` string, with quote byte offsets inside the dumped
line rather than assumed. Thirteen lines carry more than one record and touch
this block.

| doc, line | records | spans | declared |
|---|---|---|---|
| 119260823 L1 | PRO-158, PRO-385 | **identical, 802–928** | **neither** |
| PMC11014633 L58 | PRO-106, 108, 126, 148 | 291–366, 460–582, 808–955, 2007–2130; all six pairs disjoint | **all four, on all four** |
| PMC11014633 L68 | PRO-143, PRO-146 | 5–164, 510–636, disjoint | both |
| PMC11014633 L70 | PRO-144, PRO-145 | 591–735, 1080–1156, disjoint | both |
| PMC9812405 L27 | PRO-138, PRO-139 | 597–744, 1181–1302, disjoint | both |
| PMC6114036 L37 | PRO-151, PRO-152 | 201–326, 338–454, disjoint | both |
| PMC6114036 L28 | PRO-150, PRO-151 | 667–798; PRO-151 quotes L37 | **PRO-151 only** |
| PMC6114036 L107 | PRO-154, PRO-155 | 566–710; PRO-154 quotes L84 | **neither** |
| PMC7156646 L33 | PRO-166, PRO-167 | 618–696; PRO-167 quotes L30 | **neither** |
| PMC7156646 L54 | PRO-162, 165, 166, 167, 168, 176 | only PRO-162 quotes L54 (528–653); the other five cite it for the release | **none of the six** |
| bio_68c4bad06c08 L38 | PRO-171, PRO-177 | neither quotes L38 | **neither** |
| bio_c9befc916cc2 L11 | PRO-128, PRO-132, PRO-147 | only PRO-132 quotes L11 (78–214) | PRO-147 half ("as in PRO-132"); PRO-132 nothing |
| bio_c9befc916cc2 L34 | PRO-128, PRO-147 | PRO-128 175–271; PRO-147 quotes L24 | **PRO-128 only** |

**Illegitimate: one.** 119260823 L1, PRO-158 and PRO-385 — identical span, same
finding, undeclared on both sides. Finding 2 above.

**Legitimate but undeclared or one-sided: eight lines.** Every pair's quoted
spans are disjoint and every pair states different findings, so each is
permitted; the declarations are missing. Two deserve naming:

- **PMC7156646 L54 carries six records.** Five cite the methods line only to
  state the Ensembl v85 release. That is legitimate and it is also the largest
  undeclared group touching this block; a reviewer meeting any one of them alone
  cannot tell it from a double count.
- **bio_c9befc916cc2 L34, PRO-128 and PRO-147.** PRO-128's note declares the
  share and explicitly asks the records reviewer for a ruling. **Ruling: the
  pair is legitimate** — PRO-128 quotes L34 and PRO-147 quotes L24, the spans do
  not overlap, and the two take different counts (49,856 Pfam-domain losses
  against 82,343 PTM-accessibility changes) from the same sentence. PRO-147 does
  not declare it back. Asking rather than assuming was the right move; the
  denominator defect in finding 5 is the real problem on that line, not the
  sharing.

---

## Preprints and provenance

27 per cent of this chapter is preprints, and my dispatch asked specifically
whether any record read from a preprint carries a journal DOI without saying so.
**In this block, every one says so except PRO-149's note.** `meta.json` for
PMC11014633 confirms the Lambourne text is the preprint (`journal: bioRxiv`,
`doi: 10.1101/2024.03.12.584681`, `pub_year: 2024`); the records' `year: 2025`
is the journal issue year, which is what SCHEMA asks for.

Four things the orchestrator should know.

**1. All three journal versions behind this block's preprints ARE in the corpus,
as abstract-only records.** I first reported them absent on the strength of
`paperclip sql -s all` on their DOIs, which returned nothing.
AGENT-BRIEFS warns that `sql` does not reach abstract-only records, and
`grep --source abstracts "<title phrase>" /papers/` found all three at once:

| version of record | corpus id | doi | year |
|---|---|---|---|
| Quantification of translation uncovers the functions of the alternative transcriptome | `20285955` | 10.1038/s41594-020-0450-4 | 2020 |
| Widespread variation in molecular interactions and regulatory properties among transcription factor isoforms | `112965468` | 10.1016/j.molcel.2025.03.004 | 2025 |
| Transcriptome variation in human tissues revealed by long-read sequencing | `175536821` | 10.1038/s41586-022-05035-y | 2022 |

Each DOI is exactly the DOI the corresponding records cite. **So
`research/ALLOCATION.md` is wrong on two points**: it states that the published
version of `glinos2021transcriptome` is one the corpus "does not hold", and it
lists `glinos2021transcriptome` as preprint-only. The corpus holds the Nature
2022 record. Whether to re-anchor is not mine to decide, but the re-check
ALLOCATION demands is now possible for all three, within limits:
- **Lambourne**: the published abstract reports 693 isoforms of 246 TF genes and
  two-thirds of alternative isoforms differing in one or more activities. Those
  are whole-study scope figures and are not the subset PRO-142 and PRO-143
  measure (189 isoforms of 60 genes for the imaging assay), so they neither
  confirm nor contradict those two records. The ~50 per cent localisation and
  condensate figure is not in the published abstract, so **PRO-143 still cannot
  be checked against the version of record** from this corpus.
- **Glinos**: the published abstract reports just over 70,000 novel transcripts
  and protein-expression validation of 10 per cent of novel transcripts. PRO-170
  records 1,367 validated novel transcripts out of 29,759 transcripts above 5
  TPM, 61 per cent of them novel — a different denominator, so again not a
  contradiction, but it is the version-of-record figure for the same analysis
  and PRO-170 should be checked against it.
- **Calviello**: the published abstract carries no numbers, so finding 1 cannot
  be closed against it.

**2. ALLOCATION's regeneration check cannot see the Lambourne case.** The snippet
in `research/ALLOCATION.md` filters on
`str(s['doc_id']).startswith('bio_')`. PMC deposits bioRxiv preprints, so
PMC11014633 is a preprint with a PMC id and escapes the filter entirely. Running
the intended check over chapter 11 gives **nine** bibkeys read as preprints but
cited with a journal DOI, and **three are not `bio_`-prefixed**:
`lambourne2025tfisoforms` (PMC11014633, seven records in this block),
`floor2016tripseq` (PMC4764583) and `navid2026nagnagvariants` (1000866153). Of
the nine, **two are already in ALLOCATION's list** (`kerry2024rps24hypoxia`,
`magadi2025rps24`) and **seven are absent**, including `lambourne2025tfisoforms`
and `calviello2020orfquant`. ALLOCATION predates this chapter's pass, so the
absences are expected; the `bio_` filter is the part that will not fix itself.

**3. The peer-reviewed Ribomap paper is in this corpus with full text, and
PRO-161 does not use it.** PRO-161 rests on `66984484` L1, the 2015 bioRxiv
abstract. The Bioinformatics 2016 version is held as **PMC4908323**
(`10.1093/bioinformatics/btw085`, `pmid 27153676`). This is the
`betz2024mycorrhizal` situation ALLOCATION describes, and the published text
carries better evidence for what PRO-161 reaches for: L14 reports that in the
HeLa data only **14 per cent** of mapped reads map uniquely to a single location
of a single isoform, **64 per cent** map to multiple mRNAs because of
alternative splicing, and the method's mapping rate is 50 per cent against 7 per
cent when only unique reads are used. The same line states the authors' framing
plainly — the method keeps multi-mapped reads rather than discarding them — which
is the framing PRO-161's claim argues against.

**4. The Calviello case is finding 1**: a second revision of the same preprint
DOI is held under the published title with six different figures.

---

## Tiers

44 of 46 tiers fit what the source did, including the descriptive forms this
chapter needs — "practitioners' own statement of a limitation" (PRO-141, on a
discussion paragraph that is exactly that), "literature curation against a
stated standard of evidence" (seven Bhuiyan records; L20 and L141 do state the
standard), "head-to-head method comparison on shared input" (PRO-174, PRO-175),
"benchmark of five named tools on one shared dataset by a group that authored
none of the five" (PRO-178, verified above). Two are wrong: PRO-176 and PRO-184.

**Tiers I could not have written honestly had they been missing**, with the form
I would have used:

- **PRO-183**: every number is from the abstract although the full text is
  present. Honest form: `tier: method assessment against simulated ground truth,
  read from the abstract only`.
- **PRO-184**: abstract-only document, no methods readable. Honest form:
  `tier: transcriptome-wide count with a peptide search against public datasets,
  read from the abstract only`.
- **PRO-158**: abstract-only, no counts anywhere in the held text. Its existing
  tier already says so — "stated without numbers in the only text this corpus
  holds" — which is the model the other two should follow.
- **PRO-171**: the tier says "correlation between two assays on the same cell
  lines", which is right — L45 states the protein abundances come from published
  mass-spectrometry data for the same cell lines — but **which** cell line the
  0.4 belongs to is not stated on L47 and can only be read off Figure 5c. The
  claim must not be read as a pooled six-line figure.

## Notes that are wrong about the study they name

Three, in the dispatch's named class:

1. **PRO-170**: "the citation names the version of record" — it names the
   preprint (finding 6).
2. **PRO-184**: tier says "matched", note body says "independent datasets"
   (finding 7).
3. **PRO-171**: "Those authors read the result as good agreement where enough
   signal exists, which is their interpretation of a coefficient of 0.4." The
   "good agreement" sentence closing L47 summarises all of Figure 5, including
   the **0.57 to 0.87** gene-level correlations reported at L45. It is not their
   verdict on the 0.4. A chapter sentence saying these authors call a correlation
   of 0.4 good agreement would misrepresent them.

Plus four **stale** notes, harmless but misleading to a later pass: PRO-158,
PRO-161, PRO-169 and PRO-184 all say authors or journal are absent from
`meta.json` and are therefore `RESOLVE_FROM_DOI`. The absence is real — I checked
all four `meta.json` files — but the fields are now filled with
`metadata_source: crossref`, so the notes describe a state that no longer exists.

## Qualifiers my reading turned up that the prose will need

Written as notes, with SCHEMA's kind marked. None is a rule.

- **kind 1, missing fact, promotable.** PRO-183: the ground-truth footprints were
  produced by RiboMap's own `footprint_generator` utility (L34), and the
  comparison evaluated complete workflows including references and allocation
  rules (L36).
- **kind 1, promotable.** PRO-171: the protein abundances are **published**
  third-party mass-spectrometry data for the same cell lines, not data generated
  in that study (L45). This strengthens rather than weakens the comparison, and
  the chapter should be able to say so.
- **kind 1, promotable.** PRO-174 and PRO-175: the comparison is reported by
  ORQAS's own authors; the byline is readable, so the attribution can be a claim.
  For PRO-175 it also fixes the unnamed-method problem.
- **kind 1, promotable.** PRO-178: an author of the rival ORQAS method advised on
  running ORFquant in this third-party benchmark (PMC11155197 L88).
- **kind 1, promotable.** PRO-140: the lower-scoring VEGFB isoform (69.5) is the
  **MANE** isoform, named on L65, which makes the authors' warning sharper than
  the record states.
- **kind 1, promotable.** PRO-161: the quantitative version of its own point is
  on PMC4908323 L14 (14 per cent uniquely mappable, 64 per cent ambiguous
  through splicing).
- **kind 3, the book's own judgement, not promotable.** PRO-177's "better
  specified and point the other way", PRO-161's "an assumption about abundance
  rather than a measurement", PRO-172's "cannot even in principle" and
  PRO-165's "the nearest thing to a false-positive rate". Each is defensible and
  none is in its source. The chapter can own them in its own voice; behind a
  citation they are the defect that produced a false citation on this book.

---

## Method, and what I got wrong

Every line this report rests on was dumped to its own file in my own block
subdirectory and read whole. **132 distinct document lines** across 17
documents, plus eight `meta.json` files.

**Cited-versus-opened diff, run and passed.** I extracted every
`(doc_id, line)` pair from the `lines:` field of all 46 records — **53 pairs** —
and diffed it against the set of `L<n>:` labels in my dump files:
**none cited but never opened.**

**Six-word shingle check, run.** I shingled this report at six words against
all 117 dump files. A first draft returned 120 matching shingles; I rewrote the
longest verbatim stretches into my own words, because AGENT-BRIEFS warns that a
corrections agent writing from a reviewer's "source says" line carries the
paper's words into a record. **The delivered version returns 71 matches, 57 of
them distinct, and its longest contiguous verbatim run is 23 words**, which is
the reference-list entry quoted in finding 1 to establish the revision order.
Every remaining match is a document title, a DOI, a span this report presents as
a quotation, or the table row quoted in order to show that it is a table row.
No source sentence appears here as my own prose, and most "source says" lines
are my own words plus the line number, by design.

**I truncated corpus output three times and must disclose it.** I piped
`paperclip skill` through `head -120`; and I read two `paperclip grep` listings
through `cut -c1-700` and `sed -n '1,4p'`. The second mattered: **the Calviello
revision figures in finding 1 first reached me through a `cut`**, which ended
L29 mid-sentence at "with the except" and L49 at "Supplemen". I re-read L29, L42,
L45 and L49 whole with `cat --lines` before writing finding 1, and all six
figures plus the three unchanged ones held. The published-Ribomap lines went the
same way and were re-read whole as L14–L16. No conclusion here rests on a
truncated read, but it should not have taken a second pass.

**Four things I concluded and then reversed.**

1. **The three journal versions are not in the corpus.** I reported this on the
   strength of `sql -s all` returning nothing for their DOIs, which is precisely
   the failure AGENT-BRIEFS documents — `sql` does not reach abstract-only
   records. `grep --source abstracts` found all three immediately. This reversal
   rewrote the provenance section and produced the finding that ALLOCATION is
   wrong about the Glinos version of record. A failed lookup is not absence, and
   I had to be told twice.
2. **The order of the two Calviello preprint revisions.** My first basis was the
   tool's naming history, which is recall, not evidence; and the `pub_date` is
   identical in both copies, so it cannot order them. I replaced that with two
   in-corpus citations (PMC7156646 L124, PMC11155197 L119) and the corpus record
   of the journal paper itself (`20285955`). The conclusion survived; the ground
   under it did not.
3. **PRO-174.** I first marked it `qualifier lost`, on the view that presenting
   one method's adverse finding about its rival as plain fact is the defect class
   this chapter is full of. On re-reading L25 and the record's note, the note
   does record the independence caveat and the claim does follow from the line,
   so I reversed it to `ok` and moved the point into the promotable-note list.
4. **PRO-171 and PRO-177's verdict.** I first wrote them as `number wrong`. Both
   sets of figures verify byte-exactly on their cited lines, so `number wrong`
   would have told a corrections agent to look for a misread that is not there.
   They are `source metadata wrong`, like PRO-169.

**Four hypotheses I raised and then settled against myself** — these are not
reversals, but each would have become a false finding had I not opened the line:
PRO-179 (the "203 and 13 respectively" chain, which resolves correctly once both
clauses' antecedents are traced); PRO-162 ("v85 on hg19", which L54 states
exactly as recorded); PRO-168 (the validation-direction question, which L32
answers in text); and PRO-154 (which I first took for the record's arithmetic
error and is the source's).

**One finding whose shape changed on a second look.** I flagged PRO-147's
denominator on first reading, but took it for a single-record phrasing problem.
Setting its claim beside PRO-128's showed the same "out of a catalogue of
131,507" construction under two notes that both forbid the division — which makes
it a pattern worth a corrections pass rather than a one-line fix.
