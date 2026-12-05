# Chapter 11 records review — block B (PRO-057 to PRO-137, 46 records)

Reviewer pass: claim records against their cited lines. Read-only on the
repository; `research/11-transcript-to-protein.yml` was not edited.

## Two corrections to the dispatch, stated first

1. **The file is not tierless.** The dispatch says "zero tiers declared on any of
   them". No record carries a top-level `tier:` **key** (0 of 316), but 253 of
   the 316 declare a tier inside `note:`, which is where `AGENT-BRIEFS.md`
   section 1 puts it. In this block only **PRO-057 to PRO-065** (nine records)
   have no tier in any form: PRO-057 to PRO-062 have notes without one, and
   PRO-063 to PRO-065 have no note at all. Those nine are written below. For the
   other 37 the job was auditing the declared tier against what the source did,
   not inventing one. **No existing tier was overwritten or rewritten by this
   pass.** The tiers in the "Tiers" section below are proposed only for the nine
   records that have none; for the 37 that have one, that section says which are
   right and which need changing, and quotes the existing text where it is wrong.
   (The coordinator sent this same correction mid-pass; it arrived after the
   audit was done and changes nothing in this report.)
2. **The three abstract-only records are the place where the honest tier is not a
   method.** PRO-101 to PRO-103 rest on doc `62346183`, which the corpus holds as
   one abstract line. `PMC4882190` was checked and really is absent (`paperclip
   cat papers/PMC4882190/content.lines --lines 1-3` printed a timing line and no
   `L<n>:` label), so PRO-101's note is right about that. Their tiers should say
   **"read from the abstract only"**; two of the three instead assert a
   biochemical-difference tier that the abstract cannot support at the level of
   method.

## Documents read

| doc_id | work | lines opened |
|---|---|---|
| `bio_ea2f2a326e66` | Magadi *et al.*, RPS24 (bioRxiv; cited as Brain 2026) | L1-5, L20-30, L40-47, L48-53, L59-60, L66-67, L147, L161-163, L172-176, L249 |
| `PMC8563012` | Olivieri *et al.*, eLife 2021 | L232-238, L239-241, L243-247 |
| `62346183` | Yang *et al.*, Cell 2016 (abstract only) | L1 + meta.json |
| `PMC5591010` | Ghadie *et al.*, PLoS Comp Biol 2017 | L1-6, L8, L18, L31, L39, L44-46, L59 |
| `PMC11014633` | Lambourne *et al.* (bioRxiv 2024; cited as Mol Cell 2025) | L1-8, L33-35, L41-44, L58, L62, L73-74, L76, L81, L84-86, L93 |
| `bio_c9befc916cc2` | Steuer & Kahraman, SPLISOFORMS (bioRxiv) | L5, L8-11, L14, L21, L24, L33-34, L42 (L24 opened separately after the offset check) |
| `PMC3045584` | Hegyi *et al.*, NAR 2011 | L18, L19-20, L103 |
| `PMC9812405` | Sommer *et al.*, eLife 2022 | L25 |
| `PMC6122978` | Kang *et al.*, J Exp Med 2018 (reference 66 of Magadi) | L1-5 |
| `112965468` | **published** Lambourne (Mol Cell 2025), abstract-only | L1 + meta.json |

Every line a finding rests on was dumped whole to its own file and read from the
file, and every line label asserted anywhere in this report was checked back
against those dumps: all of them were opened. Two disclosures. My first attempt
at the post-mortem search piped a `paperclip grep` result through `cut -c1-300`;
I threw it away and re-read L48-L53 whole before concluding anything, and the
whole read is what produced the PRO-060 finding below. Separately, three
`paperclip search` and corpus-`grep` **result listings** were piped through
`head` while hunting for documents; no `content.lines` read and no gate output
was truncated, and nothing in this report rests on a truncated read.

The quoted spans below are pointers to lines, not text to be paraphrased: each
one was located in a dumped line so that the next pass can reopen it, and no
sentence in this report was written from a source's wording.

## Verdicts

| record | verdict |
|---|---|
| PRO-057 | qualifier lost |
| PRO-058 | ok |
| PRO-059 | qualifier lost |
| PRO-060 | qualifier lost |
| PRO-061 | qualifier lost |
| PRO-062 | scope too wide |
| PRO-063 | qualifier lost |
| PRO-064 | qualifier lost |
| PRO-065 | scope too wide |
| PRO-101 | ok |
| PRO-102 | ok |
| PRO-103 | ok |
| PRO-104 | qualifier lost |
| PRO-105 | ok |
| PRO-106 | qualifier lost |
| PRO-107 | ok |
| PRO-108 | ok |
| PRO-109 | ok |
| PRO-110 | ok |
| PRO-111 | qualifier lost |
| PRO-112 | ok |
| PRO-113 | qualifier lost |
| PRO-114 | ok |
| PRO-115 | ok |
| PRO-116 | ok |
| PRO-117 | ok |
| PRO-118 | ok |
| PRO-119 | ok |
| PRO-120 | ok |
| PRO-121 | qualifier lost |
| PRO-122 | ok |
| PRO-123 | number wrong |
| PRO-124 | qualifier lost |
| PRO-125 | ok |
| PRO-126 | ok |
| PRO-127 | ok |
| PRO-128 | number wrong |
| PRO-129 | ok |
| PRO-130 | ok |
| PRO-131 | scope too wide |
| PRO-132 | ok |
| PRO-133 | ok |
| PRO-134 | scope too wide |
| PRO-135 | ok |
| PRO-136 | ok |
| PRO-137 | qualifier lost (minor) |

ok 27 · qualifier lost 13 (one minor) · scope too wide 4 · number wrong 2 ·
tier wrong 0 · direction reversed 0 · source metadata wrong 0 · cannot check 0.

