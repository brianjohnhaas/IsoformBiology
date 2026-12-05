# Block E review: PRO-232 to PRO-277, `research/11-transcript-to-protein.yml`

Reviewer: block E (46 records, 13 source documents). Read-only on the repository;
no record was edited.

## How this was read

Every cited line was dumped whole to a file in my own scratch subdirectory
(`.../scratchpad/blockE/`) with `paperclip cat --lines N-N` and read from the
file. Nothing was piped through `head`, `cut` or a truncating `sed`. Where a
record's claim rested on a fact I could not find on its cited line, I grepped
the document for the fact before concluding anything, and in every case the
fact was present in the document (twice on an uncited line, noted below) rather
than absent.

Documents: PMC7397870, PMC2367723, PMC13219423, PMC4764583, PMC4965872,
PMC3847777, PMC5995920, PMC8137139, 69159365 (abstract-only),
bio_c51805ef7131 (preprint), PMC6158760, PMC10427651, PMC4697748. All resolved
on the first read; no `/papers/` path failure, no missing document.

**On the dispatch's premise that no record declares a tier.** That is true of a
top-level `tier:` key — no record in this file has one. It is not true of the
content: **all 46 records in block E carry a `tier:` string inside `note:`**, in
the place and the form brief 1 asks for, and 39 of the 46 are already in the
descriptive form this chapter needs rather than one of the three biology
strings. So my job here was to check the tiers against what each source did
rather than to write them from nothing. Two are wrong (PRO-235, PRO-270) and
one is wrong in a way that matters (PRO-232); the rest hold. **No record in
block E lacks a note** — the 39 note-less records of the 316 are all outside
this block.

Arithmetic: checked on every record and essentially clean, as the dispatch
predicted. Not one number was wrong on its cited line. The denominators, the
cell lines, the arms and the P values all sat where the records said. The
defects below are all sentences about the evidence.

## Verdict counts

| verdict | n |
|---|---|
| ok | 39 |
| qualifier lost | 4 |
| scope too wide | 1 |
| tier wrong | 2 |
| number wrong | 0 |
| direction reversed | 0 |
| source metadata wrong | 0 |
| cannot check | 0 |

Separately from the verdicts: **3 shared anchors undeclared on both sides, 1
declared on one side only**, 2 facts stated from lines the record does not
cite, 1 note wrong about the gene its source names, and one cross-block
independence relation that is undeclared on seven of my records.

## Verdict table

