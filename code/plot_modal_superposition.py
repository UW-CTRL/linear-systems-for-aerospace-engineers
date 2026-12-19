"""Illustrate displacement modes and their sum for a two-mass spring system."""

import os
from pathlib import Path
import tempfile

os.environ.setdefault("MPLCONFIGDIR", str(Path(tempfile.gettempdir()) / "aa312-matplotlib"))

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np


MODE_COLORS = ("#7e22ce", "#047857")
TOTAL_COLOR = "#1d4ed8"
INK = "#1e293b"


def spring(ax, left, right, y, height=0.13):
    """Draw an unlabelled horizontal spring with short straight end segments."""
    lead = 0.12 * (right-left)
    middle = np.linspace(left+lead, right-lead, 13)
    offsets = np.zeros(13)
    offsets[1:-1] = height * np.where(np.arange(11) % 2 == 0, 1, -1)
    ax.plot(np.r_[left, middle, right], np.r_[y, y+offsets, y], color=INK, lw=1.5)


def mass(ax, center, y, number, color=INK):
    ax.add_patch(Rectangle((center-0.29, y-0.23), 0.58, 0.46,
                           facecolor="white", edgecolor=color, lw=1.7))
    ax.text(center, y, rf"$m_{number}$", ha="center", va="center", fontsize=14,
            color=color)


def arrow(ax, start, end, y, color):
    ax.annotate("", xy=(end, y), xytext=(start, y),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=2,
                                mutation_scale=14))


def draw_setup_and_modes(output):
    fig = plt.figure(figsize=(8.4, 4.6), layout="constrained", facecolor="#f8fafc")
    grid = fig.add_gridspec(2, 2, height_ratios=(1.15, 1))
    setup = fig.add_subplot(grid[0, :])
    setup.set(xlim=(-0.3, 6.3), ylim=(-0.65, 1.05))
    setup.set_aspect("equal")
    setup.axis("off")
    for wall in (0, 6):
        setup.plot([wall, wall], [-0.43, 0.43], color=INK, lw=2.3)
        outside = -0.15 if wall == 0 else 0.15
        for y in np.linspace(-0.4, 0.3, 7):
            setup.plot([wall, wall+outside], [y, y+0.12], color=INK, lw=0.9)
    for number, bounds in enumerate(((0, 1.71), (2.29, 3.71), (4.29, 6)), 1):
        spring(setup, *bounds, y=0)
        setup.text(sum(bounds)/2, -0.4, rf"$k_{number}=1\ \mathrm{{N/m}}$",
                   ha="center", va="top", fontsize=11)
    for number, x in enumerate((2, 4), 1):
        mass(setup, x, 0, number)
        arrow(setup, x-0.25, x+0.5, 0.58, "#b91c1c")
        setup.text(x+0.1, 0.78, rf"$x_{number}(t)$", ha="center", color="#b91c1c",
                   fontsize=13)
    setup.set_title(r"Two masses between fixed supports: $m_1=m_2=1\ \mathrm{kg}$",
                    color=INK, fontsize=12, pad=6)

    for index, (directions, description) in enumerate(
            (((1, 1), "Move together"), ((1, -1), "Move in opposite directions"))):
        ax = fig.add_subplot(grid[1, index])
        ax.set(xlim=(0, 4.8), ylim=(-0.65, 1.2))
        ax.set_aspect("equal")
        ax.axis("off")
        color = MODE_COLORS[index]
        for number, (x, direction) in enumerate(zip((1.2, 3.5), directions), 1):
            mass(ax, x, 0, number, color)
            arrow(ax, x-0.42*direction, x+0.42*direction, 0.57, color)
        vector = r"(1,\,1)^T" if index == 0 else r"(1,\,-1)^T"
        frequency = "1" if index == 0 else r"\sqrt{3}"
        ax.set_title(rf"Mode {index+1}: $\phi_{index+1}={vector}$",
                     color=color, fontsize=12, pad=2)
        ax.text(2.35, -0.47, description, ha="center", va="top", color=color, fontsize=11)
        ax.text(2.35, 0.98, rf"$\omega_{index+1}={frequency}\ \mathrm{{rad/s}}$",
                color=color, ha="center", fontsize=12)

    for suffix in ("svg", "png"):
        fig.savefig(output/f"modal-two-mass-mode-shapes.{suffix}", dpi=180,
                    bbox_inches="tight")
    plt.close(fig)


