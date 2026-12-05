# Chapter 2's animal tree: what was recorded, and what the brief got wrong

Written by the tree-of-life gap pass, 2026-12-05, `paperclip 0.9.8`. Deliverable
is `research/reviews/ch02/gaps/TREE.yml`: 39 claim records, `ANM-036` to
`ANM-074`, and 8 leads. Nothing outside
`research/reviews/ch02/gaps/` was created or edited. `merge_blocks.py` rebuilds
`references.bib` as a side effect; it was run against a scratch copy of the base
and `git status` confirms the repository's own `references.bib` is byte-identical
to its committed state.

## Why the ids start at ANM-036

Chapter 2 has four prefixes, not one: `ANM` 33 records to `ANM-035`, `DSC` 28 to
`DSC-028`, `CEL` 28 to `CEL-028`, `SWI` 36 to `SWI-037`, 125 in all. `ANM` is the
chapter-general prefix and the new records continue it above its highest in use.
`SWI-037` is the highest number in the file but belongs to the human
sex-determination block, so continuing from it would have put animal-tree records
inside that series.

Loading the YAML, as the brief instructed, finds **three** absent ids, not two:
`ANM-010` and `ANM-011`, which lead 4 records as re-anchored and lead 12 as
retirable in favour of `DSC-001` to `DSC-004`, while lead 3 still names both
among the records it affects, and **`SWI-001`, which no lead mentions and which the chapter 2 coverage
report does not count**. None of the three is refilled here. Lead 7 of this block
records all of it. Those lead ordinals come from the YAML's own index: a dump of
three lines per lead makes grep line numbers off by a factor of three, and an
earlier draft of this report mis-numbered two of them that way.

## The records, by what each is for

**Prevalence and event mode by animal lineage** — `PMC6142364`, read whole
(L1–L50, L78–L94 plus greps), the keystone.

| id | for |
|---|---|
| ANM-036 | exon-skipping frequency clade by clade: bilaterians, vertebrates again, and the split among non-bilaterians |
| ANM-037 | intron retention is the commoner event in all but one of the 65 species, against the skipping-dominated picture |
| ANM-038 | frame preservation in skipped exons, 20 of 23 animal species |
| ANM-039 | the sponge case: the signal appears only in the most frequently skipped exons |
| ANM-040 | the authors' reading of frame preservation as an animal-specific trait |
| ANM-041 | the bound on that reading: one ciliate has it too |
| ANM-042 | the proposed order of events, stated by the authors as conceivable |
| ANM-043 | their closing two-axis argument, the evolutionary counterpart of chapter 2's own ending |
| ANM-044 | the architectural correlate: short exons between long introns, strongest in bilaterians |
| ANM-045 | the taxon-sampling problem, stated in the survey's own introduction |
| ANM-071 | why the architecture argument is not symmetrical: it fails for intron retention |
| ANM-072 | retained introns sit in weakly expressed transcripts, 28 of 37 species |

**The base of the animal tree** — `PMC4432959`, one demosponge.

| id | for |
|---|---|
| ANM-046 | under 32 per cent of detected transcripts alternatively spliced, retention dominant |
| ANM-047 | exon skipping at 1.8 per cent of events |
| ANM-048 | the authors' own placement: more like yeast than like other animals |

**Routes to isoform identity that are not splice-site choice: coleoid recoding.**

| id | for |
|---|---|
| ANM-049 | prevalence: 57,108 recoding sites in one squid's nervous system |
| ANM-050 | conserved sites across coleoids, and the genomic cost the authors call a trade-off |
| ANM-051 | the nonadaptive account |
| ANM-052 | the adaptive estimate, 11 to 41 per cent of strongly edited sites |
| ANM-053 | **how the two engage**: same method, same reproduced result, opposite conclusion |
| ANM-054 | an early-diverging insect does it too, with almost no cross-order conservation |
| ANM-055 | the authors' inference of independent gains inside the insects |
| ANM-073 | the within-mollusc control: four coleoids against two outgroups |
| ANM-074 | the trade-off conclusion itself called an ascertainment artefact |

**Spliced-leader trans-splicing in nematodes.**

| id | for |
|---|---|
| ANM-056 | the phylogenetic map: operons older than the SL2-like leaders |
| ANM-057 | which leaders resolve operons in which clade, as a parsimony proposal |
| ANM-058 | the contradiction: SL2-type leaders outside the Rhabditina |
| ANM-059 | what that paper leaves open, including convergence |
| ANM-060 | 4 per cent of genes operonic against 15, inside one phylum |

