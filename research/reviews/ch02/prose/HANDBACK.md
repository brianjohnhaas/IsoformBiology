# Reviewer report — `chapters/02-animals.qmd` against `research/02-animals.yml`

Written 2026-12-12 by the ch02 prose review, the chapter's first. Read-only pass:
no chapter and no `research/*.yml` was edited, nothing was staged or committed, no
paper was opened and `paperclip` was not run.

State the review was made against, because other agents are live in this tree:

```
HEAD at review start     e37dacf
HEAD at write-up         26c4408   (other agents committed to other chapters while this ran)
chapters/02-animals.qmd  f4c60bd8e36cf38c1b01cc94792d71e1   916 lines
research/02-animals.yml  39696c5acef29c2a5a2a201715fd94b1   195 claims, 50 leads
```

Both target files were byte-identical at the start and the end of the review, at
the md5s above, so nothing here was read against a moving file.

**The record ids are `ANM-`, `DSC-`, `CEL-` and `SWI-`, not `ANI-`.** The file
carries four prefixes — 103 `ANM`, 28 `DSC`, 28 `CEL`, 36 `SWI` — and `ANM-010`,
`ANM-011` and `SWI-001` are absent numbers, not missing records.

Method. Read the chapter end to end in blocks with line numbers. Built a
bibkey → chapter-line index and a record dump carrying every claim, note, byline,
`text_access` and `preprint` flag, then checked each cited sentence against every
record under the bibkeys cited in its paragraph. Digits were checked against
`claim` text only, and the misses were then checked against `note:` so that a
note-only figure could not pass as a claim. Byline overlap was computed
mechanically across all 87 cited sources rather than read off the notes. Every
line range below was opened before it was cited.

Whole-file checks run in support:

- 112 distinct sources, 87 of them cited. **No phantom citations:** every `@key`
  in the chapter resolves to a bibkey in the file; the only non-bibkey `@` tokens
  are `@sec-one-lab`, `@sec-how-functional` and `@sec-as-nmd`.
- `grep` of the 25 uncited bibkeys across `chapters/` and all `research/*.yml`:
  each appears in `research/02-animals.yml` and nowhere else in the repository.
- Pairwise author-name-string intersection over the 87 cited sources: 41 pairs
  share at least one name string. Four of those pairs carry a sentence in the
  chapter that reads as independence (below).
- `abstract_only` census: 38 of the 87 cited sources, 42 of all 112.
- `preprint: true` sources: `dscam2021splicingbias`, `dong2022selfavoidance`,
  `mcleod2025pcdhgc4`, `eleftheriadi2025isoseqclustering`,
  `mitchell2025dungbeetlesexcascade`.

---

# Part 1 — the uncited records

## The count, verified

**70 of the 195 records are cited nowhere in the prose.** They sit under 25 of
the 112 bibkeys, and they are **a contiguous block, `ANM-036` to `ANM-105`.**

That block is not scattered neglect. `git log` shows the chapter's last content
commit is `93fc14c`, "Deepen chapter 2, and correct three things it stated as
settled", dated 2026-11-22, while the records were added on 2026-12-05 in two
commits: `0216fc3` ("39 records give chapter 2 an animal tree", `ANM-036`–`074`)
and `3ef41ac` ("chapter 2 gets six worked cases", `ANM-075`–`105`). **The prose
is two research passes out of date.** Nothing was dropped by a writer; no writer
has seen this material.

The two passes left their own reports, which I read and which set out what each
block is for: `research/reviews/ch02/gaps/TREE-REPORT.md`,
`research/reviews/ch02/cases/CASES-REPORT.md`, and the coverage pass that
commissioned them, `research/reviews/ch02/coverage/REPORT.md`. The triage below
is mine, but where those reports name a destination I say so rather than
re-deriving it.

A caution for whoever writes from this block: of the 70, **27 records' claims
state an interpretation the records attribute to their authors** (`ANM-040`,
`042`, `043`, `048`, `051`, `055`, `057`, `059`, `063`, `070`, `079`, `080`,
`083`, `087`, `091`, among others), and **13 carry a SCHEMA note kind 2 — a rule
for the prose that can never become a claim** (`ANM-047`, `049`, `052`, `061`,
`062`, `071`, `076`, `078`, `080`, `083`, `085`, `090`, `092`, `093`, `094`,
`103`, `105`). Those rules are the reason several of these claims are worded as
narrowly as they are.

## Bucket A — unused material the chapter should be using: the animal tree (42 records)

The chapter sits in the book part called "Across the tree of life" and contains
no animal tree; the coverage pass measured about 200 words of 7,424 doing that
work. These records are the fix, and none of them is cited.

