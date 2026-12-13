# Close reading of `chapters/13-accounting.qmd` and `chapters/99-glossary.qmd`

2026-12-12, second reader. Written incrementally; sections below are filled as
the work proceeds. Papers were not opened. Every check is prose against claim
records (`claim` fields only; notes and leads were read but not relied on).

## State on arrival

- Chapter 13 has 24 table rows, not the 22 the first review
  (`research/reviews/ch13/prose/HANDBACK.md`) checked. Two rows were added after
  that review (`alasoo2019promoter` 11 to 25 per cent, tally table;
  `gonzalezporta2013dominanttranscript` almost 80 per cent, deflationary table).
  Every sentence in the chapter that counts rows was written for 22 rows and was
  rechecked here against 24.
- Gates on arrival: style ok (54 sentences, mean 18.5; 82, mean 16.2),
  `check_accounting.py` 24 rows / 18 verified / 6 unverifiable / 0 mismatches,
  citations ok, xrefs 0 issues.


## Gates on leaving

- `check_style.py`: `13-accounting.qmd` ok, 66 sentences, mean 17.9;
  `99-glossary.qmd` ok, 94 sentences, mean 16.0.
- `check_overlap.py` on the two files: no 8-word overlap with any recorded
  quote. I also read the audit quote of every record behind a new or changed
  sentence, and reworded or dropped three sentences that sat too near one
  (noted in the glossary table).
- `check_accounting.py`: 24 rows, **20 verified, 4 unverifiable**, 0 mismatches
  (was 18 / 6; two worded cells now carry their digits).
- `check_citations.py`: both files ok. `check_xrefs.py`: 0 issues.
- Nothing staged, committed or checked out. Only the two owned files and this
  hand-back were written.

## Chapter 13: what changed, and the record behind each change (17 edits)

Line numbers are those of the file as left.

