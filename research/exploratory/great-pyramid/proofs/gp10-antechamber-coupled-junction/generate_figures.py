"""Reproduce the four GP-10 SVG figures (repository dark style, as GP-9).

    python generate_figures.py
"""
import math
import re
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import verify_gp10_antechamber_junction as v

ROOT = Path(__file__).resolve().parent
FIG = ROOT / "figures"
FIG.mkdir(exist_ok=True)
NAVY = "#eef5fb"; TEAL = "#59d4b5"; BLUE = "#78bdf0"; GOLD = "#d6a15e"; GRAY = "#b7c9d7"
SURF = "#13283d"; EDGE = "#496075"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "axes.labelcolor": NAVY, "axes.titlecolor": NAVY,
    "text.color": NAVY, "xtick.color": NAVY, "ytick.color": NAVY, "figure.facecolor": SURF,
    "savefig.facecolor": SURF, "axes.facecolor": "none", "svg.fonttype": "path", "grid.color": "#26435a",
    "legend.facecolor": "#1b3a52", "legend.edgecolor": EDGE, "legend.labelcolor": NAVY,
    "axes.edgecolor": GRAY, "axes.spines.top": False, "axes.spines.right": False,
})


def dress(path):
    svg = path.read_text()
    w = float(re.search(r'width="([\d.]+)pt"', svg).group(1))
    h = float(re.search(r'height="([\d.]+)pt"', svg).group(1))
    frame = ('<defs><linearGradient id="gpbg" x2="1" y2="1"><stop stop-color="#102237"/>'
             '<stop offset="1" stop-color="#162f43"/></linearGradient></defs>'
             f'<rect x="0.75" y="0.75" width="{w-1.5:.2f}" height="{h-1.5:.2f}" rx="12" '
             f'fill="url(#gpbg)" stroke="{EDGE}" stroke-width="1.2"/>')
    svg, n = re.subn(r'<g id="patch_1">\s*<path d="[^"]*"\s*style="fill: %s"\s*/>\s*</g>' % SURF,
                     frame, svg, count=1)
    assert n == 1, path
    path.write_text(svg)


def title(fig, head, sub):
    fig.text(.05, .965, head, fontsize=17, fontweight="bold", va="top")
    fig.text(.05, .915, sub, fontsize=10, color=GRAY, va="top")


def save(fig, name, subtitle):
    fig.text(.05, .025, subtitle, fontsize=9, color=GRAY, ha="left", va="bottom", wrap=True)
    fig.subplots_adjust(left=.09, right=.97, top=.79, bottom=.17, wspace=.35)
    fig.savefig(FIG / f"{name}.svg")
    plt.close(fig)
    dress(FIG / f"{name}.svg")


# 01 -- stepped Antechamber section and the analytic band
fe, fo_lo, fo_hi = v.analytic_band()
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 6), gridspec_kw={"width_ratios": [1, 2]})
title(fig, "01  |  The stepped Antechamber section",
      "Wainscot tier (between the wainscots) below, full breadth above; E-W across, height up.")
w1, w2, hw, ht = v.W1_AC / 2, v.W2_AC / 2, v.H_WAINSCOT, v.H_AC
xs = [-w1, w1, w1, w2, w2, -w2, -w2, -w1, -w1]
ys = [0, 0, hw, hw, ht, ht, hw, hw, 0]
a1.fill(xs, ys, color=BLUE, alpha=.19)
a1.plot(xs, ys, color=NAVY, lw=1.8)
a1.axvline(0, color=GRAY, ls=":", lw=1)
a1.set(aspect="equal", xlabel="E-W (m)", ylabel="Height (m)")
a1.set_title("Petrie 1883 section 154", fontsize=10)
a2.axvspan(fe, fo_lo, color=TEAL, alpha=.25, label="guaranteed: >= 2 even, 0 odd modes")
a2.axvline(fe, color=TEAL, lw=1.5)
a2.axvline(fo_lo, color=TEAL, lw=1.5)
a2.axvspan(fo_lo, fo_hi, color=GOLD, alpha=.15, label="first odd cutoff lies here")
a2.axvspan(25.64162, 81.81427, ymin=.05, ymax=.2, color=BLUE, alpha=.45, label="GP-9 gallery band")
a2.axvline(v.C_AIR / (2 * v.H_PASS_MAX), color=GRAY, ls="--", lw=1.2, label="passage cutoff 138.9 Hz")
a2.set(xlim=(0, 160), ylim=(0, 1), xlabel="Frequency (Hz)", yticks=[])
a2.text(fe, .92, f" {fe:.2f}", color=TEAL)
a2.text(fo_lo, .85, f" {fo_lo:.2f}", color=TEAL)
a2.text(fo_hi, .78, f" {fo_hi:.2f}", color=GOLD)
a2.legend(loc="lower right", fontsize=8.5)
a2.set_title("Theorem 1(b): analytic parity-selective band", fontsize=10)
save(fig, "01_section_band", "Bounds are analytic (Rayleigh and slicing); the finite-volume modes (41.45, 90.41 even; "
     "109.91 odd Hz) corroborate them. W1 uses the 41.2-41.45 in midpoint.")

