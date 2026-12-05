# Block G review: PRO-347 to PRO-386, records against sources

Reviewer: block G. 40 records, 19 cited documents plus three journal versions and one
companion paper opened for checking. Read-only on the repository; nothing in
`research/11-transcript-to-protein.yml` was changed.

## Correction to my brief, acknowledged before it arrived

The dispatch told me no record in this file declares a `tier`. That is true only of a
top-level key. **33 of my 40 already carry `tier:` inside `note:`.** My first field check
showed this, so I verified those 33 against what each source did and wrote nothing over
them. **No existing tier was overwritten; none was rewritten.** Seven records genuinely
have none, and the tiers I propose for those seven are in a separate section below, as
proposals for a corrections pass rather than edits.

One of the 33 is wrong (PRO-363). Two more are accurate but describe a weaker
design than the claim implies (PRO-365, PRO-367).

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
| PRO-367 | scope too wide |
| PRO-368 | scope too wide |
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
| PRO-382 | scope too wide |
| PRO-383 | number wrong |
| PRO-384 | qualifier lost |
| PRO-385 | scope too wide |
| PRO-386 | ok |

Counts: **ok 20, scope too wide 10, qualifier lost 7, number wrong 2, tier wrong 1,
direction reversed 0, source metadata wrong 0, cannot check 0.**

The dispatch was right about the arithmetic. Every figure in every claim sits on its
cited line with the right denominator, unit and cohort. The two `number wrong` verdicts
are both arithmetic inside a `note:`, computed by this project and not by any paper.
Everything else is the sentence about the evidence.

---

## The five defects that would most change what the chapter says

### 1. PRO-385 is a duplicate of PRO-158, with a byte-identical quote, and it is not independent

Two defects in one record, and they compound.

```
PRO-385  scope too wide
  claim says: "An earlier and independent examination of annotated alternative
    isoforms, over the gene products annotated in the ENCODE pilot regions"
  source says: the abstract supports everything in that claim except the word
    "independent". PRO-385's authors are Tress, M. L. (first) ... Valencia, A.;
    PRO-352's are Ezkurdia ... Valencia, A.; Tress, M. L. (last). The two papers
    share Michael L. Tress and Alfonso Valencia, and they argue the same side of
    the field's dispute, not opposite sides: 2007 says there is little evidence
    the alternative products are functional proteins, 2015 says one dominant form
    accounts for most genes wherever detection succeeds.
  lines read: 119260823 L1; 67740653 L1; author lists from both records'
    own crossref-resolved metadata
```

`notes-ch11.md`, agent E, left this as an open question: "**PRO-352** and **PRO-385**
**may share a laboratory** ... **Do not present them as two independent readings until it
is checked.**" It is now checked, and the answer is that they share two authors. The note
on PRO-385 calling itself "the dissenting independent voice" and "the opposite pole from
PRO-352", and the note on PRO-352 calling PRO-385 its counterweight, are both wrong.
Agent E's reason for the uncertainty — "Both are abstract-only with no author list" — no
longer holds, because `resolve_metadata.py` has since filled both bylines from Crossref.

The second defect is structural:

```
PRO-385 and PRO-158 are the same finding, twice
  both: doc 119260823, lines L1, text_access abstract_only,
        bibkey encode2007proteincomplement
  PRO-158 quote: "For the vast majority of these alternative isoforms, little
    evidence exists to suggest they have a role as functional proteins"
  PRO-385 quote: "For the vast majority of these alternative isoforms, little
    evidence exists to suggest they have a role as functional proteins"
  Identical, byte for byte. Neither note names the other.
```

SCHEMA permits two records on one line only when "the records quote non-overlapping
spans and state different findings". Here the spans are the same span and the findings
are the same finding, differing only in wording and in `confidence` (PRO-158 medium,
PRO-385 high). The bibkey is shared, so no bibliography gate sees it. Two blocks have
already been handed this source as two things: agent A's section of `notes-ch11.md` lists
"the 2007 sceptical conclusion (PRO-158)" among five standards of divergence, while agent
E's discusses PRO-385 as a separate dissenting voice. A chapter drawing on both sections
will cite one abstract twice as corroboration.

