"""Build four complete Bode sketches by adding their individual block sketches."""

import os
from pathlib import Path
import tempfile

os.environ.setdefault("MPLCONFIGDIR", str(Path(tempfile.gettempdir()) / "aa312-matplotlib"))

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def examples():
    """Return normalized factors, plot ranges, and independent polynomial forms."""
    return [
        dict(name="real-factors", title="Gain, real zero, and two real poles",
             limits=(0.02, 1e4), numerator=[100, 200], denominator=[1, 110, 1000],
             blocks=[("gain", 0.2), ("zero", 2), ("pole", 10), ("pole", 100)]),
        dict(name="integrator", title="An integrator sets the starting slope and phase",
             limits=(0.1, 1e4), numerator=[100, 1000], denominator=[1, 100, 0],
             blocks=[("gain", 10), ("origin", -1), ("zero", 10), ("pole", 100)]),
        dict(name="second-order", title="A lightly damped pole pair and a real zero",
             limits=(0.05, 2000), numerator=[5, 100], denominator=[1, 2, 25],
             blocks=[("gain", 4), ("pair", 5, 0.2), ("zero", 20)]),
        dict(name="rhp-zero", title="A right-half-plane zero changes the phase check",
             limits=(0.02, 2000), numerator=[-250, 500], denominator=[1, 25, 100],
             blocks=[("gain", -5), ("rhp-zero", 2), ("pole", 5), ("pole", 20)]),
    ]


def contribution(w, block):
    """Return complex response, continuous phase, and magnitude/phase sketches."""
    kind, value, *extra = block
    if kind == "gain":
        response = np.full(w.shape, value, dtype=complex)
        phase = np.full(w.shape, -180.0 if value < 0 else 0.0)
        magnitude = np.full(w.shape, 20*np.log10(abs(value)))
        return response, phase, magnitude, phase, rf"Gain ${value:g}$"
    if kind == "origin":
        response = (1j*w)**value
        phase = np.full(w.shape, value*90.0)
        return response, phase, 20*np.log10(abs(response)), phase, r"Integrator $1/s$"

    r = w/value
    ramp = np.interp(np.log10(r), [-1, 1], [0, 90])
    magnitude = np.maximum(0, 20*np.log10(r))
    if kind == "pair":
        zeta = extra[0]
        response = 1/(1-r*r+2j*zeta*r)
        label = rf"Pole pair: $\omega_n={value:g}$, $\zeta={zeta:g}$"
        return response, np.angle(response, deg=True), -2*magnitude, -2*ramp, label
    if kind == "pole":
        response = 1/(1+1j*r)
        return response, np.angle(response, deg=True), -magnitude, -ramp, rf"Pole at $-{value:g}$"
    if kind == "zero":
        response = 1+1j*r
        return response, np.angle(response, deg=True), magnitude, ramp, rf"Zero at $-{value:g}$"
    if kind == "rhp-zero":
        response = -1+1j*r
        return response, np.angle(response, deg=True), magnitude, 180-ramp, rf"Zero block $(s-{value:g})/{value:g}$"
    raise ValueError(f"Unknown building block: {kind}")


def main():
    plt.rcParams.update({"font.size": 11, "mathtext.fontset": "cm",
                         "svg.fonttype": "path", "svg.hashsalt": "aa312-bode-combined"})
    output = Path(__file__).resolve().parents[1]/"figs"
    colors = ("#64748b", "#047857", "#7e22ce", "#be123c")
    for example in examples():
        w = np.logspace(*np.log10(example["limits"]), 3201)
        total = np.ones(w.shape, dtype=complex)
        exact_phase = np.zeros(w.shape)
        sketch_mag = np.zeros(w.shape)
        sketch_phase = np.zeros(w.shape)
        fig, axes = plt.subplots(2, 1, figsize=(9.2, 6.7), sharex=True,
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
        for block, color in zip(example["blocks"], colors):
            response, phase, mag_line, phase_line, label = contribution(w, block)
            total *= response
            exact_phase += phase
            sketch_mag += mag_line
            sketch_phase += phase_line
            axes[0].plot(w, mag_line, color=color, lw=1.3, ls=":", label=label)
            axes[1].plot(w, phase_line, color=color, lw=1.3, ls=":")
            if block[0] not in ("gain", "origin"):
                for ax in axes:
                    ax.axvline(block[1], color="#94a3b8", lw=0.8, ls="--", alpha=0.6)
        axes[0].plot(w, 20*np.log10(abs(total)), color="#1d4ed8", lw=2.3,
                     label="Exact combined response")
        axes[1].plot(w, exact_phase, color="#1d4ed8", lw=2.3)
        axes[0].plot(w, sketch_mag, color="#9a3412", lw=2, ls="--", label="Sum of sketches")
        axes[1].plot(w, sketch_phase, color="#9a3412", lw=2, ls="--", label="Sum of sketches")
        axes[0].set(ylabel="Magnitude (dB)", title=example["title"])
        axes[1].set(ylabel="Phase (deg)", xlabel=r"Angular frequency $\omega$ (rad/s)")
        if example["name"] == "rhp-zero":
            axes[1].set_yticks([-270, -180, -90, 0, 90, 180])
        axes[0].legend(loc="best", fontsize=8.5, ncol=2, framealpha=0.95)
        axes[1].legend(loc="best", fontsize=9, framealpha=0.95)
        for suffix in ("svg", "png"):
            fig.savefig(output/f"bode-combined-{example['name']}.{suffix}", dpi=180)
        plt.close(fig)
    print("Generated four worked-example plots with block contributions and combined sketches.")


if __name__ == "__main__":
    main()
