# Chapter 10 records review — block VAR-221 to VAR-274

Reviewer brief 2 (records against sources). Read-only pass; no `research/*.yml` edited,
no replacement claim sentences drafted.

---

## 0. Read this first: the dispatch and the block do not match

My dispatch pointed me at the notes-ch10 section **"From agent D (clinical
classification)"** and told me its reclassification item was the most consequential
thing to verify. **That section is about records VAR-281 to VAR-327 and VAR-025. Not
one of them is in my block.** Every record from VAR-221 to VAR-274 is heritability
partition, mediated heritability and transcriptome-wide association work — the
material the notes file covers under **"From agent C (heritability and TWAS)"**
(notes-ch10.md lines 348–446), plus two records touching agent E's territory.

I did not pick one reading silently. I did all of this:

- **Sections 2–5** are the contracted review of my 54 records against their cited lines.
- **Section 6** verifies the agent C section against the documents, because that is
  the checklist that actually bears on my block.
- **Section 7** verifies the agent D items I was told to check, including the
  reclassification direction, which I checked against the projection record and all
  five observed series. Out-of-block ids appear only there and are kept out of the
  verdict table.

Whoever dispatches blocks should check whether another reviewer was handed agent C's
section for a clinical block, because that would be the mirror image of this.

---

## 1. What I read

14 documents. Every cited line range opened with `paperclip cat --lines`, plus
neighbouring lines for context. Author overlap was derived from the bylines I read in
each document (`content.lines` L1–L8, or `meta.json` `authors` where the body carries
no byline), not from the `authors:` field of the records and not from notes-ch10.
**Two exceptions, stated because they bound section 5:** the two abstract-only records
(33775990, 33521035) carry no byline anywhere in the corpus, and bio_26c83eb86c4f's
body has no byline either, so its author list came from its `meta.json`.

| doc_id | what it is | records |
|---|---|---|
| PMC7276299 | Yao 2020, MESC, Nat Genet | VAR-221–226 |
| PMC6030458 | Hormozdiari 2018, molQTL S-LDSC, Nat Genet | VAR-227–232 |
| med_c1a89028787d | Liu 2025 blood sepQTL, medRxiv preprint | VAR-233–239 |
| bio_26c83eb86c4f | Qian 2025 M-cTWAS, preprint (server contested, §4) | VAR-240–245 |
| PMC10864181 | Zhao 2024 cTWAS, Nat Genet | VAR-246, 247, 248, 270 |
| PMC13087401 | Liang 2026 polygenicity inflation, AJHG | VAR-249–251 |
| 33775990 | Wainberg TWAS perspective, abstract-only | VAR-252 |
| 33521035 | FOCUS fine-mapping, abstract-only | VAR-253 |
| PMC10703692 | Bhattacharya 2023 isoTWAS, Nat Genet | VAR-254–259, 264 |
| PMC12449480 | Chang 2025 six-cancer isoTWAS, Br J Cancer | VAR-260–263 |
| PMC11789355 | Okamoto 2025 Multi-INTACT, Genome Biol | VAR-265, 266 |
| PMC10589627 | Xiang 2023 cattle, Cell Genomics | VAR-267–269 |
| PMC10599978 | Lin 2023 MESC robustness, Biol Methods Protoc | VAR-271–273 |
| PMC13107204 | Li 2026 single-cell lung, bioRxiv preprint | VAR-274 |

Also opened for cross-checks: PMC10614931 (the preprint of PMC13087401), and, for
section 7: PMC8059334, PMC12547740, PMC12954937, PMC11919142, PMC11437130,
PMC12966700, PMC13753216, med_0ed2036e6c0d, 165536344, PMC5600649, 3715694.

**Two checks that produced no findings, stated so the zeros can be trusted.**
*Tiers:* every `note:` tier string in the block is a descriptive tier, which is what
SCHEMA asks for in a methods and measurement chapter rather than one of the three
biology strings; I checked each against what its source actually did (simulation
against a set truth, a partition over named annotations, the authors' own statement of
a limitation, a within-paper comparison) and found no mismatch. *Captions:* no record
in the block anchors to a caption line. Two caption lines sit inside neighbourhoods I
read — med_c1a89028787d L28 and PMC10589627 L47, the latter carrying the same 69.2 /
45.3 / 23.9 figures as the body — and no record cites either.

**Convention in the table.** The nine verdicts are about claim against cited lines.
Where the claim is sound but the record carries a defect in its `note:`, `topic:` or
its shared-anchor declaration, the verdict is `ok` and the row is marked **†**; every
† is written out in section 4. Nothing is hidden behind an `ok`.

---

## 2. Verdict table