### 2. PRO-355's two percentages come from one tissue, not from 29

This is the single defect most likely to put a wrong sentence in the chapter, because a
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
    PMC6379049 L40 and L42 (the published Molecular Systems Biology version)
```

PMC6379049 L40 opens: "To assess the ability of proteomics to detect genetic variants
such as single amino acid variants (SAAV), we generated whole exome sequencing (WES),
RNA-Seq and ultra-deep proteomics data for tonsil tissue." L42 gives the rates with their
numerators: 2.4 per cent of variants detected at the exome level and 6.7 per cent at the
mRNA level. The published abstract at L12 restates it as 238 of 9,848 amino acid variants.

`notes-ch11.md` reconciles PRO-355 against PRO-034 like this: "one is all called variants
across many tissues, the other is variants expected from RNA in deeply covered genes of
six cell lines." **The "across many tissues" half of that reconciliation is wrong.** Both
numbers come from a small number of samples; the real contrast is one tissue's exome-wide
variant call against deeply covered genes in six cell lines. The note's instruction to
state both denominators stands, but the denominator it supplies for PRO-355 is not the
paper's.

Three further discrepancies between the cited preprint and the held published version:

- the gene representation is **18,072 transcripts and 13,640 proteins** in the published
  abstract against 17,615 and 13,664 in the preprint, so both of PRO-355's counts are
  preprint-only figures;
- the published abstract says "few proteins show tissue-specific expression" where the
  preprint says "truly tissue-specific", and PRO-356's claim carries "truly";
- the published abstract adds a finding absent from the preprint, that hundreds of
  proteins, particularly in testis, were undetectable even for highly expressed mRNAs.

### 3. Four claims rest on a figure legend for a fact the body does not carry

SCHEMA: "A caption may not be the sole anchor for a fact ... If the fact you want is only
in a caption, find it in the body, or record it as a `leads` entry." Four of my records
do not. In two of the four the caption carries the claim's load-bearing element.

```
PRO-382  scope too wide
  claim says: "isoform-specific peptides from an aggregated Arabidopsis proteome
    supported the translation of both forms of EIF2 BETA"
  source says: the body at L78 states only that the event was detected -- "We also
    detected an alternative 3' splice site in EIF2 BETA ... that inserts an
    additional glutamine residue", which is where the stored quote comes from. That
    isoform-specific peptides support BOTH forms is stated only in the legend of
    Figure 3 at L74.
  lines read: PMC13136898 L74, L78 (and L73, L79 for the surrounding body)
```

This is the record the chapter needs for whether a one-residue difference can be seen at
the protein level at all, and the "both forms" half of it has no body anchor.

```
PRO-367  scope too wide
  claim says: "those 192 were not generally less stable than the 3,573 proteins
    measured in that dataset, while the 80 of them whose alternative frame raised
    proline content were significantly less stable than the 36 whose alternative
    frame lowered it"
  source says: the body at L33 gives 564 loci, 603 exons and 192 proteins with
    half-life data, and says the P-rich group "demonstrated significantly lower
    stability" without naming a comparator. 3,573, 80, 36 and 76 appear only in the
    legend of Figure 3 at L31, which marks significance with an asterisk and does
    not say between which groups. The claim's comparison -- 80 against 36 -- is not
    stated on either line.
  lines read: PMC7392665 L31, L33
```

```
PRO-360  scope too wide
  claim says: "taking the last 20 residues of every isoform across 21,784 human
    genes"
  source says: the "last 20 residues" definition is in the body, in Methods at
    L69, which the record does not cite. The figure of 21,784 genes appears only in
    the legend of Figure 3 at L25, and the body sentence carrying 62.5 per cent and
    22.4 per cent gives no denominator at all.
  lines read: PMC12976096 L24, L25, L69
