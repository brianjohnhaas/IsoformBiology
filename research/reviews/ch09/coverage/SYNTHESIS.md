# Four reviews of chapter 9, and what they agree on

Two independent research passes that wrote their own outlines before reading
anything of ours, one structural prose review, and one sentence-by-sentence
check of the prose against the records. They were dispatched separately and did
not see each other's work.

**Handling warning.** `R2.md` contains verbatim quotations from source papers
and an FDA document, deliberately, so the evidence can be judged. **No quoted
span in it may reach a claim record or the book's prose.** This project has
already recorded that a correction written from a reviewer's "source says" quote
carries the paper's words into the record and no gate sees it.

## What all four found independently

**1. The byline auditing is overdone, and that is the chapter's main excess.**
It appears in 23 of 38 content sections and about 970 words, six per cent of the
chapter. One reviewer put the objection better than I could: *in a field this
small, author overlap is near-constant, and a constant carries no information.*
It earns its place in three or four places, where a group scored its own
product, where the standard was the judged project's own work, and where a
cohort is not independent of the panels it is measured against. Elsewhere it
reports an overlap and draws no consequence.

The chapter also **declares non-independence 47 times and never once states the
claim.** The plan called that "not optional" and it did not happen. So the
chapter pays the full price in words and collects none of the argument.

**2. The section that defines what "novel" means arrives after the sections
that need it.** Eight sections after, by one count. The chapter points forward
to its own thesis, and `sec-novel-fraction` concedes this in its own closing
sentence. Moving it costs no words and all four reviews want it.

**3. Settled results are qualified until they read as contested.** The chapter's
strongest settled finding, curated rules at 96.1 and 94.6 per cent against
convenience heuristics at 86.4 and 70.1, with 99.9 per cent ClinVar
containment, is followed in every paragraph by a circularity or a byline note.
The comparison against the convenience heuristics is not circular. It should be
stated cleanly before any qualification.

## The thesis correction, which only one reviewer found

**The duplication between the two main annotation projects is deliberate, and
stated as such in the literature.** The parallel annotation exists "to stimulate
research by providing a point of comparison". The chapter does not say this
anywhere, so its set-piece section reads as an accident to audit rather than as
a designed redundancy whose costs the chapter is pricing.

That is not a gap in coverage. It changes what the chapter is arguing. And it
sits beside two more measured facts the chapter omits: the three-way
disagreement across the two projects and the protein database runs to 2,603 of
21,871 coding genes, **a quarter of it one category** (readthrough genes), and
the disagreement is **converging**, 717 fewer than in 2018, a third fewer, with
one project planning to reclassify the largest category.

A chapter that prints the disagreement and not the convergence has chosen a
side. Both reviewers independently asked for the settled half.

## The gaps worth new research, with the corpus able to support them

1. **The genome assembly is never a variable.** `GRCh37` appears once in the
   whole book, incidentally. One reference set is build-38 only by design, the
   other project updates only on 38, the builds differ in coordinates, gene
   content, symbols and exon-intron structure with no artefact-free conversion,
   and the next build is indefinitely postponed. A laboratory on the older build
   cannot see the newer reference at all.
2. **A frozen annotation inside a cleared diagnostic device.** An approval
   document specifies a static, non-updatable annotation for the device's
   companion-diagnostic and tumour-mutational-burden claims, with an updatable
   copy only for output that carries no claim, and fusions annotated against a
   named frozen release. **Splice calling works by subtraction**: junctions
   matching the frozen annotation are filtered out. So the annotation is the
   device's definition of normal, and a real transcript missing from that
   release becomes a reported somatic variant. The chapter has no
   regulated-practice material at all, and this is the sharpest possible version
   of its own thesis.
3. **Most of the tree of life has no catalogue.** As of late 2024 one archive
   had annotated 1,101 of 9,651 metazoan and 169 of 1,913 flowering-plant
   reference genomes; submission requires a chromosome-level assembly with
   RNA-seq; and seven of twelve common tools predict coding genes only, with no
   non-coding RNA and no untranslated regions. **For human the chapter asks who
   built the catalogue under what rules. For everything else it asks what
   fraction of an assembly was novel.** Those are different questions and the
   chapter does not notice it is asking them.

   **This one is the author's own stated priority.** The tree of life is the
   book's centre, and chapters 2 and 3 are to be deepened for it. A finding that
   the annotation question itself changes shape outside human belongs there as
   much as here.
4. **What clinical laboratories actually use, measured.** A survey of 788
   respondents: 73 per cent of clinical users on one project's annotation, 71
   per cent on the older build, and **under ten per cent prioritising that the
   annotation never changes.** That last is counter-intuitive enough that a
   chapter would plausibly assert the opposite.
5. **Expression-aware annotation.** Zero hits across the claims, the notes and
   the leads. It answers exactly the question `sec-clinical-coverage` raises and
   abandons, and one review found that a third of unexpressed regions in its
   own audit were models since removed or made non-coding.
6. **The chapter names no gene anywhere.** One of this project's own leads
   already recommends a single locus, with its reason written down: "one locus
   where the policy difference is visible without any statistics."

Smaller, each corpus-supported: one project curating transcripts off the genome
from messenger RNA alone, which is the mechanical root of the mismatch the
one-transcript convention had to fix; the institutional structure and who
arbitrates names; an earlier assessment exercise whose primary paper is held; the
non-coding catalogue spread and its stated mechanism; and the question of what
counts as one gene.

## The defect class that is my fault, not the writers'

Nine of eighteen prose defects are a writer reaching for an absence, "no
denominator is given", "nowhere stated", "not found in the literature read
here", finding it only in a note, and writing it in the book's voice because
the digest gives them the note and no way to cite it.

**An absence is an assertion and needs a claim like any other.** The brief never
said so. The sharpest instance: a note reading "the authors present it as an
edge case, and the chapter should say so" became "an isolated case by those
authors' own account", attached to the paper's own citation.

## What to do, in order

1. **Research the six gaps** and write records for them. They are corpus-
   supported and the reviews name documents and lines.
2. **Promote the load-bearing notes**, which is already running, and add the
   promotable absences to it.
3. **Then revise**: cut the byline material to where it carries a consequence,
   state the independence claim once, move the novel-means section earlier,
   state the deliberate-duplication point and the convergence, and let the
   settled findings stand before their qualifications.
4. The length follows from that and is not a target. The cuts and the new
   material are both substantial and may roughly cancel.

## Two flags neither review could settle

- One line gives the same figure, 45.54 per cent, for two different platforms.
  One reviewer reports it as the source's own figure, faithfully transcribed;
  two others flag it as a probable transcription slip. **It needs reading against
  the line**, which no reviewer did.
- One section says no curation cost figure turned up anywhere in the corpus.
  That is literally true for person-years, but the corpus holds about thirteen
  years for one project's first-pass manual annotation of the human genome. The
  section is about curation, so the near-miss should be read and either used or
  the absence narrowed.