| id | verdict | one line |
|---|---|---|
| VAR-221 | ok | three scenarios, and what coloc/TWAS can exclude, both on L14 |
| VAR-222 | ok | both independence assumptions on L74, direction of bias on L75 |
| VAR-223 | ok | assayed-vs-causal-context limitation is in the limitations paragraph |
| VAR-224 | ok † | 0.11, the lower single-tissue estimates, R²=0.71 and the bias reading all on L33 |
| VAR-225 | ok | the theoretical expectation and the simulation support are both on L27 |
| VAR-226 | ok | both grounds on L46; the "only ours" framing is the source's own |
| VAR-227 | ok | 1.80 / 2.75 / 5.84 on L28, dataset and 41 traits on L26 |
| VAR-228 | ok | all five enrichments on L37, meta-analysed across 41 traits |
| VAR-229 | ok | every class but splicing stays significant, R=0.56–0.57, on L38 |
| VAR-230 | ok | the authors' own qualification of their negative result is on L42 |
| VAR-231 | ok | i.i.d. assumption L24, the refusal of "rigorous lower bounds" L43 |
| VAR-232 | ok | R²=0.69 and the power-not-relevance reading on L27 |
| VAR-233 | source metadata wrong | figures right; shared L46 anchor with VAR-237 undeclared on this side |
| VAR-234 | ok | 1,457 genes and the down-sampling on L41, the comparable result on L42 |
| VAR-235 | ok | all three dataset limitations on L40 |
| VAR-236 | ok | both earlier studies named on L50 with the method and annotation reasons |
| VAR-237 | ok | 20.3 / 29.9 / 22.9 on L44, 139.1 on L46; shared anchor declared |
| VAR-238 | ok | 1.2 %, 20.3 %, 16.2× on L29; CADD and non-synonymous on L29–L30 |
| VAR-239 | ok | binary thresholded annotation and the cis-only limit on L54 |
| VAR-240 | ok † | finding exact on L102, simulation design on L101; server question, §4 |
| VAR-241 | ok | the one-dataset-at-a-time argument on L92 |
| VAR-242 | ok | 5–25 %, and LDL 24.8 / 17.77 / 3.55, on L110; 14 traits on L107 |
| VAR-243 | ok | four traits, single tissue, modest decrease in the joint model, on L108 |
| VAR-244 | ok | both halves on L112 |
| VAR-245 | ok † | the abstract line supports it; the independence note undercounts |
| VAR-246 | ok | genetic confounders and the severe inflation on L8 |
| VAR-247 | ok | seven methods named on L30; the authors' own power cost stated there too |
| VAR-248 | ok † | all three arguments on L16 |
| VAR-249 | ok | no-pleiotropy-no-LD on L14, linear in N and h² on L92 |
| VAR-250 | ok † | two implementations on L90, error-in-variables on L79 |
| VAR-251 | ok | co-regulation, LD contamination, large-effect pleiotropy on L146 |
| VAR-252 | ok † | every element of the claim is in the abstract |
| VAR-253 | ok † | LD-as-a-function-of-weights and the credible set are in the abstract |
| VAR-254 | ok | both stated assumptions on L23 |
| VAR-255 | qualifier lost | source adds that the gene-level advantage shrinks as isoQTL sharing rises |
| VAR-256 | ok | undercalibrated 90 % credible sets, worse with shared isoQTLs, on L41 |
| VAR-257 | ok | ~4× tests, no inflation difference, 10–20 % effective N, all on L47 |
| VAR-258 | ok | short-read quantification L59, pleiotropy consequences L60 |
| VAR-259 | ok | within-GWAS-locus false positives and the two safeguards on L79 |
| VAR-260 | ok † | 11,078 / 6,163 / 2,336 / ~164 % on L29 |
| VAR-261 | ok | 622 / 288 / 439 / 249 with percentages on L34 |
| VAR-262 | ok † | 19.2±10.3 vs 11.8±5.7 on L36, MESC and GTEx on L74 |
| VAR-263 | ok | both clauses in one sentence of L47 |
| VAR-264 | ok † | all of it in the abstract at L14; `topic:` contradicts the claim |
| VAR-265 | ok | 2,217 / 170 / 293 and ~95 % with LD hitchhiking on L41 |
| VAR-266 | ok | 68,992 / 8,610 / 4,128 / 5,682 on L42 |
| VAR-267 | ok † | 69.2 %, 25 %, >16-fold (4,725 vs 295) on L45; 37 traits, ~120k on L15 |
| VAR-268 | ok † | 58 % vs 29 % on L48; shared-anchor declaration only implicit |
| VAR-269 | source metadata wrong | 45.3 / 23.9 on L48 and 12.7 / 12 on L46 exact; shared L48 anchor undeclared |
| VAR-270 | ok | the assumed chain and the environmental-confounder remark on L20, L17 |
| VAR-271 | ok | underestimates with estimated scores, unbiased with true ones, on L94 |
| VAR-272 | scope too wide | 2,500 is the source's; "larger than any single tissue" is not |
| VAR-273 | ok | the weak-violation finding on L102, continuous annotation on L74 |
| VAR-274 | scope too wide | counts exact; "a group unconnected to the one that built the method" rests on no line |