| records | source | what it is | where it would go |
|---|---|---|---|
| `ANM-036`, `037`, `038`, `039`, `040`, `041`, `042`, `043`, `044`, `045`, `071`, `072` | `graubove2018exonskipping` | prevalence and event mode clade by clade across 65 eukaryotic transcriptomes; frame preservation in 20 of 23 animal species; the architectural correlate and the authors' refusal to run it symmetrically for retention; the taxon-sampling limit stated in the survey's own introduction | a new `##` section. `ANM-045` belongs beside the first-draft callout at L8–L12, which discloses abstract-only sourcing and single-laboratory dependence and says nothing about taxon sampling. `ANM-043` belongs in the closing paragraph at L887–L896, as the evolutionary counterpart of the mix-versus-amount distinction the chapter ends on |
| `ANM-046`, `047`, `048` | `fernandezvalverde2015amphimedon` | one demosponge: under 32 per cent of detected transcripts alternatively spliced, retention dominant, skipping at 1.8 per cent of events; the authors' own placement of the result | the base of the same new section. Note `ANM-039`'s declaration that this is the **same sponge species** Grau-Bové measured, so the two are one species measured twice and not a sample of sponges |
| `ANM-049`, `050`, `051`, `052`, `053`, `073`, `074` | four coleoid-editing sources | a route to protein diversity from one locus that is not splice-site choice, with a live two-sided dispute whose engagement is itself recorded (`ANM-053`) and one side calling the other's conclusion an artefact of detection (`ANM-074`) | its own section. The book's premise is proteome diversity from a fixed genome, and the phrase "RNA editing" appears in no chapter; `ANM-049`'s note forbids computing a proteome-wide percentage from the site count |
| `ANM-054`, `055` | `duan2024hemipteraneditome` | the same mode gained more than once inside the insects, so coleoids are not a lone anecdote | with the above |
| `ANM-056`, `057`, `058`, `059`, `060` | two nematode sources | spliced-leader usage mapped onto nematode phylogeny, then a contradiction of it from a byline sharing no name string, and operon prevalence differing several-fold inside one phylum | its own subsection. `ANM-058` against `ANM-056`/`057` is a genuine between-group disagreement, which this chapter is otherwise careful to flag and currently has only inside single laboratories |
| `ANM-061`, `062`, `063` | `torresmendez2022parallelsplicing` | one ancient neural splicing programme, almost entirely re-targeted between flies and mice (19 of 157 orthologue pairs, 4 at matching positions) | this is the record that bridges the chapter's fly half and its mammalian half, which currently sit side by side with nothing between them. `ANM-061`'s note forbids stating the overlap as zero; `ANM-063`'s note declares the shared senior author and institution with the `graubove2018` block, so the tree and the re-wiring thesis are **not two independent lines** |
| `ANM-064`, `065` | `eleftheriadi2025isoseqclustering` (preprint) | 17 animal species across seven phyla is the whole long-read breadth one benchmark could assemble, and recovery depends on assembly strategy | the method side of the sampling disclosure, beside `ANM-045` |
| `ANM-066`, `067`, `068`, `069`, `070` | `vertebrates2012splicinglandscape`, `mammals2012isoformregulation` (both abstract-only, both `RESOLVE_FROM_DOI`) | organ splicing profiles grouping by species rather than by organ within six million years; nine tissues in four mammals and a bird with expression conserved and splicing often lineage-specific; the five regulator families inferred as ancestral in mammals | **`#sec-how-functional`, L853–L860.** That paragraph is the chapter's conservation argument and it currently runs on one 2005 human-mouse EST comparison plus one *C. elegans* paper. `ANM-069` is the same proposition measured directly in five species. `ANM-066`'s note records that this is the pair a project lead had written off as absent |

## Bucket B — unused worked cases outside the fly, the mouse and human (28 records)

The chapter's strength is its worked cases and every one of them is *Drosophila*,
mouse, human or cultured mammalian cells. These are the first exceptions, and
none is cited.

