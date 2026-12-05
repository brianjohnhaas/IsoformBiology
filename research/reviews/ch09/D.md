# Records review, chapter 9, block CAT-221 to CAT-279

Reviewer brief 2. 59 records (there is no CAT-280). Every cited line was opened
with `paperclip cat` on `<doc>/content.lines` at a line range and read whole; no
read was piped through `cut`. 15 source documents.

Documents opened: `175536821` (L1), `bio_68a8e7ff6c37` (L23, L31, L33, L34, L47,
L51), `bio_ad940b766ccc` (L47, L112, L113), `PMC9858503` (L54, L103, L106, L113,
L115, L117, L119, L121, L139), `bio_aea6cd7b211e` (L5, L6, L7, L12, L16, L21,
L24, L39, L41, L58), `PMC11610457` (L15, L52, L53, L54), `PMC11863200` (L26,
L28, L29, L32, L33, L35, L37, L42, L43, L51, L52, L84, L109), `PMC8609283` (L25,
L27, L52, L61, L62, L156), `PMC9561881` (L6, L23, L36, L39, L56-L71, L74, L75,
L76, L84, L85, L86), `PMC8769553` (L16, L19, L20, L22, L24), `PMC12675792` (L19,
L21, L23, L30, L31, L42, L43), `PMC13041807` (L13, L28, L30), `PMC12047247`
(L31), `36062498` (L1), `bio_e9108681b8df` (L1), plus `PMC7768885` (L12, L39,
L40, L41, L42, L97) which is a published version this block treats as absent.

## Verdict table

| id | verdict |
|---|---|
| CAT-221 | ok |
| CAT-222 | ok |
| CAT-223 | ok |
| CAT-224 | ok |
| CAT-225 | ok |
| CAT-226 | ok |
| CAT-227 | ok |
| CAT-228 | qualifier lost |
| CAT-229 | ok |
| CAT-230 | scope too wide |
| CAT-231 | ok |
| CAT-232 | ok |
| CAT-233 | ok |
| CAT-234 | ok |
| CAT-235 | qualifier lost |
| CAT-236 | ok |
| CAT-237 | ok |
| CAT-238 | ok |
| CAT-239 | ok |
| CAT-240 | ok |
| CAT-241 | ok |
| CAT-242 | qualifier lost |
| CAT-243 | ok |
| CAT-244 | ok |
| CAT-245 | ok |
| CAT-246 | ok |
| CAT-247 | ok |
| CAT-248 | ok |
| CAT-249 | ok |
| CAT-250 | ok |
| CAT-251 | ok |
| CAT-252 | ok |
| CAT-253 | ok |
| CAT-254 | scope too wide (defect is in `note:`, not `claim:`) |
| CAT-255 | ok |
| CAT-256 | ok |
| CAT-257 | ok |
| CAT-258 | ok |
| CAT-259 | ok |
| CAT-260 | qualifier lost |
| CAT-261 | ok |
| CAT-262 | ok |
| CAT-263 | ok |
| CAT-264 | ok |
| CAT-265 | ok |
| CAT-266 | ok |
| CAT-267 | ok |
| CAT-268 | ok |
| CAT-269 | ok |
| CAT-270 | ok |
| CAT-271 | qualifier lost |
| CAT-272 | ok |
| CAT-273 | ok |
| CAT-274 | ok |
| CAT-275 | ok |
| CAT-276 | ok |
| CAT-277 | ok |
| CAT-278 | source metadata wrong |
| CAT-279 | ok |

51 ok, 8 defects. No record in the block is `cannot check`: every cited line
still holds what the record rests on, including the two abstract-only ones.

## Detail blocks

