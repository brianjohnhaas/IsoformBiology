# Chapter 7 writer inputs

`W1.md` to `W8.md` are built by

    python3 scripts/writer_input.py 07-neuro-mendelian \
        research/drafts/ch07/routes.json research/drafts/ch07

from `research/07-neuro-mendelian.yml` and `routes.json`. Do not edit them by
hand; change the research file or the routing and regenerate.

`digest.md` is the older `claims_digest.py` output, kept because the writer
dispatches of 2026-11-23 were built from it.

## Why these were rebuilt on 2026-12-04

The first set of writer inputs, built on 2026-11-23 from `digest.md`, carried
no `note` and no `leads`. Every one of the 312 records in this chapter has a
note, and the note is usually the reason a number cannot be stated as simply
as it reads: the denominator it belongs to, the tier of the source, whether
two papers share a laboratory. The leads are where the research pass kept the
synthesis saying what a passage is for. A writer given neither states what the
note forbids, which is the defect every review of this book has found.

`routes.json` also fixes four misroutes that the old `split-digest.py` could
not see, because its only check was that the record count in equalled the
count out:

- `NEU-345` and `NEU-379` had swapped sections. The SCN1A oligonucleotide
  record fell through to the brain catch-all, and the MAPT exon 10
  oligonucleotide was pulled into the SCN1A section by the word "platform".
  The second mattered: W1's dispatch brief warned its writer about a record
  that was not in W1's input.
- `NEU-174` and `NEU-175`, the FUS and SOD1 comparison groups, matched `tau `
  before `fus, sod1` and landed in the tau section instead of with the
  cryptic-exon specificity argument they bound.
- `NEU-202`, `NEU-218` and `NEU-219` are oligonucleotide off-target and
  delivery records for nusinersen and for DMD. The words "delivery" and
  "off-target splicing" put all three in the SCN1A section.

`NEU-130` to `NEU-132` and `NEU-232`, the C9orf72, alpha-synuclein, progranulin
and MECP2 lesions, had been routed into the tau section, where the dispatch
brief gave them no home at all. They now have their own section, `s12-other`.

## Leads

`routes.json` assigns each surviving lead to a section and records why ten of
the 87 were dropped. Most were dropped because they are resolved: the SCN1A
programme they say is missing is now 49 records, and the MECP2 and retina
examples they say have no support now have five between them.
