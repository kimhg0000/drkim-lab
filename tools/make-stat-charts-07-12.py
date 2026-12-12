#!/usr/bin/env python3
"""Draws the statistics figures for posts 07-12 with matplotlib.

    python3 tools/make-stat-charts-07-12.py

Journal-style plots only: paper background, one ink colour for data, one brass
accent for the region that matters, no boxes, no cards, no slide titles. The
caption lives in the markdown, so nothing here repeats it.

Needs matplotlib and numpy (numpy is already in requirements.txt; matplotlib is
a tools-only dependency). The fonts are the site's own Newsreader and Inter,
converted from assets/fonts/*.woff2 into .fonts/*.ttf (gitignored) on first run.

Writes 1040-px-wide PNGs into assets/img/.
"""
import math
import pathlib
import subprocess
import sys

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patheffects as pe
from matplotlib import font_manager as fm
from matplotlib.ticker import FuncFormatter

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONTS_WOFF = ROOT / "assets" / "fonts"
FONTS_TTF = ROOT / ".fonts"
OUT = ROOT / "assets" / "img"

DPI = 200
W = 5.2                      # inches -> 1040 px at 200 dpi

# palette, taken from assets/css/site.css
PAPER = "#FFFFFF"
INK = "#14130F"
INK2 = "#34312A"
MUTED = "#6B665B"
FAINT = "#9C9484"
RULE = "#CDC7B8"
GRID = "#ECE7DC"
TEAL = "#256A61"
TEAL_MID = "#6E9A93"
AMBER = "#C8920E"
AMBER_SOFT = "#E8B511"
RUST = "#B4533A"
RUST_SOFT = "#C08170"
GHOST = "#BEB7A6"

HALO = [pe.withStroke(linewidth=2.4, foreground=PAPER)]


# --------------------------------------------------------------------- fonts
def normalise_family(path):
    """The woff2 files name the family "Newsreader 16pt"; matplotlib wants the
    plain name, so rewrite it once and save."""
    from fontTools.ttLib import TTFont

    font = TTFont(str(path))
    families = {n.toUnicode() for n in font["name"].names if n.nameID == 1}
    if families == {"Newsreader 16pt"}:
        italic = path.name.startswith("newsreader-italic")
        full = "Newsreader Italic" if italic else "Newsreader"
        for record in font["name"].names:
            if record.nameID == 1:
                record.string = full
            elif record.nameID == 4:
                record.string = full
            elif record.nameID == 16:
                record.string = "Newsreader"
        font.flavor = None
        font.save(str(path))


def ensure_fonts():
    """woff2 -> ttf, once, into .fonts/ (gitignored so no binaries in the repo)."""
    FONTS_TTF.mkdir(exist_ok=True)
    pairs = {
        "newsreader-normal-400.woff2": "newsreader-normal-400.ttf",
        "newsreader-italic-400.woff2": "newsreader-italic-400.ttf",
        "inter-normal-400.woff2": "inter-normal-400.ttf",
    }
    for src, dst in pairs.items():
        target = FONTS_TTF / dst
        if not target.exists():
            script = (
                "from fontTools.ttLib import TTFont;"
                f"f=TTFont({str(FONTS_WOFF / src)!r});f.flavor=None;"
                f"f.save({str(target)!r})"
            )
            subprocess.run([sys.executable, "-c", script], check=True)
        normalise_family(target)
        fm.fontManager.addfont(str(target))


ensure_fonts()
plt.rcParams.update(
    {
        "font.family": "sans-serif",
        "font.sans-serif": ["Inter", "DejaVu Sans"],
        "font.serif": ["Newsreader", "Georgia", "DejaVu Serif"],
        "font.size": 6.8,
        "text.color": INK2,
        "axes.labelcolor": MUTED,
        "axes.labelsize": 7.0,
        "axes.edgecolor": RULE,
        "axes.linewidth": 0.8,
        "axes.facecolor": PAPER,
        "axes.grid": False,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "xtick.labelsize": 6.3,
        "ytick.labelsize": 6.3,
        "xtick.major.size": 2.2,
        "ytick.major.size": 2.2,
        "xtick.major.width": 0.7,
        "ytick.major.width": 0.7,
        "figure.facecolor": PAPER,
        "savefig.facecolor": PAPER,
        "legend.frameon": False,
        "legend.fontsize": 6.3,
        "mathtext.fontset": "custom",
        "mathtext.rm": "Newsreader",
        "mathtext.it": "Newsreader:italic",
        "mathtext.bf": "Newsreader",
        "mathtext.cal": "Newsreader",
        "mathtext.sf": "Inter",
        "mathtext.tt": "Inter",
        "mathtext.fallback": "cm",
    }
)


