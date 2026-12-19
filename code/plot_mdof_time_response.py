"""Separate initial-state and forced responses of the two-mass MDOF model."""

import os
from pathlib import Path
import tempfile

os.environ.setdefault("MPLCONFIGDIR", str(Path(tempfile.gettempdir()) / "aa312-matplotlib"))

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.linalg import expm


def model():
    """SI units: masses 1, springs 1, damping 0.4; input acts on mass 2."""
    A = np.array([[0, 0, 1, 0],
                  [0, 0, 0, 1],
                  [-2, 1, -0.8, 0.4],
                  [1, -1, 0.4, -0.4]], dtype=float)
    B = np.array([0, 0, 0, 1], dtype=float)
    initial = np.array([0.1, 0, 0, 0], dtype=float)
    force = 0.1
    equilibrium = np.linalg.solve(A, -B*force)
    return A, B, initial, force, equilibrium


def main():
    plt.rcParams.update({"font.size": 11, "mathtext.fontset": "cm",
                         "svg.fonttype": "path", "svg.hashsalt": "aa312-mdof-time"})
    A, B, initial, force, equilibrium = model()
    t = np.linspace(0, 50, 1601)
    transition = np.array([expm(A*time) for time in t])
    initial_response = transition @ initial
    forced_response = equilibrium - transition @ equilibrium
    total = initial_response + forced_response

    fig, axes = plt.subplots(2, 1, figsize=(8.4, 5.6), sharex=True,
                             layout="constrained")
    fig.set_facecolor("#f8fafc")
    for index, ax in enumerate(axes):
        ax.set_facecolor("white")
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(color="#cbd5e1", lw=0.8)
        ax.set_axisbelow(True)
        ax.axhline(equilibrium[index], color="#64748b", ls=":", lw=1.3,
                   label="Equilibrium displacement")
        ax.plot(t, initial_response[:, index], color="#7e22ce", ls="--", lw=1.7,
                label="Initial-state response")
        ax.plot(t, forced_response[:, index], color="#047857", ls="-.", lw=1.7,
                label="Forced response")
        ax.plot(t, total[:, index], color="#1d4ed8", lw=2.2, label="Total response")
        ax.set(ylabel=rf"$x_{index+1}(t)$ (m)", xlim=(0, 50))
        ax.set_title(f"Displacement of mass {index+1}", fontsize=12)
    axes[0].legend(loc="upper right", ncol=2, fontsize=8.5, framealpha=0.95)
    axes[1].set_xlabel("Time (s)")
    output = Path(__file__).resolve().parents[1]/"figs"
    for suffix in ("svg", "png"):
        fig.savefig(output/f"mdof-time-response-components.{suffix}", dpi=180)
    plt.close(fig)
    print("Generated the two-mass initial-state, forced, and total time responses.")


if __name__ == "__main__":
    main()
