"""Plot the four-point least-squares example from module 02, slide 121."""

import os
from pathlib import Path
import tempfile

os.environ.setdefault("MPLCONFIGDIR", str(Path(tempfile.gettempdir()) / "aa312-matplotlib"))

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def main():
    plt.rcParams.update({"font.size": 11, "mathtext.fontset": "cm",
                         "svg.fonttype": "path", "svg.hashsalt": "aa312-least-squares"})
    x = np.array([1.0, 2.0, 3.0, 4.0])
    y = np.array([2.10, 3.95, 6.05, 7.98])
    theta = np.linalg.lstsq(x[:, None], y, rcond=None)[0][0]
    residual = y-theta*x
    fig, axes = plt.subplots(1, 2, figsize=(9.1, 3.6), layout="constrained")
    fig.set_facecolor("#f8fafc")
    for ax in axes:
        ax.set_facecolor("white")
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(axis="y", color="#e2e8f0", lw=0.8)
        ax.set_axisbelow(True)
    xx = np.linspace(0, 4.3, 200)
    axes[0].plot(xx, theta*xx, color="#1d4ed8", lw=2,
                 label=rf"Fit: $\widehat{{y}}={theta:.5f}x$")
    axes[0].scatter(x, y, s=45, color="#9a3412", edgecolor="white", zorder=3,
                    label="Measurements")
    axes[0].set(xlim=(0, 4.4), ylim=(0, 9), xlabel=r"Predictor $x$", ylabel=r"Target $y$",
                title="Least-squares line through the origin")
    axes[0].legend(loc="upper left", fontsize=9, frameon=False)
    axes[1].axhline(0, color="#64748b", lw=1)
    axes[1].vlines(np.arange(1, 5), 0, residual, color="#9a3412", lw=2)
    axes[1].scatter(np.arange(1, 5), residual, color="#9a3412", s=40, zorder=3)
    axes[1].set(xlim=(0.5, 4.5), ylim=(-0.075, 0.12), xticks=[1, 2, 3, 4],
                xlabel=r"Sample $i$", ylabel=r"Residual $r_i=y_i-\widehat{y}_i$",
                title="The remaining prediction errors")
    output = Path(__file__).resolve().parents[1]/"figs"
    for suffix in ("svg", "png"):
        fig.savefig(output/f"sysid-least-squares.{suffix}", dpi=180)
    plt.close(fig)
    print(f"slope={theta:.9f}; squared error={residual@residual:.9f}")


if __name__ == "__main__":
    main()
