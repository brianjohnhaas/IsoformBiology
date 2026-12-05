# Chapter 11 records review — block A (PRO-001 to PRO-056, 46 records)

Reviewer: records against sources. Read-only on the repository; `research/11-transcript-to-protein.yml` not edited.

Twelve documents, **21 distinct cited lines**. Each cited line was dumped whole to its own file in my own
scratch subdirectory and read from there. Method disclosure, undeclared shared anchors and the conclusions I
reversed are at the end.

## Verdict counts

| verdict | n |
|---|---|
| ok | 25 |
| qualifier lost | 11 |
| scope too wide | 9 |
| direction reversed | 1 |
| number wrong | 0 |
| source metadata wrong | 0 |
| tier wrong | n/a — not one of my 46 carries a tier to be wrong; 46 written below |
| cannot check | 0 |

**The arithmetic is clean.** Every figure in all 46 claims sits on its cited line with the source's own
denominator, unit, cohort and arm. The two near-misses are both the paper disagreeing with itself, not the
record disagreeing with the paper (PRO-002, PRO-034), and in both cases the record quotes the line it cites
correctly. All 46 quotes verify byte-exact at the cited line; I recomputed that independently of
`verify_claims.py`, as a by-product of the span-overlap arithmetic below.

**The defects are where the dispatch said they would be.** Eighteen of the 21 non-ok verdicts turn on a
sentence about the evidence rather than about the biology: which arm a figure came from (PRO-045), a threshold
read as a flag (PRO-036, PRO-044), a stated capability written as a demonstrated result (PRO-047), an ectopic
construct standing in for a splice choice (PRO-049, PRO-050), an either/or the paper does not draw (PRO-038),
a quote that audits a different sentence from the one its claim makes (PRO-037), an inferred coefficient
written as a measurement (PRO-021), a line that does not carry what rests on it (PRO-041), a generalised
database name (PRO-054), and a species or sample panel dropped (PRO-022, PRO-023, PRO-025, PRO-030, PRO-031,
PRO-032, PRO-056). The remaining three (PRO-026, PRO-052, PRO-053) are about the content.

## Verdict table

| id | verdict | one-line reason |
|---|---|---|
| PRO-001 | ok | 70 % / 9 % on L15; human confirmed at L17 and the L63 section heading |
| PRO-002 | ok | 35,082 is the abstract's figure; Results say 35,083 — note below |
| PRO-003 | ok | 72 % of variable C-termini, verbatim scope |
| PRO-004 | ok | 17 % of internal sequence changes; "ragged codons" is their coinage |
| PRO-005 | ok | same paper's second arm; independence note is one-sided (see PRO-386) |
| PRO-010 | ok | the abstract's own framing, "plays a direct role in" start codon selection |
| PRO-011 | ok | leaky scanning from very short leaders; prior-art note below |
| PRO-012 | ok | alternative initiation tunes relative abundance |
| PRO-013 | ok | VHL 5′ UTR deletion shifts toward the shorter form |
| PRO-014 | ok | 9,951 / 4,153 / 745 exact; mouse fibroblasts named |
| PRO-015 | ok | the source's "tended to" preserved as "generally" |
| PRO-016 | ok | over half the variance; in-sample model fit — note below |
| PRO-020 | ok | distal: lower stability, greater translational efficiency; "one mouse cell line" right |
| PRO-021 | qualifier lost | the element effects are inferred, not measured per element |
| PRO-022 | scope too wide | drops "alternative" from the subject of the finding |
| PRO-023 | scope too wide | mouse *Pten* in mouse cells; "longest" overstates L53 |
| PRO-024 | ok | methodological concern correctly attributed to those authors |
| PRO-025 | qualifier lost | one mouse line, one dose, one duration; opening clause is book-voice |
| PRO-026 | qualifier lost | "preferentially" dropped, and exclusivity moved onto the motifs |
| PRO-027 | ok | the source's "can evade" softened only slightly; note below |
| PRO-030 | scope too wide | four reanalysed Ribo-seq datasets, human = glia and glioma only |
| PRO-031 | qualifier lost | the 40 % is over those specific sample comparisons |
| PRO-032 | scope too wide | microexon enrichment is scoped to glia versus glioma |
| PRO-033 | ok | average shotgun run cannot resolve variants and isoforms |
| PRO-034 | ok | L14 figures exact; L21 states them differently — note below |
| PRO-035 | ok | ~80 % / ~20 % exact; denominator note below |
| PRO-036 | qualifier lost | the subset is a stated expression threshold, not "read end to end" |
| PRO-037 | qualifier lost | the quote audits a different sentence from the claim's substance |
| PRO-038 | qualifier lost | the paper offers a measurement reason too, on L38 |
| PRO-040 | ok | 3, 18 and 22 bp between constitutive exons 4 and 6, from body text |
| PRO-041 | scope too wide | L39 carries only the exons' location at the gene's 3′ end |
| PRO-042 | ok | tissue specificity and differences among cancer types |
| PRO-043 | ok | muscle-enriched, in normal brain, lost in glioma |
| PRO-044 | qualifier lost | the 89 lines / 66 % figure carries an expression threshold |
| PRO-045 | scope too wide | ten-line fragment-analysis arm, and "never used" is contradicted in-file |
| PRO-046 | ok | proposal preserved as a proposal |
| PRO-047 | qualifier lost | 1 bp is a discussion-stated capability; nothing below 3 bp was resolved |
| PRO-048 | ok | stop codon in the 22 bp exon; direction of the three residues correct |
| PRO-049 | qualifier lost | tagged ectopic constructs in one cell line, by cycloheximide chase |
| PRO-050 | scope too wide | overexpression of cDNA, not a splice shift |
| PRO-051 | ok | proposal correctly flagged as a possibility; independence one-sided |
| PRO-052 | direction reversed | source maps a→3K, b→2K; the claim's parallel lists invert it |
| PRO-053 | qualifier lost | the source's hedge "essentially" removed |
| PRO-054 | scope too wide | one named database and certain exons, generalised |
| PRO-055 | ok | shortest transcript, longest protein, verbatim scope |
| PRO-056 | scope too wide | mouse tissue panel; "the solid organs" contradicts heart |

