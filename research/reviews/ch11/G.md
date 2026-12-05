# Block G review: PRO-347 to PRO-386, records against sources

Reviewer: block G. 40 records, 19 cited documents, plus three journal versions, one
companion paper and four records outside my block opened for checking. Read-only on the
repository; nothing in `research/11-transcript-to-protein.yml` was changed.

## Two corrections to my brief

**Tiers.** The dispatch told me no record in this file declares a tier. That is true only of
a top-level key. **33 of my 40 already carry a `tier:` sentence inside `note:`.** My first
field check showed this before the coordinator's correction arrived, so I verified those
33 against what each source did and **wrote over none, rewrote none and refused none.**
The coordinator's later list of the seven untiered records — PRO-369, PRO-370, PRO-371,
PRO-374, PRO-375, PRO-381, PRO-385 — matches mine exactly, derived independently. Of the
33 existing tiers one is wrong (PRO-363) and two describe a weaker design than their claim
implies (PRO-365, PRO-367).

**Where the defects are.** The dispatch was right about the arithmetic. Every figure in
every claim sits on its cited line with the right denominator, unit and cohort. **No claim
figure in this block is wrong.** One claim attaches two correct figures to the wrong
comparison arm, and one `note:` carries a proportion this project computed and no paper
states. Everything else is the sentence about the evidence.

## Verdict table

| id | verdict |
|---|---|
| PRO-347 | ok |
| PRO-348 | ok |
| PRO-349 | qualifier lost |
| PRO-350 | scope too wide |
| PRO-351 | ok |
| PRO-352 | scope too wide |
| PRO-353 | qualifier lost |
| PRO-354 | qualifier lost |
| PRO-355 | scope too wide |
| PRO-356 | ok |
| PRO-357 | qualifier lost |
| PRO-358 | scope too wide |
| PRO-359 | qualifier lost |
| PRO-360 | scope too wide |
| PRO-361 | scope too wide |
| PRO-362 | ok |
| PRO-363 | tier wrong |
| PRO-364 | ok |
| PRO-365 | number wrong |
| PRO-366 | qualifier lost |
| PRO-367 | number wrong |
| PRO-368 | ok |
| PRO-369 | ok |
| PRO-370 | ok |
| PRO-371 | ok |
| PRO-372 | ok |
| PRO-373 | ok |
| PRO-374 | ok |
| PRO-375 | ok |
| PRO-376 | ok |
| PRO-377 | ok |
| PRO-378 | ok |
| PRO-379 | ok |
| PRO-380 | ok |
| PRO-381 | ok |
| PRO-382 | ok |
| PRO-383 | qualifier lost |
| PRO-384 | qualifier lost |
| PRO-385 | ok |
| PRO-386 | ok |

Counts: **ok 23, qualifier lost 8, scope too wide 6, number wrong 2, tier wrong 1,
direction reversed 0, source metadata wrong 0, cannot check 0.**

Six records carry a defect that the verdict column cannot express because the claim does
follow from its cited lines: PRO-368 and PRO-382 depend on a figure legend, PRO-368's note
forbids a true statement, PRO-385 duplicates PRO-158, and PRO-352 and PRO-385 overlap in
authorship with each other and in quoted span with records outside my block. Those are in
the sections below and three of them matter more than anything in the table.

---

## The five defects that would most change what the chapter says

### 1. PRO-355's two percentages come from one tissue, not from 29

This is the defect most likely to put a wrong sentence in the chapter, because a
cross-cutting note in `notes-ch11.md` is already built on the wrong reading of it.

```
PRO-355  scope too wide
  claim says: "Across 29 paired healthy human tissues represented by 17,615
    transcripts and 13,664 proteins, only about 2 per cent of all exome variants
    and about 7 per cent of all mRNA variants could be detected with confidence
    at the protein level"
  source says: the preprint abstract puts those percentages in the same sentence
    as the 29 tissues and gives them no tissue scope, so the record reproduces the
    abstract faithfully. The published version, which this corpus holds in full
    text, states the scope: the exome, RNA-seq and ultra-deep proteomics data used
    for the variant analysis were generated for tonsil tissue alone. The 29-tissue
    atlas is a different measurement in the same paper.
  lines read: 39616461 L1 (the preprint abstract, as cited);
    PMC6379049 L12, L40, L41, L42, L43 (the published Molecular Systems Biology
    version)
```

PMC6379049 L40 opens: "To assess the ability of proteomics to detect genetic variants
such as single amino acid variants (SAAV), we generated whole exome sequencing (WES),
RNA-Seq and ultra-deep proteomics data for tonsil tissue." The same line gives 9,848
high-quality non-synonymous point mutations over 5,527 genes, of which 3,524 were covered
well enough in the RNA-seq to genotype. L42 gives the rates with their numerators: 2.4 per
cent of variants detected at the exome level and 6.7 per cent at the mRNA level. L43
reports the proteomic coverage as a fraction of expressed tonsil genes. The published
abstract at L12 restates the whole thing as 238 of 9,848 amino acid variants.

`notes-ch11.md` reconciles PRO-355 against PRO-034 like this: "one is all called variants
across many tissues, the other is variants expected from RNA in deeply covered genes of
six cell lines." **The "across many tissues" half of that reconciliation is wrong.** The
real contrast is one tissue's exome-wide variant call against deeply covered genes in six
cell lines. The note's instruction to state both denominators stands; the denominator it
supplies for PRO-355 is not the paper's.

Three further discrepancies between the cited preprint and the held published version:

- the gene representation is **18,072 transcripts and 13,640 proteins** in the published
  abstract against 17,615 and 13,664 in the preprint, so both of PRO-355's counts are
  preprint-only figures;
- the published abstract says "few proteins show tissue-specific expression" where the
  preprint says "truly tissue-specific", and PRO-356's claim carries "truly";
- the published abstract adds a finding absent from the preprint, that hundreds of
  proteins, particularly in testis, were undetectable even for highly expressed mRNAs.

