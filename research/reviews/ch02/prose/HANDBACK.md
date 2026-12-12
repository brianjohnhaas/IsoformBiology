# Reviewer report — `chapters/02-animals.qmd` against `research/02-animals.yml`

Written 2026-12-12 by the ch02 prose review, the chapter's first. Read-only pass:
no chapter and no `research/*.yml` was edited, nothing was staged or committed, no
paper was opened and `paperclip` was not run.

State the review was made against, because other agents are live in this tree:

```
HEAD at review start     e37dacf
HEAD at write-up         26c4408   (other agents committed to other chapters while this ran)
chapters/02-animals.qmd  f4c60bd8e36cf38c1b01cc94792d71e1   916 lines
research/02-animals.yml  39696c5acef29c2a5a2a201715fd94b1   195 claims, 60 leads
```

Both target files were byte-identical at the start and the end of the review, at
the md5s above, so nothing here was read against a moving file.

**The record ids are `ANM-`, `DSC-`, `CEL-` and `SWI-`, not `ANI-`.** The file
carries four prefixes — 103 `ANM`, 28 `DSC`, 28 `CEL`, 36 `SWI` — and `ANM-010`,
`ANM-011` and `SWI-001` are absent numbers, not missing records.

## Method, and its limits

Read the chapter end to end in blocks with line numbers. Built a bibkey →
chapter-line index and a dump of every record's claim, note, byline,
`text_access` and `preprint` flag, then checked each cited sentence against every
record under the bibkeys cited in its paragraph. **The digit pass was done by
reading, not by script**: every figure in the chapter was compared against the
`claim` text of the records cited in its paragraph, and the figures that did not
appear there were then looked for in `note:` so that a note-only number could not
pass as a claim. No gate was run; `check_claim_digits.py` checks records against
source lines, which is not the question here. Every line range cited below was
opened before it was cited.

Mechanical passes run in support:

- 112 distinct sources, 87 of them cited. **No phantom citations:** every `@key`
  in the chapter resolves to a bibkey in the file; the only non-bibkey `@` tokens
  are `@sec-one-lab`, `@sec-how-functional` and `@sec-as-nmd`.
- **All 125 records on cited sources map to at least one chapter sentence.** I
  walked every one, including the nine that share `dscam2021splicingbias` and the
  pairs that share a bibkey with a different finding (`ANM-020`/`CEL-014`,
  `CEL-005`/`SWI-018`, `CEL-006`/`SWI-019`, `ANM-014`/`SWI-002`,
  `ANM-015`/`SWI-003`). So the 70 uncited records below are exactly 70, not a
  floor.
- `grep` of the 25 uncited bibkeys across `chapters/` and all `research/*.yml`:
  each appears in `research/02-animals.yml` and nowhere else in the repository.
- Pairwise author-name-string intersection over the 87 cited sources: 41 pairs
  share at least one name string. **These are name strings, not people.** The
  bylines are initials-only, and the same pass matches "Wang, Z." across an
  unrelated Dscam1 paper and the PKM antisense paper, so every overlap below is
  reported as a shared name string and the step to one person or one laboratory is
  this project's inference, in SCHEMA's kind-3 sense.
- `abstract_only` census: 38 of the 87 cited sources, 42 of all 112. `preprint:
  true`: `dscam2021splicingbias`, `dong2022selfavoidance`, `mcleod2025pcdhgc4`,
  `eleftheriadi2025isoseqclustering`, `mitchell2025dungbeetlesexcascade`.
- Sweep of every cited record's `note:` for `CONFLICT|must not|should not|cannot|
  attribute|not separate|not independent` — 27 records hit, each ticked against its
  chapter lines. Eleven are obeyed, and the rest are findings below.

Documents read as context, all of them this project's own rather than sources:
`research/AGENT-BRIEFS.md` §3, `research/SCHEMA.md`, `research/ALLOCATION.md`,
`research/reviews/ch01/prose/HANDBACK.md`,
`research/reviews/BOUNDARY-ch02-ch03.md`, and the three ch02 pass reports under
`research/reviews/ch02/`.

---

# Part 1 — the uncited records

## The count, verified

**70 of the 195 records are cited nowhere in the prose.** They sit under 25 of
the 112 bibkeys, and they are **a contiguous block, `ANM-036` to `ANM-105`.**

That block is not scattered neglect. `git log` shows the chapter's last content
commit is `93fc14c`, "Deepen chapter 2, and correct three things it stated as
settled", dated 2026-11-22, while the records were added on 2026-12-05 in two
commits: `0216fc3` ("39 records give chapter 2 an animal tree", `ANM-036`–`074`,
39 records) and `3ef41ac` ("chapter 2 gets six worked cases", `ANM-075`–`105`,
31 records). **The prose is two research passes out of date.** Nothing was dropped
by a writer; no writer has seen this material.

Both passes left reports that say what each block is for, and I read them rather
than re-deriving their destinations: `research/reviews/ch02/gaps/TREE-REPORT.md`,
`research/reviews/ch02/cases/CASES-REPORT.md`, and the coverage pass that
commissioned them, `research/reviews/ch02/coverage/REPORT.md`.

Three warnings for whoever writes from this block, each counted by grep over the
70:

- **24 records carry a SCHEMA note kind 2 — a rule for the prose that can never
  become a claim**: `ANM-047`, `049`, `052`, `061`, `062`, `071`, `074`, `076`,
  `078`, `080`, `083`, `085`, `087`, `090`, `091`, `092`, `093`, `094`, `095`,
  `097`, `100`, `102`, `103`, `105`. Those rules are why several claims are worded
  as narrowly as they are, and three of them forbid arithmetic the prose would
  otherwise find natural (`ANM-049`, `ANM-061`, `ANM-062`).
- **20 carry a kind 3 — this project's own judgement**, which the chapter must own
  in its own voice or not write: `ANM-043`, `044`, `049`, `053`, `055`, `063`,
  `065`, `073`, `078`, `081`, `082`, `088`, `090`, `092`, `093`, `094`, `096`,
  `102`, `103`, `104`.
- **At least 20 claims state an interpretation the record attributes to its
  authors** (`ANM-037`, `040`, `042`, `043`, `050`, `051`, `056`, `057`, `059`,
  `061`, `062`, `063`, `065`, `070`, `071`, `072`, `083`, `087`, `092`, `093`, by
  a grep for attributive phrasing in the claim text). Those are the sentences a
  writer is most likely to flatten into the book's reporting voice, which is the
  defect Part 2 finds most often in the prose that already exists.

## Bucket A — unused material the chapter should be using: the animal tree (39 records, `ANM-036`–`074`)

The chapter sits in the book part called "Across the tree of life" and contains no
animal tree; the coverage pass measured about 200 words of 7,424 doing that work.
These records are the fix, and none is cited.

| records | source | what it is | where it would go |
|---|---|---|---|
| `ANM-036`, `037`, `038`, `039`, `040`, `041`, `042`, `043`, `044`, `045`, `071`, `072` (12) | `graubove2018exonskipping` | prevalence and event mode clade by clade across 65 eukaryotic transcriptomes; frame preservation in 20 of 23 animal species; the architectural correlate and the authors' refusal to run it symmetrically for retention; the taxon-sampling limit stated in the survey's own introduction | a new `##` section. `ANM-045` belongs beside the first-draft callout at L8–L12, which discloses abstract-only sourcing and single-laboratory dependence and says nothing about taxon sampling. `ANM-043` belongs in the closing paragraph at L887–L896, as the evolutionary counterpart of the mix-versus-amount distinction the chapter ends on |
| `ANM-046`, `047`, `048` (3) | `fernandezvalverde2015amphimedon` | one demosponge: under 32 per cent of detected transcripts alternatively spliced, retention dominant, skipping at 1.8 per cent of events; the authors' own placement of the result | the base of the same new section. `ANM-039` declares that this is the **same sponge species** the survey measured, so the two are one species measured twice and not a sample of sponges |
| `ANM-049`, `050`, `051`, `052`, `053`, `073`, `074` (7) | four coleoid-editing sources | a route to protein diversity from one locus that is not splice-site choice, with a live two-sided dispute whose engagement is itself recorded (`ANM-053`) and one side calling the other's published conclusion an artefact of detection (`ANM-074`) | its own section. The book's premise is proteome diversity from a fixed genome, and the phrase "RNA editing" appears in no chapter; `ANM-049`'s note forbids computing a proteome-wide percentage from the site count |
| `ANM-054`, `055` (2) | `duan2024hemipteraneditome` | the same mode gained more than once inside the insects, so coleoids are not a lone anecdote | with the above |
| `ANM-056`, `057`, `058`, `059`, `060` (5) | two nematode sources | spliced-leader usage mapped onto nematode phylogeny, then a contradiction of it from a byline sharing no name string, and operon prevalence differing several-fold inside one phylum | its own subsection. `ANM-058` against `ANM-056`/`057` is a genuine between-group disagreement, which this chapter is careful to flag and currently has only inside single laboratories |
| `ANM-061`, `062`, `063` (3) | `torresmendez2022parallelsplicing` | one ancient neural splicing programme, almost entirely re-targeted between flies and mice (19 of 157 orthologue pairs, 4 at matching positions) | the record that bridges the chapter's fly half and its mammalian half, which currently sit side by side with nothing between them. `ANM-061`'s note forbids stating the overlap as zero; `ANM-063`'s note declares the shared senior-author name string and institution with the `graubove2018` block, so the tree and the re-wiring thesis are **not two independent lines** |
| `ANM-064`, `065` (2) | `eleftheriadi2025isoseqclustering` (preprint) | 17 animal species across seven phyla is the whole long-read breadth one benchmark could assemble, and recovery depends on assembly strategy | the method side of the sampling disclosure, beside `ANM-045` |
| `ANM-066`, `067`, `068`, `069`, `070` (5) | `vertebrates2012splicinglandscape`, `mammals2012isoformregulation` (both abstract-only, both `RESOLVE_FROM_DOI`) | organ splicing profiles grouping by species rather than by organ within six million years; nine tissues in four mammals and a bird with expression conserved and splicing often lineage-specific; five regulator families inferred as ancestral in mammals | **`#sec-how-functional`, L853–L860.** That paragraph is the chapter's conservation argument and it runs on one 2005 human-mouse EST comparison plus one *C. elegans* paper. `ANM-069` is the same proposition measured directly in five species. `ANM-066`'s note records that this is the pair a project lead had written off as absent |

