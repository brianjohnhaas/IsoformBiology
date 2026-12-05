
## Two figures the prose used to promise and no longer does

Both were referenced by identifier in text that shipped, with no figure behind
the reference, so they rendered as a broken cross-reference rather than as a
picture. The sentences have been rewritten to stand without them. Drawing either
one is a real improvement, not a repair.

- **`fig-prevalence`**, wanted by chapter 4. A decade of published
  alternative-splicing prevalence estimates against the assay and the assumptions
  behind each, so a reader can see the figures moving with the method. The
  chapter's argument is already there in prose; the figure would make the
  movement visible at a glance. Needs the per-estimate provenance the chapter's
  records carry.
- **`fig-dge-dtu-dte`**, wanted by the glossary. The three tests side by side:
  whether a gene's total output changed, whether one transcript's did, and
  whether the proportions among them did. This is the distinction readers most
  often collapse, and three panels over one locus would do more than the
  definitions do.

Whoever draws them: a figure needs an entry in `figures/MANIFEST.yml` giving its
provenance before `check_figures.py` will pass, and a dark variant.