| records | case | design | where it would go |
|---|---|---|---|
| `ANM-081`, `082`, `083` | broad-horned beetle *dsx* | isoform-restricted dsRNA with a shared-region positive control and two negatives in one experiment; plus an isoform-specific knockdown that found nothing (`ANM-083`) | `#sec-sexdet-fly` → "The memory sits elsewhere in other insects" (L347–L366), which currently has two taxa |
| `ANM-084`, `085` | Colorado potato beetle *ethr* | isoform-specific knockdown, non-target isoform measured and unmoved, two different secondary failures at one transition | same section |
| `ANM-086`, `087`, `088` | dung beetle *tra* → *dsx* | regulator knockdown read out as isoform choice; a *Sex-lethal* null; and the sample sizes behind both nulls (16 animals against 3) | same section, and `ANM-087` bears directly on the chapter's framing at L349–L350 (below) |
| `ANM-089`, `090`, `091` | termite *dsx* | a social lineage that replaced sex-specific splicing with male-specific transcription, and a failed search for the operator | same section. **This is the record that qualifies "a conserved bottom half" at L350** |
| `ANM-092`, `093`, `094` | spider mite *sDscam* | trans-splicing as the majority route at one locus, and `ANM-094`: more isoforms, the same recognition repertoire | `ANM-094` answers the chapter's own closing question at L895–L896 in the negative, at one locus. **It must carry the disclosure in `ANM-092`'s note**: this byline shares seven name strings including the last author with the laboratory behind `#sec-one-lab`, so it is that group in another phylum and not convergent support |
| `ANM-095`, `096` | zebrafish *spastin* | two proteins from two start codons on one message, each blocked separately, with reciprocal cross-rescue and a Kozak control for the failed direction | a new case section. `ANM-096`'s note calls this the strongest isoform-specificity design in the file, the Dscam1 and protocadherin sections included |
| `ANM-097`, `098` | zebrafish *neflb* | one junction blocked, the embryonic form persists, 89 per cent less swimming with no cell loss and no thinner cord | same |
| `ANM-099`, `100`, `101` | zebrafish *tardbpl* | a splice isoform of a paralogue masking a null; specificity supplied by the background, not by the reagent, which `ANM-100` states explicitly | same, and `ANM-100` is the control the chapter would need to write it honestly |
| `ANM-102`, `103`, `104` | *Drosophila* `dmpi8` | a thermosensitive intron as population genetics; splicing efficiency tracks altitude within one allele class while **the allele frequency does not** (`ANM-103`) | `ANM-103` is the cleanest counterpart to the chapter's own scepticism: the variant everyone would expect to be commoner where it pays is not. `ANM-104`'s note records that all three bylines share a last author, so this case cannot be called replicated |
| `ANM-075`–`080` | painted turtle *Dmrt1* | measurement only — no isoform in any reptile has been perturbed; `ANM-079` is the authors saying the ratio result needs functional testing, `ANM-077` is an isoform that exists or not depending on the reference | usable as a measurement case with its own limits attached, not as a worked case. `ANM-076`'s note forbids turning incubation temperature into a statement about males and females: no embryo was sexed |
| `ANM-105` | horned beetle *dsx* primary | the primary reports a **whole-gene** knockdown, while three documents in this corpus attribute an isoform-restricted version to it | defensive. The chapter does not currently make that error, and this record is what keeps it from being introduced |

## Bucket C — superseded: none

No uncited record is superseded by anything the chapter already says. The two
nearest cases are internal to the new block: `ANM-056`/`057`'s confinement of
SL2-type leaders to one clade is partly overturned by `ANM-058`, and `ANM-037`'s
detection explanation is upgraded from a possibility to a measured association by
`ANM-072`. Both pairs are recorded as pairs and both halves are wanted.

## Bucket D — bounded by another chapter's allocation (3 records, none wholly out of scope)

- **`ANM-041`** (one ciliate with the animal-like frame bias) — non-animal
  eukaryotes are chapter 3's territory under
  `research/reviews/BOUNDARY-ch02-ch03.md`. Its own note says it exists only so
  that chapter 2's animal-specific sentence in `ANM-040` is written against its
  exception rather than around it, and that chapter 2 should cross-reference
  rather than develop the ciliate.
- **`ANM-044`** — the exon-definition mechanism itself is chapters 1 and 11 by the
  same boundary ruling; chapter 2 keeps only why the distribution across lineages
  takes the shape it does. The note adds that no chapter sentence may state the
  mechanism symmetrically for the two event types, because `ANM-071` is the
  paper's own refusal of that reading.
- **`ANM-036`**'s unicellular-holozoan comparison group is chapter 3's subject and
  appears here only as the outgroup that makes the animal comparison readable.

Two further scope notes rather than records: `ANM-059`'s cross-eukaryote
cross-reference is chapter 3's by the boundary ruling and, as of 2026-12-05,
chapter 3's research file carried no record for it, so that pointer has nothing to
point at. And `ALLOCATION.md` has **no row for prevalence or event mode by animal
lineage** — its nearest row homes cassette-exons-against-intron-retention-across-taxa
in chapter 3, whose own reviewer declined the animal interior. A row is needed
before this material is written, or it will be written twice or not at all.

---

# Part 2 — findings in the prose, ranked

## Severity 1