### 2. PRO-367 attaches two correct figures to a comparison the source contradicts

```
PRO-367  number wrong
  claim says: "the 80 of them whose alternative frame raised proline content were
    significantly less stable than the 36 whose alternative frame lowered it"
  source says: the comparator is all the expressed genes, not the 36. L66, in
    Methods, states it directly: the group sizes are 3573, 192, 36, 76 and 80, and
    "Only the genes with skipped penultimate exons, extended AA, and increased
    proline content showed significantly shorter half-life compared to all the
    expressed genes." The Results line L33 says the P-rich group "demonstrated
    significantly lower stability" and names no comparator; the figure legend at
    L31 marks significance with an asterisk and names no comparator either. Every
    number in the claim is right; the arm they are compared across is not.
  lines read: PMC7392665 L31, L33, L66
```

The first half of the claim — that the 192 were not generally less stable than the 3,573 —
is exact and holds against the same comparator. So the record's two halves use two
different reference groups while reading as though they used one.

### 3. PRO-385 duplicates PRO-158, with a byte-identical quote on the same line

```
PRO-385 and PRO-158 are the same finding, twice
  both: doc 119260823, lines L1, text_access abstract_only,
        bibkey encode2007proteincomplement
  PRO-158 quote occupies bytes 798-924 of L1
  PRO-385 quote occupies bytes 798-924 of L1
  Identical span, 126 bytes, 100 per cent overlap. Neither note names the other.
```

SCHEMA permits two records on one line only when "the records quote non-overlapping spans
and state different findings". Here the spans are the same span, and the two claims state
the same two findings in different words, differing only in `confidence` (PRO-158 medium,
PRO-385 high). The bibkey is shared, so no bibliography gate sees it. Two blocks have
already been handed this source as two things: agent A's section of `notes-ch11.md` lists
"the 2007 sceptical conclusion (PRO-158)" among five standards of divergence, while agent
E's discusses PRO-385 as a separate dissenting voice. A chapter drawing on both sections
will cite one abstract twice as corroboration.

**The word "independent" in PRO-385's claim is not the defect.** Its note scopes it — "the
dissenting independent voice on the same material the chapter's partition is computed
over" — and the partition paper's byline at PMC12047184 L3 shares no author with PRO-385's.
PRO-358, PRO-360 and PRO-376 use the word in the same scoped sense. I had this as a defect
in my first draft and reversed it; see the reversals section.

**What is a defect is the pairing with PRO-352.** PRO-385's note calls itself "the opposite
pole from PRO-352". The two papers share Michael L. Tress and Alfonso Valencia — Tress is
first author of the 2007 paper and last author of the 2015 one — by the two records' own
Crossref-resolved author lists. `notes-ch11.md`, agent E, left exactly this open: "**PRO-352**
and **PRO-385** **may share a laboratory** ... **Do not present them as two independent
readings until it is checked.**" It is now checked and they do. Agent E's reason for the
uncertainty, that both records had no author list, no longer holds, because
`resolve_metadata.py` has since filled both bylines.

Two things I must separate here. The author overlap is a fact in the record file, but no
held line carries either byline — both documents are abstract-only and a SQL query by DOI
finds no fuller version — so there is nothing in this corpus to anchor it to. And my own
reading, which is that the two papers argue the same side of the field's dispute rather
than opposite poles, is this project's judgement and not any paper's: 2007 says there is
little evidence the alternative products are functional proteins, 2015 says one dominant
form accounts for most genes wherever detection succeeds, and I read those as mutually
reinforcing. The chapter either owns that in its own voice or does not say it.

PRO-352's own note does **not** mention PRO-385; it calls PRO-352 the counterweight to the
chapter's closing complaint and names PRO-033 to PRO-038 and PRO-355. My first draft said
otherwise and was wrong.

### 4. PRO-368's note forbids four true figures that sit one line away

The verdict on PRO-368 is `ok` — the claim follows from its cited lines — and this is still
one of the most consequential findings in my block, because the dispatch is right that
nobody goes back to check a prohibition.

```
PRO-368  (verdict ok; note defect)
  note says: "'In many cases' is those authors' wording and no proportion of the
    2,860 loci is given on the lines read, so none should be stated."
  source says: L26, one line above the cited L27 and never opened by the record,
    gives four. Of 7,887 theoretical tryptic peptides mapping to frameshift
    C-termini the authors identified 705 distinct peptides from 482 distinct
    transcripts; 461 of those peptides are proteotypic and unambiguously identify
    380 frameshift isoforms.
  lines read: PMC7392665 L21, L26, L27
```

"In many cases" is not the most the source will support, and the note tells the writer it
is. The same line also carries the authors' own caution that the proteome-wide count is
strongly underestimated because abundant species of similar mass mask the frameshift
peptides.

A second, smaller item on the same record: the two gene names in the claim are
caption-only. A single-pattern within-document grep for `SGSH|DNM1` returns L27 and
nothing else, so the legend of Figure 2 is their sole anchor. The brain lysate, the
proteotypic peptides and the targeted method are all independently stated in the body at
L26, so only the gene names need a `leads` entry or a body anchor.

### 5. PRO-349's priority claim is absent from the published version

The PNAS published version of the PAQu paper **is in this corpus**, as PMC13598158, in
full text. I checked all five of my PAQu records against it. Four hold verbatim. One does
not.

```
PRO-349  qualifier lost
  claim says: "the first report that C4A protein is raised in schizophrenia is an
    estimate inferred from shared peptides and transcript levels"
  source says: the preprint reads "Our results show, for the first time, that both
    C4A transcript and protein isoform levels are significantly increased in
    schizophrenia." The published version reads "Our results show that both C4A
    transcript and protein isoform levels are significantly increased in
    schizophrenia." The priority phrase is absent from the published text; I can
    see that it is absent, not why. The 38 / 36 / 2 peptide counts are unchanged.
  lines read: bio_0f3300f277ba L37 (cited); PMC13598158 L51 (published)
```

