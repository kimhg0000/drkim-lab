#!/usr/bin/env python3
"""Renders the data figures for statistics notes 1-6 as plain matplotlib charts.

    python3 tools/make-stat-figures-01-06.py

No cards, no slide headers, no footers: paper background, one accent, thin axes,
and only the labels a reader needs. Writes 2x PNGs into assets/img/ (2080 px wide,
shown at 1040) and prints the display size of each file for the width/height
attributes in the post HTML.

The two classes in note 4 are built so that the printed M and SD match the prose:
class A M = 70.0, SD = 2.9, every score between 65 and 75; class B M = 70.0,
SD = 22.4, running from 30 to 100.
"""
import json
import math
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.font_manager as fm  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402
from matplotlib.ticker import MultipleLocator  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "img"

for _f in ("newsreader-normal-400.ttf", "newsreader-italic-400.ttf", "inter-normal-400.ttf"):
    fm.fontManager.addfont(str(ROOT / ".fonts" / _f))

PAPER = "#FBFAF7"
INK = "#14130F"
INK2 = "#34312A"
MUTED = "#6B665B"
FAINT = "#8D8779"
SPINE = "#C9C2B2"
GRID = "#E4DDCE"
SAND = "#E6DFCE"
SAND_BAR = "#DCD1B6"
SAND_DEEP = "#D3C6A8"
TEAL = "#256A61"
AMBER = "#E8B511"
AMBER_INK = "#8F6400"
ROSE = "#B85D3B"

plt.rcParams.update(
    {
        "font.family": "Newsreader",
        "font.size": 10,
        "text.color": INK2,
        "axes.labelcolor": INK2,
        "axes.labelsize": 10.5,
        "axes.edgecolor": SPINE,
        "axes.linewidth": 0.8,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "xtick.labelsize": 9.5,
        "ytick.labelsize": 9.5,
        "xtick.major.size": 3,
        "ytick.major.size": 3,
        "xtick.major.width": 0.8,
        "ytick.major.width": 0.8,
        "xtick.major.pad": 5,
        "ytick.major.pad": 5,
        "figure.facecolor": PAPER,
        "axes.facecolor": PAPER,
        "savefig.facecolor": PAPER,
        "legend.frameon": False,
        "legend.fontsize": 9.5,
    }
)

# the class of thirty from note 2: mean exactly 72, lowest 51, highest 94
CLASS30 = np.array(
    [51.0, 56.7, 60.7, 62.7, 64.7, 65.7, 66.7, 67.7, 68.7, 68.7, 69.7, 69.7,
     70.7, 70.7, 70.7, 71.7, 71.7, 72.7, 73.7, 73.7, 74.7, 75.7, 76.7, 77.7,
     78.7, 80.7, 82.7, 84.7, 86.1, 94.0]
)


def fmt_r(r, digits=2):
    if abs(r) < 0.5 * 10 ** -digits:
        return f"{0:.{digits}f}"
    sign = "+" if r > 0 else "\u2212"
    return f"{sign}{abs(r):.{digits}f}"


def frame(ax, left=True, bottom=True, top=False, right=False, grid=None):
    for side, on in (("left", left), ("bottom", bottom), ("top", top), ("right", right)):
        ax.spines[side].set_visible(on)
        ax.spines[side].set_color(SPINE)
    if grid:
        ax.grid(axis=grid, color=GRID, lw=0.7, ls=(0, (2, 3)))
        ax.set_axisbelow(True)