| id | verdict | tier | comment |
|---|---|---|---|
| PRO-232 | qualifier lost | overstated | ISL2 was a nuclear/cytosolic ratio shift, and the contrast is wild-type against Kozak-optimised cassette |
| PRO-233 | ok | ok | decile definition, both P values and the out-of-frame null all on L17-L19 |
| PRO-234 | ok | ok | "three amino acids" is on L78, which the record does not cite |
| PRO-235 | tier wrong | descriptive tier needed | claim holds exactly; the tier describes an isoform difference and the experiment is a cap-dependence test |
| PRO-236 | ok | ok | source says cytosolic/nuclear, claim says cytosolic |
| PRO-237 | ok | ok | shares L25 with PRO-238, undeclared on both |
| PRO-238 | ok | ok | shares L25 with PRO-237, undeclared on both; 2,899 and the HeLa limitation both on L53 |
| PRO-239 | ok | ok | 81,079 / 86% (7714/8314) / 8,468 all on L30 |
| PRO-240 | ok | ok | |
| PRO-241 | ok | ok | "two biological replicates" is a methods detail not on L34 |
| PRO-242 | ok | ok | |
| PRO-243 | ok | ok | |
| PRO-244 | ok | ok | |
| PRO-245 | ok | ok | 988/519, -411 to +889, and the three candidate genes on L43-L45 |
| PRO-246 | ok | ok | note names AKR7A2 where L49 names AKR7A1 |
| PRO-247 | ok | ok | the 78 nt and the abolition are both on L52, not only on L18 |
| PRO-248 | ok | ok | |
| PRO-249 | ok | ok | |
| PRO-250 | ok | ok | 569-6,491 is isoforms per feature per set in the source, "pairs" in the claim |
| PRO-251 | ok | ok | |
| PRO-252 | qualifier lost | ok | source says qualitatively similar and flags a RICTOR exception; claim says same ranking |
| PRO-253 | ok | ok | shares L56 with PRO-226, declared on both, spans disjoint |
| PRO-254 | ok | ok | shares L33 with PRO-258, undeclared on both; both claims carry the same 0.74 |
| PRO-255 | ok | ok | |
| PRO-256 | ok | ok | shares L56 with PRO-257, declared on both |
| PRO-257 | qualifier lost | ok | the Mayr and Bartel agreement was at two genes for translation and one of two for stability |
| PRO-258 | ok | ok | shares L33 with PRO-254, undeclared on both |
| PRO-259 | ok | ok | correctly marked as the authors' extrapolation |
| PRO-260 | ok | ok | |
| PRO-261 | ok | ok | -0.48 / -0.31 / -0.19 and the arsenite dose all anchored |
| PRO-262 | ok | ok | note's "strongest available explanation" is bounded by L83 of the same paper |
| PRO-263 | ok | ok | steady-state protein level is on L60, which the record does not cite |
| PRO-264 | scope too wide | ok | "the same deletion": 295 nt in mouse against 1,048 nt in human |
| PRO-265 | ok | ok | abstract-only, correctly declared, whole abstract supports both halves |
| PRO-266 | ok | ok | shares L33 with PRO-267, declared on PRO-267 only |
| PRO-267 | ok | ok | all four fold-changes on L33 of the preprint |
| PRO-268 | ok | ok | the ethanol positive-control caveat in the note is exactly what L35 says |
| PRO-269 | ok | ok | |
| PRO-270 | tier wrong | overstated | claim holds; tier claims a phenotype, the readout here is protein and transcript amount |
| PRO-271 | ok | ok | |
| PRO-272 | qualifier lost | ok | "killed both equally" for three stressors is the complement of the figure, not a stated result |
| PRO-273 | ok | ok | note's bound on the perturbation being viral and global is right and load-bearing |
| PRO-274 | ok | ok | |
| PRO-275 | ok | ok | |
| PRO-276 | ok | ok | |
| PRO-277 | ok | ok | note's "four genes" conflates the construct panel (three) with the knockdown panel (four) |

## Defects

### PRO-264  scope too wide

```
claim says: "mice carrying the same deletion were viable and fertile"
source says: the mouse model is an analogous one, not the same deletion. The
  human allele removes 1,048 nucleotides, 88 per cent of the TP53 3' UTR
  (L57). The mouse founders carry an identical-to-each-other 295-nucleotide
  deletion of Trp53 (L163), and the authors call it "an analogous mouse model"
  of "the non-essential part" of the 3' UTR (L74).
lines read: PMC8137139 L57, L62, L74, L163
```

This is the one defect in the block that would change what the chapter says.
The record's own note has it right — it states the 295 nucleotides and says the
difference "bounds how far the mouse result transfers" — and the claim
contradicts the note. A writer reading only the claim gets a null replicated
with the identical perturbation in a second species, which is a stronger result
than the paper reports. Note that the gates cannot see this: the digest hides
record notes, which is the standing hazard here, and the note is the only place
the correction lives.

### PRO-232  qualifier lost

```
claim says: "Reporters for two of those genes, LIMK1 and ISL2, put the two
  N-terminal forms in different compartments of the cell"
source says: for LIMK1 there is a real localisation difference — products of
  the Kozak-optimised construct sit at cell contacts and the periphery and
  colocalise with F-actin, while wild-type products are evenly cytosolic
  (L40). For ISL2 the authors say localisation was "less affected" and report
  only a decrease in the ratio of nuclear to cytosolic signal on context
  optimisation (L42). The comparison in both cases is a wild-type cassette
  against one whose start codon was placed in a perfect Kozak context (L27),
  not one N-terminal form against the other, and the discussion line the
  record quotes describes the result as "supporting the idea" (L47).
lines read: PMC7397870 L27, L30, L39-L42, L47, L70
```

