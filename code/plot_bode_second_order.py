"""Compare second-order pole and zero Bode sketches with damping-dependent curves."""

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
                         "svg.fonttype": "path", "svg.hashsalt": "aa312-bode-second-order"})
    r = np.logspace(-2, 2, 2401)
    damping = (0.1, 0.3, 0.7, 1.0)
    colors = ("#1d4ed8", "#047857", "#7e22ce", "#334155")
    output = Path(__file__).resolve().parents[1] / "figs"

    for kind, sign in (("poles", -1), ("zeros", 1)):
        fig, axes = plt.subplots(2, 1, figsize=(8.2, 5.6), sharex=True,
                                 layout="constrained")
        fig.set_facecolor("#f8fafc")
        for ax in axes:
            ax.set_facecolor("white")
            ax.set_xscale("log")
            ax.set_xlim(r[0], r[-1])
            ax.spines[["top", "right"]].set_visible(False)
            ax.grid(which="major", color="#cbd5e1", lw=0.8)
            ax.grid(which="minor", color="#e2e8f0", lw=0.5)
            ax.axvline(1, color="#64748b", lw=1, ls=":")
            ax.set_axisbelow(True)

        for zeta, color in zip(damping, colors):
            factor = 1 - r*r + 2j*zeta*r
            response = factor if sign == 1 else 1/factor
            magnitude = 20*np.log10(np.abs(response))
            phase = sign*np.angle(factor, deg=True)
            axes[0].plot(r, magnitude, color=color, lw=1.9,
                         label=rf"$\zeta={zeta:g}$")
            axes[1].plot(r, phase, color=color, lw=1.9)

        axes[0].plot(r, sign*np.maximum(0, 40*np.log10(r)),
                     color="#9a3412", lw=1.9, ls="--", label="Magnitude sketch")
        axes[1].plot(r, sign*np.interp(np.log10(r), [-1, 1], [0, 180]),
                     color="#9a3412", lw=1.9, ls="--", label="Rough phase sketch")
        axes[0].set(ylabel="Magnitude (dB)",
                    ylim=(-85, 22) if sign == -1 else (-22, 85))
        axes[0].set_title(rf"Second-order {kind}: $\omega_c=\omega_n$", fontsize=13)
        axes[1].set(ylabel="Phase (deg)",
                    xlabel=r"Normalized frequency $\omega/\omega_c$",
                    ylim=(-195, 15) if sign == -1 else (-15, 195),
                    yticks=[-180, -90, 0] if sign == -1 else [0, 90, 180])
        axes[0].legend(loc="lower left" if sign == -1 else "upper left",
                       fontsize=9, ncol=2, framealpha=0.95)
        axes[1].legend(loc="lower left" if sign == -1 else "upper left",
                       fontsize=9, framealpha=0.95)
        for suffix in ("svg", "png"):
            fig.savefig(output / f"bode-block-second-order-{kind}.{suffix}", dpi=180)
        plt.close(fig)
    print("Generated second-order pole and zero plots for four damping ratios.")


if __name__ == "__main__":
    main()
