"""Figures for the DNA exploration. Run from this folder: python make_figures.py"""
import itertools
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection, PolyCollection
from matplotlib.patches import FancyBboxPatch, Rectangle
from mpl_toolkits.mplot3d.art3d import Line3DCollection
import numpy as np

import code_and_register as cr
import sequence_tuning as st
import vortex_helicity as vh

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures")
INK, PANEL, GRID = "#0b1020", "#111a33", "#26335c"
TETA, TETB, VIOLET, TEXT, MUTED = "#f5a623", "#2ec4e6", "#a78bfa", "#e8ecf8", "#8a96b8"
plt.rcParams.update({
    "figure.facecolor": INK, "axes.facecolor": PANEL, "savefig.facecolor": INK,
    "text.color": TEXT, "axes.labelcolor": TEXT, "xtick.color": MUTED, "ytick.color": MUTED,
    "axes.edgecolor": GRID, "font.family": "DejaVu Sans", "font.size": 11,
    "axes.titleweight": "bold", "axes.titlesize": 13,
})


def save(fig, name):
    fig.savefig(os.path.join(OUT, name), dpi=180, bbox_inches="tight")
    plt.close(fig)
    print("wrote", name)


def title(fig, main, sub):
    fig.text(0.02, 0.985, main, fontsize=17, fontweight="bold", va="top")
    fig.text(0.02, 0.935, sub, fontsize=11, color=MUTED, va="top")


# 1 ------------------------------------------------------------------------------------------
def fig_supercoil():
    fig = plt.figure(figsize=(14, 6.6))
    title(fig, "DNA winds like a vortex filament",
          "Twist plus writhe equals the linking number: the helicity identity of a vortex tube, "
          "H = Γ²(Tw + Wr)")
    ax = fig.add_axes([0.0, 0.0, 0.52, 0.88], projection="3d")
    ax.set_facecolor(INK)
    n, k, eps = 7, 46, 0.55
    X = vh.torus_coil(10.0, 2.6, n)
    T, U, _ = vh.ribbon(X, k, 1.0)
    for sgn, col in ((1, TETA), (-1, TETB)):
        Y = X + sgn * eps * U
        seg = np.stack([Y[:-1], Y[1:]], 1)
        depth = (Y[:-1, 0] + Y[:-1, 1]) / 2
        a = 0.35 + 0.65 * (depth - depth.min()) / np.ptp(depth)
        cols = np.array([matplotlib.colors.to_rgba(col, x) for x in a])
        ax.add_collection3d(Line3DCollection(seg, colors=cols, linewidths=2.4))
    for i in range(0, len(X), 18):                       # base-pair rungs
        p, q = X[i] + eps * U[i], X[i] - eps * U[i]
        ax.plot(*zip(p, q), color=TEXT, lw=0.6, alpha=0.35)
    lim = 12.5
    ax.set_xlim(-lim, lim); ax.set_ylim(-lim, lim); ax.set_zlim(-lim / 2.2, lim / 2.2)
    ax.set_box_aspect((1, 1, 0.45)); ax.view_init(20, 28); ax.set_axis_off()
    ax.text2D(0.08, 0.06, "two strands wound into a closed supercoil\nstrand 1 (amber) and strand 2 (cyan), base pairs as rungs",
              transform=ax.transAxes, color=MUTED, fontsize=10)

    ax2 = fig.add_axes([0.58, 0.13, 0.39, 0.66])
    cases = [(6, 0), (6, 10), (10, -5), (10, 20)]
    for i, (n_, k_) in enumerate(cases):
        Lk, Tw, Wr = vh.helicity(n_, k_)
        ax2.barh(i + 0.17, Tw, height=0.3, color=TETA)
        ax2.barh(i - 0.17, Wr, height=0.3, color=TETB)
        ax2.plot([Lk, Lk], [i - 0.42, i + 0.42], color=TEXT, lw=2.5)
        ax2.text(27.5, i, f"Lk = {Lk + 0:+.2f}\nTw + Wr = {Tw + Wr + 0:+.2f}".replace("-0.00", "0.00").replace("+0.00", "0.00"), va="center", fontsize=9.5, color=TEXT)
    ax2.axvline(0, color=GRID, lw=1)
    ax2.set_yticks(range(4), [f"{a} coils\n{b:+d} strand turns" for a, b in cases], fontsize=9.5)
    ax2.set_xlim(-8, 40); ax2.set_xlabel("turns", labelpad=2)
    ax2.set_title("three numbers computed separately, one identity", loc="left", pad=10)
    ax2.legend(handles=[Rectangle((0, 0), 1, 1, color=TETA), Rectangle((0, 0), 1, 1, color=TETB),
                        plt.Line2D([], [], color=TEXT, lw=2.5)],
               labels=["twist Tw", "writhe Wr", "linking Lk (Gauss)"], loc="upper center",
               bbox_to_anchor=(0.5, -0.13), ncol=3, frameon=False, fontsize=10)
    for s in ax2.spines.values():
        s.set_visible(False)
    save(fig, "01_supercoil_vortex_helicity.png")


