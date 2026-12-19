"""Draw minimal Bode thumbnails for the building-block reference table."""

import os
from pathlib import Path
import tempfile

os.environ.setdefault("MPLCONFIGDIR", str(Path(tempfile.gettempdir()) / "aa312-matplotlib"))

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


BLOCKS = [
    ("positive-gain", "constant", 1, (0, 0)),
    ("lhp-pole", "pole", 1, (0, -90)),
    ("lhp-zero", "zero", 1, (0, 90)),
    ("integrator", "integrator", 1, (-90, -90)),
    ("differentiator", "differentiator", 1, (90, 90)),
    ("negative-gain", "constant", 1, (-180, -180)),
    ("rhp-pole", "pole", 1, (-180, -90)),
    ("rhp-zero", "zero", 1, (180, 90)),
    ("second-order-poles", "pole", 2, (0, -180)),
    ("second-order-zeros", "zero", 2, (0, 180)),
]

INK = "#0f172a"
BLUE = "#1d4ed8"
SURFACE = "#f8fafc"


def setup(ax):
    ax.set(xlim=(0, 1), ylim=(0, 1))
    ax.set_facecolor(SURFACE)
    ax.set_axis_off()


def label(ax, x, y, text, **kwargs):
    ax.text(x, y, text, color=INK, fontsize=10.5, va="center", **kwargs)


def line(ax, x, y):
    ax.plot(x, y, color=BLUE, lw=2.1, solid_capstyle="round")


def magnitude(ax, kind, order):
    setup(ax)
    if kind == "constant":
        line(ax, [0.08, 0.92], [0.48, 0.48])
        label(ax, 0.5, 0.80, r"$20\log_{10}K$", ha="center")
        label(ax, 0.5, 0.18, "0 dB/dec", ha="center")
    elif kind == "pole":
        line(ax, [0.08, 0.48, 0.92], [0.68, 0.68, 0.22])
        label(ax, 0.08, 0.91, "0 dB", ha="left")
        label(ax, 0.70, 0.90, f"−{20*order} dB/dec", ha="center")
        label(ax, 0.95, 0.07, r"$-\infty$", ha="right")
    elif kind == "zero":
        line(ax, [0.08, 0.48, 0.92], [0.24, 0.24, 0.77])
        label(ax, 0.08, 0.07, "0 dB", ha="left")
        label(ax, 0.65, 0.13, f"+{20*order} dB/dec", ha="center")
        label(ax, 0.95, 0.94, r"$+\infty$", ha="right")
    elif kind == "integrator":
        line(ax, [0.12, 0.88], [0.75, 0.22])
        label(ax, 0.05, 0.94, r"$+\infty$", ha="left")
        label(ax, 0.55, 0.83, "−20 dB/dec", ha="center")
        label(ax, 0.95, 0.06, r"$-\infty$", ha="right")
    elif kind == "differentiator":
        line(ax, [0.12, 0.88], [0.22, 0.75])
        label(ax, 0.05, 0.06, r"$-\infty$", ha="left")
        label(ax, 0.45, 0.14, "+20 dB/dec", ha="center")
        label(ax, 0.95, 0.94, r"$+\infty$", ha="right")
    else:
        raise ValueError(kind)


def phase(ax, endpoints):
    setup(ax)
    start, end = endpoints
    if start == end:
        line(ax, [0.08, 0.92], [0.48, 0.48])
        label(ax, 0.50, 0.80, rf"${start}^\circ$", ha="center")
        label(ax, 0.50, 0.18, r"$0^\circ$/dec", ha="center")
        return
    increasing = end > start
    y = [0.22, 0.22, 0.75, 0.75] if increasing else [0.75, 0.75, 0.22, 0.22]
    line(ax, [0.08, 0.30, 0.70, 0.92], y)
    label(ax, 0.04, 0.05 if increasing else 0.95, rf"${start}^\circ$", ha="left")
    label(ax, 0.96, 0.95 if increasing else 0.05, rf"${end}^\circ$", ha="right")
    slope = (end-start)/2
    label(ax, 0.40 if increasing else 0.58, 0.84,
          rf"${slope:+g}^\circ$/dec", ha="center")


def main():
    plt.rcParams.update({"font.size": 10.5, "mathtext.fontset": "cm",
                         "svg.fonttype": "path", "svg.hashsalt": "aa312-bode-summary"})
    output = Path(__file__).resolve().parents[1]/"figs"
    for name, kind, order, endpoints in BLOCKS:
        for plot_type, draw in (("magnitude", lambda ax: magnitude(ax, kind, order)),
                                ("phase", lambda ax: phase(ax, endpoints))):
            fig, ax = plt.subplots(figsize=(2.2, 1.05))
            fig.set_facecolor(SURFACE)
            fig.subplots_adjust(left=0.02, right=0.98, bottom=0.05, top=0.95)
            draw(ax)
            fig.savefig(output/f"bode-summary-{name}-{plot_type}.svg")
            plt.close(fig)

    # A single raster contact sheet is sufficient for visual review of all SVGs.
    fig, axes = plt.subplots(len(BLOCKS), 2, figsize=(6.0, 12.0))
    fig.set_facecolor(SURFACE)
    fig.subplots_adjust(hspace=0.55, wspace=0.35, top=0.98, bottom=0.02)
    for row, (name, kind, order, endpoints) in enumerate(BLOCKS):
        magnitude(axes[row, 0], kind, order)
        phase(axes[row, 1], endpoints)
        axes[row, 0].set_title(name, fontsize=8, loc="left")
    preview = Path(tempfile.gettempdir())/"aa312-bode-summary-review.png"
    fig.savefig(preview, dpi=160)
    plt.close(fig)
    print(f"Generated twenty SVG thumbnails; review sheet: {preview}")


if __name__ == "__main__":
    main()
