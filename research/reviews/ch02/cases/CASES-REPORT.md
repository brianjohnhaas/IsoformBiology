# Chapter 2's case pass: what cleared the bar, what did not, and where the brief was wrong

Written by the ch02 case pass, 2026-12-05, `paperclip 0.9.8`. Deliverable is
`research/reviews/ch02/cases/CASES.yml`: 31 claim records, `ANM-075` to
`ANM-105`, and 10 leads. Nothing outside `research/reviews/ch02/cases/` was
created or edited.

## Why the ids start at ANM-075

Loaded from the YAML, not grepped. `research/02-animals.yml` now holds **164
claims**, not the 125 the previous report describes: the tree block's
`TREE.yml.merged` marker is present and `ANM-036` to `ANM-074` are in the base
file. Four prefixes: `ANM` 72 records to `ANM-074`, `DSC` 28, `CEL` 28, `SWI` 36
to `SWI-037`. The three absent numbers are unchanged and unfilled — `ANM-010`,
`ANM-011` and `SWI-001`. New ids continue `ANM` above its highest in use.

## The fifteen documents read, and the fourteen that only exist as snippets

Read by dumping each needed line whole to its own file first: `PMC7085901` (all
195 lines), `PMC4941388`, `PMC7736071`, `PMC11923317`, `bio_63ab51657247`,
`PMC8346542`, `PMC8423737`, `PMC9258826`, `PMC6141775`, `PMC7291018`,
`PMC3658164`, `PMC5259850`, `PMC3496713`, `PMC5333360` (one line), `83941447`
(its one abstract line).

Seen only as `search` output and therefore **not** treated as read, with no line
label recorded from them anywhere in the block: `PMC3335661`, `bio_6ec8a18b6ef5`,
`bio_bd8015766c03`, `PMC5775551`, `PMC4835542`, `PMC10154414`, `PMC6138418`,
`PMC5789894`, `PMC4113184`, `PMC4816456`, `PMC6300070`, `PMC7253200`,
`PMC6457530`, `PMC8538284`.

## The cases, with which of the three parts each has

The inclusion test wants a named gene, an isoform-specific intervention **or** an
isoform-resolving measurement, and an outcome measured as a consequence.

| case | records | gene | isoform-restricted? | outcome | all three? |
|---|---|---|---|---|---|
| Painted turtle *Dmrt1* | ANM-075–080 | yes | measurement only: junction-specific probes; **nothing perturbed** | isoform abundance against incubation temperature; no phenotype | **no, two of three** |
| Broad-horned beetle *dsx* | ANM-081–083 | yes | yes: dsRNA to exon 4, exon 5, exon 8, with a shared-region control | mandibles, genae, head horns, per sex | **yes** |
| Colorado potato beetle *ethr* | ANM-084–085 | yes | yes: isoform-specific dsRNA, non-target isoform unmoved | arrest at prepupa, fluid accumulation, blackened wings | **yes** |
| Dung beetle *tra* → *dsx* | ANM-086–088 | yes | no: the regulator is knocked down, the isoform ratio is the readout | female *dsx* isoforms lost; sexual traits scored | **yes, at regulator grade** |
| Termite *dsx* | ANM-089–091 | yes | measurement only: isoform-specific primers | sex- and caste-resolved expression; no phenotype | **no, two of three** |
| Spider mite *sDscam* | ANM-092–094 | yes | yes: defined isoform pairs and triplets expressed | cell adhesion and recognition specificity, in Sf9 cells | **yes, biochemical only** |
| Zebrafish *spastin* | ANM-095–096 | yes | yes: one start codon each, plus reciprocal cross-rescue | motor neurons, swimming, startle | **yes** |
| Zebrafish *neflb* | ANM-097–098 | yes | yes: one splice junction, shifting the ratio | 89% less swimming, 88% unable to swim, no cell death | **yes** |
| Zebrafish *tardbpl* | ANM-099–101 | yes | **no: the oligo hits both products of the locus** | curly tail, death by 10 dpf, escape response | **yes, specificity from the background** |
| *Drosophila* `dmpi8` | ANM-102–104 | yes | yes: single-base substitutions in a reporter | splicing efficiency; mid-day siesta; altitude | **yes, but it is a fly** |
| Horned beetle *dsx* primary | ANM-105 | yes | **no** | horn allometry by morph, sex and species | **no** |

Six cases clear all three parts outside the fly, the mouse and human: two
beetles, one mite, three zebrafish. One clears them at regulator grade. Two
clear two of three.

## Where this brief was wrong at the document

