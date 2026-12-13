#!/usr/bin/env python3
"""Draws the two figures for statistics post 13 with matplotlib.

    python3 tools/make-stat-13-charts.py

Same journal conventions as `make-stat-charts-07-12.py` (imported here for its
fonts, palette and helpers): paper background, one ink colour for the data, one
accent for the relationship that matters, no boxes, no cards, no slide titles.

The data are the simulated career-psychology sample used in the Korean twin of
this post (n = 180), saved by `downloads/blog/stat13/final.py`; every number in
the article and both figures comes from that run.
"""
import importlib.util
import pathlib

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("charts", ROOT / "tools" / "make-stat-charts-07-12.py")
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)

import matplotlib.pyplot as plt  # noqa: E402  (after the module sets rcParams)

DATA = pathlib.Path("/workspace/downloads/blog/stat13/data.npz")

TEAL, AMBER, RUST, MUTED, GHOST = C.TEAL, C.AMBER, C.RUST, C.MUTED, C.GHOST
RULE, PAPER, INK2 = C.RULE, C.PAPER, C.INK2

d = np.load(DATA)
cdse, barrier, y, sex, grade, enroll = (d["cdse"], d["barrier"], d["y"],
                                        d["sex"], d["grade"], d["enroll"])
N = len(y)
X = np.column_stack([cdse, barrier, sex, grade])


def ols(v, Z):
    Z1 = np.column_stack([np.ones(len(v)), Z])
    b, *_ = np.linalg.lstsq(Z1, v, rcond=None)
    return b, v - Z1 @ b


b_simple, _ = ols(y, cdse[:, None])
b_multi, _ = ols(y, X)
_, ry = ols(y, X[:, 1:])
_, rx = ols(cdse, X[:, 1:])


def fig_slopes():
    fig, axes = plt.subplots(1, 2, figsize=(C.W, 3.15))
    fig.subplots_adjust(left=0.082, right=0.985, top=0.845, bottom=0.185, wspace=0.30)

    ax = axes[0]
    ax.scatter(cdse, y, s=9, facecolor=PAPER, edgecolor=TEAL, linewidth=0.65, zorder=4)
    xs = np.array([1.35, 5.05])
    ax.plot(xs, b_simple[0] + b_simple[1] * xs, color=TEAL, lw=1.15, zorder=5)
    C.quote(ax, 1.45, 62.0, "slope 7.05 points", va="top", size=8.0, style="normal", color=TEAL)
    ax.set_xlim(1.25, 5.2)
    ax.set_ylim(0, 64)
    ax.set_xticks([2, 3, 4, 5])
    ax.set_yticks([0, 20, 40, 60])
    ax.set_xlabel("career decision self-efficacy (1-5)", labelpad=6)
    ax.set_ylabel("career preparation behaviour", labelpad=5)
    ax.set_title("with one predictor", fontsize=7.4, color=INK2, pad=6, loc="left")
    C.clean(ax)

    ax = axes[1]
    ax.scatter(rx, ry, s=9, facecolor=PAPER, edgecolor=AMBER, linewidth=0.65, zorder=4)
    xs = np.array([rx.min() - 0.15, rx.max() + 0.15])
    ax.plot(xs, b_multi[1] * xs, color=AMBER, lw=1.15, zorder=5)
    ax.axhline(0, color=RULE, lw=0.6, zorder=1)
    ax.axvline(0, color=RULE, lw=0.6, zorder=1)
    C.quote(ax, -2.15, 29.0, "slope 6.32 points", va="top", size=8.0, style="normal", color="#8F6A00")
    C.quote(ax, -2.15, 23.6, "the same pairs, the barriers held constant", va="top", size=6.5, color=MUTED)
    ax.set_xlim(-2.3, 2.2)
    ax.set_ylim(-25, 31)
    ax.set_xlabel("self-efficacy residual after controls", labelpad=6)
    ax.set_ylabel("preparation residual", labelpad=5)
    ax.set_title("after holding the other three constant", fontsize=7.4, color=INK2, pad=6, loc="left")
    C.clean(ax, grid="both")

    C.save(fig, "fig-stat-13-slopes.png")


def fig_logistic():
    X1 = np.column_stack([np.ones(N), cdse, barrier])
    bb = np.zeros(3)
    for _ in range(80):
        eta = X1 @ bb
        pr = 1 / (1 + np.exp(-eta))
        W = pr * (1 - pr)
        z = eta + (enroll - pr) / W
        sw = np.sqrt(W)
        new = np.linalg.lstsq(X1 * sw[:, None], z * sw, rcond=None)[0]
        if np.max(np.abs(new - bb)) < 1e-11:
            bb = new
            break
        bb = new
    b0, b1, b2 = bb
    bmean = barrier.mean()
    lin_b, lin_a = np.polyfit(cdse, enroll, 1)

    fig, ax = plt.subplots(figsize=(C.W, 3.2))
    fig.subplots_adjust(left=0.082, right=0.978, top=0.86, bottom=0.19)

    jit = (np.random.default_rng(7).random(N) - 0.5) * 0.05
    ax.axhline(0, color=RULE, lw=0.7, zorder=1)
    ax.axhline(1, color=RULE, lw=0.7, zorder=1)
    ax.scatter(cdse[enroll == 0], jit[enroll == 0], s=8, color=GHOST, alpha=.85, zorder=3)
    ax.scatter(cdse[enroll == 1], 1 + jit[enroll == 1], s=8, color=TEAL, alpha=.75, zorder=3)

    xg = np.linspace(1.35, 5.1, 300)
    ax.plot(xg, lin_a + lin_b * xg, color=MUTED, lw=1.05, ls=(0, (5, 3)), zorder=4)
    ax.plot(xg, 1 / (1 + np.exp(-(b0 + b1 * xg + b2 * bmean))), color=RUST, lw=1.5, zorder=5)
    ax.axhline(0.5, color=RULE, lw=0.7, ls=(0, (2, 3)), zorder=2)
    x05 = (-b0 - b2 * bmean) / b1
    ax.plot([x05, x05], [-0.05, 0.5], color=RULE, lw=0.7, ls=(0, (3, 3)), zorder=2)
    ax.plot([x05], [0.5], "o", ms=3.6, color=RUST, zorder=6)

    C.quote(ax, 1.45, 0.30, "a straight line leaves 0 and 1", size=7.0, color=MUTED, va="center")
    C.quote(ax, 4.05, 0.46, "logistic stays inside 0 and 1", size=7.0, color=RUST, va="center")
    C.quote(ax, x05 + 0.07, 0.44, "p = .5 at 3.39", size=6.6, color=RUST, va="top")
    C.quote(ax, 1.45, 1.25, "OR 6.22 per point", size=7.6, style="normal", color="#8F6A00", va="center")

    ax.set_xlim(1.35, 5.15)
    ax.set_ylim(-0.3, 1.36)
    ax.set_yticks([0, 0.5, 1])
    ax.set_yticklabels(["0", ".5", "1"])
    ax.set_xticks([1.5, 2, 3, 4, 5])
    ax.set_xlabel("career decision self-efficacy (1-5), barriers at the mean", labelpad=6)
    ax.set_ylabel("probability of attending", labelpad=5)
    C.clean(ax)

    C.save(fig, "fig-stat-13-logistic.png")


if __name__ == "__main__":
    print("figures:")
    fig_slopes()
    fig_logistic()
