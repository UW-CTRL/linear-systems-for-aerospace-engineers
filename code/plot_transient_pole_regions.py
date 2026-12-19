"""Plot second-order pole geometry and illustrative transient constraints."""

import os
from pathlib import Path
import tempfile

os.environ.setdefault("MPLCONFIGDIR", str(Path(tempfile.gettempdir()) / "aa312-matplotlib"))

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Arc
import numpy as np


def main():
    plt.rcParams.update({"font.size": 11, "svg.fonttype": "none"})
    blue, green, purple, orange = "#2563eb", "#15803d", "#7c3aed", "#b45309"
    fig, (geometry, regions) = plt.subplots(1, 2, figsize=(11, 6.7))
    fig.set_facecolor("#f8fafc")
    for ax in (geometry, regions):
        ax.set_facecolor("white")
        ax.set(xlim=(-6, 1.3), ylim=(-4.5, 4.5), aspect="equal",
               xlabel=r"$\operatorname{Re}(s)$", ylabel=r"$\operatorname{Im}(s)$")
        ax.set_xticks([-6, -4, -2, 0])
        ax.set_yticks([-4, -2, 0, 2, 4])
        ax.axhline(0, color="#64748b", lw=1)
        ax.axvline(0, color="#64748b", lw=1)
        ax.grid(color="#e2e8f0", lw=0.6)
        ax.set_axisbelow(True)
        ax.spines[["top", "right"]].set_visible(False)
    geometry.set_title("Pole geometry", weight="bold", pad=14)
    regions.set_title("Example transient specifications", weight="bold", pad=14)

    sigma, wd = 2.0, 3.0
    wn = np.hypot(sigma, wd)
    phi = np.linspace(np.pi/2, 3*np.pi/2, 400)
    geometry.plot(wn*np.cos(phi), wn*np.sin(phi), color=purple, ls=":", lw=1.5)
    geometry.plot([0, -sigma], [0, wd], color=blue, lw=2)
    geometry.plot([0, -sigma], [0, -wd], color=blue, lw=1, alpha=0.3)
    geometry.plot([-sigma, -sigma], [-wd, wd], color="#94a3b8", ls="--", lw=1)
    geometry.plot([-sigma, 0], [wd, wd], color="#94a3b8", ls="--", lw=1)
    geometry.plot([-sigma, -sigma], [wd, -wd], "x", color="#172033", ms=10, mew=2)
    geometry.annotate(r"$p=-\sigma+i\omega_d$", (-sigma, wd), xytext=(-1.65, 3.8),
                      fontsize=12, arrowprops=dict(arrowstyle="-", color="#64748b"))
    geometry.annotate(r"$\bar p=-\sigma-i\omega_d$", (-sigma, -wd),
                      xytext=(-1.65, -2.55), fontsize=12,
                      arrowprops=dict(arrowstyle="-", color="#64748b"))
    geometry.annotate("", (0, -0.4), (-sigma, -0.4),
                      arrowprops=dict(arrowstyle="<->", color=blue))
    geometry.text(-sigma/2, -0.92, r"$\sigma$", ha="center", color=blue, fontsize=14)
    geometry.annotate("", (-2.35, 0), (-2.35, wd),
                      arrowprops=dict(arrowstyle="<->", color=orange))
    geometry.text(-2.7, 1.4, r"$\omega_d$", ha="right", color=orange, fontsize=14)
    geometry.text(-0.6, 1.65, r"$\omega_n=|p|$", color=blue, fontsize=13,
                  bbox=dict(facecolor="white", edgecolor="none", pad=1))
    pole_angle = np.degrees(np.arctan2(wd, -sigma))
    geometry.add_patch(Arc((0, 0), 1.5, 1.5, theta1=pole_angle, theta2=180,
                           color=green, lw=1.7))
    geometry.text(-1.05, 0.42, r"$\theta$", color=green, fontsize=14)
    geometry.text(-5.65, -4.1, r"$\zeta=\cos\theta=\sigma/\omega_n$", fontsize=12)

    # Illustrative targets: ts(2%) <= 2, tr <= 0.6, tp <= pi/2, Mp <= 0.1.
    sigma_min, wn_min, wd_min = 2.0, 3.0, 2.0
    zeta_min = -np.log(0.1)/np.sqrt(np.pi**2 + np.log(0.1)**2)
    slope = np.tan(np.arccos(zeta_min))
    x = np.linspace(-6, 1.3, 700)
    y = np.linspace(-4.5, 4.5, 800)
    xx, yy = np.meshgrid(x, y)
    radius = np.hypot(xx, yy)
    allowed = ((xx <= -sigma_min) & (radius >= wn_min)
               & (np.abs(yy) >= wd_min) & (np.abs(yy) <= -xx*slope))
    regions.contourf(xx, yy, allowed.astype(float), levels=[0.5, 1.5],
                     colors=["#dcfce7"])
    regions.axvline(-sigma_min, color=blue, lw=1.8, ls="--")
    ray_x = np.linspace(-6, 0, 200)
    for sign in (-1, 1):
        regions.plot(ray_x, sign*(-ray_x)*slope, color=green, lw=1.8, ls="--")
        regions.axhline(sign*wd_min, color=orange, lw=1.8, ls="--")
    regions.plot(wn_min*np.cos(phi), wn_min*np.sin(phi), color=purple, lw=1.8, ls="--")
    regions.plot([-3, -3], [2.5, -2.5], "x", color="#172033", ms=9, mew=2)
    regions.annotate("Example pole pair", (-3, 2.5), (-5.7, 3.8), fontsize=10,
                     arrowprops=dict(arrowstyle="-", color="#64748b"))
    regions.text(-5.7, -4.1, "Shading: intersection of the four regions", fontsize=9)
    handles = [
        Line2D([], [], color=blue, ls="--", lw=1.8,
               label=r"Settling: $\sigma\geq2$ ($t_s\approx4/\sigma\leq2$)"),
        Line2D([], [], color=green, ls="--", lw=1.8,
               label=rf"Overshoot: $\zeta\geq{zeta_min:.3f}$ ($M_p\leq10\%$)"),
        Line2D([], [], color=purple, ls="--", lw=1.8,
               label=r"Rise: $\omega_n\geq3$ ($t_r\approx1.8/\omega_n\leq0.6$)"),
        Line2D([], [], color=orange, ls="--", lw=1.8,
               label=r"Peak: $\omega_d\geq2$ ($t_p\leq\pi/2$)"),
    ]
    fig.legend(handles=handles, loc="lower center", ncol=2, frameon=False,
               bbox_to_anchor=(0.5, 0.025), fontsize=10, columnspacing=2)
    fig.subplots_adjust(left=0.075, right=0.98, top=0.92, bottom=0.23, wspace=0.25)
    output = Path(__file__).resolve().parents[1] / "figs"
    for suffix in ("svg", "png"):
        fig.savefig(output / f"transient-pole-regions.{suffix}", dpi=180)
    plt.close(fig)

    assert np.isclose(np.exp(-np.pi*zeta_min/np.sqrt(1-zeta_min**2)), 0.1)
    example_sigma, example_wd = 3.0, 2.5
    example_wn = np.hypot(example_sigma, example_wd)
    assert (example_sigma >= sigma_min and example_wd >= wd_min
            and example_wn >= wn_min and example_sigma/example_wn >= zeta_min)
    print("Verified overshoot boundary and the example pair's membership in the shaded region.")


if __name__ == "__main__":
    main()