```

PRO-360's note also states that "those authors do not say which release they used on the
lines I read". They do say, on a line the record did not read: L69 names
`Homo_sapiens.GRCh38.pep.all.fa`, December 2022. A note that forbids a true statement is
the failure mode the dispatch warned about; this one forbids naming the release.

```
PRO-368  scope too wide
  claim says: "unique peptides from mouse brain lysate mapping to predicted
    frameshift carboxy-termini and targeted single-ion monitoring used to confirm
    individual peptides from the frameshift tails of SGSH and DNM1"
  source says: all of it is in the legend of Figure 2 at L27, and SGSH and DNM1
    appear nowhere else in the document -- a within-document grep returns L27 only.
    The brain lysate, the proteotypic peptides and the targeted method are
    independently stated in the body at L26, one line above the cited span.
  lines read: PMC7392665 L21, L26, L27; within-document grep for SGSH and DNM1
```

PRO-368's note is also wrong in a way that costs the chapter a real number: it says
"no proportion of the 2,860 loci is given on the lines read, so none should be stated."
L26, uncited and adjacent, gives them. Of 7,887 theoretical tryptic peptides mapping to
frameshift C-termini the authors identified 705 distinct peptides from 482 distinct
transcripts, of which 461 were proteotypic and unambiguously identified 380 frameshift
isoforms. "In many cases" is not the most the source will support.

### 4. Two notes compute a proportion the paper does not, and get it wrong

```
PRO-365  number wrong
  note says: "two thirds of this class of frameshifting event was outside the
    annotation when it was looked for"
  source says: two thirds (66.6 per cent, 2,152 of 3,233) is the fraction SKIPPED
    in at least one tissue. The unannotated fraction is 85.7 per cent of those
    2,152, which is 1,844 of 3,233, or 57 per cent of the identified exons. The
    note has taken the denominator of one figure and the subject of the other.
  lines read: PMC7392665 L24
```

```
PRO-383  number wrong
  note says: "the annotation is enriched more than two-fold for events that leave
    a protein intact"
  source says: 40.2 per cent of annotated and 91.6 per cent of unannotated events
    are predicted truncated, so the intact fractions are 59.8 and 8.4 per cent --
    about a seven-fold enrichment, not two-fold. The 2.28-fold ratio the note has
    computed is the truncation ratio, which runs the other way.
  lines read: PMC13136898 L82
```

Both are this project's own arithmetic living in a `note:`, which is the arrangement the
brief forbids ("Numbers belong in `claim:`, not in `note:`. ... three such notes have
turned out to be wrong"). These are the fourth and fifth.

### 5. PRO-349's priority claim exists only in the preprint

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
    schizophrenia." The priority claim was removed in peer review. The 38 / 36 / 2
    peptide counts are unchanged.
  lines read: bio_0f3300f277ba L37 (cited); PMC13598158 L51 (published)
```

The record is anchored on the preprint and flags `preprint: true`, so
`verify_claims.py` passes and nothing downstream can see this. The chapter's sentence
would attribute a priority claim to a paper that no longer makes one.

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
  lines read: bio_0f3300f277ba L19, L41, L42 (prior mean confirmed verbatim at
    L63 of the published PMC13598158)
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
PRO-352 also shares its line with PRO-218 and its quote contains PRO-218's quote in
full (see the shared-anchor section).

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
dominant isoform in a given cell type or tissue" -- that is, the conclusion recorded at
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
rather than guessed -- and `text_access: abstract_only` with `preprint: true` was
avoidable for this record.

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
The claim itself is accurate and every detail in it, including the four named genes,
is on L15. Worth carrying with it: the comparison is between reporter fusions, not
between the genes' own proteins, and the account of what Ghosh et al. did is Chu et al.'s
account, which the note does say.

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
together" item in `notes-ch11.md`, build an inter-laboratory contradiction between
PRO-366 and PRO-362 out of PRO-366 being a single-direction result. **The authors of
PRO-366 do not claim a single direction**; they say so on the cited line. The chapter's
disagreement is smaller than the records make it look, and both laboratories' positions
are closer to PRO-362's than the pairing implies.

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