## The defects that would most change what the chapter says

### 1. PRO-045 — the arm, and a contradiction already inside this file

```
PRO-045  scope too wide
  claim says: "Most of the arithmetically possible combinations are never used. Eight could be
               built from three optional exons; three were found."
  source says: the three-isoform count belongs to the capillary-electrophoresis fragment-analysis arm,
               which L20 opens by stating it was run on ten selected lung cancer cell lines. In that
               arm the 18 bp microexon was consistently absent. The RNA-seq arm of the same paper, at
               L17, detects the ex4:18bp junction in one of 135 lines (NCI-H2106). The paper's own two
               arms therefore give three and four.
  lines read: PMC12207440 L17, L20, L21
```

"Never used" is the load-bearing phrase and it fails in two directions. Within this chapter's own file,
**PRO-288** measures the extra-long form carrying both the 18 and the 22 bp exons as a *major* product in 96
prostate cDNA samples, abundant enough that two separate inclusion indices had to be computed for it. Neither
PRO-045 nor PRO-044 carries a note about PRO-288, and PRO-288 does not name them. A chapter sentence built on
PRO-045 would assert that one of these forms does not exist while another record in the same file measures it
as a major product.

### 2. PRO-052 — the one mapping in this literature that is known to flip

```
PRO-052  direction reversed
  claim says: "labels the three transcripts a, b and c, and the three proteins by what they end in:
               two lysines, three lysines, or proline-lysine-glutamate"
  source says: L41 maps the three transcripts to the three protein names in order — a to the
               three-lysine form, b to the two-lysine form, c to the proline-lysine-glutamate form.
               The claim's two lists, set side by side, read a to two lysines and b to three.
  lines read: bio_ea2f2a326e66 L41, L242
```

Read alone the claim is defensible, because "or" can introduce an unordered set, and that is why I did not
settle on this verdict immediately. What settles it is that **PRO-291**, from L242 of this same document,
records that *a and b are swapped between the 1994 scheme and this one, while c is stable* — so the a/b pair
is precisely the one place in this literature where an ordering slip is already known to happen, and this
claim presents it in the swapped order. A writer aligning the two lists gets the collision PRO-291 exists to
warn about.

Two further things PRO-052 does not carry. **PRO-294** records that this scheme states its own exclusion of
the human 3 bp exon, so it cannot be applied to the four-junction human results of PRO-040 to PRO-047 without
extension; PRO-052 presents it as a scheme that settles the confusion. And the scheme is explicitly shared
between mouse and human, which the claim does not say.

### 3. PRO-050 and PRO-049 — an ectopic construct standing in for a splice choice

```
PRO-050  scope too wide
  claim says: "Shifting the ratio toward the more durable form helped cells survive and grow without
               enough oxygen, which makes the splice choice consequential rather than merely correlated."
  source says: the intervention is three stable U87MG glioblastoma lines carrying FLAG-RPS24L,
               FLAG-RPS24S or empty vector, sitting 40-fold above and 30-fold below the control
               long-to-short ratio in both normoxia and hypoxia (L42). Splicing itself was never
               perturbed, and L44 states the conclusion about overexpressing each form, hedged to
               "suggest".
  lines read: bio_0dd5ca6372bc L42, L44, L49
```

The final clause is the project's own judgement and the experiment does not license it: an overexpressed cDNA
shows what the protein does, not that the cell's choice of splice site is consequential. That clause is also
kind 3 under SCHEMA — book-voice or nothing, never behind the citation.

```
PRO-049  qualifier lost
  claim says: "The two protein forms are not equally durable ... they lasted equally long in normal
               oxygen and unequally when oxygen was low."
  source says: the protein half comes from a cycloheximide chase on the FLAG-tagged overexpression
               lines in U87MG, and the body text at L40 opens by saying why: the available antibodies
               cannot tell the endogenous short and long forms apart, because they differ by three
               amino acids. The endogenous proteins have not been compared. The mRNA arm, by
               actinomycin D and RT-qPCR, is endogenous.
  lines read: bio_0dd5ca6372bc L39, L40, L49
```

