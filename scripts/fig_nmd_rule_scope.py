#!/usr/bin/env python3
"""The 50-nucleotide rule is nearly absolute where it applies, and accounts for
the smallest share of escapes.

Original figure. Nothing here is traced from or redrawn after a published
figure. It puts two results from research/01-foundations.yml side by side
because chapter 1 states them two bounds apart and a reader has to hold both to
read the rule correctly.

Left: FND-267. Across 9,769 human tumours with matched exome and transcriptome
data, and with no decay inhibited anywhere in the design, decay efficiency was
1.7 per cent for stop codons in the last exon, 2.2 per cent within the final 50
nucleotides, and 84.7 per cent further upstream. The transition is abrupt, which
is what makes the rule quotable.

Right: FND-274, on the same y-scale as the left panel. A decision-tree model trained on those tumour efficiencies and
applied in silico to 120 million predicted stop codons in 101,781 human
protein-coding transcripts attributed escape to the last exon for 18 per cent of
stops, to start proximity for 12 per cent, to long exons for 12 per cent, and to
the 50-nucleotide window for 3 per cent.

**The two panels do not share a denominator and are not the same kind of
number.** The left panel is a measured decay efficiency per class of stop codon:
how completely transcripts carrying such a stop are degraded. The right is a
model's attribution of escapes, and 18 per cent there really is a per cent of
stop codons. An earlier version of this figure labelled the left axis "per cent
of stop codons of that class followed by decay", which converts an efficiency
into a proportion of stop codons and makes the two panels look like one quantity
measured twice. The first translated-denominator figure in this book was wrong
in exactly that way, carrying one axis label across two denominators, so each
panel here states its own and the figure carries no shared axis label.

Two more things the figure gate licensed and a reader caught, both now fixed in
the label rather than only in this docstring. The 9,769 is the number of
patients the source compiled and is NOT the denominator of the efficiencies.
FND-362, written 2026-12-19 from L16, states what is: after filters for absence
of copy-number alteration, high variant frequency, high expression and a steady
wild-type level, 2,840 high-confidence nonsense mutations in 1,900 genes from
1,271 patients carried efficiency estimates. The label said "in a cohort of
9,769 tumours" from 12-18 until 12-19, which was better than "across" and still
named the wrong denominator; it now names the 2,840.

And the efficiencies are not raw. FND-363, from L19 and L62, records that the
line reporting 1.7 against 84.7 per cent defines efficiency as observed decay
efficiency divided by the maximum observable under the authors' own model. The
label says so, and the footer no longer contrasts "a measured efficiency against
a model's attribution", because both panels pass through a model. Every token in
every wording here was licensed by a claim: check_fig_text.py checks words
against claims and cannot check what the words assemble into.

The right panel is a model's output applied in silico, not an observation, and
the subtitle says so. Its four shares do not sum to the whole, because the
remainder is the 55 per cent of stops the same model puts as seen by decay.

Palette: dataviz reference instance, categorical slot 1 only, validated against
both surfaces. One measure per panel, so no legend; every bar carries a direct
label.

Writes figures/nmd-rule-scope.svg and -dark.svg.
"""
from __future__ import annotations

import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = pathlib.Path(__file__).resolve().parent.parent

# Left panel: measured decay efficiency by where the stop codon sits (FND-267).
MEASURED = [
    ("in the last\nexon", 1.7),
    ("within the final\n50 nucleotides", 2.2),
    ("further\nupstream", 84.7),
]
MEASURED_DENOM = ("decay efficiency for stop codons of that class, normalised\n"
                  "against the authors' own maximum observable; 2,840 stops in\n"
                  "1,900 genes from 1,271 patients, no decay inhibited")

# Right panel: where a model attributes escape, over every possible stop
# codon (FND-274).
ATTRIBUTED = [
    ("the last\nexon", 18),
    ("start\nproximity", 12),
    ("long\nexons", 12),
    ("the 50-nucleotide\nwindow", 3),
]
ATTRIBUTED_DENOM = ("per cent of all possible stop codons, escape attributed,\n"
                    "a model applied to 101,781 protein-coding transcripts")

THEME = {
    "light": {"surface": "#fcfcfb", "series": "#2a78d6", "ink": "#1a1a19",
              "muted": "#5c6670", "rule": "#d9d9d6"},
    "dark": {"surface": "#1a1a19", "series": "#3987e5", "ink": "#f4f4f2",
             "muted": "#a8b0b6", "rule": "#3a3a38"},
}


def panel(ax, c, bars, title, denom, ymax):
    ax.set_facecolor(c["surface"])
    xs = list(range(len(bars)))
    for x, (label, pct) in zip(xs, bars):
        ax.bar(x, pct, width=0.56, color=c["series"], edgecolor=c["surface"],
               linewidth=2, zorder=3)
        shown = f"{pct}%" if pct != int(pct) else f"{int(pct)}%"
        ax.text(x, pct + ymax * 0.025, shown, ha="center", va="bottom",
                color=c["ink"], fontsize=12, fontweight="medium", zorder=4)
        ax.text(x, -ymax * 0.045, label, ha="center", va="top", color=c["ink"],
                fontsize=9.2, linespacing=1.35, zorder=4)
    ax.set_xlim(-0.7, len(bars) - 0.3)
    ax.set_ylim(0, ymax)
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)
    ax.text(-0.7, ymax * 1.08, title, ha="left", va="bottom", color=c["ink"],
            fontsize=10.6, fontweight="medium", zorder=4)
    # Each panel states the denominator it is taken over. The two differ.
    ax.text(-0.7, -ymax * 0.30, denom, ha="left", va="top", color=c["muted"],
            fontsize=8.4, linespacing=1.4, style="italic", zorder=4)


def draw(mode: str) -> None:
    c = THEME[mode]
    fig, (left, right) = plt.subplots(
        1, 2, figsize=(9.6, 5.4), gridspec_kw={"width_ratios": [3, 4],
                                               "wspace": 0.22})
    fig.patch.set_facecolor(c["surface"])

    panel(left, c, MEASURED, "Where the stop sits, and whether decay follows",
          MEASURED_DENOM, 100)
    # Both panels share a y-scale of 0 to 100. They do NOT share a
    # denominator, which the subtitles and the footer say, but giving the
    # right panel a scale of its own would let a reader read 18 per cent as
    # comparable to 84.7 per cent. That is the dual-axis hazard in panel form,
    # and the shares being visibly small is the point of the panel.
    panel(right, c, ATTRIBUTED, "What the rules charge each escape to",
          ATTRIBUTED_DENOM, 100)

    fig.text(0.035, 0.085,
             "The rule is nearly absolute where it applies, on the left, and "
             "charged with the smallest share of escapes, on the right.",
             ha="left", va="center", color=c["muted"], fontsize=8.8,
             style="italic")
    fig.text(0.035, 0.040,
             "The panels do not share a denominator, and neither is a raw "
             "count of anything.",
             ha="left", va="center", color=c["muted"], fontsize=8.8,
             style="italic")

    # The left panel's denominator line runs to three lines since the
    # 2,840 replaced the 9,769, and at bottom=0.34 its last line sat on
    # top of the footer. The axes start higher so the block clears it.
    fig.subplots_adjust(left=0.055, right=0.985, top=0.88, bottom=0.40)
    suffix = "" if mode == "light" else "-dark"
    fig.savefig(ROOT / f"figures/nmd-rule-scope{suffix}.svg",
                format="svg", facecolor=c["surface"])
    plt.close(fig)


for m in ("light", "dark"):
    draw(m)
print("wrote figures/nmd-rule-scope.svg and -dark.svg")
