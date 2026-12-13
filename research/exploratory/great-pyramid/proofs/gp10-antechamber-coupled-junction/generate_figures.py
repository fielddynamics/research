"""Reproduce the four GP-10 SVG figures (repository dark style, as GP-9) and the
machine-readable tables in results/.

    python generate_figures.py
"""
import math
import re
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import model as v

ROOT = Path(__file__).resolve().parent
FIG = ROOT / "figures"
RES = ROOT / "results"
FIG.mkdir(exist_ok=True)
RES.mkdir(exist_ok=True)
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



def kof(f):
    return 2 * math.pi * f / v.C


# 01 -- stepped Antechamber section and the analytic band
fe, fo_lo, fo_hi = v.band()
lam, vec, perm, mass, _ = v.section_fv(4)
even, odd, _ = v.classify(lam, vec, perm, mass)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 6), gridspec_kw={"width_ratios": [1, 2.2]})
title(fig, "01  |  The stepped Antechamber section",
      "Looking north: wainscot tier below, full breadth above (Petrie sections 48, 154).")
w1, w2, hw, ht = v.W1_AC / 2, v.W2_AC / 2, v.H_W, v.H_AC
xs = [-w1, w1, w1, w2, w2, -w2, -w2, -w1, -w1]
ys = [0, 0, hw, hw, ht, ht, hw, hw, 0]
a1.fill(xs, ys, color=BLUE, alpha=.19)
a1.plot(xs, ys, color=NAVY, lw=1.8)
a1.axvline(0, color=GRAY, ls=":", lw=1)
a1.set(aspect="equal", xlabel="E-W (m)", ylabel="Height (m)", xlim=(-1.1, 1.1))
a1.text(0, hw / 2, "W1 = 1.050 m", ha="center", fontsize=9)
a1.text(0, (hw + ht) / 2, "W2 = 1.651 m", ha="center", fontsize=9)
a1.annotate("h_w = 2.616 m", (w1, hw), (w1 + .12, 1.4), fontsize=8.5, color=GRAY,
            arrowprops=dict(arrowstyle="-", color=GRAY, lw=.8))
a2.axvspan(fe, fo_lo, ymin=.35, ymax=1, color=TEAL, alpha=.25)
a2.axvspan(fo_lo, fo_hi, ymin=.35, ymax=1, color=GOLD, alpha=.15)
a2.text((fe + fo_lo) / 2, .93, ">= 2 even modes\nno odd mode", ha="center", va="top", color=TEAL, fontsize=9.5)
a2.text((fo_lo + fo_hi) / 2, .93, "first odd\ncutoff here", ha="center", va="top", color=GOLD, fontsize=9)
for x, lab, col, yy in ((fe, "f_e1 <= %.2f" % fe, TEAL, .62), (fo_lo, "f_o1 >= %.2f" % fo_lo, TEAL, .55),
                        (fo_hi, "f_o1 <= %.2f" % fo_hi, GOLD, .48)):
    a2.axvline(x, ymin=.35, color=col, lw=1.4)
    a2.text(x + 1.5, yy, lab, color=col, fontsize=8.5)
for f in even[:2]:
    a2.plot([v.hz(f)] * 2, [.36, .44], color=NAVY, lw=2.2)
a2.plot([v.hz(odd[0])] * 2, [.36, .44], color=GOLD, lw=2.2)
a2.text(v.hz(even[0]) - 1.5, .40, "FV r=4", fontsize=8, ha="right", va="center", color=NAVY)
a2.axvspan(25.64162, 81.81427, ymin=.08, ymax=.2, color=BLUE, alpha=.45)
a2.text(27, .14, "GP-9 gallery band 25.64-81.81 Hz", fontsize=8.5, va="center")
a2.axvline(v.C / (2 * v.H_PASS_MAX), ymax=.3, color=GRAY, ls="--", lw=1.2)
a2.text(v.C / (2 * v.H_PASS_MAX) - 1.5, .25, "passages single-mode\nbelow 138.93 Hz", fontsize=8, color=GRAY, ha="right")
a2.set(xlim=(0, 165), ylim=(0, 1), xlabel="Frequency (Hz)", yticks=[])
a2.spines["left"].set_visible(False)
a2.set_title("Theorem 1(b): analytic parity-selective band", fontsize=10)
save(fig, "01_section_band", "Bounds are analytic. Ticks: mesh-aligned finite-volume modes at r = 4 (even %.2f, %.2f Hz; odd %.2f Hz).\n"
     "W1 is the midpoint of 41.2-41.45 in; h_w is the east wainscot." % (v.hz(even[0]), v.hz(even[1]), v.hz(odd[0])))

