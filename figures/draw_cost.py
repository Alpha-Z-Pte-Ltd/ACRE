"""Figure 5: computational cost of algorithm construction and reuse."""
import json
import os
from collections import defaultdict

import numpy as np

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "fig5"
DATA = json.load(open(os.path.join(HERE, "data", "fig5_cost.json"), encoding="utf-8"))
TASKS, CALLS, RETRIEVAL = DATA["constructions"], DATA["operator_calls"], DATA["retrieval"]

MM = 1 / 25.4
INK, MUTED, HAIR = "#1a1a1a", "#6b6b6b", "#d9d9d9"
M1, M2, M3 = "#2f6699", "#5c9e55", "#9b6a92"      # modules one, two, three (Figs 1-2)
LIB, DERIVED = "#a07a45", "#4f5d6b"                # search-card indexing; retrieval
# Operator colours follow Fig. 1b; generations use the Module 3 purple ramp.
OP_SHADES = {"O0": "#9b6a92", "O1": "#4f7cac", "O2": "#d08c3f", "O3": "#5c9e55", "O4": "#c25b5b", "O5": "#6f63a8"}
ROUND_SHADES = ["#c9a9c5", "#b08aab", "#8d5f86", "#6a4164"]

plt.rcParams.update({
    "font.family": "Arial",
    "mathtext.fontset": "custom",
    "mathtext.rm": "Arial",
    "mathtext.it": "Arial:italic",
    "font.size": 7.5,
    "axes.linewidth": 0.5,
    "axes.edgecolor": INK,
    "axes.labelcolor": INK,
    "axes.labelpad": 3.0,
    "xtick.color": INK,
    "ytick.color": INK,
    "xtick.major.width": 0.5,
    "xtick.major.size": 2.2,
    "xtick.major.pad": 2.0,
    "ytick.major.width": 0.0,
    "ytick.major.size": 0.0,
    "lines.solid_capstyle": "butt",
    "pdf.fonttype": 42,
    "svg.fonttype": "none",
})

# Operator names follow the paper's wording (Methods, Algorithm 1).
OPERATORS = {
    "O0": "Independent generation",
    "O1": "Refine the leader",
    "O2": "Replace the leader's framework",
    "O3": "Fuse a complementary pair",
    "O4": "Contrast strong and weak",
    "O5": "Survey all kept algorithms",
}


# ── the three marks ──────────────────────────────────────────────────────────

def _box(ax, y, vals, colour):
    """Box with whiskers at 1.5 x IQR. Outliers as open marks; no raw-data strip."""
    q1, med, q3 = np.percentile(vals, [25, 50, 75])
    iqr = q3 - q1
    inside = vals[(vals >= q1 - 1.5 * iqr) & (vals <= q3 + 1.5 * iqr)]
    lo, hi = float(np.min(inside)), float(np.max(inside))
    half, cap = 0.23, 0.115

    for a, b in ((lo, q1), (q3, hi)):
        ax.plot([a, b], [y, y], color=colour, linewidth=0.7, zorder=3)
    for x in (lo, hi):
        ax.plot([x, x], [y - cap, y + cap], color=colour, linewidth=0.7, zorder=3)
    ax.add_patch(plt.Rectangle((q1, y - half), q3 - q1, 2 * half, facecolor=colour,
                               edgecolor="none", alpha=0.22, zorder=4))
    ax.add_patch(plt.Rectangle((q1, y - half), q3 - q1, 2 * half, facecolor="none",
                               edgecolor=colour, linewidth=0.85, zorder=5))
    ax.plot([med, med], [y - half, y + half], color=colour, linewidth=2.1, zorder=6)

    out = vals[(vals < lo) | (vals > hi)]                  # kept, but as open marks
    if len(out):
        ax.scatter(out, np.full(len(out), y), s=3.4, facecolors="none",
                   edgecolors=colour, linewidths=0.45, alpha=0.75, zorder=6)
    return float(med)