## Bucket B — unused worked cases outside the fly, the mouse and human (31 records, `ANM-075`–`105`)

The chapter's strength is its worked cases, and every one of them is *Drosophila*,
mouse, human or cultured mammalian cells. These are the first exceptions.

| records | case | design | where it would go |
|---|---|---|---|
| `ANM-081`, `082`, `083` (3) | broad-horned beetle *dsx* | isoform-restricted dsRNA with a shared-region positive control and two negatives in one experiment; plus an isoform-specific knockdown that found nothing (`ANM-083`) | `#sec-sexdet-fly` → "The memory sits elsewhere in other insects" (L347–L366), which currently has two taxa |
| `ANM-084`, `085` (2) | Colorado potato beetle *ethr* | isoform-specific knockdown, non-target isoform measured and unmoved, two different secondary failures at one transition | same section |
| `ANM-086`, `087`, `088` (3) | dung beetle *tra* → *dsx* | regulator knockdown read out as isoform choice; a *Sex-lethal* null; and the sample sizes behind both nulls, 16 animals against 3 | same section; `ANM-087` bears directly on the chapter's framing at L349–L350 (finding 13) |
| `ANM-089`, `090`, `091` (3) | termite *dsx* | a social lineage that replaced sex-specific splicing with male-specific transcription, and a failed search for the operator | same section. **This is the record that qualifies "a conserved bottom half" at L350** |
| `ANM-092`, `093`, `094` (3) | spider mite *sDscam* | trans-splicing as the majority route at one locus, and `ANM-094`: more isoforms, the same recognition repertoire | `ANM-094` answers the chapter's own closing question at L895–L896 in the negative, at one locus. **It must carry the disclosure in `ANM-092`'s note**: this byline shares seven name strings including the last author with the laboratory behind `#sec-one-lab`, so it is that group in another phylum and not convergent support |
| `ANM-095`, `096` (2) | zebrafish *spastin* | two proteins from two start codons on one message, each blocked separately, with reciprocal cross-rescue and a Kozak control for the failed direction | a new case section. `ANM-096`'s note calls this the strongest isoform-specificity design in the file, the Dscam1 and protocadherin sections included |
| `ANM-097`, `098` (2) | zebrafish *neflb* | one junction blocked, the embryonic form persists, 89 per cent less swimming with no cell loss and no thinner cord | same |
| `ANM-099`, `100`, `101` (3) | zebrafish *tardbpl* | a splice isoform of a paralogue masking a null; specificity supplied by the genetic background, not by the reagent, which `ANM-100` states explicitly | same; `ANM-100` is the control the chapter needs to write it honestly |
| `ANM-102`, `103`, `104` (3) | *Drosophila* `dmpi8` | a thermosensitive intron as population genetics; splicing efficiency tracks altitude within one allele class while **the allele frequency does not** (`ANM-103`) | `ANM-103` is the cleanest counterpart to the chapter's own scepticism: the variant one would expect to be commoner where it pays is not. `ANM-104`'s note records that all three bylines share a last-author name string, so this case cannot be called replicated |
| `ANM-075`–`080` (6) | painted turtle *Dmrt1* | measurement only — no isoform of that gene has been perturbed in any reptile; `ANM-079` is the authors saying the ratio result needs functional testing, `ANM-077` an isoform that exists or not depending on the reference | usable as a measurement case with its limits attached, not as a worked case. `ANM-076`'s note forbids turning incubation temperature into a statement about males and females: no embryo was sexed |
| `ANM-105` (1) | horned beetle *dsx* primary | the primary reports a **whole-gene** knockdown, while three documents in this corpus attribute an isoform-restricted version to it | defensive. The chapter does not currently make that error, and this record is what keeps it from being introduced |