# 02 -- low-passage evanescent decay
fig, ax = plt.subplots(figsize=(11, 6))
title(fig, "02  |  The low passages are single-mode bottlenecks",
      "Amplitude of the first non-planar mode after crossing each passage (Theorem 3).")
f = np.linspace(1, 138, 600)
for (lab, L, W, H, col) in [("P1, 52.0 in long (illustrative)", v.L_P1, v.W_P1, v.H_P1, BLUE),
                            ("P2, 100.5 in long (illustrative)", v.L_P2, v.W_P2, v.H_P2, TEAL)]:
    ax.semilogy(f, [v.evanescent(q, L, W, H) for q in f], color=col, lw=2, label=lab)
ax.axvspan(25.64162, 81.81427, color=BLUE, alpha=.12, label="GP-9 gallery band")
ax.axvline(120, color=GOLD, ls="--", lw=1.2, label="top of GP-7's 89-mode band")
ax.set(xlabel="Frequency (Hz)", ylabel="Evanescent amplitude factor", xlim=(0, 140))
ax.grid(True, which="both", alpha=.4)
ax.legend(loc="upper left", fontsize=9)
save(fig, "02_passage_decay", "Rigid rectangular passages: only the plane wave propagates below c/(2 max(W, H)), at least 138.93 Hz\n"
     "for sides <= 48.6 in. Dimensions illustrative until Petrie sections 47-51 are transcribed.")

# 03 -- bright/dark ratio across doorway offsets
fig, ax = plt.subplots(figsize=(11, 6))
title(fig, "03  |  Bright and dark states at the off-axis doorway",
      "|g(2,2,k) / g(4,1,k)| = |I2 / I4| for every k, against the doorway's offset from the east wall.")
offs = np.linspace(0.0, v.L_KC / 2 - v.W_P2, 400)
rat = [abs(v.cos_integral(2, o, o + v.W_P2, v.L_KC) / v.cos_integral(4, o, o + v.W_P2, v.L_KC)) for o in offs]
ax.semilogy(offs / v.INCH, rat, color=TEAL, lw=2)
r0 = abs(v.overlap((2, 2, 0)) / v.overlap((4, 1, 0)))
ax.plot([10.0], [r0], "o", color=GOLD, ms=8, label="illustrative 10 in offset: %.4f" % r0)
ax.set(xlabel="Doorway offset from E wall (in)", ylabel="|g(2,2,k) / g(4,1,k)|")
ax.grid(True, which="both", alpha=.4)
ax.legend(fontsize=9)
save(fig, "03_bright_dark", "Bright state couples, dark state has zero flux. Peaks: (4,1,k) decouples; dip: (2,2,k) decouples.\n"
     "Doorway 41.5 in wide on the north wall, illustrative until Petrie sections 51-52 are transcribed.")

# 04 -- reciprocity of the illustrative chain
freqs = np.linspace(2, 140, 3000)
t21, t12, asym, asym_l = [], [], [], []
for fr in freqs:
    s = v.full_chain(kof(fr))
    sl = v.full_chain(kof(fr), y_extra=-0.05j * v.A_AC)
    t21.append(abs(s[1, 0]) ** 2)
    t12.append(abs(s[0, 1]) ** 2)
    asym.append(max(abs(abs(s[0, 1]) - abs(s[1, 0])), 1e-17))
    asym_l.append(max(abs(abs(sl[0, 1]) - abs(sl[1, 0])), 1e-17))
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 6))
title(fig, "04  |  Reciprocity of the chain, and where a 1D chain is physical",
      "Gallery -> P1 -> Antechamber (three widened groove segments) -> P2 -> King's Chamber (entered N-S).")
