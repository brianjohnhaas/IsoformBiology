# TREE: records for the gaps a coverage review opened in chapter 9

Block: `research/reviews/ch09/gaps/TREE.yml` — 37 claims, `CAT-540` to `CAT-576`,
and 6 `leads`. Ids start at 540 because `promotions2/P1.yml` was still growing
through 518 while this pass ran; the gap is deliberate headroom, not a mistake.

Four documents, none of which had a single record anywhere in `research/*.yml`
before this pass:

| doc | what it is | bibkey |
|---|---|---|
| `PMC12047660` | a 12-method, 21-species annotation benchmark across six clades | `freedman2025treeannotation` |
| `PMC10435374` | a single-author perspective on annotating the eukaryotic tree | `guigo2023biodiversity` |
| `PMC7116059` | a review of human genome annotation by three EMBL-EBI authors | `zerbino2020annotating` |
| `PMC12462614` | a 2025 recount of the three human coding-gene catalogues | `maquedano2025codingcatalogues` |
| `PMC11701607` | the reference annotation project's own status paper | `mudge2024gencode` |

Two records reuse existing bibkeys, `morales2022mane` (`PMC9007741`) and
`mudge2024gencode` (`PMC11701607`); both source blocks were copied out of the
chapter's own records rather than retyped.

Every `note` is marked with which of SCHEMA's three note kinds each of its
caveats is, so a promotion pass is not sent at a kind 2 or kind 3.

## What each record is for

**Most of the tree has no catalogue (CAT-540 to CAT-543, all on `PMC12047660` L10).**
540 the counts: 1,101 of 9,651 metazoan and 169 of 1,913 flowering-plant
reference genomes annotated by NCBI, read off NCBI's own dataset pages on
12 December 2024. 541 NCBI's coverage of its own holdings, both figures written
as inequalities. 542 the entry conditions — chromosome-level assembly plus
existing RNA-seq. 543 the authors' statement that the centralised pipelines
cannot absorb the work and their expectation that NCBI will not keep pace.
Four records on one paragraph with four disjoint quotes; each declares the other
three.

**What a tool actually returns (CAT-544 to CAT-546).** 544 seven of the twelve
methods return coding genes only, four return transcripts without CDS, one
returns both. 545 AUGUSTUS sits at the core of six of the twelve. 546 the
missing non-coding RNA and untranslated regions are the authors' presumption
from tool design and not a measurement — see below.

**What stands in for truth outside human (CAT-547, CAT-548).** 547 for one of
the six clades the only available annotations were unavailable or had been
produced by a tool under test, which the authors say disqualifies them as a
truth set. 548 elsewhere they used NCBI annotation as an explicitly *putative*
benchmark. These two are the anchored facts under the reviewer's framing; the
framing itself is a lead, not a claim.

**The isoform finding (CAT-549).** TOGA, the method that tops the benchmark on
ortholog recovery, recovers only splicing already present in the source genome,
so the same authors call it the wrong choice for anyone studying how splicing
evolves. This is the record in the block that bears hardest on the book.

**Scope and resources (CAT-550 to CAT-552).** 550 the benchmark's own reach:
six groups, 21 species. 551 roughly two million known species, about 10,000
eukaryotic genomes sequenced by end-2022, the Earth BioGenome Project and the
Darwin Tree of Life launched to sequence all of them. 552 the constraint: those
annotations will have to be produced on a small share of what human annotation
received.

**What curators are still needed for (CAT-553, CAT-554).** 553 the transcript
classes a perspective names as beyond automatic pipelines — short, intronless,
antisense, chimeric, poorly conserved, pseudogenes. 554 that perspective's
explicit sampling *proposal*, four tiers from ~300 classes down to ~200,000
genera.

**Why two human annotations exist (CAT-555 to CAT-558).** 555 the sentence this
pass was sent to verify, with its speaker inside the claim. 556 the
reconciliation product. 557 the confusion cost and the body that absorbs it.
558 the two projects' own joint description of their relationship as
convergence. Three records share `PMC7116059` L49 with disjoint quotes and all
three declare it.

**What curation cost in time (CAT-559).** About 13 years for HAVANA's
first-pass manual annotation of the human reference genome.