## Bucket C — superseded: none

No uncited record is superseded by anything the chapter already says. The two
nearest cases are internal to the new block: `ANM-056`/`057`'s confinement of
SL2-type leaders to one clade is partly overturned by `ANM-058`, and `ANM-037`'s
detection explanation is upgraded from a possibility to a measured association by
`ANM-072`. Both pairs are recorded as pairs and both halves are wanted.

## Bucket D — an overlay on bucket A, not a fourth bucket: what another chapter owns

**`research/reviews/BOUNDARY-ch02-ch03.md` already rules that chapter 2 owns the
animal interior** — sponges, placozoans, ctenophores, cnidarians, bilaterians and
vertebrates and the comparisons between them; prevalence and event mode by animal
lineage; the gene-architecture mechanism *as the reason that distribution has its
shape*; frame preservation as an animal signature; the taxon-sampling caveat; and
**routes to isoform identity that are not splice-site choice, naming coleoid
recoding and nematode spliced-leader trans-splicing**. So no record in the block is
out of chapter 2's scope. What the ruling bounds, inside bucket A:

- **`ANM-041`** (one ciliate with the animal-like frame bias) and **`ANM-036`'s
  unicellular-holozoan comparison group** are chapter 3's by that ruling.
  `ANM-041`'s own note says it exists only so chapter 2's animal-specific sentence
  in `ANM-040` is written against its exception rather than around it, and that
  chapter 2 should cross-reference rather than develop the ciliate.
- **`ANM-044`**: chapters 1 and 11 establish intron definition against exon
  definition; chapter 2 carries it only as the reason its lineage distribution has
  that shape. The ruling's own **QUALIFIED 2026-12-05** paragraph adds that the
  mechanism is *not* available in the symmetrical form, because `ANM-071` is the
  keystone paper's refusal of it — the ruling was corrected by this record.
- **`ANM-059`'s cross-reference is void as written.** The ruling gave chapter 3 the
  generalising statement about spliced-leader trans-splicing; its own CORRECTIONS
  section then records that **the supergroup sentence cannot be made at all** and
  that the ancestral half is disputed in this corpus. So the pointer must be
  rebuilt, not followed.

Two process points the ruling makes that the chapter does not yet honour.
**"Each chapter must state the division of labour in one sentence"** — chapter 2
has no such sentence. And the ruling's CORRECTIONS note that **"Chapter 2 has no
nematode section to reciprocate the pointer"**, which is a second, independent
observation that this prose predates its records. Separately: `ALLOCATION.md`,
which is where homes are supposed to be recorded, **carries no row for any of
this** — no mention of the boundary document, the animal interior, recoding or
trans-splicing — and its nearest row homes
cassette-exons-against-intron-retention-across-taxa in chapter 3. A row is owed, or
the ruling will be rediscovered a third time.

---

# Part 2 — findings in the prose, ranked

## Severity 1

**1. `chapters/02-animals.qmd`:724, 726, 732-733  [SWI-025, SWI-026, SWI-027]  defect: two mouse nulls whose bylines share five of seven name strings are presented as a second, independent confirmation; and the heading claims four directions where the records give three experiments and two directions.**

```
chapter says (heading): "Four experiments, four different signs"
chapter says: "Deleting the tumour-associated isoform in mouse has now been done in
  several tissues, and the results do not agree on a direction."
chapter says: "The same null result holds in a second tumour type and a different
  driver genotype: in a Kras and Trp53 model of pancreatic ductal adenocarcinoma,
  deletion of Pkm2 changed neither overall survival nor tumour size."
record says:  (SWI-026 note) "Five of this paper's seven authors also appear on
  SWI-025, so the two nulls are not independent groups."
```

The three *in vivo* experiments are colon (`SWI-025`), pancreas (`SWI-026`) and
colon again (`SWI-027`), so "several tissues" is two tissues; the signs are null,
null and tumour-promoting. No record counts the experiments. Computed
independently: `hillis2018pkm2pdac` and `lau2017pkm2colon` share the name strings
Dayton, T. L., Di Vizio, D., Hillis, A. L., Lau, A. N. and Vander Heiden, M. G.
This is the section whose stated lesson — that a forced ratio in culture does not
establish the job the ratio does naturally — the whole chapter leans on, so how
many independent results stand behind it is load-bearing.

**2. :615-627, 640-658, 689-692  [ANM-022, ANM-023, ANM-024, ANM-025, ANM-026, ANM-027; CEL-018]  defect: two reviews are cited for primary findings in the book's reporting voice, at five sites, one of them named as a review by another record's note, which also names the primary that should replace it.**

```
chapter says: "RBM20 is the principal regulator of titin pre-mRNA, and losing a
  single functional copy shifts splicing toward highly compliant isoforms and
  degrades the Frank-Starling response [@li2022rbm20titinstiffness]. A splice-factor
  dose change is sufficient to alter cardiac mechanics."
record says:  (ANM-024) "the review describes RBM20 as the main regulator of titin
  pre-mRNA, and reports that losing one functional copy shifts TTN splicing toward
  highly compliant isoforms and impairs the Frank-Starling response of the heart"
chapter says: "Deleting IIIb in mouse is lethal, while deleting IIIc instead produces
  skeletal malformations [@holzmann2011fgfrigiiisplicing], so the two forms are not
  interchangeable."
record says:  (CEL-018 note) "This is the primary the chapter needs in place of the
  review it currently cites for FGFR material."
```

