"""Generate the finite-impulse and convolution-limit figure for Chapter 2."""

import os
from pathlib import Path
import tempfile

os.environ.setdefault("MPLCONFIGDIR", str(Path(tempfile.gettempdir()) / "aa312-matplotlib"))

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np


def impulse_train(count):
    dt = 4.0 / count
    times = (np.arange(count) + 0.5) * dt
    areas = (0.5 + 0.3 * times) * dt
    return times, areas, dt


def contributions(t, times, areas):
    elapsed = t[:, None] - times[None, :]
    return areas * np.exp(-np.maximum(elapsed, 0)) * (elapsed >= 0)


def continuous_response(t):
    active_time = np.minimum(t, 4.0)
    return (0.3 * active_time + 0.2 * (1 - np.exp(-active_time))) * np.exp(
        -np.maximum(t - 4.0, 0)
    )


def main():
    plt.rcParams.update({
        "font.size": 11,
        "axes.labelsize": 11,
        "axes.titlesize": 12,
        "svg.fonttype": "none",
        "text.color": "#1e293b",
        "axes.labelcolor": "#1e293b",
        "xtick.color": "#334155",
        "ytick.color": "#334155",
        "figure.facecolor": "#f8fafc",
        "axes.facecolor": "#ffffff",
    })
    fig, axes = plt.subplots(3, 2, figsize=(10, 9), sharex=True)
    colors = ["#2563eb", "#b45309", "#15803d", "#7c3aed"]
    reference_color = "#0e7490"
    t = np.linspace(0, 7, 14001)
    reference = continuous_response(t)
    errors = []

    for row, count in enumerate((4, 16, 64)):
        times, areas, dt = impulse_train(count)
        components = contributions(t, times, areas)
        response = components.sum(axis=1)
        errors.append(np.max(np.abs(response - reference)))
        assert np.isclose(areas.sum(), 4.4)
        input_ax, output_ax = axes[row]

        for i, (time, area) in enumerate(zip(times, areas)):
            color = colors[i] if count == 4 else "#2563eb"
            input_ax.vlines(time, 0, area, color=color, lw=1.4)
            input_ax.plot(time, area, marker="^", color=color,
                          markersize=5 if count == 4 else 3)
            if count == 4:
                input_ax.text(time, area + 0.07, f"{area:.2f}",
                              ha="center", color=color, fontsize=10)
                component = components[:, i].copy()
                component[t < time] = np.nan
                output_ax.plot(t, component, color=color, lw=1.1, alpha=0.85)

        output_ax.plot(t, reference, color=reference_color, lw=2.0, ls="--", zorder=4)
        output_ax.plot(t, response, color="#172033", lw=1.7, zorder=3)
        input_ax.set_title(rf"$N={count}$ impulses, $\Delta\tau={dt:g}$", loc="left")
        output_ax.set_title("Individual responses and their sum" if count == 4
                            else "Summed response and continuous limit", loc="left")
        input_ax.set_ylabel(r"Impulse area $a_i$")
        output_ax.set_ylabel(r"Output $x_N(t)$")
        input_ax.set_ylim(-0.06, 1.9)
        output_ax.set_ylim(-0.06, 2.3)
        output_ax.set_yticks([0, 0.5, 1, 1.5, 2])
        for ax in (input_ax, output_ax):
            ax.set_xlim(0, 7)
            ax.set_xticks(np.arange(0, 8))
            ax.grid(axis="y", color="#e2e8f0", lw=0.8)
            ax.set_axisbelow(True)
            ax.spines[["top", "right"]].set_visible(False)
            for side in ("bottom", "left"):
                ax.spines[side].set_color("#94a3b8")
        input_ax.set_yticks([0, 0.5, 1, 1.5])

    assert errors[2] < errors[1] < errors[0], errors
    for ax in axes[-1]:
        ax.set_xlabel(r"Time $t$")
    fig.legend(handles=[
        Line2D([], [], color="#172033", lw=1.7, label="Sum of impulse responses"),
        Line2D([], [], color=reference_color, lw=2, ls="--", label="Continuous-input limit"),
    ], loc="lower center", ncol=2, frameon=False, bbox_to_anchor=(0.5, 0.025))
    fig.text(0.5, 0.012, "Arrow lengths encode impulse areas, not finite signal heights.",
             ha="center", fontsize=10, color="#475569")
    fig.subplots_adjust(left=0.075, right=0.98, top=0.95, bottom=0.12,
                        hspace=0.4, wspace=0.22)
    output = Path(__file__).resolve().parents[1] / "figs"
    for extension in ("svg", "png"):
        fig.savefig(output / f"impulse-superposition-limit.{extension}", dpi=180)
    plt.close(fig)
    print("Verified equal total input area and decreasing response error:", errors)


if __name__ == "__main__":
    main()