**The three-way disagreement (CAT-560 to CAT-565).** 560 the merge: 21,871
coding genes, 19,268 agreed by all three, 2,603 disputed, and agreement *down*
by 178 against the earlier merge — the full-merge direction, recorded as its own
claim so the convergence records cannot stand alone. 561 the anatomy, nine
categories with counts, recorded as the paper's "most common explanations" and
not as a partition. 562 the proportions the paper computes itself, so the book
need not divide. 563 UniProtKB's data model, with `TMPO` and `Q9ULZ0`. 564 the
immunoglobulin and T-cell receptor technicality. 565 the authors' own changed
inclusion rule between the two analyses.

**The convergence (CAT-566 to CAT-570).** 566 the 717 and the 32.3 per cent,
each with the exclusion that produces them stated inside the claim. 567 the
restricted end-state: agreement up by 249, disagreement down to slightly over
1,500, Ensembl/GENCODE holding 112. 568 the 99.5 per cent, recorded together
with the fact that the line gives it no denominator. 569 the plan to reclassify
readthrough genes. 570 the group's prior record of flagged genes that curators
later moved.

**Who does the auditing (CAT-571, CAT-573, CAT-574).** 571 the recount's
affiliation and funder, as facts and nothing else. 573 the correction that
matters: the reference annotation project's own status paper places the CNIO
Bioinformatics Unit **inside GENCODE**, evaluating mass-spectrometry support for
annotated and proposed proteins, and carries two of the recount's three authors
on its byline. 574 the recount scores variant ratios using APPRIS principal
transcripts, which the same line says feed MANE Select selection.

**CAT-572** anchors the ranking that CAT-549's caveat qualifies: TOGA scored
highest on proteome completeness in every vertebrate tested except the dog.

**CAT-575 and CAT-576** exist because two numbers were sitting in notes where
nothing can cite them. 575 the headline the chapter lacks: the human coding-gene
count runs from 19,950 to 20,485 depending on which of the three references is
read, against 21,871 in the merge and 19,268 agreed by all three. 576 the
recount's starting count of 20,444 Ensembl/GENCODE coding genes, which is the
figure `CAT-568`'s note needs in order to say the 99.5 per cent cannot be
reproduced.

## One finding reversed in review

My first draft of `CAT-571` said the recount group "sits at neither of the
catalogues it grades", on the strength of its CNIO affiliation line. That was
wrong, and wrong in the direction that flatters the chapter. Checking it turned
up the opposite:

- `PMC11701607` L99, the reference annotation project's own status paper:
  **within GENCODE, the CNIO evaluates mass spectrometry support** for existing
  and prospective protein annotations in human and mouse. L17 lists the CNIO
  Bioinformatics Unit among that paper's affiliations.
- That paper's byline at L3 carries Miguel Maquedano and Daniel Cerdán-Vélez,
  two of the recount's three authors.
- The recount itself runs through APPRIS, which it describes as feeding MANE
  Select selection and through which it will distribute its own merged gene list.

So the 2025 recount that finds Ensembl/GENCODE the most consistent of the three
catalogues was made by a group that contributes to GENCODE. That is the case the
synthesis says earns an independence check — a group scoring a product it works
on — and it is now `CAT-573` and `CAT-574`, with `CAT-571` reduced to the two
facts its lines actually carry. An affiliation line cannot show that a group is
outside a consortium, and I had treated it as if it could.

## Where these belong

`CAT-549`, `CAT-553` and `CAT-554` belong in chapters 2 and 3 at least as much
as in 9, and `CAT-549` most of all: it is the mechanical reason a non-human
isoform catalogue built by annotation transfer cannot hold a lineage-specific
isoform. `CAT-540` to `CAT-543`, `CAT-551` and `CAT-552` serve all three
chapters. Neither chapter 2's nor chapter 3's research file mentions BRAKER,
TOGA, Liftoff, AUGUSTUS or the Earth BioGenome Project, and neither holds a
record from any of the four documents read here. Lead 2 routes this.

## What the reviewer reported that the documents do not support

1. **"Seven of twelve commonly used tools."** The twelve are
   method-and-evidence configurations, not twelve programs: BRAKER appears three
   times, Comparative AUGUSTUS twice, StringTie and Scallop twice each for two
   aligners. Seven of twelve is right about the configurations and wrong about
   the software. `CAT-544` says configurations; `CAT-545` records what sits
   under six of them.
