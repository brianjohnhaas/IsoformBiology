# Chapter 8, the whole section map

Every writer gets this file. You write only the sections assigned to you, but
you need to know what the others hold so you do not restate it. Where a
neighbouring section owns a point, write one clause and a cross-reference
(`@sec-...`) instead of the point.

The chapter opens with a short unnumbered passage, written by the orchestrator,
about what a bulk average hides. Do not write an introduction.

| # | id | heading | records | target |
|---|---|---|---|---|
| 1 | `sec-ptprc` | CD45 splice forms mark T cell subsets | 7 | 400 |
| 2 | `sec-sc-structure` | Whether splicing finds new cell populations | 9 | 650 |
| 3 | `sec-isoform-only` | Isoform change without gene change | 10 | 700 |
| 4 | `sec-brain-atlas` | Brain cell types at isoform resolution | 8 | 600 |
| 5 | `sec-sc-methods` | Immune subsets at isoform resolution | 6 | 400 |
| 6 | `sec-sc-trajectory` | Switching along a differentiation path | 7 | 450 |
| 7 | `sec-sc-apa` | Three-prime ends across cell types | 24 | 900 |
| 8 | `sec-apa-methods` | Poly(A) site calls disagree between tools | 19 | 750 |
| 9 | `sec-bimodality` | Does one cell use one isoform or several | 24 | 950 |
| 10 | `sec-exclusive-choice` | The systems where exclusive choice is measured | 14 | 600 |
| 11 | `sec-spatial` | Isoform use mapped in tissue sections | 14 | 650 |
| 12 | `sec-spatial-resolution` | Spot size bounds every spot-based claim | 10 | 500 |
| 13 | `sec-imaging` | Imaging resolves only some isoform differences | 7 | 400 |
| 14 | `sec-localisation` | Isoforms sorted inside the cell | 15 | 650 |
| 15 | `sec-sc-chain` | Molecules lost between the cell and the library | 22 | 800 |
| 16 | `sec-sc-assignment` | Assigning a read to an isoform, and testing a difference | 17 | 700 |
| 17 | `sec-sc-limits` | Limits from cell number and testing | 15 | 700 |

**Three headings changed after the writing pass, by the orchestrator.** Sections
6 and 10 opened with a Wh-word, and the chapter's cap is two, both spent on
sections 2 and 9; that only surfaced once an unterminated callout fence was
fixed, because every heading inside such a fence is skipped by the style gate.
Section 12's heading overstated its section, which a reviewer found: spot size
bounds the spot-based claims, and the chapter also carries imaging results at
single-cell resolution that it does not bound. The identifiers did not change.

**Headings and identifiers are otherwise fixed.** Use the heading text and the
`{#sec-...}` identifier exactly as the table gives them, at `##`. Five of these
identifiers are linked from other chapters and the build breaks without them:
`sec-sc-structure`, `sec-isoform-only`, `sec-brain-atlas`, `sec-sc-methods` and
`sec-sc-apa`. Subheadings inside your section are allowed at `###`, and they
must not open with a Wh-word either, because the chapter's budget of two is
already spent on sections 2 and 9.

## What each section owns, in one line

1. `sec-ptprc`. One gene whose splice form, not its expression level, carries
   subset information. Opens with a cross-reference to `@sec-cd45`.
2. `sec-sc-structure`. The chapter's most load-bearing claim and its published
   counter-result: does clustering on isoforms surface a population that
   expression clustering missed. Chapter 11 points here for the two-gene
   tissue-compartment accuracies, so they must stay.
3. `sec-isoform-only`. The share of isoform difference that gene-level counting
   cannot see. Chapter 13's accounting table takes three rows from here.
4. `sec-brain-atlas`. Charging a regional difference to one cell compartment,
   and how far a cell-type isoform programme transfers between species.
   Chapter 5 points here for the compartment result.
5. `sec-sc-methods`. Isoform-resolved immune subsets and cell states. Chapter 5
   points here for one receptor separating two T cell states.
6. `sec-sc-trajectory`. Isoform change along a differentiation path, and what
   allele-resolved data does and does not say about it.
7. `sec-sc-apa`. Poly(A) site choice across cell types and development, the
   axis ordinary single-cell chemistry measures best. Chapters 11 and 13 point
   here.
8. `sec-apa-methods`. How a poly(A) site is called from 3'-tag data, and the
   fact that the tools disagree and the evaluations use proxies for truth.
9. `sec-bimodality`. The chapter's central open question, its history and the
   coverage-artefact argument against it. Holds `#fig-within-cell`.
10. `sec-exclusive-choice`. The systems where per-cell exclusivity is actually
    measured, and the molecule-counted results that bound it.
11. `sec-spatial`. Isoform use across a tissue section, and the statistical
    model deciding how many genes are called.
12. `sec-spatial-resolution`. What one spot contains, and how a spatial isoform
    gets attributed to a cell type at all.
13. `sec-imaging`. Which kinds of isoform difference a probe panel can resolve,
    and which it cannot reach.
14. `sec-localisation`. Isoform sorting inside one cell, between compartments
    of a neuron and between subcellular fractions elsewhere.
15. `sec-sc-chain`. What happens to a cell's molecules on the way to a library,
    and why a zero is usually not an absence. Platform comparison itself
    belongs to chapter 5: cross-reference `@sec-sc-chemistry`, do not restate
    it.
16. `sec-sc-assignment`. Turning reads into isoform counts, and the design and
    testing problem that follows. Also cross-references `@sec-sc-chemistry`.
17. `sec-sc-limits`. What this whole chapter cannot yet do, stated as bounds
    rather than as complaints. Ends the chapter, so its last paragraph carries
    the chapter's closing judgement.

## The two sections whose content other chapters promise

If you own section 2, chapter 11 states that splicing scores of two
ubiquitously expressed genes sorted single human cells into the right tissue
compartment, and sends the reader here for the accuracies. They must appear.

If you own section 4, chapter 5 states that this section charges regional
differences to one compartment. That result must appear.