The record is anchored on the preprint and flags `preprint: true`, so `verify_claims.py`
passes and nothing downstream can see this. The chapter's sentence would attribute a
priority claim to a paper that no longer makes one.

One softening in the same paper bears on PRO-347: the preprint says of the five-predictor
model "the model is significant, with R2 = 0.061" and names three "important predictors",
while the published L45 says "the model has low predictive value, R2 = 0.061" and names
them only as predictors. PRO-347's figure of 0.053 is identical in both.

---

## The remaining defects

```
PRO-350  scope too wide
  claim says: "The transcript-informed methods that make isoform-level protein
    quantification possible build the answer they are testing into their prior"
  source says: one method's prior, on one line of one paper. The plural
    generalises from a single case, and the same paper bounds the generalisation
    twice: L19 shows the method still returns meaningful inference in simulations
    where transcripts carry no information at all, and L41 says knowledge of the
    transcript matrix "is not strictly necessary". The record's note concedes both
    and the claim does not.
  lines read: bio_0f3300f277ba L19, L41, L42; prior mean confirmed verbatim at
    PMC13598158 L63
```

```
PRO-352  scope too wide
  claim says: "The largest protein-level survey of which isoform dominates"
  source says: nothing in the abstract supports "largest". The abstract says only
    that peptides from eight large-scale experiments and databases were
    interrogated, and places the result "in partial agreement with the conclusions
    from the most recent large-scale RNAseq study".
  lines read: 67740653 L1
```
PRO-352 also shares its line with PRO-218 and its quote contains PRO-218's quote in full;
see the shared-anchor section.

```
PRO-353  qualifier lost
  claim says: "Assigning a principal isoform worked less well in tissue than in a
    cell line ... more than 80 per cent of gene products in HEK293 culture but
    for more than 70 per cent of the proteins detected in human brain tissue"
  source says: both figures are open lower bounds -- ">80%" and ">70%" -- which do
    not by themselves establish an ordering. The authors' own adjectives
    ("homogeneous" against "complex") carry the intended contrast, not the numbers.
    A chapter that turns this into "fell from 80 to 70 per cent" would be asserting
    something the abstract does not contain.
  lines read: 38825505 L1
```
A second qualifier is missing from both claim and note. The abstract states that the
method is "derived from the principle that most genes appear to be expressed as a single
dominant isoform in a given cell type or tissue" — that is, the conclusion recorded at
PRO-352 and PRO-218 is the premise this method builds into its priors. The two results
cannot be set side by side as independent support for one another.

```
PRO-354  qualifier lost
  claim says: "the five-prime regions exerted robust control between cell lines"
  source says: "Select 5' untranslated regions exert robust translational control
    between cell lines" -- the restriction to a selected subset is in the abstract
    and in the record's own stored quote, and is dropped from the claim. The
    3' half of the sentence is unrestricted in the abstract and correctly
    unrestricted in the claim, so the asymmetry is the point of the authors'
    sentence and the claim loses it.
  lines read: 61477312 L1 (cited); PMC4764583 L10 (the eLife version)
```
The eLife version is in the corpus in full text as PMC4764583. Its abstract is identical
to the preprint's except for one hyphen ("cell type-specific" against
"cell-type-specific"), so the note's guess that the two are identical is now confirmed
rather than guessed — and `text_access: abstract_only` with `preprint: true` was avoidable
for this record. A quote re-anchored to the published line would need that hyphen changed.

```
PRO-357  qualifier lost
  claim says: "compared against transcriptome data for the same tissues"
  source says: "Tissue-specific or tissue-enriched proteins were identified and
    compared to transcriptome data." The abstract does not say the transcriptome
    data came from the same tissues, and `text_access` is abstract_only, so
    SCHEMA rule 6 forbids asserting it.
  lines read: 18635717 L1
```

```
PRO-358  scope too wide
  claim says: "the sequence an alternative protein end contributes is mostly
    unstructured"
  source says: "among alternative sequences, over 80% of IDRs map to the 5' and 3'
    grey areas". That is a statement about where the disorder found in alternative
    sequence sits, not about what fraction of the ends is disordered -- the
    denominator is inverted. The claim's own second half states it correctly. The
    next line, L98, cuts directly against the lead clause: almost half of the
    sequences encoded in the 3' grey areas and a third of those in the 5' grey
    areas carry CDD domains or parts of them.
  lines read: PMC4066770 L97, L98
```

```
PRO-359  qualifier lost
  claim says: "put the regulatory content of alternative protein sequence at the
    ends: experimentally determined phosphorylation sites ... were about four-fold
    more numerous in the variable five-prime and three-prime regions, 7,419 sites,
    than in alternative core coding sequence, 1,851 sites"
  source says: the same line ends the sentence with "consistent with the 4-fold
    greater length of the grey areas", so the four-fold count is not an enrichment.
    The density result in the next sentence is a genuine enrichment but only for
    the 3' region. The claim merges a length-explained count with a real density
    difference under one heading; the disclaimer is in the note, where it cannot be
    cited.
  lines read: PMC4066770 L89
```

```
PRO-360  scope too wide
  claim says: "taking the last 20 residues of every isoform across 21,784 human
    genes"
  source says: the body sentence carrying 62.5 per cent and 22.4 per cent gives no
    denominator at all. A single-pattern within-document grep for `21,784|21784`
    returns L25 and nothing else, so the figure of 21,784 genes has the legend of
    Figure 3 as its sole anchor and the claim supplies a denominator the body never
    gives. The "last 20 residues" unit, by contrast, is in the body, in Methods at
    L69.
  lines read: PMC12976096 L24, L25, L69
```
PRO-360's note also states that "those authors do not say which release they used on the
lines I read". They do say, on a line the record did not read: L69 names
`Homo_sapiens.GRCh38.pep.all.fa`, December 2022. That is a second note that forbids a true
statement.