2. **"No non-coding RNA and no untranslated regions."** The source says those
   tools make no attempt at such features and that the authors therefore
   *presume* the features absent. It is a presumption from design, stated as
   one, and no measurement of missing non-coding RNA or untranslated regions
   appears. `CAT-546` records it as a presumption.
3. **"717 fewer disagreements than in 2018, about a third fewer."** Those
   figures exist only in a comparison the authors deliberately ran with
   immunoglobulin and T-cell receptor fragments and readthrough genes held out
   of both ends — two of the three largest disputed categories. On the full
   merge the three-way agreement *fell* by 178 genes and the paper's own
   abstract plays the comparison down. Reported without the exclusion the
   convergence is a different claim from the one the paper makes. `CAT-566` and
   `CAT-567` carry the condition; `CAT-560` carries the other direction.
4. **"99.5 per cent of one project's coding genes agreeing with both others."**
   The line prints the figure with neither a denominator nor a condition. The
   sentence after it is explicitly conditional, and 99.5 per cent cannot be
   reproduced from the 20,444 Ensembl/GENCODE coding genes and 19,268 three-way
   agreed genes the paper prints elsewhere. `CAT-568` records the figure and the
   gap; the arithmetic objection is this project's and is marked as such.
5. **"The protein database being protein-based rather than coordinate-based."**
   The contrast the source draws is proteins against genes. "Coordinate-based"
   is nowhere on the cited lines. `CAT-563` uses the source's contrast.
6. **"Submission requires a chromosome-level assembly with RNA-seq evidence."**
   Close, but it is NCBI's requirement for annotating a submitted genome as
   these authors report it, not a policy document read here, and the data
   requirement is that RNA-seq exist for the species rather than that it be
   submitted as evidence. `CAT-542` scopes it.
7. **"To stimulate research by providing a point of comparison."** Verified, and
   narrower than the synthesis makes it. See below.

Two of the reviewer's pointers did not earn records. `PMC7116059` L48 is
assembly stewardship by the Genome Reference Consortium, not duplication, and
L84 is a figure caption, which SCHEMA forbids as a sole anchor.

## The deliberate-duplication point: my view

The synthesis calls this "the single most consequential thing in any of the four
reviews". The sentence is real and says what the reviewer says it says. I do not
think it carries the weight placed on it, for four reasons.

1. **It states a function, not a decision.** The line says the two-pronged
   effort *serves to* stimulate research. It does not say the duplication was
   created in order to do that, and nothing on the line or around it offers
   evidence that it does. "Designed redundancy" is a step past the source.
2. **One of the two duplicating parties is speaking.** All three authors share
   one EMBL-EBI affiliation line (L4), and L26 of the same paper places the
   HAVANA manual-annotation group there after its merge into Ensembl. The
   nearest thing to a statement from the NCBI side is `CAT-558`, from the MANE
   paper the two institutions wrote jointly, and it describes their past
   dealings as an effort *to converge*. That does not contradict the comparison
   sentence — L49 states a benefit and two containment mechanisms in the same
   paragraph, so comparing and converging plainly coexist — but it means no
   source read here states a purpose for the duplication from the RefSeq side.
   Scope of that negative: not found by a within-document grep of the MANE
   paper on `comparison|parallel|independent|two annotation|duplicat`, which
   returns its own pipeline-independence and comparison figures and no purpose
   statement.
3. **The paragraph itself prices the duplication as a cost.** The same L49 names
   a continuous comparison published as a product and a nomenclature committee
   paid to stop two reference annotations confusing people. A sentence about a
   benefit sitting between two mechanisms for containing the harm is weaker
   evidence of design than it looks.
4. **The chapter's own existing records already bear on it.** `CAT-106` and
   `CAT-426`, both on the MANE paper's L42, establish three successive
   reconciliation projects from 2005 onward, the third recommended over the
   second by the people who built both. And the 2025 recount attributes its
   measured convergence to MANE and GIFTS — a recount that, per `CAT-573`, was
   made by a group inside GENCODE, which the chapter should say when it cites
   the attribution.

So the usable finding is not "the duplication is deliberate". It is that **one
side of the duplication describes it as useful while both sides have spent
twenty years building machinery to reduce it**, and the book can say that with
`CAT-555` beside `CAT-556`, `CAT-557`, `CAT-558`, `CAT-566` and `CAT-567`. That
is a better set-piece than either the audit the chapter currently runs or the
designed-redundancy reading the synthesis proposes, and it does not require the
chapter to assert anything a source does not.