**The rule behind the verdicts.** A record is non-`ok` when the **claim
sentence** misstates the evidence. A problem that lives only in a `note:` is
reported in full but leaves the record `ok`, because the claim is what a writer
cites. That is why PRO-104 is non-`ok` (its claim says "a later group") while
PRO-103, PRO-109, PRO-119 and PRO-120 are `ok` with the same independence
problem in their notes. PRO-101 is `ok` on the same rule and on the
coordinator's test: its tier names the right experiment.

The arithmetic is clean, as the dispatch predicted. Every figure in all 46
claims appears on its cited line with the right units, cohort and arm. The two
`number wrong` verdicts are not mistyped figures: in each case two correct
numbers are joined by an "out of" that makes the sentence state a denominator
the source does not support, so the sentence is numerically false even though
each number in it is right. Every stored quote was located byte-exact on its
cited line (see the anchor table at the end).

## The defects that would most change what the chapter says

### 1. Three works the records treat as independent share authors, and two share an institution

PRO-104 qualifier lost

```
claim says: "A later group that reanalysed the experimental isoform interaction
             data described it as 985 interactions and 763 non-interactions"
note says:  "It is these authors' description of the dataset they obtained, not
             the original authors' own statement"
source says: the byline of PMC5591010 at L3 is "Mohamed Ali Ghadie, Luke
             Lambourne, Marc Vidal, Yu Xia", with CCSB Dana-Farber and Harvard
             Genetics among its affiliations (L4-L6). Marc Vidal is the last
             author of the Yang 2016 paper being reanalysed, and Yu Xia its
             penultimate author (record metadata for 62346183, crossref-
             resolved; the corpus holds no byline for that abstract-only doc).
lines read: PMC5591010 L1-L6, L59; 62346183 meta.json
```

Provenance of the two halves, since they are not equally anchored. The Ghadie
and Lambourne bylines and affiliation blocks are document lines I opened
(PMC5591010 L3-L6, PMC11014633 L3-L8), so an overlap between those two is a
kind-1 fact. The Yang side rests on the crossref-resolved author list in the
record, because the corpus holds that paper as an abstract with no byline; and
the step from a shared name list to "one laboratory" is this project's reading
of an affiliation block, not anything either document states.

The same overlap runs through the block and is nowhere declared:

- **Yang 2016 ∩ Lambourne 2025** share at least seven names — Vidal, Hill,
  Calderwood, Sahni, Sheynkman, Hao, Balcha, plus Spirohn / Spirohn-Fitzgerald —
  verifiable from the Lambourne byline at PMC11014633 L3 and the Yang author list
  in the record. Affiliation 1 on the Lambourne preprint (L4) is CCSB
  Dana-Farber, the same block as Ghadie's affiliation 2.