# ------------------------------------------------------------------- helpers
def clean(ax, grid="y"):
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(RULE)
    if grid:
        ax.grid(axis=grid, color=GRID, linewidth=0.55, zorder=0)
        ax.set_axisbelow(True)


def quote(ax, x, y, text, ha="left", va="bottom", size=6.9, color=INK2,
          style="italic", transform=None, halo=True, rotation=0):
    """A margin note in the serif face, the way a journal figure is labelled."""
    ax.text(x, y, text, ha=ha, va=va, fontsize=size, color=color,
            fontfamily="serif", fontstyle=style, zorder=8, rotation=rotation,
            path_effects=HALO if halo else None,
            transform=transform if transform is not None else ax.transData)


def save(fig, name):
    path = OUT / name
    fig.savefig(path, dpi=DPI, facecolor=PAPER)
    plt.close(fig)
    from PIL import Image
    w, h = Image.open(path).size
    print(f"  {name}  {w}x{h}")


def norm_pdf(x):
    return np.exp(-0.5 * x ** 2) / math.sqrt(2 * math.pi)


def t_pdf(x, df):
    c = math.gamma((df + 1) / 2) / (math.sqrt(df * math.pi) * math.gamma(df / 2))
    return c * (1 + x ** 2 / df) ** (-(df + 1) / 2)


def f_pdf(x, d1, d2):
    out = np.zeros_like(np.asarray(x, dtype=float))
    m = x > 0
    xm = np.asarray(x)[m]
    log_c = (d1 / 2) * math.log(d1 / d2) - (
        math.lgamma(d1 / 2) + math.lgamma(d2 / 2) - math.lgamma((d1 + d2) / 2)
    )
    out[m] = np.exp(
        log_c + (d1 / 2 - 1) * np.log(xm) - ((d1 + d2) / 2) * np.log1p(d1 / d2 * xm)
    )
    return out


def binom_pmf(n, p):
    return np.array([math.comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n + 1)])


def upper_tail(x, df):
    """Two-tailed p for a t statistic, on a grid (numeric, no scipy)."""
    grid = np.linspace(0, 30, 24000)
    dens = t_pdf(grid, df)
    cum = np.concatenate([[0.0], np.cumsum((dens[1:] + dens[:-1]) / 2 * np.diff(grid))])
    return np.interp(x, grid, 1 - cum)


def upper_tail_f(x, d1, d2):
    """Upper-tail p for an F statistic, on a grid (numeric, no scipy)."""
    grid = np.linspace(0.0005, 400, 120000)
    dens = f_pdf(grid, d1, d2)
    cum = np.concatenate([[0.0], np.cumsum((dens[1:] + dens[:-1]) / 2 * np.diff(grid))])
    return np.interp(x, grid, 1 - cum)


def pct(value, _pos=None):
    return f"{value:g}%"


