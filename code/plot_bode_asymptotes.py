"""Compare exact first-order Bode curves with their asymptotic sketches."""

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
                         "svg.fonttype": "path", "svg.hashsalt": "aa312-bode-asymptotes"})
    wc = 1.0  # Corner angular frequency (rad/s).
    w = np.logspace(-2, 2, 1601)
    r = w/wc
    G = 1/(1+1j*r)
    magnitude = 20*np.log10(np.abs(G))
    phase = np.angle(G, deg=True)
    magnitude_sketch = np.where(r<=1, 0, -20*np.log10(r))
    phase_sketch = np.interp(np.log10(r), [-1, 1], [0, -90])

    fig, axes = plt.subplots(2, 1, figsize=(8.2, 6.0), sharex=True,
                             layout="constrained")
    fig.set_facecolor("#f8fafc")
    blue, orange = "#1d4ed8", "#9a3412"
    for ax in axes:
        ax.set_facecolor("white")
        ax.set_xscale("log")
        ax.set_xlim(0.01, 100)
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(which="major", color="#cbd5e1", lw=0.8)
        ax.grid(which="minor", color="#e2e8f0", lw=0.5)
        ax.axvline(wc, color="#64748b", lw=1, ls=":")
        ax.set_axisbelow(True)

    axes[0].plot(w, magnitude, color=blue, lw=2.1, label="Exact magnitude")
    axes[0].plot(w, magnitude_sketch, color=orange, lw=1.9, ls="--",
                 label="Asymptotic magnitude sketch")
    axes[0].plot(wc, -10*np.log10(2), "o", color=blue, ms=5)
    axes[0].annotate(r"$-3.01$ dB at $\omega_c$", (wc, -10*np.log10(2)),
                     xytext=(3.5, 1), fontsize=11, color=blue,
                     arrowprops={"arrowstyle": "->", "color": blue, "lw": 1})
    axes[0].set(ylabel="Magnitude (dB)", ylim=(-43, 7), yticks=[-40, -30, -20, -10, 0])
    axes[0].set_title(r"Low- and high-frequency behavior of $G(s)=1/(s+1)$", fontsize=13)
    axes[0].legend(loc="lower left", fontsize=10, framealpha=0.95)

    # Mark a tenfold frequency interval without obscuring either response curve.
    decade_start, decade_end, decade_y = 0.1, 1.0, -14
    ink = "#334155"
    axes[0].annotate("", (decade_end, decade_y), (decade_start, decade_y),
                     arrowprops={"arrowstyle": "<->", "color": ink, "lw": 1.3})
    for endpoint in (decade_start, decade_end):
        axes[0].plot([endpoint, endpoint], [decade_y-1.3, decade_y+1.3],
                     color=ink, lw=1.1)
    axes[0].text(np.sqrt(decade_start*decade_end), decade_y-3,
                 r"1 decade: $0.1\rightarrow1$ rad/s"+"\n"+r"frequency $\times10$",
                 ha="center", va="top", fontsize=10, color=ink,
                 bbox={"facecolor": "white", "edgecolor": "none", "alpha": 0.95, "pad": 2})

    axes[1].plot(w, phase, color=blue, lw=2.1, label="Exact phase")
    axes[1].plot(w, phase_sketch, color=orange, lw=1.9, ls="--",
                 label="Straight-line phase sketch")
    axes[1].plot(wc, -45, "o", color=blue, ms=5)
    axes[1].set(ylabel="Phase (deg)", xlabel=r"Angular frequency $\omega$ (rad/s)",
                ylim=(-100, 10), yticks=[-90, -45, 0])
    axes[1].legend(loc="lower left", fontsize=10, framealpha=0.95)

    assert abs(magnitude[np.argmin(abs(w-wc))]+10*np.log10(2))<1e-12
    assert abs(phase[np.argmin(abs(w-wc))]+45)<1e-12
    output = Path(__file__).resolve().parents[1]/"figs"
    for suffix in ("svg", "png"):
        fig.savefig(output/f"bode-first-order-asymptotes.{suffix}", dpi=180)
    plt.close(fig)
    print("Generated the exact and sketched Bode curves; checked the corner magnitude and phase.")


if __name__ == "__main__":
    main()