```
PRO-361  scope too wide
  claim says: "Most carboxy-terminal isoform differences are short"
  source says: two gene counts with no denominator -- "more than 3000 genes encode
    isoforms with variations of fewer than 20 amino acids, and more than 1000 genes
    produce isoforms differing by fewer than five residues". The source gives no
    count of genes having C-terminus-only-differing isoform pairs at all, so there
    is nothing for "most" to be most of. The note repeats the inference ("the
    typical difference is a tail of a few residues") rather than flagging it.
  lines read: PMC12976096 L24
```

```
PRO-363  tier wrong
  note says: "tier: re-analysis of another group's comparison with the control
    changed"
  source says: it is not a re-analysis. L15 is a Results section, under the heading
    at L14, and reports a new experiment: GFP fused to the C-terminal 20 residues
    of wild-type proteins, measured by GPS assay (Fig. 1A, 1B), plus a
    high-throughput screen of 58-residue termini in HEK293T cells (Fig. 1C). No
    data of Ghosh et al. were re-analysed; a different control was run.
  lines read: PMC12976096 L14, L15, L16
```
The claim itself is accurate and every detail in it, including the four named genes, is on
L15. Two things to carry with it: the comparison is between reporter fusions rather than
between the genes' own proteins, and the account of what Ghosh et al. did is Chu et al.'s
account, which the note does say.

```
PRO-365  number wrong
  note says: "two thirds of this class of frameshifting event was outside the
    annotation when it was looked for"
  source says: no matched-unit quotient on the line gives two thirds for the
    unannotated share. I tested four:
      2,152 / 3,233 = 66.6% -- two thirds, but this is the SKIPPED share
      1,844 / 2,152 = 85.7% -- the unannotated share of the skipped ones
      1,844 / 3,233 = 57.0% -- unannotated over identified exons, matched units
      1,844 / 2,860 = 64.5% -- reads as two thirds but divides events by gene loci
    So "two thirds ... outside the annotation" is reachable only by borrowing the
    denominator that belongs to the skipped fraction, or by a unit mismatch.
    Matched units give "more than half".
  lines read: PMC7392665 L24
```
Separately, the claim's "skipped to a detectable degree" renders a threshold — percent
spliced in below 90, meaning the exon is not fully included somewhere — that lives only in
the note. A writer seeing the claim alone would write "two-thirds of these exons are
skipped".

```
PRO-366  qualifier lost
  claim says: "in all cases tested the extension caused proteasome-dependent
    destabilisation and strongly reduced basal expression"
  source says: the quoted sentence is exact, and the same line closes by
    disclaiming the generality: "On the other hand, not all extended C-termini will
    reduce protein stability, and therefore, regulated skipping of frameshift-
    inducing penultimate exons will have additional functions". L33 also attributes
    part of the reduced basal expression to suboptimal codon use rather than to
    stability, since codon optimisation raised expression without altering
    stability.
  lines read: PMC7392665 L30, L33
```
This matters beyond the record. PRO-366's note, and the "three records that must travel
together" item in `notes-ch11.md`, build an inter-laboratory contradiction between PRO-366
and PRO-362 out of PRO-366 being a single-direction result. **The authors of PRO-366 do not
claim a single direction**; they say so on the cited line. The chapter's disagreement is
smaller than the records make it look, and both laboratories' positions are closer
together than the pairing implies.

```
PRO-383  qualifier lost
  claim says: "of 1,901 unannotated coding-region intron-retention events in
    Arabidopsis"
  source says: the unannotated set is defined on the preceding line, L81, by a
    threshold and a genotype pair the claim does not mention -- transcripts with an
    intron-retention ratio of at least 15 per cent in wild-type or acinus pinin
    seedlings, from paired-end RNA-seq of seedling tissue. A different retention
    threshold would give a different count, which is the same hazard PRO-364's note
    flags for its own criterion.
  lines read: PMC13136898 L81, L82
```
My first draft called this record's note wrong as well, for "the annotation is enriched
more than two-fold for events that leave a protein intact", and that was too strong. Three
quotients are available and two of them clear two-fold: 59.8 against 8.4 per cent
(annotated against unannotated intact) is 7.1-fold, 59.8 against 28.9 per cent (annotated
against the pooled 3,166 events, of which 915 are intact) is 2.07-fold, and 91.6 against
40.2 (the truncation ratio, which runs the other way) is 2.28-fold. The note is ambiguous
about its comparator rather than wrong, and ambiguous is enough to mislead, since the
number a reader reaches for first is the seven-fold one.

```
PRO-384  qualifier lost
  claim says: "Even an aggregated proteome resolved more than one protein isoform
    at very few loci"
  source says: the 950 figure is exact, but its denominator -- 22,479 gene loci
    with identified peptides -- is on the same line and appears in neither claim nor
    note, so "very few" is unquantified. The authors read the same number in the
    opposite direction on that line: "supporting a greater number of multi-isoform
    loci than was previously documented".
  lines read: PMC13136898 L70
```

## Records verified ok, with a qualifier the writer should carry

- **PRO-347.** 0.053 verifies verbatim in both versions. But it is the correlation induced
  by a case-control mean difference of half a standard deviation alone; the authors' model
  on the same line uses five predictors, and age and diagnosis, not genetic variation,
  carry the strongly correlated set. The figure is not a ceiling on an achievable
  correlation.
- **PRO-348.** Every count verifies, in both the preprint and the published version. The
  note's "more than a third of the isoforms" is this project's division of 3,338 by 9,169,
  which is correct, but it is arithmetic in a `note:`.
- **PRO-351.** Exact in both versions, including the direction and the attribution of the
  compensation reading. "Do not test" is an absence claim; a within-document grep for
  CASKIN2 and Q8WXE0 returns the one results line and the reference list, so the absence
  holds for this document.
