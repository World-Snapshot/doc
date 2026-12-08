#!/usr/bin/env python3
"""Render one mathematical visualization for each Tutorial 4 form."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "S3_get_start/assets/tutorial_04"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 11,
    "axes.titlesize": 14,
    "axes.labelsize": 11.5,
    # Embed glyph outlines so mathematical symbols never depend on browser fonts.
    "svg.fonttype": "path",
})

ink = "#20212a"
muted = "#667085"
purple = "#6941c6"
blue = "#2878b5"
green = "#23856d"
gold = "#a66b17"
grid = "#dfe2e8"
paper = "#fbfbfd"


def finish(fig, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, format="svg")
    plt.close(fig)


# Form I: relaxed visualization of the binary product pi * kappa.
values = np.linspace(0.0, 1.0, 301)
preservation, coverage = np.meshgrid(values, values)
unification = preservation * coverage

fig = plt.figure(figsize=(8.8, 6.3), facecolor=paper)
# Keep the square heat map and its color bar centered as one visual group.
# Explicit positions also reserve separate rows for the title and equation.
ax = fig.add_axes([0.245, 0.13, 0.458, 0.64])
cax = fig.add_axes([0.73, 0.13, 0.025, 0.64])
ax.set_facecolor(paper)
image = ax.imshow(
    unification,
    origin="lower",
    extent=(0, 1, 0, 1),
    cmap="viridis",
    vmin=0,
    vmax=1,
    interpolation="bilinear",
    aspect="equal",
)
contours = ax.contour(
    preservation,
    coverage,
    unification,
    levels=[0.2, 0.4, 0.6, 0.8],
    colors="white",
    linewidths=1.0,
    alpha=0.8,
)
ax.clabel(contours, inline=True, fontsize=8.5, fmt="%.1f")
ax.scatter([0, 0, 1, 1], [0, 1, 0, 1], s=55, c=["#344054", "#344054", "#344054", "#efcf5d"], edgecolors="white", linewidths=1.1, zorder=5)
ax.annotate(
    r"unified generation: $\pi=1,\ \kappa=1$",
    xy=(1, 1),
    xytext=(0.54, 0.83),
    color="white",
    fontsize=11,
    arrowprops={"arrowstyle": "-|>", "color": "white", "lw": 1.5},
)
ax.set_xlabel(r"information preservation $\pi(T,s)$")
ax.set_ylabel(r"backbone coverage $\kappa(T,G,s)$")
fig.text(
    0.245,
    0.955,
    "Form I · Generative unification",
    ha="left",
    va="top",
    color=ink,
    fontsize=14,
    fontweight="bold",
)
fig.text(
    0.5,
    0.865,
    r"$U(T,G,s)=\pi(T,s)\,\kappa(T,G,s)$",
    ha="center",
    va="center",
    fontsize=13,
    color=ink,
    bbox={"boxstyle": "round,pad=0.4", "fc": "white", "ec": "#cfd4dc"},
)
cbar = fig.colorbar(image, cax=cax)
cbar.set_label("unification readiness")
cbar.outline.set_edgecolor("#9aa0aa")
finish(fig, OUTPUT / "form_01_generative_unification.svg")


# Form II: comparative prediction as alignment changes.
alignment = np.linspace(0.0, 1.0, 500)
quality = 0.28 + 0.64 * alignment ** 0.72
cost = 1.0 - 0.72 * alignment ** 0.82

fig, axes = plt.subplots(1, 2, figsize=(11.4, 4.9), facecolor=paper)
fig.subplots_adjust(left=0.08, right=0.97, bottom=0.16, top=0.79, wspace=0.28)
for ax in axes:
    ax.set_facecolor(paper)
    ax.grid(True, color=grid, linewidth=0.8)
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#9aa0aa")
    ax.tick_params(colors=muted)
    ax.set_xlim(0, 1)
    ax.set_xlabel(r"representation–backbone alignment $F_G(s)$")

axes[0].plot(alignment, quality, color=purple, linewidth=3.1)
axes[0].fill_between(alignment, 0.25, quality, color=purple, alpha=0.10)
axes[0].set_ylim(0.25, 1.0)
axes[0].set_ylabel(r"fixed-budget quality $Q_T(B;G,s)$")
axes[0].set_title("Same budget: aligned learns more", color=purple, pad=10)
axes[0].annotate(
    r"$Q_T(B;G,s^{+})\gtrsim Q_T(B;G,s^{-})$",
    xy=(0.82, quality[np.searchsorted(alignment, 0.82)]),
    xytext=(0.23, 0.83),
    color=purple,
    arrowprops={"arrowstyle": "-|>", "color": purple, "lw": 1.4},
)

axes[1].plot(alignment, cost, color=blue, linewidth=3.1)
axes[1].fill_between(alignment, cost, 1.03, color=blue, alpha=0.10)
axes[1].set_ylim(0.2, 1.05)
axes[1].set_ylabel(r"matched-quality cost $\mathcal{C}_T(q;G,s)$")
axes[1].set_title("Same quality: aligned costs less", color=blue, pad=10)
axes[1].annotate(
    r"$\mathcal{C}_T(q;G,s^{+})\lesssim\mathcal{C}_T(q;G,s^{-})$",
    xy=(0.82, cost[np.searchsorted(alignment, 0.82)]),
    xytext=(0.12, 0.35),
    color=blue,
    arrowprops={"arrowstyle": "-|>", "color": blue, "lw": 1.4},
)

fig.suptitle("Form II · Comparative modality-expansion prediction", x=0.08, ha="left", y=0.94, fontsize=15, fontweight="bold", color=ink)
finish(fig, OUTPUT / "form_02_comparative_prediction.svg")

print(OUTPUT / "form_01_generative_unification.svg")
print(OUTPUT / "form_02_comparative_prediction.svg")