**Ancient regulator, re-wired targets** — `PMC8797185`.

| id | for |
|---|---|
| ANM-061 | 157 fly genes, 19 with a regulated mouse orthologue, 4 at matching positions |
| ANM-062 | how much fly neural splicing the domain controls |
| ANM-063 | the interpretation: same cell type, different targets, different phyla |

**The taxon-sampling caveat, method side** — `bio_06005ced71a3`, `preprint: true`.

| id | for |
|---|---|
| ANM-064 | 17 animal species, seven phyla: the whole long-read breadth available |
| ANM-065 | recovery depends on which reconstruction method was used |

**The two surveys this project concluded were absent** — both held, abstract-only.

| id | for |
|---|---|
| ANM-066 | organ splicing profiles group by species, not organ, within six million years |
| ANM-067 | complexity differs between vertebrate lineages, highest in primates |
| ANM-068 | most species-specific patterns are cis-directed |
| ANM-069 | nine tissues, four mammals and a bird: expression conserved, splicing often lineage-specific |
| ANM-070 | the five regulator families inferred as ancestral in mammals |

## What the brief and the coverage report got wrong at the document

The brief said the documents win where they disagree with it. Five places they
do, and in two of them an earlier draft of this report was wrong as well.

1. **Frame-preserving enrichment: the brief's "present in sponges and
   *Trichoplax*" is unsupported by the text, and the reviewer did not say it.**
   `PMC6142364` L37 lists the taxa with a significant whole-transcriptome frame
   bias as all vertebrates, most bilaterians, the ctenophore and two cnidarians;
   the sponges appear only in the highly-alternative subset, which is `ANM-039`.
   **The placozoan appears in neither list — that is silence, not a negative
   result** — and the one place L39 names it is as an exception, together with
   the poriferans, to the *high-constraint* version of the test, which is a
   different measurement. Separately, at L32 its skipping frequency is lower
   than the unicellular outgroup's. **The reviewer's own outline does not contain
   the error**: `OUTLINE.md:140` cites *M. leidyi* and *A. queenslandica* for
   this finding, the ctenophore and the sponge, with no placozoan. So the
   substitution of *Trichoplax* for the ctenophore entered somewhere between
   that outline and `REPORT.md` line 90 — which is exactly what the brief meant
   by treating a transcribed report's identifiers as pointers.
2. **"Absent in plants and other eukaryotes" has a named exception.** L39: one
   ciliate, *Tetrahymena thermophila*, shows the animal-like bias at
   p = 2.18e-5. `ANM-041` exists so the chapter writes `ANM-040` against its
   exception rather than around it.
3. **"No overlap of regulated exons between flies and mice" is the abstract's
   wording and its own results contradict it.** `PMC8797185` L17 says no
   overlap; L23, L64 and L72 give four exons in equivalent positions, out of 19
   orthologue pairs out of 157 fly genes. `ANM-061` carries the counts and says
   in its note which wording not to carry forward.
4. **"Vertebrates higher again" is real but is not in the abstract.** It is at
   L32, p = 1.0e-03, and the advisor was right to ask for it to be found or
   dropped. It was found.
5. **The architecture mechanism is not symmetrical, and no brief mentioned it.**
   `PMC6142364` L68 states that the intron-definition mirror of its
   exon-definition result does **not** hold: retained introns were the shorter
   ones in chordates and several algae but not in the other animals generally,
   nor in unicellular holozoans, fungi or the other intron-retaining protists,
   and the authors conclude that whether retention dominates a genome follows no
   straightforward relation to intron length and density. `ANM-071` records it,
   and `ANM-044`'s note now forbids stating the mechanism symmetrically.
   `research/reviews/BOUNDARY-ch02-ch03.md` hands chapter 2 this mechanism in a
   paragraph that states it symmetrically, so **the boundary ruling itself needs
   this qualification**.

Two smaller ones. The report's "under 32 per cent of transcripts" for the sponge
is right about the unit — L84 says transcripts — while that paper's *own abstract*
states the result over genes at L8, a different denominator, which `ANM-046`
notes. And the report's "intron retention exceeds exon skipping in all but one of
65 species" is right, but **the 65 are eukaryotes, not animals**; only 23 animal
species carried enough events for the frame analysis.