Counts: **49 `ok`** (12 of them carrying record-level defects, section 4), **2 `source
metadata wrong`** (VAR-233, VAR-269), **2 `scope too wide`** (VAR-272, VAR-274),
**1 `qualifier lost`** (VAR-255). None `cannot check`, `number wrong`,
`direction wrong`, `proposal as finding` or `tier wrong`.

Every number in every claim in this block appears on a cited line with the same
denominator, units, trait set and cohort. I found no arithmetic error and no reversed
direction. The defects are in the sentences about the evidence and in record-level
metadata, which is where the brief said to look hardest.

---

## 3. Detail blocks (rows that are not `ok`)

```
VAR-233   source metadata wrong (undeclared shared anchor)
  claim says: lines: L46   (27.2x, 25.5x and 13.6x all verified on that line)
  source says: VAR-237 cites L44,L46 and its note declares the sharing by naming this
              record. This record's note names L47 but never mentions VAR-237 or that
              L46 is shared. SCHEMA requires the declaration on both records. The
              quotes do not overlap (VAR-237 quotes from L44, this record from L46)
              and the two findings differ, so this is a legitimate pair with a
              one-sided declaration, not a double count.
  lines read: med_c1a89028787d L44, L46, L47
```

```
VAR-269   source metadata wrong (undeclared shared anchor)
  claim says: lines: L46,L48
  source says: VAR-268 also cites L48 and quotes a different, non-overlapping span of
              it — the splicing-variant figures against this record's joint-class
              figures. This record's note explains what each of its own two lines
              carries but never names VAR-268. Same one-sided declaration as VAR-233,
              with the wrinkle that VAR-268's side names this record only as "the
              joint model is VAR-269", a cross-reference rather than a statement that
              the two share an anchor (section 4, VAR-268).
  lines read: PMC10589627 L46, L48
```

```
VAR-255   qualifier lost
  claim says: "when the trait effect ran through total gene expression alone the
              gene-level test was clearly more powerful"
  source says: the sentence the claim rests on does not stop where the claim stops. In
              the authors' scenario 1 the gene-level test is clearly more powerful,
              but the same sentence adds that this advantage shrinks as the causal
              proportion of isoform QTLs rises and as more isoform QTLs are shared
              between isoforms of a gene. The claim's second half — equal power when
              two effect isoforms converge — is exact. As written the claim states an
              unconditional scenario-1 result where the source states a conditional
              one, and this is the record notes-ch10 leans on as the hardest bound on
              isoform-level testing, so the dropped half carries weight.
  lines read: PMC10703692 L39
```

```
VAR-272   scope too wide
  claim says: "an expression panel sample size of 2,500, which is several times larger
              than any single tissue in the panel the published 11 per cent figure was
              computed from"
  source says: the cited line supports only that noticeable bias in the mediated
              heritability estimate remains at an expression panel of 2,500. Nothing
              on that line concerns GTEx panel sizes. The comparison comes from Yao
              2020 L27, which puts available single-tissue panels typically below 500
              — a hedge that "any single tissue" hardens into a ceiling; I read L27
              and its neighbours and found no maximum stated there, and did not read
              the rest of that paper for one. The record's own note admits the clause
              is this agent's arithmetic against VAR-224. Under SCHEMA this is the
              project's own cross-source inference sitting inside a claim sentence
              behind a single citation that does not carry it.
  lines read: PMC10599978 L96; PMC7276299 L27
```