The brief said the documents win. Four places they do.

1. **The turtle is thermosensitive *expression*, not thermosensitive splicing**,
   and the paper's own title says so. Both transcripts move the same way with
   temperature (`PMC7085901` L57, L60). The only result in which the *mix* moves
   is one stage of five, in mixed adrenal–kidney–gonad tissue, with neither
   transcript individually significant (L75). `ANM-076` and `ANM-078` separate
   these; the brief, and leads 33 and 48 of `research/02-animals.yml`, do not.
2. **No turtle embryo was sexed.** Incubation temperature is the measured
   variable throughout, so every record says "male-producing temperature" and
   none says "in males". That is a `note kind 2` rule the claim sentences were
   written to obey rather than to state.
3. **The altitude allele does not track altitude.** The brief described "a
   natural allele tracking altitude". `PMC5259850` L46 reports **no clear
   altitudinal variation in the frequency of any** of the polymorphisms surveyed,
   and L47 says the same of the decisive site specifically. What tracks altitude
   is splicing efficiency *within* one allele class (L54). The negative is more
   useful than the positive would have been, and it is `ANM-103`. The chapter now
   has a natural-population allele frequency — about 40 per cent — and an
   explicit statement that it is not clinal.
4. **The horned-beetle isoform story is not in its primary.** The brief and three
   citing documents in this corpus describe male- and female-specific *dsx*
   variants knocked down separately in *Onthophagus*. The primary is held, as
   abstract-only record `83941447`, and its abstract reports knocking down **the
   gene**, with opposite effects in the two sexes. It does not mention the two
   variants. `ANM-105` records what the primary says; lead 1 records that the
   isoform-restricted version cannot be cited from this corpus.

A fifth, smaller: the brief's "a mite reportedly expanding one adhesion
molecule's diversity by trans-splicing, which would meet the chapter's existing
material on that gene from a different direction". It is not a different
direction — see below.

## Independence, which is where this chapter's reviewers find defects

Three overlaps the chapter must state rather than discover. In each case the
name strings and affiliation blocks were read from the documents; the step from a
repeated name string to one person is this project's inference, because no
document in this set maps an author to an affiliation line.

- **The mite result is the chapter's own Dscam laboratory.** `PMC9258826` shares
  seven byline name strings with `PMC12431208`, last author included (Yongfeng
  Jin), and lead 14 of `research/02-animals.yml` places `PMC12431208` inside the
  laboratory behind the chapter's *Dscam1* splicing-bias work. So the mite is the
  same group in another phylum, not convergent support. `ANM-092` and `ANM-094`
  both carry it.
- **The beetle isoform case and the termite case share two authors and an
  institution.** `PMC4941388` and `PMC8346542` both carry Hiroki Gotoh and
  Teruyuki Niimi, and both affiliation blocks include the Division of
  Evolutionary Developmental Biology at the National Institute for Basic Biology
  (L5 and L8 respectively). `ANM-081` and `ANM-090` both say so.
- **The whole thermosensitive-intron case is one laboratory.** Isaac Edery is the
  last name string on `PMC5259850`, `PMC3496713`, `PMC6138418`, `PMC5789894` and
  the review `PMC10745283`. `ANM-104` carries it; lead 9 records that the two
  obvious replications are from the same group, so the chapter cannot call this
  case replicated.
- **The three zebrafish cases are genuinely independent of each other.**
  `PMC3658164` (Sheffield), `PMC6141775` (Paris and Cambridge) and `PMC7291018`
  (Paris) share no byline name string. This is the only triplet in the block
  where that is true.

## What the corpus cannot support

- **An isoform-specific perturbation of *Dmrt1* in any reptile.** None found. The
  turtle functional literature named at `PMC7085901` L86 is whole-gene and was
  not read; lead 7.
- **Full text for the horned-beetle primary.** `83941447`'s `meta.json` names
  `PMC3528601`; a `cat` of that document, `lookup pmc` and a query of the
  documents table on the identifier all came back empty. Scoped as not
  addressable by those three routes, not as absence. Lead 1.
- **Cross-vertebrate *Dmrt1* isoform counts.** `PMC7085901` L63–L73 compiles
  them from nine species, every row cited to another group. Not citable to that
  paper. Lead 6.
- **The ancestral insect state.** `bio_bd8015766c03` and its apparent published
  version `PMC9290531` were not opened. Lead 3. Without them the chapter can say
  termites lost sex-specific splicing and that *Sex-lethal* looks derived, but
  not what the ancestral arrangement was.