- **PRO-356.** Exact against the preprint abstract. "Truly" is preprint wording.
- **PRO-362.** Every figure exact, both directions explicit on the lines, and the readthrough
  half correctly separated from the splice half. The ten readthrough genes are described in
  the source as "ten selected genes", from more than 100 known.
- **PRO-364.** Exact, including the criterion and the mouse denominator.
- **PRO-368.** See the headline section: the claim follows from its lines, the note does not.
- **PRO-369, PRO-370.** All six percentages and both denominators exact. The 67-to-62 drop
  between the abstract's two sentences is real and unexplained, as the note says.
- **PRO-371.** All five figures exact. The note's "the one the other two cite" is half
  checkable: Buljan et al. cite Romero et al. four times in the body plus the reference
  list, but Kovacs et al. is held as an abstract only, so whether it cites Romero cannot be
  established from this corpus.
- **PRO-372, PRO-373.** Exact, with numerators, denominators and the within-gene control all
  on the cited lines, and the non-circularity argument correctly attributed.
- **PRO-374.** Exact. One restatement to watch: the abstract's word is "functional in at
  least 5% of human genes", which the claim renders as "used alternatively". The reading is
  the safer of the two, but it is a reading.
- **PRO-375.** Exact, including the reference build and the two models. `journal` is still
  the literal `RESOLVE_FROM_DOI`; Crossref carries no container title for an SSRN
  identifier, so this is correct process rather than a defect, but the bibliography will
  carry the placeholder unless someone supplies a container by hand.
- **PRO-376.** Exact. The line adds a methodological qualifier that neither claim nor note
  carries: the 20 per cent comes from "a conservative approach that has comparable power to
  detect each of the major types of alternative splicing events".
- **PRO-377, PRO-379.** Exact, with the 5 per cent floor, the both-isoforms requirement and
  the absolute-not-relative definition all on the lines, and the authors' own worked example
  of 10 to 35 per cent matching the note.
- **PRO-378.** Every figure exact. The claim attributes the human-mouse gap to "how many
  tissues were sampled and ... how replicates were defined"; the paper's three stated
  reasons are the greater number of tissues, the diverse genetic backgrounds of the human
  samples and higher coverage variability in the human data. Replicate type is how the false
  discovery rates were estimated, not a reason for the gap. The note has the three reasons
  right.
- **PRO-380.** Exact, and correctly marked as Bradley and colleagues' own account of a dispute
  whose primaries were not read. "Several groups" renders the source's "several authors",
  for which two references are cited.
- **PRO-381.** Exact, including the clause I expected to be an addition; see reversals.
- **PRO-382.** The claim follows from its two cited lines, but the gene-specific half of it
  depends on a legend. A within-document grep for `EIF2` returns L74 and L78 only. The body
  at L78 states that the alternative 3' splice site inserting a glutamine was detected, and
  the general statements that unique peptides supported translation of distinct spliced
  isoforms are at L73 and L79; that **both** forms of this gene are supported by
  isoform-specific peptides is stated only in the legend of Figure 3 at L74. Since this is
  the record that answers whether a one-residue difference can be seen at the protein level
  at all, the gene-specific statement wants a body anchor or a `leads` entry.
- **PRO-386.** The overlap is real: Gloria M. Sheynkman is last author of both papers and
  Peter J. Castaldi appears on both. Two qualifiers belong with it. First, the third shared
  name rests on "Ben T. Jordan" (PMC8892804 L3) and "Ben Jordan" (PMC12047184 L3) being one
  person; both papers carry "Department of Molecular Physiology and Biological Physics,
  University of Virginia" in their affiliation blocks, but as AGENT-BRIEFS notes, no
  document maps an individual author to an individual affiliation line, so "two further
  co-authors" is this project's reading while "its last author and one further co-author"
  is what the documents prove. Second, the record understates the dependence:
  PMC12047184 L60 says the WTC-11 long-read data were analysed "with a proteogenomics
  Nextflow pipeline we previously developed (Mehlferber et al. 2022; Miller et al. 2022)".
  The comparison and the proteome it was repeated on share a method, not only people.

## More of PRO-386's shape, as the coordinator asked

PRO-386 records a dependence while the record stating the result it bears on,
**PRO-005, carries no note at all** — I opened both the record and its line to check:
PMC12047184 L15, no `note:` field, claim "Applying the same comparison to a proteome
predicted from long-read sequencing of a human cell line showed similar trends". A writer
reading PRO-005 alone sees corroboration from nowhere in particular.

And the fix is cheaper than PRO-386 makes it look, because the attribution is on PRO-005's
own cited line. L15 reads "We analyze the long-read RNA-seq-predicted proteome of a human
cell line and find similar trends as compared to **our** GENCODE analysis, with the
exception of a higher proportion of transcripts predicted to undergo nonsense-mediated
decay." PRO-005's claim renders "our GENCODE analysis" as "the annotation-derived
analysis", which is the one word that turns a self-comparison into an outside one. That
makes this a kind-1 missing fact anchorable at PMC12047184 L15, not a judgement needing
the two bylines at all.

Three more of that shape in or touching my range:

1. **PRO-352 and PRO-218 against PRO-385 and PRO-158.** Two papers sharing Tress and
   Valencia, recorded four times across three blocks, with the overlap declared on none of
   the four records. PRO-385's note asserts the opposite, that it is the opposite pole from
   PRO-352.
2. **PRO-353 against PRO-352 and PRO-218.** The method behind PRO-353's 80 and 70 per cent
   takes the single-dominant-isoform conclusion of PRO-352 as its stated premise, and says
   so in the abstract PRO-353 cites. Neither PRO-352 nor PRO-218 says anything about it, and
   PRO-353's note stops one step short, flagging only that RNA abundance is the prior.
3. **PRO-366 and PRO-362, the inverse shape.** Here a contradiction between laboratories is
   asserted in a note where the source partly disclaims it, so a chapter would report a
   dispute that is narrower than the records say.

## Shared anchors, with byte offsets