```
PRO-383  (second defect, beside the note arithmetic above)
  claim says: "of 1,901 unannotated coding-region intron-retention events in
    Arabidopsis"
  source says: the unannotated set is defined on the preceding line, L81, by a
    threshold and a genotype pair that the claim does not mention: transcripts with
    an intron-retention ratio of at least 15 per cent in wild-type or
    acinus pinin seedlings, from paired-end RNA-seq of seedling tissue. A different
    retention threshold would give a different count, which is the same hazard
    PRO-364's note flags for its own criterion.
  lines read: PMC13136898 L81, L82
```

## Records I verified as ok, with a qualifier the writer should carry

- **PRO-347.** 0.053 verifies verbatim. But it is the correlation induced by a
  case-control mean difference of half a standard deviation alone; the authors' model on
  the same line uses five predictors, and age and diagnosis, not genetic variation, carry
  the strongly correlated set. The figure is not a ceiling on an achievable correlation.
- **PRO-348.** Every count verifies, in both the preprint and the published version. The
  note's "more than a third of the isoforms" is this project's division of 3,338 by 9,169
  and is correct, but it is arithmetic in a `note:`.
- **PRO-351.** Exact, including the direction and the attribution of the compensation
  reading. "Do not test" is an absence claim; a within-document grep for CASKIN2 and
  Q8WXE0 returns the one results line and the reference list, so the absence holds for
  this document.
- **PRO-356.** Exact against the preprint abstract. "Truly" is preprint wording.
- **PRO-362.** Every figure exact, both directions explicit on the lines, and the readthrough
  half correctly separated from the splice half.
- **PRO-364.** Exact, including the criterion and the mouse denominator.
- **PRO-369, PRO-370.** All six percentages and both denominators exact. The 67-to-62 drop
  between the abstract's two sentences is real and unexplained, as the note says.
- **PRO-371.** All five figures exact. The note's "the one the other two cite" is half
  checkable: Buljan et al. cite Romero et al. four times in the body plus the reference
  list, but Kovacs et al. is held as an abstract only, so whether it cites Romero cannot
  be established from this corpus.
- **PRO-372, PRO-373.** Exact, with numerators, denominators and the within-gene control
  all on the cited lines, and the non-circularity argument correctly attributed.
- **PRO-374.** Exact. One restatement to watch: the abstract's word is "functional in at
  least 5% of human genes", which the claim renders as "used alternatively". The reading
  is the safer of the two, but it is a reading.
- **PRO-375.** Exact, including the reference build and the two models. `journal` is still
  the literal `RESOLVE_FROM_DOI`; Crossref carries no container title for an SSRN
  identifier, so this is correct process rather than a defect, but the bibliography will
  carry the placeholder unless someone supplies "SSRN" by hand.
- **PRO-376.** Exact. The line adds a methodological qualifier that neither claim nor note
  carries: the 20 per cent comes from "a conservative approach that has comparable power to
  detect each of the major types of alternative splicing events".
- **PRO-377, PRO-379.** Exact, with the 5 per cent floor, the both-isoforms requirement and
  the absolute-not-relative definition all on the lines, and the authors' own worked
  example of 10 to 35 per cent matching the note.
- **PRO-378.** Every figure exact. The claim attributes the human-mouse gap to "how many
  tissues were sampled and ... how replicates were defined"; the paper's three stated
  reasons are the greater number of tissues, the diverse genetic backgrounds of the human
  samples and higher coverage variability in the human data. Replicate type is how the
  false discovery rates were estimated, not a reason for the gap. The note has the three
  reasons right.
- **PRO-380.** Exact, and correctly marked as Bradley and colleagues' own account of a
  dispute whose primaries were not read. "Several groups" renders the source's "several
  authors", for which two references are cited.