Two consequences. First, the claim puts a strong result (LIMK1) and a ratio
shift (ISL2) under one verb. Second, **the tier is wrong in its evidence
sentence**: it says "using isoform-restricted constructs", and the constructs
are not isoform-restricted. What makes them near-restricted for these two genes
is a separate finding on L30 — optimal context suppressed downstream initiation
for ISL2 and LIMK1 and for none of the other eight genes tested — which no
record carries. The record's note is otherwise good: it names HEK 293A, which
L70 confirms is where the imaging was done, and it already says the result must
be attributed.

### PRO-257  qualifier lost

```
claim says: "finding qualitative agreement with one human study at two genes"
source says: proximal isoforms were more highly translated for the two Mayr and
  Bartel genes with evident mouse homologues, which the authors call qualitative
  agreement, "although only one of these two genes showed increased stability of
  the proximal isoform" (L56). The agreement is two of two on translation and
  one of two on stability, and this paper's own headline result is about
  stability.
lines read: PMC3847777 L56
```

The dropped half-sentence is the one that bears on the chapter's dispute, since
the disagreement being adjudicated is about stability. See also the independence
finding below, which belongs on this record.

### PRO-272  qualifier lost

```
claim says: "brefeldin A, a calcium ionophore and thapsigargin killed both
  equally"
source says: those three raised the death rate significantly relative to mock
  treatment in control and in the deletion clones; the authors then write "In
  contrast" and report that tunicamycin and kifunensine impaired the viability
  of the deletion clones more than controls (L66). No genotype comparison is
  stated or tested for the first three. The equality is the complement of the
  figure.
lines read: PMC6158760 L65 (legend), L66
```

The record's note calls the three-of-five null "the honest shape of the result
and ... on the same cited line". The shape is honest; the line does not state
it. What the line supports is that the authors report differential vulnerability
for two of five stressors only.

### PRO-252  qualifier lost

```
claim says: "the leader reporters gave the same ranking in all six conditions"
source says: luciferase output from all tested 5' leader reporters was
  "qualitatively similar in all six conditions", with an immediate exception —
  the difference between the two RICTOR leaders is decreased (L47).
lines read: PMC4764583 L46-L49
```

"Same ranking" is a stronger and more specific statement than the source makes,
and the one named exception is lost. The five cell lines and six conditions are
correct (four additional lines plus HEK 293T, plus HEK 293T at 2 h, L46).

### PRO-235  tier wrong

The claim is exactly supported by L83 — eIF4E depletion inhibited most synthesis
from the IRES-deleted control constructs while the upstream frame's translation
continued in both the 121 and 189 contexts — and the note's methodological
detail (validated siRNA, entry-site deletion as the cap-dependent control) is
right. But the tier reads "isoform-specific biochemical or binding difference,
no organismal phenotype", and this record is not about a difference between
isoforms at all: it is a test of how one leader element is itself translated. A
descriptive tier is what brief 1 asks for here. Honest form:
`tier: mechanistic test of how one leader element is translated, in transfected
constructs with a factor knockdown as the perturbation`.

### PRO-270  tier wrong

The claim holds line for line on L58 (approximately 500 bp covering the proximal
signal, deleted in Tsc1-null MEFs, protein down significantly, transcript down
about 20 per cent, heterozygous clones). The tier says "isoform-specific
perturbation with phenotype". The readout on this record is protein and
transcript amount; the phenotype arrives two records later, in PRO-272's
survival assay. As written, the tier credits this record with PRO-272's
evidence. Honest form: `tier: isoform-specific perturbation at the endogenous
locus with protein abundance as the readout, no phenotype on this record`.

## The finding that would most change what the chapter says

**Block E's null and block E's strongest positive come from the same
laboratory, and seven records say nothing about it.**

- PMC8137139 (PRO-262, PRO-263, PRO-264 — the TP53 3' UTR deletion that found
  nothing) is by Sibylle Mitschka and Christine Mayr, Memorial Sloan Kettering
  (L3, L4 of that document).