One defect in the source itself, not in the brief: `PMC4432959`'s abstract calls
exon skipping "the least common mode of alternative splicing" while its own
Table 3 puts intronic-start and intronic-end events lower, at 0.5 per cent of
events each against skipping's 1.8. `ANM-047` records the figures and says the
chapter must not repeat the phrase. That is a promotable kind-1 note if a later
pass wants it as its own claim.

## What the corpus cannot support

- **The ~70 per cent figure for trans-spliced *C. elegans* messages.** The
  coverage report states it; no source here carries it. `PMC1657053` L10 says
  only "the majority", citing earlier work. Lead 1.
- **Spliced-leader trans-splicing across animal phyla.** The one sentence that
  would stop a reader taking it for a nematode curiosity is `PMC1657053` L9, and
  every clause of it is cited by those authors to earlier reports, so it is their
  introduction and not their result. No claim was written from it. Lead 2. The
  cross-eukaryote generalisation is chapter 3's by the boundary ruling, and
  **chapter 3's research file carries no record for it as of 2026-12-05** — its
  reviewer located `PMC9639853` as the one-record fix, the record does not exist,
  and the sibling `research/reviews/ch03/gaps/` block did not add one, so the
  cross-reference `ANM-059` makes is currently a pointer to nothing.
- **A quantitative coleoid-against-nautilus control.** The qualitative control
  turned out to be anchorable and is now `ANM-073`: four coleoids with
  widespread protein-changing editing against two mollusc outgroups with far
  fewer edited sites. What is still missing is any figure for editing in a
  nautilus or an *Aplysia* in its own right. `PMC8382921` L57 names *Nautilus
  pompilius* and *Aplysia californica* among the species whose data it reused.
  Lead 3, rewritten.
- **Full text for either 2012 survey or for `51140398`.** Their `meta.json`
  files carry PMC identifiers (`PMC3568499` for `83896466`, `PMC5499236` for
  `51140398`), and **a PMC identifier on an abstract-only record does not reach
  the full text**: `cat papers/PMC3568499/content.lines`, `lookup pmc
  PMC3568499` and a `sql` query on `pmc_id` all came back empty, as did a `cat`
  on `PMC5499236`. Scoped as "not addressable by those three routes", not as
  absence — and **the chapter 3 gaps pass independently diagnosed the same quirk
  on a different document**, `PMC2933047`, in a lead written while this one was
  running.
- **The species in which retention did not exceed skipping.** Named nowhere in
  `PMC6142364`'s text; it is in Fig. 2b only, and SCHEMA forbids a figure as sole
  anchor. Lead 8.
- **Named species and tissues for either 2012 survey.** Both are abstract-only,
  so the four mammals, the bird, the nine tissues and the vertebrate species list
  cannot be stated. `authors` and `journal` are `RESOLVE_FROM_DOI` on three
  records' sources (`83896468`, `83896466`, `51140398`) with title-derived
  bibkeys; `resolve_metadata.py` must run before any of them becomes a numbered
  reference.
- **Most of the animal tree.** Zebrafish, amphioxus, lamprey, tunicates,
  echinoderms, non-cephalopod molluscs, annelids, rotifers, tardigrades and most
  of Lophotrochozoa were not searched by this pass. Lead 5. `PMC7085901`, the
  painted-turtle case this project found and discarded for not being human, is
  still unread. Lead 6.
- **`PMC12534046`**, the 1,494-species paper, was deliberately not opened, so
  this pass can neither confirm nor deny the coverage pass's grounds for
  disqualifying it. Lead 4 says what a later pass must check at the document.

## Independence, which is where this chapter's reviewers find defects

Four overlaps the chapter must state rather than discover. In each case the name
strings and the affiliation blocks were read from the documents; **the step from
a shared name string plus a shared affiliation block to "the same people" is
this project's inference**, because no document in this set maps an individual
author to an individual affiliation line, and the records say so as SCHEMA note
kind 3.