Every pair computed per individual line label rather than per `lines:` string, and every
quote located in its dumped line with `find()` so the spans are measured rather than
assumed.

**Spans overlap — not a legitimate pair:**

| line | records | spans | overlap |
|---|---|---|---|
| 119260823 L1 | PRO-158, PRO-385 | 798–924, 798–924 | **126 bytes, identical** |
| 67740653 L1 | PRO-218, PRO-352 | 623–702, 623–774 | **79 bytes, PRO-218 contained in PRO-352** |

Both undeclared on both sides. PRO-218's claim adds the CCDS and APPRIS agreement, which
PRO-352 keeps in its note, so PRO-218 is a superset of PRO-352 rather than a different
finding.

**Spans disjoint, declaration on one side only:**

| line | records | spans | declares |
|---|---|---|---|
| bio_0f3300f277ba L37 | PRO-349, PRO-351 | 683–780, 1581–1698 | PRO-351 only |
| 39616461 L1 | PRO-355, PRO-356 | 816–917, 554–695 | PRO-356 only |
| 103387344 L1 | PRO-369, PRO-370 | 714–848, 1032–1144 | PRO-370 only |
| PMC12976096 L24 | PRO-360, PRO-361, PRO-362 | 177–258, 500–581, 836–962 | PRO-361 only, naming both others |
| PMC7392665 L24 | PRO-364, PRO-365 | 1308–1443, 1458–1584 | PRO-365 only |
| PMC3250501 L17 | PRO-376, PRO-377 | 140–253, 374–523 | PRO-377 only |

All six pass the substance test, including all three pairs of the PMC12976096 trio, and
all six fail the declaration requirement, which SCHEMA states must be met "on **both**
records". PRO-360 and PRO-362 are the two silent sides of the trio; a reviewer meeting
either first cannot tell a legitimate trio from a triple count.

**Undeclared on both, substantively disjoint:**

| line | records | why it is still disjoint |
|---|---|---|
| PMC7392665 L33 | PRO-366, PRO-367 | spans 240–381 and 1705–1827 |
| bio_0f3300f277ba L20 | PRO-345, PRO-348 | PRO-345's quote is not on L20; it sits on L26 |
| PMC3250501 L13 | PRO-376, PRO-377 | neither quote is on L13; both sit on L17 |

On PMC7392665 L33 my first draft credited PRO-367 with declaring the pair. It does not:
its note says "Same document as PRO-364 to PRO-366", which names the document, not the
line. That is the same false positive I disclosed for PRO-348, and I had made it twice.
Corrected by reading each note rather than matching record ids inside it.

On PMC3250501, L13 appears in both records' comma lists to support the 16 tissues and the
sequencing depth, and carries no quote for either record. On bio_0f3300f277ba, L20 appears
in PRO-345's comma list while its quote sits on L26.

## Preprints

**27 per cent of this chapter is preprints, and three of the journal versions are in this
corpus in full text.** All three were missed.

| record | read as | cited as | journal version held |
|---|---|---|---|
| PRO-347 to PRO-351 | bio_0f3300f277ba (bioRxiv, DOI 10.64898/2026.04.20.719668) | PNAS, DOI 10.1073/pnas.2614319123 | **PMC13598158, full text, 174 blocks** |
| PRO-354 | 61477312 (bioRxiv abstract, DOI 10.1101/035188) | eLife 2016, DOI 10.7554/eLife.10921 | **PMC4764583, full text, 237 blocks** |
| PRO-355, PRO-356 | 39616461 (bioRxiv abstract, DOI 10.1101/357137) | bioRxiv 2018 | **PMC6379049, full text, 158 blocks** |

Every `preprint: true` flag in my block is correct, and every one that is absent should be
absent. No record carries a journal DOI silently: PRO-345's note states that the recorded
DOI is the journal version's, PRO-354's names the preprint DOI explicitly, and PRO-375
declares its SSRN identifier. **But PRO-347 to PRO-351 declare it only by pointer** — each
says "preprint: true, as PRO-345" and none states in its own text that the recorded DOI is
PNAS while the lines read are bioRxiv. A writer reading one of those five on its own
cannot see it.

Consequences, in order of how much they matter:

1. **PRO-349's "first report" does not appear in the published text** (above). The three
   other PAQu figures I could check are verbatim identical in the published version — the
   9,169 / 79,040 / 3,338 / 1,440 / 1,396 / 44 / 7,271 chain at L35, the CASKIN2 direction
   at L51 and the prior mean of 1 at L63 — and 0.053 at L45 is unchanged. The published
   L35 adds that preprocessing included adjustment for covariates such as postmortem
   interval.
2. **PRO-355's two gene counts are preprint-only figures**, and the variant percentages gain
   both a tissue scope and explicit numerators in the published version (above).
3. `research/ALLOCATION.md` lists fifteen sources "read in one version and cited as
   another" and **none of these is on it**: `testa2026paqu` and `floor2016tripseq` both
   belong there. The regeneration script in that file would catch `testa2026paqu`, since
   `bio_0f3300f277ba` carries a `10.1073/` DOI, but not `floor2016tripseq`, whose doc_id is
   numeric rather than `bio_`-prefixed. The script's `doc_id.startswith('bio_')` test
   cannot see a preprint held as a numeric abstract-only record, which is how both of this
   block's abstract-only preprints are held.

## Abstract-only, and whether it had to be

Thirteen of my 40 records are `abstract_only` and the flag is correct on all thirteen. I
tested three routes for a fuller version of each:

1. `cat` on the `pmcid` from `meta.json` for the seven that carry one — PMC4768900,
   PMC1838448, PMC2851785, PMC1482503, PMC2860165, PMC7575058, PMC6392456. Each returned a
   timing line and no `L<n>:` label.
2. The documents table on all seven PMIDs: zero rows.
3. **The documents table on all nine distinct DOIs: zero rows.** This is the route that
   found all three journal versions above, so it is the strongest of the three negatives.