## The curation-cost absence

`chapters/09-catalogs.qmd:770` says no person-year or cost-per-locus figure for
curation turned up anywhere in the corpus. That stays literally true. `CAT-559`
is 13 years of wall-clock duration for one group's first pass, with no
headcount, no cost and no per-locus rate on the line, so it cannot be converted
into either of the quantities the chapter denies. The absence should narrow to
name what the corpus does hold rather than be dropped, and the figure sits two
sentences from the chapter's existing point that hand-annotating further genomes
is now called neither practical nor necessary — which it explains.

## Gates

| gate | result |
|---|---|
| `verify_claims.py` on the block | 37 claims, 0 problems |
| `check_claim_echo.py` on the block | 0 reusing a quote at 8 words |
| `check_claim_digits.py` on the block | 3 questions, one cause |
| `merge_blocks.py --dry-run` | 37 added, 0 replaced, 457 total, 0 problems |
| merged onto a scratch copy, all three re-run | same results at 457 claims |

The three digits questions — `CAT-560`, `CAT-575` and `CAT-576` — have one
cause. Every large figure in that paper is printed with a space instead of a
comma (`21 871`, `19 950`, `20 444`), which the gate's number normalisation does
not cover, so the comma spelling reads as absent from a line that carries it.
Byte-checked with `xxd`: a plain ASCII space, not a thin or non-breaking one.
All three records say so in their notes.

The first draft had seven claims reusing their own quote at 8 words, including
the two sentences this pass exists to establish. All seven were restated.

## Self-checks run before handing back

- **Six-word shingle of every field** against the 56 corpus lines dumped for
  this pass, against `coverage/R2.md`, against `coverage/SYNTHESIS.md`, against
  each record's own stored quote, and against the reviewer messages this pass
  received. First run: 105 matches against source lines, 33 against `R2.md`,
  15 against `SYNTHESIS.md`, 11 against own quotes, 2 against the review
  message. Every one was reworked, and the three records added later were
  shingled and reworked the same way. Residue, deliberately left: `CAT-560` "by at least one of the
  three", a run of function words; `CAT-568` note naming the immunoglobulin and
  T-cell receptor gene fragment category; `CAT-568` "19,268 agreed by all
  three" and `CAT-570` "2,001 potential non-coding genes", each a figure beside
  a controlled term. Nothing of the reviewer's framing survives, and no field
  now shares six words with its own quote.
- **Document-and-line diff**: every one of the 28 `(doc, line)` pairs the
  records cite was opened and dumped whole. Nothing is cited that was not read.
  28 further lines were read and not cited.
- **Word-diff of every rewritten field** against the pre-rewrite text. This
  caught one meaning change and four weakenings that all four gates passed:
  `CAT-567` had turned "not also coding in both RefSeq and UniProtKB" into
  "coding in neither", which is a different and stronger statement; `CAT-562`
  had lost its denominator; `CAT-554` had lost RNA from four assay names;
  `CAT-548` had lost the authors' hedge; `CAT-564` had lost "protein-" from
  protein-coding loci. All five fixed, then re-diffed.
- **Truncation, disclosed.** Every line a stated fact rests on was dumped whole
  to its own file, and all 73 are in the shingle corpus. But two reads during
  exploration were truncated, against the brief. The `isoform|splic` grep of
  `PMC12047660` went through `head -8` and returned exactly eight lines, which
  is the signature of a cut; rerun unbounded it returns eleven, and the three
  hidden lines (L110, L115, L196) are methods detail and a reference, so no
  conclusion moved. And `PMC10055485`'s byline went through `cut -c1-400`; it
  was re-read whole, and that paper carries no record here in any case. Both
  reads were redone before this report was finalised.
- **The shingle corpus was widened** after a first pass covered only lines read
  with `cat`. Lines read only through `grep` — `PMC3965069` L62 behind lead 4,
  `PMC9007741` L15 and L16, `PMC12462614` L71 and L130, and the eleven Freedman
  grep hits — are now in it, 73 lines in all.
- **The label diff was widened** from `evidence.lines` to every
  document-and-line label named anywhere in a claim, a note, a lead or this
  report. Nothing is named that was not opened.

## Method notes

