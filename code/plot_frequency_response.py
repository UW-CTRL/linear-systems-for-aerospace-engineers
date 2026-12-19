"""Generate the time-domain figures for the Frequency response chapter."""

import os
from pathlib import Path
import tempfile

os.environ.setdefault("MPLCONFIGDIR", str(Path(tempfile.gettempdir()) / "aa312-matplotlib"))

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from draw_modeling_diagrams import Drawing


OUTPUT = Path(__file__).resolve().parents[1] / "figs"
BLUE, ORANGE, GREEN = "#1d4ed8", "#9a3412", "#15803d"


def style_axes(ax):
    ax.set_facecolor("white")
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(color="#e2e8f0", lw=0.7)
    ax.set_axisbelow(True)
    ax.axhline(0, color="#94a3b8", lw=0.8)


def save(fig, name):
    fig.set_facecolor("#f8fafc")
    for suffix in ("svg", "png"):
        fig.savefig(OUTPUT / f"{name}.{suffix}", dpi=180)
    plt.close(fig)


def sinusoidal_superposition():
    t = np.linspace(0, 2, 2001)
    w0 = 2*np.pi
    components = [np.sin(w0*t), 0.4*np.sin(2*w0*t+np.pi/3), 0.2*np.cos(3*w0*t)]
    labels = [r"$\sin(\omega_0 t)$", r"$0.4\sin(2\omega_0 t+\pi/3)$",
              r"$0.2\cos(3\omega_0 t)$"]
    fig, axes = plt.subplots(2, 1, figsize=(8.2, 5.4), sharex=True,
                             layout="constrained")
    for ax in axes:
        style_axes(ax)
        ax.set(xlim=(0, 2), xticks=np.arange(0, 2.1, 0.25))
    for component, label, color, linestyle in zip(components, labels,
                                                  (BLUE, ORANGE, GREEN), ("-", "--", "-.")):
        axes[0].plot(t, component, label=label, color=color, ls=linestyle, lw=1.8)
    axes[0].set(ylabel="Component amplitude", ylim=(-1.2, 1.5))
    axes[0].legend(loc="upper right", ncol=3, fontsize=10, framealpha=0.95)
    axes[0].set_title("Three sinusoidal components", fontsize=13)
    combined = np.sum(components, axis=0)
    axes[1].plot(t, combined, color=BLUE, lw=2, label=r"$u(t)$: sum of all three components")
    axes[1].set(xlabel=r"Time $t$ (s)", ylabel=r"Combined input $u(t)$", ylim=(-1.65, 1.65))
    axes[1].legend(loc="upper right", fontsize=10)
    axes[1].set_title("A periodic input with a more complex shape", fontsize=13)
    assert np.allclose(combined[:1001], combined[1000:], atol=1e-12)
    save(fig, "frequency-input-superposition")


def sinusoidal_response():
    t = np.linspace(0, 5, 2501)
    u = np.cos(4*t)
    steady = np.cos(4*t-np.pi/4)/(2*np.sqrt(2))
    x = (np.cos(4*t)+np.sin(4*t)-np.exp(-4*t))/4
    fig, axes = plt.subplots(2, 1, figsize=(8.2, 5.4), sharex=True,
                             layout="constrained")
    for ax in axes:
        style_axes(ax)
        ax.set(xlim=(0, 5), xticks=np.arange(0, 5.1, 0.5))
    axes[0].plot(t, u, color=BLUE, lw=1.9, label=r"$u(t)=\cos(4t)$")
    axes[0].set(ylabel=r"Input $u(t)$", ylim=(-1.3, 1.3))
    axes[0].set_title(r"Input $u(t)=\cos(4t)$ for $G(s)=2/(s+4)$", fontsize=13)
    axes[1].plot(t, x, color=ORANGE, lw=2.1, label=r"Complete response $x(t)$")
    axes[1].plot(t, steady, color=GREEN, lw=1.8, ls="--", label=r"Steady-state response $x_{\mathrm{ss}}(t)$")
    axes[1].set(xlabel=r"Time $t$ (s)", ylabel="Output", ylim=(-0.48, 0.58))
    axes[1].legend(loc="upper right", ncol=2, fontsize=10)
    axes[1].set_title("Same frequency, smaller amplitude, and a phase lag", fontsize=13)
    assert abs(x[0]) < 1e-12
    assert np.allclose(x-steady, -np.exp(-4*t)/4, atol=1e-14)
    # Check the first-order equation xdot + 4x = 2u independently of the phase formula.
    xdot = -np.sin(4*t)+np.cos(4*t)+np.exp(-4*t)
    assert np.allclose(xdot+4*x, 2*u, atol=1e-14)
    save(fig, "frequency-sinusoidal-response")


def sinusoidal_block_diagram():
    d = Drawing(1400, 285, "Sinusoidal steady-state input-output relationship",
                "A unit-amplitude sine input sin omega t enters a stable LTI system with transfer function G(s). The steady-state output is the magnitude of G(i omega) times sin of omega t plus the argument of G(i omega). The output has the same frequency as the input, with amplitude scaling and a phase shift. The transient is omitted.")
    d.text(235, 52, "Input", size=25)
    d.text(1015, 52, "Steady-state output", size=25)
    d.rect(420, 85, 230, 130)
    d.arrow(55, 155, 420, 155)
    d.arrow(650, 155, 1350, 155)
    d.text(235, 120, r"u(t)=\sin(\omega t)", math=True, size=33)
    d.text(535, 148, "G(s)", math=True, size=43)
    d.text(535, 187, "Stable LTI system", size=21)
    d.text(1015, 120,
           r"x_{\mathrm{ss}}(t)=|G(i\omega)|\sin\left(\omega t+\angle G(i\omega)\right)",
           math=True, size=31)
    d.text(700, 260, "Same frequency, with amplitude scaling and a phase shift", size=23)
    d.save("frequency-sinusoidal-block-diagram.svg")


def main():
    plt.rcParams.update({"font.size": 11, "mathtext.fontset": "cm",
                         "svg.fonttype": "path", "svg.hashsalt": "aa312-frequency-response"})
    sinusoidal_superposition()
    sinusoidal_response()
    sinusoidal_block_diagram()
    print("Generated three chapter figures; verified periodicity, the transient, and the response ODE.")


if __name__ == "__main__":
    main()