def _interval(ax, y, rng, colour):
    """A counted range: dashed, with a marker at its centre.

    Below ~2% of the axis the range has no drawable width — a bar there reads as a
    blob, so the marker alone carries it and the value is left to the label.
    """
    lo, hi = rng
    mid = (lo + hi) / 2
    x0, x1 = ax.get_xlim()
    if ax.get_xscale() == "log":
        drawable = (np.log10(hi) - np.log10(lo)) / (np.log10(x1) - np.log10(x0)) > 0.02
    else:
        drawable = (hi - lo) / (x1 or 1.0) > 0.02
    if drawable:
        ax.plot([lo, hi], [y, y], color=colour, linewidth=0.8, zorder=3,
                linestyle=(0, (2.4, 1.5)))
        for x in (lo, hi):
            ax.plot([x, x], [y - 0.13, y + 0.13], color=colour, linewidth=0.7, zorder=3)
    ax.plot([mid], [y], marker="o", markersize=2.4, color=colour, zorder=5,
            markeredgewidth=0)
    return mid


MARKS = {"box": _box, "interval": _interval}


def panel(ax, spec, unit, fmt, rules=(), log=False):
    """spec: (label, colour, kind, value). Rows run top to bottom."""
    ys = np.arange(len(spec))[::-1]
    is_interval = [row[2] == "interval" for row in spec]
    mids = {}
    if log:
        ax.set_xscale("log")
        ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(
            lambda v, _: ("%g" % v) if v >= 0.01 else ""))
        ax.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())

    # Measured rows first: they alone set the axis. A counted range must never
    # stretch it, and _interval needs the final range to judge its own width.
    for i, (label, colour, kind, value) in enumerate(spec):
        if not is_interval[i]:
            mids[i] = MARKS[kind](ax, ys[i], np.asarray(value, dtype=float), colour)
    ax.autoscale_view()
    if log:
        lows = [min(v) if not isinstance(v, tuple) else v[0] for *_, v in
                ((r[0], r[1], r[2], r[3]) for r in spec)]
        highs = [max(v) if not isinstance(v, tuple) else v[1] for *_, v in
                 ((r[0], r[1], r[2], r[3]) for r in spec)]
        ax.set_xlim(min(lows) / 2.2, max(highs) * 1.6)
    else:
        xmax = ax.get_xlim()[1]
        reach = max((float(np.max(v)) for _, _, k, v in spec if k == "box"), default=xmax)
        xmax = min(xmax, reach * 1.06)    # a lone outlier should not empty the panel
        # A mark sitting at ~0 would be sliced in half by the spine; leave it room.
        ax.set_xlim(-0.016 * xmax, xmax)  # also pins autoscale off from here on
    for i, (label, colour, kind, value) in enumerate(spec):
        if is_interval[i]:
            mids[i] = MARKS[kind](ax, ys[i], value, colour)

    for i, (label, colour, kind, value) in enumerate(spec):
        ax.text(1.012, ys[i], ("" if kind == "box" else "≈ ") + fmt(mids[i]),
                transform=ax.get_yaxis_transform(), va="center", ha="left",
                fontsize=6.5, color=MUTED if kind == "box" else colour)

    for i in rules:
        ax.axhline(ys[i] - 0.5, color=HAIR, linewidth=0.5, zorder=0)

    ax.set_yticks(ys)
    ax.set_yticklabels([lab for lab, *_ in spec])
    ax.tick_params(axis="y", length=0, pad=2)
    ax.set_ylim(ys[-1] - 0.70, ys[0] + 0.55)
    ax.set_xlabel(unit)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    return ys


# ── data ─────────────────────────────────────────────────────────────────────

m3_tok = np.array([t["m3_tokens"] / 1e6 for t in TASKS])
m3_min = np.array([t["m3_min"] for t in TASKS if "m3_min" in t])
SPANNED = [t for t in TASKS if "m1_min" in t]
m1_min = np.array([t["m1_min"] for t in SPANNED])
m2_min = np.array([t["m2_min"] for t in SPANNED])
# Tokens are recorded for the whole build and for module 3; the remainder covers
# modules 1 and 2 together and is split by each build's m1:m2 wall-clock ratio.
m12_tok = np.array([t["m12_tokens"] / 1e6 for t in SPANNED])
ratio = m1_min / (m1_min + m2_min)
mod = {"module1": {"tokens": m12_tok * ratio, "minutes": m1_min},
       "module2": {"tokens": m12_tok * (1 - ratio), "minutes": m2_min}}

# Retrieval: 56 requests, end to end. Indexing: 11 search-card writes (model stage).
ENTRY = {"tokens": np.array([r["tokens"] / 1e6 for r in RETRIEVAL["index"]]),
         "minutes": np.array([r["model_seconds"] / 60 for r in RETRIEVAL["index"]])}