# --------------------------------------------------------------- post 07
def fig_07_null_and_alpha():
    """The null distribution, the 5 percent it gives away, and one observed t."""
    df, tcrit, t_obs = 48, 2.0106, 2.31
    fig, ax = plt.subplots(figsize=(W, 2.70))
    fig.subplots_adjust(left=0.045, right=0.985, top=0.90, bottom=0.20)

    x = np.linspace(-4.3, 4.3, 1200)
    y = t_pdf(x, df)
    ax.plot(x, y, color=TEAL, lw=1.5, zorder=4)

    for sgn in (-1, 1):
        m = (x * sgn) >= tcrit
        ax.fill_between(x[m], 0, y[m], color=AMBER_SOFT, alpha=0.42, lw=0, zorder=2)
        ax.plot([sgn * tcrit] * 2, [0, t_pdf(np.array([tcrit]), df)[0]],
                color=AMBER, lw=0.8, ls=(0, (2.5, 2)), zorder=3)

    ax.plot([t_obs, t_obs], [0, t_pdf(np.array([t_obs]), df)[0]],
            color=RUST, lw=1.0, ls=(0, (1.6, 1.6)), zorder=6)
    ax.plot(t_obs, t_pdf(np.array([t_obs]), df)[0], "o", ms=3.6, color=RUST,
            mec=PAPER, mew=0.8, zorder=7)
    quote(ax, t_obs + 0.22, 0.205, "observed  t(48) = 2.31", color=RUST, size=6.9)
    quote(ax, t_obs + 0.22, 0.170, "p = .026", color=RUST, size=6.9)

    quote(ax, -3.15, 0.014, "2.5%", color=AMBER, ha="center", size=6.4)
    quote(ax, 3.55, 0.014, "2.5%", color=AMBER, ha="center", size=6.4)
    quote(ax, -tcrit - 0.08, 0.042, "\u22122.01", color=AMBER, ha="right",
          style="normal", size=6.2)
    quote(ax, tcrit + 0.08, 0.042, "+2.01", color=AMBER, ha="left",
          style="normal", size=6.2)

    ax.set_xlim(-4.3, 4.3)
    ax.set_ylim(0, 0.42)
    ax.set_xticks([-4, -3, -2, -1, 0, 1, 2, 3, 4])
    ax.set_yticks([])
    ax.set_xlabel("t: the gap measured in standard errors, under $H_0$", labelpad=9)
    clean(ax, grid=None)
    save(fig, "fig-stat-07-null-and-alpha.png")


# --------------------------------------------------------------- post 08
def fig_08_coin_tail():
    n, p = 10, 0.5
    k = np.arange(n + 1)
    pmf = binom_pmf(n, p)
    fig, ax = plt.subplots(figsize=(W, 2.55))
    fig.subplots_adjust(left=0.115, right=0.98, top=0.90, bottom=0.19)

    colors = [TEAL_MID if v < 9 else AMBER_SOFT for v in k]
    ax.bar(k, pmf * 100, width=0.74, color=colors,
           edgecolor=[TEAL if v < 9 else AMBER for v in k], linewidth=0.7, zorder=3)

    tail = pmf[9:].sum() * 100
    quote(ax, 10.55, 9.4, "nine or ten heads", color=RUST, size=6.9, ha="right")
    quote(ax, 10.55, 6.4, f"11 of 1,024 runs $\\approx$ {tail:.1f}%", color=RUST,
          size=6.9, ha="right")
    ax.plot([9.55, 9.55], [5.4, 1.7], color=RUST, lw=0.7, zorder=6)

    ax.set_xlim(-0.7, 10.7)
    ax.set_ylim(0, 31)
    ax.set_xticks(k)
    ax.set_yticks([0, 10, 20, 30])
    ax.yaxis.set_major_formatter(FuncFormatter(pct))
    ax.set_xlabel("heads in ten flips of a fair coin", labelpad=8)
    ax.set_ylabel("chance of exactly this many", labelpad=6)
    clean(ax)
    save(fig, "fig-stat-08-coin-tail.png")