```
CAT-278  source metadata wrong
  claim says: "The GM12878 native-RNA Nanopore catalogue that other long-read
    studies compare themselves against reports 78,199 high-confidence isoforms"
  note says: "the published version is cited elsewhere as Nat. Methods 16,
    1297-1305 (2019) but was not found in the corpus by doi lookup"
  source says: the published version IS in the corpus, as PMC7768885, full text,
    doi 10.1038/s41592-019-0617-2, Nature Methods 2019. Found with
    `sql "SELECT ... FROM documents WHERE title ILIKE '%native RNA sequencing of
    a human poly%'"` after `grep --source abstracts` on the title returned only
    the preprint, a protocol paper and an author correction. The failed doi
    lookup recorded in the note is the quirk brief 1 warns about, not an absence.
    The published paper does not contain the string 78,199 anywhere
    (`grep -c "78,199"` on its `content.lines`: no matches). The published
    abstract replaces the figure in the same sentence position: L12 reads "We
    combined these long nanopore reads with higher accuracy short-reads and
    annotated GM12878 promoter regions, to identify 33,984 plausible RNA
    isoforms", where the preprint abstract (36062498 L1) reads "A total of 78,199
    high-confidence isoforms were identified by combining long nanopore reads
    with short higher accuracy Illumina reads". The count fell by more than half
    and the label moved from "high-confidence" to "plausible". The same abstract
    also revises the read statistics, giving a median length of 771 bases and
    thirty MinION flow cells at six institutions where the preprint gave an
    aligned N50 of 1,294. In the body, the isoform sets are FLAIR-sensitive and
    FLAIR-stringent (L39) and the one analysed is the FLAIR-stringent set of
    "33,984 isoforms representing 10,793 genes", of which 52.6 per cent had an
    intron chain unannotated in GENCODE (L40).
    So this is the same preprint-to-journal problem CAT-221 found for the GTEx
    dataset, in the other anchor catalogue of the same comparison, and this time
    the published figure is available as full text rather than only as an
    abstract. The record also carries the preprint doi and `journal: bioRxiv`
    where a journal version exists, against SCHEMA.md's rule to record the
    journal DOI in `source.doi`.
    Two further consequences. (a) The note's inference is wrong: it says the
    GTEx survey's 33,984 is "a fraction of a subset that the GTEx authors
    selected, not of this catalogue". 33,984 is this paper's own published
    stringent isoform set, so CAT-227's 46 per cent is a fraction of the
    published catalogue, which makes CAT-227 stronger rather than weaker.
    (b) `authors` and `journal` need not stay RESOLVE_FROM_DOI-derived: the
    title-derived bibkey `nanoporenativepolya2018` was chosen because the
    abstract-only meta.json carries no author list, and PMC7768885 does.
  lines read: 36062498 L1; PMC7768885 L12, L39, L40, L41, L42
```

```
CAT-230  scope too wide
  claim says: "the paper does not state which annotation release was supplied to
    the discovery run, naming GENCODE v34 only for the comparison of transcript
    lengths"
  source says: the first half holds -- the ESPRESSO run over the 30 tissues
    (L106) names no annotation, and GENCODE appears nowhere in that line. The
    word "only" does not hold. GENCODE v34 is also named in the methods as the
    annotation supplied to three other runs: StringTie2 on human alignments
    ("GENCODE v34 annotations were provided when processing long-read alignments
    to the GRCh37/hg19 reference genome", L115), FLAMES ("GENCODE v34
    annotations were provided when processing reads derived from human samples",
    L117), and NanoSim training against "annotated transcripts from GENCODE v34"
    (L121). The record's own `note:` states exactly this, so the claim
    contradicts its own note. A reader who checks the paper will find v34 named
    four times, and the defensible sentence is the narrow one: the release behind
    this catalogue's novel count is not stated.
  lines read: PMC9858503 L54, L106, L115, L117, L121, L139
```

```
CAT-271  qualifier lost
  claim says: "found a median of 361 more transcripts per haplotype and sample,
    0.83 per cent, and 496 more splice junctions, 0.55 per cent, rising to 607
    more, 3.6 per cent, when only transcripts with novel splicing are counted"
  source says: the three numbers are right but the last one is not the same unit
    as the first two, and "rising to" asserts that it is. L42: "we always detect
    more transcripts per haplotype and sample than using GRCh38 (median of 361
    [0.83%] more transcripts and 496 more splice junctions [0.55%])", then "we
    discover a median of 607 (3.6%) more novel transcripts per sample using the
    union of the two personalized-GRCh38 assemblies per sample compared to
    GRCh38". So 361 is per haplotype per sample and 607 is per sample over the
    union of both haplotypes. Two things changed between the figures, the
    restriction to novel splicing and the pooling of haplotypes, and the claim
    attributes the whole increase to the first.
  lines read: PMC12675792 L42
