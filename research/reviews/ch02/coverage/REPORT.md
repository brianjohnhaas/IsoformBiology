# Chapter 2 has no animal tree, and neither does the book

Written by an independent coverage pass on 2026-12-05, which wrote its own
outline (`OUTLINE.md`, unrevised) before opening anything of this project's.
**The harness refused that agent's write of this file, so the orchestrator
transcribed it.** The findings, counts and source identifiers are the agent's;
anything the agent did not say is marked as the orchestrator's.

## The census, which I got right by luck and wrong by method

The orchestrator's topic-string scan found one taxon named five times. That
reproduces exactly, and **it is the wrong place to look**: organisms live in the
claim text. Classified from claims, allowing multi-organism and "not stated",
never inferring species from a gene name:

| organism | records | share |
|---|---:|---:|
| *Drosophila melanogaster* | 47 | 37.6% |
| human | 28 | 22.4% |
| mouse | 27 | 21.6% |
| not stated (cultured cells, in vitro, crystal structure) | 15 | 12.0% |
| honeybee | 2 | 1.6% |
| everything else, one record each | 6 | 4.8% |

**Fly, mouse, human and unlabelled mammalian cells are 117 of 125 records, 93.6
per cent. Animals outside Diptera and Mammalia: three records.** Two honeybee,
one *C. elegans*. Zero mention a sponge, cnidarian, ctenophore, placozoan,
mollusc, annelid, flatworm, echinoderm, tunicate, lamprey, fish or bird.

In the prose, of 7,424 words in section bodies: 49 per cent human, mouse and
mammalian-cell case studies, 33 per cent *Drosophila*, 9 per cent the
function-versus-noise framing. **Non-*Drosophila* insects get 164 words.
*C. elegans* gets one sentence. About 200 words of 7,424, 2.7 per cent, do the
work the chapter's position assigns it.**

Two refinements the agent insisted on. The heading is "Animals **and humans**",
not "Animals", so the chapter never pretends to survey animals, and the
orchestrator's framing came from the filename. And **the record file knows**:
lead 39 says the experimental vertebrate records are all mouse and everything
else is insect or cultured cells. This is not a chapter that mistook its
coverage for breadth. It is one whose research brief was human-and-fly shaped,
which documented the consequence.

## Absent from the whole book, not just this chapter

`grep -ril` over every chapter returns nothing for: bilaterian, non-bilaterian,
sponge, cnidarian, *Nematostella*, ctenophore, *Trichoplax*, placozoan,
cephalopod, octopus, squid, **RNA editing**, amphioxus, tunicate, lamprey,
mollusc, annelid, echinoderm, *Schistosoma*, planarian, caste — and, in a book
about isoform biology, **zebrafish**.

## The territory is unowned, and that is why it is empty

`ALLOCATION.md` homes cassette-exons-against-intron-retention-across-taxa in
chapter 3. But chapter 3's section on that is about plants, and its
cross-eukaryote prevalence section handles the literature **from the non-animal
side and says so**, noting that of one survey's 47 surviving species exactly one
is a plant and none is a fungus or protist, which bounds how far the result
reaches toward its own lineages. It correctly does nothing with the 25 metazoan
survivors.

**Decisive: chapter 3's own independent reviewer wrote an item headed "the
boundary with chapter 2", took the same key paper only for the
unicellular-to-animal boundary, and said chapter 3 should state the division of
labour.** So two independent reviewers reached for one paper from opposite sides
and each assigned the animal interior to the other's chapter. **Nobody owns
sponge against cnidarian against bilaterian against vertebrate.**

## Verdict: build, do not rename

The case studies are good — several are the best methodological writing in the
book, including its willingness to report that three earlier claims were wrong.
The title is accurate. **It is not sufficient, because the chapter sits in the
book part called "Across the tree of life" whose only other member is the
non-animal chapter.** A reader arriving there expects the animal branch of a
tree and gets a mechanism anthology.

**Renaming would convert a visible gap into an invisible one**, because the
material lives nowhere else and chapter 3's reviewer has declined the animal
interior.

## The eleven gaps, ranked by what they cost

