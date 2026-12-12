#!/usr/bin/env python3
"""Render angular mode shapes, hydrogen radial nodes, and AQUAL mode mixing."""

from itertools import combinations, product
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgb
from matplotlib.lines import Line2D
import numpy as np

from verify_aqual_angular_geometry import harmonic_atlas, quadrupole_on_annulus


OUT = Path(__file__).resolve().parent / "figures"
PAPER = "#F6F7F5"
INK = "#172D40"
MUTED = "#4B6274"
TEAL = "#008E91"
AMBER = "#BA561B"
BLUE = "#244E78"
LIGHT_GRID = "#D9E2E5"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "figure.facecolor": PAPER,
    "axes.facecolor": PAPER,
    "axes.edgecolor": LIGHT_GRID,
    "axes.labelcolor": INK,
    "text.color": INK,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "pdf.fonttype": 42,
})


def heading(fig, title, subtitle):
    fig.text(0.056, 0.946, title, fontsize=22, fontweight="bold", va="top")
    fig.text(0.056, 0.863, subtitle, fontsize=10.5, color=MUTED, va="top")


def sign_key(fig, y=0.056):
    handles = [
        Line2D([], [], marker="o", linestyle="", markerfacecolor=color, markeredgewidth=0,
               markersize=8, label=label)
        for color, label in ((TEAL, "Positive amplitude"), (AMBER, "Negative amplitude"))
    ]
    fig.legend(handles=handles, loc="center left", bbox_to_anchor=(0.05, y), ncols=2, frameon=False)


def angular_mesh():
    theta, phi = np.meshgrid(np.linspace(0, np.pi, 101), np.linspace(0, 2*np.pi, 201), indexing="ij")
    return np.array([np.sin(theta)*np.cos(phi), np.sin(theta)*np.sin(phi), np.cos(theta)])


def lobe(ax, unit, amplitude, *, view=(20, 36)):
    value = np.broadcast_to(amplitude, unit.shape[1:])
    radius = np.abs(value)/np.max(np.abs(value))
    point = unit * radius
    base = np.where((value >= 0)[..., None], to_rgb(TEAL), to_rgb(AMBER))
    du, dv = np.gradient(point, axis=(1, 2))
    normal = np.cross(du, dv, axisa=0, axisb=0)
    length = np.maximum(np.linalg.norm(normal, axis=-1), 1e-13)
    lighting = np.clip((normal @ np.array([0.47, 0.38, 0.79]))/length, -1, 1)
    intensity = 0.70 + 0.25*lighting
    colors = base * intensity[..., None] + (1 - intensity[..., None])
    ax.plot_surface(*point, rcount=90, ccount=150, facecolors=colors, shade=False,
                    linewidth=0, antialiased=False, rasterized=True)
    ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-1, 1))
    ax.set_box_aspect((1, 1, 1), zoom=1.22)
    ax.set_proj_type("ortho")
    ax.view_init(*view)
    ax.set_axis_off()


def save(fig, stem):
    OUT.mkdir(exist_ok=True)
    fig.savefig(OUT / f"{stem}.png", dpi=220)
    fig.savefig(OUT / f"{stem}.pdf", dpi=240, metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)


def atlas_figure(unit):
    fig = plt.figure(figsize=(13.2, 7.3))
    heading(fig, "AQUAL and atomic orbitals share an angular basis",
            "Real spherical harmonics on a sphere. Radius shows normalized |Y| and color shows its sign.")
    grid = fig.add_gridspec(2, 5, left=0.047, right=0.96, bottom=0.12, top=0.815,
                           wspace=0.06, hspace=0.20)
    for slot, (name, degree, pattern) in zip(grid, harmonic_atlas(*unit)):
        row, column = slot.rowspan.start, slot.colspan.start
        ax = fig.add_subplot(grid[row, column], projection="3d")
        view = (23, 47) if degree >= 2 else (21, 39)
        lobe(ax, unit, pattern, view=view)
        ax.text2D(0.5, -0.005, f"{name}   ·   $\\ell={degree}$", fontsize=11,
                  ha="center", transform=ax.transAxes, color=INK)
    sign_key(fig)
    fig.text(0.947, 0.055, r"$xyz$ is invariant under tetrahedral rotations. "
             r"The cubic $\ell=4$ mode survives both tetrahedra.", ha="right",
             va="center", fontsize=9, color=MUTED)
    save(fig, "angular-mode-atlas")