```

```
CAT-260  qualifier lost
  claim says: "recovered more than 89 per cent of the novel transcripts an
    earlier PacBio chicken study had reported, and over 80 per cent of its own
    long non-coding RNA transcripts matched a short-read catalogue built from 364
    chicken transcriptomes"
  source says: both agreements are "completely or partially matched", and the
    claim drops "partially" from both. L84: "we found over 80% of them completely
    or partially matched" for the Jehl lncRNA comparison, and L76 for the Thomas
    comparison: "when comparing their available novel transcripts with our
    annotation, we found 89% of them completely or partially matched. There are
    still 1,000 transcripts categorized as 'novel loci'". The ">89%" wording the
    quote slices is the discussion's restatement at L84. In a chapter arguing
    about how much of one catalogue reappears in another, a partial match is a
    much weaker event than recovery, and these are the block's only two
    cross-catalogue agreement figures that are not exact-structure matches.
    The rest of the record holds: Thomas et al. 2014 is PacBio (L76), and Jehl
    et al. 2020 used "364 chicken short-read transcriptomes derived from 25
    tissues" (L84). The note's record of the paper contradicting itself on the
    lncRNA figure (over 80 per cent at L84, about 83 per cent at L76) is correct.
  lines read: PMC9561881 L76, L84
```

```
CAT-235  qualifier lost
  claim says: "so the measured cross-donor reproducibility of the novel classes
    is inflated by the rule that selected them"
  source says: those authors hedge it twice. L21: "Because 1,405 novel isoforms
    were rescued partly based on detection in at least two samples, this
    criterion may have modestly increased their reproducibility rates." "May
    have modestly increased" is weaker than "is inflated", and the record is
    cited precisely as a statement about the evidence, which is where this
    chapter's reviewers have found the defects. The count, the rule and the
    attribution are all right.
  lines read: bio_aea6cd7b211e L21
```

```
CAT-228  qualifier lost
  claim says: "55.5 per cent ... which the authors offer as the reason those
    transcripts are missing from annotation"
  source says: L34 reads "Highly-expressed novel transcripts were tissue-
    specific, with 55.5% expressed in a single tissue at >1 TPM ( Figure 2D ).
    This may explain their absence in existing annotations". The authors offer it
    as a possible explanation, not as the reason, and the record's wording lets a
    writer put the causal version in the book's own voice. The number, the
    threshold and the nine-tissue cohort all check out against L34.
  lines read: bio_68a8e7ff6c37 L34
```

```
CAT-242  qualifier lost  (minor, but it is a denominator)
  claim says: "Run on the same 54,185-transcript renal carcinoma assembly,
    GffCompare put 28.32 per cent of models in its exact-intron-chain-match
    class and 40.58 per cent in its novel-multi-exon class"
  source says: the two percentages and the eight-point gap are right, but the
    GffCompare percentages are not taken on 54,185. L53 gives counts beside each
    share -- 40.58 per cent at n = 21,635 and 28.32 per cent at n = 15,099 --
    which both imply a denominator of about 53,315, while the SQANTI3 36.5 per
    cent at L52 is explicitly "n = 19,722 out of a total 54,185". The paper
    describes both as classifications of the StringTie2 assembly and never
    reconciles the 870-model difference. The claim's "the same 54,185-transcript
    assembly" invites a chapter sentence that multiplies 28.32 per cent by
    54,185 and prints 15,345 for a figure the paper gives as 15,099.
  lines read: PMC11610457 L52, L53
```

```
CAT-254  scope too wide -- in `note:`, not in `claim:`
  claim says: (the claim is sound; 6,417 [53.78%] of the 11,913 novel Iso-Seq
    transcripts also detected by ONT at 40.7 M reads on a subset of the same
    samples, L62, verified)
  note says: "The same line reports that more than half the isoforms robustly
    detected by Iso-Seq could not be recapitulated from matched short-read
    assembly."
  source says: that sentence on L62 is about mouse. The line opens "Using our
    Iso-Seq data as a scaffold, we generated a reference-guided transcriptome
    assembly from our mouse cortex RNA-seq data using Stringtie", and the whole
    comparison that follows, ending in "more than 50% of isoforms robustly
    detected using Iso-Seq could not be readily recapitulated using standard
    RNA-seq", is that mouse assembly. The human short-read data in this paper is
    n = 3 (L25) and is used for junction support (L61, CAT-255) and for
    expression correlation, not for an assembly comparison. A note that loses the
    species is exactly the kind that has been wrong on this project before, and
    this one sits next to a human figure in the same record.
  lines read: PMC8609283 L25, L61, L62