- **PRO-381.** Exact, including the clause I expected to be an addition (see reversals).
- **PRO-386.** The overlap is real: Gloria M. Sheynkman is last author of both, and Peter J.
  Castaldi appears on both. Two qualifiers belong with it. First, the third shared name
  rests on "Ben T. Jordan" (PMC8892804 L3) and "Ben Jordan" (PMC12047184 L3) being one
  person; both papers carry "Department of Molecular Physiology and Biological Physics,
  University of Virginia" in their affiliation blocks, but as AGENT-BRIEFS notes, no
  document maps an individual author to an individual affiliation line, so "two further
  co-authors" is this project's reading and "its last author and one further co-author"
  is what the documents prove. Second, the dependence is stronger than a shared byline
  and the record understates it: PMC12047184 L60 says the WTC-11 long-read data were
  analysed "with a proteogenomics Nextflow pipeline we previously developed (Mehlferber
  et al. 2022; Miller et al. 2022)". The comparison and the proteome it was repeated on
  share a method, not just people.

## Shared anchors

Every pair computed per individual line label, not per `lines:` string, with quote spans
compared as substrings. Eleven line keys in this file carry more than one record where at
least one is mine.

**Spans overlap — not a legitimate pair:**

| line | records | state |
|---|---|---|
| 119260823 L1 | PRO-158, PRO-385 | identical quote, same finding, undeclared on both |
| 67740653 L1 | PRO-218, PRO-352 | PRO-218's quote is a substring of PRO-352's, undeclared on both |

PRO-218's claim adds the CCDS and APPRIS agreement, which PRO-352 keeps in its note, so
PRO-218 is a superset of PRO-352 rather than a different finding.

**Spans disjoint, declared on one side only:**

| line | records | declares |
|---|---|---|
| bio_0f3300f277ba L37 | PRO-349, PRO-351 | PRO-351 only |
| 39616461 L1 | PRO-355, PRO-356 | PRO-356 only |
| 103387344 L1 | PRO-369, PRO-370 | PRO-370 only |
| PMC12976096 L24 | PRO-360, PRO-361, PRO-362 | PRO-361 only, and it names both others |
| PMC7392665 L24 | PRO-364, PRO-365 | PRO-365 only |
| PMC7392665 L33 | PRO-366, PRO-367 | PRO-367 only |
| PMC3250501 L13 | PRO-376, PRO-377 | PRO-377 only |
| PMC3250501 L17 | PRO-376, PRO-377 | PRO-377 only |

All eight pass the substance test — every pair quotes disjoint spans and states a
different finding, including all three pairs on PMC12976096 L24. All eight fail the
declaration requirement, which SCHEMA states must be met "on **both** records".
PRO-360 and PRO-362 are the two sides of the trio that say nothing; a reviewer meeting
either first cannot tell a legitimate trio from a triple count.

**Undeclared on both, substantively disjoint:**

| line | records | note |
|---|---|---|
| bio_0f3300f277ba L20 | PRO-345, PRO-348 | PRO-345's `lines:` is L20,L26 but its quote sits on L26, so the spans do not meet |

My first pass scored this one as declared, because PRO-348's note contains the string
"PRO-345". It does, but for the preprint flag, not for the anchor — all five of PRO-347 to
PRO-351 open with "preprint: true, as PRO-345". A string match on record ids inside notes
gives false positives on this document and should not be trusted.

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
declares the SSRN identifier. **But PRO-347 to PRO-351 declare it only by pointer** — each
says "preprint: true, as PRO-345" and none states in its own text that the recorded DOI is
PNAS while the lines read are bioRxiv. A writer reading one of those five records on its
own cannot see it.

Consequences, in order of how much they matter:

1. **PRO-349's "first report" does not survive peer review** (above). The three other PAQu
   figures I could check — the 9,169 / 79,040 / 3,338 / 1,440 / 1,396 / 44 / 7,271 chain at
   L35, the CASKIN2 direction at L51, and the prior mean of 1 at L63 — are verbatim
   identical in the published version, and 0.053 at L45 is unchanged.
2. **PRO-355's two gene counts are preprint-only figures** and the variant percentages gain
   both a tissue scope and explicit numerators in the published version (above).
3. `research/ALLOCATION.md` lists fifteen sources "read in one version and cited as
   another" and **none of these is on it**: `testa2026paqu` and `floor2016tripseq` both
   belong there. The regeneration script in that file would catch `testa2026paqu`, since
   `bio_0f3300f277ba` carries a `10.1073/` DOI, but not `floor2016tripseq`, whose doc_id is
   numeric rather than `bio_`-prefixed. The script's `doc_id.startswith('bio_')` test
   cannot see a preprint held as a numeric abstract-only record.