```
VAR-274   scope too wide
  claim says: "An isoform-level transcriptome-wide association study has been run by a
              group unconnected to the one that built the method"
  source says: the cited line is one results sentence: 74 significant isoforms from 23
              loci, and 47.8 % of the TWAS loci new signals outside the significant
              GWAS loci. Both verified, and the percentage resolves exactly (11 of
              23, with the count given on the line). The line carries no statement
              about authorship. I looked at L55 and its neighbours, the title and
              byline lines L1–L3, the discussion line L65 and the methods line L119,
              and found no such statement; I did not read the whole paper, so scope
              this as "not in the lines read". The independence sentence is therefore
              this project's judgement about two bylines, which SCHEMA kind 3 says the
              chapter must own in its own voice rather than carry behind a citation.
              Two further things the wording implies that the document does not
              support. First, the study did not run that method: the methods line says
              its TWAS followed the FUSION documentation with per-cell-type isoform
              prediction models, so this is an independent instance of the design, not
              of the software — which the record's note gets right, and the note is
              what the writer never sees. Second, "unconnected" is not clean even as a
              judgement: the byline carries Nicholas Mancuso, an author of the
              fine-mapping paper at VAR-253, and Steven Gazal, an author of
              PMC6030458, the source behind VAR-227 to VAR-232 in this same file. The
              note names Mancuso and not Gazal. Against the isoTWAS group
              specifically the claim is sound: no author is shared with PMC10703692 or
              PMC12449480 (section 5).
  lines read: PMC13107204 L55, L119, L65, L1–L3, meta.json
```

---

## 4. Record-level defects where the claim itself is `ok` (the † rows)

These live in notes and topics, which no gate reads and which the digest does not show
the writer. Ordered by how much damage each could do.

**VAR-240 to VAR-245 — which preprint server, and a note that contradicts its own
record.** The six records give `journal: medRxiv` with doi 10.64898/2025.12.19.25342620
and `metadata_source: crossref`; the corpus holds the document as `bio_26c83eb86c4f`
with `"source": "biorxiv"` in `meta.json`. The body cannot settle it: unlike the other
preprints in this block, this document has no byline or server line at the top of
`content.lines` — L2 onward are reference titles — so there is no in-document evidence
either way. I resolved the DOI to break the tie: doi.org answers 302 to a medrxiv.org
lookup path, and the landing page itself returned 403, so the attribution rests on the
redirect host alone. **On that evidence the records' `journal: medRxiv` is right and
the corpus `source` field is the outlier**, which is why I moved these six rows from
`source metadata wrong` back to `ok`. What does need fixing is **VAR-240's note**,
which says "a title search found only the bioRxiv version": it contradicts its own
record's journal field and the DOI redirect, and a later pass that trusts the note will
"correct" four correct fields. Nothing should be inferred from the `bio_` id prefix,
here or elsewhere.

**VAR-262 — the note denies what a cited line states.** The note says the source prints
the plus-or-minus values without saying whether they are standard errors or confidence
intervals, and that no record may therefore name them. The second cited line, L74, ends
by stating that the analysis produced each estimate with standard errors and p-values
against a null of no heritability. So the methods do say it, on a line the record
already cites, and the note that tells the writer the quantity is unnameable is wrong.
Separately, the claim's "63 per cent" is the chapter's rounding of the source's 62.7 %,
which the record's own quote carries, so the digit gate sees two figures for one
number. The rest of the claim is right, and L36 is the reason: the paper's Wald tests
are each against a zero-mediation null, never isoform against gene, so no test of the
difference exists.

**VAR-264 — `topic:` contradicts the claim and the note.** The topic calls this the
second isoform-level TWAS; the claim calls it the study that introduced the design and
the note says plainly that this 2023 paper is the first application and the cancer
analysis the second. The claim and note are right; the topic string is what a writer
or an index picks up.

**VAR-224 — the author-overlap sentence understates the overlap.** It names Gusev and
Price as shared between this record and VAR-232. The two bylines share three: Gusev,
Price and O'Connor, who appears on PMC7276299 L3 and PMC6030458 L3. The rest of the
note holds — VAR-234 and VAR-267 do share Goddard, and the two-clusters reading is
right. One trap for whoever edits it: both of those bylines also carry an "S. Liu", and
they are **different people**, Shouye Liu on the blood preprint (med_c1a89028787d L2)
and Shuli Liu on the cattle paper (PMC10589627 L3). Goddard is the only real overlap
between those two.

**VAR-245 — the independence note undercounts.** It names Crouse, Stephens, Zhao and
He as shared with VAR-246 and VAR-247. All six authors of PMC10864181 — Zhao, Crouse,
Qian, Luo, Stephens, He — are on the preprint's nine-author list, so Qian and Luo are
shared too. The note's conclusion, same group and not independent, is right and in
fact stronger than it claims.

**VAR-260 — the mechanical recommendation is stale.** The note says VAR-020 and
VAR-021 still carry the preprint DOI under the same bibkey and should be moved. They
now carry doi 10.1038/s41416-025-03141-y, British Journal of Cancer, 2025, with
`preprint: true` and doc_id PMC11581093 still pointing at the preprint text that was
read, which is what SCHEMA's preprint rule asks for. A file-wide check found no bibkey
in my block carrying two DOIs. The note will send a corrections pass after a problem
that no longer exists.