Direction within it is right: the short form loses stability after 12 and 24 h of hypoxia while the long form
is unchanged throughout.

### 4. PRO-036, PRO-044 and PRO-047 — thresholds and capabilities read as results

```
PRO-036  qualifier lost
  claim says: "Restricted to the genes expressed highly enough to be read end to end"
  source says: L21 defines the subset as the proteins with the highest proteomics sequence coverage,
               which it in turn defines by a numeric floor on transcript-level expression (log2 RPKM
               of at least 7). It is a stated threshold on RNA abundance, not a statement that those
               proteins were sequenced end to end.
  lines read: PMC10713452 L21
```

```
PRO-044  qualifier lost
  claim says: "a third appeared in 89 lines or 66 per cent"
  source says: L17 gives that count only above a stated floor, "using a >2% expression threshold". The
               panel is also 135 non-small cell lung cancer lines from CCLE, not lung cancer cell lines
               generally.
  lines read: PMC12207440 L17
```

```
PRO-047  qualifier lost
  claim says: "Running the fragments out by size separated isoforms differing by a single base."
  source says: L29 is the Discussion, listing the ability to distinguish isoforms differing by as
               little as 1 bp as a key advantage of the method. A 1 bp difference is arithmetically
               possible here — a 22 bp form against an 18-plus-3 form — but no detected pair differed
               by less than 3 bp, and L21 says even that 3 bp separation "was challenging" for the
               qPCR arm.
  lines read: PMC12207440 L20, L21, L29
```

### 5. PRO-038 — an either/or the paper does not draw

```
PRO-038  qualifier lost
  claim says: "the authors offered a reason rather than leaving it as a measurement failure: those
               changes were predicted more often to destabilise the protein."
  source says: the paper offers a measurement reason as well, in the sentence immediately before. L38
               reports that enrichment analysis of the transcript-only variants returned membrane
               protein families, and says that supports the authors' earlier conclusion that peptides
               from such proteins are less amenable to mass spectrometry. The prediction tools classify
               mutations as benign or deleterious rather than as destabilising, and L39's own conclusion
               is hedged to at least a subset.
  lines read: PMC10713452 L38, L39
```

### 6. PRO-030 to PRO-032 — what "in human and mouse" rests on

```
PRO-030  scope too wide
  claim says: "evidence of translation for 40 to 50 per cent of expressed isoforms, and ... 53 per cent
               of expressed human genes and 33 per cent of mouse genes"
  source says: the figures are exact, but L22 states the input: ribosome profiling and matched RNA-seq
               from human and mouse glia and glioma, mouse hippocampus, and mouse embryonic stem cells,
               all of it other groups' published data. The human side is glia and glioma samples only.
               This is a reanalysis, not a survey.
  lines read: PMC7156646 L10, L21, L22
```

```
PRO-031  qualifier lost
  claim says: "About 40 per cent of the splicing changes seen in RNA were matched by a change in how
               much the isoform was translated."
  source says: the differential splicing analysis runs between those same few sample pairs, so the 40
               per cent is a statistic over them, not a property of mammalian transcriptomes.
  lines read: PMC7156646 L10, L22
```

```
PRO-032  scope too wide
  claim says: "The changes that carried through to translation were disproportionately microexons"
  source says: L10 attaches both the preserved direction and the microexon enrichment to the orthologous
               cassette exons, and scopes the enrichment to one comparison, glia against glioma. The
               claim detaches the enrichment and drops the comparison.
  lines read: PMC7156646 L10
```

### 7. PRO-022 and PRO-023 — the 3′ UTR pair

```
PRO-022  scope too wide
  claim says: "in that cell type the three-prime untranslated region mattered less than other parts of
               the transcript"
  source says: the subject of the finding is the alternative, isoform-differing stretch of 3′ UTR, and
               the ground for it is that decay and translation rates were highly correlated between the
               proximal and distal isoforms of the same gene. Nothing here bears on what a 3′ UTR does.
  lines read: PMC3847777 L7
```

```
PRO-023  scope too wide
  claim says: "The PTEN transcripts carrying the longest untranslated tails, and therefore the most
               microRNA sites, were the stable ones and supplied most of the protein."
  source says: the gene is mouse Pten and the work is in mouse cells — L14 lists NIH3T3, mouse mammary
               embryonic fibroblasts, NMuMG and two mouse prostate lines, with three human lines
               alongside; the decay time course at L53 is in NMuMG. "Longest" also overstates it: the
               3.3 kb and 5.5/6.1 kb isoforms had statistically identical half-lives, 258 and 254 min,
               both longer than the 300 nt isoform's 186 min. The abstract's word is "longer".
  lines read: PMC6212768 L6, L13, L14, L53, L54
```

### 8. The smaller ones

```
PRO-021  qualifier lost
  claim says: "the strongest single element was the microRNA site"
  source says: L7 calls them the elements with the greatest *implied* influence, and the sentence before
               says the diversity of alternative 3′ UTRs enabled the inference and evaluation of such
               elements. The 32 % and 4 % are inferred coefficients, not measured per-site effects.
  lines read: PMC3847777 L7
```