def save(fig, name):
    path = OUT / name
    fig.savefig(path, dpi=200)
    plt.close(fig)
    from PIL import Image

    with Image.open(path) as im:
        w, h = im.size
    print(f"{name}\t{w}x{h}\t(display {w // 2}x{h // 2})")
    return {"file": name, "w": w // 2, "h": h // 2}


# ---------------------------------------------------------------- note 1
def fig_01_histogram():
    values = np.array([1, 2, 3, 4, 5])
    counts = np.array([58, 152, 402, 298, 90])
    mean = (counts * values).sum() / counts.sum()

    fig, ax = plt.subplots(figsize=(10.4, 4.1))
    fig.subplots_adjust(left=0.062, right=0.985, top=0.9, bottom=0.18)
    ax.bar(values, counts, width=0.56, color=SAND_BAR, edgecolor="none", zorder=2)
    ax.set_xticks(values)
    ax.set_xlim(0.45, 5.55)
    ax.set_ylim(0, 460)
    ax.yaxis.set_major_locator(MultipleLocator(100))
    ax.set_xlabel("career anxiety, five-point item (1 = not at all, 5 = very much)")
    ax.set_ylabel("respondents")
    frame(ax, grid="y")

    ax.axvline(mean, color=AMBER_INK, lw=1.1, ls=(0, (5, 3)), zorder=3)
    ax.annotate(f"mean {mean:.2f}", xy=(mean, 440), xytext=(mean + 0.1, 440),
                fontsize=10.1, color=AMBER_INK, va="top", ha="left")
    ax.annotate("n = 1,000", xy=(5.45, 440), fontsize=9.5, color=FAINT,
                va="top", ha="right")
    return save(fig, "fig-stat-01-histogram.png")


# ---------------------------------------------------------------- note 2
def fig_02_class():
    scores = CLASS30
    mean = scores.mean()
    lo, hi = scores.min(), scores.max()

    fig, ax = plt.subplots(figsize=(10.4, 2.35))
    fig.subplots_adjust(left=0.055, right=0.985, top=0.93, bottom=0.27)
    rng = np.random.default_rng(7)
    jitter = rng.normal(0, 0.035, size=scores.size)
    ax.scatter(scores, jitter, s=26, color=TEAL, alpha=0.85, edgecolor="none", zorder=3)

    ax.axvline(mean, color=AMBER_INK, lw=1.1, ls=(0, (5, 3)), zorder=2)
    ax.annotate(f"mean {mean:.1f}", xy=(mean, 0.24), xytext=(mean + 0.8, 0.24),
                fontsize=10.1, color=AMBER_INK, va="center", ha="left")

    y = -0.28
    ax.plot([lo, hi], [y, y], color=INK2, lw=0.9, zorder=2)
    for edge in (lo, hi):
        ax.plot([edge, edge], [y - 0.06, y + 0.06], color=INK2, lw=0.9)
    ax.annotate(f"range {lo:.0f} to {hi:.0f}", xy=(lo - 0.6, y + 0.045),
                fontsize=9.5, color=MUTED, va="bottom", ha="left")

    ax.set_xlim(40, 105)
    ax.set_ylim(-0.45, 0.27)
    ax.set_yticks([])
    ax.set_xlabel("test score")
    ax.xaxis.set_major_locator(MultipleLocator(10))
    frame(ax, left=False, grid="x")
    return save(fig, "fig-stat-02-class.png")


def fig_02_sample_pop():
    scores = CLASS30
    pop_mean, pop_sd = 72.0, 11.0
    m = scores.mean()
    se = scores.std(ddof=1) / math.sqrt(scores.size)
    lo, hi = m - 1.96 * se, m + 1.96 * se

    fig, (ax, ax2) = plt.subplots(
        2, 1, figsize=(10.4, 4.4), gridspec_kw={"height_ratios": [3.1, 1.3], "hspace": 0.1}
    )
    fig.subplots_adjust(left=0.055, right=0.985, top=0.94, bottom=0.15)

    x = np.linspace(30, 116, 400)
    pdf = np.exp(-0.5 * ((x - pop_mean) / pop_sd) ** 2)
    ax.fill_between(x, 0, pdf, color=SAND, lw=0, zorder=1)
    ax.plot(x, pdf, color=SAND_DEEP, lw=1.3, zorder=2)
    ax.axvline(pop_mean, color=INK2, lw=0.9, ls=(0, (2, 3)), zorder=3)
    ax.annotate("the school", xy=(pop_mean, max(pdf) * 0.9), xytext=(pop_mean + 2.5, max(pdf) * 0.9),
                fontsize=10.6, color=INK2, va="center", ha="left")
    ax.annotate("a population nobody measures in full", xy=(pop_mean + 2.5, max(pdf) * 0.8),
                fontsize=9.5, color=FAINT, va="center", ha="left")

    ax.set_xlim(26, 108)
    ax.set_ylim(0, 1.12)
    ax.set_yticks([])
    ax.set_xticks([])
    frame(ax, left=False, bottom=False)

    ax2.set_ylim(-1.4, 1.0)
    ax2.scatter(scores, np.zeros_like(scores), s=24, color=TEAL, alpha=0.85,
                edgecolor="none", zorder=3, clip_on=False)
    ax2.plot([lo, hi], [0.4, 0.4], color=AMBER_INK, lw=1.2, zorder=3)
    for edge in (lo, hi):
        ax2.plot([edge, edge], [0.3, 0.5], color=AMBER_INK, lw=1.2)
    ax2.plot([m], [0.4], marker="o", ms=4.5, color=AMBER_INK, zorder=4)
    ax2.annotate(f"class of 30   mean {m:.1f}   95% CI {lo:.0f} to {hi:.0f}",
                 xy=(lo, -0.35), fontsize=10.1, color=AMBER_INK, va="top", ha="left")
    ax2.set_xlim(26, 108)
    ax2.set_yticks([])
    ax2.set_xlabel("test score")
    ax2.xaxis.set_major_locator(MultipleLocator(10))
    frame(ax2, left=False)
    return save(fig, "fig-stat-02-sample-pop.png")


# ---------------------------------------------------------------- note 3
def fig_03_dinner():
    nine = np.array([26, 27, 28, 29, 30, 30, 32, 34, 34], dtype=float)
    ordinary = np.append(nine, 30.0)          # tenth person's usual order
    platter = np.append(nine, 300.0)
    mean_before, mean_after = ordinary.mean(), platter.mean()

    fig, (axl, axr) = plt.subplots(
        1, 2, figsize=(10.4, 3.1), sharey=True,
        gridspec_kw={"width_ratios": [3.4, 1], "wspace": 0.05},
    )
    fig.subplots_adjust(left=0.235, right=0.985, top=0.9, bottom=0.23)

    rows = [(ordinary, 1.0, "an ordinary Friday"),
            (platter, 0.0, "the Friday with the platter")]
    for vals, y, label in rows:
        axl.scatter(vals[vals < 63], np.full((vals < 63).sum(), y), s=34, color=TEAL,
                    alpha=0.9, edgecolor="none", zorder=3)
        axr.scatter(vals[vals >= 63], np.full((vals >= 63).sum(), y), s=34, color=ROSE,
                    alpha=0.95, edgecolor="none", zorder=3)
        axl.text(-0.035, y, label, transform=axl.get_yaxis_transform(),
                 ha="right", va="center", fontsize=10.1, color=MUTED)

    axl.set_xlim(23, 62)
    axr.set_xlim(287, 313)
    axl.set_ylim(-0.4, 1.35)

    axl.set_yticks([])
    axl.set_xlabel("spend per person, dollars")
    axl.xaxis.set_major_locator(MultipleLocator(10))
    axr.set_xticks([300])
    frame(axl, left=False, grid="x")
    frame(axr, left=False, grid=None)

    axl.axvline(30, color=INK2, lw=0.9, zorder=2)
    axl.axvline(mean_after, color=AMBER_INK, lw=1.1, ls=(0, (5, 3)), zorder=2)

    axl.annotate("mean and median $30", xy=(30.7, 1.26), fontsize=9.7, color=INK2,
                 va="top", ha="left")
    axl.annotate("median still $30", xy=(30.7, 0.24), fontsize=9.7, color=INK2,
                 va="center", ha="left")
    axl.annotate(f"mean ${mean_after:.0f}", xy=(mean_after - 0.6, 0.24), fontsize=9.7,
                 color=AMBER_INK, va="center", ha="right")
    axr.annotate("the platter", xy=(296, 0.24), fontsize=9.5, color=ROSE,
                 va="center", ha="right")

    dx, dy = 0.007, 0.014
    for ax in (axl, axr):
        kw = dict(transform=ax.transAxes, color=SPINE, clip_on=False, lw=0.8)
        ax.plot((1 - dx, 1 + dx), (-dy, dy), **kw)
    return save(fig, "fig-stat-03-dinner-bill.png")


def fig_03_skew():
    fig, axes = plt.subplots(1, 3, figsize=(10.4, 3.3), sharey=True)
    fig.subplots_adjust(left=0.035, right=0.985, top=0.85, bottom=0.27, wspace=0.14)

    t = np.linspace(0, 4.0, 1000)
    u = t / t[-1]

    def skew_shape(a=1.5, b=0.5):
        curve = t ** (a - 1) * np.exp(-t / b)
        return curve / curve.max()

    def marks(curve):
        cdf = np.cumsum(curve)
        cdf = cdf / cdf[-1]
        median = u[np.searchsorted(cdf, 0.5)]
        mean = (u * curve).sum() / curve.sum()
        mode = u[np.argmax(curve)]
        return mode, median, mean

    rshape = skew_shape()
    lshape = skew_shape()[::-1]
    sym = np.exp(-0.5 * ((u - 0.5) / 0.13) ** 2)

    colors = [TEAL, INK2, AMBER_INK]
    styles = ["-", "-", (0, (5, 3))]
    specs = [("right skew", rshape), ("symmetric", sym), ("left skew", lshape)]
    for ax, (title, curve) in zip(axes, specs):
        xs = u if title != "left skew" else u
        ax.fill_between(xs, 0, curve, color=SAND, lw=0)
        ax.plot(xs, curve, color=SAND_DEEP, lw=1.3)
        for mk, col, ls in zip(marks(curve), colors, styles):
            ax.axvline(mk, color=col, lw=1.0, ls=ls)
        ax.set_title(title, fontsize=11.2, color=INK, loc="left", pad=8)
        ax.set_yticks([])
        ax.set_ylim(0, 1.06)
        ax.set_xlim(-0.025, 1.025)
        ax.set_xticks([])
        frame(ax, left=False)

    handles = [
        plt.Line2D([], [], color=TEAL, lw=1.2, label="mode"),
        plt.Line2D([], [], color=INK2, lw=1.2, label="median"),
        plt.Line2D([], [], color=AMBER_INK, lw=1.2, ls=(0, (5, 3)), label="mean"),
    ]
    fig.legend(handles=handles, loc="lower center", ncol=3, handlelength=1.6,
               columnspacing=2.4, bbox_to_anchor=(0.5, 0.04))
    return save(fig, "fig-stat-03-skew.png")


# ---------------------------------------------------------------- note 4
def fig_04_deviation():
    scores = np.array([2.0, 4.0, 6.0, 8.0])
    mean = scores.mean()
    dev = scores - mean

    fig, ax = plt.subplots(figsize=(10.4, 3.8))
    fig.subplots_adjust(left=0.085, right=0.985, top=0.92, bottom=0.18)
    ax.axhline(0, color=INK2, lw=0.9, ls=(0, (2, 3)), zorder=2)
    ax.annotate("mean 5", xy=(1.5, 0), xytext=(1.5, 0.12), fontsize=9.9,
                color=INK2, va="bottom", ha="left")

    for s, d in zip(scores, dev):
        col = TEAL if d > 0 else ROSE
        ax.plot([s, s], [0, d], color=col, lw=1.6, zorder=3)
        ax.scatter([s], [d], s=34, color=col, zorder=4, edgecolor="none")
        sign = "\u2212" if d < 0 else "+"
        ax.annotate(f"{sign}{abs(d):.0f}", xy=(s, d), xytext=(9 if d > 0 else -9, 0),
                    textcoords="offset points", ha="left" if d > 0 else "right",
                    va="center", fontsize=11.2, color=col)

    ax.set_xlim(1.4, 8.6)
    ax.set_ylim(-3.8, 3.9)
    ax.set_xticks(scores)
    ax.set_xticklabels(["2", "4", "6", "8"])
    ax.set_xlabel("score")
    ax.set_ylabel("deviation from the mean")
    ax.yaxis.set_major_locator(MultipleLocator(1))
    frame(ax, grid="y")
    ax.annotate("the four deviations add to 0", xy=(8.45, -3.3), fontsize=9.9,
                color=MUTED, ha="right", va="bottom")
    return save(fig, "fig-stat-04-deviation.png")


def fig_04_same_mean():
    a = np.array(
        [72.1, 67.1, 65.3, 65.0, 68.9, 73.7, 70.1, 71.5, 73.1, 67.4, 75.0, 67.4,
         71.1, 75.0, 69.7, 70.3, 68.5, 71.0, 65.0, 68.1, 75.0, 70.6, 69.3, 71.1,
         71.2, 70.5, 71.7, 65.0, 71.8, 68.0]
    )
    a = a + (70.0 - a.mean())
    b = np.array(
        [30.0, 100.0, 51.9, 51.2, 50.6, 50.2, 49.9, 49.6, 49.4, 49.3, 49.2, 49.2,
         49.1, 48.9, 48.6, 48.1, 88.8, 89.5, 90.1, 90.5, 90.8, 91.1, 91.3, 91.4,
         91.5, 91.5, 91.6, 91.8, 92.1, 92.6]
    )

    fig, ax = plt.subplots(figsize=(10.4, 3.9))
    fig.subplots_adjust(left=0.115, right=0.985, top=0.9, bottom=0.18)
    ax.axvline(70, color=AMBER_INK, lw=1.1, ls=(0, (5, 3)), zorder=2)
    rng = np.random.default_rng(3)
    for vals, y, name, col in ((a, 1.0, "class A", TEAL), (b, 0.0, "class B", ROSE)):
        jitter = rng.normal(0, 0.04, size=vals.size)
        ax.scatter(vals, y + jitter, s=24, color=col, alpha=0.85, edgecolor="none", zorder=3)
        sd = vals.std(ddof=1)
        yy = y - 0.34
        ax.plot([70 - sd, 70 + sd], [yy, yy], color=col, lw=2.4, solid_capstyle="butt", zorder=3)
        for edge in (70 - sd, 70 + sd):
            ax.plot([edge, edge], [yy - 0.05, yy + 0.05], color=col, lw=0.9)
        ax.annotate(f"{name}    M = 70.0    SD = {sd:.1f}", xy=(27, y + 0.17), fontsize=10.1,
                    color=INK2, va="bottom", ha="left")

    ax.annotate("the same mean in both classes", xy=(70, 1.5), xytext=(71.4, 1.5),
                fontsize=9.9, color=AMBER_INK, va="top", ha="left")
    ax.set_xlim(26, 108)
    ax.set_ylim(-0.62, 1.62)
    ax.set_yticks([])
    ax.set_xlabel("test score")
    ax.xaxis.set_major_locator(MultipleLocator(10))
    frame(ax, left=False, grid="x")
    return save(fig, "fig-stat-04-same-mean.png")


# ---------------------------------------------------------------- note 5
def fig_05_normal_bands():
    x = np.linspace(-3.95, 3.95, 900)
    y = np.exp(-0.5 * x**2) / math.sqrt(2 * math.pi)
    peak = y.max()

    fig, ax = plt.subplots(figsize=(10.4, 4.2))
    fig.subplots_adjust(left=0.035, right=0.985, top=0.94, bottom=0.17)

    ax.fill_between(x, 0, y, color="#EFE9DC", lw=0)
    for lo, hi, col in ((-2, 2, SAND), (-1, 1, SAND_DEEP)):
        m = (x >= lo) & (x <= hi)
        ax.fill_between(x[m], 0, y[m], color=col, lw=0)
    ax.plot(x, y, color=INK2, lw=1.4)
    for edge in (-3, -2, -1, 1, 2, 3):
        ax.axvline(edge, color="#B9B1A0", lw=0.8, ls=(0, (3, 3)), zorder=1)

    def span(width, level, label):
        ax.annotate("", xy=(-width, level), xytext=(width, level),
                    arrowprops=dict(arrowstyle="<|-|>", color=MUTED, lw=0.8,
                                    shrinkA=0, shrinkB=0))
        ax.text(0, level, label, ha="center", va="center", fontsize=11.2, color=INK,
                bbox=dict(facecolor=PAPER, edgecolor="none", pad=2.5))

    span(1, peak * 1.06, "68.3%")
    span(2, peak * 1.17, "95.4%")
    span(3, peak * 1.28, "99.7%")

    ax.set_xlim(-3.95, 3.95)
    ax.set_ylim(0, peak * 1.38)
    ax.set_yticks([])
    ax.set_xticks([-3, -2, -1, 0, 1, 2, 3])
    ax.set_xticklabels(["−3 SD", "−2 SD", "−1 SD", "mean", "+1 SD", "+2 SD", "+3 SD"])
    ax.set_xlabel("distance from the mean, in standard deviations")
    frame(ax, left=False)
    return save(fig, "fig-stat-05-normal-bands.png")


def fig_05_z_compare():
    fig, axes = plt.subplots(1, 2, figsize=(10.4, 4.1), sharey=True)
    fig.subplots_adjust(left=0.035, right=0.985, top=0.88, bottom=0.19, wspace=0.1)

    cases = [("history", 70, 10, 80, 35, 108), ("chemistry", 60, 5, 70, 40, 82)]
    for ax, (subject, mu, sd, score, x0, x1) in zip(axes, cases):
        x = np.linspace(x0, x1, 500)
        y = np.exp(-0.5 * ((x - mu) / sd) ** 2)
        ax.fill_between(x, 0, y, color=SAND, lw=0)
        m = x >= score
        ax.fill_between(x[m], 0, y[m], color=AMBER, alpha=0.32, lw=0)
        ax.plot(x, y, color=INK2, lw=1.4)
        ax.axvline(mu, color=INK2, lw=0.8, ls=(0, (2, 3)))
        ax.axvline(score, color=AMBER_INK, lw=1.2)

        z = (score - mu) / sd
        tail = (1 - 0.5 * (1 + math.erf(abs(z) / math.sqrt(2)))) * 100
        ax.annotate(f"score {score}\nz = {z:+.2f}\ntop {tail:.1f}%", xy=(score + 4, 0.86),
                    fontsize=10.1, color=AMBER_INK, va="top", ha="left", linespacing=1.4)
        ax.annotate(f"mean {mu}  (SD {sd})", xy=(mu - 1.0, 0.16), fontsize=9.5,
                    color=MUTED, va="bottom", ha="right")
        ax.set_title(subject, fontsize=11.2, color=INK, loc="left", pad=8)
        ax.set_xlim(x0, x1)
        ax.set_ylim(0, 1.06)
        ax.set_yticks([])
        ax.set_xlabel("score")
        frame(ax, left=False)
    return save(fig, "fig-stat-05-z-compare.png")


# ---------------------------------------------------------------- note 6
def fig_06_scatter():
    rng = np.random.default_rng(21)
    n = 60

    def cloud(rho):
        xs = rng.multivariate_normal([0, 0], [[1, rho], [rho, 1]], size=n)
        return xs[:, 0], xs[:, 1]

    pos = cloud(0.82)
    neg = cloud(-0.74)
    ux = np.linspace(-2.2, 2.2, n)
    uy = ux**2 + rng.normal(0, 0.5, n)
    eps = rng.normal(0, 0.5, n)
    eps = eps - (eps @ ux) / (ux @ ux) * ux          # noise with no linear trend
    uy = ux**2 + eps

    fig, axes = plt.subplots(1, 3, figsize=(10.4, 3.7))
    fig.subplots_adjust(left=0.055, right=0.985, top=0.85, bottom=0.17, wspace=0.18)

    panels = [("positive", pos, TEAL, True),
              ("negative", neg, ROSE, True),
              ("curved, r near zero", (ux, uy), INK2, False)]
    for ax, (title, (x, y), col, straight) in zip(axes, panels):
        r = np.corrcoef(x, y)[0, 1]
        ax.scatter(x, y, s=20, color=col, alpha=0.8, edgecolor="none", zorder=3)
        if straight:
            b = np.polyfit(x, y, 1)
            xx = np.linspace(x.min(), x.max(), 10)
            ax.plot(xx, np.polyval(b, xx), color=AMBER_INK, lw=1.2, zorder=4)
        ax.set_title(title, fontsize=10.6, color=INK, loc="left", pad=8)
        ax.annotate(f"r = {fmt_r(r)}", xy=(0.03, 0.95), xycoords="axes fraction",
                    fontsize=11.8, color=INK, va="top",
                    bbox=dict(facecolor=PAPER, edgecolor="none", pad=2.5))
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_xlabel("variable X")
        ax.set_ylabel("variable Y" if ax is axes[0] else "")
        frame(ax, left=(ax is axes[0]), bottom=True)
    return save(fig, "fig-stat-06-scatter.png")


def fig_06_confounder():
    rng = np.random.default_rng(5)
    days = np.arange(365)
    temp = 17 + 12 * np.sin((days - 110) / 365 * 2 * np.pi) + rng.normal(0, 2.2, 365)
    ice = 20 + 6.4 * temp + rng.normal(0, 14, 365)
    drown = 0.6 + 0.30 * temp + rng.normal(0, 1.15, 365)

    r_raw = np.corrcoef(ice, drown)[0, 1]
    ice_res = ice - np.polyval(np.polyfit(temp, ice, 1), temp)
    drown_res = drown - np.polyval(np.polyfit(temp, drown, 1), temp)
    r_par = np.corrcoef(ice_res, drown_res)[0, 1]

    cmap = LinearSegmentedColormap.from_list("temp", ["#E9E2D2", "#D9A93F", "#8F6400", "#5A3E00"])

    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.2))
    fig.subplots_adjust(left=0.065, right=0.985, top=0.88, bottom=0.19, wspace=0.30)

    sc = ax.scatter(ice, drown, c=temp, cmap=cmap, s=16, lw=0, alpha=0.85, zorder=3)
    b = np.polyfit(ice, drown, 1)
    xx = np.linspace(ice.min(), ice.max(), 10)
    ax.plot(xx, np.polyval(b, xx), color=AMBER_INK, lw=1.2, zorder=4)
    ax.set_title("all 365 days, coloured by temperature", fontsize=10.6, color=INK, loc="left", pad=8)
    ax.annotate(f"r = {fmt_r(r_raw)}", xy=(0.04, 0.95), xycoords="axes fraction",
                fontsize=11.8, color=INK, va="top",
                bbox=dict(facecolor=PAPER, edgecolor="none", pad=2.5))
    ax.set_xlabel("ice cream sales, a day")
    ax.set_ylabel("drownings, a day")
    frame(ax, grid="both")

    cb = fig.colorbar(sc, ax=ax, fraction=0.032, pad=0.02, aspect=16)
    cb.outline.set_visible(False)
    cb.ax.tick_params(labelsize=8.5, colors=MUTED, length=2, width=0.7)
    cb.set_label("°C", fontsize=9, color=MUTED, labelpad=4)

    ax2.scatter(ice_res, drown_res, s=16, color=TEAL, lw=0, alpha=0.55, zorder=3)
    ax2.axhline(0, color="#B9B1A0", lw=0.8, ls=(0, (2, 3)))
    ax2.axvline(0, color="#B9B1A0", lw=0.8, ls=(0, (2, 3)))
    ax2.set_title("the same days, temperature held constant", fontsize=10.6, color=INK,
                  loc="left", pad=8)
    ax2.annotate(f"r = {fmt_r(r_par)}", xy=(0.04, 0.95), xycoords="axes fraction",
                 fontsize=11.8, color=INK, va="top",
                 bbox=dict(facecolor=PAPER, edgecolor="none", pad=2.5))
    ax2.set_xlabel("ice cream, residual")
    ax2.set_ylabel("drownings, residual")
    frame(ax2, grid="both")
    return save(fig, "fig-stat-06-confounder.png")


if __name__ == "__main__":
    sizes = []
    for fn in (
        fig_01_histogram,
        fig_02_class,
        fig_02_sample_pop,
        fig_03_dinner,
        fig_03_skew,
        fig_04_deviation,
        fig_04_same_mean,
        fig_05_normal_bands,
        fig_05_z_compare,
        fig_06_scatter,
        fig_06_confounder,
    ):
        sizes.append(fn())
    (ROOT / ".render" / "stat-01-06-sizes.json").write_text(json.dumps(sizes, indent=1))