def radial_figure():
    fig = plt.figure(figsize=(12.1, 5.4))
    heading(fig, "One angular shape, two radial states",
            r"Hydrogen $1s$ and $2s$ share the constant angular mode. Their radial wavefunctions differ.")
    gs = fig.add_gridspec(1, 2, left=0.078, right=0.956, top=0.755, bottom=0.18,
                          wspace=0.31)
    r = np.linspace(0, 14, 650)
    one_s = 2*np.exp(-r)
    two_s = (2-r)*np.exp(-r/2)/(2*np.sqrt(2))
    left, right = (fig.add_subplot(gs[0, i]) for i in range(2))
    for ax in (left, right):
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(alpha=0.9, color=LIGHT_GRID, lw=0.8)
        ax.set_xlabel(r"Radius $r/a_{\mathrm{B}}$")
        ax.set_xlim(0, 14)
    left.plot(r, one_s, color=TEAL, lw=2.7, label=r"$1s$")
    left.plot(r, two_s, color=AMBER, lw=2.7, label=r"$2s$")
    left.axhline(0, color=MUTED, lw=0.9)
    left.axvline(2, linestyle=":", color=AMBER, lw=1.25)
    left.scatter([2], [0], color=AMBER, zorder=4)
    left.annotate("2s radial node", (2, 0), (4.1, 0.4), color=AMBER,
                  arrowprops={"arrowstyle": "-", "color": AMBER}, fontsize=10)
    left.set_ylabel(r"Signed amplitude $R_{n0}$   ($a_{\mathrm{B}}^{-3/2}$)")
    left.legend(loc="upper right", frameon=False)
    left.set_title("Radial wavefunctions", loc="left", fontweight="bold", fontsize=11, pad=12)

    right.plot(r, r*r*one_s**2, color=TEAL, lw=2.7)
    right.plot(r, r*r*two_s**2, color=AMBER, lw=2.7)
    right.fill_between(r, 0, r*r*one_s**2, color=TEAL, alpha=0.11)
    right.fill_between(r, 0, r*r*two_s**2, color=AMBER, alpha=0.13)
    right.set_ylim(bottom=0)
    right.set_ylabel(r"Radial probability density   ($a_{\mathrm{B}}^{-1}$)")
    right.set_title("Probability in a spherical shell", loc="left", fontweight="bold", fontsize=11, pad=12)
    fig.text(0.078, 0.035, r"Analytic hydrogen wavefunctions. $a_{\mathrm{B}}$ is the Bohr radius.",
             fontsize=9, color=MUTED)
    save(fig, "hydrogen-radial-nodes")


def tetrahedral_figure(unit):
    fig = plt.figure(figsize=(12.5, 5.25))
    heading(fig, "From the dual tetrahedra to their invariant harmonics",
            r"Along each body diagonal, $xyz$ reads the tetrahedron's parity. The degree-four harmonic reads both alike.")
    grid = fig.add_gridspec(1, 3, left=0.064, right=0.952, top=0.76, bottom=0.16, wspace=0.18)
    axes = [fig.add_subplot(grid[0, i], projection="3d") for i in range(3)]
    view = (18, 26)
    cube = np.array(list(product([-1, 1], repeat=3)))/np.sqrt(3)
    for start, end in combinations(cube, 2):
        if np.count_nonzero(start != end) == 1:
            axes[0].plot(*np.array([start, end]).T, color="#BFCBD0", lw=0.8)
    for sign, color in ((1, TEAL), (-1, AMBER)):
        points = cube[np.sign(np.prod(cube, axis=1)) == sign]
        for start, end in combinations(points, 2):
            axes[0].plot(*np.array([start, end]).T, color=color, lw=1.6, alpha=0.80)
        axes[0].scatter(*points.T, color=color, s=28, depthshade=False)
    axes[0].set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-1, 1))
    axes[0].set_box_aspect((1, 1, 1), zoom=1.30)
    axes[0].set_proj_type("ortho")
    axes[0].view_init(*view)
    axes[0].set_axis_off()
    lobe(axes[1], unit, np.prod(unit, axis=0), view=view)
    lobe(axes[2], unit, np.sum(unit**4, axis=0) - 3/5, view=view)
    for ax, label in zip(axes, ("Interlocking tetrahedra", r"$xyz$  ·  $\ell=3$",
                                r"$x^4+y^4+z^4-3/5$  ·  $\ell=4$")):
        ax.text2D(0.5, -0.03, label, ha="center", transform=ax.transAxes, fontsize=11)
    sign_key(fig, y=0.074)
    fig.text(0.947, 0.074, "Lobes show normalized angular amplitude on the unit sphere.",
             fontsize=9, color=MUTED, ha="right", va="center")
    save(fig, "tetrahedral-harmonics")


def mixing_figure(unit):
    fig = plt.figure(figsize=(12.7, 5.2))
    heading(fig, "A dipole drives a quadrupole inside the annulus",
            r"Static AQUAL with $\mu=x/(1+x)$ and purely dipolar changes prescribed on both spheres.")
    grid = fig.add_gridspec(1, 3, width_ratios=[1, 1, 2.2], left=0.054, right=0.954,
                            top=0.76, bottom=0.17, wspace=0.25)
    dipole, quadrupole = (fig.add_subplot(grid[0, i], projection="3d") for i in (0, 1))
    lobe(dipole, unit, -unit[2])
    lobe(quadrupole, unit, (3*unit[2]**2-1)/2)
    dipole.set_title(r"Order $\epsilon$ · $-P_1$", fontweight="bold", fontsize=11)
    quadrupole.set_title(r"Order $\epsilon^2$ · $P_2$", fontweight="bold", fontsize=11)
    sign_key(fig, y=0.086)

    ax = fig.add_subplot(grid[0, 2])
    r, w = quadrupole_on_annulus(1, 8)
    ax.plot(r, w, color=BLUE, lw=2.7)
    ax.fill_between(r, w, 0, color=TEAL, alpha=0.13)
    ax.scatter(r[[0, -1]], [0, 0], color=BLUE, clip_on=False, zorder=5)
    ax.set(xlabel=r"Radius $r/R_*$", ylabel=r"Induced coefficient $W_2(r)$", xlim=(1, 8), ylim=(0, 0.060))
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(color=LIGHT_GRID, lw=0.8)
    ax.set_title("Quadrupole amplitude", loc="left", fontweight="bold", fontsize=11, pad=12)
    ax.annotate("zero at both boundaries", (8, 0), (4.5, 0.018), fontsize=9, color=MUTED,
                arrowprops={"arrowstyle": "-", "color": MUTED})
    save(fig, "dipole-quadrupole-mixing")


if __name__ == "__main__":
    sphere = angular_mesh()
    atlas_figure(sphere)
    tetrahedral_figure(sphere)
    radial_figure()
    mixing_figure(sphere)