- **Everything about caste.** Five identifiers are known and none was opened.
  Lead 4.
- **Any non-bilaterian, amphibian, bird, lophotrochozoan, echinoderm, tunicate,
  lamprey or amphioxus case.** Not searched. Lead 10.
- **An independent replication of the altitudinal splicing result.** Not found by
  keyword search. Lead 9.

## Self-checks, and what they found

- `verify_claims.py`: **31 of 31, 0 problems.** Every quote was sliced
  programmatically between two ASCII anchors from a dumped line file and asserted
  ≤25 words before emission; none was retyped. The published dung-beetle paper
  uses U+2010 hyphens in gene names, which a retyped quote would have lost.
- `check_claim_echo.py`: 0 claims reusing a stored quote at 8 words.
- `check_claim_digits.py` on the block: **0 flags**, 18 claims with numbers. Two
  claims were widened to comma lists for this reason during drafting: `ANM-077`
  cites L34 for the number 6 in the sub-genome name, and `ANM-078` cites L80 for
  the p-value whose column position was re-counted against the stage headings at
  L77.
- `merge_blocks.py --dry-run` then a real merge onto a scratch copy, gates re-run
  on the merged 195-record file: 31 added, 0 replaced, 195 verified, 0 problems.
  **The merged digit check reports six records carrying a figure not on its cited
  lines and all six are pre-existing** — `DSC-023`, `CEL-005`, `CEL-028`,
  `SWI-018`, `SWI-028`, `SWI-036`, the same six the tree pass reported, including
  `SWI-028`'s malformed `4,, 45`. None is in this block.
- **`build_bib.author_format_problems` on all 11 new sources: 0.** Author strings
  were built from `meta.json` bylines, diacritics kept (Ten Martín, De Gois).
  `one_work_one_key_problems` over every research file plus this block: 0. The
  dung-beetle preprint and journal document share one bibkey and one DOI, which
  is the legitimate case that check exempts.
- **Repository state.** `references.bib` and `research/02-animals.yml` are
  byte-identical to their state before this pass, checked by md5 before the first
  gate and after the last. Disclosure: `merge_blocks.py` rebuilds
  `references.bib` as a side effect and resolves its own root, so running it from
  a scratch directory still **rewrote the repository's `references.bib`**; the
  content is unchanged (1229 entries, same md5) but its mtime moved.
- **Shared-anchor declarations.** The merge flags six shared anchors in this
  block — `PMC7085901` L60 and L75, `PMC8346542` L40, `PMC9258826` L18,
  `PMC3658164` L26 — and all six are declared on **both** records of each pair,
  with non-overlapping quoted spans and different findings. One of them
  (`ANM-076`/`ANM-077` on L60) was found only because the merge printed it.
- **Label diff: 112 document-and-line references in cited `lines`, in anchors, in
  notes and in leads, all resolved to lines printed in this session; 0
  unresolved.** Anchors were asserted to agree with `lines` and with `doc_id`
  programmatically. This check caught the real defect of the pass: three leads
  originally cited `PMC3335661` L59–L60, `PMC5333360` L13, `PMC11923317` L51 and
  `bio_6ec8a18b6ef5` L25–L26 from **search snippets**. `PMC5333360` L13 was then
  opened and read, and it is load-bearing (lead 2); the others were rewritten to
  name no line.
- **Six-word shingle of every field written**, against the 43 dumped source line
  files, against `TREE-REPORT.md`, `REPORT.md`, `OUTLINE.md` and
  `BOUNDARY-ch02-ch03.md`, and against the 50 existing leads of
  `research/02-animals.yml`. First run: **20 overlaps with source text, 30 with
  this project's review prose, 11 with existing leads.** The worst were
  `ANM-081`'s independence note, which had reproduced the tree report's
  independence formula almost intact, and **lead 4, which was the coverage
  outline's descriptions of five papers nobody in this project has opened** — the
  same defect that pass found in its own lead 4. Both rewritten from scratch.
  Also reworked: source phrasing in `ANM-075`, `ANM-080`, `ANM-081`, `ANM-085`,
  `ANM-090`, `ANM-091` and leads 6 and 7; the boundary document's phrasing in
  `ANM-095`; existing leads' boilerplate in lead 2 and lead 8.
  **Residue after two rounds, 7 overlaps, all deliberate:** six author name
  strings in `ANM-092` (the independence finding rests on them), the file path
  `research/reviews/BOUNDARY-ch02-ch03.md`, the literal field names `authors and
  journal are RESOLVE_FROM_DOI`, the block name "the chapter 3 gaps pass", and
  "a vertebrate that is not a mammal", which is lead 48's phrase and the plainest
  way to say it.