```
PRO-025  qualifier lost
  claim says: "Arsenic exposure shortened three-prime untranslated regions across the transcriptome"
  source says: L15 gives one system and one protocol — mouse NIH3T3 cells, 250 microM sodium arsenite
               for 1 h, with recovery sampled at 4, 8, 12 and 24 h. The claim's opening clause, "Stress
               resolves part of the disagreement by showing when the choice matters", is the project's
               judgement about other records and is stated by nobody.
  lines read: PMC5995920 L7, L15
```

```
PRO-026  qualifier lost
  claim says: "TIA1 bound uracil-rich stretches that sit only in the extended part"
  source says: L7 says the protein interacts *preferentially* with the alternative 3′ UTR sequence. The
               claim drops that hedge from the binding and moves an exclusivity onto the location of the
               motifs instead.
  lines read: PMC5995920 L7
```

```
PRO-037  qualifier lost
  claim says: "That similarity is the load-bearing comparison, because it means the alternative isoform
               is not harder to find than the constitutive one"
  source says: the quote recorded for it is L14's statement that most frame-preserving alternatively
               spliced isoforms are translated — a different sentence stating a different thing. The
               claim's substance is L14's separate observation of comparable detection rates for
               constitutive and alternative junction peptides, which is on the same line, so the anchor
               holds but the quote does not audit the claim. "Load-bearing" is the project's own
               judgement and SCHEMA kind 3.
  lines read: PMC10713452 L14, L21
```

```
PRO-041  scope too wide
  claim says: "Those three exons sit at the end of the coding sequence, which is why including or
               excluding them changes the last few amino acids rather than an internal domain."
  source says: L39 is Discussion background and carries only that the gene contains three consecutive
               microexons at its 3′ end, with its citation attached to the sentence after. Neither the
               coding-sequence location nor the consequence for the protein is on this line. The
               consequence is anchored elsewhere in the file, at PRO-048 and PRO-285.
  lines read: PMC11162997 L39
```

```
PRO-053  qualifier lost
  claim says: "no previous system distinguished the proteins at all"
  source says: L242 says such an approach was *essentially* absent. That hedge is the authors' and the
               claim removes it.
  lines read: bio_ea2f2a326e66 L242
```

```
PRO-054  scope too wide
  claim says: "the reference databases number this gene's exons differently from one transcript to
               the next"
  source says: L242 names one database as its example and restricts the problem to certain exons. It
               also makes a second point the claim drops, which is the sharper one: the same transcript
               is given different numbers in mouse and in human.
  lines read: bio_ea2f2a326e66 L242
```

```
PRO-056  scope too wide
  claim says: "with one prevailing in heart, another in brain, and the third across blood and the
               solid organs"
  source says: L41 names five tissues for the third form — blood, kidney, liver, lung and spleen — not
               a class. Heart is a solid organ and is where the first form predominates, so the claim's
               phrasing contradicts its own first clause. The panel is also mouse: the methods at L75
               state that the RNA came from mouse blood, brain, heart, lung, kidney and spleen, with
               human material limited to blood, brain, heart and spleen. The claim names no species.
  lines read: bio_ea2f2a326e66 L41, L75
```

## Source metadata and the preprint question

**No source-metadata defect in any of the 46 records.** I read `meta.json` whole for all twelve documents
(`paperclip grep` on `meta.json` returned "no matches found" for every one of them, which is a failed read and
not a finding; `cat` worked). For the ten PMC documents, `doi`, `journal` and `pub_year` match the record
field for field, and every one carries `source: pmc`, so none is a preprint wearing a journal byline.

**The preprint handling in this block is correct, which is worth stating given the chapter whose nine records
were not.** Nine of my 46 read preprint lines: PRO-048 to PRO-051 from `bio_0dd5ca6372bc` (bioRxiv
10.1101/2023.09.25.559338, posted 2023-09-25) cited as FEBS Letters 2024, and PRO-052 to PRO-056 from
`bio_ea2f2a326e66` (bioRxiv 10.1101/2025.03.28.645676, posted 2025-03-28) cited as Brain 2026. All nine carry
`preprint: true`, `metadata_source: crossref`, and a note saying in terms that the lines read were the
preprint's while the citation names the version of record. That is exactly what SCHEMA requires.

Four bookkeeping consequences, none of them a record defect:

- **`ALLOCATION.md` has `magadi2025rps24` on the wrong list.** It appears among the seventeen preprint-only
  sources, where the file says the bibliography emits `@misc` and "the prose must not describe them as
  published". But `references.bib` line 5904 emits `@article` with `journal = {Brain}`, `year = {2026}`,
  `doi = {10.1093/brain/awag166}`, and PRO-052 to PRO-056 carry that DOI. It belongs on the "fifteen read in
  one version and cited as another" list, beside `kerry2024rps24hypoxia`, which is there already. PRO-282's
  note asks the orchestrator to repoint PRO-052 to PRO-062 to the journal DOI; the live records show that was
  done, so it is `ALLOCATION.md` that is stale, not the records.
- PRO-052's claim calls the scheme "published". With the Brain DOI in place that is now true, but it was the
  sentence the `@misc` rule forbade, so it is worth one check after any bibliography regeneration.