1. **Prevalence and mode by animal lineage. Very high.** One paper carries most
   of it, read whole: exon skipping rose mainly in bilaterians; **intron
   retention exceeds exon skipping in all but one of 65 species**, which its
   authors say challenges the view of animal transcriptomes as skipping-dominated
   and attribute to older methods missing lowly-expressed retained introns; and
   **frame-preserving enrichment is an animal-specific trait**, in 20 of 23
   animal species, with one named non-animal exception. That yields a two-step
   model where frame preservation predates the bilaterian frequency rise.

   **CORRECTED 2026-12-05, and the first error is the orchestrator's own.** This
   sentence read "present in sponges and *Trichoplax*, absent in plants and other
   eukaryotes". The reviewer's own outline says "present in sponges and
   *Trichoplax* **when restricted to highly alternative exons**", and its
   hand-back said "among highly alternative exons". **The orchestrator dropped
   that scope qualifier while transcribing**, which is exactly the defect class
   this project exists to catch, committed in the act of recording a report about
   it.

   **And the claim is wrong even with the qualifier.** The research pass that
   went to the document found that the line listing species with a significant
   whole-transcriptome frame bias gives vertebrates, most bilaterians, the
   ctenophore and two cnidarians. **The placozoan is in neither that list nor the
   sponge subset — silence, not a negative** — and the one place it is named is
   as an exception, with the sponges, to a different and higher-constraint test.
   The reviewer's outline did not contain this error; it entered between the
   outline and the report.

   **"Absent in plants and other eukaryotes" also has a named exception**, one
   ciliate, with a p-value on the line. A record now exists for the exception so
   that the animal-specific claim is written against it rather than over it. **This is the evolutionary version of the chapter's own closing
   argument.** A second paper puts sponge alternative splicing under 32 per cent
   of transcripts with intron retention dominant and skipping least common, "more
   akin to yeast than to other animals" — which contradicts the chapter's
   opening generalisation at the base of the animal tree.
2. **Two 2012 vertebrate surveys the project searched for and concluded were
   absent. High, and a recoverable error.** A lead records the lookup failing and
   hedges that the result "may not be in the corpus". **Both are held,
   abstract-only, found with an abstracts grep.** One carries the exact wanted
   sentence: within six million years the splicing profiles of equivalent organs
   diverge so that they relate more to species identity than to organ type. The
   other gives nine tissues across four mammals and a bird, with tissue-specific
   expression largely conserved while splicing is well conserved in only a subset
   and frequently lineage-specific. **This is "a failed lookup is not absence"
   materialising**, and the lead hedged correctly so nothing false was published.
3. **RNA editing in coleoid cephalopods. High, because it falsifies the book's
   framing for one phylum.** The book's premise is proteome diversification from
   a fixed genome; the animal that does this most does it by editing, and the
   phrase appears in no chapter and no record. Keep it contested: one paper finds
   shared strongly recoded sites selected for proteome diversification, another
   finds the preponderance of nonsynonymous editing nonadaptive. A third shows
   independent origins of extensive editing in early-diverging insects, so
   cephalopods are not a lone anecdote.
4. **Spliced-leader trans-splicing and operons. Medium-high.** About 70 per cent
   of *C. elegans* messages take their 5' end from an independently transcribed
   leader. The best source maps leader usage onto nematode phylogeny. **The
   animal side is unclaimed and chapter 3 owns the trypanosome version, so as it
   stands a reader will think trans-splicing is a protist curiosity.**
5. **The *doublesex* cascade as an across-animals result. Medium-high, cheapest
   to fix.** The seed exists at 164 words and stops before delivering the
   pattern. Available: termites swapping sex-specific splicing for male-specific
   transcription; a dung-beetle result where **one regulator's role is likely
   derived in Drosophilidae**, which reframes the chapter's whole fly section;
   intron retention conserved 300 million years; caste as a second axis on the
   same locus.
6. **The sampling problem stated as such. Medium, cheapest honesty win.** The
   chapter is scrupulous about denominators, assays and single-laboratory
   dependence — it has a subsection called "the resolution rests on one
   laboratory" — and applies none of it to taxon sampling. One source states the
   problem in its own introduction. Another shows isoform recovery across seven
   metazoan phyla depending strongly on assembly strategy absent a reference
   genome, so non-model counts are partly artefacts.
7. **Ancient regulators, re-wired targets. Medium, and it most improves the
   chapter's existing argument.** One paper read whole: a domain restricts the
   microexon programme to neurons across non-vertebrate bilaterians, yet **no
   overlap of regulated exons between flies and mice**, with conservation
   declining sharply outside vertebrates. Its own sentence — that ancient
   post-transcriptional programmes can evolve independently in different phyla
   while keeping cell-type specificity — **is a thesis the chapter could be built
   around, and it bridges the fly and mammalian halves it currently just places
   side by side.** Zero hits for the three main regulator names in the record
   file.
8. **Three-prime and five-prime end determination conserved across phyla.
   Medium.** Neural untranslated-region lengthening is conserved in flies and
   mammals through the same regulator family, and is **better** conserved across
   phyla than the splicing programmes in gap 7 — a genuine asymmetry. Homed
   nowhere.