Scoped properly: not found by `cat` on the recorded pmcid, by PMID, or by DOI. PRO-354 is
the exception and the one that was avoidable, because the published eLife text is held
under an identifier `meta.json` does not point at. The practical consequence for the two
records this matters most for: no held line carries the byline of either PRO-352's or
PRO-385's paper, so the Tress and Valencia overlap can be stated only from the
Crossref-resolved metadata in the record file and cannot be anchored to a corpus line.

None of the thirteen asserts a detail its abstract does not contain, with the one exception
listed at PRO-357.

## Tiers

**33 of 40 already carry one, I wrote over none, and the coordinator's list of the other
seven matches mine.** Of the 33, one is wrong (PRO-363, above) and two are accurate about
the panel while describing a weaker design than their claim implies:

- **PRO-365**'s "RNA-seq detection of annotated and unannotated splicing events across 22
  mouse tissues" is right about the panel, but the detection criterion is a threshold,
  percent spliced in below 90, meaning the exon is not fully included somewhere. The
  threshold is in the note and not in the claim.
- **PRO-367**'s "published protein half-lives reanalysed against a splicing-derived gene
  list" is right, and the limitation that makes it weaker than it reads is in the note
  rather than the claim: the half-life data cannot separate the frameshifted isoform from
  the canonical one. The authors state this themselves on L33.

The other 30 match what their sources did.

**Seven records have no tier.** All seven are abstract-only, which is why I have written the
access into each rather than inventing a method. These are proposals for a corrections
pass, not edits, in my own words and with no figures in them:

- **PRO-369** — `tier: read from the abstract only; intrinsic disorder predicted by two
  algorithms over a gene set selected for carrying a long dual-coding region.`
- **PRO-370** — `tier: read from the abstract only; a count of how many of those selected
  dual-coding cases pass a predicted-disorder cutoff, with the functional reading the
  authors' own.`
- **PRO-371** — `tier: read from the abstract only; disorder compared between spliced and
  constitutive protein segments, experimentally in a set selected for having characterised
  structure and by prediction in a larger one.`
- **PRO-374** — `tier: read from the abstract only; a genome-wide census of one splice-site
  motif, with the share used alternatively stated but not shown in the text held.`
- **PRO-375** — `tier: read from the abstract only; a web resource's own account of the
  catalogue it ships, built against one named reference assembly.`
- **PRO-381** — `tier: read from the abstract only; a sequencing survey of trans-spliced
  messages in one invertebrate, from which the tandem-acceptor conclusion is drawn by
  analogy with cis-splicing rather than measured.`
- **PRO-385** — `tier: read from the abstract only; a structural and evidential assessment of
  the alternative products annotated in one project's pilot regions, stated without counts
  in the text this corpus holds.`

## Notes the prose will need, sorted by SCHEMA's three kinds

**Kind 1, a missing fact, anchorable, promotable to a claim:**

1. PRO-355 — the variant detection rates were measured on tonsil tissue. PMC6379049 L40.
2. PRO-360 — the annotation is the Ensembl GRCh38 protein set of December 2022, and the
   unit is the last twenty residues. PMC12976096 L69.
3. PRO-366 — the authors state that not all extended C-termini reduce protein stability,
   and that part of the reduced basal expression is codon use rather than stability.
   PMC7392665 L33.
4. PRO-367 — what the half-life figures measure is every protein the gene makes together,
   because that assay cannot tell the frameshifted form from the canonical one.
   PMC7392665 L33. Already in the note; it belongs in a claim. The comparator for the
   proline-rich group is all the expressed genes. PMC7392665 L66.
5. PRO-368 — the paper identifies 705 distinct peptides from 482 transcripts, 461 of them
   proteotypic, unambiguously identifying 380 frameshift isoforms. PMC7392665 L26.
6. PRO-383 — the unannotated set is defined by at least 15 per cent intron retention in
   wild-type or acinus pinin seedlings. PMC13136898 L81.
7. PRO-384 — the denominator is the gene loci at which peptides were identified.
   PMC13136898 L70.
8. PRO-005 — the comparison the chapter reports as corroboration is described by those
   authors as a comparison against their own earlier analysis. PMC12047184 L15. And the
   WTC-11 analysis used a pipeline the same group had previously published, PMC12047184
   L60, which is the stronger form of the same point and the one PRO-386 understates.
9. PRO-347 — the five predictors, and that age and diagnosis rather than genetic variation
   carry the strongly correlated set. bio_0f3300f277ba L28.
10. PRO-353 — the method's stated premise is that most genes express a single dominant
    isoform per cell type or tissue. 38825505 L1.

**Kind 2, a rule for the prose, which can never become a claim:**

1. The chapter must not cite PRO-158 and PRO-385 as two findings, and must not set PRO-352
   and PRO-385 against each other as two readings.
2. The chapter must not put PRO-374's or PRO-375's share of genes or splice sites beside
   PRO-376's share of frame-preserving events, or beside the chapter's own share of internal
   sequence changes, without each denominator inside the sentence. Three records already say
   this, and the fix is to name the denominators in the claims rather than repeat the
   prohibition.
3. The chapter must not read the complement of PRO-383's truncation figures as an intact
   fraction without stating which two sets are being compared.
4. PRO-358's and PRO-359's result is about where the disorder and the phosphorylation sites
   found in alternative sequence sit, not about what fraction of an alternative end is
   disordered or regulated. The remedy is the denominator inside the claim sentence.

**Kind 3, this project's own judgement, which the book must own in its own voice or not
say:**

1. That PRO-352 and PRO-385 argue the same side of the field's dispute rather than opposite
   poles. The author overlap behind it is a fact, but no held line carries either byline, so
   it cannot be anchored and cannot become a claim.
2. PRO-349's second clause, that the C4A result is a model estimate rather than a
   measurement. It is a sound inference from 36 shared and 2 C4B-only peptides out of 38,
   but the authors describe the result the other way round and the inference currently sits
   inside a cited claim. The record's note says so; the chapter must own it.