- The Magadi byline in the records carries 23 names; the preprint's `meta.json` carries 15, in a different
  order, without eight of the recorded names. That is consistent with Crossref returning the journal
  version's list and is the right byline for the bibliography, but it means the author list in the record
  cannot be checked against the document read.
- `source.year` is consistent with every claim sentence: not one of the 46 claims contains a year at all.

## Sentences about the evidence that no record in this block declares

The dispatch's eighth pass computes this across all 316. These four sit wholly or partly inside block A. **Two
of them are already declared on the other side only**, which is the asymmetry SCHEMA warns about; the other
two are declared nowhere.

1. **PRO-005 is one-sided.** PRO-386 exists to say that the long-read-predicted proteome on which the
   mechanism-to-region comparison was repeated came from a group sharing Biosurfer's last author plus two
   further co-authors. PRO-005 is the record that states the repeat, and it carries no note. A writer reading
   PRO-005 alone writes corroboration.
2. **PRO-051 is one-sided.** PRO-302's note says in terms that PRO-051 records the same lysine proposal, that
   it is four years older from the same laboratory, and that the chapter must not present the two as two
   groups. PRO-051 says nothing. PRO-048 to PRO-051 sit inside the hypoxia strand that PRO-302, PRO-304,
   PRO-307, PRO-308, PRO-316 and PRO-317 also belong to — one laboratory — and none of my four says so.
3. **PRO-040 to PRO-043 and PRO-044 to PRO-047 are the same group, declared on neither side.** The bylines at
   L3 are Park, Nam, Kim, Chung (PMC11162997, Catholic University of Korea) and Nam, Tian, Park, Chung
   (PMC12207440, the same institution plus a Wistar Institute address). Three authors in common, the same
   institution, and the second paper builds on the same AS-CMC database the first one published. Neither set
   of records mentions it, so a chapter sentence can present a 2024 marker claim and its 2025 extension as two
   readings. PRO-285 to PRO-287, from a third paper by Park, Nam, Jung, Tian and Chung, make it three.
4. **Bin Tian is on Zheng 2018 and Nam 2025, declared nowhere.** `Tian, B.` appears in the byline of
   PMC5995920 (PRO-025 to PRO-027, Rutgers) and of PMC12207440 (PRO-044 to PRO-047, whose L5 gives the Wistar
   Institute address). The affiliation block is consistent with one investigator having moved, but **this is a
   name-string match plus an affiliation block, which is this project's reading and not either document's**,
   so it should be recorded as a question rather than asserted. It matters because PRO-025 to PRO-027 are the
   chapter's polyadenylation-under-stress strand and PRO-044 to PRO-047 are its microexon measurement strand,
   and the chapter would otherwise treat them as unrelated.

## The 46 tiers

**On the dispatch's correction.** The brief said no record in this file declares a tier; the correction said
the tier lives inside `note:` as `tier: <description>`, that 253 of 316 records have one, and that only
PRO-001 to PRO-005 and PRO-010 to PRO-012 of my block lack one. The correction is right about the file and
too narrow about this block. The position:

- 316 records, 277 with a `note:`, **253 with `tier:` inside it** — the convention is exactly as the
  correction describes.
- **63 records carry no `tier:` anywhere, and they are almost contiguous: PRO-001 to PRO-065, plus eight
  scattered later ones (PRO-346, PRO-369 to PRO-371, PRO-374, PRO-375, PRO-381, PRO-385).** That looks like
  the output of the chapter's first research pass, written before the convention was adopted.
- **All 46 of block A sit inside that run.** The string `tier` does not occur anywhere in the raw YAML of
  PRO-001 to PRO-056 — not in a note, not under any other key. Only 10 of my 46 have a `note:` at all
  (PRO-034 and PRO-048 to PRO-056), and those notes carry preprint and restatement caveats, no tier.
- So block A accounts for 46 of the 63 missing tiers, and block B inherits the rest of the run
  (PRO-057 to PRO-065).

**Nothing was overwritten.** I wrote 46 tiers and every one was written where there genuinely was none, which
is what the correction asks for; it happens to be the whole block. No existing tier text was displaced, and
`tier wrong` is not assessable here because there is no tier to be wrong — which is why that row of the
verdict table is `n/a` rather than zero.

These are written from what each source actually did. Four say what I could not establish instead of naming a
method, as the dispatch asks. None of the three isoform-biology strings fits most of this block, because most
of it is annotation, measurement and nomenclature work with no isoform to perturb.

Biosurfer, PMC12047184 — lines read whole: L13, L14, L15, L17, L58, L59, L60, L63, L64, L65:

- PRO-001 `tier: annotation-wide computational comparison, no experiment` — GENCODE v42 basic, each
  alternative protein isoform against its gene's APPRIS principal isoform.
- PRO-002 same.
- PRO-003 same.
- PRO-004 same.
- PRO-005 `tier: the same computational comparison re-run on one cell line's long-read-predicted proteome`
  — WTC-11, named at L58, through the authors' own proteogenomics pipeline on previously published reads.

Ly, PMC13219423 — lines read whole: L5, L6, L7, L11:

- PRO-010 `tier: read from the abstract and the introduction only; the abstract states demonstration but I
  did not open the experiments`
- PRO-011 same.
- PRO-012 same.
- PRO-013 same.

Wang, PMC4965872 — lines read whole: L5, L6, L7, L12, L13:

- PRO-014 `tier: transcriptome-wide measurement in one mouse cell type, no perturbation` — polysome
  profiling combined with high-throughput mRNA 5′ end sequencing in murine fibroblasts.
- PRO-015 same.
- PRO-016 `tier: regression model fitted on the same dataset whose features it uses` — L13 says the features
  were identified in this study, so the variance explained is in-sample.

Spies, PMC3847777 — lines read whole: L6, L7, L8:

- PRO-020 `tier: genome-wide decay and translation-rate measurement in one mouse cell line, no perturbation`
  — murine 3T3; the method is named in the abstract, which is the only part I opened.
- PRO-021 `tier: cis-element effects inferred from that measurement, not measured per element`
- PRO-022 `tier: the authors' own summary judgement of their measurement`

Thivierge, PMC6212768 — lines read whole: L5, L6, L7, L13, L14, L49 to L54:

- PRO-023 `tier: isoform-resolved stability and protein-contribution measurement at one locus in mouse
  cells` — northern blot plus isoform-specific RT-qPCR decay time course in NMuMG, with reporter and
  miRNA-perturbation work in NIH3T3.
- PRO-024 `tier: the authors' methodological conclusion, not a measurement`

Zheng, PMC5995920 — lines read whole: L1 to L8, L15:

- PRO-025 `tier: transcriptome-wide polyadenylation profiling in one mouse cell line under one stress` —
  NIH3T3, 250 microM sodium arsenite for 1 h with recovery to 24 h.
- PRO-026 `tier: protein-RNA binding correlated with decay, no perturbation of the binding`
- PRO-027 `tier: transcriptome-wide association between site choice and surviving the clean-up`

Reixachs-Solé, PMC7156646 — lines read whole: L9, L10, L11, L21, L22:

- PRO-030 `tier: reanalysis of four published ribosome-profiling datasets, no new measurement` — human and
  mouse glia and glioma, mouse hippocampus, mouse embryonic stem cells, with 929 single-ORF human genes as
  positive controls.
- PRO-031 same.
- PRO-032 same, and the microexon result belongs to the glia-versus-glioma comparison alone.

Sinitcyn, PMC10713452 — lines read whole: L14, L21, L38, L39, L40:

- PRO-033 `tier: the authors' statement of the limitation their method addresses`
- PRO-034 `tier: deep bottom-up proteome measurement across six human cell lines` — six proteases, extensive
  chromatographic fractionation, three fragmentation methods, about 2,500 mass-spectrometry runs.
- PRO-035 `tier: protein-level detection rates compared against matched RNA-seq from the same cell lines`
- PRO-036 same, restricted to the genes above the stated transcript-expression threshold.
- PRO-037 `tier: this project's reading of that comparison, not a statement by the authors`
- PRO-038 `tier: computational prediction offered as a post-hoc explanation`

Park, PMC11162997 — lines read whole: L1 to L8, L14, L17, L39:

- PRO-040 `tier: annotation and junction-read analysis of one locus, no perturbation`
- PRO-041 `tier: background statement in the discussion, carrying a citation to earlier work`
- PRO-042 `tier: isoform-resolved expression survey across tissues and tumour types, no perturbation`
- PRO-043 same.

Nam, PMC12207440 — lines read whole: L1 to L7, L17, L20, L21, L29:

- PRO-044 `tier: isoform-resolved junction-read counts over a named cell-line panel` — 135 non-small cell
  lung cancer lines from CCLE, above a stated expression floor.
- PRO-045 `tier: capillary-electrophoresis fragment analysis of ten selected lung cancer cell lines`
- PRO-046 `tier: drug treatment of KRAS-mutant lines with an isoform-resolved readout, proposed as a
  biomarker and not validated as one`
- PRO-047 `tier: the authors' stated capability for their own method, in the discussion`

Kerry, bio_0dd5ca6372bc — lines read whole: L39, L40, L42, L44, L49:

- PRO-048 `tier: sequence-level consequence of a cassette exon, stated by the authors` — preprint lines.
- PRO-049 `tier: stability measured on epitope-tagged ectopic constructs in one cell line` — cycloheximide
  chase on the tagged lines in U87MG, because no antibody resolves the endogenous forms; the mRNA arm is
  endogenous. Preprint lines.
- PRO-050 `tier: overexpression of each isoform separately, with a survival and growth phenotype` — not a
  perturbation of splicing. Preprint lines.
- PRO-051 `tier: proposal by the authors, not a measurement` — preprint lines, and the same laboratory raised
  it four years earlier (PRO-302).

Magadi, bio_ea2f2a326e66 — lines read whole: L41, L75, L242:

- PRO-052 `tier: nomenclature proposal by the authors` — preprint lines.
- PRO-053 `tier: the authors' account of why the existing names fail` — preprint lines.
- PRO-054 same.
- PRO-055 same.
- PRO-056 `tier: isoform-resolved droplet digital PCR across a mouse tissue panel, no perturbation` —
  probe specificity validated against plasmids carrying human and mouse isoform sequences; human material
  limited to blood, brain, heart and spleen. Preprint lines.