- **The animal tree and the re-wiring thesis share a senior author and an
  institution.** The last name string of `PMC6142364`'s byline and of
  `PMC8797185`'s is the same, Manuel Irimia. Both affiliation blocks list the
  Centre for Genomic Regulation at the Barcelona Institute of Science and
  Technology, spelled in Catalan at `PMC6142364` L7 and in English at
  `PMC8797185` L4, and both list a Universitat de Barcelona genetics,
  microbiology and statistics department. So `ANM-036` to `ANM-045` with
  `ANM-071` and `ANM-072`, and `ANM-061` to `ANM-063`, are not two independent
  lines of evidence about animal splicing evolution. **A second dependence sits
  inside the first**: the ancestral intron densities `ANM-043` rests on are
  credited in that paper's own Table 1 to an earlier paper by its first author,
  so the holozoan nodes of the reconstruction are not independent of the group
  either.
- **The adaptive side of the cephalopod dispute reuses the prevalence survey's
  data.** This is stronger than a byline overlap: `PMC8382921` L57 names the
  accession for the squid data it reused from `PMC4384741`. The two bylines also
  share the full name strings Joshua J C Rosenthal and Eli Eisenberg, and both
  list the Raymond and Beverly Sackler School of Physics and Astronomy at Tel
  Aviv University (`PMC4384741` L9, `PMC8382921` L4). `ANM-049` carries it.
- **Both sides of that dispute lean on one published dataset, and the sets are
  not identical.** `PMC6881472` reanalyses six previously published mollusc
  transcriptomes and site lists, taken from the study behind `ANM-050` (L44,
  L45). `PMC8382921` covers eight species, six reused and two, *Sepioloidea
  lineolata* and *Euprymna scolopes*, newly sequenced (L57, L58). So the dispute
  is a genuine disagreement over partly shared data, which is what `ANM-053`
  records, and not two independent tests.
- **The nematode contradiction is between genuinely different groups.**
  `PMC1657053` (Guiliano, Blaxter) and `PMC7668243` (Wenzel, Johnston, Müller,
  Pettitt, Connolly) share no name string at all.
- **Both sponge results are one species.** *Amphimedon queenslandica* is
  `ANM-039`'s sponge and `ANM-046` to `ANM-048`'s subject, from different groups.
  Two measurements on one species, not a sample of sponges.

## Self-checks, and what they found

- `verify_claims.py`: 39 of 39, every quote byte-exact, 0 problems. Every quote
  was sliced programmatically out of a dumped line file, never retyped, which is
  also why no quote changed through two rounds of rewriting.
- `check_claim_echo.py`: 0 claims reusing a stored quote at 8 words.
- `check_claim_digits.py`: **4 flags on the first run**, all genuine —
  `ANM-036`, `ANM-037` and `ANM-044` carried the 65-species denominator on lines
  that do not state it, and `ANM-047` carried an intron-retention figure that
  sits on a different line. Fixed by citing `L27`/`L43` alongside, and by cutting
  the comparison out of `ANM-047`'s claim. 0 flags after.
- `merge_blocks.py --dry-run`, then a real merge onto a scratch copy of
  `research/02-animals.yml` and all gates re-run on the merged 164-record file:
  39 added, 0 replaced, 164 claims verified, 0 problems. **The merged file's digit
  check reports six records carrying a figure that is not on its cited lines, and
  all six are pre-existing: `DSC-023`, `CEL-005`, `CEL-028`, `SWI-018`,
  `SWI-028` and `SWI-036`. None is in this block.** Disclosure: the first run of
  that check was piped through `tail -2`, which lost the six detail lines — the
  exact truncation the brief forbids — and it was re-run in full to a file.
  `SWI-028`'s flag reads `not on the cited lines: 4,, 45`, whose doubled comma
  suggests the gate itself is mis-parsing something there, and a later pass
  should look.
- **Programmatic diff of every document-and-line label in the output against
  both the 13 dumps and a per-document list of the lines actually printed in this
  session**, extended on the second round to cover the leads, which the first
  round had skipped: 0 of 39 records and 0 of 8 leads cite or name a line that was
  never printed, and `lines:` agrees with `anchor:` throughout. The first round of
  this check was weaker — it compared only against the dumps, so a line present in
  a dump but never read would have passed.