def fig_08_threshold():
    """Where the .05 line sits: the tail it marks and one result at p = .03."""
    fig, ax = plt.subplots(figsize=(W, 2.42))
    fig.subplots_adjust(left=0.045, right=0.985, top=0.90, bottom=0.20)

    x = np.linspace(-4.2, 4.2, 1200)
    y = norm_pdf(x)
    zc, z_obs = 1.95996, 2.1701          # two-tailed .05, and p = .03
    for sgn in (-1, 1):
        m = (x * sgn) >= zc
        ax.fill_between(x[m], 0, y[m], color=AMBER_SOFT, alpha=0.40, lw=0, zorder=2)
    m = x >= z_obs
    ax.fill_between(x[m], 0, y[m], color=AMBER_SOFT, alpha=0.55,
                    hatch="////", edgecolor=AMBER, lw=0, zorder=3)
    ax.plot(x, y, color=TEAL, lw=1.4, zorder=5)
    for sgn in (-1, 1):
        ax.plot([sgn * zc] * 2, [0, norm_pdf(np.array([zc]))[0]],
                color=AMBER, lw=0.9, ls=(0, (2.5, 2)), zorder=4)

    quote(ax, 2.62, 0.268, "one result, p = .03", color=RUST, size=6.9)
    ax.annotate("", xy=(z_obs + 0.03, 0.055), xytext=(2.58, 0.255),
                arrowprops=dict(arrowstyle="-", color=RUST, lw=0.7), zorder=6)

    quote(ax, -3.45, 0.014, "2.5%", color=AMBER, ha="center", size=6.4)
    quote(ax, 3.60, 0.014, "2.5%", color=AMBER, ha="center", size=6.4)
    quote(ax, zc - 0.08, 0.150, "\u00b11.96", color=MUTED, style="normal", size=6.3,
          ha="right")
    quote(ax, -4.05, 0.385, "$\\alpha$ = .05, two tailed", color=AMBER,
          style="normal", size=6.4)

    ax.set_xlim(-4.2, 4.2)
    ax.set_ylim(0, 0.44)
    ax.set_xticks([-4, -3, -2, -1, 0, 1, 2, 3, 4])
    ax.set_yticks([])
    ax.set_xlabel("z: the result as a distance from the null", labelpad=9)
    clean(ax, grid=None)
    save(fig, "fig-stat-08-threshold.png")


# --------------------------------------------------------------- post 09
def fig_09_signal_noise():
    fig, axes = plt.subplots(1, 2, figsize=(W, 2.45), sharey=True)
    fig.subplots_adjust(left=0.035, right=0.985, top=0.80, bottom=0.21, wspace=0.12)
    panels = [
        ("tight data", 4.4, "t(48) = 4.02", "p < .001", TEAL, 0.30),
        ("wide data", 14.4, "t(48) = 1.23", "p = .225", RUST, 0.22),
    ]
    for ax, (label, sd, tstat, pval, colour, fill_alpha) in zip(axes, panels):
        x = np.linspace(34, 118, 900)
        dens = np.exp(-0.5 * ((x - 73.0) / sd) ** 2) / (sd * math.sqrt(2 * math.pi))
        dens2 = np.exp(-0.5 * ((x - 78.0) / sd) ** 2) / (sd * math.sqrt(2 * math.pi))
        ax.fill_between(x, 0, dens, color=TEAL_MID if colour is TEAL else GHOST,
                        alpha=fill_alpha, lw=0, zorder=2)
        ax.fill_between(x, 0, dens2, color=TEAL_MID if colour is TEAL else GHOST,
                        alpha=fill_alpha * 0.7, lw=0, zorder=3)
        for mean in (73.0, 78.0):
            h = math.exp(-0.5 * ((mean - mean) / sd) ** 2) / (sd * math.sqrt(2 * math.pi))
            ax.plot([mean, mean], [0, h], color=INK2, lw=0.7, ls=(0, (2, 2)), zorder=5)

        ax.plot([73, 78], [0.006, 0.006], color=INK2, lw=0.8, zorder=7)
        for edge in (73, 78):
            ax.plot([edge, edge], [0.0032, 0.0088], color=INK2, lw=0.8, zorder=7)
        quote(ax, 79.2, 0.0044, "5 points", ha="left", va="center", color=INK2,
              size=6.3, style="normal")
        quote(ax, 40, 0.088, tstat, color=colour, size=7.3, style="normal")
        quote(ax, 40, 0.0735, pval, color=MUTED, size=6.4, style="normal")
        ax.set_title(label, fontfamily="serif", fontstyle="italic", fontsize=7.4,
                     color=MUTED, pad=5)
        ax.set_xlim(34, 118)
        ax.set_ylim(0, 0.122)
        ax.set_xticks([40, 60, 80, 100])
        ax.set_yticks([])
        clean(ax, grid=None)
    axes[0].set_xlabel("score", labelpad=6)
    save(fig, "fig-stat-09-signal-noise.png")