- PMC4697748 (PRO-274 to PRO-277 — alternative 3' UTRs set where a membrane
  protein ends up) is by Binyamin D. Berkovits and Christine Mayr, same
  institution (L3, L4).
- The relation is anchored inside the corpus rather than inferred: Mitschka and
  Mayr cite Berkovits and Mayr as their own reference 5 (L214) and list it at
  L83 among the works showing that a 3' UTR may still have functions.

Why it matters for the chapter rather than for bookkeeping. These two results
are the chapter's two poles — tails do nothing to abundance at an endogenous
locus, tails decide protein destination — and the reconciliation the chapter
will reach for is PRO-262, the masking result, which is in the same paper as the
null and therefore from the same group as both poles. A chapter that presents
the null and the positive as independent lines of evidence converging on "tails
act on localisation, not on amount" is attributing to two laboratories what one
laboratory has argued. Neither result is in question. The sentence about them is.

**The same defect in the other direction on PRO-257.** Spies 2013 (PRO-254 to
PRO-259) is Spies, Burge and Bartel (PMC3847777 L3). The two earlier reports
PRO-257 says it disagrees with are Mayr and Bartel 2009 (that paper's reference
32, L116) and Sandberg, Neilson, Sarma, Sharp and Burge 2008 (reference 43,
L127). So the study reporting the disagreement shares its second author with one
of them and its third with the other. PRO-257's note names both earlier works
and says the attribution "is an attribution rather than a test" — which is
right — but not that neither earlier study is independent of this one. And the
Mayr of Mayr and Bartel 2009 is the Mayr of PRO-262 to PRO-264 and PRO-274 to
PRO-277, so one person's work sits on three sides of this chapter's central
dispute. **This is the cross-block relation the eighth pass exists for; I report
it because four of the seven records involved are mine.**

## Shared anchors

Computed by locating each record's stored quote inside the dumped line and
comparing byte offsets, keyed on the individual line rather than on the `lines:`
string. Every pair's spans are disjoint, so every pair is legitimate under
SCHEMA; the defect is in the declaring.

| doc | line | records | offsets | overlap | declared |
|---|---|---|---|---|---|
| PMC13219423 | L25 (986 bytes) | PRO-237, PRO-238 | 461-551, 23-167 | no | **neither side** |
| PMC3847777 | L33 (1,311 bytes) | PRO-254, PRO-258 | 367-516, quote is on L57 | no | **neither side** |
| PMC3847777 | L56 (1,313 bytes) | PRO-256, PRO-257 | 1108-1224, 397-522 | no | both |
| PMC4965872 | L56 (3,457 bytes) | PRO-226, PRO-253 | 2383-2465, 841-936 | no | both |
| bio_c51805ef7131 | L33 (1,521 bytes) | PRO-266, PRO-267 | 199-311, 758-874 | no | **PRO-267 only** |

The PRO-254 / PRO-258 pair is worth more than a declaration. PRO-258 cites L33
for a figure it does not quote, and **both claims state the same 0.74
correlation** — PRO-254 reports it as the measurement, PRO-258 reports the
authors' argument that it is what makes their negative result safe. That is two
different findings on disjoint quoted spans, so it is allowed, but a chapter
citing both records for 0.74 would be reading one measurement as two. Undeclared
on both sides, a reviewer meeting either one first cannot tell.

## Facts stated from lines the record does not cite

Both hold; both were found by grepping the document rather than by assuming
absence.

- **PRO-234** states the upstream frame encodes three amino acids. That is on
  L78 ("the encoded tripeptide"); the record cites L77 and L80.
- **PRO-263** states p53 protein level was unchanged. Steady-state protein level
  is on L60; the record cites L57, L58 and L66, which carry the mRNA level, the
  half-life and the azidohomoalanine synthesis measurement.

## One note that is wrong about its source

**PRO-246**, note: "The same paper notes at L49 that AKR7A2 and ALDH9A1 lack the
TISU elements". L49 names **AKR7A1**, not AKR7A2. Given the paper's subject this
is almost certainly the paper's own slip, and the rest of L49 is about AKR7A2 —
but a note is a question to take to the paper and not a fact to transcribe, and
as it stands the note asserts a gene the line does not name. The TISU point
itself is real and is on L49.