- **Six-word shingle of every field written, against the 13 source line-dumps
  and against `REPORT.md`, `OUTLINE.md` and `BOUNDARY-ch02-ch03.md`.** First run:
  43 overlaps with source text and 37 with the reviewer's prose. The worst was
  **lead 4, which was reviewer paraphrase almost throughout** — it reproduced the
  coverage pass's reasoning about the 1,494-species paper nearly verbatim, and
  was rewritten from scratch. Also reworked: source phrasing in `ANM-038`,
  `ANM-046`, `ANM-047`, `ANM-048`, `ANM-057`, `ANM-058`, `ANM-059`, `ANM-062`,
  `ANM-066`, `ANM-069`; the report's phrasing of the chapter's closing
  distinction in `ANM-043`; the boundary document's phrasing in `ANM-044`. A
  second shingle run after the advisor round caught eight more, including one
  where a new claim (`ANM-073`) had drifted into echoing its own stored quote at
  six words, below what `check_claim_echo.py` looks for.
  Residue after three shingle rounds, 27 against source text and 17 against the
  reviewer's, all deliberate and declared: species and gene-family name lists
  (`ANM-056`, `ANM-070`, `ANM-036`, lead 4, lead 5), one bibliographic citation,
  and two marked quotations — `ANM-061` quotes the abstract phrasing it is
  warning against, and lead 6 quotes lead 33 of `research/02-animals.yml` so the
  lead can be found by searching for it. Four institution-name strings are quoted
  in `ANM-049` and `ANM-063` because the independence findings rest on them.
- **Word-diff of every rewritten field against its previous text, twice**: 16
  fields after the first shingle check, then 39 fields plus 3 leads across the
  advisor round, with `source`, `evidence` and `confidence` asserted unchanged and
  every quote asserted identical. No meaning moved and no figure was lost; it caught one real
  drift: a rewrite of `ANM-059` had narrowed "prior to, or during early nematode
  evolution" to "at or before the base of the phylum", dropping the
  early-within-the-phylum option. Corrected. Source, evidence and confidence
  blocks were asserted unchanged across the rewrite.
- **Diff of every document-and-line label in the output against the reads
  actually made.** This caught two labels that were wrong in notes I had already
  written: `ANM-039` attributed the absence of a whole-transcriptome sponge bias
  to Fig. 3b when the statement is in the body at L37, and `ANM-061` had the
  *gene* rather than the *exon* identifiable across other insect genomes. Both
  corrected. Every cited and every note-mentioned line label — L8, L22, L23,
  L24, L25, L27, L28, L29, L32, L37, L38, L39, L43, L44–L46, L47, L48, L49, L51,
  L71, L72, L79–L81, L83, L84, L89, L92–L95, L97, L103, L104 — resolves to text
  printed in this session.
- **Author strings regenerated mechanically from the `meta.json` dumps and
  diffed against what was typed.** Four of ten differed, all because diacritics
  had been stripped by hand: Grau-Bové, Müller, Torres-Méndez with
  Martín-Anduaga, and Vázquez-Valls with Fernández. All four
  corrected in the records.
- Every corpus read was dumped whole to its own file in a scratch subdirectory
  first, and the 13 dumps were the shingle corpus at the end. **Truncation
  disclosure, because an earlier draft of this section claimed none and that was
  false.** No `head`, `cut` or truncating `sed` ran over a corpus read, but
  `awk '{print substr($0,1,N)}'` at 300 to 2,000 characters was used to display
  grep output from four documents, which is the same defect under another name;
  and most gate runs were piped through `tail`. Both were corrected rather than
  only disclosed. Every line a stated fact rests on was then re-read whole from
  its dump — `PMC1657053` L9, L10 and L50, `PMC7668243` L38 and L51,
  `PMC8797185` L46, `PMC8382921` L57, L58 and L64, `PMC6881472` L17 and L39 —
  and the four gates were re-run with their output redirected to files and read
  in full. **Two findings came out of those re-reads that the truncated views had
  hidden**: `PMC6881472` L39 calls the trade-off conclusion of `ANM-050`'s paper
  erroneous and attributes it to an ascertainment bias, which is now `ANM-074`
  and a second dispute the chapter has to carry; and `PMC7668243` L38 shows that
  the "likely incomplete" and the "fragmented assembly" statements I had joined
  causally are two adjacent statements, which `ANM-060`'s note now separates.
- **`PMC6142364`, the keystone, really was read whole only after the advisor
  asked.** L51 to L77 had never been printed, and reading them produced two new
  records: `ANM-071`, where the authors refuse the symmetrical
  intron-definition reading of their own architecture result, and `ANM-072`,
  which turns the detection explanation in `ANM-037` from a stated possibility
  into a measured association in 28 of 37 species. An earlier draft of this
  report called the paper "read whole" before that was true.