def modal_responses(t):
    """Return arrays (time, coordinate) in meters for both modes and their sum."""
    mode1 = 0.05*np.cos(t[:, None])*np.array([1., 1.])
    mode2 = 0.05*np.cos(np.sqrt(3)*t[:, None])*np.array([1., -1.])
    return mode1, mode2, mode1+mode2


def draw_time_responses(output):
    t = np.linspace(0, 16, 1801)
    mode1, mode2, total = modal_responses(t)
    fig, axes = plt.subplots(2, 1, figsize=(8.4, 5.8), sharex=True,
                             layout="constrained", facecolor="#f8fafc")
    for index, ax in enumerate(axes):
        ax.set_facecolor("white")
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(color="#cbd5e1", lw=0.8)
        ax.set_axisbelow(True)
        ax.axhline(0, color="#64748b", lw=0.8)
        ax.plot(t, mode1[:, index], color=MODE_COLORS[0], ls="--", lw=1.8,
                label="Mode 1 contribution")
        ax.plot(t, mode2[:, index], color=MODE_COLORS[1], ls="-.", lw=1.8,
                label="Mode 2 contribution")
        ax.plot(t, total[:, index], color=TOTAL_COLOR, lw=2.2,
                label="Total: mode 1 + mode 2")
        ax.set(ylabel=rf"$x_{index+1}(t)$ (m)", xlim=(0, 16), ylim=(-0.11, 0.11),
               yticks=[-0.10, -0.05, 0, 0.05, 0.10])
        ax.set_title(f"Displacement of mass {index+1}", fontsize=12, loc="left")
    axes[0].legend(loc="upper center", bbox_to_anchor=(0.5, 1.31), ncol=3,
                   fontsize=9, frameon=False)
    axes[1].set_xlabel("Time (s)")
    for suffix in ("svg", "png"):
        fig.savefig(output/f"modal-two-mass-superposition.{suffix}", dpi=180)
    plt.close(fig)


