"""Illustrate a coarse two-coordinate beam model and its signed force balances."""

import os
from pathlib import Path
import tempfile

os.environ.setdefault("MPLCONFIGDIR", str(Path(tempfile.gettempdir()) / "aa312-matplotlib"))

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np


INK = "#1e3a5f"
RED = "#b91c1c"
BLUE = "#dbeafe"


def arrow(ax, start, end, label=None, offset=(0, 0.13), color=INK):
    ax.annotate("", xy=end, xytext=start,
                arrowprops=dict(arrowstyle="->", color=color, lw=1.6))
    if label:
        ax.text((start[0]+end[0])/2+offset[0], (start[1]+end[1])/2+offset[1],
                label, ha="center", va="bottom", color=color, fontsize=12)


def spring(ax, start, end, y, label):
    a, b = start+0.18, end-0.18
    xs = np.linspace(a, b, 15)
    ys = y+0.13*np.array([0]+[(-1)**j for j in range(13)]+[0])
    ax.plot([start, a], [y, y], color=INK, lw=1.5)
    ax.plot(xs, ys, color=INK, lw=1.5)
    ax.plot([b, end], [y, y], color=INK, lw=1.5)
    ax.text((start+end)/2, y+0.22, label, ha="center", fontsize=12, color=INK)


def damper(ax, start, end, y, label):
    middle = (start+end)/2
    ax.plot([start, middle-0.4], [y, y], color=INK, lw=1.5)
    ax.plot([middle+0.4, middle-0.4, middle-0.4, middle+0.4],
            [y+0.12, y+0.12, y-0.12, y-0.12], color=INK, lw=1.5)
    ax.plot([middle, middle], [y-0.09, y+0.09], color=INK, lw=1.5)
    ax.plot([middle, end], [y, y], color=INK, lw=1.5)
    ax.text(middle, y-0.34, label, ha="center", fontsize=12, color=INK)


def wall(ax, x, low, height):
    ax.add_patch(Rectangle((x-0.18, low), 0.18, height, facecolor="#e2e8f0",
                           edgecolor=INK, hatch="////", lw=0.9))


def mass(ax, x, y, label, width=1.2, height=0.95):
    ax.add_patch(Rectangle((x-width/2, y-height/2), width, height,
                           facecolor=BLUE, edgecolor=INK, lw=1.7))
    ax.text(x, y, label, color=INK, fontsize=16, ha="center", va="center")


def save(fig, output, name):
    fig.set_facecolor("#f8fafc")
    for suffix in ("svg", "png"):
        fig.savefig(output/f"{name}.{suffix}", dpi=180, bbox_inches="tight", pad_inches=0.12)
    plt.close(fig)


def main():
    plt.rcParams.update({"font.size": 11, "mathtext.fontset": "cm",
                         "svg.fonttype": "path", "svg.hashsalt": "aa312-mdof"})
    output = Path(__file__).resolve().parents[1]/"figs"
    fig, axes = plt.subplots(2, 1, figsize=(8.4, 4.8), layout="constrained")
    for ax in axes:
        ax.set(xlim=(0, 11), ylim=(0.4, 3.3))
        ax.set_axis_off()

    ax = axes[0]
    ax.text(0.2, 3.0, "Flexible beam: retain two displacement coordinates", color=INK)
    wall(ax, 0.7, 1.4, 1.3)
    x = np.linspace(0.7, 10.2, 250)
    q = (x-0.7)/9.5
    y = 2.4-0.95*q*q*(3-q)/2
    ax.plot(x, np.full(x.shape, 2.4), color="#94a3b8", ls="--", lw=1)
    ax.plot(x, y, color=INK, lw=3)
    for station, index in ((5.5, 1), (10.2, 2)):
        q0 = (station-0.7)/9.5
        y0 = 2.4-0.95*q0*q0*(3-q0)/2
        ax.plot(station, y0, "o", color=INK, ms=4)
        arrow(ax, (station, 2.4), (station, y0), color=RED)
        ax.text(station+0.18, (2.4+y0)/2, rf"$x_{index}(t)$", color=RED,
                fontsize=12, ha="left", va="center")
    arrow(ax, (10.2, 1.4), (10.2, 0.65), r"$u(t)$", offset=(-0.38, -0.07))

    ax = axes[1]
    ax.text(0.2, 3.0, "Lumped model: effective masses, stiffnesses, and damping", color=INK)
    wall(ax, 0.7, 0.8, 1.6)
    mass(ax, 4, 1.65, r"$m_1$", height=1.2)
    mass(ax, 8, 1.65, r"$m_2$", height=1.2)
    spring(ax, 0.7, 3.4, 1.95, r"$k_1$")
    damper(ax, 0.7, 3.4, 1.3, r"$b_1$")
    spring(ax, 4.6, 7.4, 1.95, r"$k_2$")
    damper(ax, 4.6, 7.4, 1.3, r"$b_2$")
    arrow(ax, (4, 2.55), (5.15, 2.55), r"$x_1(t)$", color=RED)
    arrow(ax, (8, 2.55), (9.15, 2.55), r"$x_2(t)$", color=RED)
    arrow(ax, (8.6, 1.65), (10.4, 1.65), r"$u(t)$")
    save(fig, output, "mdof-beam-two-mass-model")

    fig, ax = plt.subplots(figsize=(8.4, 2.3))
    ax.set(xlim=(0, 12), ylim=(0.4, 2.8))
    ax.set_axis_off()
    mass(ax, 3, 1.55, r"$m_1$", height=1.25)
    mass(ax, 9, 1.55, r"$m_2$", height=1.25)
    ax.text(3, 2.5, "Mass 1", ha="center", color=INK)
    ax.text(9, 2.5, "Mass 2", ha="center", color=INK)
    for y, index in ((1.9, "k"), (1.2, "b")):
        arrow(ax, (2.4, y), (0.7, y), rf"$F_{{{index}1}}$")
        arrow(ax, (3.6, y), (5.3, y), rf"$F_{{{index}2}}$")
        arrow(ax, (8.4, y), (6.7, y), rf"$F_{{{index}2}}$")
    arrow(ax, (9.6, 1.55), (11.4, 1.55), r"$u(t)$")
    save(fig, output, "mdof-two-mass-force-diagrams")
    print("Generated the two-coordinate beam model and both signed force diagrams.")


if __name__ == "__main__":
    main()