- **Ghadie 2017 ∩ Lambourne 2025** share Lambourne and Vidal. This is the *only*
  overlap any record declares (PRO-116's note).

Consequences for sentences already written into notes:

- PRO-103's note: "PRO-110 and PRO-111 report a later experiment whose directly
  comparable measurement partly disagrees with this reading."
- PRO-109's note: "it points the other way from PRO-103."
- PRO-119 and PRO-120, whose tier reads "method assessment against an
  experimental isoform-interaction dataset". L39 names the benchmark: "the
  experimental dataset of Yang et al. (2016) [34], which is the only genome-wide
  isoform interactome dataset available so far". Two of the four assessors are
  on that dataset's author list, so the tier as written reads as independent
  validation of a method against someone else's data.
- PRO-122's note is the one that gets it partly right — "partly overlapping
  author groups" — but it points the reader to PRO-116, which names a different
  pair of papers.

None of these four records is marked non-`ok`, because none of the four claim
sentences asserts independence; the defect is in the notes and tiers, and it is
the notes that a digest pass will carry to the writer. PRO-104 is the one whose
claim sentence carries it.

### 2. A count paired with the wrong denominator, twice, in the exact reading its own note forbids

PRO-123 number wrong

```
claim says: "1,707 of the annotated alternative isoforms, 74 per cent, differ
             ... out of 4,144 high-confidence protein-coding transcripts
             annotated for 1,635 such genes"
source says: L33 gives 4,144 high-confidence protein-coding transcripts for
             1,635 TF genes as the whole annotation, reference isoforms
             included. The 74 per cent on L35 is over alternative isoforms
             compared pairwise with their MANE reference: 1,707/0.74 is about
             2,307, and L34's "195 (8.5%)" implies about 2,294. 1,707 of 4,144
             is 41 per cent, which is the figure the claim's "out of" invites.
lines read: PMC11014633 L33, L34, L35
```

The note already says "the chapter should state the count rather than reconstruct
the denominator". That is a `SCHEMA` kind-2 note, a rule for the prose, and the
claim sentence itself defeats it by printing a wrong denominator beside the
percentage.

PRO-128 number wrong — same shape

```
claim says: "annotated 49,856 non-canonical isoforms as having lost a Pfam
             domain ... out of a catalogue of 131,507 unique isoform protein
             sequences at 22,054 genes"
source says: L34 counts 49,856 "across the non-canonical isoforms"; L11's
             131,507 is the whole catalogue, canonical isoforms included. The
             non-canonical denominator is printed nowhere, so the "out of"
             invites 38 per cent, which the record's own note forbids.
lines read: bio_c9befc916cc2 L11, L34
```

PRO-147, outside this block, has the identical construction for 82,343.

### 3. PRO-106 says "already known" where the study found it itself

PRO-106 qualifier lost

```
claim says: "every one of them a pair in which at least one isoform of the
             tested gene was already known to bind the partner"
source says: L44 — each TF isoform was screened against the human ORFeome v9.1
             of 17,408 protein-coding genes, then each isoform was retested
             pairwise against all partners found for that gene. The inclusion
             rule on L58 is that at least one isoform of the gene "interacts
             with the partner" in that screen. Nothing is prior knowledge.
lines read: PMC11014633 L44, L58
```

The record's own note states the screen-then-retest design correctly, so at best
the claim is ambiguous between its own note and the plain reading: "already
known" can be stretched to mean "known from the primary screen", but a writer
meeting it cold will read it as prior literature knowledge and describe a
curated panel where the paper built one.

### 4. A proportion whose arm matters

PRO-064 qualifier lost

```
claim says: "The splicing of RPS24 and one other gene was enough, on its own,
             to sort individual human cells into the right tissue compartment"
source says: L236 — k-means on the SpliZ scores of RPS24 and ATP5F1C with k=3
             classified stromal, epithelial and immune cells at 78, 84 and 95
             per cent in the first human individual and 70, 100 and 49 per cent
             in the second, which the authors attribute to individual 2 having
             a third as many cells. The endothelial compartment was excluded
             (3.7 and 4.5 per cent of cells), so three compartments, not four.
lines read: PMC8563012 L236
```

No note, no accuracies in the claim, and a 49 per cent arm invisible to the
writer.

### 5. A dataset-dependence claim the authors explicitly disclaim

PRO-121 qualifier lost

```
claim says: "How much rewiring the method finds depends on which interaction
             dataset it runs over ... close to a threefold difference from the
             same method."
source says: L44 gives 12.9 and 4.4 per cent, as recorded, and then: the gap
             "is almost completely eliminated (6.1% in IntAct, and 5.2% in
             HI-II-14) upon the removal of all protein hubs with vertex degree
             >5"; "This observed difference does not significantly bias our
             isoform-specific interaction predictions"; and the isoform-level
             measures agree across the two datasets, 8.2 against 8.6 per cent
             of isoforms per gene losing an interaction and 14.2 against 15.3
             per cent of isoform pairs with different profiles.
lines read: PMC5591010 L44
```

What the note has and what it lacks: it already carries the hub explanation,
correctly. What is missing from the record entirely is the 6.1 against 5.2 per
cent after hub removal, the authors' own disclaimer, and the two concordant
isoform-level measures. Those matter because the figures this block takes from
the same two networks elsewhere — PRO-117's 22.4 against 21 per cent of genes
and PRO-118's 18.8 against 16.5 per cent of isoform pairs — are the measures
that agree across datasets. "The opposite" would be too strong: the authors
locate the gap in a property of the data, uneven domain annotation of hubs in a
curated interactome, which is itself a dataset effect. The defect is that the
record states the gap and withholds the authors' demonstration that it does not
reach the quantities the record's neighbours use.

### 6. A human confirmation thinner than the word "confirmed"

PRO-060 qualifier lost

```
claim says: "The protein-level increase was confirmed in human post-mortem
             brain from three different neurodegenerative diseases as well as
             in mouse models of them."
source says: L51 — "all examined HD and PD sections, and two of three AD
             sections showed S24-PKE staining"; controls showed minimal
             immunoreactivity; the authors close with "further studies will be
             needed to fully characterize its expression pattern and
             function". The measurement is immunohistochemistry scored
             qualitatively, not a quantified increase. The cohort size appears
             only in the figure captions (L52, L53: n = 2 AD, n = 3 HD, n = 2
             PD). The body says three AD sections were examined; whether that
             sits oddly beside n = 2 AD depends on whether the captions count
             cases or sections, which neither line says, so it is a question
             for the next pass and not a finding. The Methods confirm human
             post-mortem brain-bank tissue from Uppsala, Lund and Michigan
             (L66-L67) and give no case counts.
lines read: bio_ea2f2a326e66 L24, L48, L51, L52, L53, L66, L67
```

The record cites the abstract (L24), where the authors' own summary is "We
verify increased expression". The results line is weaker than the abstract.

## Remaining defects, in record order

PRO-057 qualifier lost

```
claim says: "The proportions in brain are nearly the same in mouse and human,
             which argues that the ratio is held deliberately rather than
             drifting."
source says: L41 gives Rps24a 11.8 vs 13.5 per cent, Rps24b 85.4 vs 85.3, and
             Rps24c 2.8 vs 1.2 — a 2.3-fold difference for the third isoform,
             which "nearly the same" hides. The inference clause is the
             authors' own, but it is on L59, which this record does not cite:
             "suggest strong evolutionary pressure to maintain specific
             proportions". On L41 there is no such statement.
lines read: bio_ea2f2a326e66 L41, L59
```

Also: the claim opens "The proportions" with no antecedent, so it is not a
sentence a reader could check on its own; and the percentages are absent from
`claim:`, where `AGENT-BRIEFS` puts numbers.

PRO-059 qualifier lost

```
claim says: "One of the three forms is largely confined to microglia and rises
             with age, with neurodegeneration, and after a deliberate
             inflammatory challenge."
source says: the "in microglia" scope is within brain. L41 has Rps24c
             predominating in blood, kidney, liver, lung and spleen, which is
             what PRO-056 records, so an unqualified "largely confined to
             microglia" is false of the body. On "with neurodegeneration", L44
             reports that 9-month APP/PS1 mice "showed no significant change in
             Rps24c levels" while a virus-based tauopathy model rose from 29.3
             to 37.0 per cent: one of two neurodegeneration models was null.
             L44 also states that the ageing and inflammation numbers come from
             examining "data from a study" of microglial RiboTag mRNAs under
             inflammatory conditions, reference 66, which L161 identifies as
             Kang S. S. et al., J Exp Med 2018. That paper is in the corpus as
             PMC6122978: its byline (L3) is nine authors at Mayo Clinic, and no
             name on it appears on the Magadi byline (L2) or in the record's
             author list. So these figures are a reanalysis of a dataset
             produced by a different group, which is anchorable from the two
             bylines rather than inferred.
lines read: bio_ea2f2a326e66 L24, L41, L43, L44, L161, L2; PMC6122978 L1-L5
```

PRO-061 qualifier lost

```
claim says: "mutations in it cause one of the inherited bone marrow failure
             syndromes"
source says: L28 is an Introduction sentence: "mutations in RPS24 are linked to
             Diamond-Blackfan Anemia 50, 51". "Linked to" is not "cause", and
             the statement is this paper citing references 50 and 51, so the
             finding belongs to work the chapter has not opened. The claim's
             "independent link to human disease" is the project's framing, not
             the paper's.
lines read: bio_ea2f2a326e66 L28
```

PRO-062 scope too wide

```
claim says: "Where the protein sits in the ribosome is the reason a few
             terminal residues could plausibly matter: it lies beside the
             channel through which messenger RNA enters."
source says: L28 — "S24's location near the mRNA entry tunnel of the ribosome
             52 suggests a potential involvement in transcript selection." The
             line attaches the location to transcript selection, not to the
             C-terminal variants, and carries it on one reference. PRO-305
             identifies that reference as Padron, Iwasaki and Ingolia's
             proximity RNA labelling study, which is not a structure.
lines read: bio_ea2f2a326e66 L28
```

PRO-063 qualifier lost

```
claim says: "In a survey of splicing across twelve human tissues, RPS24 was
             among a small minority of genes whose splicing tracked tissue
             compartment consistently"
source says: L234 — about 75,000 10X cells in 12 tissues "from one human
             donor", and the minority is "1.6% (22 of 1353) of genes with
             computable SpliZ scores". The denominator is genes with computable
             scores, not genes; the donor count is one. Neither is in the claim
             and the record has no note.
lines read: PMC8563012 L234
```

PRO-065 scope too wide

```
claim says: "That compartment pattern holds across species, having been found
             again in mouse and in mouse lemur."
source says: the claim has real support, and it is not on the cited line. L234
             says of ATP5F1C, RPS24 and MYL6 together that "their
             compartment-specific splicing was conserved in mouse and mouse
             lemur". The cited L236 sentence covers RPS24 and MYL6, while the
             antecedent pattern in PRO-064 is RPS24 and ATP5F1C. What makes the
             unqualified claim too wide is the body on RPS24 itself: L245 says
             "The +a-b+c isoform is only found at very low levels in mouse and
             mouse lemur", of the very isoform that marks the human epithelial
             compartment, and L247 confirms that by Bowtie2 alignment; L243
             scopes RPS24's strongest patterns to "human and mouse lemur". The
             record has no note, so none of this reaches the writer.
lines read: PMC8563012 L234, L236, L243, L245, L247
```

PRO-101 ok, with a tier that needs qualifying rather than replacing

```
note says:  "tier: isoform-specific biochemical or binding difference, no
             organismal phenotype. Protein interaction profiling of cloned
             isoform pairs."
source says: the second sentence names the right experiment, so this is not a
             tier describing the wrong work and I did not rewrite it. Two
             things are missing from it: this record states the study's design
             and unit of comparison rather than any difference, and the whole
             of what is readable here is one abstract line, so the tier should
             also say "read from the abstract only".
lines read: 62346183 L1
```

The same note says "meta.json carries no author list and no journal, hence
RESOLVE_FROM_DOI and a title-derived bibkey". The first half is true of
`meta.json`, which I read; the second is now stale, since the record carries a
full crossref author list and journal Cell. The bibkey is still title-derived,
which is correct.

PRO-111 qualifier lost

```
claim says: "Across the whole panel of assays, two-thirds of the alternative
             isoforms tested differed from their gene's reference isoform in at
             least one measured molecular activity."
source says: L84 states the two-thirds with no denominator anywhere on the
             line. The paper's own counted version of the same statement is on
             L74: "the vast majority (91%) of alternative isoforms differed
             substantially from their cognate reference isoforms in at least 1
             molecular property", over the 174 classified isoforms. L76 gives
             the size of the alternative-isoform set, "183/446 (41%) of our
             alternative TF isoforms", but **no line says the two-thirds is
             taken over those 446**, and this review does not reconstruct it —
             that would be the same move this report faults at PRO-123 and
             PRO-128. The published abstract (112965468 L1) repeats the
             two-thirds unchanged, also without a denominator.
lines read: PMC11014633 L74, L76, L84; 112965468 L1
```

The note sends the writer to PRO-113 for "the nearest counted version" and never
mentions the 91 per cent, so a chapter that prints two-thirds beside the
59/32/9 split of PRO-113 will be mixing two denominators with the paper's own
reconciling figure available and uncited.

PRO-113 qualifier lost

```
claim says: "56, or 32 per cent, changed which partners they engaged without
             losing a function, and only 15, or 9 per cent, were
             indistinguishable from the reference isoform"
source says: L73 defines rewirers as isoforms "otherwise different in PDI, PPI,
             or M1H profiles (without losing function in >= 1 assay)", plus any
             localisation difference other than becoming exclusively
             cytoplasmic. Changed DNA binding and changed transcriptional
             activity are rewiring too, so "changed which partners they
             engaged" is narrower than the class. "Similar" is defined as
             identical PDI and PPI profiles and at most a two-fold M1H
             difference, which is not "indistinguishable".
lines read: PMC11014633 L73, L74
```

The counts themselves are exact: 103 + 56 + 15 = 174, and the PPARG isoform set
aside is handled correctly in the note.

PRO-124 qualifier lost

```
claim says: "nuclear import and export signals and other Pfam domains were hit
             about as often as chance"
source says: L35 — "DBDs and effector domains are statistically significantly
             affected slightly less than expected by chance, whereas NLS/NES
             motifs and other Pfam domains ... are not". The paper reports only
             that the depletion was not significant for those classes, which is
             not the same as being at chance.
lines read: PMC11014633 L35
```

Second point on this record, and I opened L93 rather than taking the note's word
for it. L93 is the Figure 1 legend, and panel D is described there as "the
observed fraction of alternative isoforms with >= 10% removal of various protein
domains ... compared to the expected fraction (black error bars, 99% CI) as
defined by a null model assuming the domain is randomly positioned along the
protein". So both the threshold and the null model that the note reports are
caption-only, and the threshold is load-bearing because it differs from
PRO-123's one-amino-acid criterion. `AGENT-BRIEFS` says a caption may not be the
sole anchor for a fact: this belongs in a `leads` entry with L93, or should be
found in the STAR Methods, before any chapter sentence rests on it.

PRO-131 scope too wide

```
claim says: "The large public predicted-structure databases were built around
             one canonical sequence per protein, and those authors describe
             their coverage of alternative isoforms as partial and only
             recently added."
source says: L5 says this of one database — "the AlphaFold database was built
             around the canonical sequence of each protein, with only partial,
             recently added isoform coverage". The ESM Atlas, the other large
             one named on the line, is faulted on different grounds: it "models
             metagenomic rather than human transcript diversity". The plural
             generalisation is not on the line.
lines read: bio_c9befc916cc2 L5
```

PRO-134 scope too wide

```
claim says: "so the penalty for being a novel isoform rather than a gene's
             canonical product is six percentage points"
source says: L33 gives the two proportions and no difference: "45% fall below a
             mean pLDDT of 70, against 39% of canonical proteins". The
             subtraction, and the causal word "penalty", are this project's.
             The two populations are not comparable in the way a penalty
             implies: the novel isoforms are cancer-derived long-read sequences
             (L8) and the canonical set has passed the same length and
             composition filters that excluded 6,692 GENCODE proteins (L10).
             Nothing controls for length, composition or data source.
lines read: bio_c9befc916cc2 L8, L10, L33
```

PRO-137 qualifier lost (minor)

```
claim says: "every protein-coding isoform under 1,000 residues"
source says: L25 — "all protein-coding gene isoforms that were 1000aa or less
             in length". The ceiling is inclusive.
lines read: PMC9812405 L25
```

Also on PRO-137, the note says the catalogue "was assembled from GTEx RNA
sequencing". L25 says CHESS is "assembled from nearly 10,000 human RNA-seq
experiments" and names GTEx only for the expression data it then uses. The
assembly input is not attributed to GTEx on the cited line. Everything else in
that note checks out: 127,398 + 3,302 = 130,700 and 20,666 + 151 = 20,817.

## Minor points on records marked ok

- **PRO-105.** The panel in the claim, including subcellular localisation and
  condensate formation, is confirmed at L81 and in the published abstract. One
  caveat the note does not carry: the panel was not applied to all 693 isoforms.
  The PPI arm covers 253 isoforms of 87 genes (L44), which is PRO-107's subject.
- **PRO-107.** Stale note. It explains "the 'about a third' in the claim", and no
  such phrase is in the claim any more.
- **PRO-116.** "Predicted isoform-level interactions from gene-level ones" is
  loose: the input is experimentally determined interactions between reference
  proteins (L18). The counts, the rule and the second IntAct network are exact.
- **PRO-126.** The 152 interactions are those where the two interacting domains
  could be **predicted** from a domain-interaction database, and the line
  restricts them to PPIs "that involved the reference isoform" (L58). The claim
  says "could both be identified". 152/936 is 16.2 per cent, as recorded.
- **PRO-130.** The claim says "solved three-dimensional structures ... were
  almost non-existent" and then calls the alternative "crystallography"; L43 says
  "experimentally solved 3D structures", which also covers cryo-EM and NMR. Worth
  a word in the digest so the chapter does not narrow it to one technique.
- **PRO-136.** The criterion behind the 505 is on an uncited line, L19: "minor
  isoforms for the existence of which as a protein there is evidence in the
  literature, usually an expression study incorporating a western blot". Worth a
  note. The note's "seventeen years old" should be eighteen (2008 to 2026). The
  "2008" inside the claim is the Swissprot release named on L103 and does not
  conflict with `source.year: 2011`; no claim in this block contains any other
  year. The note's "seventeen years old at the time of this pass" is not checked
  here: the line gives a release year and no month, so the arithmetic depends on
  something the source does not state.
- **PRO-122.** The note's figures for L31 and L46 were checked line by line and
  are right: n = 62 against n = 1,182 at p = 5.5 x 10-3 by two-sided bootstrap
  (L31); about four times the gene space with 19 and 8 per cent shared (L46).

## Preprints

Both preprint-read sources in this block are flagged correctly and both say so
in every note.

- `bio_ea2f2a326e66`, meta.json doi `10.1101/2025.03.28.645676`, cited as Brain
  2026, doi `10.1093/brain/awag166`, `preprint: true`. The Brain version was not
  found by two bounded abstract-source greps, one on a capitalised title phrase
  and one on the lowercase "isoform induced by neuroinflammation"; scope that as
  "not found by bounded abstract grep", not as absence. The byline difference
  below — eight authors added — says there was a substantive revision, so
  somebody should look for it with `sql ... title ILIKE` and `--exhaustive`
  before any number from this preprint is treated as the published one.
- `PMC11014633`, meta.json journal bioRxiv, year 2024, doi
  `10.1101/2024.03.12.584681`, cited as Molecular Cell 2025, doi
  `10.1016/j.molcel.2025.03.004`, `preprint: true`. PRO-105's note says the
  journal metadata was read from citing papers' reference lists and asks the
  orchestrator to confirm it. **It can be confirmed inside the corpus:** doc
  `112965468` is the published version as an abstract-only record, meta.json
  giving pub_year 2025, the same DOI, pmid 40147441 and pmcid PMC12121496. Its
  abstract (L1) repeats the headline figures unchanged — 693 isoforms of 246 TF
  genes, two-thirds differing in one or more molecular activities, rewirers and
  negative regulators, and the five-assay panel — so no number in PRO-105 to
  PRO-130 drifted between the preprint and the version of record.
- Two byline differences, both worth a note where a chapter names people. The
  Magadi preprint byline (L2) has 15 names; `source.authors` has 23. The
  Lambourne preprint byline (L3) differs from the record's crossref list in
  several names (the preprint has Devlin M. Campbell; the record has Carroll,
  Plassmeyer, Emenecker, Holehouse and Moyer, who are not on the preprint).
- **For the orchestrator, outside this block.** A string test on
  `source.journal` across all 316 records — documents not opened, so scope it
  that way — finds **eight** sources flagged `preprint: true` whose recorded
  journal is a journal rather than a preprint server:
  `calviello2020orfquant`, `deutsch2026ncorfpeptides`, `floor2016tripseq`,
  `kerry2024rps24hypoxia`, `lambourne2025tfisoforms`, `magadi2025rps24`,
  `serpina12025stressapa`, `testa2026paqu`. A ninth,
  `navid2026nagnagvariants`, matched the same test only because its journal is
  the literal `RESOLVE_FROM_DOI` placeholder; its DOI is an SSRN one, so it is
  not a case of a journal DOI on a preprint read and it needs the metadata
  resolver instead.

  Grepping `research/ALLOCATION.md` for all nine bibkeys: `kerry2024rps24hypoxia`
  is there, correctly, inside the roll of fifteen "read in one version, cited as
  another" (line 207). `magadi2025rps24` is there in the wrong list, filed under
  "preprint-only here" (line 187), although its record carries journal Brain,
  year 2026 and a `10.1093/brain/` DOI, so it belongs in the fifteen. The other
  six — calviello, deutsch, floor, lambourne, serpina1, testa — appear nowhere in
  that file at all, by a grep on each bibkey.

## Tiers

### Written here for the nine records that had none

- **PRO-057** `tier: droplet digital PCR quantification of three isoform ratios
  across tissues in mouse and human, no perturbation`. Custom ddPCR assays whose
  quantitative accuracy was checked against recombinant RNAs (L41).
- **PRO-058** `tier: isoform-selective antibody raised and validated against
  tagged constructs`. Mice and rabbits immunised with C-terminal peptides,
  hybridoma clones and sera screened on peptides ending -PKE, -KK and -KKK, then
  western blots of lysates expressing V5-tagged S24-3K, S24-2K and S24-PKE
  (L46).
- **PRO-059** `tier: cell-type-resolved isoform measurement by RiboTag, plus
  reanalysis of another laboratory's microglial dataset`. Own RiboTag ddPCR for
  the cell-type comparison (L43); the ageing and inflammation numbers are a
  reanalysis of reference 66, Kang *et al.*, J Exp Med 2018 (L44, L161).
- **PRO-060** `tier: isoform-selective immunostaining in mouse models and in
  human post-mortem brain-bank tissue from three diseases, scored qualitatively`
  (L48, L51, and the Methods at L66-L67). The per-disease case counts are
  deliberately **not** in this tier: they exist only in the figure captions
  (L52, L53) and the Methods give none, so by the same rule this report applies
  to PRO-124 they belong in a `leads` entry, not in tier or note text.
- **PRO-061** `tier: background statement citing other work`. An Introduction
  sentence carrying references 50 and 51 (L28).
- **PRO-062** `tier: background statement citing other work, offered by those
  authors as a suggestion`. L28, one reference, which PRO-305 identifies as a
  proximity RNA labelling study.
- **PRO-063** `tier: transcriptome-wide splicing measurement in single cells from
  one human donor, no perturbation` (L234).
- **PRO-064** `tier: classification test of compartment identity from two genes'
  splicing scores, in two human donors` (L236).
- **PRO-065** `tier: cross-species comparison of the same measurement in mouse
  and mouse lemur single-cell data` (L236, qualified at L245 and L247).

### Audited, and the ones that need changing

Of the 37 tiers already declared, **none describes the wrong experiment**: every
one names a method or a stance that the cited lines show the authors actually
took, and I did not rewrite any of them. Six would be more useful with a
qualification added, and nothing in the existing text should be dropped to add
it:

- **PRO-101** names the right experiment — "Protein interaction profiling of
  cloned isoform pairs" — so by the coordinator's test it is not a wrong tier.
  What it does not say is that the record was read from one abstract line, and
  the tier-2 string it leads with implies a measured difference this particular
  record does not state. Qualification, not replacement.
- **PRO-102, PRO-103** the tier kind is right but neither says the reading was
  from one abstract line, which for this document is the whole of what is
  readable.
- **PRO-119, PRO-120** "method assessment against an experimental
  isoform-interaction dataset" should say whose dataset: two of the four authors
  made it.
- **PRO-105** carries the tier-2 biology string for a record that states the
  collection's size and the assay panel. A descriptive tier would read truer, and
  the note already describes every assay as exogenous.

I could write an honest tier for every record in the block. The only place where
the honest tier is not a method is PRO-101 to PRO-103, where it is "read from the
abstract only". Nothing in this section replaces existing text: the nine written
tiers are for records that have none, and the six comments above are additions.

## Shared anchors

Every pair was tested by byte offset of the stored quote inside the dumped line,
keyed on the individual line label rather than on the `lines:` string. **No pair
overlaps.** All of the following are legitimate multi-finding lines.

| doc and line | records | spans | declared? |
|---|---|---|---|
| `bio_ea2f2a326e66` L41 | PRO-052, PRO-056, **PRO-057** | 213-278, 674-715, 770-832 | **no, on none of the three** |
| `bio_ea2f2a326e66` L24 | **PRO-059, PRO-060** | 1450-1589, 1674-1817 | **no, on neither** |
| `bio_ea2f2a326e66` L28 | **PRO-061, PRO-062**, PRO-305 | 648-685, 696-753, (PRO-305 quotes L147) | **no, and PRO-305 denies it** |
| `PMC8563012` L236 | **PRO-064, PRO-065** | 86-177, 1011-1072 | **no, on neither** |
| `62346183` L1 | PRO-101, PRO-102, PRO-103 | 369-464, 466-537, 590-689 | yes, all three |
| `PMC11014633` L58 | PRO-106, PRO-108, PRO-126, PRO-148 | 286-361, 455-577, 803-950, 2002-2125 | yes, all four name the other three |
| `PMC11014633` L62 | PRO-109, PRO-110 | 717-853, 1367-1447 | yes, both |
| `PMC11014633` L84 | PRO-111, PRO-112 | 23-140, 142-248 | yes, both |
| `PMC11014633` L73 | PRO-113, PRO-114 | PRO-113 quotes L74; PRO-114 679-856 | cross-referenced both ways |
| `PMC5591010` L18 | PRO-116, PRO-117, PRO-118 | 818-965, 1328-1427, 1753-1882 | yes, all three |
| `PMC5591010` L39 | PRO-119, PRO-120 | 2180-2289, 2296-2412 | yes, both |
| `PMC11014633` L35 | PRO-123, PRO-124 | 759-864, 924-1075 | yes, both |
| `PMC11014633` L43 | PRO-129, PRO-130 | 559-691, 0-81 | yes, both |
| `bio_c9befc916cc2` L33 | PRO-133, PRO-134 | 81-226, 228-296 | yes, both |
| `bio_c9befc916cc2` L11 | **PRO-128, PRO-132**, PRO-147 | only PRO-132 quotes this line (73-209) | **PRO-128/PRO-132 undeclared; PRO-147 declares PRO-132, PRO-132 declares nobody** |
| `bio_c9befc916cc2` L34 | PRO-128, PRO-147 | PRO-128 170-266; PRO-147 quotes L24 | **one-sided: PRO-128 declares it, PRO-147 does not** |

Four groups are undeclared on every side — all four are in the PRO-052 to PRO-065
stretch, the same records that carry no tier — plus the PRO-128/PRO-132 pair. Two
further relationships are one-sided.

**The whole of `bio_ea2f2a326e66`, audited per line**, since the coordinator
reports a six-record group on it. Every record in the file that cites this
document: L24 (PRO-059, PRO-060), L28 (PRO-061, PRO-062, PRO-305), L41
(PRO-052, PRO-056, PRO-057), L46 (PRO-058), L51 (PRO-283, PRO-284), L52
(PRO-284), L53 (PRO-284), L63 (PRO-295), L79 (PRO-284), L147 (PRO-305), L168
(PRO-295), **L242 (PRO-053, PRO-054, PRO-055, PRO-291, PRO-292, PRO-293)** and
L243 (PRO-294). **No block-B record is on L242**: that six-record group is three
from block A and three from block F, so the pairs that cross it are invisible to
both of those reviewers and belong to the cross-block matrix pass. The three
groups touching this block are L24, L28 and L41, all reported above.

**One cross-block error to hand on.** PRO-305's note says "Shares document with
PRO-062 but not its line." PRO-305's `lines:` is `L28,L147`, and L28 is exactly
PRO-062's line. The relationship is still legitimate, since PRO-305's quote sits
on L147 and the spans cannot overlap, but the note states the opposite of the
record's own anchor, and a reviewer meeting PRO-305 first would be told there is
nothing to check.

## Two records elsewhere already hold PRO-060's missing qualifier

Prompted by the coordinator's note about this document, I looked at every record
on it, and the two on L51 bear directly on my PRO-060 finding.

**PRO-283** (block F) claims, from L51, that "every Huntington's and every
Parkinson's section examined was positive and two of three Alzheimer's sections
were", with control sections minimal, and tiers it as "isoform-selective
antibody staining in human post-mortem tissue, no perturbation". That is exactly
the qualifier PRO-060 drops when it says the increase "was confirmed in human
post-mortem brain from three different neurodegenerative diseases". So the fix
for PRO-060 is a **cross-reference to PRO-283**, not a new note: the fact is
already recorded, anchored and tiered.

It also means the file holds two records about one human result at two different
strengths, PRO-060 on the abstract line and PRO-283 on the results line, with
nothing on either saying so. A digest that carries PRO-060 and not PRO-283 will
state the stronger version, and the two records sit in different review blocks.

**PRO-284** (block F) settles the caption question I withdrew. Its whole subject
is that the Alzheimer denominator cannot be settled from this source: the text
implies three sections, both human-tissue figure legends give n = 2 AD, and it
records that the immunohistochemistry method at L79 and the immunofluorescence
method at L81 name no donor or section count, and that the supplement was
searched for a donor table and holds none. I had withdrawn "the captions
disagree with the body" because I had not opened L79, L81 or the supplement;
that was the right standard for my own evidence, but the conflict is real and
another record documents it with the lines I had not read. PRO-283 and PRO-284
declare their L51 relationship **on both sides**, which is the pattern the four
undeclared groups above should follow.

## Notes the chapter will need, by `SCHEMA` kind

**Kind 1, a missing fact, anchored and promotable:**

- The ageing and inflammatory-challenge figures behind PRO-059 are a reanalysis
  of Kang *et al.*, J Exp Med 2018 (`bio_ea2f2a326e66` L44, reference entry at
  L161), not this group's measurement.
- The APP/PS1 amyloid model showed no significant change in Rps24c, while the
  tauopathy model rose from 29.3 to 37.0 per cent (same L44). The claim's "rises
  with neurodegeneration" rests on one of two models.
- The AD result behind PRO-060 is two of three sections positive, and the
  authors close by saying further studies are needed to characterise the
  expression pattern (L51, body text, promotable). The per-disease case counts
  are caption-only (L52, L53) and the Methods give none (L66-L67), so those
  belong in `leads`, not in a note.
- The accuracies behind PRO-064, including the 49 per cent immune arm in
  individual 2 and the excluded endothelial compartment (L236).
- The denominator behind PRO-063: 22 of 1,353 genes with computable SpliZ
  scores, one donor (L234).
- The paper's own 91 per cent over 174 isoforms, the counted companion to
  PRO-111's two-thirds (L74), and the 446 alternative isoforms in the collection
  (L76).
- The hub-removal result that closes PRO-121's threefold gap, 6.1 against 5.2
  per cent (L44).
- The criterion behind PRO-136's 505, literature evidence of the protein, usually
  a western blot (L19).
- PRO-065's missing qualifier, which is the whole of its note: L234 states the
  conservation for all three genes, while L245 and L247 say the human
  epithelial-marking RPS24 isoform is at very low levels in both other species.
  PRO-063, PRO-064 and PRO-065 are the three records in this block with no note
  at all, and each of them needs one.
- The Ghadie-Lambourne author overlap in part 1, which is a byline fact on L3 of
  two documents I opened and therefore anchorable. The Yang overlap is anchorable
  only to record metadata, and the step to "one laboratory" is kind 3.
- The reanalysis behind PRO-059: reference 66 is Kang *et al.* (PMC6122978 L3),
  nine Mayo Clinic authors sharing no name with the Magadi byline.

**Kind 2, a rule for the prose, which can never become a claim:** the "do not
convert these counts into percentages" notes on PRO-123, PRO-128 and PRO-147.
These cannot be promoted, and the remedy is inside the claim sentence, which at
present prints the wrong denominator in all three.

**Kind 3, this project's own judgement, to be said in the book's voice or not at
all:** PRO-057's "held deliberately rather than drifting" (the authors say
"suggest strong evolutionary pressure", on an uncited line); PRO-061's
"independent link"; PRO-062's "is the reason a few terminal residues could
plausibly matter"; PRO-121's note calling the dataset gap "the clearest available
instance of the chapter's own warning"; PRO-134's "penalty".