fv = 16.3787
a1.axvspan(fv, 140, color=GRAY, alpha=.10)
a1.plot(freqs, t21, color=TEAL, lw=1.2, label="|S21|^2, gallery to chamber")
a1.plot(freqs, t12, color=GOLD, lw=.8, ls="--", label="|S12|^2, reverse")
a1.text(92, .7, "illustrative only:\nchambers are multimode\nabove 16.38 Hz", ha="center", va="top", color=GRAY, fontsize=8.5)
a1.set(xlabel="Frequency (Hz)", ylabel="Transmitted power", ylim=(0, 1.05), xlim=(0, 140))
a1.legend(loc="upper right", fontsize=8)
a1.set_title("1D plane-wave network", fontsize=10)
a2.semilogy(freqs, asym, ".", color=TEAL, ms=1.5, label="lossless")
a2.semilogy(freqs, asym_l, ".", color=GOLD, ms=1.5, label="with a passive loss")
a2.set(xlabel="Frequency (Hz)", ylabel="| |S12| - |S21| |", ylim=(1e-17, 1e-12), xlim=(0, 140))
a2.legend(loc="upper right", fontsize=8, markerscale=6)
a2.set_title("Theorem 6: no acoustic diode (rounding level)", fontsize=10)
save(fig, "04_chain_reciprocity", "Reciprocity and passivity hold for the full 3D rigid-wall problem (Green's identity); the 1D network\n"
     "only illustrates them. Matched semi-infinite leads at both ends are a model choice.")

# results/ -- tables
with open(RES / "cutoffs.csv", "w") as fh:
    fh.write("refinement,cells,parity,mode_index,lambda_per_m2,cutoff_hz\n")
    for r in (1, 2, 3, 4):
        lam, vec, perm, mass, _ = v.section_fv(r)
        even, odd, _ = v.classify(lam, vec, perm, mass)
        for par, lst in (("even", [lam[0]] + even), ("odd", odd)):
            for i, q in enumerate(lst):
                fh.write("%d,%d,%s,%d,%.12g,%.9f\n" % (r, len(mass), par, i, q, v.hz(q)))
with open(RES / "grooves.csv", "w") as fh:
    fh.write("f_hz,model,R,R_bound,T,T_lower_bound\n")
    for fr in (10, 20, 30, 50, 70, 83.98, 100, 120):
        for name in ("segment", "compliance"):
            mm, eta = v.grooves(kof(fr), name)
            s = v.scatter(mm, v.A_AC, v.A_AC)
            fh.write("%g,%s,%.9g,%.9g,%.9g,%.9g\n" % (fr, name, abs(s[0, 0]) ** 2, math.tanh(eta) ** 2,
                                                     abs(s[1, 0]) ** 2, 1 / math.cosh(eta) ** 2))
lam, vec, perm, mass, _ = v.section_fv(4)
even, odd, _ = v.classify(lam, vec, perm, mass)
summary = {
    "section_area_m2": v.A_AC, "even_upper_hz": fe, "odd_lower_hz": fo_lo, "odd_upper_hz": fo_hi,
    "fv_r4_even1_hz": v.hz(even[0]), "fv_r4_even2_hz": v.hz(even[1]), "fv_r4_odd1_hz": v.hz(odd[0]),
    "passage_cutoff_bound_hz": v.C / (2 * v.H_PASS_MAX),
    "p1_cutoff_hz": v.passage_cutoff(v.W_P1, v.H_P1), "p2_cutoff_hz": v.passage_cutoff(v.W_P2, v.H_P2),
    "p2_decay_50hz": v.evanescent(50, v.L_P2, v.W_P2, v.H_P2),
    "groove_pair_volume_m3": v.GROOVE_V, "groove_added_area_m2": v.GROOVE_DA,
    "born_null_hz": v.C / (6 * v.GROOVE_PITCH), "bragg_hz": v.C / (2 * v.GROOVE_PITCH),
    "ratio_g22_g41": r0, "max_tolerance_split_hz": max(v.doublet_split_bound(k) for k in range(4)),
    "kc_ew_cutoff_hz": v.C / (2 * v.L_KC),
}
(RES / "summary.txt").write_text("".join("%s=%.9f\n" % kv for kv in summary.items()))
import scipy
(RES / "environment.txt").write_text("numpy %s\nscipy %s\nmatplotlib %s\n" % (np.__version__, scipy.__version__,
                                                                              matplotlib.__version__))
print("wrote 4 figures to", FIG, "and tables to", RES)