**`chapters/02-animals.qmd`:724, 726, 732-733, 744  [SWI-025, SWI-026, SWI-027]  defect: two mouse nulls whose bylines share five of seven authors are presented as a second, independent confirmation; the heading claims four directions where the records give three experiments and two directions; and the chapter's own summary four lines later contradicts the heading.**

```
chapter says (heading): "Four experiments, four different signs"
chapter says: "Deleting the tumour-associated isoform in mouse has now been done in
  several tissues, and the results do not agree on a direction."
chapter says: "The same null result holds in a second tumour type and a different
  driver genotype: in a Kras and Trp53 model of pancreatic ductal adenocarcinoma,
  deletion of Pkm2 changed neither overall survival nor tumour size."
chapter says: "Removing the isoform in vivo gives no effect twice and a protective
  effect once."
record says:  (SWI-026 note) "Five of this paper's seven authors also appear on
  SWI-025, so the two nulls are not independent groups."
```

The three *in vivo* experiments are colon (`SWI-025`), pancreas (`SWI-026`) and
colon again (`SWI-027`), so "several tissues" is two tissues; the signs are null,
null, tumour-promoting, so "four different signs" is at most three and the body
says two. No record counts the experiments. I computed the overlap independently:
`hillis2018pkm2pdac` and `lau2017pkm2colon` share the name strings Dayton, T. L.,
Di Vizio, D., Hillis, A. L., Lau, A. N. and Vander Heiden, M. G. This is the
section whose stated lesson — that a forced ratio in culture does not establish
the job the ratio does naturally — the whole chapter leans on, so the strength of
the three results is load-bearing.

**:615-627, 640-658, 689-692  [ANM-022, ANM-023, ANM-024, ANM-025, ANM-026, ANM-027; CEL-018]  defect: two reviews are cited for primary findings in the book's reporting voice, at five sites, one of which a record's note names as a review and names the primary that should replace it.**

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
review"; the chapter marks it as a review nowhere, and the section heading
("Titin: splicing sets cardiac stiffness") plus "is sufficient to alter" is one
notch above the review's own "impairs". `holzmann2011fgfrigiiisplicing`
(`conf=medium`, *Journal of Nucleic Acids*) is cited at :645 for the exon's
position in the ligand-binding site, at :648 for two mouse deletion phenotypes,
and at :692 for the tumour association — three primary findings, none of them
measured in that paper. The chapter does mark its other review: ":598 A 2019
review states the mechanism as direct inhibition". So this is inconsistency, not
habit, and `CONTRIBUTING.md`'s rule against citing a review for a primary finding
is broken at five sites while being honoured at one.

**:583-600  [ANM-019, ANM-020, CEL-014, CEL-015]  defect: a disagreement between two primaries is presented as the literature answering one question twice in opposite directions, where the two bylines share an author — and so does the paper that established the phenotype. No record declares the overlap.**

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
Kelekar, A.; Harris, M. H.; Harlan, J. E.; Fesik, S. W.; Thompson, C. B. — they
share **Thompson, C. B.**, who is also on `bclx1993dominantregulator`, the paper
cited at :577 for the antagonism itself (shared with 1996 as Boise, L. H. and
Thompson, C. B.). "Answered twice, in opposite directions" and "the same question
was answered the other way" both read as two parties; on the bylines this is in
part one group revising itself. **A record is needed**: the overlap is in no claim
and in no note, and under SCHEMA it is a kind 1 fact — it is in the documents and
can be anchored. Until then the chapter can say only that two reports with a
shared author point opposite ways, and the honest version of that sentence is
stronger evidence for the chapter's thesis about tidy isoform stories, not weaker.

## Severity 2

**:71-75  [DSC-006, DSC-009, DSC-013, DSC-014]  defect: a heading and an uncited paragraph state one mechanism as settled fact for the whole system, and the same subsection contests it 30 lines later.**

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

**:246-247  [DSC-027]  defect: a contrast the record's note says is this project's reading and not in the paper is stated in the reporting voice, immediately after that paper's citation.**

```
chapter says: "[@wiseglass2024pcdhcis]. Dscam1 has no counterpart to that step, so
  the two systems are least alike exactly where the recognition happens."
record says:  (DSC-027 note) "The requirement has no counterpart in Dscam1
  homodimerisation, but that contrast is this researcher's reading and is not stated
  in this paper."
```

Under SCHEMA this is note kind 3: either the chapter owns it in its own voice or
the sentence is not written. Sitting flush against the citation, it reads as the
paper's.

**:238-242  [DSC-028]  defect: a preprint's conclusion is stated without the confound its record records, and without the chapter saying it is a preprint.**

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