## Things I concluded and then reversed

1. I wrote down that PRO-057's "held deliberately rather than drifting" was the
   project's invention with no source. Reading L59 showed it is the authors'
   own reading — "suggest strong evolutionary pressure to maintain specific
   proportions" — on a line the record does not cite. The defect is a
   mis-anchored and hardened inference, not a fabricated one, and the remedy is
   different: cite L59 and keep the authors' "suggest".
2. I was about to report PRO-105's journal metadata as unverifiable, because its
   note says the journal, year and DOI were read from citing papers' reference
   lists. The corpus holds the published version as abstract-only doc
   `112965468`, which confirms all of it, so there is no metadata defect and the
   note's open question is answerable without Crossref.
3. I flagged PRO-128 and PRO-147 as possible double counting, because PRO-128's
   quoted span on L34 contains the 82,343 figure PRO-147's whole claim rests on.
   The offset run showed PRO-147's quote on neither L11 nor L34, which is not the
   same as showing where it is, so I opened L24: it is there, byte-exact. The
   spans are disjoint and the pair is legitimate. The declaration is still
   one-sided.
4. I started to flag PRO-136 under the year rule, since its claim contains "2008"
   beside `source.year: 2011`. L103 names the 2008 Swissprot release, so the year
   belongs to a database release and not to the work. Not a defect. I also wrote
   that its note's "seventeen years" should be eighteen, then withdrew that too:
   the line gives a year and no month, so neither figure is derivable from it.