# 2 ------------------------------------------------------------------------------------------
def fig_energy():
    fig, ax = plt.subplots(figsize=(11, 5.6))
    fig.subplots_adjust(top=0.8)
    title(fig, "Stored helicity can pay to open A\u00b7T steps",
          "Energy released by opening one more base pair in a negatively supercoiled 5,000 bp loop")
    sig = np.linspace(0, 0.12, 200)
    RT, N, h = 0.6163, 5000, 10.5
    rel = 2 * 1100 * RT / N * sig * N / h / h
    ax.axhspan(0.58, 1.00, color=TETB, alpha=0.18)
    ax.axhspan(1.84, 2.24, color=TETA, alpha=0.18)
    ax.text(0.003, 0.79, "cost to unstack an A·T step", color=TETB, va="center", fontsize=10)
    ax.text(0.003, 2.04, "cost to unstack a G·C step", color=TETA, va="center", fontsize=10)
    ax.plot(sig, rel, color=VIOLET, lw=3.2)
    for s_, lab in ((0.06, "typical bacterial\nsupercoiling"),):
        r_ = 2 * 1100 * RT / N * s_ * N / h / h
        ax.scatter([s_], [r_], s=140, color=TEXT, zorder=5, edgecolor=VIOLET, lw=2)
        ax.annotate(f"{lab}\nσ = −{s_}: {r_:.2f} kcal/mol", (s_, r_), (0.072, 0.32),
                    color=TEXT, fontsize=10, arrowprops=dict(arrowstyle="-", color=MUTED))
    ax.set_xlabel("supercoiling density |σ|"); ax.set_ylabel("released per base pair opened (kcal/mol)")
    ax.set_xlim(0, 0.12); ax.set_ylim(0, 2.6); ax.grid(color=GRID, lw=0.6)
    for s in ax.spines.values():
        s.set_visible(False)
    save(fig, "02_supercoil_energy_opens_the_helix.png")


# 3 ------------------------------------------------------------------------------------------
def fig_spectrum():
    rng = np.random.default_rng(11)
    seq = "".join(rng.choice(list("GC")) if rng.random() < 0.5 else rng.choice(list("AT")) for _ in range(120))
    f, v = st.modes(seq)
    fig = plt.figure(figsize=(14, 7.2))
    title(fig, "A sequence is a map of frequencies",
          "Every vibrational mode of a 120 bp chain, drawn where it lives: A·T sings near 1.25 THz, G·C near 2.4 THz")
    ax0 = fig.add_axes([0.06, 0.78, 0.9, 0.045])
    for i, b in enumerate(seq):
        ax0.add_patch(Rectangle((i, 0), 1, 1, color=TETA if b in "GC" else TETB))
        ax0.text(i + 0.5, 0.5, b, ha="center", va="center", fontsize=5.5, color=INK, fontweight="bold")
    ax0.set_xlim(0, len(seq)); ax0.set_ylim(0, 1); ax0.set_axis_off()
    ax = fig.add_axes([0.06, 0.1, 0.9, 0.66])
    for j in range(len(f)):
        amp = v[:, j] ** 2
        col = TETA if f[j] > 2.0 else TETB
        ax.scatter(np.arange(len(seq)) + 0.5, np.full(len(seq), f[j]), s=260 * amp,
                   color=col, alpha=np.clip(0.15 + 3 * amp, 0, 1), linewidths=0)
    ax.set_xlim(0, len(seq)); ax.set_ylim(1.1, 2.55)
    ax.set_xlabel("position along the sequence (base pair)"); ax.set_ylabel("mode frequency (THz)")
    ax.text(121, 2.43, "G·C band", color=TETA, va="center", fontsize=11, fontweight="bold")
    ax.text(121, 1.25, "A·T band", color=TETB, va="center", fontsize=11, fontweight="bold")
    ax.text(1, 1.83, "each dot cluster is one mode; most are confined to three or four base pairs",
            color=MUTED, fontsize=10)
    for s in ax.spines.values():
        s.set_visible(False)
    save(fig, "03_sequence_is_a_frequency_map.png")