# 02 -- low-passage evanescent decay
fig, ax = plt.subplots(figsize=(11, 6))
title(fig, "02  |  The low passages are single-mode bottlenecks",
      "Amplitude of the first non-planar mode after crossing each passage (Theorem 3).")
f = np.linspace(1, 138, 600)
for (lab, L, W, H, col) in [("P1 (52.0 in, illustrative)", v.L_P1, v.W_P1, v.H_P1, BLUE),
                            ("P2 (100.5 in, illustrative)", v.L_P2, v.W_P2, v.H_P2, TEAL)]:
    lam = (math.pi / max(W, H)) ** 2
    k = 2 * np.pi * f / v.C_AIR
    ax.semilogy(f, np.exp(-L * np.sqrt(lam - k ** 2)), color=col, lw=2, label=lab)
ax.axvspan(25.64162, 81.81427, color=BLUE, alpha=.12, label="GP-9 gallery band")
ax.axvline(120, color=GOLD, ls="--", lw=1.2, label="top of GP-7's 89-mode band")
ax.set(xlabel="Frequency (Hz)", ylabel="Evanescent amplitude factor", xlim=(0, 140))
ax.grid(True, which="both", alpha=.4)
ax.legend(loc="upper left", fontsize=9)
save(fig, "02_passage_decay", "Rigid rectangular passages; the plane wave alone propagates below "
     "c/(2 max(W, H)). Passage dimensions are illustrative until Petrie sections 47-51 are transcribed.")

# 03 -- bright/dark ratio across doorway offsets
fig, ax = plt.subplots(figsize=(11, 6))
title(fig, "03  |  Bright and dark states at the off-axis doorway",
      "|g(2,2,k) / g(4,1,k)| = |I2 / I4| for every k, as a function of the doorway's offset from the E wall.")
offs = np.linspace(0.0, v.L_KC / 2 - v.W_P2, 400)
i2 = np.array([v.kc_integral_1d(2, o, o + v.W_P2, v.L_KC) for o in offs])
i4 = np.array([v.kc_integral_1d(4, o, o + v.W_P2, v.L_KC) for o in offs])
ax.semilogy(offs / v.INCH_TO_M, np.abs(i2 / i4), color=TEAL, lw=2)
r0 = abs(v.kc_doorway_overlap(2, 2, 0) / v.kc_doorway_overlap(4, 1, 0))
ax.plot([10.0], [r0], "o", color=GOLD, ms=8, label=f"illustrative 10 in offset: {r0:.4f}")
ax.set(xlabel="Doorway offset from E wall (in)", ylabel="|g(2,2,k) / g(4,1,k)|")
ax.grid(True, which="both", alpha=.4)
ax.legend(fontsize=9)
save(fig, "03_bright_dark", "Rank-one doorway loading on each degenerate doublet: one combination couples "
     "(bright), the orthogonal one has zero monopole flux (dark). Doorway width 41.5 in, illustrative.")

# 04 -- full chain transmission
fig, ax = plt.subplots(figsize=(11, 6))
title(fig, "04  |  Plane-wave transmission of the full chain",
      "Gallery -> P1 -> Antechamber (three groove compliances) -> P2 -> King's Chamber, lossless 1D model.")
freqs = np.linspace(5, 138, 4000)
t12, t21 = [], []
a_ac = v.W1_AC * v.H_WAINSCOT + v.W2_AC * (v.H_AC - v.H_WAINSCOT)
for fr in freqs:
    k = 2 * math.pi * fr / v.C_AIR
    y = k * v.GROOVE_VOL_PAIR
    m = (v.transfer_duct(v.A_GG, v.L_GG, k) @ v.transfer_duct(v.W_P1 * v.H_P1, v.L_P1, k)
         @ v.transfer_duct(a_ac, .30 * v.L_AC, k) @ v.transfer_shunt(y)
         @ v.transfer_duct(a_ac, .23 * v.L_AC, k) @ v.transfer_shunt(y)
         @ v.transfer_duct(a_ac, .23 * v.L_AC, k) @ v.transfer_shunt(y)
         @ v.transfer_duct(a_ac, .24 * v.L_AC, k) @ v.transfer_duct(v.W_P2 * v.H_P2, v.L_P2, k)
         @ v.transfer_duct(v.W_KC * v.H_KC, v.L_KC, k))
    s = v.transfer_to_scattering(m, v.A_GG, v.W_KC * v.H_KC)
    t12.append(abs(s[0, 1]) ** 2)
    t21.append(abs(s[1, 0]) ** 2)
ax.plot(freqs, t21, color=TEAL, lw=1.4, label="|S21|^2 (gallery -> King's Chamber)")
ax.plot(freqs, t12, color=GOLD, lw=.8, ls="--", label="|S12|^2 (reverse), identical")
ax.set(xlabel="Frequency (Hz)", ylabel="Transmitted power", ylim=(0, 1.05))
ax.grid(True, alpha=.4)
ax.legend(loc="upper right", fontsize=9)
save(fig, "04_chain_transmission", "Reciprocity: the two curves coincide at every frequency (Theorem 6). "
     "Matched semi-infinite leads at both ends are a model choice; real terminations are chambers.")
print("wrote 4 figures to", FIG)