- **Cross-check against the sibling block.** `research/reviews/ch03/gaps/`
  appeared while this pass was running. Read-only, it holds one lead saying
  `PMC6142364` "was not opened by this pass" and citing the boundary ruling for
  the split, and no record or bibkey of mine appears in it. **No bibkey
  collision**, and the two blocks agree on who owns the paper.

## What was searched

Five `paperclip search` calls, all on `-s papers`: cephalopod RNA recoding;
nematode spliced-leader trans-splicing and operons; the neural microexon
programme and the eMIC domain; Iso-Seq assembly strategy without a reference
genome in non-model animals; and sponge-adjacent assembly work. Three
`grep --source abstracts` calls on exact title phrases, which is what found the
two 2012 surveys and `51140398` after the project had concluded the first two
were absent. One `sql` query (on `pmc_id`, which returned nothing — see above)
and one `lookup pmc`. Thirteen documents dumped and read, listed with their
line ranges in the label diff above.

## Is this enough to give the chapter an animal tree?

**Not on its own, and it is not close on the dimension the author cares about —
but it changes what kind of gap is left.**

What the chapter now has that it did not: a quantitative statement about where in
the animal tree the skipping-rich transcriptome arose, with the vertebrate
increment separated from the bilaterian one; a sponge and a ctenophore and a
placozoan and cnidarians as data rather than as absences; a qualitative animal
signature with its own counter-example; a mechanism for the distribution; two routes to isoform identity that are not splice-site choice, one of them
carrying two live disputes with both sides recorded and the structure of their
engagement recorded too, including one paper calling another's published
conclusion an artefact of how editing sites are detected; a nematode result that contradicts an earlier nematode result from
a different group; the two 2012 vertebrate surveys the project had written off;
the sampling caveat stated by practitioners from both the biology and the method
side; and the keystone survey's own refusal to let its architecture argument run
symmetrically for the two event types, which is the most useful single thing here
for a chapter that has to explain why the distribution takes the shape it does. Of the twenty-two words the coverage pass found in no chapter of
the book, nine now appear in the claim or topic text of these records: bilaterian,
non-bilaterian, sponge, cnidarian, ctenophore, *Trichoplax*, placozoan,
cephalopod and squid. Thirteen still do not, among them zebrafish, amphioxus,
lamprey, mollusc, annelid, echinoderm, octopus and *Nematostella* — and the
phrase "RNA editing" itself appears in no claim here, because the records say
adenosine-to-inosine editing and protein-changing editing instead, so a writer
should not take its absence from this block as the subject being absent.

Three reasons it is still not a tree:

1. **It is a tree of four clades and two anecdotes, drawn mostly from one survey.**
   Twelve of 39 records come from `PMC6142364`, and the chapter's re-wiring
   thesis shares that paper's senior author and institution. A chapter that builds its
   animal tree on these records is building it on one laboratory's comparative
   framework, which is exactly the dependence this chapter is scrupulous about
   everywhere else. It should say so, in the voice it already uses for "the
   resolution rests on one laboratory".
2. **The lineages the coverage pass never searched are still unsearched.**
   Zebrafish is still absent from the book. There is no echinoderm, no annelid,
   no tunicate, no lamprey, no non-cephalopod mollusc. `ANM-064` quantifies why:
   seventeen species across seven phyla is the entire long-read breadth one
   benchmark could assemble, and most of those species have no reference genome.
   The honest version of the chapter's tree says that the tree is thin because
   the data are thin, and `ANM-045` and `ANM-064` let it say that with citations
   instead of apologetically.
3. **Almost nothing here passes the inclusion test's three-part form.** These are
   prevalence counts, comparative surveys and interpretations, recorded under
   descriptive tiers because that is what the sources did. The chapter's best
   writing is its worked isoform cases, and this block adds **no new case** — no
   named gene outside a model organism with an isoform-specific intervention and
   a measured outcome. `PMC7085901`, the turtle, is the nearest candidate the
   corpus is known to hold and it is still unread. If the author wants the tree
   to carry the same evidential weight as the *Dscam1* and protocadherin
   sections, the next pass is a case pass in non-model animals, not another
   survey pass.

My honest view: this is enough for chapter 2 to stop being a mechanism anthology
with a tree-shaped title, and enough that renaming the chapter would now be the
wrong fix rather than merely an invisible one. It is not enough for the chapter
to claim it surveys animals.
