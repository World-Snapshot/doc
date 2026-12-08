#!/usr/bin/env python3
"""Render the Tutorial 4 acquisition-law visualization."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "S3_get_start/assets/tutorial_04/acquisition_prediction.svg"


def acquisition_error(
    budget: np.ndarray,
    error_floor: float,
    amplitude: float,
    budget_offset: float,
    exponent: float,
) -> np.ndarray:
    return error_floor + amplitude * (budget + budget_offset) ** (-exponent)


def threshold_budget(
    target_error: float,
    error_floor: float,
    amplitude: float,
    budget_offset: float,
    exponent: float,
) -> float:
    return (amplitude / (target_error - error_floor)) ** (1.0 / exponent) - budget_offset


plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 11,
    "axes.titlesize": 13,
    "axes.labelsize": 12,
    # Embed glyph outlines so mathematical symbols never depend on browser fonts.
    "svg.fonttype": "path",
})

budget = np.linspace(0.0, 120.0, 800)
aligned = (0.12, 0.95, 1.0, 0.62)
unfamiliar = (0.20, 1.05, 1.0, 0.42)
error_aligned = acquisition_error(budget, *aligned)
error_unfamiliar = acquisition_error(budget, *unfamiliar)

target_error = 0.45
cost_aligned = threshold_budget(target_error, *aligned)
cost_unfamiliar = threshold_budget(target_error, *unfamiliar)
fixed_budget = 45.0
fixed_aligned = float(acquisition_error(np.asarray([fixed_budget]), *aligned)[0])
fixed_unfamiliar = float(acquisition_error(np.asarray([fixed_budget]), *unfamiliar)[0])

fig, ax = plt.subplots(figsize=(10.8, 5.8))
fig.patch.set_facecolor("#fbfbfd")
ax.set_facecolor("#fbfbfd")
fig.subplots_adjust(left=0.085, right=0.98, bottom=0.14, top=0.88)

purple = "#6941c6"
blue = "#2878b5"
green = "#23856d"
ink = "#20212a"
muted = "#6b7280"

ax.plot(
    budget,
    error_aligned,
    color=purple,
    linewidth=3.2,
    label=r"Backbone-aligned representation $s^{+}$",
)
ax.plot(
    budget,
    error_unfamiliar,
    color=blue,
    linewidth=3.2,
    label=r"Less-familiar representation $s^{-}$",
)

ax.axhline(target_error, color=green, linewidth=1.6, linestyle=(0, (5, 4)))
ax.text(
    118,
    target_error + 0.018,
    r"matched quality $q$",
    color=green,
    ha="right",
    va="bottom",
)

for cost, color in ((cost_aligned, purple), (cost_unfamiliar, blue)):
    ax.vlines(cost, 0.08, target_error, color=color, linewidth=1.4, linestyle=(0, (3, 3)))
    ax.scatter([cost], [target_error], s=55, color=color, zorder=5, edgecolor="white", linewidth=1)

ax.annotate(
    r"$\mathcal{C}_T(q;G,s^{+})$",
    xy=(cost_aligned, 0.085),
    xytext=(cost_aligned + 2, 0.135),
    color=purple,
    ha="left",
    arrowprops={"arrowstyle": "-|>", "color": purple, "lw": 1.2},
)
ax.annotate(
    r"$\mathcal{C}_T(q;G,s^{-})$",
    xy=(cost_unfamiliar, 0.085),
    xytext=(cost_unfamiliar + 7, 0.17),
    color=blue,
    ha="left",
    arrowprops={"arrowstyle": "-|>", "color": blue, "lw": 1.2},
)

ax.vlines(fixed_budget, fixed_aligned, fixed_unfamiliar, color=ink, linewidth=1.4, linestyle=":")
ax.scatter(
    [fixed_budget, fixed_budget],
    [fixed_aligned, fixed_unfamiliar],
    color=[purple, blue],
    s=55,
    zorder=5,
    edgecolor="white",
    linewidth=1,
)
ax.text(
    fixed_budget + 2,
    (fixed_aligned + fixed_unfamiliar) / 2,
    r"fixed budget $B^{*}$",
    color=ink,
    va="center",
)

ax.text(
    0.985,
    0.96,
    r"$E_{\mathrm{best}}(B)=E_{\infty}+A(B+B_0)^{-\gamma}$",
    transform=ax.transAxes,
    ha="right",
    va="top",
    color=ink,
    fontsize=13,
    bbox={"boxstyle": "round,pad=0.45", "fc": "white", "ec": "#d7d9e0"},
)

ax.set_title("Predicting capability acquisition before modality-expansion training", loc="left", color=ink, pad=14)
ax.set_xlabel(r"Modality-expansion training budget $B$")
ax.set_ylabel(r"Best task error $E_{\mathrm{best}}(B)$  (lower is better)")
ax.set_xlim(0, 120)
ax.set_ylim(0.08, 1.15)
ax.grid(True, color="#dfe2e8", linewidth=0.8, alpha=0.75)
ax.spines[["top", "right"]].set_visible(False)
ax.spines[["left", "bottom"]].set_color("#9aa0aa")
ax.tick_params(colors=muted)
ax.legend(loc="upper right", bbox_to_anchor=(1.0, 0.82), frameon=False)

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(OUTPUT, format="svg")
plt.close(fig)
print(OUTPUT)