5. I wrote that `research/ALLOCATION.md` "lists none" of the chapter's
   preprint-with-journal-DOI sources. Grepping each bibkey showed that is false:
   `kerry2024rps24hypoxia` is in the right list and `magadi2025rps24` is in the
   wrong one. Six of the eight are genuinely absent, which is the finding.
6. I counted nine such sources. One of the nine,
   `navid2026nagnagvariants`, matched only because its journal field holds the
   `RESOLVE_FROM_DOI` placeholder, and its DOI is SSRN. Eight, not nine, and the
   test was a string test on a field rather than a look at a document.
7. I wrote that PRO-060's figure captions "disagree with the body" on the AD
   cohort. The body counts sections and the captions give n; neither line says
   whether the captions count cases or sections, so I withdrew the disagreement
   and left the counts as caption-only, which is the point that matters. **Then
   half-restored it:** PRO-284 is a record whose whole subject is that conflict,
   and it reports the method lines L79 and L81 and the supplement as holding no
   donor count. The conflict is real; my withdrawal was right about my own
   evidence and wrong about the source, and the section above says so. Same
   move on PRO-060's tier: my first draft put "two to three cases" into the tier
   text, taking a number from a caption while this report faults PRO-124 for
   exactly that.
8. My first draft of the PRO-111 finding said L76 "gives the wider denominator
   the two-thirds is taken over". No line says that. L76 gives the size of the
   alternative-isoform set and nothing more, and treating it as the denominator
   would have been the PRO-123 defect committed inside a review of it.