| # | Where | Change | Licence |
|---|---|---|---|
| 1 | opening, :10-13 | "none of them has added the figures up. That is the fault..." read as if adding up were both the omission and the fault. Now: no chapter has set figures from different chapters side by side (single chapters do, as `@sec-isoform-only` does), and doing so carelessly repeats the prevalence figure's fault, a number quoted without its denominator. | Own voice; the charge is the one made in the callout inside `@sec-how-functional` (`02-animals.qmd`, "The 95 per cent figure and its denominators"). No record needed, no source cited. |
| 2 | framing, :22-25 | "Six rows round a figure into words, and the section named in the row gives the figure those words round" was true of two rows, not six: the Home sections print "roughly a quarter", "about half", "about a tenth" and "a fifth" in words too. Now: four rows give their fraction in words and the section states it in the same words. "Nothing in it is averaged or pooled" became "averaged or pooled across rows", because two rows are their source's own pooled figures. | CAN-002, LR-035, SCS-025, VAR-019 (worded claims); VAR-212 ("Across 95 reprocessed RNA-seq datasets and 14 complex traits"), VAR-014 ("on average across traits"). |
| 3 | row :32, Figure and What | "about seven in ten" → "about 71.9 per cent"; "not explained by the gene's own expression" → "whose variation did not track the gene's own expression". | SCS-017: "about 71.9 per cent of genes carried isoforms whose variation ... did not track variation in the gene's own expression". |
| 4 | row :33, Figure and What | "about a third" → "34.7 per cent"; "cases of differing isoform proportions with no significant change in gene total" → "gene-by-cell-class pairs with differential isoform usage and no differential expression of the gene". The old cell hid the unit in a table about units. | SCS-005: "of 81,939 gene-by-cell-class pairs that cleared a differential isoform usage threshold ... 28,469 - 34.7 per cent - showed no differential expression of the gene". |
| 5 | row :35, Assay | "3'-end single cell, 474 cell types" → "single cell, 474 human and mouse cell types". No claim on this bibkey states a 3'-end chemistry. | SCS-025: "Analysing 474 human and mouse cell types". |
| 6 | row :38 and :142 | "colocalizations" → "colocalisations", the book's spelling (28 uses in chapter 10, glossary entry). | Spelling only; VAR-212. |
| 7 | row :41, Assay | "transcription factors" → "87 transcription factor genes", so the denominator's scope is in the row. | PRO-107: "253 isoforms drawn from 87 transcription factor genes". |
| 8 | row :70, What | "expressed transcripts against genes, as a ratio of two totals" → "factor by which expressed transcripts outnumbered genes, on average". "Ratio of two totals" is one reading of "average factor" and no claim chooses it. | FND-034: "Expressed transcripts outnumbered genes by an average factor of 1.12". |
| 9 | row :72, Assay | "EST-era comparison" → "human-mouse exon comparison, human EST record". | ANM-009: "a human-mouse exon comparison ... alternative splicing in the human EST record". |
| 10 | :45-52 | "Two rows point the opposite way" → "Three rows", with two sentences for the Alasoo row added after the first review: its figure is an overlap whose denominator is gene-level leads. | VAR-353: "only 11 to 25 per cent of the lead variants found on gene read counts were in linkage disequilibrium above an r-squared of 0.8 with a lead variant found at transcript level"; "barely share their lead variants". |
| 11 | :54-61 | "Of those, 153 pushed..." made the 153 a subset of the 1,135. The claim joins the two counts with "and" and does not say so. Now "In the same data, 153 variants...". The sentence "Without the gene counts the variant counts read as touching a far wider part of the transcriptome than they do" was VAR-017's note almost word for word; replaced by "The gene counts are what show how narrow the configuration is." "that second group" → "the opposite-direction group". | VAR-017 claim (not its note). |
| 12 | :80-90 | Qualification paragraph. "One row of this second table is qualified by a row of the first" → "Two rows of this second table carry a qualification from their own source" (the almost-80-per-cent dominance row was added after the review, and the qualifier the paragraph actually gives is the 2013 study's own 35 per cent, not ENCODE4). "The ENCODE4 panel put the figure higher ... at most protein-coding genes" ranked 35 per cent against 73.0 per cent across two projects; now the ENCODE4 row "counts a neighbouring quantity" and the paragraph says the two counts are not one series. "same dominant form" → "same top transcript", because ENCODE4's quantity is the top-expressed transcript and the glossary reserves "dominant" for the twofold rule. `[@reese2023encode4]` added where ENCODE4 is characterised. | ANM-033; FND-033; CAT-005 ("Predominant is defined on the cited line as the most highly expressed transcript of a gene within a given sample, and the denominator is given there only as protein-coding genes"). |
| 13 | :92-96, new paragraph | The heritability row's own source qualifies it and the chapter did not say so (first review S2-3; the What cell had been repaired, the prose had not). Three sentences: per annotated SNP the same SBayesRC partition reverses the order, 27.2-fold against 13.6-fold; on shared genes and at one sample size the classes contributed comparably. Both figures are stated in the row's Home section. | VAR-233: "splicing QTLs were the most enriched at 27.2-fold ... expression QTLs least at 13.6-fold"; VAR-234: "restricted all three to 1,457 genes shared across the datasets, down-sampled ... and then found the three classes contributed comparably". |
| 14 | :114-117 | "at the start of the protein the choice of transcription start site dominates splicing within the leader" was unscoped; now tied to "the comparison of annotated protein isoforms that @sec-what-changes sets out". | PRO-001: "A systematic pairwise comparison of annotated human protein isoforms attributed 70 per cent of the differences at the start of the protein to the choice of transcription start site, and only 9 per cent to splicing within the 5' UTR". |
| 15 | :124 | "Most genes express about one transcript" → "Expressed transcripts barely outnumber genes". A mean of 1.12 does not say what most genes do. | FND-034: "barely more than one transcript for each gene". |
| 16 | :140-148 | Unit list gains gene-by-cell-class pairs and lead variants. "Four of the rows are cell lines or exogenous assays" was counted over 22 rows and rested partly on notes; now "Several rows are not tissue at all", naming only material a claim states. "one record says in terms that nothing in it is a measurement made in tissue" (VAR-016's **note**) and "The leads behind @sec-isoform-qtl record explicitly that they must not be averaged" (a **lead**) are both removed. **Note for the caller:** the first review called the leads sentence "supported and sanctioned" by `ALLOCATION.md:99-103`. I removed it because a lead is not citable and a reader cannot see one; if the project wants the sentence, it is a one-line restore. In its place the chapter says in its own voice what the lead was about: two QTL rows that look alike differ by design, 67 cell lines on nanopore reads against 2,622 whole-blood samples on short reads. | SCS-005; VAR-353; VAR-016 ("67 immortalised B cell lines"; the chapter says "B cell lines", as the row does, because "immortalised" is stated in no earlier chapter); VAR-349 ("induced-pluripotent-stem-cell derived macrophages"); PRO-020 ("one mouse cell line"); PRO-105 ("a clone collection of 693 protein-coding isoforms"); VAR-019 ("isoform-to-gene expression ratios ... in 2,622 Framingham whole-blood samples"); VAR-381 ("short reads were aligned"). |
| 17 | :158-165 | "for three of the eight tagged rows a peer-reviewed version has since appeared" matched no count in the records. Of the six preprint rows one has a journal recorded (`lambourne2025tfisoforms`, `source.journal: Molecular Cell`, which is what `references.bib` prints); the two abstract-only rows are journal papers, not preprints with a later version. Rewritten to say what each tag means, separately. "Several of the strongest figures" dropped as a judgement. | `source.preprint`, `source.journal`, `evidence.text_access` of the eight bibkeys (table below); SCHEMA rule 6 for what abstract-only permits. |

## Chapter 13: every row cell against its records

All 24 rows, five cells each, against `claim` fields on the row's own bibkey.

**Cells that did not match on arrival (all now edited):** :32 Figure and What
(rounded 71.9; "not explained by"), :33 Figure and What (rounded 34.7; "cases"
for gene-by-cell-class pairs), :35 Assay ("3'-end", stated by no claim), :70
What ("ratio of two totals"), :72 Assay ("EST-era").

**Cells and rows left as they are, with what is thin about each:**

- **:39 `lapierre2024isoformaware`, Assay "GEUVADIS, isoform-aware test".**
  Supported (VAR-369, "on GEUVADIS data") but it repeats the What cell and gives
  no cohort. The 87 Yoruban samples and kallisto abundances are in VAR-342's
  claim for a different comparison; that VAR-369's 1,383 comes from the same 87
  samples is stated only in VAR-369's note. Not edited. **Record owed.**
- **:36 `nagura2025longread`, Home `@sec-gtex-lr`.** The section states 70.6 per
  cent, but calls the material "B cells from 67 donors"; the row says "67 B cell
  lines" (VAR-016, "67 immortalised B cell lines"). The row is right by its
  record; the Home section is looser than the row. Chapter 5's to fix.
- **:42 `reese2023encode4`, What.** Matches CAT-005. The claim's denominator
  caveat (protein-coding genes "counted there", undefined) is carried only by
  the new prose at :85-88, not by the cell.
- **:43 `alasoo2019promoter`, the row's place in this table.** Every cell
  matches VAR-353. But the table's heading is "Isoform effects with no
  gene-level signal" and this row's denominator is *gene-level* leads: it
  measures gene-level signals with no transcript-level counterpart in linkage.
  The new sentences at :49-52 say what it is. Whether it belongs under this
  heading is a writer's call; I did not move it.
- **:75 `h3b8800phase1lrmds2025`, What "patients reaching one interval".**
  CAN-035 says "even one interval". Left; the Home section carries "even".
- **:73 `liu2025transcriptional`.** Cells match VAR-014. Qualified in prose now
  (edit 13).

All other cells match: :29 CAN-001, :30 CAN-004, :31 CAN-002, :34 LR-035,
:37 VAR-019 with VAR-381, :38 VAR-212, :40 VAR-360 with VAR-377, :41 PRO-108
with PRO-107, :71 ANM-033, :74 PRO-021 with PRO-020, :76 VAR-350 with VAR-349,
:77 VAR-257 with VAR-264, :78 FND-033.

### The four worded Figure cells the gate cannot read

| row | cell | claim | verdict |
|---|---|---|---|
| :31 dolgalev | roughly a quarter | CAN-002 "roughly a quarter of the tumour-side transcripts" | faithful |
| :34 tzaban | about half | LR-035 "only about half of the isoforms" | faithful |
| :35 fansler | about a tenth | SCS-025 "only about a tenth of differential 3-prime UTR events" | faithful |
| :37 liu2025integrating | a fifth | VAR-019 "a fifth of those associations" | faithful |

The other two of the original six (:32 joglekar, :33 mantri) now carry digits
and the gate verifies them.

### Home cells

All 24 verified on fence-aware section bodies, twice: once on arrival and again
after other agents' edits had moved chapters 5, 6, 8, 9, 10 and 11 under me.
Every figure is stated in full in the section named. The figures used in prose
(1,135 / 661 / 254 / 153 / 75 / 22; 35 per cent; 27.2 and 13.6; "comparably";
67; 2,622) are each stated in an earlier chapter.

### Publication tags, both directions, 24 rows

No defect. Union of `source.preprint`, `source.journal`, `evidence.text_access`
over every record per bibkey; none is mixed.

| bibkey | preprint | journal recorded | access | tag |
|---|---|---|---|---|
| mantri2026splice | true | bioRxiv | full_text | preprint |
| tzaban2025rna | true | bioRxiv | full_text | preprint |
| zheng2026cattle | true | bioRxiv | full_text | preprint |
| lambourne2025tfisoforms | true | Molecular Cell | full_text | preprint |
| reese2023encode4 | true | bioRxiv | full_text | preprint |
| liu2025transcriptional | true | medRxiv | full_text | preprint |
| conservedas2005humanmouseexons | - | PNAS | abstract_only | abstract only |
| h3b8800phase1lrmds2025 | - | Leukemia Research | abstract_only | abstract only |
| the other 13 bibkeys (16 rows) | - | journals | full_text | none |

## Chapter 13: found and deliberately not changed

1. **The callout (:3-8) says "not yet reviewed by a second reader".** It has now
   had a review and this reading. The banner is editorial status and I left it.
2. **:56-58 against its Home section.** Chapter 13 now says "In the same set,
   153 variants"; `@sec-isoform-qtl` says "A further 153 variants". VAR-017's
   claim says "1,135 variants ... and 153 pushed", which licenses neither
   "of those" nor "a further". Whether the 153 are inside the 1,135 is not
   recorded. **Record owed**, and chapter 10's wording is that chapter's to fix.
3. **"they have not been overturned by anything in the chapters since" (:127-128).**
   Own voice, checkable, and now sits four paragraphs after the chapter itself
   reports VAR-234 qualifying the heritability row. It concerns three other
   statements, so it stands, but it is the sentence a reader will test first.
4. **"and most annotated splicing is unconserved and probably inconsequential"
   (:125).** "Probably inconsequential" is chapter 2's own synthesis
   sentence, not ANM-009's. Chapter 13 passes it on in its own voice, which is
   legitimate, and does not say whose judgement it is.
5. **"There is no list elsewhere in this project that collects the tagged
   sources" (:163-165).** A statement about the repository inside the book.
   True as far as the first review established; kept, lightly reworded.
6. **"no amount of depth recovers it" (:60-61).** Arithmetic in the book's voice,
   no record. Left.
7. **Benegas paragraph (:98-103).** Matches SCS-007. The author qualifier that
   the result does not preclude new subpopulations elsewhere is in that
   record's note only. **Record owed** if the chapter is to carry it.
8. **Protein-layer paragraph (:152-156).** Matches PRO-036; unchanged.
9. **Heading "Isoform effects with no gene-level signal".** False of three rows
   read alone, repaired by the paragraph below the table. Left.

## Candidate rows

`accounting_candidates.py` returned the same 14 as at the first review
(10 tally, 4 deflationary). I reject all 14 again, for the same reasons: nine
match "opposite directions" in a sense the tables do not use (FND-283, ANM-019,
CEL-004, CEL-029, PFO-162, TECH-238, NEU-003, CAT-473, PRO-351), and five are
unrelated quantities or carry no figure (CAT-170, CAN-506, NEU-142, NEU-169,
NEU-241). Two of the first review's four suggestions are now rows (VAR-353,
FND-033).

Rows I would add, in order. None was added: each changes the count sentences
edited above, and the first is a judgement about which figure represents a
paper.

1. **CAN-005 (`zhao2016switching`), deflationary.** "2,110 to 470 | inversely
   correlated isoform pairs before and after RNA integrity number was modelled
   as a covariate | TCGA breast cohort | `@sec-invisible-switches`". Stated in
   full at `06-cancer.qmd:59-60`, inside the Home section of the 49-of-229 row,
   which it qualifies directly: more than three quarters of that cohort's
   switch calls went away with an RNA-quality covariate. The tool misses it.
2. **PRO-256 (`spies2013utrisoform`), deflationary.** "roughly 15 per cent |
   tandem-tail genes with significantly different stabilities between
   isoforms | one mouse cell line | `@sec-utr-only`". Stated at
   `11-transcript-to-protein.qmd:637`. This is that paper's own deflationary
   summary; the present row (32 against 4 per cent) is its largest element
   effect. I would add it beside the existing row rather than replace it.
3. **VAR-342 (`lapierre2024isoformaware`), deflationary.** "1,294 to 9,364 |
   genes with a cis association on the same 87 samples, depending on the test |
   GEUVADIS". Stated at `10-variants-qtl.qmd:1316`, which is in
   `@sec-isoform-phenotype`, not `@sec-isoform-qtl`, so that is the Home cell. It bounds the 1,383 row from the same paper.
4. **VAR-205 (`fair2024unproductivesplicing`), deflationary, prose, no
   number.** The argument that the near-independence of expression and splicing
   QTLs is partly an artefact of comparing lead variants. In the book at
   `10-variants-qtl.qmd:492`, inside `@sec-qtl-position` (verified). It bears directly on the new Alasoo row, which is a
   lead-variant comparison. A second no-number paragraph like the Benegas one.
5. **VAR-361 (`zheng2026cattle`), tally.** "27 per cent | isoform-abundance
   associations sharing a causal variant with the gene-expression association
   for the same gene at posterior above 0.8 | cattle cohort". In
   `@sec-isoform-qtl`. Lowest priority: it would be a fourth
   complement-printing row and a second row from one preprint.

Considered and not proposed: VAR-018 (per-variant GWAS hit rate of 2.0 per cent
for isoform-only variants against 2.4 for shared ones) is the best deflationary
figure on the Nagura bibkey, but I could not find it stated in any chapter, so
it fails the chapter's own rule, and its claim carries this project's reading.
PRO-035 (about 20 per cent of frame-preserving alternative junctions seen in
protein) is already used in prose in `@sec-the-gap`'s neighbour section and is
a protein-layer figure rather than a gene-against-isoform one.

## Glossary: what changed, and the record behind each change (13 edits)

| # | Entry | Change | Licence |
|---|---|---|---|
| 1 | intro | "Nine entries carry no citation" was false: the three marked entries each carry one. Rewritten as nine entries needing a word about sourcing: **four** marked in italics whose citation covers only part of the entry, and **five** uncited standard terms. "each points at the section" → "all but one" (TPM has no single section). | Counts of the file as left. |
| 2 | Cassette exon | The marking said "No source defines the two terms as equivalent". Chapter 1 (`@sec-event-classes`) now cites one source for the usage and says the glossary says so. Marking now cites it and keeps the equivalence as the book's own. "exon skipping" named as the class. | FND-219: "One source states flatly, and in passing, that the literature uses cassette exon as another name for a skipped exon, an assertion of interchangeable usage rather than a definition"; FND-011. |
| 3 | Dominant transcript | Retitled "Dominant transcript, major transcript"; the two are now separated as the record separates them; ENCODE4's "predominant transcript" added, since chapter 13 sets the two side by side. Pointer `@sec-scale` → `@sec-dtu` and `@sec-encode4`: `@sec-scale` does not contain the definition, `@sec-dtu` does. | FND-033; CAT-005. |
| 4 | Event-level metric | The citation sat after both limits; it supports one. Split: the co-occurrence limit stays under the italic marking, now in the singular, and the two-acts limit is the cited one, reworded to the claim. Pointer gains `@sec-event-classes`, where that source is used. | FND-027: "A single percent spliced-in value sits across two separate splicing acts". |
| 5 | Intron chain | Marking said "no paper coins it", a claim about the literature. Now "No paper found in this book's corpus coins the term", and says which part is the book's wording (the opening sentence) and which is sourced (the matching rule). | FND-030. |
| 6 | Intron retention | "An intron present in a mature polyadenylated transcript" contradicted the entry's own point; "equally compatible" overstated. Now "left unspliced in a polyadenylated transcript" and "also compatible". Pointer → `@sec-intron-retention`, which exists. | FND-016: "An unspliced intron seen in polyadenylated RNA is compatible with a finished mRNA, with an intermediate ...". |
| 7 | Isoform | Pointer added, `@sec-ends`, where the cited source is used. | FND-017. |
| 8 | Microexon | The entry gave a boundary ("a few to a few dozen bases") and no citation, and the intro listed it as a term no paper owns. Chapter 1 has a section on exactly this with three published cut-offs. Entry now says there is no agreed boundary and gives the three, cited. The uncited sentence about short reads and tools is removed; I first replaced it with FND-197's aligner remark and then dropped that too, because the claim says it relays a sentence of the source that the audit quote does not cover. Pointer gains `@sec-microexons`, which makes the point with its own citations. | FND-195 ("exons of 3 to 15 nucleotides"); FND-197 ("30 nucleotides or fewer"); FND-200 ("3 to 27 nucleotides"). |
| 9 | MANE | "identical in exon structure" → "identical in exon sequence". | CAT-015: "the exon sequence is the same in the Ensembl/GENCODE and the RefSeq copy". |
| 10 | Poison exon | Pointer gains `@sec-as-nmd`, which holds the book's "Poison exons" subsection. | Pointer only. |
| 11 | Proteoform | **A fourth entry on the book's authority.** The scope sentence (genetic variation, splicing, modification after translation) was cited to `proteoformmedicine2026`, and none of that bibkey's four claims (DRG-001 to DRG-004) states what the term covers; chapter 12 states it uncited, in its own voice. Citation removed from the scope sentence, italic marking added, and the citation moved to the one thing its record does support, worded away from DRG-001's audit quote ("puts the number of protein forms in a single cell above a million"). | DRG-001: "a single cell is estimated to hold more than one million distinct protein forms". |
| 12 | Pseudoexon | The book uses the word in two opposite senses and the glossary gave one. Added the other, cited, in words kept clear of FND-126's audit quote, with a pointer to `@sec-cis` where the book uses it. The old pointer `@sec-rnaseq-diagnosis` does not contain the word at all; replaced by `@sec-mendelian-fraction`, which holds the "Deep-intronic variants and pseudoexons" subsection. Chapter 4 uses the decoy sense too (`nurtdinov2009rodentexons`), so the entry does not count sources. | FND-126: "the authors define pseudoexons as intronic sequences flanked by strong splice sites that are not included in mRNAs" (abstract-only record). |
| 13 | Splice chain, start site, end site | "can vary independently" and "Annotation has historically given one chain exactly one of each" both went past the records. Now "the three parts by which a transcript is described" and "a single start site and a single end site in nearly every case". | LR-022 ("the three-part description of a transcript - start site, splice chain, end site"); LR-021 ("exactly one start site in 99.7 per cent of cases and one end site in 99.4 per cent"). |

### The marking, as asked

- **Cassette exon**: marking was stale, not wrong in substance. Fixed (edit 2).
- **Event-level metric**: marking accurate; the citation's reach was not.
  Fixed (edit 4). Note also that `@sec-psi` does not contain the phrase
  "event-level" or either stated limit; the book uses "event-level inclusion",
  "event-level map" and "event-level method", never "event-level metric".
- **Intron chain**: marking overstated the absence and understated the source.
  FND-030 supplies the matching rule nearly clause for clause; only the opening
  sentence is the book's. Fixed (edit 5).
- **Something else needing it**: **Proteoform** (edit 11). I would also look at
  **Poison exon** and **Colocalisation** the other way round: both are listed
  as terms no paper owns, and the corpus holds usable records (FND-282 for
  poison exons; chapter 10 opens `@sec-coloc-gap` with a sourced description).
  Not changed, because "no particular paper owns it" is still true.

### Glossary: found and not changed

1. **Circularity.** Dominant/major is now defined in one entry in order, so the
   loop is closed. NMD is defined by "exon junction complex", a term that
   appears in no chapter and has no entry; AS-NMD and poison exon lean on
   "decay" without pointing at NMD. Not changed.
2. **Abbreviations the chapters never use.** `FSM`, `ISM`, `NIC`, `NNC`, `DTU`,
   `DTE`, `DGE`, `APA` and `Ψ` occur in no chapter as abbreviations; `apaQTL`
   occurs nowhere but here. Harmless in a glossary, but "matches the usage the
   chapters rely on" is not true of them.
3. **Terms used in the chapters and missing here**, by use (word-boundary
   counts over chapters 1 to 13): leader (58 uses, 4 chapters, meaning the 5'
   UTR), minigene (31, 8), read-through (25, 4), cryptic exon (22, 3),
   trans-splicing (18, 4), mutually exclusive exons (17, 6), terminal exon
   (14, 4), exitron (13, 1), detained intron (8, 1), lead variant (8, 2),
   heritability (29, 2), fine-mapping and credible set (10 and 11, 1).
   I added none. For the two with a defining claim, **detained intron**
   (FND-293) and **exitron** (PFO-452), the claim's defining phrase sits close
   to that record's own audit quote, so an entry written from it would carry
   the paper's wording; a writer should restate from the chapter. For the rest
   no record defines the term.
4. **QTL family and TPM** stay uncited and TPM has no pointer.

## Records owed

1. **Whether the 153 opposite-direction variants are among the 1,135**
   (`nagura2025longread`, VAR-017). Chapter 10 says "a further"; chapter 13 said
   "of those". One of them is wrong and no claim decides it.
2. **The cohort behind VAR-369's 1,383** (`lapierre2024isoformaware`): 87
   Yoruban GEUVADIS samples on kallisto abundances is in the note only.
3. **Cell lines for GEUVADIS** on a source that says so, if chapter 13 is to
   count that row among the non-tissue rows. VAR-342's note records that this
   paper never uses the word.
4. **Exogenous assays for `lambourne2025tfisoforms`**: yeast two-hybrid, HEK293T
   and exogenously expressed clones are in PRO-105's and PRO-108's notes only.
   Chapter 13 now says "a collection of cloned isoforms", which is all the
   claims support.
5. **The version of record for `lambourne2025tfisoforms`** is attested only by
   `source.journal` and PRO-105's note. Chapter 13's sentence rests on the
   metadata field.
6. **The 63.3 per cent converse** (`mantri2026splice`): differentially expressed
   pairs with no isoform shift, in SCS-005's note only. It is the deflationary
   twin of the 34.7 per cent row and would be a row if recorded and stated in
   chapter 8.
7. **Benegas's own qualifier** (SCS-007 note): the result does not preclude new
   subpopulations where splicing is known to matter.
8. **A definition of proteoform** from a source that gives one.
9. **The 3'-end chemistry of the Fansler data**, if the Assay cell is to say it.

Not a record owed, but a record unused: **VAR-018's per-variant GWAS rates**
are recorded and, as far as I could find, stated in no chapter.

## Where chapter 13 is weakest

Its count sentences. The tables were extended from 22 to 24 rows after the
first review and four sentences that count or characterise rows were left as
written for 22: "two rows point the opposite way" (three), "one row ... is
qualified" (two, then a third by its own source), "four of the rows are cell
lines" (six by material, five by claim), "six rows round a figure" (two did).
A fifth, "three of the eight tagged rows", matched no count at any row total.
Each is the brief's named hazard: a row added beside prose that was not reread.
Second, the chapter cited what cannot be cited in two places, a note and a
lead, both in the paragraph that carries its central argument. Third, and not
fixed here, the first table's heading promises one quantity and three of its
fifteen rows print something else; the Alasoo row in particular measures the
reverse direction and is in the table on the strength of one explanatory
sentence.