9. **The minor spliceosome as a machine animals keep losing. Low-medium.**
   Absent from *C. elegans*, depleted in Diptera, retained in *Trichinella*,
   conserved in vertebrates. **Disciplines the habit of using one worm as "the
   invertebrate": it is not a simpler fly, it is a lineage that discarded a
   spliceosome.**
10. **Temperature-controlled splicing in ectotherms. Low-medium, high
    interest.** Most animals are ectotherms, and a thermosensitive intron gives
    isoform biology as population genetics, with a splicing-efficiency variant
    tracking altitude. **A turtle companion case was located by an earlier pass
    and discarded as off-brief** (see below).
11. **Isoform diversity against gene duplication. Low here**, because chapter
    3's reviewer has claimed the plant version.

## The brief was the constraint, and there is proof

Lead 33 records that a pass searched one gene for a **human** isoform-ratio
case, found none, and noted that the corpus material on that gene is
non-mammalian, chiefly a paper on temperature-dependent splicing in the painted
turtle, "which would be a correlative temperature-dependent case and was not
read". That paper is held in full text.

**A non-mammalian vertebrate temperature-dependent isoform case was found and
discarded because it was not human.** That is this whole report in one lead.

## What the chapter already does better than the outline expected

- The clustered-protocadherin contrast is present, careful, calls itself
  functional rather than structural, and finds where it fails. What it lacks is
  the phylogenetic boundary: one paper places that gene's origin after the
  cnidarian-bilaterian split and its hypervariable form in the pancrustacean
  ancestor, with independent duplications in insects and an arachnid. **One
  paragraph turns a two-lineage contrast into a statement about where in the
  animal tree each solution arose.**
- The function-versus-noise section is the strongest in the chapter and refuses a
  single answer. One addition is a cross-reference rather than new reading: a
  paper already in chapter 3's records putting 92 to 98 per cent of observed
  splice variants as errors for median-expression genes in a ciliate, with the
  same patterns in human.
- Its closing distinction — whether the mix changed, and whether the mix
  changing is what did the work — **is the right organising idea for the book and
  was not in the reviewer's outline. Keep it verbatim.**

## Cuts, about 1,050 words or 14 per cent, which pays for most of gap 1

- **A paragraph whose last clause declares its own irrelevance**: a
  loss-of-function splicing defect which the chapter itself says is not an
  isoform-ratio case and so does not bear on its argument. One sentence
  elsewhere, not a worked single-patient example.
- **The longest subsection in the chapter, 366 words, reaching "contested, and
  the variable may not be the isoform at all".** That conclusion is the honest
  outcome and worth about 120 words. The whole case runs 1,043 words, 14 per cent
  of the chapter, for a switch whose functional consequence the chapter concludes
  is unestablished. **In a chapter with no room for a sponge, that is the clearest
  misallocation in the file.**
- **A 263-word mechanism adjudication conducted entirely from abstracts**, which
  the chapter admits in its own closing sentence. Keep the settled part, reduce
  the dispute to two sentences.
- **384 words that open by telling the reader they repeat the preceding
  section.** If one case survives, keep the one whose evidence is a different
  kind.
- Four percentage ranges supporting a qualitative point one of them would make.
  The conclusion they serve is load-bearing and stays.
- Trim rather than delete the usage-bias pair: **the single-laboratory
  disclosure must stay**, being exactly the discipline the book needs. The
  intra-fly mechanism detail inside it belongs in chapter 1.

## Method, and its limits, as the agent stated them

Phase order kept: the outline was saved before the chapter, the records,
`RESUME.md`, `ALLOCATION.md`, the other chapters or the sibling review were
opened. Thirteen documents read whole, each dumped to its own file first, no
truncated corpus read. Every "nobody looked" verdict rests either on a source
read whole or on a zero-hit grep of the record file, reported as such.

**It also disqualified its own best-looking source.** A 1,494-species paper that
appeared ideal computes its ratio from annotation files rather than reads, and
its animal buckets are mammals, birds, fish and arthropods only. **It measures
annotation richness as much as biology, and any use must say so.**

One scan is inconclusive and reported rather than relied on: a corpus-wide grep
for one taxon returned only reference-list hits within its time budget, so that
clade's data were taken from a paper read whole instead.

Bookkeeping: two record ids are absent from the file while a lead still lists
them among affected claims, so two records appear to have been removed without
the lead being updated.

Not done: no verification of existing claims, since this was coverage and not
audit; and echinoderms, rotifers, tardigrades and most of Lophotrochozoa were
never searched.