def draw_displacement_trajectory(output):
    fig, axes = plt.subplots(1, 2, figsize=(9.2, 4.9), layout="constrained",
                             facecolor="#f8fafc")
    for ax in axes:
        ax.set_facecolor("white")
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(color="#cbd5e1", lw=0.7)
        ax.set_axisbelow(True)
        ax.axhline(0, color="#64748b", lw=0.8)
        ax.axvline(0, color="#64748b", lw=0.8)
        ax.set_aspect("equal")
        ax.set(xlabel=r"Displacement $x_1$ (m)", ylabel=r"Displacement $x_2$ (m)")
        direction = np.array([-0.11, 0.11])
        ax.plot(direction, direction, color=MODE_COLORS[0], ls="--", lw=1.2, alpha=0.55)
        ax.plot(direction, -direction, color=MODE_COLORS[1], ls="-.", lw=1.2, alpha=0.55)

    t = np.linspace(0, 16, 2401)
    total = modal_responses(t)[2]
    ax = axes[0]
    ax.plot(total[:, 0], total[:, 1], color=TOTAL_COLOR, lw=1.7)
    for index in np.searchsorted(t, [0.8, 4.5, 9, 13.5]):
        end = index+25
        ax.annotate("", xy=total[end], xytext=total[index],
                    arrowprops=dict(arrowstyle="-|>", color=TOTAL_COLOR, lw=1.8,
                                    mutation_scale=13))
    for direction, color in ((np.array([0.067, 0.067]), MODE_COLORS[0]),
                             (np.array([0.067, -0.067]), MODE_COLORS[1])):
        ax.annotate("", xy=direction, xytext=(0, 0),
                    arrowprops=dict(arrowstyle="-|>", color=color, lw=2,
                                    mutation_scale=15))
    ax.text(0.071, 0.084, r"$\phi_1=(1,1)^T$", color=MODE_COLORS[0], fontsize=10,
            ha="center", bbox=dict(facecolor="white", edgecolor="none", alpha=0.9, pad=1))
    ax.text(0.069, -0.095, r"$\phi_2=(1,-1)^T$", color=MODE_COLORS[1], fontsize=10,
            ha="center", bbox=dict(facecolor="white", edgecolor="none", alpha=0.9, pad=1))
    ax.plot(*total[0], "o", color=INK, ms=5, zorder=5)
    ax.annotate(r"$t=0$", xy=total[0], xytext=(-6, 10), textcoords="offset points",
                ha="right", fontsize=10, color=INK)
    ax.plot(*total[-1], "o", markerfacecolor="white", markeredgecolor=TOTAL_COLOR,
            ms=5, zorder=5)
    ax.set(xlim=(-0.115, 0.115), ylim=(-0.115, 0.115),
           xticks=[-0.1, -0.05, 0, 0.05, 0.1], yticks=[-0.1, -0.05, 0, 0.05, 0.1])
    ax.set_title("Displacement trajectory, 0–16 s", color=TOTAL_COLOR, fontsize=12)

    snapshot = np.array([2.0])
    first, second, combined = (response[0] for response in modal_responses(snapshot))
    ax = axes[1]
    for component, color in ((first, MODE_COLORS[0]), (second, MODE_COLORS[1]),
                              (combined, TOTAL_COLOR)):
        ax.annotate("", xy=component, xytext=(0, 0),
                    arrowprops=dict(arrowstyle="-|>", color=color, lw=2.2,
                                    mutation_scale=15))
    ax.plot([first[0], combined[0]], [first[1], combined[1]], color=MODE_COLORS[1],
            ls=":", lw=1.5)
    ax.plot([second[0], combined[0]], [second[1], combined[1]], color=MODE_COLORS[0],
            ls=":", lw=1.5)
    ax.plot(*combined, "o", color=TOTAL_COLOR, ms=4)
    ax.annotate(r"$\eta_1\phi_1$", xy=first, xytext=(8, -16),
                textcoords="offset points", color=MODE_COLORS[0], fontsize=12)
    ax.annotate(r"$\eta_2\phi_2$", xy=second, xytext=(-5, 10),
                textcoords="offset points", ha="center", color=MODE_COLORS[1], fontsize=12)
    ax.annotate(r"$\mathbf{x}(2)$", xy=combined, xytext=(-2, -18),
                textcoords="offset points", ha="center", color=TOTAL_COLOR, fontsize=12)
    ax.set(xlim=(-0.085, 0.085), ylim=(-0.085, 0.085),
           xticks=[-0.05, 0, 0.05], yticks=[-0.05, 0, 0.05])
    ax.set_title(r"Vector sum at $t=2$ s", color=INK, fontsize=12)

    for suffix in ("svg", "png"):
        fig.savefig(output/f"modal-two-mass-phase-portraits.{suffix}", dpi=180)
    plt.close(fig)


def main():
    plt.rcParams.update({"font.size": 11, "mathtext.fontset": "cm",
                         "svg.fonttype": "path", "svg.hashsalt": "aa312-modal-sum"})
    output = Path(__file__).resolve().parents[1]/"figs"
    draw_setup_and_modes(output)
    draw_time_responses(output)
    draw_displacement_trajectory(output)
    print("Generated the two-mass setup, mode shapes, modal response sums, and the displacement trajectory.")


if __name__ == "__main__":
    main()