- **Word-diff of all 9 rewritten record fields and all 8 rewritten lead fields
  against their previous text**, with `source`, `evidence` and `confidence`
  asserted unchanged on every record and every quote asserted identical. No
  meaning moved and no figure was lost. The diff confirmed what the shingle run
  intended: `ANM-081`'s note gained a sentence saying the inference is this
  project's, and lead 4 lost five descriptions it should never have carried.
- **Truncation disclosure.** No `head`, `cut`, `awk substr` or truncating `sed`
  ran over any corpus read; every cited line was dumped whole to its own file
  and read from there, and those 43 files, holding 361 whole lines across 15 documents, were the shingle corpus. Two
  truncations to disclose anyway: `paperclip skill` was piped through
  `head -200`, which is documentation and not a corpus read or a gate; and
  `paperclip ls`/`search` output was read as printed. One gate run exceeded a
  foreground timeout and was moved to the background with its output redirected
  to a file and read whole, not tailed.
- **Re-counted from the dumped lines, not from any report:** the turtle's 633 and
  1104 base pairs; its stage-15 p-value column position; the beetle's five
  variants and four isoforms; the termite's four single-exon transcripts from
  three genomes, which the brief-shaped phrasing would have made "four genomes"
  and which the paper's own abstract calls three termites; the mite's 132 and 60
  per cent; the spastin knockdowns' 87 and 61 per cent; `neflb`'s 89 and 88 per
  cent; and all three dung-beetle supplementary table rows against their column
  header. Two counts changed on re-reading: the termite genome count, and the
  potato-beetle prepupal denominator, which is over survivors because about a
  fifth died before burrowing (`PMC7736071` L57).

## Is the tree now carrying cases that weigh as much as the fly and vertebrate sections?

**Partly, and for the first time the answer is not no.** Three things are now
true that were not.

The chapter has **six worked cases outside the fly, the mouse and human in which
a named gene was perturbed one isoform at a time and something was measured
afterwards.** Two of them are stronger designs than anything in the chapter's
existing sections. `ANM-096` is a reciprocal cross-rescue in which each isoform
fails to rescue the other's knockdown, with the failed direction's expression
raised by a Kozak substitution to rule out the obvious objection. `ANM-082` is an
isoform-restricted knockdown with its own shared-region positive control and two
negative controls in the same experiment. The *Dscam1* and protocadherin sections
do not have a design of that quality; they have more of them, and they have
organismal consequence, which `ANM-094` conspicuously does not.

The chapter has **zebrafish**, which appeared in no chapter of this book, in
three cases from three unrelated groups. And it has an isoform case in a
vertebrate that is not a mammal, which is what the author asked for — though as a
case it is the weakest thing in the block.

Three reasons it is still not level.

1. **The turtle, the one the dispatch was built around, is two parts of three,
   and the honest version of it is thinner than the brief's.** It is a transcript
   discovery plus a temperature correlation. Its own authors say the ratio result
   needs functional testing and that the tissue has to be dissected better first
   (`ANM-079`). No isoform of that gene has been perturbed in any reptile.
2. **The taxonomic spread is beetles, a mite and zebrafish.** That is Coleoptera,
   Acari and one teleost. The animal tree the chapter is trying to draw still has
   no worked case in any non-bilaterian, any lophotrochozoan outside the
   chelicerates, any echinoderm, any amphibian, any bird, or anywhere in the
   deuterostome invertebrates. The prevalence records the tree pass added for
   sponges, ctenophores, placozoans and cnidarians still have no case behind any
   of them, and nothing in this block changes that.
3. **Two of the strongest-looking additions are dependent on evidence the chapter
   already has.** The mite is the chapter's own *Dscam1* laboratory working in
   another phylum, and the beetle and termite cases share two authors and an
   institution. The chapter's habit of disclosing single-laboratory dependence
   now has three more places to apply itself, and after those disclosures the
   count of independent new lines of evidence is smaller than the count of new
   cases.

The most useful single item here for a writer is not a case at all. It is
`ANM-094`: a locus that multiplies its isoform count by trans-splicing and does
not widen what the protein can tell apart. That is the chapter's closing question
— whether the mix changing is what did the work — answered in the negative, at
one locus, in an animal nobody would have asked about. `ANM-103` is the second
most useful, for the same reason in the opposite direction: the splicing variant
everyone would expect to be commoner where it pays is not.