**VAR-268 — the shared-anchor declaration is implicit only.** Its note names VAR-269
but never says the two share L48. A ruling is needed from whoever owns the schema:
naming the other record by id may be the declaration the rule intends, in which case
this side passes and only VAR-269 fails.

**VAR-250 — two clauses sit on an uncited line.** That a noisy predictor costs power,
and the disagreement with the earlier paper that blamed TWAS inflation on prediction
inaccuracy (which the note reports), are both in the document — at L12, not at the
cited L79 or L90. L79 carries only the no-type-I-inflation half. The claim is true of
the paper; its anchor is incomplete.

**VAR-248 — correctly flagged, keep it flagged.** The note says the
half-of-all-common-variants figure is these authors' use of a GTEx result rather than
their own measurement, and L16 does carry it with a reference. This is the one note in
the block that does exactly what the brief asks.

**VAR-252, VAR-253 — the notes describe a metadata state that no longer holds.** Both
say `meta.json` carries no author list and no journal, hence `RESOLVE_FROM_DOI`. The
first half is still true: I read both files and they carry title, DOI, PMID, PMCID,
pub_year and abstract, with no authors and no journal. The second half is not — both
records now carry full author lists with `metadata_source: crossref`, the route SCHEMA
sanctions. The consequence is for section 5 rather than for the records: those two
bylines cannot be verified anywhere in the corpus, and VAR-274's note leans on
VAR-253's list for its Mancuso overlap. Both files do carry a pmcid, PMC6777347 and
PMC6619422, and neither resolves as a document by direct path (`PMC paper not found`);
that negative is scoped to the direct-path route, since I spent no search start on it.

**VAR-267 — the source carries two uncertainty figures.** L15, the abstract, gives
69.2 % with a standard error of 0.5 %; L45, the body, gives the same 69.2 % with a
standard deviation of 9.7 %. The claim uses neither, so nothing is wrong, but a later
pass tempted to add an interval needs to know both exist.

---

## 5. The independence audit, from the bylines I read

The brief said the sentence about the evidence is where the defects are, so this is the
matrix behind every such sentence in the block. Names are as printed in each document's
own byline, except the three rows marked *list only*, where no byline exists in the
corpus and the names come from the record's Crossref-resolved `authors:` field.

| pair | shared names |
|---|---|
| PMC7276299 ↔ PMC6030458 | **Gusev, Price, O'Connor** (3) |
| PMC10864181 ↔ bio_26c83eb86c4f *(list only for the preprint)* | **Zhao, Crouse, Qian, Luo, Stephens, He** — all six authors of the published paper |
| PMC10703692 ↔ PMC12449480 | **Bhattacharya, Pasaniuc** (2) |
| med_c1a89028787d ↔ PMC10589627 | **Goddard** (1); the "S. Liu" on both is two different people |
| PMC11789355 ↔ PMC13087401 | **Hae Kyung Im** (1) |
| PMC13107204 ↔ 33521035, PMC6030458 *(list only for 33521035)* | **Mancuso**, **Gazal** |
| 33521035 ↔ PMC10703692 / PMC12449480 / PMC7276299 / PMC6030458 *(list only)* | **Pasaniuc**; **Gusev** |
| 33775990 ↔ PMC13087401 / PMC11789355 / PMC10703692 *(list only)* | **Im**; **Pasaniuc**; also Mancuso, tying it to 33521035 and PMC13107204 |
| PMC10599978 ↔ PMC7276299 | **none** — VAR-271's independence note holds |
| med_c1a89028787d ↔ PMC7276299 / PMC6030458 | **none** — VAR-226's and VAR-236's "no shared authors" holds |
| PMC6030458 ↔ bio_26c83eb86c4f | **none** — VAR-243's "share no authors" holds, so VAR-229 against VAR-243 is a real disagreement |
| PMC13107204 ↔ PMC10703692 / PMC12449480 | **none** |

Eight of the twelve pairs share at least one author; five do so among the pairs that do
not involve the lung preprint, which is probably the "five of the groupings" the notes
file means. Two consequences, only one of which the records carry:

1. **No sentence in this chapter may say, as a general statement, that the critiques of
   mediated expression score regression and of transcriptome-wide association testing
   come from outside the field or from independent groups.** In one case the critic
   group wrote the published version of the method its own simulation condemns, which
   VAR-240's note states correctly.
2. **The strongest independence facts here are the negatives**, and they are recorded:
   Lin 2023 against Yao 2020, and Qian 2025 against Hormozdiari 2018.

---

## 6. notes-ch10, "From agent C (heritability and TWAS)" — the checklist covering my block

Checked against the documents, not against the notes.