# 4 ------------------------------------------------------------------------------------------
def fig_code_map():
    freq = {d: np.mean(st.modes(d * 30)[0]) for d in cr.DOUBLETS}
    cmap = matplotlib.colors.LinearSegmentedColormap.from_list("ab", [TETB, "#5b6bd6", TETA])
    lo, hi = min(freq.values()), max(freq.values())
    fig = plt.figure(figsize=(14, 7.6))
    title(fig, "The genetic code reads stiff letters in two steps",
          "Codon table coloured by the vibrational frequency of its first two bases; "
          "outlined boxes are where the third base does not matter")
    ax = fig.add_axes([0.03, 0.04, 0.58, 0.82])
    for r, b1 in enumerate(cr.B):
        for c, b2 in enumerate(cr.B):
            d = b1 + b2
            x0, y0 = c * 1.05, (3 - r) * 1.05
            ax.add_patch(FancyBboxPatch((x0, y0), 1, 1, boxstyle="round,pad=0,rounding_size=0.06",
                                        fc=cmap((freq[d] - lo) / (hi - lo)), ec="none", alpha=0.92))
            if d in cr.FOUR:
                ax.add_patch(FancyBboxPatch((x0 - 0.01, y0 - 0.01), 1.02, 1.02,
                                            boxstyle="round,pad=0,rounding_size=0.07",
                                            fc="none", ec=TEXT, lw=2.8))
            for k, b3 in enumerate(cr.B):
                aa = cr.CODE[d + b3]
                ax.text(x0 + 0.07, y0 + 0.86 - 0.235 * k, d + b3, fontsize=10, color=INK,
                        fontweight="bold", va="center", family="DejaVu Sans Mono")
                ax.text(x0 + 0.62, y0 + 0.86 - 0.235 * k, "stop" if aa == "*" else aa, fontsize=10,
                        color=INK, va="center")
    for i, b in enumerate(cr.B):
        ax.text(-0.18, (3 - i) * 1.05 + 0.5, b, fontsize=15, fontweight="bold", ha="center", va="center")
        ax.text(i * 1.05 + 0.5, 4.3, b, fontsize=15, fontweight="bold", ha="center", va="center")
    ax.text(-0.18, 4.3, "1st↓ 2nd→", fontsize=9, color=MUTED, ha="center", va="center")
    ax.set_xlim(-0.4, 4.25); ax.set_ylim(-0.1, 4.5); ax.set_aspect("equal"); ax.set_axis_off()

    ax2 = fig.add_axes([0.67, 0.18, 0.3, 0.55])
    rng = np.random.default_rng(5)
    g = freq.get
    obs = st.half_difference(cr.FOUR, g)
    null = np.array([st.half_difference(set(rng.choice(cr.DOUBLETS, 8, replace=False)), g) for _ in range(20000)])
    ax2.hist(null, bins=45, color=VIOLET, alpha=0.75)
    ax2.axvline(obs, color=TETA, lw=3)
    ax2.text(null.min(), ax2.get_ylim()[1] * 0.92, f"the real code\n+{obs:.2f} THz\nabout 0.5% of\nrandom choices\ndo as well",
             color=TETA, ha="left", va="top", fontsize=10.5, fontweight="bold")
    ax2.set_xlabel("frequency of outlined half minus the rest (THz)")
    ax2.set_title("20,000 random ways to pick 8 boxes", loc="left", fontsize=11)
    ax2.set_yticks([])
    for s in ax2.spines.values():
        s.set_visible(False)
    cax = fig.add_axes([0.67, 0.08, 0.3, 0.025])
    cb = fig.colorbar(matplotlib.cm.ScalarMappable(norm=matplotlib.colors.Normalize(lo, hi), cmap=cmap),
                      cax=cax, orientation="horizontal")
    cb.set_label("mean frequency of the first two bases (THz)", color=TEXT); cb.outline.set_visible(False)
    save(fig, "04_code_stiffness_map.png")


