# Chapter 3 gaps pass — decisions

Block: `research/reviews/ch03/gaps/TREE.yml`. 58 claims, `PFO-426`–`PFO-483`, plus 13 leads.
Ids continue chapter 3's own prefix above the highest in use, which the YAML gives as `PFO-425`
(261 claims in the base before this block; re-checked immediately before the merge dry-run).

Gates, on the block and then on a scratch copy of the base with the block merged into it:
`verify_claims.py` 0 problems; `check_claim_echo.py` 0 claims reusing a quote at 8 words;
`check_claim_digits.py` 0 claims carrying a figure off its cited lines. The 14 digit findings on the
merged file are all pre-existing base records (`PFO-010`, `PFO-032`, `PFO-188`, `PFO-263`, `PFO-269`,
`PFO-276`, `PFO-300`, `PFO-308`, `PFO-309`, `PFO-312`, `PFO-318`, `PFO-321`, `PFO-325`, `PFO-407`) and
none is in this block. `merge_blocks.py --dry-run`: added with 0 problems, base dump width 100 with a
zero round-trip. Nothing in `research/*.yml` was edited; `git status` shows only this new directory.

Bibkeys: 28 sources, 28 distinct bibkeys, one per source. Three are reused because the paper is already
cited — `marquez2012arabidopsis`, `freedman2025treeannotation`, `guigo2023biodiversity` — with the same
DOI in each case. The other 25 are new and collide with no existing bibkey; no bibkey carries two DOIs
and no DOI carries two bibkeys. **No gate has checked these**, because the scratch merge rebuilt
`references.bib` from the twelve repo files only, so the check above was done by hand against
`research/*.yml`.

---

## 1. What is in the block, and what each group is for

### Item 1 — the mechanism behind the chapter's headline fact (`PFO-426`–`PFO-432`, PMC2397502)

Seven records on McGuire, Pearson, Neafsey and Galagan 2008, each on its own line.

| id | line | for |
|---|---|---|
| `PFO-426` | L14 | the design: 42 eukaryotes by one method, 13 animals, 6 plants, 14 fungi, 9 protists |
| `PFO-427` | L245 | the direction of the contrast, exceptionless in fungi and protists, **plants intermediate** |
| `PFO-428` | L163 | the predictor: constitutive introns over 200 bp against cassette-exon fraction, R² 0.73 |
| `PFO-429` | L231 | the intron-definition/exon-definition explanation, **as those authors' proposal** |
| `PFO-430` | L246 | both modes in all eukaryotes, and the authors' own "still unclear" on the molecular basis |
| `PFO-431` | L9 | what was counted: splice variation, not regulated alternative splicing |
| `PFO-432` | L234 | the plant-specific proposal, that both modes operate significantly in plants |