### The tiers I could not write honestly

Four records — PRO-010 to PRO-013, all of Ly — rest on the abstract line L6, and I opened only L5 to L7 and
L11. The abstract uses demonstration verbs throughout and L11 sets up the question the paper answers, but I
did not read a single experiment, so the tier says "read from the abstract and the introduction only" rather
than invent a method. Six more are honest but thinner than I would like: PRO-020 to PRO-022 take their method
from the abstract, which does at least name it, and PRO-030 to PRO-032's input list comes from L22 rather
than from reading the pipeline.

## Notes the prose will need, sorted into SCHEMA's three kinds

**Kind 1, a missing fact, anchorable and promotable:**

- PRO-002: the paper gives two different pair counts. The abstract (L15) says 35,082; the Results (L64) say
  35,083 pairs across 11,815 genes, with 8,166 of 19,981 single-isoform genes excluded. The record cites the
  abstract correctly. L64 also establishes that each pair is an alternative isoform against its gene's APPRIS
  principal isoform, which is not what "pairwise comparison" in PRO-001 conveys, and that the release is
  GENCODE v42 basic.
- PRO-034: the same two figures are stated differently in the same paper. L14 gives a million unique peptides
  from 17,717 protein groups at a median coverage of approximately 80 per cent; L21 gives 17,717 unique
  proteins at an overall median of 79.2 per cent. Protein groups and unique proteins are not the same unit.
- PRO-035: the ~20 per cent denominator is exon-exon junctions representing frame-preserving alternative
  splicing events, inclusion and skipping both, not junctions in general.
- PRO-014: the abstract's 9,951 expressed genes and the Results' 10,875 protein-coding genes carrying 22,357
  identified start sites are different denominators (L13). The record's figure matches its line.
- PRO-011: leaky scanning from leaders below 30 nucleotides is Kozak's result, cited at L11 to work from 1991
  and 2022. This paper's contribution is that endogenous transcripts exploit it. Anchorable at L11.
- PRO-040 against PRO-289: the microexon lengths are 3, 18 and 22 bp here and 19 and 22 nucleotides in Gupta
  and Warner. PRO-289's note declares the conflict; PRO-040 does not.
- PRO-056: L41 names liver among the tissues where the third form predominates, but the methods at L75 list
  no liver sample for either species. I report this as an open question, not a defect: L41 says liver and a
  methods list may be partial.

**Kind 2, a rule for the prose, which can never become a claim:** the five threshold and arm findings above
each need the defining number or the arm inside the claim sentence rather than a prohibition in a note —
the expression floor for PRO-044, the transcript-expression threshold defining PRO-036's subset, the ten-line
fragment-analysis arm for PRO-045, the tagged-construct readout for PRO-049, and the overexpression
intervention for PRO-050.

**Kind 3, this project's own judgement, which the book must own in its own voice or not write:** four clauses
are already inside claim sentences, where a gate cannot see them and a citation will appear to carry them —
PRO-002's "so the proportions are a property of what is annotated rather than of one experiment", PRO-025's
"Stress resolves part of the disagreement by showing when the choice matters", PRO-037's "That similarity is
the load-bearing comparison", and PRO-050's "which makes the splice choice consequential rather than merely
correlated". Also kind 3: the Bin Tian identification in item 4 above.

**One thing for `leads`, not for a record.** L12 of PMC4965872 records that Floor and Doudna (2016) reached
the opposite ordering on the question PRO-014 to PRO-016 and PRO-020 to PRO-022 bear on — that 3′ UTR
properties predominate over 5′ UTRs in isoform-specific translational regulation — and that Wang and
colleagues dispute its method as resting on short-read isoform quantification and incomplete start-site
annotation. L12 also cites Spies 2013 (PRO-020 to PRO-022) as a narrower predecessor. No record in this block
holds that dispute, and the chapter will put the 5′ UTR and 3′ UTR results side by side.

## Shared anchors: 54 undeclared pairs, all of them legitimate

My 46 records occupy 21 distinct `(doc_id, line)` positions, of which **twelve carry more than one record**.
I computed byte offsets for every quote within every shared line rather than assuming, by locating each
recorded quote in the line text I had dumped. **Every quote is found byte-exact, and every pair's spans are
disjoint**, so all twelve groups pass SCHEMA's test. The failure is declaration, not double counting: **not
one of my 46 records declares a shared anchor in a note.**