| item | holds? | what I found |
|---|---|---|
| The live defect: 19.2 ± 10.3 against 11.8 ± 5.7, intervals overlap, same estimator as VAR-003 | **holds** | both figures on L36; L74 names the estimator and the GTEx tissues; VAR-003 is that same estimator's paper. The paper's Wald tests are each against a zero-mediation null, never isoform against gene, so "a ratio of point estimates rather than a demonstrated difference" is right. **One correction:** the notes repeat VAR-262's assertion that the source never says what the ± are. L74 says standard errors (section 4). |
| VAR-261: 622 blocks, 288 / 439 / 249 | **holds** | all on L34 with 46.3 %, 70.6 % and 40.0 %. 439/288 is the paper's own 52.4 %. The note's derived 39 loci is 288 − 249 and correct. |
| VAR-263 is the authors' own ceiling | **holds** | L47, in the same paragraph as the gain. |
| VAR-255: gene-level clearly more powerful through the gene total | **holds, with a qualifier the notes also drop** | see the VAR-255 block. |
| VAR-257: ~4× tests, no inflation difference, 10–20 % effective sample size | **holds** | all three on L47. |
| VAR-256: credible sets undercalibrated, worse when isoform QTLs are shared | **holds** | L41. |
| VAR-259: false positives concentrate inside trait loci | **holds** | L79, and it is the method's own statement. |
| VAR-274 is the independent application: 74 isoforms, 23 loci, 47.8 % | **numbers hold; "independent" needs the chapter's own voice** | L55; 47.8 % is 11 of 23 and the count is on the line, so it resolves. The framing is the defect in the VAR-274 block. |
| VAR-240 is the strongest finding, and it condemns the critics' own method | **holds** | L102, with L101 confirming a simulation in which two of five tissues were designated causal; the second method is PMC10864181, same group, six shared authors. |
| VAR-271–273 are an independent published critique running the other way | **holds** | the Yale byline shares nobody with Yao 2020; L94 the downward bias, L96 the 2,500, L102 the weak violation, L74 the continuous annotation. |
| VAR-244: a colocalisation fraction does not estimate a contribution to heritability | **holds** | L112, in the source's own voice, with the skin and muscle shrinkage on the same line. |
| VAR-245, VAR-247: inflated false positives, seven methods | **holds** | L88 (the abstract line) and L30, which names a standard TWAS implementation, coloc, SMR with HEIDI, MR-JTI, PMR-Egger, MRLocus and FOCUS — seven. L30 also states the power cost of the authors' own method, so the record is not overselling it. |
| VAR-249, VAR-250, VAR-251 | **hold** | L14, L92, L79, L90, L146. |
| "My dispatch premise was wrong: splicing 27.2, protein 25.5, expression 13.6" | **holds** | L46, and L47's prediction enrichments order them the same way at 68.9, 52.1 and 25.1. The absolute shares on the same line run the other way at 13.9, 4.0 and 2.8, which is the whole point of VAR-233. |
| VAR-229 against VAR-243 is a real disagreement, the groups share nobody | **holds** | byline check, section 5. One detail for the writer: VAR-229's joint model also included the GTEx expression annotation alongside the five immune-cell classes, which the claim's "the two expression annotations" reveals, so the joint model should not be described as five annotations. |
| VAR-227: 1.80 / 2.75 / 5.84 from one dataset under three annotation rules | **holds** | L28; and the all-significant annotation is defined on L48 as a binary flag for variants passing FDR 0.05 for at least one gene, so the claim's wording for it is right. |
| VAR-224 and VAR-232: R² 0.69 and 0.71, with the authors' own downward-bias reading | **holds** | L33 and L27, each with the causal reading attached by the authors themselves. |
| VAR-265: 2,217 against 170, 293 combined, ~95 % unsupported | **holds** | L41. The 293 is the combined-evidence method's count, not a union of the other two, so there is no arithmetic problem to chase. |
| "The cancer isoform study is published; VAR-020 and VAR-021 should be re-pointed" | **superseded** | already done; section 4, VAR-260. |
| "The association-inflation critique is published too, and the wording shifted between versions" | **holds** | PMC10614931 is the earlier version; its L14 carries a clause about most variants having modest effects that the published L14 drops, and the linear-inflation statement sits at L39 there against L92 in print. The two versions also have entirely different titles, which is a second reason not to cite them side by side. |
| "No record carries `preprint: true`, ten affected" | **superseded** | 14 of my 54 carry it (VAR-233–245, VAR-274) and all 14 are preprint documents; the other 40 are journal or abstract-only records. What is left is the server question on six of them (section 4). |
| "Two abstract-only author lists were readable only from another paper's reference list" | **held then; resolved by a different route now** | section 4, VAR-252/253. |
| "No sentence should say the critiques come from outside that field: five of the groupings share authors" | **holds; five by my count, or eight pairs of twelve** | section 5. |