- `paperclip grep -nE` fails with an unterminated-subpattern error on a pattern
  containing a parenthesis, which looks like a bad regex rather than what it is.
- `paperclip grep` on one document returns whole lines and was the fastest way
  to settle the 99.5 per cent question: L111 states the restricted-comparison
  figures that L54 leaves conditional.
- A corpus-wide grep for the award number `U41 HG007234` returned 23 further
  papers. Lead 4 records the three worth reading.

## Final run

After the word-diff fixes a whitespace sweep found 30 places where flattening a
rewritten string had left a double space inside a field; all were collapsed and
every field re-checked. The same sweep scanned every field for a full stop or a
lower-case letter followed by a capital with no space: the only hits are proper
nouns the sources spell that way — `StringTie`, `BioGenome`, `UniProtKB`,
`RefSeq`, `lncRNA`.

Gates re-run on the final block: `verify_claims.py` 37 of 37, 0 problems;
`check_claim_echo.py` 0 at 8 words; `check_claim_digits.py` the three
space-spelling questions described above; `merge_blocks.py --dry-run` 37 added,
0 replaced, 457 claims total, 0 problems. Merged onto a scratch copy of the
current `09-catalogs.yml` and re-run there: 0 echo findings, the same three
digits questions, and `verify_claims.py` clean over the whole merged file.

Two further digits questions appeared when the three new records were added and
both were fixed rather than explained: `CAT-572` carried `549` because its claim
named another record by id, which now lives in the note, and `CAT-573` carried a
publication year that is not on its cited lines and which SCHEMA forbids inside
a claim anyway.

A sibling pass is writing `BUILD.yml` into this same directory. Checked, not
assumed: no id and no `(doc_id, lines)` anchor is shared with this block. Two
bibkeys **are** shared — `morales2022mane` and `mudge2024gencode` — which is
correct, since one work takes one bibkey; that block cites `PMC9007741` at L45
and L46 and `PMC11701607` at L124, none of which this block anchors. Ids were
re-checked against every `research/**/*.yml` immediately before and after
writing. `references.bib` was rebuilt by `merge_blocks.py` as a side effect and
is byte-identical to the committed copy, because this block is not yet in
`research/*.yml`.

## Searched for and not found, so it need not be searched again

- **A purpose statement for the duplication from the RefSeq or NCBI side, or
  from a funder.** Not found. Within-document grep of `PMC9007741` on
  `comparison|parallel|independent|two annotation|duplicat` returns the MANE
  pipelines' mutual independence (L15) and the 14 per cent / 73 per cent
  pipeline-agreement figures (L16), and no statement of why two reference
  annotations exist. `CAT-555` is therefore one side's account, and the report
  says so.
- **Any fungal, protist or non-vascular-plant species in the Freedman
  benchmark.** Not present. A within-document grep with the case spelled out
  (`fungal|fungi|Fungi|Fungal|yeast|Saccharomyces|cerevisiae`) returns exactly
  two lines: a reference title, and L10, where *Saccharomyces cerevisiae* is
  named as one of the small genomes annotation methods were historically
  optimised on. Lead 3 records this.
- **A person-year or cost-per-locus curation figure.** Still not found. The
  13 years of `CAT-559` is the nearest thing in the corpus and is a different
  quantity.
- **Whether NHGRI award `U41 HG007234` is the GENCODE award.** Not settled. A
  corpus grep returns 23 further papers carrying it; lead 4 names the three
  worth reading. `CAT-573` settled the institutional question by a better route,
  so this is now a loose end rather than a gap.
- **The per-catalogue counts behind the 99.5 per cent.** Only in that paper's
  Figure 1 panels and a supplementary table, neither of which may anchor a
  claim. Lead 6.
- **The Earth BioGenome Project's own documents.** Not opened. `CAT-551` takes
  the programme's goal from a third party's review. Lead 5.

## Two things the orchestrator has to do

1. **The committed `TREE.yml` is stale.** Something committed this directory
   mid-pass, at the pre-correction version. The working-tree file is the one to
   merge; it holds 35 claims and the corrections above.
2. **`CAT-106` and `CAT-426` need a shared-anchor declaration.** `CAT-558`
   quotes a third, disjoint span of `PMC9007741` L42. SCHEMA requires the
   declaration on both sides of such a pair and this pass may not edit
   `research/09-catalogs.yml`, so those two records still need the sentence
   naming `CAT-558`.