```

## Minor observations on records verdicted ok

None of these changes a verdict; each is something a writer could turn into a
defect if the record is read quickly.

- **CAT-221** -- the abstract says "88 samples"; the claim says "88 Oxford
  Nanopore libraries". Also the `note:` still says "Authors and journal left as
  RESOLVE_FROM_DOI because the abstract-only meta.json carries neither", but the
  record now carries a full Glinos author string, `journal: Nature` and
  `metadata_source: crossref`. The note is stale, not wrong about the meta.json
  (`175536821/meta.json` indeed has no authors and no journal).
- **CAT-224** -- L112 applies the A-content rule to reads ("for reads that had
  fewer than 50% A nucleotides in the last 20 bp of the 3' end"), while the claim
  applies it to models, and "more than half adenine" excludes exactly 50 per
  cent where the source's rule keeps "fewer than 50%".
- **CAT-239** -- "Disease fold changes" is specifically DCM versus non-failing
  (L58, "transcript-level DCM-versus-NFH log2FC values"); the claim does not name
  the contrast.
- **CAT-244** -- the anchor is `L26,L29,L43` and L43 is a figure caption ("Fig. 3:
  Medically relevant genes with new high-confidence RNA isoforms..."). Nothing in
  the claim needs it, and the Ensembl v107 release the note draws from it is
  available in body prose instead, at L84 ("We ran bambu using Ensembl v.07", the
  paper's own typo) and L109 ("all transcripts contained in Ensembl v.107").
  Given this project's own practice of refusing figure-legend sourcing, L43
  should probably not be in the anchor.
- **CAT-248** -- the claim's "the pipeline, not the biology, is the main driver"
  is tighter than L35, which concludes "the primary driver of these differences
  is the discovery tool employed" but also says both annotation and read depth
  were important factors, and ends by attributing GTEx-only discoveries to
  "tissue-specific isoforms that do not occur in the brain", i.e. to biology.
- **CAT-252** -- the note says a more complex annotation "degrades
  quantification"; L28 says "the increasing complexity of annotations can impact
  quantification".
- **CAT-255** -- the 99.4 per cent is support for all unique human junctions,
  while the 53.78 per cent it is contrasted with is for novel transcripts only,
  so the two units differ in novelty as well as in granularity. The claim does
  say "junctions" against "whole novel transcript models", so this is a reading
  risk rather than an error. The human short-read comparison data is n = 3 (L25).
- **CAT-257** -- GffCompare class `e` is described in the claim as "single-exon
  fragments inside introns"; the table row (L63) reads "single exon transfrag
  partilly covering an intron, possible pre-mRNA fragment" [sic]. Fully
  intron-contained models are class `i` (L67), which this catalogue keeps as
  novel loci. The artefact-class arithmetic in the note is right: e + s + p =
  1,138 + 3,479 + 1,695 = 6,312.
- **CAT-264** -- "support for at least one of their ends" reads ATAC-seq as end
  evidence; L24 says the three assays are ATAC-seq, CAGE and 3'-seq and that
  isoforms are "validated by genomics (ATAC-seq) and/or transcriptomics (CAGE,
  3'-seq)", without saying the ATAC support is at an end.
- **CAT-265** -- "CapTrap enrichment for capped and polyadenylated molecules":
  L19 says only "We used CapTrap to enrich our samples for complete molecules".
  The cap-and-polyA detail is true of the method but is not on the cited line.
- **CAT-275** -- the note says both figures are "Scored by GffCompare exact
  intron-chain match". L30 states the class code "=" only for the 61,458
  GENCODE/RefSeq intersection; it does not say how the 77.92 and 70.88 per cent
  re-identification rates in the Isopedia catalogue were matched.

## The five assertions in `research/reviews/notes-ch09.md`, checked

**1. "The published version of the chapter's anchor dataset carries a different
number from the preprint." HOLDS, verified at both ends.**
`175536821` L1, the Nature 2022 abstract (meta.json: doi
10.1038/s41586-022-05035-y, pmid 35922509, pmcid PMC10337767, pub_year 2022):
"We identified just over 70,000 novel transcripts for annotated genes, and
validated the protein expression of 10% of novel transcripts." The preprint
`bio_68a8e7ff6c37` L23: "We identified just under 100,000 new transcripts for
annotated genes, and validated the protein expression of a similar proportion of
novel and annotated transcripts", and L51 gives the exact 98,372. Both halves of
the note hold, including the protein-validation change. The published full text
is genuinely not held: `documents` has only the bioRxiv record for that title,
and `/papers/PMC10337767/content.lines` does not read.

**2. "A novelty range in the chapter is a corner-to-corner read of a grid mixing
platform with reference." HOLDS exactly.**
`PMC13041807` L28 gives all six cells: against GENCODE V49, 26.7 / 45.54 / 45.54
per cent for PacBio / ONT / Illumina; against RefSeq Release 110, 42.86 / 51.55 /
50.51 per cent. The minimum is PacBio against GENCODE and the maximum is ONT
against RefSeq, which rounds to the existing CAT-032's "roughly 27-52 per cent".
CAT-032's own audit quote is the Isopedia 1.98 / 2.46 / 4.84 per cent span, so
the 27-52 half of that claim is anchored on the same line but on text CAT-273 now
quotes, and nothing in CAT-032 tells a writer that its range crosses two axes.
CAT-273's own claim and note state the grid correctly.

**3. "Two reference annotations agree on a much smaller fraction than either's
own novelty figure implies." HOLDS.**
`PMC13041807` L30: GENCODE and RefSeq hold 280,000 and 201,189 transcript
records, "61,458 transcripts to be identical between the two resources (class
code '=', GFFCompare), representing 21.95% of GENCODE and 30.55% of RefSeq", and
"77.92% (218,167) of GENCODE-derived transcripts and 70.88% (142,601) of
RefSeq-derived transcripts" are re-observed in 1,007 long-read datasets. So the
two references share 22 to 31 per cent of their own content while a single
sample's novel fraction against either is 26.7 to 51.55 per cent: the references
disagree with each other by more than any one catalogue is novel against either
of them. CAT-275 carries this correctly. One caveat, above: L30 names the exact
match criterion for the 61,458 only.

**4. "One contrast presented as between laboratories is within one laboratory
with five shared authors." HOLDS, and it is exactly five.**
`PMC9561881/meta.json` (chicken): Dailu Guan; Michelle M. Halstead; Alma D.
Islas-Trejo; Daniel E. Goszczynski; Hans H. Cheng; Pablo J. Ross; Huaijun Zhou.
`PMC8173071/meta.json` (bovine, the source of the existing CAT-049): Michelle M.
Halstead; Alma Islas-Trejo; Daniel E. Goszczynski; Juan F. Medrano; Huaijun Zhou;
Pablo J. Ross. Shared: Halstead, Islas-Trejo, Goszczynski, Ross, Zhou. Five, as
CAT-256's and CAT-258's notes already state. Two things a writer needs that the
records have right: the chicken paper itself calls the bovine work "a parallel
effort in cattle" at L85 and does not disclose the overlap there; and the second
half of the note holds too -- L85's bovine figures are "6% of the predicted
transcripts did not match to a reference gene" and "21% in cattle" exact matches,
which are novel loci and exact matches, whereas CAT-049's 61 per cent is novel
isoforms of known genes. The 21 per cent agrees between the two papers; the 6 and
the 61 are different quantities and must not be set side by side.

**5. "Seven records in this range share a `(doc_id, lines)` anchor with a
sibling, and one shares an anchor with an existing record." PARTLY HOLDS; the
inventory is wrong in both directions.**
Computed over all 318 records in the file, the shared anchors touching this block
are ten, not eight:

| anchor | records |
|---|---|
| `bio_aea6cd7b211e` L21 | CAT-234, CAT-235 |
| `PMC11863200` L33 | CAT-246, CAT-247 |
| `PMC11863200` L35 | CAT-248, CAT-249 |
| `PMC12675792` L21 | CAT-266, CAT-267 |
| `PMC13041807` L28 | CAT-273, CAT-274, **and the existing CAT-032** |
| `175536821` L1 | CAT-221, CAT-223 (abstract-only; SCHEMA permits this one outright) |
| `bio_68a8e7ff6c37` L31 | CAT-227 and the existing **CAT-039** |
| `PMC12675792` L21,L23 | CAT-268 and the existing **CAT-043** |
| `PMC12675792` L31 | CAT-270 and the existing **CAT-044** |
| `PMC9858503` L54 / L54,L106 | CAT-231 and CAT-230 (overlapping, not identical) |

So: twelve records in six same-block pairs, not seven records; and four cases of
sharing with a pre-existing record, not one. I checked each pair against the
thing SCHEMA.md says the rule cares about -- non-overlapping quotes and different
findings -- and in all ten cases the quotes do not overlap and the findings
differ. The borderline ones for the project to rule on:

- `PMC13041807` L28 now carries **three** records, and the part of CAT-032 that
  a chapter would actually quote (27-52 per cent) is on the span CAT-273 quotes.
- CAT-268 against the existing CAT-043 is the weakest pair, because 41,297
  appears in both claims. CAT-268 adds the 73.5 per cent, the release and the 731
  intergenic models, so it is an elaboration rather than a second count, but it
  is not two independent findings either.
- CAT-230 against CAT-231 is not caught by an exact-anchor check at all, since
  one is `L54,L106` and the other `L54`.

The substantive point the research agent flagged is right and I will not decide
it: these are long full-text paragraph lines, so the SCHEMA exception as written
("the document is one line", abstract-only) does not literally cover any of them
except CAT-221/CAT-223. Either the exception needs extending to documents whose
`content.lines` is one paragraph per line, or these pairs need merging.

## Two further cross-cutting findings

**The "metadata conflict to reconcile at merge" in notes-ch09 no longer exists.**
That section says CAT-038 and CAT-039 "still carry the preprint doi" under
bibkey `glinos2021transcriptome`, and that the existing Isopedia records CAT-031
to CAT-033 do not set `preprint: true`. Neither is true of the file as it stands:
CAT-038 and CAT-039 both carry `doi: 10.1038/s41586-022-05035-y` with
`preprint: true`, matching CAT-221 and CAT-222; and CAT-031 and CAT-033 both
carry `preprint: true`. Nothing needs reconciling, and a merge step chasing it
will not find it.

**CAT-038's claim text contains a statement about the corpus that CAT-221
disproves.** Outside my block, but it is the same sentence pair: CAT-038's
`claim` ends "Figures here are from the preprint; the journal version was not
available in the corpus." The journal version is in the corpus as abstract-only
record `175536821`, which is how CAT-221 exists. A claim field is citable text,
so this one would reach the book as a false statement about the evidence.

**The ENCODE4 negative holds, scoped.** `sql ... WHERE title ILIKE '%long-read
RNA-seq collection%' OR title ILIKE '%classes of transcript structure
diversity%'` returns only two rows, the bioRxiv record `ad940b76-...` and
`PMC10245583`, both with doi 10.1101/2023.05.15.540865 and `journal_title`
bioRxiv. So no journal version is held under that title, and CAT-224 to CAT-226
are correctly cited as preprint. Note for whoever maintains the file that the
preprint exists twice in the corpus, once as `bio_ad940b766ccc` and once as
`PMC10245583`; this block cites the first throughout, which is consistent.

## Mechanical checks over the block

- Every record carries a `tier:` string in `note:`, and all 59 are descriptive
  tiers of the kind brief 1 requires for a methods or annotation chapter
  ("catalogue composition as stated by its authors", "practitioners' own
  statement of a limitation", "method assessment against known ground truth" for
  the spike-in record CAT-267, and so on). I found no record forcing one of the
  three biology tier strings, and no tier that misdescribes what was done.
- No audit quote in the block exceeds 25 words.
- `confidence: medium` appears on exactly three records, CAT-221, CAT-223 and
  CAT-278, all three abstract-only. Appropriate.
- `preprint: true` is set on every record whose cited lines are a preprint's
  (CAT-222, CAT-224-CAT-226, CAT-227-CAT-229, CAT-232-CAT-240, CAT-273-CAT-276,
  CAT-278, CAT-279) and absent from every record read from a published PMC or
  abstract-only version. The one problem is CAT-278's `doi`/`journal`, reported
  above.
