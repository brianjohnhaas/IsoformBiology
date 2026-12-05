# 09-catalogs: writer input
# Built by scripts/writer_input.py from research/09-catalogs.yml
#
# The audit quotes and line anchors are withheld by design. Write from the
# CLAIM sentences, which are already this project's own prose.
#
# PREPRINT on the header line means the source has not been through peer
# review. Say so in the prose, as the rest of the book does, rather than
# presenting the number as settled.
#
# A NOTE is the research pass's own commentary on the record above it. It is
# NOT citable and NOT a source. Use it to decide what a sentence may not say.
# A number, a date or a qualifier that appears ONLY in a note or a lead must
# not appear in your prose. If you want one, say so in your hand-back and
# leave it out.


## what automatic annotation leaves to curators

[CAT-553] @guigo2023biodiversity (2023) full_text conf=high
  CLAIM: The transcript classes that still need a human curator are the ones
  this book is about. The same review names transcripts that are short,
  intronless, antisense or chimeric, pseudogenes, and more generally any
  transcript whose sequence is poorly conserved between species, and argues
  expert community curation matters particularly for single species and gene
  families because it stops errors in automatic predictions propagating across
  genomes.
  NOTE (not citable): tier: one author's assessment of where automatic
  pipelines are weak, in a perspective piece, with the error-propagation point
  cited by him to another work. It is an argument about what is challenging,
  not a measured error rate by transcript class; the line carries no figure at
  all. The classes named are worth routing to the animal and plant chapters,
  because every one of them is a category in which an isoform catalogue
  outside human would be expected to be thinnest. Note kinds: kind 1 — the
  error-propagation point is cited by this author to another work, and the
  line carries no figure at all. Kind 2 — the claim must present this as an
  argument about what is challenging rather than as a measured error rate by
  transcript class. Kind 3 — that these classes are where a non-human isoform
  catalogue would be thinnest is this project's reading, routed to lead 2.


## a proposal for annotating the rest

[CAT-554] @guigo2023biodiversity (2023) full_text conf=high
  CLAIM: That review's proposal for how to annotate the rest of the tree is
  explicitly a sampling design, not a plan to repeat the human effort. At the
  top sits a whole-body single-cell RNA atlas built from long reads for one
  species drawn from each of roughly 300 eukaryotic classes; below it, bulk
  long-read RNA over whole bodies for one species from each of some 1,500
  orders; below that, long-read RNA from tissue for one species per some
  13,000 families; and at the base, short-read RNA alone for one species per
  some 200,000 genera.
  NOTE (not citable): tier: one author's explicit proposal in a perspective
  piece. Nothing here was done: the line's own verb is that one could devise
  such a hierarchy, so a chapter reporting it as a programme would turn a
  proposal into a finding. All four taxon counts are approximations in the
  source, marked with a tilde or the word approximate, and the depth attached
  to each tier is the proposal's, not a measured requirement. The same line
  concedes that taxonomy-based selection may be suboptimal because sequence
  diversity varies across taxa. Note kinds: kind 1 — all four taxon counts are
  approximations in the source, the depth attached to each tier is the
  proposal's, and the line itself concedes that taxonomy-based selection may
  be suboptimal. Kind 2 — the claim must read as a proposal, because the
  line's verb is that one could devise such a hierarchy and a chapter
  reporting it as a programme would turn a proposal into a finding. Kind 3 —
  none.
  FIGURE: The proposal as a four-tier pyramid, each tier labelled with its
  taxonomic rank and the assay depth proposed for it, with tier width
  proportional to the number of representatives, so the reader sees depth
  falling as breadth rises.


## Leads for this section

Project commentary from the research pass, not source text and not citable.
The leads say what a passage is for, which sources are missing, and which
numbers were read but never recorded. Nothing here may be asserted in prose.