## Abstract-only, and whether it had to be

Thirteen of my 40 records are `abstract_only`, and the flag is correct on all thirteen. I
checked whether the full-text PMC versions of the seven that have a PMC identifier in
`meta.json` are held: PMC4768900, PMC1838448, PMC2851785, PMC1482503, PMC2860165,
PMC7575058 and PMC6392456. A `cat` on each returned a timing line and no `L<n>:` label,
and a query of the documents table on all seven PMIDs returned zero rows. Scoped
properly: **not found by `cat` and not present in the PMC documents table.** PRO-354 is
the exception and the one that was avoidable — the published eLife text is held under a
different identifier than the one `meta.json` would lead you to.

None of the thirteen asserts a detail its abstract does not contain, with one exception
already listed at PRO-357.

## Tiers

**33 of 40 already carry one and I wrote over none.** Of those 33, one is wrong (PRO-363,
above) and two describe the design more generously than the claim does:

- **PRO-365**'s "RNA-seq detection of annotated and unannotated splicing events across 22
  mouse tissues" is accurate about the panel, but the detection criterion is a threshold,
  percent spliced in below 90, meaning the exon is not fully included somewhere. The
  threshold is in the note and not in the claim, so "skipped to a detectable degree" is
  all a writer sees, and "two thirds of these exons are skipped" is the sentence that
  would follow.
- **PRO-367**'s "published protein half-lives reanalysed against a splicing-derived gene
  list" is right, and the limitation that makes it weaker than it reads is in the note
  rather than the claim: the half-life data cannot separate the frameshifted isoform from
  the canonical one, so what was measured is the gene's protein pool. The authors state
  this themselves on L33.

The other 30 match what their sources did.

**Seven records have no tier.** All seven are abstract-only, which is why I have written
the access into each one rather than inventing a method. These are proposals for a
corrections pass, in my own words, with no figures in them:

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
- **PRO-385** — `tier: read from the abstract only; a structural and evidential assessment
  of the alternative products annotated in one project's pilot regions, stated without
  counts in the text this corpus holds.`

## Notes the prose will need, sorted by SCHEMA's three kinds

**Kind 1, a missing fact, anchorable, promotable to a claim:**

1. PRO-355 — the variant detection rates were measured on tonsil tissue. PMC6379049 L40.
2. PRO-360 — the annotation is Ensembl GRCh38 protein set, December 2022, and the unit is
   the last twenty residues. PMC12976096 L69.
3. PRO-366 — the authors state that not all extended C-termini reduce protein stability,
   and that part of the reduced basal expression is codon use rather than stability.
   PMC7392665 L33.
4. PRO-367 — the half-lives are of the gene's protein pool, because the assay cannot
   separate the two isoforms. PMC7392665 L33. Already in the note; it belongs in a claim.
5. PRO-368 — the paper identifies 705 distinct peptides from 482 transcripts, 461 of them
   proteotypic, unambiguously identifying 380 frameshift isoforms. PMC7392665 L26.
6. PRO-383 — the unannotated set is defined by at least 15 per cent intron retention in
   wild-type or acinus pinin seedlings. PMC13136898 L81.
7. PRO-384 — the denominator is the gene loci at which peptides were identified.
   PMC13136898 L70.
8. PRO-386 — the WTC-11 analysis used a pipeline the same group had previously published,
   which is a stronger dependence than a shared byline. PMC12047184 L60.
9. PRO-347 — the five predictors, and that age and diagnosis rather than genetic variation
   carry the strongly correlated set. bio_0f3300f277ba L28.
10. PRO-353 — the method's stated premise is that most genes express a single dominant
    isoform per cell type or tissue. 38825505 L1.

**Kind 2, a rule for the prose, which can never become a claim:**

1. The chapter must not set PRO-352 and PRO-385 against each other as two readings
   (see kind 3 for why), and must not cite PRO-158 and PRO-385 as two findings.