# 5 ------------------------------------------------------------------------------------------
def fig_walsh():
    f = np.array([1 if cr.RUMER[c] else -1 for c in cr.CODONS])
    W = cr.walsh(f)
    order = np.argsort([k.sum() * 100 + int("".join(map(str, k)), 2) for k in cr.FREQS])
    fig = plt.figure(figsize=(14, 6))
    title(fig, "Rumer's half of the code sits on four Walsh frequencies",
          "The 64 codons as six chemical bits (R = purine, S = strong pairing); "
          "the split is a sum of just four of the 64 Walsh modes")
    ax = fig.add_axes([0.05, 0.14, 0.62, 0.68])
    xs = np.arange(64)
    w = W[order]
    ax.vlines(xs, 0, w, color=[TETA if abs(x) > 1e-9 else GRID for x in w], lw=3)
    ax.scatter(xs, w, s=[90 if abs(x) > 1e-9 else 8 for x in w],
               color=[TETA if abs(x) > 1e-9 else GRID for x in w], zorder=3)
    for x, k in zip(xs, cr.FREQS[order]):
        if abs(W[np.where((cr.FREQS == k).all(1))[0][0]]) > 1e-9:
            name = "·".join(cr.LABELS[i] for i in range(6) if k[i])
            ax.text(x, (0.6 if W[np.where((cr.FREQS == k).all(1))[0][0]] > 0 else -0.62), name,
                    ha="center", va="center", fontsize=11, fontweight="bold", color=TEXT)
    ax.axhline(0, color=GRID)
    ax.set_ylim(-0.75, 0.75); ax.set_xlim(-1, 64)
    ax.set_xlabel("Walsh frequency, ordered by how many bits it reads"); ax.set_ylabel("coefficient")
    for s in ax.spines.values():
        s.set_visible(False)
    ax2 = fig.add_axes([0.73, 0.2, 0.24, 0.55])
    rng = np.random.default_rng(7)
    null = []
    for _ in range(5000):
        s_ = set(rng.choice(cr.DOUBLETS, 8, replace=False))
        null.append(int((np.abs(cr.walsh(cr.doublet_split(s_))) > 1e-9).sum()))
    vals, cnt = np.unique(null, return_counts=True)
    ax2.bar(vals, cnt / cnt.sum(), color=[TETA if v_ == 4 else VIOLET for v_ in vals], width=0.8)
    ax2.set_title("random splits of the same kind", loc="left", fontsize=11)
    ax2.set_xlabel("number of nonzero frequencies"); ax2.set_yticks([])
    ax2.text(4, cnt[vals == 4][0] / cnt.sum() + 0.02, "the code", color=TETA, ha="center", fontweight="bold")
    for s in ax2.spines.values():
        s.set_visible(False)
    save(fig, "05_rumer_walsh_spectrum.png")


# 6 ------------------------------------------------------------------------------------------
def fig_registers():
    fig = plt.figure(figsize=(14, 7))
    title(fig, "Two registers of 4³ = 64",
          "A Triforce address (face, child, grandchild) and a codon (base 1, 2, 3) are the same object: "
          "an ordered triple over four letters")
    ax = fig.add_axes([0.02, 0.06, 0.45, 0.76])
    A, Bv, C = np.array([0, 0]), np.array([1, 0]), np.array([0.5, np.sqrt(3) / 2])

    def kids(tri):
        a, b, c = tri
        ab, bc, ca = (a + b) / 2, (b + c) / 2, (c + a) / 2
        return [(np.array([ab, bc, ca]), -1), (np.array([a, ab, ca]), 1),
                (np.array([ab, b, bc]), 1), (np.array([ca, bc, c]), 1)]
    polys, cols = [], []
    for t1, s1 in kids(np.array([A, Bv, C])):
        for t2, s2 in kids(t1):
            polys.append(t2)
            cols.append(TETA if s1 * s2 > 0 else TETB)
    ax.add_collection(PolyCollection(polys, facecolors=cols, edgecolors=INK, linewidths=2.5, alpha=0.95))
    ax.set_xlim(-0.05, 1.05); ax.set_ylim(-0.12, 0.95); ax.set_aspect("equal"); ax.set_axis_off()
    ax.text(0.5, -0.07, "one face, 16 subchannels: 10 point up (amber), 6 point down (cyan)\n"
            "four faces: 40 / 24", ha="center", color=TEXT, fontsize=11)

    ax2 = fig.add_axes([0.52, 0.06, 0.46, 0.76])
    for r, b1 in enumerate(cr.B):
        for c, b2 in enumerate(cr.B):
            for k, b3 in enumerate(cr.B):
                code = b1 + b2 + b3
                x, y = c * 1.08 + (k % 2) * 0.5, (3 - r) * 1.08 + (1 - k // 2) * 0.5
                ax2.add_patch(FancyBboxPatch((x, y), 0.46, 0.46, boxstyle="round,pad=0,rounding_size=0.05",
                                             fc=TETA if cr.RUMER[code] else TETB, ec="none", alpha=0.92))
                ax2.text(x + 0.23, y + 0.23, code, ha="center", va="center", fontsize=7.5, color=INK,
                         fontweight="bold", family="DejaVu Sans Mono")
    ax2.set_xlim(-0.1, 4.4); ax2.set_ylim(-0.25, 4.4); ax2.set_aspect("equal"); ax2.set_axis_off()
    ax2.text(2.15, -0.17, "64 codons: third base irrelevant (amber) or not (cyan): 32 / 32",
             ha="center", color=TEXT, fontsize=11)
    fig.text(0.5, 0.86, "same count, different grain: best match over all 24 labellings is 32 / 64, exactly chance",
             ha="center", color=VIOLET, fontsize=12, fontweight="bold")
    save(fig, "06_two_registers_of_64.png")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    fig_supercoil(); fig_energy(); fig_spectrum(); fig_code_map(); fig_walsh(); fig_registers()