| doc and line | records | pairs | the line is |
|---|---|---|---|
| PMC12047184 L15 | 001, 002, 003, 004, 005 | 10 | the whole abstract |
| PMC13219423 L6 | 010, 011, 012, 013 | 6 | the whole abstract |
| PMC4965872 L6 | 014, 015, 016 | 3 | the whole abstract |
| PMC3847777 L7 | 020, 021, 022 | 3 | the whole abstract |
| PMC6212768 L6 | 023, 024 | 1 | the whole abstract |
| PMC5995920 L7 | 025, 026, 027 | 3 | the whole abstract |
| PMC7156646 L10 | 030, 031, 032 | 3 | the whole abstract |
| PMC10713452 L14 | 033, 034, 037 | 3 | the whole abstract |
| PMC10713452 L21 | 035, 036 | 1 | a summary paragraph |
| bio_0dd5ca6372bc L49 | 048, 049, 050, 051 | 6 | a discussion paragraph |
| bio_ea2f2a326e66 L41 | 052, 056, **057** | 3 | a results paragraph |
| bio_ea2f2a326e66 L242 | 053, 054, 055, **291, 292, 293** | 15 | a supplementary-discussion paragraph |

Two of those cross block boundaries and are the reason this matters:

- **bio_ea2f2a326e66 L242 holds six records, not three.** PRO-291, PRO-292 and PRO-293 each declare the
  sharing — and each names only the other two of that trio. A reviewer reading PRO-291's note concludes that
  three records sit on L242 when six do. PRO-053, PRO-054 and PRO-055, in my block, say nothing at all. Of the
  fifteen pairs on this line, three are declared on both sides and twelve are undeclared. All fifteen are
  disjoint: the six spans begin at offsets 584, 1075, 2075, 2713, 2912 and 3121 of a single paragraph.
- **bio_ea2f2a326e66 L41 holds three records** — PRO-052 and PRO-056 from my block and PRO-057 from block B —
  and none of the three declares it. Spans begin at 215, 683 and 779; disjoint.

## A caption as sole anchor

None found in this block. PRO-040 is the record most at risk, since L17 cites a figure panel in the same
sentence, but the exon lengths are in the body text of L17 itself, not in a legend. PRO-049's supporting
detail — why no endogenous comparison exists — is body text at L40, and the Figure 5 legend at L39
independently states that all those experiments were done in U87MG; so the legend corroborates and anchors
nothing on its own. PRO-001's "human" rests on L17 and on the L63 section heading, not on the L65 figure
legend, which also says it.

## Method, and what I got wrong before handing back

Every cited line, and every line a stated fact rests on, was dumped whole to its own file in
`/tmp/claude-4108/-home-unix-bhaas-projects-GITHUB-MDL-IsoformBiology/4f6be56d-8db6-4eb1-8900-d1eca34f3bc6/scratchpad/blockA/`
and read from there. No corpus read was piped through `head`, `cut` or a truncating `sed`.

**I did truncate my own view of `grep` output, with `awk substr` and `cut -c`, and several stated facts
initially rested on those truncated views.** Every line that now carries a finding has been re-read whole:
PMC5995920 L15, bio_0dd5ca6372bc L39, L40, L42 and L44, bio_ea2f2a326e66 L75, and PMC12047184 L58 to L60 and
L63 to L65. All of them held, which is luck and not a method. Lines I saw only truncated and have therefore
used for nothing are bio_0dd5ca6372bc L43, L46 and L47; PMC5995920 L16; PMC12047184 L22, L26, L27, L56, L57,
L101, L102 and L105; and bio_ea2f2a326e66 L51 and L60. They do not appear in the tier reading lists above.

Reversals — verdicts I reached and then changed:

1. **PRO-002, which I first wrote as `number wrong`** on finding 35,083 at L64 against the claim's 35,082.
   Reversed to `ok`: the cited line is the abstract and the abstract says 35,082. The record is correctly
   anchored and the discrepancy is the paper's own. It became a kind-1 note instead.
2. **PRO-038, first `ok`.** I accepted the claim's framing until I read L38, the line immediately before the
   one cited, and found the authors giving a measurement reason for the same undetected set. The claim's
   either/or is not the paper's.
3. **PRO-047, first `ok`.** I took the 1 bp figure as a result until I read L20 and L21 and saw that the
   smallest separation actually handled was 3 bp, and that the 1 bp statement sits in the Discussion as a
   claimed advantage of the method.
4. **PRO-030 and PRO-031, both first `ok`,** on the grounds that their figures matched the abstract exactly.
   Reading L22 changed both: the study is a reanalysis of four published ribosome-profiling datasets whose
   human arm is glia and glioma, which makes "in human and mouse" much narrower than it reads.
5. **A count I withdrew.** I first reported that only four records in the whole file declare a shared anchor.
   That came from a regex requiring an article before "line", which missed "Shares line L242 with" on PRO-291
   to PRO-293. The corrected statement is in the shared-anchor section: declarations do exist, they are
   concentrated in the later deepening passes, and the ones that exist name only their own cohort.

Four things I wondered about and checked rather than reversed, because the check came before the verdict:
PRO-048's direction, where the premature stop inside the 22 bp exon means the form that *excludes* it is the
longer one — the record is right, and L242 and PRO-296 agree; PRO-052's "or", which could have made the two
lists an unordered set until PRO-291 showed the a/b pair is exactly where this literature slips; the identity
of `Tian, B.` across two very different papers, settled by the Wistar address at L5 of PMC12207440 and still
reported as this project's reading rather than either document's; and PRO-056's liver, which the methods list
omits and which I have left as an open question rather than call unsupported, because a methods list that
omits a tissue is not evidence the tissue was not assayed.