2. The chapter must not put PRO-374's or PRO-375's share of genes or splice sites beside
   PRO-376's share of frame-preserving events, or beside the chapter's own share of
   internal sequence changes, without each denominator inside the sentence. Three records
   already say this and the fix is to name the denominators in the claims, not to repeat
   the prohibition.
3. The chapter must not read the complement of PRO-383's truncation figures as an intact
   fraction without stating both (see the note arithmetic above).
4. PRO-358's and PRO-359's result is about where the disorder and the phosphorylation
   sites found in alternative sequence sit, not about what fraction of an alternative end
   is disordered or regulated. The remedy is the denominator inside the claim sentence.

**Kind 3, this project's own judgement, which the book must own in its own voice or not
say:**

1. PRO-352 and PRO-385 share two authors and argue the same side of the field's dispute.
   The overlap is a fact, but no held line carries either byline, so there is nothing to
   anchor it to and it cannot become a claim. The chapter either says it as the book's
   own reading of the two author lists, or does not say it.
2. PRO-349's second clause — that the C4A result is a model estimate rather than a
   measurement — is a sound inference from 36 shared and 2 C4B-only peptides out of 38,
   but the authors describe the result the other way round, and the inference currently
   sits inside a cited claim. The record's note says so; the chapter must own it.
3. PRO-384's "very few" and PRO-352's "largest" are this project's evaluations. The
   authors of PRO-384 read their own number in the opposite direction.
4. PRO-386's identification of Ben Jordan with Ben T. Jordan.
5. PRO-350's "build the answer they are testing into their prior" as a characterisation of
   transcript-informed methods generally.

## What I concluded and then reversed

Six, and the first three changed a verdict.

1. **PRO-381.** I flagged the claim's "or by selection at the protein level" as an addition
   beyond the stored 25-word quote, which stops at "nonsense-mediated decay". The abstract
   continues ", or selection at the protein level". The quote was truncated by the word
   limit, not the claim by invention. Reversed from a defect to `ok`.
2. **PRO-360.** I expected both the gene count and the "last 20 residues" unit to be
   caption-only. Methods at L69 defines the unit. Only the 21,784 denominator is
   caption-only, and reading L69 turned up a second finding — that the note is wrong to
   say the release is not stated.
3. **PRO-368.** I read its note ("no proportion of the 2,860 loci is given on the lines
   read, so none should be stated") as a correct and useful caution, and nearly reported
   the record as `ok`. Reading one line above the cited span, at L26, gives four such
   counts. The note is a prohibition on a true statement, which is the failure mode the
   dispatch says nobody goes back to check.
4. **PRO-366.** Every figure and phrase in it verifies exactly, and I had it as `ok`.
   Re-reading the whole of L33 rather than the quoted sentence turned up the authors' own
   disclaimer in the line's closing words, which undercuts the inter-laboratory
   contradiction the note and `notes-ch11.md` build on it.
5. **Shared anchors.** My first pass reported PRO-348 as declaring its L20 pair with
   PRO-345, because its note contains "PRO-345". It does, for the preprint flag. I
   re-derived all eleven keys by reading the notes rather than matching ids in them.
6. **Absence.** I treated the empty `paperclip cat` output on PMC4768900 and six sibling
   identifiers as proof those full texts are not held, then recalled that a missing
   document and a failed read look identical, re-tested against the documents table, and
   scoped the negative to the two routes I actually ran. Two of the three journal versions
   I did find were found by `sql` on the DOI after `cat` on a constructed path had failed,
   which is the same lesson from the other side.

## Method

Every cited line, and a neighbour each side where the document allowed it, was dumped
once to its own file under a block-G subdirectory of the session scratchpad and read from
there. No corpus read was piped through `head`, `cut` or a truncating `sed`; the only
pipes were over grep output for line labels, which sit at the start of a line. Three
within-document greps (CASKIN2, SGSH/DNM1, Romero/Kovacs) were run with the case spelled
out rather than relying on `-i`. Before writing this file I diffed every document-and-line
label appearing in it against the set of lines I dumped; all of them are in that set.
