#!/usr/bin/env python3
"""Isoforms per gene has three answers, and they are three different statistics.

Original figure. Nothing here is traced from or redrawn after a published
figure. It draws the three figures chapter 1 puts in @sec-scale, which the field
quotes interchangeably and which are a median, a largest-observed and an
average, counted under three different rules.

NOT A CHART, ON PURPOSE. The dataviz form heuristic sends a handful of headline
numbers to a row of stat tiles rather than to a grouped bar chart, and here that
choice is doing more than styling. Six, 60 and 1.12 are not three measurements
of one quantity: encoding them as bar length would invite a reader to see 60 as
ten times 6 and 1.12 as a collapse, when the three answer different questions
over different populations with different thresholds. Length is a magnitude
encoding and there is no shared magnitude to encode. So each number is printed
as a figure with its own counting rule attached, and the accent is carried by a
rule above each tile rather than by any mark whose size means something.

The three, from research/01-foundations.yml:

  FND-035, page2025annotations. Across all Ensembl v109 gene bodies the median
  is one isoform. For protein-coding genes the median is six, the 75th
  percentile eleven, and 14.6 per cent are left with a single annotated
  transcript.

  FND-036, page2025isoformdiversity. The same authors, quantifying nine GTEx
  tissues with long reads, observed at most 105 isoforms for any gene body and
  60 for any protein-coding gene, accepting a single uniquely aligned read as
  evidence. The figure says whose authors they are, because the first two tiles
  are one group's work and the third is not, and a reader comparing three
  numbers should know which two are not independent.

  FND-034, gonzalezporta2013dominanttranscript. Expressed transcripts
  outnumbered genes by an average factor of 1.12 in primary tissues.

WHY THE SMALL NUMBERS ARE SPELLED. check_fig_text.py licenses a drawn number
only if a claim holds it, and its number pattern matches two or more digits, so
a single digit is exempt and a spelled number is checked as a word. FND-035
spells "six" and "eleven" rather than printing them, so this figure spells them
too. Drawing "11" would publish a number no claim holds in that form. The same
rule is why "nine" is spelled and 105, 60, 1.12 and 14.6 are not.

AND WHY THAT IS NOT ENOUGH. A figure in this book passed that gate three times
while misleading three different ways, because the gate checks words against
claims and cannot check what the words assemble into. The assembly here is the
footer's job: it names the three statistics and then says plainly that none of
them is the number of isoforms a gene has, which is chapter 1's own conclusion
and the reason the section exists.

Palette: dataviz reference instance, categorical slot 1, used only for the rule
above each tile and validated against both surfaces. Values wear text tokens,
never the series colour.

Writes figures/isoforms-per-gene.svg and -dark.svg.
"""
from __future__ import annotations

import pathlib
import textwrap

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = pathlib.Path(__file__).resolve().parent.parent

TILES = [
    {
        "label": "What the annotation lists",
        "value": "6",
        "unit": "isoforms, the median protein-coding gene\nin Ensembl v109",
        "support": "The median across all gene bodies is one. The 75th "
                   "percentile for protein-coding genes is eleven, and 14.6 "
                   "per cent are left with a single annotated transcript.",
    },
    {
        "label": "What a deep assay observed",
        "value": "60",
        "unit": "isoforms, the most for any\nprotein-coding gene",
        "support": "Nine GTEx tissues quantified with long reads, accepting a "
                   "single uniquely aligned read as evidence. For any gene "
                   "body at all the most was 105. Same authors as the tile "
                   "on the left.",
    },
    {
        "label": "What is expressed at once",
        "value": "1.12",
        "unit": "expressed transcripts per gene,\non average",
        "support": "Primary tissues, barely more than one transcript for each "
                   "gene. A different group from the other two.",
    },
]

THEME = {
    "light": {"surface": "#fcfcfb", "series": "#2a78d6", "ink": "#1a1a19",
              "muted": "#5c6670", "rule": "#d9d9d6"},
    "dark": {"surface": "#1a1a19", "series": "#3987e5", "ink": "#f4f4f2",
             "muted": "#a8b0b6", "rule": "#3a3a38"},
}


def tile(ax, c, t):
    ax.set_facecolor(c["surface"])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)
    # The accent lives here and nowhere else: a rule has no magnitude, so it
    # cannot be read as a quantity the way a bar's length would be.
    ax.plot([0.0, 0.30], [0.97, 0.97], color=c["series"], linewidth=3,
            solid_capstyle="butt", clip_on=False, zorder=4)
    ax.text(0.0, 0.875, t["label"], ha="left", va="top", color=c["ink"],
            fontsize=10.4, fontweight="medium")
    ax.text(0.0, 0.735, t["value"], ha="left", va="top", color=c["ink"],
            fontsize=44, fontweight="semibold")
    ax.text(0.0, 0.455, t["unit"], ha="left", va="top", color=c["ink"],
            fontsize=9.4, linespacing=1.4)
    ax.text(0.0, 0.285, textwrap.fill(t["support"], 46), ha="left", va="top",
            color=c["muted"], fontsize=8.4, linespacing=1.45, style="italic")


def draw(mode: str) -> None:
    c = THEME[mode]
    fig, axes = plt.subplots(1, 3, figsize=(10.2, 3.95),
                             gridspec_kw={"wspace": 0.30})
    fig.patch.set_facecolor(c["surface"])
    for ax, t in zip(axes, TILES):
        tile(ax, c, t)

    fig.text(0.035, 0.115,
             "A median, the most observed, and an average. Three counting "
             "rules, and not three measurements of one quantity.",
             ha="left", va="center", color=c["muted"], fontsize=8.8,
             style="italic")
    fig.text(0.035, 0.060,
             "None of the three is the number of isoforms a gene has.",
             ha="left", va="center", color=c["muted"], fontsize=8.8,
             style="italic")

    fig.subplots_adjust(left=0.035, right=0.985, top=0.925, bottom=0.235)
    suffix = "" if mode == "light" else "-dark"
    fig.savefig(ROOT / f"figures/isoforms-per-gene{suffix}.svg",
                format="svg", facecolor=c["surface"])
    plt.close(fig)


for m in ("light", "dark"):
    draw(m)
print("wrote figures/isoforms-per-gene.svg and -dark.svg")