FETCH = {"tokens": np.array([r["tokens"] / 1e6 for r in RETRIEVAL["search"]]),
         "minutes": np.array([r["seconds"] / 60 for r in RETRIEVAL["search"]])}


def price(unit):
    """Construction total per build."""
    key = "total_tokens" if unit == "tokens" else "wall_min"
    scale = 1e6 if unit == "tokens" else 1.0
    return np.array([t[key] / scale for t in TASKS])


fig = plt.figure(figsize=(180 * MM, 124 * MM))
# Panels a and b share their row labels, so the top row sits closer together.
gs_top = fig.add_gridspec(1, 2, left=0.225, right=0.95, top=0.925, bottom=0.595, wspace=0.28)
gs_bot = fig.add_gridspec(1, 2, left=0.225, right=0.95, top=0.415, bottom=0.085, wspace=0.55)
ax_a, ax_b = fig.add_subplot(gs_top[0, 0]), fig.add_subplot(gs_top[0, 1])
ax_c, ax_d = fig.add_subplot(gs_bot[0, 0]), fig.add_subplot(gs_bot[0, 1])


# ── a  tokens, stage by stage ────────────────────────────────────────────────
fmt_tok = lambda v: f"{v:.3f}" if v < 0.1 else f"{v:.2f}"
price_tok = price("tokens")
panel(ax_a, [
    ("Formulation and evaluation", M1, "box", mod["module1"]["tokens"]),
    ("Instance synthesis", M2, "box", mod["module2"]["tokens"]),
    ("Algorithm generation", M3, "box", m3_tok),
    ("Search-card indexing", LIB, "box", ENTRY["tokens"]),
    ("Construction total", INK, "box", price_tok),
    ("Retrieval", DERIVED, "box", FETCH["tokens"]),
], "Tokens per problem (millions)", fmt_tok, rules=(3, 4), log=True)



# ── b  the same stages, in wall-clock ────────────────────────────────────────
fmt_min = lambda v: (f"{v * 60:.1f} s" if v < 1 else
                     (f"{v:.1f}" if v < 10 else f"{v:.0f}"))
price_min = price("minutes")
panel(ax_b, [
    ("Formulation and evaluation", M1, "box", mod["module1"]["minutes"]),
    ("Instance synthesis", M2, "box", mod["module2"]["minutes"]),
    ("Algorithm generation", M3, "box", m3_min),
    ("Search-card indexing", LIB, "box", ENTRY["minutes"]),
    ("Construction total", INK, "box", price_min),
    ("Retrieval", DERIVED, "box", FETCH["minutes"]),
], "Wall-clock per problem (min)", fmt_min, rules=(3, 4), log=True)



# ── c  module three, by operator ─────────────────────────────────────────────
by_op = defaultdict(list)
for d in CALLS:
    by_op[d["operator"]].append(d["tokens"] / 1e3)
panel(ax_c, [(OPERATORS[k], OP_SHADES[k], "box", np.array(by_op[k]))
             for k in OPERATORS],
      "Tokens per call (thousands)", lambda v: f"{v:.0f}", rules=(0,))



# ── d  module three, by round ────────────────────────────────────────────────
by_round = defaultdict(list)
for d in CALLS:
    by_round[d["generation"]].append(d["tokens"] / 1e3)
keys = sorted(by_round)
panel(ax_d, [(f"Generation {k}", ROUND_SHADES[i], "box", np.array(by_round[k]))
             for i, k in enumerate(keys)], "Tokens per call (thousands)", lambda v: f"{v:.0f}")


ax_b.set_yticklabels([])

for ax, title in zip((ax_a, ax_b, ax_c, ax_d),
                     ["a  Token consumption", "b  Wall-clock time",
                      "c  Cost by operator", "d  Cost by generation"]):
    ax.text(0.0 if ax is ax_b else -0.30, 1.14, title, transform=ax.transAxes, fontsize=9.5,
            fontweight="bold", va="top", ha="left", color=INK)

for ext in ("pdf", "svg", "png"):
    fig.savefig(os.path.join(HERE, "output", f"{NAME}.{ext}"), dpi=300 if ext == "png" else None)
print(NAME)