**:478-481, 483-519  [ANM-018, CEL-001, CEL-009, CEL-010, CEL-011, CEL-013]  defect: a count of the evidence that no record supports and that the section's own contents exceed.**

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
sentence at :516–519 treats the dose result as a further "strand". Flagged rather
than asserted only because "three" may be meant as three kinds of counter-result;
as written it undercounts, and this is exactly the shape of defect the other
chapters' reviews keep finding.

**:111-113  [ANM-007]  defect: a requirement demonstrated by genetics is restated as a statement about selection, which no record in the file makes.**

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
Dscam1. (The nearest thing in the file is `DSC-019`'s infection-survival result,
which is a different argument and sits 90 lines later.)

**:662-685  [CEL-018, CEL-019, CEL-020, CEL-022]  defect: a contrast between cultured cells and the animal is presented as two pictures, where all three sources are one laboratory's successive work; and the animal result's limit, which the record puts in a note, is dropped.**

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
`bebee2016esrp1kidney` share Carstens, R. P. (and the 2015/2016 pair shares four
names). The cultured-cell picture and the animal picture are the same group, which
makes the discrepancy a refinement rather than a disagreement — and the chapter
has a subsection elsewhere whose whole point is to disclose exactly this. **A
record is needed** for the gel-resolution limit before "did not shift at all" can
stand.

**:349-350  [SWI-015, SWI-016; and uncited ANM-089, ANM-090]  defect: a conservation claim about the insects that no record supports, and which an uncited record in the same file contradicts.**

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
the cascade has been replaced outright in one lineage, so "conserved bottom half"
is wrong as a generalisation and right only as a statement about the two taxa the
section actually carries. `ANM-087`'s note adds a constraint the writer must
obey: the derived status is the authors' reading, and it must not be used to
weaken the fly results themselves.

**:214  [no record]  defect: an unscoped absence, uncited.**

```
chapter says: "Vertebrates have no Dscam1 repertoire, and they have something that
  does a similar job."
record says:  (DSC-006) "The vertebrate analogue reaches a per-neuron identity by a
  different route: clustered protocadherins depend on stochastic promoter activity
  rather than on splice-site competition within one pre-mRNA." — note: "the vertebrate
  promoter mechanism itself is cited there rather than measured"
```

No record states that vertebrates lack a hypervariable Dscam. The project's own
allowance covers "no primary for that in this book's corpus"; the chapter asserts
the biology instead.

**:566  [CEL-007, CEL-008; SWI-006, SWI-007]  defect: a closure claim stronger than the record, plus an absence about the fly cascade that no record states.**

```
chapter says: "So the cycle closes, which the fly cascade's does not."
record says:  (CEL-008 note) "L30 of the same paper notes that the returning CD45RA
  and CD45RC epitope levels reach only about 60 to 70 per cent of those on naive cells,
  so the reversal is close to but not identical with the starting state."
```

The second half is an absence about the fly: nothing in `SWI-006`, `SWI-007`,
`SWI-013` or `SWI-014` tests whether the fly cascade reverses — `SWI-014` in fact
records the male state leaking at low frequency. The partial-return figure lives
only in a note, so **a record is needed** before the chapter can state how
completely the cycle closes.

## Severity 3

**:556-564  [CEL-007]  defect: percentages the record says may come from a single vaccinee are printed as cohort values.**

```
chapter says: "After live attenuated yellow fever vaccination, cells recognising one
  epitope were 21 per cent CD45RA positive at two weeks and 51.5 per cent at four
  weeks."
record says:  (CEL-007 note) "The line gives no donor count and the percentages may
  come from a single vaccinee, so they should be presented as an example trajectory
  rather than a cohort mean."
```

Note kind 1 (the donor count is a fact about the paper): promotable, and until it
is promoted the figures cannot be framed either way.

**:390-395  [SWI-031]  defect: a ratio measured in a surrogate tissue is presented as the patient's.**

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

**:92-95  [DSC-012]  defect: a cell-line measurement stated without its system.**

```
chapter says: "Introns around the variable clusters persist in newly made transcripts
  while constitutive introns have already gone, so variable exon splicing is
  substantially the slower process [@dong2026dscamrnastructures]."
record says:  (DSC-012 note) "From re-analysis of 4-thiouridine nascent-RNA labelling
  in Drosophila S2 cells plus the authors' own labelling in the same cells, not from
  brain tissue."
```