**This does not establish the mechanism and must not be cited as if it did.** The mutagenesis logic
behind intron and exon definition is in this paper's *introduction* at L11, attributed there to work in
yeast and *Drosophila* by others. Chapter 1 already holds it from the primaries: `FND-117`
(robberson1990splicesites, the original experiment), `FND-118` (foxwalsh2005splicesitepairing, which is
the 200–250 nt threshold McGuire's own L13 cites), `FND-119` (sterner1996splitgenes), `FND-120`,
`FND-121` (a contradiction: intron definition at all intron sizes in fly embryos) and `FND-122`.
The boundary ruling says chapter 3 carries the mechanism as the explanation of its own headline fact and
need not re-establish it. **So chapter 3 should cite `PFO-426`–`PFO-432` for the cross-kingdom pattern
and cross-reference chapter 1 for the mechanism.** No record here re-anchors the mechanism, deliberately.

**One internal tension worth knowing.** The animal half of the contrast is hedged at L245 ("CEs occur
much more frequently, sometimes in greater numbers than RIs") and not hedged at L232 ("CEs are more
common than RIs"). `PFO-427` follows its cited line and says so in its note; a writer who wants the
stronger form has to cite L232 for it.

### Item 2 — spliced-leader trans-splicing (`PFO-433`–`PFO-443`, `PFO-479`)

`PFO-433` (48670270 L1, abstract-only) the ancestral-origin case; `PFO-434` (PMC3342872 L81) the opposing
recurrent-origin case. `PFO-435` and `PFO-436` (PMC5619915 L28) the sampling caveat in the author's own
voice, and the cryptomonad case breaking the supposed spliced-leader/polycistronic coupling. `PFO-437`
(L20) and `PFO-438` (L24) the extent in that lineage and the failure of the proteome-diversification
hypothesis there. `PFO-439` (119568833 L1) dinoflagellates, fifteen species, all major orders, one 22-nt
leader; `PFO-479` (80001787 L1) the per-library version of that, the leader on essentially every
full-length clone of a cap-selective library from one coral endosymbiont. `PFO-440` (38635743 L1) the
1991 euglenid case: trans-splicing widespread alongside cis-splicing in one nucleus. `PFO-441`,
`PFO-442`, `PFO-443` (PMC12501133 L17, L43, L47) the 2025 euglenid code, the five synthetic 50-bp introns
the cell spliced, and the paper's own two bounds on how far the code reaches.

### Item 3 — isoforms made before transcription (`PFO-444`–`PFO-450`, `PFO-480`, `PFO-481`)

`PFO-444` (PMC3558436 L82) the authors' own analogy to alternative splicing **and their own disanalogy**;
`PFO-445` (L149) the extent, about 10 per cent of nanochromosomes, rarely disrupting genes; `PFO-446`
(L86) the directionality. `PFO-480` (PMC5760741 L50) **the same analogy from a second group in a
different ciliate class**, with their own statement that they cannot tell whether processing or
duplication drives the gene-family expansion; `PFO-481` (L24) the architecture split, 1,544 of 5,019
mapped germline loci scrambled, a category that includes alternative processing. `PFO-447`
(102050107 L1) the beta-tubulin paralogues, the case where the products differ as proteins; `PFO-448`
(PMC4324306 L48) one germline region giving three somatic genes, with the authors' four lines of
evidence. `PFO-449` (PMC8494341 L13) the two open reading frames 777 kb apart; `PFO-450` (PMC5224939
L10) the bound, one further trans-spliced intron in thousands of candidates and none in the relative.

**Independence warning for the writer.** Katz is an author on `PFO-447`, `PFO-448`, `PFO-480` and
`PFO-481`. Only `PFO-444`–`PFO-446` (Swart and colleagues, *Oxytricha*) are from a different group. Four
records are not four independent sources here, and each note says so.

### Item 4 — exitrons (`PFO-451`–`PFO-455`)

`PFO-451` closes the gap the coverage report found: PMC3371709 **L49**, the 1,289 introns inside
annotated coding exons and the 602 spliced in frame, which none of the seven existing records from that
paper anchors. `PFO-452`–`PFO-455` (PMC4484396 L10, L17, L18, L6) the naming and definition with the
authors' own acknowledgement that the plant survey found them first, the frame arithmetic with its
nonsense-mediated-decay evidence, the 45.8-per-cent frame-preserving signature with all four
comparators, and the two-kingdom counts.

### Item 5 — the Ire1 case (`PFO-456`–`PFO-459`)

Written from the primaries rather than from Mori's retrospective. `PFO-456` (136036456 L1) the double
dissociation, including the negative result in spliceosome-blocked cells; `PFO-457` (163325462 L1) the
reconstituted chemistry, which follows pre-tRNA splicing; `PFO-458` (PMC549064 L7) the sole-substrate
result from three genome-scale screens; `PFO-459` (135866582 L1) the cytoplasmic, polysomal substrate and
the intron's own translational block. Four records, not three.

### The moss reference annotation (`PFO-460`, `PFO-461`)

Promoted from the chapter-9 lead that routed it here. PMC3729371 L90: version 1.6 took alternative
splicing into **that genome's** released annotation for the first time, and in moss coding and
untranslated regions are affected comparably, unlike the Arabidopsis picture those authors cite. The
chapter currently contains no non-angiosperm plant at all.

### Item 6 — the loss story, its exceptions and its reversal (`PFO-462`–`PFO-466`, `PFO-482`, `PFO-483`)

`PFO-462` (PMC2846911 L9) losing the minor spliceosome and losing its introns together; `PFO-463`
(PMC13685798 L48) the heterotrich counterexample **with the authors' own bound on it**; `PFO-464` (L25)
introns at 15 base pairs; `PFO-465` (114343757 L1) the nucleomorph with no introns and no genes for
splicing RNAs; `PFO-466` (PMC9860276 L22) introners, with three *Micromonas* species at none, 44 and
3,566. `PFO-482` and `PFO-483` (PMC6009652 L47, L41) are a pair within one paper that cuts both ways: the
chlorarachniophyte nucleomorph splices its 829 tiny introns well, which its authors call surprising,
while the cryptophyte nucleomorph splices badly, which they read as consistent with the
reduction-degrades-splicing hypothesis. **Neither may be generalised to nucleomorphs**, and each note
points at the other.

---

## 2. Which of the report's snippet-strength characterisations did not survive reading the lines whole

The coverage report says at the top that it worked at snippet strength and that nothing in it may become
a claim until its lines are read whole. Nine of its pointers changed on reading.

1. **The "one-record fix" for the generalising statement is a secondary citing one paper.** The report
   says `PMC9639853` "carries the generalising sentence outright: SL trans-splicing occurs in at least
   three eukaryotic supergroups and may be ancestral rather than convergent. **A one-record fix for the
   whole problem.**" The sentence is at L16, in the *introduction* of a trypanosome molecular-biology
   paper, and cites exactly one source, reference [1] at L120: Krchňáková, Krajčovič and Vesteg 2017.
   Citing it would rest a cross-eukaryote claim on a secondary — the same defect the chapter's present
   headline has. The primary is held, abstract-only, at doc_id `48670270`, and it **does not count
   supergroups**: its phrase is "many phylogenetically unrelated eukaryotes". Recorded as `PFO-433`.
2. **The ancestral reading is disputed in this corpus, and the report does not say so.** `PMC3342872`
   L81 (Maeso, Roy, Irimia) states the opposite model: a highly punctate distribution, frequent origin
   from non-SL ancestors, **no known case of loss in any lineage**, and a ratchet that makes reversal
   unlikely. So the chapter's generalising statement is available as an attributed disagreement
   (`PFO-433` against `PFO-434`), not as a fact. This is the largest change to the brief's plan for item 2.
3. **The Symbiodinium count exists, and it does not measure what the report says it measures.**
   *(Corrected after the first draft of this report, which said the figure was absent. That was wrong:
   my grep had been piped through `cut -c1-220` and the match sits past the cut.)* `PMC6380556` L26,
   read whole, carries "6235 out of 6501 full-length S. kawagutii cDNAs containing a complete spliced
   leader sequence". Three things follow, and all three break the report's gloss of it as "a concrete
   'every mRNA' number": the denominator is cDNAs **that already contain a complete leader**, so the
   ratio measures the dominance of **one particular leader sequence** and not how many transcripts are
   trans-spliced at all; the species is *S. kawagutii*, not that paper's own *S. microadriaticum*; and
   the figure is attributed on the line to reference [12], so it is a secondary statement there. The
   primary is held abstract-only at `80001787`, whose abstract gives the result qualitatively and without
   numbers — "DinoSL in essentially all full-length cDNAs in the 5′-cap selective library" — which is
   `PFO-479`. **No chapter sentence may use 6,235 of 6,501 as a trans-splicing prevalence.**
4. **"Caption-only" was right about one sentence of the Chilodonella paper and wrong about the paper.**
   *(Also corrected after the first draft, and from the same defect: a grep truncated at 400 characters.)*
   The sentence the report cites — alternative processing of a single germline locus producing two
   distinct somatic sequences — **is** caption-only, panel D of FIG 1 at L25, and stays a lead. But the
   body of that paper carries two things the first draft reported as absent: **L50 states the analogy to
   alternative splicing in these authors' own voice**, independently of the Oxytricha paper, and **L24
   gives the 31 per cent** as 1,544 of 5,019 mapped germline loci. Both are now records, `PFO-480` and
   `PFO-481`, and they are the single largest gain from re-reading.
5. **"Four divergent beta-tubulin genes from three scrambled loci" is not supported by anything read.**
   The report attributes that count to `PMC6767857`, a 2019 review, which was not opened. The primary's
   abstract says only "diverse macronuclear beta-tubulin paralogs", and the 2015 primary summarising the
   same work at `PMC4324306` L16 names **two** somatic genes (P1, P2) from **three** germline loci. No
   chapter sentence may count them. Recorded as a lead.
6. **The nucleomorph lost introns and splicing RNAs, not proteins, and the paper the report cites is not
   the source for it.** `PMC6009652` L10, read whole, says only "Although rare, there are examples of
   genomes that have lost all introns", citing Lane et al. 2007 and Cuomo et al. 2012 — others' results,
   and nothing about spliceosomal proteins. The paper that does carry it is Lane et al. 2007, held
   abstract-only at `114343757`: "completely devoid of spliceosomal introns and genes for splicing RNAs".
   `PFO-465` says RNAs. The protein half may not be stated from anything read here.
7. **The heterotrich counterexample is bounded by its own authors.** The report offers `PMC13685798` as
   the counterexample "the book should want: heterotrich ciliates lose introns massively and **retain**
   the core spliceosome". L48 does say that, and on the same line those authors note that heterotrich
   intron density, 0.26–0.50 per gene, is still an order of magnitude above *S. cerevisiae* 0.05,
   *C. merolae* 0.01 and *E. cuniculi* 0.02 — so on their own figures the heterotrichs have not lost
   introns to the degree the reduced-spliceosome organisms have. `PFO-463` carries both halves.
8. **The microsporidian-floor route has a trap on it.** `PMC6009652` L52 does report extensive intron
   retention in the 27 annotated introns of *Cyanidioschyzon merolae*, and the entire absence of the U1
   snRNP from its genome — but the first is marked **unpublished data** on the line and the second is
   attributed to two earlier papers. Neither is citable from there. Recorded in the lead.
9. **One pointer was right and the chapter gains a second case from it.** `PMC6009652`'s own measurement
   at L47 is the *opposite* of the reduction-degrades-splicing expectation, and the authors say
   "Surprisingly". The report's framing of this paper as the floor of the loss story misses that the
   paper's own result is a counterexample. `PFO-482` and `PFO-483`.

Two pointers were **right and sharper than stated**:

- **The exitron precursor gap is real and the line is L49.** 1,289 cryptic introns in annotated coding
  exons, 14.1 per cent of all retained introns, 602 in frame; the seven existing records from that paper
  give their anchors, in their own `lines:` fields, as L7, L11, L15, L36, L42, L44 and L58. Confirmed.
- **Lead 78's R² is in the body, not only in the caption.** The report and the lead both point at L209,
  which is the Figure 3 caption and may not be a sole anchor. L163 carries the same regression and the
  same R² in body text, plus the within-kingdom control. `PFO-428` anchors L163.

One correction to the brief's own framing, from the source rather than the report: the brief calls the
headline contrast "intron retention leads in plants, cassette exons in animals". **McGuire puts plants
intermediate**, with more cassette exons than fungi and more retained introns than animals (`PFO-427`),
and proposes that both recognition modes operate significantly in plants (`PFO-432`). A chapter sentence
that cites this paper for "intron retention leads in plants" would overstate it.

---

## 3. Judgements this block will not launder through a citation

SCHEMA's kind 3: no source states these, so either the chapter says them in the book's own voice and
owns them, or they are not written. Each is flagged as kind 3 in the relevant record's note, and in the
claim-polish pass described in §6 each was taken **out of the claim sentences**, where two or three of
them had been sitting in the opening clause.

- That converting the headline contrast from an observation into an explanation is what `PFO-426`–`PFO-432`
  buy the chapter.
- That if "isoform" means a product of spliceosomal splicing, the Ire1-cut message is not one — which
  tells a reader the definition is about the outcome and not the machine. `PFO-456`–`PFO-459` give the
  four facts; the conclusion is the book's.
- That "one locus, many isoforms" does not describe the *Giardia* object, or the ciliate one.
- That introners are what stop intron number reading as a one-way ratchet.
- That the disagreement between `PFO-433` and `PFO-434` is the citable fact about the origin of
  spliced-leader trans-splicing, rather than either side of it.

---

## 4. What the corpus cannot support

- **A supergroup count for spliced-leader trans-splicing.** No survey read here counts them from data.
  `PMC3795323` (148 species) was located and not read; `PMC5619915` L29 says plainly that a general
  survey across eukaryotes has not been done.
- **A number for the ciliate beta-tubulin paralogues** (see §2.5).
- **A per-transcript trans-splicing fraction for any dinoflagellate** (see §2.3). `PFO-479` gives the
  qualitative form with the library as its denominator, and that is the strongest available.
- **One germline locus producing exactly two somatic products**, as a body-anchored fact (see §2.4).
- **A failure rate for annotation transfer.** `PFO-467`'s own note says the line reports none.
- **Intron retention in *C. merolae*, or the loss of its U1 snRNP**, from the line that mentions them
  (see §2.8).
- **An absence claim about any clade from a corpus grep.** The one boolean corpus grep run here returned
  zero and is scoped in the lead as "not found by corpus grep" — and §2.3 is the reason to distrust it.
- **Anything beyond the abstract for nine sources** held abstract-only: `48670270`, `119568833`,
  `38635743`, `102050107`, `136036456`, `163325462`, `135866582`, `114343757`, `80001787`. Their
  `authors` and `journal` are `RESOLVE_FROM_DOI` with title-derived bibkeys, for `resolve_metadata.py`.
  Author names for several are legible in the reference lists of the papers citing them; none was written
  into a record, because SCHEMA says to take bibliographic metadata from `meta.json` or not at all.

---

## 5. The chapter-9 records copied, and the one promoted from a note

Eleven copied, verbatim in claim, source, evidence and note, with a provenance passage appended to each
note. The report's nine, plus `CAT-544`/`CAT-546`, which it adds and the project's routing missed.

| new id | from | |
|---|---|---|
| `PFO-467` | `CAT-549` | annotation transfer cannot discover splicing absent from the source genome |
| `PFO-468` | `CAT-572` | the ranking that caveat attaches to |
| `PFO-469` | `CAT-550` | the benchmark's clade coverage: six groups, 21 species, all animals or flowering plants |
| `PFO-470` | `CAT-540` | 169 of 1,913 flowering-plant reference genomes annotated |
| `PFO-471` | `CAT-541` | the two eukaryote-wide coverage inequalities |
| `PFO-472` | `CAT-542` | the entry conditions: chromosome-level assembly plus pre-existing RNA-seq |
| `PFO-473` | `CAT-551` | ~10,000 of ~2 million, the denominator for "the rest of the eukaryotes" |
| `PFO-474` | `CAT-553` | the transcript classes still needing a curator |
| `PFO-475` | `CAT-554` | the four-tier sampling proposal |
| `PFO-476` | `CAT-544` | seven of twelve configurations return coding genes only |
| `PFO-477` | `CAT-546` | the authors' presumption about non-coding RNA and untranslated regions |

**Not copied.** `CAT-543` and `CAT-552`, which the report demotes to one attributed clause at most, and
`CAT-548` and `CAT-559`, which it says to cross-reference rather than copy. The report's reading was
checked against each record's own note and holds in every case.

**`PFO-478` is new, and is a promotion.** The monocot result lived only inside `CAT-572`'s note, as
"the same line reports it doing less well in monocots". A load-bearing qualifier in a note cannot be
cited; this one is SCHEMA's kind 1, a fact in the paper, so the standing remedy applies. It is written
from `PMC12047660` L59 dumped whole, not from the note, and it quotes a span that does not overlap
`PFO-468`'s.

**Two things the copies cannot fix.** The routing lives only in prose, in a lead in
`research/09-catalogs.yml` and in `research/reviews/ch09/gaps/TREE-REPORT.md` line 140, and on no record;
every copy's note now says so. And SCHEMA asks both sides of a shared anchor to declare each other —
the chapter-9 twins cannot declare these copies, because this pass is read-only on `research/*.yml`, so
a reviewer meeting `CAT-549` first will not be told `PFO-467` exists. **Someone with write access to
`research/09-catalogs.yml` should add that back-reference to the eleven.**

---

## 6. Method, including what went wrong

- **Every cited line was dumped whole to its own file first** and sliced locally;
  `paperclip cat --lines n-n` per line, framing stripped. 53 unique anchor labels, every one of them among
  the 96 lines dumped, diffed mechanically: **every anchored label is a line opened whole.**
- **Quotes were sliced programmatically**, never retyped: each is the byte span between two anchors in
  the dumped line, with a hard 25-word assert. That is why `∼` and `′` survive.
- **Every count and ordinal was re-added from the dumped line.** 14 + 9 = 23 and 13 + 6 + 14 + 9 = 42 in
  `PFO-426`/`PFO-427`; 7,449 + 983 against 9,402 in `PFO-464`; 1,208/1,622 in `PFO-446`; 3,475 + 1,544 =
  5,019 in `PFO-481`.
- **Three verdicts in the first draft of this report rested on `cut`-truncated greps, and all three were
  wrong or imprecise.** This is the project's own documented failure mode and it happened here. The
  reads were redone whole, which produced §2.3 and §2.4 as corrections, five new records
  (`PFO-479`–`PFO-483`), one rewritten record note (`PFO-439`) and two rewritten leads. **The first draft
  of §6 claimed "no stated fact rests on one" of those truncated greps. That was false** — three did. The
  lines re-read are `PMC6380556` L26, `PMC5760741` L17/L24/L50 and `PMC6009652` L10/L41/L47/L52.
- **Fifteen document-and-line labels appear in prose fields rather than as anchors**, and all were
  diffed against the reads actually made. Two were extraction artefacts. Seven are the `PMC3371709`
  anchors of existing records, read from the research file and now said to be so in the note. Four more
  (`PMC12501133` L28, `PMC5760741` L25, `PMC6380556` L28, L198) were originally characterised from
  truncated grep output and were dumped whole; three confirmed the statement made about them and one
  (L26, the neighbouring line) overturned it. One, `PMC6821157` L12, is described in its lead as what a
  search returned and nothing more.
- **Shingled every field written here, at six words, against the 96 dumped corpus lines and against the
  coverage report and boundary ruling.** First pass: 43 six-word runs shared with corpus lines outside
  each record's own quote, 146 with the project documents; the five new records added 14 more. All were
  reworked. **Corpus residue in claims, notes, topics and figure ideas is now zero.** Residue left
  standing, deliberately: six runs in the one lead that reports what a figure caption says, which is the
  point of that lead; the figures `6,235`/`6,501` and the line list `L7, L11, …`, which exist to report
  what could not be verified or had to be corrected; `research/reviews/ch09/gaps/TREE-REPORT.md` as a
  path, in eleven provenance notes; and "an R-squared of 0.73", a number and the name of a statistic.
- **Every claim and topic in the block was word-diffed** against two snapshots: before the shingle
  rewording (30 fields changed) and before the claim-polish pass (21 fields changed). The diffs are word
  order, synonym and the deliberate removal of chapter-facing judgement from claim openings; no number,
  hedge, denominator or attribution was lost. Three drifts were caught this way and reversed: a reword had
  introduced "conventional" as a modifier the 1991 abstract does not use (`PFO-440`); `PFO-456` said "was
  shown not to need the spliceosome at all" where the abstract says its results *suggest* a pathway
  bypassing it; and `PFO-460`'s claim and topic asserted a general first that the record's own kind-2 note
  forbids, where the authors scope it to their own released annotation.
- **Five tiers were made descriptive rather than canonical**, because the canonical strings describe a
  perturbation of an isoform and these experiments perturb a machine, an intron or a base-pairing
  interaction: `PFO-442`, `PFO-453`, `PFO-456`, `PFO-457`, `PFO-459`. All 58 records carry a `tier:`
  inside the note, there is no top-level `tier` key, and all 58 sort their caveats into SCHEMA's three
  kinds.
- **Nine records declared abstract-only in their notes and `full_text` in their field**, which SCHEMA
  rule 6 requires to be declared in the field itself. Found by a structural count of the finished file,
  after every gate was clean: no gate looks at `text_access`. Fixed by deriving the field from the doc_id
  rather than passing it, so the generator cannot mislabel one again; the fix changed exactly nine lines,
  and the gates and the dry-run were re-run after it. The records are `PFO-433`, `PFO-439`, `PFO-440`,
  `PFO-447`, `PFO-456`, `PFO-457`, `PFO-459`, `PFO-465` and `PFO-479`.
- **I truncated a gate's output once**, exactly as the brief warns: the first post-merge run echoed
  `tail -4` of each gate. The full output had been redirected to a file, so nothing was lost, and the 14
  digit findings were read from that file and traced to pre-existing base records.
