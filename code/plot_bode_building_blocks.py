"""Plot exact and sketched Bode contributions for the eight basic factors."""

import os
from pathlib import Path
import tempfile

os.environ.setdefault("MPLCONFIGDIR", str(Path(tempfile.gettempdir()) / "aa312-matplotlib"))

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def building_blocks(w):
    """Use w=omega/omega_c for corner blocks, rad/s otherwise; K=10."""
    phase_ramp = np.interp(np.log10(w), [-1, 1], [0, 90])
    magnitude_ramp = np.maximum(0, 20*np.log10(w))
    return [
        dict(name="positive-gain", title=r"Positive gain: $G(s)=K$, $K=10$",
             response=10+0j*w, phase=0*w, mag_limits=(10,30),
             phase_limits=(-20,20), phase_ticks=[0]),
        dict(name="negative-pole", title=r"LHP pole: $G(s)=a/(s+a)$, $\omega_c=a$",
             response=1/(1+1j*w), mag_sketch=-magnitude_ramp,
             phase_sketch=-phase_ramp, corner=True, mag_limits=(-43,7),
             phase_limits=(-105,15), phase_ticks=[-90,-45,0]),
        dict(name="negative-zero", title=r"LHP zero: $G(s)=(s+a)/a$, $\omega_c=a$",
             response=1+1j*w, mag_sketch=magnitude_ramp,
             phase_sketch=phase_ramp, corner=True, mag_limits=(-7,43),
             phase_limits=(-15,105), phase_ticks=[0,45,90]),
        dict(name="integrator", title=r"Pure integrator: $G(s)=1/s$",
             response=1/(1j*w), mag_limits=(-43,43),
             phase_limits=(-110,-70), phase_ticks=[-90]),
        dict(name="differentiator", title=r"Pure differentiator: $G(s)=s$",
             response=1j*w, mag_limits=(-43,43),
             phase_limits=(70,110), phase_ticks=[90]),
        dict(name="negative-gain", title=r"Negative gain: $G(s)=-K$, $K=10$",
             response=-10+0j*w, phase=-180+0*w, mag_limits=(10,30),
             phase_limits=(-200,-160), phase_ticks=[-180]),
        dict(name="positive-pole", title=r"RHP pole: $G(s)=a/(s-a)$, $\omega_c=a$",
             response=1/(-1+1j*w), mag_sketch=-magnitude_ramp,
             phase_sketch=-180+phase_ramp, corner=True, mag_limits=(-43,7),
             phase_limits=(-195,-75), phase_ticks=[-180,-135,-90]),
        dict(name="positive-zero", title=r"RHP zero: $G(s)=(s-a)/a$, $\omega_c=a$",
             response=-1+1j*w, mag_sketch=magnitude_ramp,
             phase_sketch=180-phase_ramp, corner=True, mag_limits=(-7,43),
             phase_limits=(75,195), phase_ticks=[90,135,180]),
    ]


def main():
    plt.rcParams.update({"font.size": 11, "mathtext.fontset": "cm",
                         "svg.fonttype": "path", "svg.hashsalt": "aa312-bode-blocks"})
    w = np.logspace(-2,2,1601)
    output = Path(__file__).resolve().parents[1]/"figs"
    for block in building_blocks(w):
        magnitude = 20*np.log10(np.abs(block["response"]))
        phase = block.get("phase", np.angle(block["response"],deg=True))
        fig, axes = plt.subplots(2,1,figsize=(8.2,4.8),sharex=True,
                                 layout="constrained")
        fig.set_facecolor("#f8fafc")
        for ax in axes:
            ax.set_facecolor("white")
            ax.set_xscale("log")
            ax.set_xlim(w[0],w[-1])
            ax.spines[["top","right"]].set_visible(False)
            ax.grid(which="major",color="#cbd5e1",lw=0.8)
            ax.grid(which="minor",color="#e2e8f0",lw=0.5)
            ax.set_axisbelow(True)
            if block.get("corner"):
                ax.axvline(1,color="#64748b",lw=1,ls=":")
        is_sketch = "mag_sketch" in block
        label = "Exact magnitude" if is_sketch else "Exact magnitude (also the sketch)"
        axes[0].plot(w,magnitude,color="#1d4ed8",lw=2.1,label=label)
        label = "Exact phase" if is_sketch else "Exact phase (also the sketch)"
        axes[1].plot(w,phase,color="#1d4ed8",lw=2.1,label=label)
        if is_sketch:
            axes[0].plot(w,block["mag_sketch"],color="#9a3412",lw=1.8,ls="--",label="Magnitude sketch")
            axes[1].plot(w,block["phase_sketch"],color="#9a3412",lw=1.8,ls="--",label="Phase sketch")
        axes[0].set(ylabel="Magnitude (dB)",ylim=block["mag_limits"])
        axes[0].set_title(block["title"],fontsize=13)
        frequency_label = (r"Normalized frequency $\omega/\omega_c$"
                           if block.get("corner")
                           else r"Angular frequency $\omega$ (rad/s)")
        axes[1].set(ylabel="Phase (deg)",ylim=block["phase_limits"],yticks=block["phase_ticks"],
                    xlabel=frequency_label)
        for ax in axes:
            ax.legend(loc="best",fontsize=9,framealpha=0.95)
        for suffix in ("svg","png"):
            fig.savefig(output/f"bode-block-{block['name']}.{suffix}",dpi=180)
        plt.close(fig)
    print("Generated exact and sketched Bode plots for all eight building blocks.")


if __name__=="__main__":
    main()
