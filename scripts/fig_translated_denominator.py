#!/usr/bin/env python3
"""How often an alternative splice junction is seen in protein, and against
which denominator.

Original figure. Nothing here is traced from or redrawn after a published
figure. It plots two percentages recorded in
research/11-transcript-to-protein.yml (PRO-035, PRO-036) from one deep-proteome
experiment: across everything compared against RNA, about 20 per cent of the
exon-exon junctions made by frame-preserving alternative splicing were detected
in protein; restricted to the proteins the proteomics covered best, which that
paper picks out as the ones whose genes reach a transcript-level log2 RPKM of 7
or more, detection of frame-preserving splicing events rose to about 64 per
cent.

The figure exists because the same measurement is quoted both ways. Only two
values are drawn, because only two are stated; no curve is interpolated between
them, since the source gives no intermediate points.

**The two bars do not share a denominator**, and an earlier version of this
figure hid that behind a single y-axis label reading "per cent of expected
splice junctions detected in the proteome", applied to both. The first bar is a
proportion of junctions and the second a proportion of events. In the figure
whose entire subject is denominators, that was the one thing it could not
afford to get wrong, so each bar now carries its own denominator and the axis
carries none. The selector for the second bar was also described here as "the
genes expressed highly enough to be read end to end", a sequencing-depth
reading the record had already withdrawn once; the paper's selector is an
expression threshold.

Palette: dataviz reference instance, categorical slot 1 only. One measure, so
no legend; both bars carry direct labels.

Writes figures/translated-denominator.svg and -dark.svg.
"""
from __future__ import annotations

import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = pathlib.Path(__file__).resolve().parent.parent

# (gene set, per cent, the denominator that per cent is taken over)
BARS = [
    ("All genes compared\nagainst RNA", 20,
     "of the exon-exon junctions\nmade by frame-preserving\nalternative splicing"),
    ("Only genes reaching a\ntranscript-level log2\nRPKM of 7 or more", 64,
     "of frame-preserving\nalternative splicing events"),
]
NOTE = ("Here, alternative junctions\n"
        "were detected about as often\n"
        "as constitutive ones.")

THEME = {
    "light": {"surface": "#fcfcfb", "series": "#2a78d6", "ink": "#1a1a19",
              "muted": "#5c6670", "rule": "#d9d9d6"},
    "dark": {"surface": "#1a1a19", "series": "#3987e5", "ink": "#f4f4f2",
             "muted": "#a8b0b6", "rule": "#3a3a38"},
}


def draw(mode: str) -> None:
    c = THEME[mode]
    fig, ax = plt.subplots(figsize=(8.6, 5.1))
    fig.patch.set_facecolor(c["surface"])
    ax.set_facecolor(c["surface"])

    xs = [0, 1.45]
    for x, (label, pct, denom) in zip(xs, BARS):
        ax.bar(x, pct, width=0.52, color=c["series"], edgecolor=c["surface"],
               linewidth=2, zorder=3)
        ax.text(x, pct + 2.2, f"{pct}%", ha="center", va="bottom",
                color=c["ink"], fontsize=13, fontweight="medium", zorder=4)
        ax.text(x, -4.5, label, ha="center", va="top", color=c["ink"],
                fontsize=9.6, linespacing=1.35, zorder=4)
        # Each bar's own denominator, because the two are not the same one.
        ax.text(x, -19.5, denom, ha="center", va="top", color=c["muted"],
                fontsize=8.5, linespacing=1.35, style="italic", zorder=4)

    # The second bar's meaning depends on this, so it is annotated in place.
    ax.text(1.88, 55, NOTE, ha="left", va="center", color=c["muted"],
            fontsize=8.8, linespacing=1.4, style="italic", zorder=4)
    ax.plot([1.74, 1.84], [64, 55], color=c["rule"], lw=1.1, zorder=2)

    ax.set_xlim(-0.62, 3.5)
    ax.set_ylim(0, 78)
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_ylabel("per cent detected in the proteome",
                  color=c["muted"], fontsize=9.4, linespacing=1.4)
    ax.text(-0.62, -41.0,
            "The two bars are taken over different denominators, so the pair "
            "is not one quantity rising.",
            ha="left", va="center", color=c["muted"], fontsize=8.8,
            style="italic", zorder=4)

    fig.subplots_adjust(left=0.13, right=0.995, top=0.97, bottom=0.40)
    suffix = "" if mode == "light" else "-dark"
    fig.savefig(ROOT / f"figures/translated-denominator{suffix}.svg",
                format="svg", facecolor=c["surface"])
    plt.close(fig)


for m in ("light", "dark"):
    draw(m)
print("wrote figures/translated-denominator.svg and -dark.svg")