Same shape at :137-140 (`DSC-018`'s note scopes the survival rescue to the exon 6
single-variant alleles; the chapter writes "the same allele"), at :153
(`DSC-002`'s note records that the exon 4 mutant was not defect-free because
beta-lobe fusion was excluded from the count, where the chapter says "rarely did
damage"), at :224 (`DSC-026`'s note: 6 of the 22 Pcdh-beta genes were assayed),
and at :606-608 (`CEL-017`'s note: adenoviral forced expression in one lineage).

**:375-380  [SWI-029]  defect: a paper's background summary of two other papers is cited as if it were that paper's result.**

```
chapter says: "Inserting lysine, threonine and serine between the last two zinc fingers
  abolishes DNA binding and sends the protein to nuclear speckles. The shorter form acts
  as a transcriptional activator or repressor depending on context
  [@gregoire2023ktsovarian]."
record says:  (SWI-029 note) "BACKGROUND LINE, not a result of this paper ... the claim
  must be written as what is established rather than as what this paper showed. The
  primary for the DNA-binding difference was not searched for in the corpus."
```

`confidence: medium` for that reason. The chapter's sentence is in the right form
("is established") only if the reader does not read the citation as provenance;
the section around it is otherwise about what this paper measured.

**:857-860  [ANM-005]  defect: one species generalised to the invertebrates.**

```
chapter says: "The same split appears in invertebrates, where splicing events differing
  between C. elegans tissues are preferentially frame-preserving and better conserved
  across Caenorhabditis than other alternative exons."
record says:  (ANM-005) "In C. elegans, ribosome-associated profiling of three tissues
  and two neuron subtypes found that the splicing events which differ between tissues
  are preferentially the frame-preserving ones and are better conserved across
  Caenorhabditis species than other alternative exons."
```

One nematode is the chapter's whole invertebrate evidence here, and the better
version of this sentence is in the uncited block (`ANM-038`: 20 of 23 animal
species).

**:31-32, :253, :265  [ANM-001, ANM-015]  defect: three superlatives about the evidence, one of which widens a record's own scoped wording.**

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

The record's "clearest case" is itself the researcher's framing rather than a
source's; "anywhere" turns it into a statement about the whole literature. No
record supports "most thoroughly dissected" or "the cleanest example of a splicing
switch". These are cheap to rescope to this book's corpus, which the chapter does
correctly at :656-658 and :424.

**:834-836  [SWI-023]  defect: a conditional-knockout phenotype stated as the germline double knockout's.**

```
chapter says: "Ablating Esrp1 gave cleft lip and palate, and removing Esrp2 as well
  produced widespread developmental defects including failure to build a skin barrier."
record says:  (SWI-023) "...including failure to build a skin barrier when the pair was
  deleted in epidermis."
```

**Byline overlaps the records do not declare, compact.** Each is computed from the
records' own `authors` fields; each is a kind 1 fact and needs a record before the
chapter can call any of these pairs separate, and three of them carry prose that
invites the reading:

- **:483-489** `cd451994isoformsrecognition` ↔ `cd451994specificisoforms` share
  Johnson, P. The chapter sets them as "the supporting result" against "an isoform
  comparison published the same year runs the other way"; `CEL-011`'s note
  distinguishes the two designs and says nothing about the byline.
- **:846-857** `wang2008alternative` ↔ `conservedas2005humanmouseexons` share
  Burge, C. B. These are two of the three bodies of evidence the chapter says
  "disagree in an informative way" in `#sec-how-functional`.
- **:782-790** `il7r2007mssplicing` ↔ `galarzamunoz2022il7raso` share
  Garcia-Blanco, M. A.; the association and the measurement of its size are the
  same party.
- Lower stakes, listed for completeness: **:805-819** `fru2005splicingcourtship` ↔
  `vonphilipsborn2014fruisoforms` (Demir, E.; Dickson, B. J.); **:761-774**
  `neurexin2019ss4receptors` ↔ `dai2022neurexincerebellin` (Dai, J.; Südhof, T. C.);
  **:111/:207** `dscam2006diversityrequired` ↔ `armitage2014dscambacterial`
  (Schmucker, D.); **:308-320** `sxl1991positiveautoregulation` ↔
  `sxl1993autoregulationciselements` (Horabin, J. I.; Schedl, P.). None of these
  four is framed as independent confirmation, which is why they are here and not
  above.

## Severity 4 — factual sentences with no citation, and smaller slips

- **:15** "Almost every human gene is alternatively spliced, which on its own settles
  nothing." The figure is grounded 890 lines later in the callout; at the opening it
  is uncited.
- **:73-74** "Mutual exclusivity is the part of this system most often stated and
  least often explained" and **:276-277** "which is the opposite of how it is usually
  drawn" — two claims about how the literature presents things, with no record.
- **:630-638** the collapsed callout "Why a spliced-out segment changes stiffness"
  carries no citation and states mechanism (tandem Ig domains unfolding under load,
  PEVK as an entropic spring). `ANM-023` covers the retained-elements half only.
- **:901-902** "Two 2008 papers put alternative splicing at roughly 95 per cent of
  human multi-exon genes." Only `ANM-029` gives 95 per cent; `ANM-028`'s figures are
  98, 100, 92 and 86 per cent on three different conditions. The callout then
  unpacks exactly that, so the opening sentence is the one the reader will quote.
- **:611-612** "All four of those reports were read here as abstracts." Readable as
  the four primaries of that subsection (1996, 1999, 2005, 2012), all of which are
  `abstract_only`, so it survives; but the Bcl-x material rests on **five**
  abstract-only primaries including the 1993 paper at :577, and the 2019 review is
  the one full-text source. Ambiguous rather than wrong.
- **:880-885** "Most splicing events are rare, unconserved and probably
  inconsequential." The three records behind the paragraph support rarity
  (`ANM-033`), non-conservation (`ANM-009`) and an error rate (`ANM-032`);
  "probably inconsequential" is the book's own judgement, and the sentence after it
  owns the position explicitly. Flagged, not asserted.

## Checked and clean, where a reader might expect otherwise

Recorded because a shallow pass and a thorough one are otherwise indistinguishable.

- **Every digit in the chapter matches its record's `claim`.** I checked all of
  them: 12/48/33, 19,008, 38,016, 22,176, 396, 576, 1,584, 18,612, ~2,000, 14–50,
  64–100, 0–8, 10–48, 2–55, 40–79, 20 per cent, 2 per cent, 19/33 and five,
  12 per cent/71 per cent, 18 and 17 of the Pcdh-beta transcripts, 22 isoforms,
  16/74/71 per cent, 5 per cent, 4 pg, 0.43 against 1.50–2.00, 37 children,
  <15 per cent against >90 per cent, 2-fold/5-fold, 21/51.5/22.5/44.4,
  20–70 per cent, 10 of 347 and 7 of 454, 63 residues, 3,200–3,500/3,000 kDa, 364
  exons, nine genotype combinations, forty embryos, 34.25±7.27 against 49.75±7.13
  and 69 per cent at p = 0.0227, 38.6 per cent of 12,140 and 41.9 per cent of
  12,962, 25 cancers, 78.2/57.2/44.3/62.8 per cent, 2.9 × 10⁻⁷, 22,000 and
  52–80 per cent, 150,000 and 0.7 per cent, 85 and 35 per cent, 15 per cent, 98,
  100, 92, 86, 95 per cent and 100,000. No wrong digit, no swapped denominator.
- **":8 Thirty-eight of its sources were read as abstracts" is exact** — 38 of the
  87 sources the chapter cites. (The file now holds 42 abstract-only sources of
  112, so the number will move when the uncited block is written.)
- **":22-23 Three of the examples ... are presented as contested here" holds.**
  Three disclosures of that kind exist, at :104-105 (one clean mechanism for all
  three clusters), :478-479 (CD45) and :586-588 (Bcl-x); a fourth at :306 is of a
  different kind, an assertion made without evidence rather than a reversal.
- **":908 The independent survey" is right.** `pan2008deepsurveying` and
  `wang2008alternative` share no author name string.
- **`#sec-one-lab` survives its own test, and survives the new records.** Six cited
  Dscam sources carry Jin, Y. as last author (`wang2012dscamlcr`,
  `dong2022dscambalancer`, `dong2022selfavoidance`, `dong2023dscamscreen`,
  `dong2025dscamfitness`, `dscam2021splicingbias`), supplying 20 of the section's
  30 records, and `DSC-022` is the one primary from another group. The uncited
  `hou2022sdscamtranssplicing` is also Jin, so ":183-184 found one primary study
  from another group" is still true. The one gap: no record's *claim* states the
  laboratory identity — it is computable from the `authors` fields and asserted in
  `DSC-022`'s claim as "an independent laboratory", with the forward-citation
  census living in lead 28, which is **not citable**. The chapter states it in its
  own voice, which SCHEMA permits for a kind 3 judgement; a kind 1 record of the
  shared last author would let it be checked.
- **`SWI-018`'s explicit prohibition is obeyed.** Its note says "Do not let prose
  turn this record into evidence that the CD45 switch runs backwards"; :537-543 uses
  it only for the timing of the regulator, and the reversal at :554-564 rests on
  `CEL-007` and `CEL-008`.
- **`SWI-012` is attributed as a model** (":325-326 That last result is a model
  rather than a measurement, and is recorded here as one"), and **`SWI-020` and
  `SWI-021` are kept apart** as `SWI-021`'s note requires.
- **:656-658 and :423-424 scope their absences to this book's corpus**, which is the
  form the project allows, and `CEL-021`'s note backs the first of them.
- **:703-706** is the model handling of a conflict: it states why the prostate
  series and the IIIb-to-IIIc account are not strictly contradictory, in the terms
  `CEL-023`'s note sets out.

---

## Coverage

"Factual sentences" = sentences carrying a citation, a figure, a percentage, or a
quantifier of scope (*every*, *most*, *only*, *no*), counted mechanically per `##`
section. Every one was checked against every record under the bibkeys cited in its
paragraph, plus those records' notes.

| `##` section | lines | `[@` cites | distinct sources | factual sentences checked | findings |
|---|---|---|---|---|---|
| First draft (callout) | 4–28 | 0 | 0 | 4 | 0 (2 verified) |
| Dscam1: diversity by combination | 29–248 | 36 | 20 | 54 | 8 |
| Sex determination in *Drosophila* | 249–367 | 20 | 13 | 25 | 2 |
| Sex determination in humans: WT1 | 368–448 | 10 | 7 | 19 | 2 |
| CD45: a switch on T cell activation | 449–572 | 18 | 14 | 32 | 4 |
| Bcl-x: two products that oppose each other | 573–614 | 7 | 6 | 9 | 3 |
| Titin: splicing sets cardiac stiffness | 615–629 | 2 | 1 | 3 | 1 |
| Why a spliced-out segment changes stiffness (callout) | 630–639 | 0 | 0 | 0 | 1 |
| FGFR: one exon pair decides the ligand | 640–707 | 9 | 6 | 18 | 3 |
| PKM: the switch tumours do not make | 708–748 | 5 | 5 | 10 | 1 (the severity-1 cluster) |
| Two more cases at a ligand-binding surface | 749–799 | 5 | 5 | 12 | 2 |
| *fruitless*: one splice choice specifies a behaviour | 800–821 | 2 | 2 | 2 | 1 |
| Splicing regulators as developmental switches | 822–840 | 3 | 3 | 3 | 1 |
| How much of this is functional | 841–897 | 7 | 7 | 16 | 4 |
| The 95 per cent figure and its denominators (callout) | 899–916 | 2 | 2 | 5 | 2 |
| **total** | **916** | **126** | **87** | **212** | **35 in 30 entries** |

Whole-file passes behind the table: bibkey diff chapter against yml, both
directions; bibkey → chapter-line index; pairwise author-name intersection across
all 87 cited sources (41 overlapping pairs, all read); `abstract_only` and
`preprint` censuses; a grep of the 25 uncited bibkeys across every chapter and
every research file; and a grep of the whole record file for
`laborator|same group|byline|name string|independen` (46 hits, read in full).

---

## Judgement

The chapter is honest about its biology and, where it talks about its evidence,
honest in two registers at once — which is the problem. Not one digit in it is
wrong, denominators travel with their numbers, the hardest conflicts are stated
rather than smoothed, four separate places disclose that an earlier draft of this
chapter was wrong, and one subsection exists for no purpose except to say that the
most interesting result in it rests on a single laboratory. That subsection is the
best evidence-handling in the book I have seen, and it is also the measure the rest
of the chapter fails: the same discipline is applied nowhere else, so two mouse
nulls sharing five authors become "the same null result holds" in a second model, a
1996-against-1999 dispute whose two bylines share an author becomes the literature
answering one question twice, a cultured-cells-against-the-animal contrast is one
group's own series, and two reviews supply primary mechanism and phenotype in the
book's reporting voice at five sites while a third review is correctly labelled.
Where the chapter overstates, it overstates the standing of its evidence and never
the biology — and the sharpest instances land in a heading ("Four experiments, four
different signs", where the records hold three experiments, two directions and one
byline overlap) and in the paragraph that generalises the PKM lesson to the rest of
the book.

Against that, the chapter **understates what this book now holds**, and that is the
larger defect. Seventy records — two complete research passes, the animal tree and
the first six worked cases outside the fly, the mouse and human — were added a
fortnight after the prose was last written and have never been read by a writer.
One of them answers the question the chapter closes on, in the negative, at one
locus (`ANM-094`). One contradicts a conservation claim the chapter makes in its
own voice (`ANM-090` against :350). Five are the measured, five-species version of
a conservation argument the chapter currently runs on a 2005 EST comparison. The
chapter's title, "Animals and humans", is accurate for what it cites, and the book
part it sits in is called "Across the tree of life". Writing that block in is worth
more than every finding in Part 2 combined, and the independence disclosures the
block's own notes carry — the shared senior author between the animal tree and the
re-wiring thesis, the mite as this chapter's own Dscam laboratory in another phylum,
the thermosensitive intron as one laboratory throughout — are the discipline
`#sec-one-lab` already knows how to apply.
