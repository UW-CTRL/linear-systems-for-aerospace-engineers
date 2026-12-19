"""Recreate the three system-identification examples from module 02, PDF pp. 79-81."""

import os
from pathlib import Path
import tempfile

os.environ.setdefault("MPLCONFIGDIR", str(Path(tempfile.gettempdir()) / "aa312-matplotlib"))

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def examples():
    return [
        dict(name="pole-zero", number=1, limits=(1e-4, 1e3),
             numerator=[100, 1000], denominator=[1, 0.01],
             gain=1e5, origin=0, poles=[0.01], zeros=[10],
             mag_limits=(35, 108), mag_ticks=[40, 60, 80, 100],
             phase_limits=(-100, 10), phase_ticks=[-90, -45, 0],
             slope_labels=[(0.0005, 95, "0 dB/dec"), (0.3, 77, "−20 dB/dec"),
                           (120, 48, "0 dB/dec")]),
        dict(name="integrator-pole-zero", number=2, limits=(1e-4, 1e3),
             numerator=[100, 1000], denominator=[1, 0.01, 0],
             gain=1e5, origin=-1, poles=[0.01], zeros=[10],
             mag_limits=(-30, 198), mag_ticks=[-20, 20, 60, 100, 140, 180],
             phase_limits=(-190, -80), phase_ticks=[-180, -135, -90],
             slope_labels=[(0.0006, 180, "−20 dB/dec"), (0.3, 108, "−40 dB/dec"),
                           (100, 18, "−20 dB/dec")]),
        dict(name="two-poles-zero", number=3, limits=(0.1, 1e5),
             numerator=[0.8, 4000], denominator=[1, 202, 400],
             gain=10, origin=0, poles=[2, 200], zeros=[5000],
             mag_limits=(-112, 32), mag_ticks=[-100, -80, -60, -40, -20, 0, 20],
             phase_limits=(-190, 10), phase_ticks=[-180, -135, -90, -45, 0],
             slope_labels=[(0.35, 13, "0 dB/dec"), (15, 12, "−20 dB/dec"),
                           (1000, -30, "−40 dB/dec"), (27000, -68, "−20 dB/dec")]),
    ]


def main():
    plt.rcParams.update({"font.size": 11, "mathtext.fontset": "cm",
                         "svg.fonttype": "path", "svg.hashsalt": "aa312-sysid"})
    output = Path(__file__).resolve().parents[1]/"figs"
    for example in examples():
        w = np.logspace(*np.log10(example["limits"]), 2801)
        response = np.polyval(example["numerator"], 1j*w)/np.polyval(example["denominator"], 1j*w)
        magnitude = 20*np.log10(abs(response))
        phase = np.rad2deg(np.unwrap(np.angle(response)))
        mag_sketch = 20*np.log10(example["gain"]) + 20*example["origin"]*np.log10(w)
        phase_sketch = np.full(w.shape, 90.0*example["origin"])
        for sign, corners in ((1, example["zeros"]), (-1, example["poles"])):
            for corner in corners:
                ratio = w/corner
                mag_sketch += sign*np.maximum(0, 20*np.log10(ratio))
                phase_sketch += sign*np.interp(np.log10(ratio), [-1, 1], [0, 90])

        fig, axes = plt.subplots(2, 1, figsize=(8.4, 6.0), sharex=True,
                                 layout="constrained")
        fig.set_facecolor("#f8fafc")
        for ax in axes:
            ax.set_facecolor("white")
            ax.set_xscale("log")
            ax.set_xlim(*example["limits"])
            ax.spines[["top", "right"]].set_visible(False)
            ax.grid(which="major", color="#cbd5e1", lw=0.8)
            ax.grid(which="minor", color="#e2e8f0", lw=0.5)
            ax.set_axisbelow(True)
            for corner in sorted(example["poles"]+example["zeros"]):
                ax.axvline(corner, color="#64748b", lw=0.9, ls=":")

        axes[0].plot(w, magnitude, color="#1d4ed8", lw=2.2, label="Response magnitude")
        axes[0].plot(w, mag_sketch, color="#9a3412", lw=1.7, ls="--", label="Magnitude asymptotes")
        axes[1].plot(w, phase, color="#1d4ed8", lw=2.2, label="Response phase")
        axes[1].plot(w, phase_sketch, color="#9a3412", lw=1.7, ls="--", label="Rough phase sketch")
        axes[0].set(ylabel="Magnitude (dB)", ylim=example["mag_limits"],
                    yticks=example["mag_ticks"], title=f"System identification: example {example['number']}")
        axes[1].set(ylabel="Phase (deg)", ylim=example["phase_limits"],
                    yticks=example["phase_ticks"], xlabel=r"Angular frequency $\omega$ (rad/s)")
        for x, y, label in example["slope_labels"]:
            axes[0].text(x, y, label, fontsize=9, color="#334155", ha="center",
                         bbox=dict(facecolor="white", edgecolor="none", alpha=0.9, pad=1.5))
        for corner in sorted(example["poles"]+example["zeros"]):
            axes[1].text(corner, 0.05, f"{corner:g} rad/s", rotation=90,
                         transform=axes[1].get_xaxis_transform(), va="bottom", ha="right",
                         fontsize=9, color="#475569",
                         bbox=dict(facecolor="white", edgecolor="none", alpha=0.85, pad=1))
        axes[0].legend(loc="lower left", fontsize=9, framealpha=0.95)
        phase_legend = {1: "lower left", 2: "lower right", 3: "upper right"}
        axes[1].legend(loc=phase_legend[example["number"]],
                       fontsize=9, framealpha=0.95)
        for suffix in ("svg", "png"):
            fig.savefig(output/f"sysid-{example['name']}.{suffix}", dpi=180)
        plt.close(fig)
    print("Generated the three system-identification Bode examples.")


if __name__ == "__main__":
    main()
