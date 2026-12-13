## What this file used to say, and what is actually open

**Both figures this file asked for have been drawn.** `fig-dge-dtu-dte` is at
`figures/dge-dtu-dte.svg` with a dark variant, built by
`scripts/fig_dge_dtu_dte.py`, registered in `figures/MANIFEST.yml` and
referenced from chapter 1. `fig-prevalence` is at
`figures/prevalence-estimates.svg` on the same terms, referenced from chapter 4.
Both render, both pass `check_figures.py`, and the broken cross-references that
prompted this file are gone.

This note is kept rather than deleted because the file spent weeks telling
whoever opened it that two figures were missing. **A planning file that has gone
stale is a false statement about the state of the work**, and this project keeps
finding that defect in its own callouts, ledgers and allocation tables. Check a
claim like this against the repository before acting on it.

## The real state, measured 2026-12-12

**Fifteen figures drawn, against 544 `figure_idea` fields across the twelve
research files.** By file: catalogues 87, neuro and Mendelian 51, variants and
QTLs 47, long reads 44, foundations 41, animals 40, single cells 38,
proteoforms and drugs 37, technology arc 35, cancer 34, plants and fungi 59,
transcript to protein 31.

So there is no shortage of candidates and no list worth maintaining here. A
figure is worth drawing when the prose has a comparison a reader cannot hold in
mind, not because a record suggested one.

## What drawing one requires

- A script under `scripts/fig_*.py`, a light and a dark SVG, and an entry in
  `figures/MANIFEST.yml` giving provenance, or `check_figures.py` fails.
- Every word and number drawn inside the figure must be licensed by a claim,
  which `check_fig_text.py` enforces against the records. Record ids are exempt
  as pointers into this repository; a source's own protein-form names are not,
  and three were once published inside a figure because nothing checked.
- A declaration comment `# fig-text-ok: <token>  <reason>` for anything the gate
  cannot license.