def paired_depression(n=24, m1=70.1, sd1=11.4, m2=64.2, sd2=10.8, r=0.66, seed=11):
    """Twenty-four pairs whose moments are the ones quoted in the post:
    pre 70.1 (11.4), post 64.2 (10.8), mean change 5.9, SD of change 9.2."""
    rng = np.random.default_rng(seed)
    z1 = rng.normal(size=n)
    z1 = (z1 - z1.mean()) / z1.std(ddof=1)
    z2 = rng.normal(size=n)
    z2 = (z2 - z2.mean()) / z2.std(ddof=1)
    z2 = z2 - (z2 @ z1) / (z1 @ z1) * z1
    z2 = (z2 - z2.mean()) / z2.std(ddof=1)
    pre = m1 + sd1 * z1
    post = m2 + sd2 * (r * z1 + math.sqrt(1 - r ** 2) * z2)
    return pre, post


def fig_09_paired():
    pre, post = paired_depression()
    fig, ax = plt.subplots(figsize=(W, 2.75))
    fig.subplots_adjust(left=0.075, right=0.815, top=0.90, bottom=0.19)

    for a, b in zip(pre, post):
        up = b > a
        ax.plot([0, 1], [a, b], color=RUST_SOFT if up else GHOST,
                lw=0.9 if up else 0.7, alpha=0.85 if up else 0.75, zorder=3)
    ax.plot([0, 1], [pre.mean(), post.mean()], color=TEAL, lw=2.2, zorder=6)
    for x, y in ((0, pre.mean()), (1, post.mean())):
        ax.plot(x, y, "o", ms=4.0, color=TEAL, zorder=7, mec=PAPER, mew=0.8)

    quote(ax, -0.05, pre.mean(), f"M = {pre.mean():.1f}", color=TEAL, ha="right",
          va="center", size=6.6, style="normal")
    quote(ax, 1.05, post.mean(), f"M = {post.mean():.1f}", color=TEAL, ha="left",
          va="center", size=6.6, style="normal")
    quote(ax, 1.06, 55.4, "mean change", color=TEAL, ha="left", size=6.5)
    quote(ax, 1.06, 52.4, "5.9 points", color=TEAL, ha="left", size=6.5)

    ax.set_xlim(-0.20, 1.62)
    ax.set_ylim(44, 86)
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["pre-test", "post-test"])
    ax.set_xlabel("the same 24 participants, measured twice", labelpad=7)
    ax.set_ylabel("depression score")
    ax.set_yticks([50, 60, 70, 80])
    clean(ax)
    save(fig, "fig-stat-09-paired-slopegraph.png")


