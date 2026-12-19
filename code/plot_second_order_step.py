"""Plot normalized second-order step responses for Chapter 5."""

import os
from pathlib import Path
import tempfile

os.environ.setdefault("MPLCONFIGDIR", str(Path(tempfile.gettempdir()) / "aa312-matplotlib"))

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def main():
    t = np.linspace(0, 20, 4001)  # Normalized time omega_n * t.
    plt.rcParams.update({"font.size": 11, "svg.fonttype": "none"})
    fig, ax = plt.subplots(figsize=(8, 4.5), layout="constrained")
    fig.set_facecolor("#f8fafc")
    ax.set_facecolor("#ffffff")
    ax.axhspan(0.98, 1.02, color="#cbd5e1", alpha=0.6, label="2% settling band")
    ax.axhline(1, color="#64748b", ls="--", lw=1)
    for zeta, color in zip((0.2, 0.5, 0.7, 1.0),
                           ("#2563eb", "#b45309", "#15803d", "#7c3aed")):
        if zeta == 1:
            x = 1 - (1 + t) * np.exp(-t)
        else:
            wd = np.sqrt(1 - zeta**2)
            x = 1 - np.exp(-zeta*t) * (np.cos(wd*t) + zeta/wd*np.sin(wd*t))
        assert abs(x[0]) < 1e-12
        if zeta < 1:
            expected_peak = 1 + np.exp(-np.pi*zeta/np.sqrt(1-zeta**2))
            assert abs(x.max() - expected_peak) < 1e-5
        ax.plot(t, x, color=color, lw=2, label=rf"$\zeta={zeta:g}$")
    ax.set(xlim=(0, 20), ylim=(0, 1.6), xlabel=r"Normalized time $\omega_n t$",
           ylabel=r"Normalized step response $x(t)/K$")
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(color="#e2e8f0", lw=0.7)
    ax.set_axisbelow(True)
    ax.legend(loc="lower right", framealpha=0.95, ncol=2)
    output = Path(__file__).resolve().parents[1] / "figs"
    for suffix in ("svg", "png"):
        fig.savefig(output / f"second-order-step-responses.{suffix}", dpi=180)
    plt.close(fig)
    print("Generated curves; verified initial values and underdamped peak heights.")


if __name__ == "__main__":
    main()