---

## 7. The agent D items I was asked to check (all out of block)

### 7.1 The reclassification direction — two findings, not one

**Finding 1: the observed-direction half holds.** Among the series that report a
direction, reclassification is dominated by upgrades, while the projection puts 93 per
cent of its movement on the benign side. That much is in the sources.

**Finding 2: "the chapter's reclassification figure points the wrong way" does not
follow, and "the opposite of every observed series" is not supportable.** Two reasons,
below. A figure redrawn by flipping the arrow would be as wrong as the one it replaced.

What I verified:

- **The projection, VAR-025, PMC8059334 L50.** Every figure checks out: a projection
  that up to 5,200 of 16,965 unique splicing variants of uncertain significance, 31 per
  cent, could reach a likely-pathogenic or likely-benign classification with RNA
  evidence, of which 4,851 (93 per cent) would land likely benign and 389 (7 per cent)
  likely pathogenic. The 16,965 denominator also appears on L41 and L51. **What the 93
  per cent is:** the result of asking what would happen to each variant in that
  database if one evidence point toward pathogenicity, and separately one toward benign
  effect, were applied. It describes where that laboratory's uncertain splicing
  variants already sat relative to its thresholds, not which way RNA results come out.
  VAR-025's claim says exactly that in its last sentence. The record is sound; the risk
  is in how a figure uses it.
- **VAR-296, PMC12547740 L12 and L23.** Exact: 202 suspected splice-altering variants,
  a splicing effect in 128 of 202 (63 per cent), and of the 177 previously uncertain,
  96 reclassified (54 per cent) with 85 upgraded (48 per cent). L23 confirms ACMG/AMP
  without naming a version, and confirms that variants reached testing because a
  prediction tool flagged them, which is the selection the record's note describes.
- **VAR-299, PMC12954937 L10.** Exact: 30 of 38 reclassified (79 per cent), 18 from
  uncertain to pathogenic or likely pathogenic, one likely pathogenic upgraded to
  pathogenic, 11 downgraded to likely benign, 3 unchanged on inconclusive RNA and 5 for
  want of other evidence. L16 confirms the unversioned framework.
- **VAR-303, PMC11919142 L43 and L47.** Exact: 23 of 31 uncertain variants (74 per
  cent) to likely pathogenic, a diagnosis for 34 families comprising 60 patients, and
  five variants with splicing anomalies left uncertain because the construct result was
  unclear. L43 confirms generic ACMG/AMP combined with the Australasian consortium's
  recommendations.
- **VAR-306, PMC11437130 L36.** Exact, including the internal inconsistency the record
  flags: the line reports 8 uncertain variants abnormal in the assay and then 9
  reclassified to likely pathogenic, with 2 to likely benign, out of 42 uncertain
  variants assayed; and separately 28 of 34 conflicting-interpretation variants to
  likely benign, with 1 to likely pathogenic. The restriction of benign functional
  evidence to synonymous and intronic variants is on the same line.
- **VAR-307, 3715694 L1** (abstract-only; I opened it because the notes cite it as one
  of the opposing series). The abstract gives 74 families, informative assay data for
  96 per cent of cases, reclassification of 75 per cent of variants and a genetic
  diagnosis for 64 per cent of recruited cases — and **no up-or-down split at all**.
  VAR-307's claim matches the abstract on every figure. So this record cannot be
  counted on either side of a direction argument.

**Why finding 2 holds.** Of the five observed records the notes line up: four are
upgrade-dominated (VAR-296, VAR-299, VAR-303, and VAR-306 within its uncertain set at 9
up against 2 down); **VAR-306's larger component runs the other way**, 28 of 34
conflicting variants to likely benign from a calibrated assay, as its own note says;
and **VAR-307 reports no direction**. And the two kinds of quantity are not
commensurable: the projection's denominator is an entire laboratory database of
uncertain splicing variants, unselected, while every observed denominator is variants
chosen for RNA testing because a predictor or a position suggested spliceogenicity —
PMC12547740 L23 states the prediction rule used to select them. VAR-296's and
VAR-299's notes both say this and VAR-296's forbids lining them up. A figure that puts
the projection's two-sided split on one axis with observed upgrade fractions is
comparing a database-wide threshold census with a set of enriched referrals.

### 7.2 The guideline wording changed in peer review, narrowing a code — **holds**