9. Two verdicts moved to `ok` once I made the rule explicit. PRO-109's and
   PRO-101's defects live in notes and tiers, not in their claim sentences, and
   PRO-103, PRO-119 and PRO-120 had the same problem and were already `ok`;
   PRO-101's tier names the right experiment, which is the coordinator's test for
   a wrong tier. Counts in the table reflect the move: 27 `ok`, not 25, and no
   `tier wrong` in this block.
10. PRO-065 was harsher in my first draft, which had the conservation claim
    unsupported. L234 supports it for all three genes; the defect is the missing
    qualifier from L245 and L247, not a missing source.
11. PRO-121's finding said the authors "show the opposite". Softened: the gap is
    explained by uneven domain annotation of hub proteins, which is itself a
    property of the data, so the record's framing is not inverted, it is
    incomplete — and what is missing is the 6.1/5.2 result, the disclaimer, and
    the two concordant measures.
12. PRO-106's finding said the claim "contradicts its own note". Softened to an
    ambiguity, since "already known" can be read as "known from the primary
    screen", which is what the note describes.
13. I reported PRO-060's missing qualifier as a note the chapter needs. It is
    already a record: PRO-283 states the two-of-three Alzheimer result from L51
    with its own tier. The remedy is a cross-reference, not a new note, and the
    finding is better stated as two records describing one human result at two
    strengths across two review blocks.