`li2022rbm20titinstiffness` carries all three titin records (`conf=medium`,
*Frontiers in Cardiovascular Medicine*) and every claim written from it says "the
review"; the chapter marks it as a review nowhere, and the heading "Titin:
splicing sets cardiac stiffness" plus "is sufficient to alter" sits a notch above
the review's own "impairs". `holzmann2011fgfrigiiisplicing` (`conf=medium`,
*Journal of Nucleic Acids*) is cited at :645 for the exon's position in the
ligand-binding site, at :648 for two mouse deletion phenotypes and at :692 for the
tumour association — three primary findings, none measured in that paper. The
chapter does mark its other review (":598 A 2019 review states the mechanism as
direct inhibition"), so this is inconsistency rather than habit, and
`CONTRIBUTING.md`'s rule against citing a review for a primary finding is broken
at five sites while being honoured at one.

**3. :583-600  [ANM-019, ANM-020, CEL-014, CEL-015]  defect: a disagreement between two primaries is presented as the literature answering one question twice in opposite directions, where the two bylines share a name string — as does the paper that established the phenotype. No record declares it.**

```
chapter says: "The antagonism between the two products is settled. How it works has
  been answered twice, in opposite directions..."
chapter says: "Three years later the same question was answered the other way."
record says:  (CEL-015 note) "This is the primary behind the heterodimer statement
  that ANM-021 could only attribute to a 2019 review ... what is true is that the
  primary literature contradicts itself, 1996 against 1999."
```

Computed from the records' own `authors` fields: `bclx1996santagonizesl` is Minn,
A. J.; Boise, L. H.; Thompson, C. B. and `bclx1999bh3heterodimer` is Chang, B. S.;
Kelekar, A.; Harris, M. H.; Harlan, J. E.; Fesik, S. W.; Thompson, C. B. — a
shared **Thompson, C. B.**, which also appears on `bclx1993dominantregulator`, the
paper cited at :577 for the antagonism itself (shared with 1996 as Boise, L. H.
and Thompson, C. B.). "Answered twice, in opposite directions" and "the same
question was answered the other way" both read as two parties. **A record is
needed**: the overlap is in no claim and in no note, and under SCHEMA it is a kind
1 fact — it is in the documents and can be anchored. The step from a repeated name
string to the same people is this project's inference and has to be made in the
book's own voice.

## Severity 2

**4. :71-75  [DSC-006, DSC-009, DSC-013, DSC-014]  defect: a heading and an uncited paragraph state one mechanism as settled fact for the whole system, and the same subsection contests it 30 lines later.**

```
chapter says (heading): "One exon from each cluster, by geometry rather than by choice"
chapter says: "Mutual exclusivity is the part of this system most often stated and
  least often explained. It is not a decision taken by a regulator. It is a geometric
  consequence of how the RNA folds."
record says:  (DSC-013) "A trans-acting protein does shape the outcome: fly null
  mutants for the non-canonical SR-related protein Srrm234 lose inclusion of many
  exon 9 variants, with compensating gains at a few, so RNA structure is not the
  whole mechanism."
record says:  (DSC-014) "The same group disputes the pairing model for exon 9:
  inspecting the aligned cluster they found no conserved intronic element in front of
  every variable exon that could pair with the proposed docking site."
```

The paragraph carries no citation, and the chapter's own L103–L105 settles at
"well established for exon 6 and argued over for exon 9". `DSC-013`'s note states
that it "qualifies the chapter's statement that selection happens in cis with no
trans-acting factor adjudicating" — that statement is this paragraph.

**5. :77-95  [DSC-009, DSC-010, DSC-011, DSC-012]  defect: every confirmatory experiment behind the mechanism comes from sources sharing one last-author name string, and the subsection says so nowhere — 90 lines before a subsection that exists to make exactly this disclosure. One paper's two experiments are also written as two.**

```
chapter says: "The direct test of that model used minigene constructs built to mimic
  the loop the pairing creates."
chapter says: "Two genome-level experiments support the same mechanism."
chapter says: "A second and separate intronic pairing holds down the exon 6 variants
  nearest the docking site [@dong2022dscambalancer]."
chapter says (:181-182, the later disclosure): "Of the sources behind this section,
  the great majority come from one laboratory."
```

`wang2012dscamlcr` (`DSC-009`), `dong2022dscambalancer` (`DSC-010`, `DSC-011`) and
`dong2026dscamrnastructures` (`DSC-012`) all carry Jin, Y. as the last name string;
the model being tested comes from `dscam2005dockingselector` (Graveley, B. R.,
abstract-only) and the dispute from `ustaoglu2019dscamsrrm234` (Soller, M.). So the
cis model is proposed by one group, confirmed by a second, and disputed by a third,
and the prose presents the confirmations as unattributed fact. "Two genome-level
experiments" are two figures of one paper, which the chapter does not say.

**6. :185-188  [DSC-022, and lead 14]  defect: the chapter's reading of its one independent primary comes from a lead, not from the record's claim, and the record's note says the result is neuron-type-specific.**

```
chapter says: "Knocking Dscam1 down in LC4 visual interneurons left dendrite length,
  branching, coverage and spacing indistinguishable from control
  [@wilhelm2022dscamneurontypes]. That agrees Dscam1 does something beyond
  self-avoidance, and it does not test the bias claim."
record says:  (DSC-022) "An independent laboratory found Dscam1-dependent dendrite
  spacing is not general in the fly central nervous system: knocking Dscam1 down in
  LC4 visual interneurons left dendrite length, branching, coverage and spacing
  indistinguishable from control."
lead 14 says: "The one independent primary, PMC9417601, agrees that Dscam1 acts
  beyond self-avoidance and supplies DSC-022, but does not address isoform bias."
```

The chapter's sentence is the lead's sentence. **A lead is not citable**, and this
one is doing the work of the paragraph's conclusion. `DSC-022`'s note adds what
would have to travel with it: the knockdown is RNA interference rather than a null,
and the same paper does find strong dendrite defects in motoneurons and in
aminergic and peptidergic efferent neurons, "so the result is neuron-type-specific
rather than a failure to replicate". **A record is needed** for the
agrees-beyond-self-avoidance reading, or the chapter has to own it in its own
voice.

**7. :744-745  [SWI-025, SWI-026, SWI-027]  defect: a direction reversed in the sentence that generalises the section's lesson.**

```
chapter says: "Removing the isoform in vivo gives no effect twice and a protective
  effect once."
record says:  (SWI-027) "In one tissue the isoform-specific deletion pushed the
  phenotype the opposite way: tamoxifen-induced deletion of Pkm2 in Lgr5-positive
  intestinal stem cells significantly increased both the incidence and the size of
  colon tumours in a colitis-associated model."
```

Removal increased tumours; it did not give a protective effect. The charitable
reading is that "protective" is meant of the isoform rather than of its removal,
but the subject of the sentence is "Removing the isoform". The chapter states the
direction correctly 4 lines earlier at :738-741, which is what makes this a slip in
the summary rather than a misreading.

**8. :246-247  [DSC-027]  defect: a contrast the record's note says is this project's reading and not in the paper is stated in the reporting voice, immediately after that paper's citation.**

```
chapter says: "[@wiseglass2024pcdhcis]. Dscam1 has no counterpart to that step, so
  the two systems are least alike exactly where the recognition happens."
record says:  (DSC-027 note) "The requirement has no counterpart in Dscam1
  homodimerisation, but that contrast is this researcher's reading and is not stated
  in this paper."
```

SCHEMA note kind 3: either the chapter owns it in its own voice or the sentence is
not written. Flush against the citation, it reads as the paper's.

**9. :238-242  [DSC-028]  defect: a preprint's conclusion is stated without the confound its record records, and without the chapter saying it is a preprint.**

```
chapter says: "Starburst amacrine cells left with gamma-C4 as their only
  gamma-protocadherin failed at self-avoidance, unlike cells left with other single
  isoforms. The repertoire contains at least one member that is not interchangeable
  [@mcleod2025pcdhgc4]."
record says:  (DSC-028 note) "Overall gamma-protocadherin protein is also reduced in
  this allele, and a high-expressing gamma-C4 transgene gave only incomplete rescue,
  so insufficiency of gamma-C4 is not fully separated from insufficiency of protein."
```

`source.preprint` is true and `source.journal` is bioRxiv. This is the one result
the chapter uses to qualify the "one is enough" conclusion, so the confound is
load-bearing. **A record is needed** for the protein-reduction caveat if the
chapter is to state it.

**10. :478-481, 483-519  [ANM-018, CEL-001, CEL-009, CEL-010, CEL-011, CEL-013]  defect: a count of the evidence that no record supports and that the section's own contents exceed.**

```
chapter says: "An earlier draft of this chapter stated that the short isoform supports
  antigen recognition best, and that the splice choice tunes signalling sensitivity.
  The first half has a primary behind it, and so do three results pointing the other
  way."
```

What follows is five records in four paragraphs: `CEL-011` (the opposite direction
in primary thymic T cells), `CEL-001` (large ectodomains required), `CEL-009` and
`CEL-010` (two experiments making the variable the amount), `CEL-013` (exclusion
following triggering). No record counts them, and the chapter's own closing
sentence at :516-519 treats the dose result as a further "strand". Flagged rather
than asserted, because "three" may be meant as three kinds of counter-result; as
written it undercounts.

**11. :111-113  [ANM-007]  defect: a requirement demonstrated by genetics is restated as a statement about selection, which no record in the file makes.**

```
chapter says: "Alleles cutting the maximum repertoire from 38,016 to 22,176 still
  produced specific connectivity defects in mechanosensory neurons
  [@dscam2006diversityrequired], which puts the number itself under selection."
record says:  (ANM-007) "Dscam1 isoform number is itself required for wiring fidelity,
  not merely correlated with it: two alleles that cut the maximum possible repertoire
  from 38,016 to 22,176 still produced specific connectivity defects in mechanosensory
  neurons."
```

"Required for wiring fidelity" is a laboratory result; "under selection" is a
population-genetic claim, and no record in `02-animals.yml` measures selection on
Dscam1 isoform number.

**12. :662-685  [CEL-018, CEL-019, CEL-020, CEL-022]  defect: a contrast between cultured cells and the animal is presented as two pictures, where all three sources share a name string; and the animal result's limit, which the record puts in a note, is dropped.**

```
chapter says: "how they behave with respect to dose is unusual enough to be worth
  stating precisely, because the picture in cultured cells and the picture in the
  animal are not the same."
chapter says: "Across nine genotype combinations, mouse epidermal Fgfr2-IIIb splicing
  did not shift at all until both Esrp1 and Esrp2 were deleted."
record says:  (CEL-018 note) "Measured by semi-quantitative radioactive RT-PCR on
  purified E18.5 epidermis, so the 'no change' is within the resolution of a gel rather
  than an RNA-seq quantification."
```

Computed: `esrp2009fgfr2regulators`, `bebee2015esrpprogram` and
`bebee2016esrp1kidney` share Carstens, R. P.; the 2015 and 2016 sources share four
name strings. On the bylines the cultured-cell picture and the animal picture are
not two parties, which bears on whether the discrepancy is a disagreement. **A
record is needed** for the gel-resolution limit before "did not shift at all" can
stand.

**13. :349-350  [SWI-015, SWI-016; and uncited ANM-089, ANM-090, ANM-087]  defect: a conservation claim about the insects that no record supports, and which an uncited record in the same file contradicts.**

```
chapter says: "The cascade is often presented as the insect sex-determination pathway.
  It is better described as one arrangement of a conserved bottom half."
record says:  (ANM-090, uncited) "In the termites themselves the doublesex orthologue
  is carried on a single exon in each of the four predicted transcripts recovered from
  the three termite genomes available, is not alternatively spliced, and is instead
  transcribed only in males."
record says:  (ANM-087, uncited) "Knocking down Sex-lethal in the same dung beetle
  changed nothing in either sex ... which its authors read ... as support for the gene's
  sex-determining role being a derived feature of the Drosophilidae."
```

The two cited records cover one tephritid genus and the honeybee; neither states
that the bottom of the cascade is conserved. The termite record says the bottom of
the cascade has been replaced outright in one lineage. `ANM-087`'s note adds a
constraint the writer must obey: the derived status is the authors' reading, and it
must not be used to weaken the fly results themselves.

**14. :214  [no record]  defect: an unscoped absence, uncited.**

```
chapter says: "Vertebrates have no Dscam1 repertoire, and they have something that
  does a similar job."
record says:  (DSC-006) "The vertebrate analogue reaches a per-neuron identity by a
  different route: clustered protocadherins depend on stochastic promoter activity
  rather than on splice-site competition within one pre-mRNA." — note: "the vertebrate
  promoter mechanism itself is cited there rather than measured"
```

No record states that vertebrates lack a hypervariable Dscam. The project's own
allowance covers an absence scoped to this book's corpus; the chapter asserts the
biology instead.

**15. :566  [CEL-007, CEL-008; SWI-006, SWI-007, SWI-014]  defect: a closure claim stronger than the record, plus an absence about the fly cascade that no record states.**

```
chapter says: "So the cycle closes, which the fly cascade's does not."
record says:  (CEL-008 note) "L30 of the same paper notes that the returning CD45RA
  and CD45RC epitope levels reach only about 60 to 70 per cent of those on naive cells,
  so the reversal is close to but not identical with the starting state."
```

The second half is an absence about the fly: nothing in `SWI-006`, `SWI-007`,
`SWI-013` or `SWI-014` tests whether the fly cascade reverses, and `SWI-014`
records the male state leaking at low frequency. The partial-return figure lives
only in a note, so **a record is needed** before the chapter states how completely
the cycle closes.

## Severity 3

**16. :181-184  [DSC-001 to DSC-008, DSC-015 to DSC-019, DSC-022, ANM-012]  defect: the independence disclosure is stated over sources and is true only over records.**

```
chapter says: "Of the sources behind this section, the great majority come from one
  laboratory. That includes every record challenging the self-avoidance account."
```

Computed: **7 of the 16 sources** in `#sec-dscam` share Jin, Y. as the last name
string (`wang2012dscamlcr`, `dong2022dscambalancer`, `dong2022selfavoidance`,
`dong2023dscamscreen`, `dong2025dscamfitness`, `dong2026dscamrnastructures`,
`dscam2021splicingbias`), which is not a majority of sources, let alone a great
one. Over **records** it is 20 of 30, and over the bias subsections alone 9 of 10,
so the sentence is right in the unit it does not name and wrong in the unit it
does. The second sentence holds: `DSC-005`, `DSC-016`, `DSC-017` and `DSC-018` are
all that group. Partly a question of what "this section" denotes, which is itself
worth resolving, since the sentence is the chapter's model disclosure and other
chapters are being asked to copy it.

**17. :124-131  [DSC-015, DSC-016]  defect: a conflict the record declares is dropped, in a chapter that elsewhere makes a point of carrying them.**

```
chapter says: "At those smallest repertoires a single neuron could not reliably send
  its two sister branches into different lobes. Segregation failed about as often as
  in flies with no Dscam1 at all [@dong2022selfavoidance]."
record says:  (DSC-016 note) "CONFLICT with the earlier single-isoform experiments,
  which found sister-branch segregation restored in isolated neurons expressing one
  ectodomain and concluded diversity is dispensable within a single neuron. Those
  authors name the disagreement in this line's own paragraph."
```

The earlier experiments are not themselves records in this file, so what is
sayable is that those authors name a disagreement with earlier work — which is a
kind 1 fact in the paper and promotable.

**18. :195-204  [DSC-019]  defect: a whole-animal deletion is written as a result about a dimension outside the nervous system, which the record says it cannot separate.**

```
chapter says: "The repertoire has a dimension outside the nervous system, and the
  evidence there points two ways as well."
record says:  (DSC-019 note) "A whole-animal deletion, so this does not separate an
  immune role from a neuronal one."
```

The chapter then does the right thing twice over — ":203-204 That is a large effect
for a gene usually discussed as a wiring molecule" and ":206-207 It does not follow
that the immune system reads isoform identity the way neurons do" — which is why
this is severity 3: the framing sentence asserts what the body then withholds.

**19. :556-564  [CEL-007]  defect: percentages the record says may come from a single vaccinee are printed as cohort values.**

```
chapter says: "After live attenuated yellow fever vaccination, cells recognising one
  epitope were 21 per cent CD45RA positive at two weeks and 51.5 per cent at four
  weeks."
record says:  (CEL-007 note) "The line gives no donor count and the percentages may
  come from a single vaccinee, so they should be presented as an example trajectory
  rather than a cohort mean."
```

Note kind 1 — the donor count is a fact about the paper, so promotable; until it
is, the figures cannot be framed either way.

**20. :498-505  [CEL-009, CEL-010]  defect: the clause of the record that runs against the paragraph's conclusion is dropped, and a dose-matching the note forbids is implied.**

```
chapter says: "Two experiments then suggest the variable that matters is amount rather
  than identity. Transgenic mice expressed only CD45RABC or only CD45R0 on a CD45-null
  background. T cell development and peripheral function ... tracked the amount of CD45
  rather than which isoform supplied it [@cd452004tgisoformlevel]. Comparing CD45RO,
  CD45RB and CD45RABC transgenes directly, all three gave CD4 T cell hyper-reactivity
  at intermediate expression, so that effect follows dose rather than splice form."
record says:  (CEL-009) "...and B cell development was not restored by a single isoform
  at any level."
record says:  (CEL-010 note) "The abstract states intermediate as 10 to 40 per cent of
  wild-type CD45 for the CD45RO transgene it compares against; it does not give the
  matching figures for the CD45RB and CD45RABC lines, so a claim that the three were
  dose-matched cannot be made from the abstract."
```

The dropped clause is a result in the opposite direction — a level at which
identity did matter — inside the paragraph that argues amount over identity. "All
three ... at intermediate expression" is the dose-matching the note rules out.

**21. :390-395  [SWI-031]  defect: a ratio measured in a surrogate tissue is presented as the patient's.**

```
chapter says: "The shift has been measured in a patient. In a boy with focal segmental
  glomerulosclerosis and genital anomalies carrying the 1228+4 C-to-T mutation, the
  +KTS to -KTS transcript ratio was 0.43, against 1.50 to 2.00 in healthy controls."
record says:  (SWI-031 note) "the ratios were measured by semiquantitative RT-PCR on
  RNA from immortalised lymphocytes, which is a surrogate tissue and not gonad."
```

The chapter is scrupulous about the denominator in the next sentence ("one patient
rather than a series") and silent about the tissue, in a section whose subject is
which gonad an embryo builds.

**22. :397, 405-406  [SWI-032, SWI-033, SWI-034]  defect: a heading and a conclusion pick the ratio as the causal variable where the record's own discrimination puts it on the level of one isoform, and the note says the chapter should carry both.**

```
chapter says (heading): "The mouse experiments make the ratio causal"
chapter says: "That is an isoform ratio determining which gonad an embryo builds."
record says:  (SWI-034) "Within that ratio shift the active ingredient is the level of
  one isoform rather than the absence of the other ... so Sry is suppressed by how much
  -KTS is present and does not require +KTS at all."
record says:  (SWI-034 note) "So 'dosage rather than isoform identity' and 'the splice
  choice is the decision' are both true here, at different levels, and the chapter
  should say so rather than pick one."
```

The chapter does state the dose result, 10 lines later at :415-419, so the defect
is in the heading and in the sentence offered as the section's conclusion.

**23. :375-380  [SWI-029]  defect: a paper's background summary of two other papers is cited as if it were that paper's result.**

```
chapter says: "Inserting lysine, threonine and serine between the last two zinc fingers
  abolishes DNA binding and sends the protein to nuclear speckles. The shorter form acts
  as a transcriptional activator or repressor depending on context
  [@gregoire2023ktsovarian]."
record says:  (SWI-029 note) "BACKGROUND LINE, not a result of this paper ... the claim
  must be written as what is established rather than as what this paper showed. The
  primary for the DNA-binding difference was not searched for in the corpus."
```

`confidence: medium` for that reason, and the section around the sentence is
otherwise about what this paper measured.

**24. :352-356  [SWI-015]  defect: a mechanism the record says has never been demonstrated is stated as the arrangement in that lineage.**

```
chapter says: "On the tephritid model, transformer rather than Sex-lethal holds the
  state through an autoregulatory function."
record says:  (SWI-015 note) "Confidence stays medium because the tephritid
  autoregulation itself has never been demonstrated mechanistically: the same paper
  says at L60 that nothing is known about how tephritid Tra controls the splicing of
  its own transcript, and the evidence here is comparative sequence organisation. Cite
  it for the contrast with Drosophila ... and not as a mechanism."
```

Partly inherited: the claim sentence carries "holds the state through an
autoregulatory function" too. The chapter does attribute the second half of the
record ("led those authors to conclude").

**25. :677-685  [CEL-019, CEL-022, SWI-023]  defect: two splicing-factor phenotypes are reported inside the section about the receptor switch, where all three records say the phenotype cannot be assigned to that switch.**

```
chapter says (section heading): "ESRP1 and ESRP2 make the choice"
chapter says: "Mice with a germline Esrp1 knockout were born with clefts of the lip and
  palate on both sides ... The same factor is needed to build a kidney."
record says:  (CEL-019 note) "The Esrp1 knockout changes many exons besides Fgfr2, so
  the clefting cannot be attributed to the receptor switch alone."
record says:  (CEL-022 note) "the authors state in their discussion that the Esrp mutant
  and Fgfr2 mutant phenotypes do not match completely, notably renal aplasia seen in the
  Esrp1 mutants, so the kidney defect cannot be assigned wholly to the receptor switch."
```

The chapter does make the general version of this caveat at :824-827 — "Deleting a
splicing factor changes many targets at once, so a phenotype belongs to the
programme rather than to any single isoform" — 140 lines later and about different
records.

**26. scope dropped from one-system results, five sites  [DSC-012, DSC-018, DSC-002, DSC-026, CEL-017]  defect: a measurement's system or restriction lives in the record's note and not in the prose.**

```
chapter says (:92-95): "Introns around the variable clusters persist in newly made
  transcripts while constitutive introns have already gone."
record says:  (DSC-012 note) "From re-analysis of 4-thiouridine nascent-RNA labelling in
  Drosophila S2 cells plus the authors' own labelling in the same cells, not from brain
  tissue."
```

Same shape: :137-140 writes "the same allele" where `DSC-018`'s note scopes the
survival rescue to the exon 6 single-variant alleles; :152-155 says the exon 4
deletion "rarely did damage" where `DSC-002`'s note records that it was not
defect-free, because beta-lobe fusion was excluded from the count; :224 omits that
`DSC-026` assayed 6 of the 22 Pcdh-beta genes; :606-608 omits that `CEL-017` is
adenoviral forced expression in one lineage. None reverses a direction; together
they make five single-system results read as general.

**27. :857-860  [ANM-005]  defect: one species generalised to the invertebrates.**

```
chapter says: "The same split appears in invertebrates, where splicing events differing
  between C. elegans tissues are preferentially frame-preserving and better conserved
  across Caenorhabditis than other alternative exons."
record says:  (ANM-005) "In C. elegans, ribosome-associated profiling of three tissues
  and two neuron subtypes found that the splicing events which differ between tissues
  are preferentially the frame-preserving ones and are better conserved across
  Caenorhabditis species than other alternative exons."
```

One nematode is the chapter's whole invertebrate evidence here, and the measured
multi-species version is in the uncited block (`ANM-038`: 20 of 23 animal species).

**28. :31-32, :253, :265  [ANM-001, ANM-015]  defect: three superlatives about the evidence, one of which widens a record's own scoped wording.**

```
chapter says: "Drosophila Dscam1 is the most extreme example available, and the most
  thoroughly dissected."
chapter says: "That cascade remains the cleanest example of a splicing switch running a
  developmental programme."
chapter says: "doublesex also supplies the cleanest case anywhere of two isoforms doing
  opposite things."
record says:  (ANM-015) "doublesex is the clearest case of one gene whose two isoforms
  do opposite things"
```

The record's "clearest case" is the researcher's framing rather than a source's;
"anywhere" turns it into a statement about the whole literature. No record supports
"most thoroughly dissected" or "the cleanest example of a splicing switch". The
chapter scopes two other such statements correctly, at :656-658 and :423-424.

**29. :834-836  [SWI-023]  defect: a conditional-knockout phenotype stated as the germline double knockout's.**

```
chapter says: "Ablating Esrp1 gave cleft lip and palate, and removing Esrp2 as well
  produced widespread developmental defects including failure to build a skin barrier."
record says:  (SWI-023) "...including failure to build a skin barrier when the pair was
  deleted in epidermis."
```

**30. Byline overlaps the records do not declare, compact.** Each is computed from
the records' own `authors` fields, and each is a shared name string rather than an
established shared author. Each needs a record before the chapter can present the
pair as separate parties, and the first three carry prose that invites that reading:

- **:483-489** `cd451994isoformsrecognition` ↔ `cd451994specificisoforms` share
  Johnson, P. The chapter sets "the supporting result" against "an isoform
  comparison published the same year runs the other way"; `CEL-011`'s note
  distinguishes the two designs and says nothing about the byline.
- **:846-857** `wang2008alternative` ↔ `conservedas2005humanmouseexons` share
  Burge, C. B. These are two of the three bodies of evidence `#sec-how-functional`
  says "disagree in an informative way".
- **:782-790** `il7r2007mssplicing` ↔ `galarzamunoz2022il7raso` share
  Garcia-Blanco, M. A.; the association and the measurement of its size.
- Lower stakes, for completeness: **:805-819** `fru2005splicingcourtship` ↔
  `vonphilipsborn2014fruisoforms` (Demir, E.; Dickson, B. J.); **:761-774**
  `neurexin2019ss4receptors` ↔ `dai2022neurexincerebellin` (Dai, J.; Südhof, T. C.);
  **:111/:207** `dscam2006diversityrequired` ↔ `armitage2014dscambacterial`
  (Schmucker, D.); **:308-320** `sxl1991positiveautoregulation` ↔
  `sxl1993autoregulationciselements` (Horabin, J. I.; Schedl, P.). None of these
  four is framed as independent confirmation, which is why they are here.

## Severity 4 — factual sentences with no citation, and smaller slips

**31. :15** "Almost every human gene is alternatively spliced, which on its own settles
nothing." The figure is grounded 890 lines later in the callout; at the opening it is
uncited.

**32. :73-74, :276-277** "Mutual exclusivity is the part of this system most often
stated and least often explained" and "which is the opposite of how it is usually
drawn" — two claims about how the literature presents things, with no record.

**33. :630-638** the collapsed callout "Why a spliced-out segment changes stiffness"
carries no citation and states mechanism (tandem Ig domains unfolding under load,
PEVK as an entropic spring). `ANM-023` covers the retained-elements half only.

**34. :901-902** "Two 2008 papers put alternative splicing at roughly 95 per cent of
human multi-exon genes." Only `ANM-029` gives 95 per cent; `ANM-028`'s figures are
98, 100, 92 and 86 per cent under three different conditions. The callout then
unpacks exactly that, so the opening sentence is the one a reader will quote.

**35. :610-613** "All four of those reports were read here as abstracts." Readable as
the four primaries of that subsection (1996, 1999, 2005, 2012), all `abstract_only`,
so it survives; but the Bcl-x material rests on **five** abstract-only primaries
including the 1993 paper at :577, and the 2019 review is its one full-text source.
Ambiguous rather than wrong.

**36. :880-885** "Most splicing events are rare, unconserved and probably
inconsequential." The three records behind the paragraph support rarity (`ANM-033`),
non-conservation (`ANM-009`) and an error rate (`ANM-032`); "probably
inconsequential" is the book's own judgement, and the next sentence owns the
position explicitly. Flagged, not asserted.

## Checked and clean, where a reader might expect otherwise

Recorded because a shallow pass and a thorough one are otherwise
indistinguishable.

- **Every digit in the chapter matches its record's `claim`.** I checked all of
  them: 12/48/33, 19,008, 38,016, 22,176, 396, 576, 1,584, 18,612, ~2,000, 14–50,
  64–100, 0–8, 10–48, 2–55, 40–79, 20 per cent, 2 per cent, 19/33 and five,
  12 per cent/71 per cent, 18 and 17 Pcdh-beta transcripts, 22 isoforms,
  16/74/71 per cent, 5 per cent, 4 pg, 0.43 against 1.50–2.00, 37 children,
  <15 per cent against >90 per cent, 2-fold/5-fold, 21/51.5/22.5/44.4,
  20–70 per cent, 10 of 347 and 7 of 454, 63 residues, 3,200–3,500/3,000 kDa, 364
  exons, nine genotype combinations, forty embryos, 34.25±7.27 against 49.75±7.13
  and 69 per cent at p = 0.0227, 38.6 per cent of 12,140 and 41.9 per cent of
  12,962, 25 cancers, 78.2/57.2/44.3/62.8 per cent, 2.9 × 10⁻⁷, 22,000 and
  52–80 per cent, 150,000 and 0.7 per cent, 85 and 35 per cent, 15 per cent, 98,
  100, 92, 86, 95 per cent and 100,000. No wrong digit, no swapped denominator, no
  figure taken from a note.
- **":8 Thirty-eight of its sources were read as abstracts" is exact** — 38 of the
  87 sources the chapter cites. The file now holds 42 of 112, so the number moves
  when the uncited block is written.
- **":22-23 Three of the examples ... are presented as contested here" holds.** Three
  disclosures of that kind exist, at :104-105 (one clean mechanism for all three
  clusters), :478-479 (CD45) and :586-588 (Bcl-x); a fourth at :306 is of a
  different kind, an assertion made without evidence rather than a reversal.
- **":908 The independent survey" is right.** `pan2008deepsurveying` and
  `wang2008alternative` share no author name string.
- **`#sec-one-lab`'s central negative survives the new records.** The uncited
  `hou2022sdscamtranssplicing` also carries Jin, Y. as its last name string and
  `ANM-092`'s note places it in that laboratory, so ":183-184 found one primary
  study from another group" is still true. (The unit error in the sentence above it
  is finding 16.)
- **`SWI-018`'s explicit prohibition is obeyed.** Its note says "Do not let prose
  turn this record into evidence that the CD45 switch runs backwards"; :537-543 uses
  it only for the timing of the regulator, and the reversal at :554-564 rests on
  `CEL-007` and `CEL-008`.
- **Eleven note-level prose rules on cited records are obeyed**, including
  `SWI-012` (attributed as a model at :325-326), `SWI-021` and `SWI-020` (kept
  apart), `SWI-009` (no figure attached to "far more effectively"), `CEL-003`
  (the 1.6-fold slope ratio never quoted as a height), `CEL-006` (the bridging
  model not stated), `SWI-025` (no quantified null implied), `SWI-028` ("reported
  to raise CD45RA expression" attributed), `DSC-014` and `DSC-020` (both conflicts
  carried), and `SWI-035`, whose rule the chapter answers in so many words at
  :430-431: "What those mutations do instead is not stated in the material
  available here."
- **:656-658 and :423-424 scope their absences to this book's corpus**, which is the
  form the project allows, and `CEL-021`'s note backs the first.
- **:703-706 is the model handling of a conflict**: it states why the prostate series
  and the IIIb-to-IIIc account are not strictly contradictory, in the terms
  `CEL-023`'s note sets out.

---

## Coverage

"Factual sentences" = sentences carrying a citation, a figure, a percentage, or a
quantifier of scope (*every*, *most*, *only*, *no*), counted mechanically per `##`
section. Every one was checked against every record under the bibkeys cited in its
paragraph, and against those records' notes.

Four findings (2, 26, 28, 30) touch more than one section and are counted in each
section they touch, so the last column sums to 45 section-touches across **36
numbered findings**.

| `##` section | lines | `[@` cites | distinct sources | factual sentences checked | findings touching it |
|---|---|---|---|---|---|
| First draft (callout) and opening | 4–28 | 0 | 0 | 4 | 1 |
| Dscam1: diversity by combination | 29–248 | 36 | 20 | 54 | 14 |
| Sex determination in *Drosophila* | 249–367 | 20 | 13 | 25 | 5 |
| Sex determination in humans: WT1 | 368–448 | 10 | 7 | 19 | 3 |
| CD45: a switch on T cell activation | 449–572 | 18 | 14 | 32 | 5 |
| Bcl-x: two products that oppose each other | 573–614 | 7 | 6 | 9 | 3 |
| Titin: splicing sets cardiac stiffness | 615–629 | 2 | 1 | 3 | 1 |
| Why a spliced-out segment changes stiffness (callout) | 630–639 | 0 | 0 | 0 | 1 |
| FGFR: one exon pair decides the ligand | 640–707 | 9 | 6 | 18 | 3 |
| PKM: the switch tumours do not make | 708–748 | 5 | 5 | 10 | 2 |
| Two more cases at a ligand-binding surface | 749–799 | 5 | 5 | 12 | 1 |
| *fruitless*: one splice choice specifies a behaviour | 800–821 | 2 | 2 | 2 | 1 |
| Splicing regulators as developmental switches | 822–840 | 3 | 3 | 3 | 1 |
| How much of this is functional | 841–897 | 7 | 7 | 16 | 3 |
| The 95 per cent figure and its denominators (callout) | 899–916 | 2 | 2 | 5 | 1 |
| **total** | **916** | **126** | **87** | **212** | **45 touches, 36 findings** |

By severity: **3 severity 1, 12 severity 2, 15 severity 3, 6 severity 4.**

Whole-file passes behind the table: bibkey diff chapter against yml in both
directions; bibkey → chapter-line index; a walk of all 125 records on cited sources
to a chapter sentence; pairwise author-name intersection across all 87 cited
sources (41 overlapping pairs, all read); `abstract_only` and `preprint` censuses;
a grep of the 25 uncited bibkeys across every chapter and every research file; a
grep of the whole record file for
`laborator|same group|byline|name string|independen` (46 hits, read in full); and
the note sweep for prose rules (27 cited records, each ticked).

---

## Judgement

The chapter is honest about its biology and, where it talks about its evidence,
honest in two registers at once — which is the problem. Not one digit in it is
wrong, denominators travel with their numbers, the hardest conflicts are stated
rather than smoothed, four separate places disclose that an earlier draft of this
chapter was wrong, and one subsection exists for no purpose except to say that the
most interesting result in it rests on a single laboratory. That subsection is the
best evidence-handling I have seen in this book, and it is also the measure the rest
of the chapter fails — including, in its own first sentence, the unit it counts in.
The same discipline is applied nowhere else: two mouse nulls sharing five name
strings become "the same null result holds" in a second model; a 1996-against-1999
dispute whose bylines share a name string becomes the literature answering one
question twice; a cultured-cells-against-the-animal contrast runs on three sources
sharing a name string; the three experiments that confirm the Dscam1 mechanism all
carry one last-author name string and the prose presents them as fact; and two
reviews supply primary mechanism and phenotype in the book's reporting voice at
five sites while a third review is correctly labelled. Where the chapter
overstates, it overstates the standing of its evidence and almost never the
biology — and the sharpest instances land in headings ("Four experiments, four
different signs", where the records hold three experiments and two directions; "The
mouse experiments make the ratio causal", where the record's own discrimination
puts the cause on the level of one isoform) and in the sentence that generalises the
PKM lesson to the rest of the book, which also reverses a direction the body states
correctly four lines earlier.

Against that, the chapter **understates what this book now holds**, and that is the
larger defect. Seventy records — two complete research passes, the animal tree and
the first six worked cases outside the fly, the mouse and human — were added a
fortnight after the prose was last written and have never been read by a writer.
One answers the question the chapter closes on, in the negative, at one locus
(`ANM-094`). One contradicts a conservation claim the chapter makes in its own
voice (`ANM-090` against :350). Five are the measured, five-species version of a
conservation argument the chapter currently runs on a 2005 EST comparison. One of
them corrected the boundary ruling that assigns this territory. The chapter's
title, "Animals and humans", is accurate for what it cites, and the book part it
sits in is called "Across the tree of life". Writing that block in is worth more
than every finding in Part 2 combined — and the independence disclosures the block's
own notes carry, the shared senior-author name string between the animal tree and
the re-wiring thesis, the mite as this chapter's own Dscam laboratory in another
phylum, the thermosensitive intron as one laboratory throughout, are the discipline
`#sec-one-lab` already knows how to apply and the rest of the chapter does not.