# --------------------------------------------------------------- post 10
def fig_10_family_wise():
    fig, ax = plt.subplots(figsize=(W, 2.45))
    fig.subplots_adjust(left=0.142, right=0.975, top=0.90, bottom=0.20)

    kk = np.linspace(1, 10, 400)
    ax.plot(kk, (1 - 0.95 ** kk) * 100, color=TEAL, lw=1.5, zorder=4)
    marks = [(1, 5.0, "one test: 5.0%", 0.20, -3.6, "left"),
             (3, 14.3, "three groups: 14.3%", 0.22, -3.9, "left"),
             (6, 26.5, "four groups: 26.5%", 0.22, -3.9, "left"),
             (10, 40.1, "five groups: 40.1%", -0.22, 2.4, "right")]
    for kx, val, label, dx, dy, ha in marks:
        ax.plot(kx, val, "o", ms=4.2, color=TEAL, mec=PAPER, mew=0.9, zorder=6)
        quote(ax, kx + dx, val + dy, label, size=6.4, color=TEAL, style="normal", ha=ha)

    ax.axhline(5, color=MUTED, lw=0.7, ls=(0, (2.5, 2)), zorder=2)
    quote(ax, 10.15, 9.2, "the 5 percent each test promised", color=MUTED, size=6.2,
          ha="right", style="normal")

    ax.set_xlim(0.75, 10.3)
    ax.set_ylim(0, 47)
    ax.set_xticks([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    ax.set_yticks([0, 10, 20, 30, 40])
    ax.yaxis.set_major_formatter(FuncFormatter(pct))
    ax.set_xlabel("number of pairwise tests on the same data", labelpad=7)
    ax.set_ylabel("chance of at least one\nfalse positive", labelpad=5)
    clean(ax)
    save(fig, "fig-stat-10-family-wise-error.png")


def fig_10_f_ratio():
    fig, axes = plt.subplots(1, 2, figsize=(W, 2.42),
                             gridspec_kw={"width_ratios": [1.0, 1.3]})
    fig.subplots_adjust(left=0.095, right=0.98, top=0.88, bottom=0.21, wspace=0.28)

    # left: three means and the spread inside each group
    ax = axes[0]
    means = [70.9, 74.6, 77.1]
    grand = 74.2
    within_sd = 6.0
    for i, m in enumerate(means):
        ax.plot([i, i], [m - within_sd, m + within_sd], color=TEAL_MID, lw=1.1,
                solid_capstyle="round", zorder=4)
        for cap in (-1, 1):
            ax.plot([i - 0.13, i + 0.13], [m + cap * within_sd] * 2,
                    color=TEAL_MID, lw=1.1, zorder=4)
        ax.plot(i, m, "o", ms=4.6, color=TEAL, mec=PAPER, mew=0.9, zorder=6)
    ax.axhline(grand, color=MUTED, lw=0.8, ls=(0, (2.5, 2)), zorder=2)
    quote(ax, -0.52, grand + 1.3, "grand mean 74.2", color=MUTED, size=6.0,
          style="normal")
    quote(ax, 1.0, 60.8, "within-group spread", ha="center", color=TEAL_MID, size=6.2)
    ax.set_xlim(-0.58, 2.5)
    ax.set_ylim(58, 88)
    ax.set_xticks([0, 1, 2])
    ax.set_xticklabels(["A", "B", "C"])
    ax.set_yticks([60, 70, 80])
    ax.set_xlabel("three versions of the strategy", labelpad=6)
    ax.set_ylabel("achievement score", labelpad=4)
    clean(ax)

    # right: F(2, 87), cropped so the tail carries the detail
    ax = axes[1]
    x = np.linspace(0.0005, 9, 1200)
    y = f_pdf(x, 2, 87)
    ax.plot(x, y, color=TEAL, lw=1.4, zorder=5)
    crit, obs = 3.10, 5.375
    m = x >= crit
    ax.fill_between(x[m], 0, y[m], color=AMBER_SOFT, alpha=0.35, lw=0, zorder=2)
    m = x >= obs
    ax.fill_between(x[m], 0, y[m], color=AMBER_SOFT, alpha=0.55,
                    hatch="////", edgecolor=AMBER, lw=0, zorder=3)
    ax.plot([crit, crit], [0, f_pdf(np.array([crit]), 2, 87)[0]], color=AMBER, lw=0.9,
            ls=(0, (2.5, 2)), zorder=4)
    ax.plot([obs, obs], [0, f_pdf(np.array([obs]), 2, 87)[0]], color=RUST, lw=1.0, zorder=6)
    ax.plot([obs], [f_pdf(np.array([obs]), 2, 87)[0]], "o", ms=3.6, color=RUST,
            mec=PAPER, mew=0.8, zorder=7)
    quote(ax, 0.18, 0.064, "the density starts at 1 at zero, off this scale", color=FAINT,
          size=6.0)
    quote(ax, crit - 0.14, 0.030, "3.10", color=AMBER, ha="right", size=6.2, style="normal")
    quote(ax, obs + 0.22, 0.026, "F = 5.38", color=RUST, size=6.4, style="normal")
    quote(ax, obs + 0.22, 0.014, "p = .006", color=RUST, size=6.4, style="normal")
    ax.set_xlim(0, 9)
    ax.set_ylim(0, 0.072)
    ax.set_xticks([0, 2, 4, 6, 8])
    ax.set_yticks([])
    ax.set_xlabel("F(2, 87)", labelpad=6)
    clean(ax, grid=None)
    save(fig, "fig-stat-10-f-ratio.png")


# --------------------------------------------------------------- post 11
def fig_11_t_squared_is_f():
    """The same p value read off two statistics: two tailed t and upper-tail F."""
    fig, axes = plt.subplots(1, 2, figsize=(W, 2.45), sharey=True)
    fig.subplots_adjust(left=0.085, right=0.985, top=0.83, bottom=0.235, wspace=0.16)

    # left: t(62), two tailed p
    ax = axes[0]
    xt = np.linspace(0, 6.2, 1200)
    p_t = upper_tail(xt, 62)
    ax.plot(xt, p_t, color=TEAL, lw=1.4, zorder=5)
    crit_t, obs_t = 1.9990, 2.50
    ax.axhline(0.05, color=MUTED, lw=0.7, ls=(0, (2.5, 2)), zorder=2)
    ax.plot([crit_t, crit_t], [0.001, 0.05], color=AMBER, lw=0.8, ls=(0, (2.5, 2)), zorder=3)
    ax.plot([obs_t], [0.015], "o", ms=4.6, color=RUST, mec=PAPER, mew=0.9, zorder=7)
    quote(ax, 3.30, 0.30, "t = 2.50, p = .015", color=RUST, size=6.6, style="normal")
    ax.annotate("", xy=(2.58, 0.020), xytext=(3.24, 0.275),
                arrowprops=dict(arrowstyle="-", color=RUST, lw=0.6), zorder=6)
    quote(ax, crit_t - 0.12, 0.074, "2.00", color=AMBER, ha="right", size=6.1, style="normal")
    quote(ax, 4.55, 0.0555, "p = .05", color=MUTED, size=6.1, style="normal")
    ax.set_xlim(0, 6.2)
    ax.set_ylim(0.0009, 1.0)
    ax.set_yscale("log")
    ax.set_xticks([0, 2, 4, 6])
    ax.set_xlabel("t(62), two tailed", labelpad=6)
    ax.set_title("two groups, a t test", fontfamily="serif", fontstyle="italic",
                 fontsize=7.4, color=MUTED, pad=6)
    clean(ax, grid=None)

    # right: F(1, 62), upper tail
    ax = axes[1]
    xf = np.linspace(0, 12.4, 1400)
    p_f = upper_tail_f(xf, 1, 62)
    ax.plot(xf, p_f, color=TEAL, lw=1.4, zorder=5)
    crit_f, obs_f = 3.996, 6.25
    ax.axhline(0.05, color=MUTED, lw=0.7, ls=(0, (2.5, 2)), zorder=2)
    ax.plot([crit_f, crit_f], [0.001, 0.05], color=AMBER, lw=0.8, ls=(0, (2.5, 2)), zorder=3)
    ax.plot([obs_f], [0.015], "o", ms=4.6, color=RUST, mec=PAPER, mew=0.9, zorder=7)
    quote(ax, 7.40, 0.132, "F = 6.25, p = .015", color=RUST, size=6.6, style="normal")
    ax.annotate("", xy=(6.38, 0.019), xytext=(7.36, 0.117),
                arrowprops=dict(arrowstyle="-", color=RUST, lw=0.6), zorder=6)
    quote(ax, crit_f - 0.20, 0.072, "4.00", color=AMBER, ha="right", size=6.1, style="normal")
    ax.set_xlim(0, 12.4)
    ax.set_xticks([0, 4, 8, 12])
    ax.set_xlabel("F(1, 62), upper tail", labelpad=6)
    ax.set_title("the same two groups, ANOVA", fontfamily="serif", fontstyle="italic",
                 fontsize=7.4, color=MUTED, pad=6)
    clean(ax, grid=None)

    axes[0].set_yticks([0.001, 0.01, 0.05, 0.2, 1.0])
    axes[0].set_yticklabels(["0.001", "0.01", "0.05", "0.2", "1"])
    axes[0].yaxis.set_minor_locator(matplotlib.ticker.NullLocator())
    axes[0].xaxis.set_minor_locator(matplotlib.ticker.NullLocator())
    axes[1].yaxis.set_minor_locator(matplotlib.ticker.NullLocator())
    axes[1].xaxis.set_minor_locator(matplotlib.ticker.NullLocator())
    quote(axes[1], 12.30, 0.56, "$2.50^2 = 6.25$", color=INK2, size=7.4,
          style="normal", ha="right")
    save(fig, "fig-stat-11-t2-is-f.png")


# --------------------------------------------------------------- post 12
def regression_points(n=40, seed=7, r=0.6351, b=2.4014, a=34.806):
    """A 40-point data set whose OLS fit reproduces the article's numbers,
    including the student at 12 hours who scored 86.9 (residual +23.3)."""
    base = [3, 4, 5, 5, 6, 6, 7, 7, 7, 8, 8, 8, 9, 9, 9, 10, 10, 10, 10, 10,
            11, 11, 11, 12, 12, 12, 12, 13, 13, 14, 14, 15, 15, 16, 16, 17, 18, 18, 19, 20]
    x = np.array(base, dtype=float)
    x = x + (10.3 - x.mean())
    x = np.round(x, 2)
    i12 = 23
    x[i12] = 12.0
    x[0] += 10.3 - x.mean()
    xc = x - x.mean()
    ss_x = (xc ** 2).sum()
    ss_e_target = b ** 2 * ss_x * (1 - r ** 2) / r ** 2
    w = 86.9 - (a + b * 12.0)
    idx = [i for i in range(n) if i != i12]

    rng = np.random.default_rng(seed)
    A = np.vstack([np.ones(len(idx)), xc[idx]])
    targ = np.array([-w, -w * xc[i12]])
    p0 = A.T @ np.linalg.solve(A @ A.T, targ)
    g = rng.normal(size=len(idx))
    Q, _ = np.linalg.qr(A.T)
    g = g - Q @ (Q.T @ g)
    g = g / np.linalg.norm(g)
    rem = ss_e_target - (p0 @ p0) - w ** 2
    s = math.sqrt(max(rem, 0.0))
    e = np.empty(n)
    e[i12] = w
    e[idx] = p0 + s * g
    y = a + b * x + e
    return x, y


def fig_12_scatter():
    x, y = regression_points()
    b, a = np.polyfit(x, y, 1)
    rr = np.corrcoef(x, y)[0, 1]
    print(f"  scatter fit: a={a:.3f} b={b:.3f} r={rr:.4f} R2={rr ** 2:.4f} "
          f"xbar={x.mean():.2f} ybar={y.mean():.2f}")

    fig, ax = plt.subplots(figsize=(W, 3.05))
    fig.subplots_adjust(left=0.085, right=0.975, top=0.90, bottom=0.19)

    ax.scatter(x, y, s=13, facecolor=PAPER, edgecolor=TEAL, linewidth=0.8, zorder=4)
    xs = np.array([1.8, 21.2])
    ax.plot(xs, a + b * xs, color=TEAL, lw=1.3, zorder=5)

    yhat12 = a + b * 12
    ax.plot([12, 12], [yhat12, 86.9], color=RUST, lw=1.0, ls=(0, (2.4, 2)), zorder=5)
    ax.scatter([12], [86.9], s=30, facecolor=PAPER, edgecolor=RUST, linewidth=1.1, zorder=7)
    ax.scatter([12], [yhat12], s=9, color=RUST, zorder=7)
    quote(ax, 12.42, 88.6, "12 hours, 86.9", color=RUST, size=6.5)
    quote(ax, 12.42, 78.0, "+23.3", color=RUST, size=6.8)
    quote(ax, 3.4, 25.6, "Y = 34.8 + 2.40X", color=TEAL, size=7.0, style="normal")
    quote(ax, 3.4, 20.4, "one hour, 2.40 points", color=TEAL, size=6.3)

    ax.set_xlim(1, 22)
    ax.set_ylim(14, 96)
    ax.set_xticks([4, 8, 12, 16, 20])
    ax.set_yticks([20, 40, 60, 80])
    ax.set_xlabel("self-study hours per week", labelpad=7)
    ax.set_ylabel("achievement score", labelpad=6)
    clean(ax)
    save(fig, "fig-stat-12-scatter-and-line.png")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    fig_07_null_and_alpha()
    fig_08_coin_tail()
    fig_08_threshold()
    fig_09_signal_noise()
    fig_09_paired()
    fig_10_family_wise()
    fig_10_f_ratio()
    fig_11_t_squared_is_f()
    fig_12_scatter()


if __name__ == "__main__":
    main()