## Notes the prose will need, with their SCHEMA kind

1. **Kind 1, promotable, PMC8137139 L83.** The authors' own bound on the null:
   they state they cannot fully exclude 3' UTR-dependent regulation in select
   cell types or under specific conditions. This is in the paper, anchorable, and
   missing from PRO-263 and PRO-264, whose notes argue the opposite way (that a
   null at one gene bounds the general claim). Belongs on PRO-263.
2. **Kind 1, promotable, PMC8137139 L83.** The same line names an independent
   study (Zhao et al. 2017) that deleted endogenous 3' UTR sequence in several
   cytokine genes and also found reporter-against-endogenous discrepancies.
   PRO-262's note calls itself "the strongest available explanation" for that
   discrepancy, which is kind 3 — this project's judgement — and L83 shows the
   authors themselves point at a second case. The Zhao paper was not opened and
   belongs in `leads`.
3. **Kind 1, promotable, PMC7397870 L30.** Placing the annotated start codon in
   an optimal Kozak context suppressed downstream initiation for ISL2 and LIMK1
   only, of ten genes tested, and for CMPK1 downstream initiation stayed
   predominant even then. This is the fact that makes PRO-232's imaging
   interpretable and it bounds any chapter sentence that treats context strength
   as sufficient to pick a start codon.
4. **Kind 2, a rule, so unpromotable, PRO-272.** No chapter sentence should
   state that the other three stressors affected both genotypes equally. What
   the claim needs instead is to name what was measured: differential
   vulnerability was reported for tunicamycin and kifunensine, two of five
   stressors tested.
5. **Kind 1, bio_c51805ef7131 L35.** The ethanol arm's timepoints are stated as
   3 or 24 hours and the BCL2 response is then reported "after 4 hours of
   ethanol treatment". A discrepancy in the source itself; no chapter sentence
   should give a timepoint for that control.
6. **Kind 3, this project's judgement, so it must be in the book's own voice or
   not written.** The Mayr and the Burge/Bartel byline relations above. The
   documents support the author lists; "these are not independent" is this
   project's reading and cannot be promoted behind a citation.

## Preprints