3. PRO-384's "very few" and PRO-352's "largest". The authors of PRO-384 read their own
   number in the opposite direction.
4. PRO-386's identification of Ben Jordan with Ben T. Jordan.
5. PRO-350's "build the answer they are testing into their prior" as a characterisation of
   transcript-informed methods generally.

## What I concluded and then reversed

Nine. Four changed a verdict and one changed my headline.

1. **PRO-367, twice.** I first reported its 3,573, 80 and 36 as caption-only, because a
   multi-pattern grep put them at L31 and L25 and I had read that grep's output through a
   300-character display truncation. A single-pattern grep for `3573|3,573` returned L31 and
   **L66**, and L66 is Methods: it states all five group sizes in body text. The caption
   finding is withdrawn. Reading L66 whole then produced a better finding than the one I
   withdrew, because the same sentence names the comparator the claim gets wrong. Verdict
   moved from `scope too wide` to `number wrong` by a different route than I started on.
2. **PRO-385's "independent".** I reported the word as false on the strength of the Tress
   and Valencia overlap with PRO-352. Re-reading PRO-385's own note shows it scopes the word
   to the chapter's partition paper, whose byline at PMC12047184 L3 shares no author with
   it, and PRO-358, PRO-360 and PRO-376 use the word the same way. The claim word stands and
   the verdict moved from `scope too wide` to `ok`. What survives is the duplication of
   PRO-158 and the "opposite pole" framing in the note.
3. **A false statement of my own about PRO-352's note.** My first draft said that note calls
   PRO-385 its counterweight. It does not mention PRO-385 at all; it calls PRO-352 the
   counterweight to the chapter's closing complaint. Corrected.
4. **PRO-383's note.** I called "more than two-fold for events that leave a protein intact"
   wrong arithmetic. Testing a third comparator — the annotated set against the pooled
   3,166 events — gives 2.07-fold, so the note is ambiguous about its comparator rather than
   wrong. Verdict moved from `number wrong` to `qualifier lost`, and I have listed all three
   quotients so a corrections pass can decide rather than take my word.
5. **PRO-365's note.** I nearly let the same error stand in the other direction. I tested
   four quotients before keeping `number wrong`, and the reading that comes closest, 1,844
   over 2,860, reaches two thirds only by dividing events by gene loci.
6. **PRO-382 and PRO-368.** Both began as `scope too wide` on caption grounds. Single-pattern
   greps confirmed the caption dependence in both (`EIF2` at L74 and L78 only; `SGSH|DNM1` at
   L27 only), but reading the surrounding body showed the claims do follow from their cited
   lines, so both became `ok` with the caption dependence reported as a compliance item.
   PRO-368's real defect turned out to be its note, which forbids four figures sitting on
   L26.
7. **PRO-360.** I expected both the gene count and the "last 20 residues" unit to be
   caption-only. Methods at L69 defines the unit; only the 21,784 denominator is
   caption-only, confirmed by a single-pattern grep. Reading L69 turned up a second finding,
   that the note is wrong to say the release is not stated.
8. **PRO-381.** I flagged the claim's "or by selection at the protein level" as an addition
   beyond the stored 25-word quote, which stops at "nonsense-mediated decay". The abstract
   continues ", or selection at the protein level". The quote was truncated by the word
   limit, not the claim by invention. Reversed from a defect to `ok`.
9. **PRO-366.** Every figure and phrase in it verifies exactly and I had it as `ok`.
   Re-reading the whole of L33 rather than the quoted sentence turned up the authors' own
   disclaimer in the line's closing words, which undercuts the inter-laboratory
   contradiction the note and `notes-ch11.md` build on it.

And two method reversals, both mine to own:

10. **Shared anchors.** My first pass credited PRO-348 and PRO-367 with declaring their
    pairs, because each note contains another record's id — "preprint: true, as PRO-345" in
    one case and "Same document as PRO-364 to PRO-366" in the other. Neither is a line
    declaration. I re-derived all eleven keys by reading the notes rather than matching ids
    in them, and then computed byte offsets instead of asserting disjointness.
11. **Absence.** I treated the empty `paperclip cat` output on PMC4768900 and six sibling
    identifiers as proof those full texts are not held, then recalled that a missing document
    and a failed read look identical, and re-tested by PMID and by DOI before stating it.

## Method, including where I slipped

Every cited line, and a neighbour each side where the document allowed it, was dumped once
to its own file in a block-G subdirectory of the session scratchpad and read from there; 51
such files. **I did truncate output twice and must disclose it.** Early on I read
multi-pattern grep results through `cut -c1-300` and two `cat` dumps through `cut -c1-900`
and `cut -c1-1400` to keep paragraph-length lines out of my context. One of those
truncations produced a wrong finding, the PRO-367 caption claim at reversal 1 above; the
others happened to fall past the end of the relevant text. On the advisor's prompting I
re-read every line a stated fact rests on whole from the dumps, including PMC6379049 L40 to
L43, which carry my headline finding, and re-ran each "only at line N" claim as a
single-pattern within-document grep rather than a multi-pattern one. No conclusion in this
report now rests on a truncated read. Where I pipe grep output, it is only to extract
`L<n>:` labels, which sit at the start of a line.

Three within-document greps (CASKIN2/Q8WXE0, SGSH/DNM1, Romero/Kovacs) were written with
the case spelled out rather than relying on `-i`. Before finishing I diffed every
document-and-line label appearing in this file against the set of lines I dumped; all 43 of
them are in that set. I also shingled the seven tiers and ten kind-1 notes I drafted at six
words against all 51 dumped source-line files: zero shared shingles. One shingle did fire
on an earlier draft of the PRO-367 note — "of the gene's protein pool" — against the
existing record's own wording rather than against any paper, and I reworded it rather than
carry a phrase a corrections agent might paste back into the file.