I read both sides. The preprint's abstract (med_0ed2036e6c0d L15) offers the benign
code for RNA results showing no splicing impact in three classes of variant: intronic,
synonymous, and missense once protein functional impact has been excluded. The
published abstract (165536344 L1) offers the same code for the first two classes only;
the missense condition is absent. So the narrowing is real. VAR-282's claim is scoped
to the published **abstract**, which is the only readable published text: that record's
`meta.json` gives pmcid PMC10357475 and the full text is not in the corpus, so whether
the published body keeps the missense case is unknown. A chapter sentence that
generalised from the abstract to the published recommendations would exceed what can
be checked here.

### 7.3 The calibration is not an external check — **holds, and understates one link**

The calibration paper PMC13753216's byline is Canson, Wiggins, Velasco-Sampedro,
Pearson, Walker, Spurdle. The recommendations' byline I read is the **preprint's**
(med_0ed2036e6c0d L2) — Walker, de la Hoya, Wiggins, Lindy, Vincent, Parsons, Canson,
Bis-Brewer, Cass, Tchourbanov, Zimmermann, Byrne, Pesaran, Karam, Harrison, Spurdle —
because the published record is abstract-only and carries no author list, and VAR-281's
own note says its list came from that preprint line. Shared: **Walker, Wiggins, Canson,
Spurdle — four**, as the notes say. A sentence saying the recommendations "were later
calibrated" would imply a check that did not happen.

**The notes' next sentence understates.** It says one further author links the
recommendations to the inter-laboratory concordance records. The concordance paper is
PMC5600649, whose byline (L3) is Harrison, Dolinsky, Knight Johnson, Pesaran, Azzariti,
Bale, Chao, Das, Vincent, Rehm. **Three** of those are on the recommendations:
Harrison, Pesaran and Vincent. Matching by name and initial is this project's reading,
not the documents', but three matches in one small field is not something to wave
through.

I also checked the calibration figures the notes quote, since they are the chapter's
best new material. PMC13753216 L138 gives a likelihood ratio of 80.04 (11.39–562.24)
with 27 of 28 pathogenic reference variants in the ≥ 80 per cent band; L135 gives 0.02
(0.00–0.30) with 76 benign in the ≤ 20 per cent band; L136 gives the band above 20 and
below 50 per cent as 5 benign and no pathogenic variants, likelihood ratio 0.26
(0.02–4.62), with "no evidence" in the strength column; and L123 is body text, not a
caption, carrying both the strong bands and the suggestion to apply no evidence to the
two middle bands. So those anchors are not caption-only and the no-evidence wording is
the source's own.

### 7.4 Three answers to the threshold question in one period — **holds**

- Derived bands: VAR-291 and VAR-292, verified in 7.3 — strong evidence at 80 per cent
  and at 20 per cent, no evidence in between.
- No threshold at all: VAR-312, PMC12547740 L79. That laboratory states on the line
  that although thresholds have been suggested within the ACMG criteria it set no
  criterion of its own for how much abnormal splicing was required and decided
  case by case, and the line then gives the examples the claim names, including the
  variant upgraded because complete loss of function would not be survivable, one at
  about 50 per cent abnormal splicing, and seven in one gene upgraded on phenotype.
  One wording detail: the source writes the gene name without the trailing digit that
  the record's claim gives it.
- Residual full-length transcript with no percentage: PMC11919142 L47, the five
  variants left uncertain. Verified.

Three different laboratories, same period, three rules.

### 7.5 How rarely the assay is eligible — **holds, exactly**

PMC12966700 L10: 1,987 unique variants reported; 11.4 per cent putative splicing
variants, 68.2 per cent with sufficient blood expression, 83.0 per cent in
loss-of-function genes, 98.9 per cent in characterised genes; **152 of 1,987, 7.6 per
cent, eligible on all four criteria at once**; 54 of those 152 uncertain, which is
**5.2 per cent of the 1,035 uncertain variants reported**; nine cases recruited, 5 of 7
uncertain variants upgraded and 2 unchanged. VAR-308's claim matches on every figure.
VAR-300's 8 of 38 unchanged, with 3 inconclusive and 5 for want of other evidence, is
verified above on PMC12954937 L10.

---

## 8. Residual gaps

- **VAR-252 and VAR-253** are abstract-only with no byline anywhere in the corpus, so
  their author lists cannot be verified here at all, and section 5's rows for them are
  marked accordingly. Both `meta.json` files name a pmcid that does not resolve as a
  document by direct path; that negative is scoped to that one route.
- **The server behind bio_26c83eb86c4f** rests on a DOI redirect host, because the
  landing page refused the request and the document body carries no server line. It is
  good enough to say the records' field is probably right and the corpus field wrong,
  not good enough to close the question.
- I did not read the chapter, per the brief, so nothing above is a finding about
  chapter prose. Section 7.1's remarks about a figure are about what the records can
  and cannot support, not about what the figure currently draws.
