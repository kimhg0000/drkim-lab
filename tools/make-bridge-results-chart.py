#!/usr/bin/env python3
"""Figure for 'Why a Frightening Bridge Made a Stranger More Attractive'.

    python3 tools/make-bridge-results-chart.py

A plain data chart, no diagram furniture: the two behavioural measures from
Dutton & Aron (1974), split by interviewer sex so the control condition reads
next to the result it qualifies. Values are transcribed from the paper.
"""

import pathlib

import matplotlib

matplotlib.use("Agg")

import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
from matplotlib import font_manager

ROOT = pathlib.Path(__file__).resolve().parent.parent
INTER = ROOT / ".fonts" / "inter-normal-400.ttf"
if INTER.exists():
    font_manager.fontManager.addfont(str(INTER))
    plt.rcParams["font.family"] = "Inter"

GOLD = "#C8901A"
GREY = "#8A8375"
INK = "#17161A"
MUTE = "#6F6858"
GRID = "#E6E1D5"

GROUPS = ["Female interviewer", "Male interviewer\n(control)"]
SUSPENSION = [50.0, 28.6]      # 9 of 18, 2 of 7
CEDAR = [12.5, 16.7]           # 2 of 16, 1 of 6
CALL_LABELS = ["50% (9/18)", "12.5% (2/16)", "28.6% (2/7)", "16.7% (1/6)"]
# label order follows group 1 gold, group 1 grey, group 2 gold, group 2 grey
CALL_LABEL_ORDER = [CALL_LABELS[0], CALL_LABELS[1], CALL_LABELS[2], CALL_LABELS[3]]

IMAGERY_SUSPENSION = [2.47, 0.80]
IMAGERY_CEDAR = [1.41, 0.61]

fig, (ax_a, ax_b) = plt.subplots(1, 2, figsize=(11.6, 6.5), dpi=144)
fig.patch.set_facecolor("white")

width = 0.34
x = [0, 1]


def style(ax, ymax, ylabel):
    ax.set_facecolor("white")
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color("#C9C2B2")
        ax.spines[side].set_linewidth(1.0)
    ax.yaxis.grid(True, color=GRID, linewidth=0.9)
    ax.set_axisbelow(True)
    ax.tick_params(axis="both", length=0, colors=MUTE, labelsize=12)
    ax.set_xticks(x)
    ax.set_xticklabels(GROUPS, color=INK, fontsize=12.5)
    ax.set_ylim(0, ymax)
    ax.set_ylabel(ylabel, color=MUTE, fontsize=12.5, labelpad=10)


# --- a. called the interviewer back -------------------------------------
bars_a1 = ax_a.bar([i - width / 2 for i in x], SUSPENSION, width,
                   color=GOLD, edgecolor="none", label="Suspension bridge")
bars_a2 = ax_a.bar([i + width / 2 for i in x], CEDAR, width,
                   color=GREY, edgecolor="none", label="Cedar bridge")
style(ax_a, 60, "Called back (%)")
pairs = [(bars_a1[0], 0), (bars_a2[0], 1), (bars_a1[1], 2), (bars_a2[1], 3)]
for bar, idx in pairs:
    ax_a.annotate(CALL_LABEL_ORDER[idx],
                  (bar.get_x() + bar.get_width() / 2, bar.get_height()),
                  textcoords="offset points", xytext=(0, 6), ha="center",
                  va="bottom", fontsize=12, color=INK,
                  path_effects=[pe.withStroke(linewidth=4, foreground="white")])
ax_a.text(-0.13, 1.02, "a", transform=ax_a.transAxes, fontsize=16,
          fontweight="bold", color=INK, ha="left", va="bottom")

# --- b. sexual imagery in the story -------------------------------------
bars_b1 = ax_b.bar([i - width / 2 for i in x], IMAGERY_SUSPENSION, width,
                   color=GOLD, edgecolor="none", label="Suspension bridge")
bars_b2 = ax_b.bar([i + width / 2 for i in x], IMAGERY_CEDAR, width,
                   color=GREY, edgecolor="none", label="Cedar bridge")
style(ax_b, 3.2, "Sexual imagery score (1 to 5)")
for bar in list(bars_b1) + list(bars_b2):
    ax_b.annotate(f"{bar.get_height():.2f}",
                  (bar.get_x() + bar.get_width() / 2, bar.get_height()),
                  textcoords="offset points", xytext=(0, 6), ha="center",
                  va="bottom", fontsize=12, color=INK,
                  path_effects=[pe.withStroke(linewidth=4, foreground="white")])
ax_b.text(-0.13, 1.02, "b", transform=ax_b.transAxes, fontsize=16,
          fontweight="bold", color=INK, ha="left", va="bottom")

handles, labels = ax_a.get_legend_handles_labels()
fig.legend(handles, labels, loc="upper center", ncol=2, frameon=False,
           fontsize=12.5, bbox_to_anchor=(0.5, 0.965), labelcolor=INK,
           handlelength=1.1, columnspacing=1.8)

fig.subplots_adjust(left=0.07, right=0.985, top=0.86, bottom=0.13, wspace=0.22)
out = ROOT / "assets" / "img" / "fig-bridge-results.png"
fig.savefig(out, dpi=144, facecolor="white")
print(out, fig.get_size_inches() * 144)