- LEAD 13: Independence, by source. Papers whose authors built one of the sets
  being compared: Harrow et al. (CAT-119, CAT-120) and Frankish et al.
  (CAT-108, CAT-115, CAT-133, CAT-134, CAT-135, CAT-146, CAT-149, CAT-150),
  both GENCODE's own annotators; Morales et al. (CAT-102 via its Ensembl
  co-authors, CAT-106, CAT-127, CAT-130, CAT-140, CAT-147) by MANE's; Hunt et
  al. (CAT-101, CAT-102) and Dyer et al. (CAT-107, CAT-110) and Yates et al.
  (CAT-111) by Ensembl's; Pujar et al. (CAT-103, CAT-104, CAT-105) by the CCDS
  collaboration's; Pozo et al. (CAT-122 to CAT-126) by APPRIS's; Mudge et al.
  (CAT-116, CAT-117) by GENCODE's. Papers whose authors built none of the sets
  they measured: McCarthy et al. (CAT-112, CAT-131, CAT-132), Srikanth et al.
  (CAT-109, CAT-128, CAT-129, CAT-136), Page et al. (CAT-113, CAT-114,
  CAT-137, CAT-138, CAT-139, CAT-141), Tung and Lin (CAT-121, CAT-142,
  CAT-143, CAT-144, CAT-145, CAT-148) and Jalali et al. (CAT-118). CAT-140
  adds a second-order dependence the chapter does not yet state: APPRIS
  concordance is a scoring component of the pipeline that nominates MANE
  Select, and prior clinical use is the top-ranked RefSeq Select parameter, so
  both the APPRIS agreement of CAT-022 and the ClinVar agreement of CAT-130
  are partly agreement with an input. CAT-150 adds a third pattern: a
  cross-database disagreement resolved by the other database moving.
  WHY: The project's reviewers find more defects in sentences about
  independence than in sentences about biology, and this chapter is largely
  resource papers evaluating themselves.

- LEAD 41: Every paperclip search call in this pass printed "semantic search
  was too slow or failed; results are from keyword search only", so all six
  searches were keyword-only. Title-word and tool-name queries worked;
  conceptual queries such as the reproducibility one returned loosely related
  papers. Negative results in this file should all be read with that caveat,
  and a later pass that finds semantic search working should repeat the
  queries listed in the lead above.
  WHY: Keyword-only retrieval is why the non-human and confidence-tier
  questions came back thin.

- LEAD 78: Fourteen notes in CAT-281 to CAT-393 say that a direction is
  quotable from the text and the magnitude behind it is not, because the
  effect sizes are in figures, tables or supplements: CAT-303, CAT-341,
  CAT-342, CAT-343, CAT-351, CAT-352, CAT-355, CAT-357, CAT-360, CAT-361,
  CAT-368, CAT-380, CAT-384 and CAT-388. SCHEMA's fourth hard rule forbids
  resting a claim on a figure; these quantities therefore stay out of reach,
  and no promotion can produce them. Twelve of the fourteen are taken from the
  records' notes and were not checked against their papers in this pass; two
  were. CAT-388 was checked and belongs: its line states the direction with
  the word marginally and gives no effect size. CAT-351 was checked and does
  not belong. Its two over-annotation and under-annotation percentages are in
  the body text of PMC8212471 L29 and are already in its claim; what is in
  that paper's Additional file 1 Fig. S4(E) is the per-method detail, which is
  a different absence and is carried by CAT-483 in this block. CAT-388 does
  belong: PMC8145802 L67 states the direction with the word marginally and
  gives no effect size, the accuracy being read off percentile plots.
  WHY: Handing the writers this list costs nothing, and it stops a paragraph
  being built around a quantity no record can supply. It is a lead and not a
  claim because it is a property of this project's records rather than a
  finding in any paper.

- LEAD 83: CAT-549, CAT-553 and CAT-554 belong in the animal and plant
  chapters at least as much as in chapter 9, and CAT-549 most of all:
  annotation transfer recovers only the splicing already seen in the source
  genome, which is the mechanical reason a non-human isoform catalogue built
  that way cannot contain a lineage-specific isoform. Chapters 2 and 3 hold no
  record from any of the four documents read here, and neither chapter's
  research file mentions BRAKER, TOGA, Liftoff, AUGUSTUS or the Earth
  BioGenome Project.
  WHY: Those two chapters are the ones being deepened precisely because the
  book's centre is the whole tree and not human; a record about how non-human
  catalogues are built is upstream of every isoform count either chapter
  reports.

- LEAD 84: The benchmark in CAT-550 covers six groups, all of them animals or
  flowering plants. A within-document grep of that paper with the case spelled
  out, on fungal, fungi, Fungi, Fungal, yeast, Saccharomyces and cerevisiae,
  returns two lines: a reference title, and the line recorded as CAT-543 and
  CAT-550's own context, where Saccharomyces cerevisiae is named as one of the
  small genomes annotation methods have historically been optimised on. So no
  fungus is among the 21 species scored, and the paper reports nothing about
  how these twelve configurations behave on a fungal, protist or
  non-vascular-plant genome.
  WHY: Chapter 3 covers plants, fungi and other eukaryotes, and would
  otherwise inherit a tool-performance ranking measured on clades it does not
  cover.