27 per cent of the chapter, but only one source in block E: `bio_c51805ef7131`,
whose corpus `meta.json` gives `source: biorxiv` and `doi
10.1101/2024.09.13.612749`. All four records on it (PRO-266 to PRO-269) carry
`preprint: true`, carry the journal DOI `10.1038/s41598-025-07569-3` in
`source.doi`, and **say so in the note** ("Read as a preprint; a journal version
exists"). That is the case the gates cannot see, handled correctly on all four.
No other block E source is a preprint: the remaining eleven resolve as
`source: pmc` with journal and year matching the record exactly, and doc
`69159365` is an abstract-only PubMed record correctly declared
`abstract_only` with a title-derived bibkey.

**But the file's own re-check list points at the wrong records.** The `leads`
entry that exists for this case reads: "Five records (PRO-268 to PRO-272) and
their numbers, including the 1.24-fold, 2.62-fold, 1.18-fold and 1.32-fold
interleukin 6 figures and the 11-of-14 acute-phase count, were read from the
bioRxiv preprint bio_c51805ef7131." The records read from that preprint are
**PRO-266 to PRO-269**. PRO-270, PRO-271 and PRO-272 are from PMC6158760, a
peer-reviewed Nucleic Acids Research paper, and PRO-266 and PRO-267 — the two
that actually carry the four fold-change figures — are outside the range the
lead names. Anyone who works that range will re-check three records against a
journal version that does not exist for them and leave the fold-changes
unchecked. The numbers are named in the lead, which is what saves it, but the
ids are wrong.

## Source metadata

Journal and year verified against `meta.json` for all eleven PMC documents and
the abstract-only record: every one matches the record. No claim sentence in
block E contains a year at all, so no claim can disagree with `source.year`.

One flag, which I did **not** score as `source metadata wrong` because the
recorded byline faithfully reproduces the document. PRO-266 to PRO-269 record
the first author as "Jiamutai, F. N. U.". The preprint's byline (L2) and its
`meta.json` both read "FNU Jiamutai", where FNU is a registry placeholder for an
unknown given name; `metadata_source: crossref` has turned the placeholder into
three initials. The project's own provenance lead anticipated exactly this and
asked for `RESOLVE_FROM_DOI` rather than an invented initial; the resolver has
since filled the field with the placeholder instead. It will print in
`references.bib` as initials that look like a name and are not one.

## Smaller things, for completeness

- **PRO-236** says the native AKR7A2 leader produced "a mitochondrial and a
  cytosolic protein"; L19 says mitochondrial and cytosolic/nuclear, and PRO-240
  does say "cytosol and nucleus" for the other gene. Not a defect, but the two
  records describe the same destination differently.
- **PRO-250** gives "sets of between 569 and 6,491 same-gene isoform pairs per
  feature". L30 says the number of gene-linked isoforms per feature per set
  varies between 569 and 6,491. For a one-to-one pairing these are the same
  quantity; for a gene contributing two isoforms to one set they are not. The
  source does not say which, so the claim's "pairs" is the record's reading.
- **PRO-241** notes two biological replicates; that is not on L34 and reads as a
  methods figure. **PRO-252** notes three technical and three biological
  replicates per condition, which is on L48, a figure legend. Both are in notes
  rather than claims, so neither builds a claim on a caption, but SCHEMA's rule
  about captions applies to the second if it is ever promoted.
- **PRO-277** notes "isoform-restricted constructs for four genes". L12 reports
  GFP-TM long/short constructs for CD44, ITGA1 and TNFRSF13C; the fourth gene in
  that paragraph, TSPAN13, has only one 3' UTR isoform and appears only in the
  HuR-knockdown arm. The claim itself names the three correctly.
- **PRO-273**'s note is the model of what this chapter needs: it states what was
  held constant (lung viral loads did not differ), says the perturbation is of
  the virus and therefore global rather than gene-by-gene, and quotes the
  authors' own admission at L55 that the molecular link is unclear. All three
  check out.

## What I concluded and then reversed

Four, all caught by re-reading rather than by any gate.

1. **PRO-232, nearly reported as a worse defect than it is.** My first reading of
   L39-L42 was that no construct makes one N-terminal form alone, so the
   localisation contrast was mixture against mixture and the record's whole
   design description was wrong. Then I read L30, which says optimal context did
   suppress downstream initiation **for ISL2 and LIMK1** and for none of the
   other eight genes — so for these two genes the optimised arm is close to pure
   long form. I narrowed the finding to the ISL2 qualifier and the tier's
   "isoform-restricted" wording, which is what the lines support.
2. **PRO-250, reported as `number wrong` in my first pass.** I had the source
   counting isoforms per set and the claim counting pairs, and called it a
   denominator error. On re-reading, a one-to-one pairing makes the two counts
   the same number, so the claim is defensible and the source is the ambiguous
   one. Downgraded to a wording note.
3. **PRO-255, the same suspicion, also dropped.** I suspected "4,298 tandem
   pairs" misread "n = 4298 tandem UTR isoforms" on L49. A binomial test on
   proximal against distal is per gene, so the pair reading is the right one.
4. **The tiers.** I began by taking the dispatch's "zero tiers declared on any of
   them" to mean I had 46 tiers to write from scratch. All 46 already carry one
   inside `note:`. I checked them against what each source did instead, which is
   how PRO-235 and PRO-270 surfaced. The dispatch's statement is true of the
   top-level key and not of the content, and a reviewer who had written 46 fresh
   tiers would have overwritten 44 good ones.

## Tiers I could not write honestly

None — but with one boundary worth stating. For PRO-241 and PRO-252 the tier
asserts replicate structure (two biological replicates; three technical and
three biological per condition) that is not on the cited results line. The first
I could not verify anywhere in the lines I opened and it reads as a methods
detail; the second is on a figure legend. I left both tiers standing because
what they say about the *kind* of evidence is right, and I flag the replicate
numbers rather than the tier. Everything else in block E I could check against
what the source did.
