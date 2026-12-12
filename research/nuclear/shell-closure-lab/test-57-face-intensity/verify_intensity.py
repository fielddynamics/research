"""Coarse graining of face powers and a conditional collective energy bound."""
import argparse
import csv
import math
from pathlib import Path
import sys

import numpy as np
import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/"test-55-native-settlement"))
from verify_settlement import LAB, TRIAL, X, blocks, exact, save, states, sv, target


def tiles(s, i):
    return [sv.inner[s, i]]+[sv.outer[s, i, j] for j in range(4) if i != j]


def certify():
    g, s = exact(sv.G), exact(sv.S)
    e = sp.diag(0, 1, 0)
    d = g-4*e
    l = sp.Symbol("l")
    assert sp.factor((d-l*g).det()/g.det()) == -(l-1)**2*(2*l+1)/2
    x = sp.Matrix([5, 15, -4])/sp.sqrt(616)
    assert x.dot(d*x) == -sp.Rational(71, 154)
    b = blocks(1)
    for side in range(2):
        total = sp.zeros(9)
        for i in range(4):
            m = b[tiles(side, i), :]
            total += m.T*m
            assert m.T*m == sp.kronecker_product(s[i, :].T*s[i, :], d)+4*sp.kronecker_product(sp.eye(3), e)
        assert total == 4*sp.kronecker_product(sp.eye(3), g)
    # For unit z, the three columns of pair products give the map
    # from real pair coherences to p-1/4. Verify its Gram matrix exactly.
    pairs = [(0, 1), (0, 2), (1, 2)]
    h = sp.Matrix([[s[i, j]*s[i, k]/2 for j, k in pairs] for i in range(4)])
    assert h.T*h == sp.eye(3) and sp.ones(1, 4)*h == sp.zeros(1, 3)
    r = sp.Symbol("r", positive=True)
    a = sp.Symbol("a", positive=True)
    work = r**2/2-r*a-a-sp.log(1-a)
    assert sp.simplify(work.diff(a).subs(a, r/(1+r))) == 0
    assert sp.simplify(work.subs(a, r/(1+r))-(r**2/2-r+sp.log(1+r))) == 0


def measure():
    beta = 1-4*X[1]**2
    rows = []
    for name, z in states():
        psi = sv.embed(z)@X
        p = abs(sv.S@z)**2/4
        for side in range(2):
            centres = np.array([abs(psi[sv.inner[side, i]])**2 for i in range(4)])
            full = np.array([np.linalg.norm(psi[tiles(side, i)])**2 for i in range(4)])
            np.testing.assert_allclose(centres/centres.sum(), p, atol=1e-14)
            full /= full.sum()
            np.testing.assert_allclose(full, .25+beta*(p-.25), atol=1e-14)
        spin = np.cross(z.conj(), z).imag
        r = np.linalg.norm(p-.25)
        assert abs(4*r*r+spin@spin-2*(1-sum(abs(z)**4))) < 1e-14
        for i in range(4):
            rows.append(dict(mode=name, face=i, centre_share=float(p[i]), face_share=float(full[i])))
    # Independent check of the bound on nonseparable superpositions in both parities.
    rng = np.random.default_rng(5701)
    embedding = np.array(blocks(1).row_join(blocks(-1)), float)
    psi = embedding@(rng.normal(size=(18, 1024))+1j*rng.normal(size=(18, 1024)))
    for side in range(2):
        full = np.array([np.sum(abs(psi[tiles(side, i)])**2, axis=0) for i in range(4)])
        assert max(np.linalg.norm(full/full.sum(axis=0)-.25, axis=0)) < 1/math.sqrt(3)
    return rows


def work(r):
    return r*r/2-r+math.log1p(r)


def comparisons(shares):
    rows = []
    for key in ("centre_share", "face_share"):
        radii = [np.linalg.norm([s[key]-.25 for s in shares if s["mode"] == label])
                 for label in ("standing", "winding")]
        factor = 1 if key == "centre_share" else 71/154
        np.testing.assert_allclose(radii, factor*np.array([1., .5])/math.sqrt(3), atol=1e-14)
        rows.append((key, *radii))
    rows.append(("sector_maximum", 1/math.sqrt(3), 0.))
    out = []
    for label, a, b in rows:
        diff = work(a)-work(b)
        assert 0 < TRIAL*diff < target()
        out.append(dict(comparison=label, radius_high=float(a), radius_low=float(b),
                        trial_keV=1000*TRIAL*diff, shortfall_keV=1000*(target()-TRIAL*diff),
                        required_MeV_per_unit=target()/diff))
    return out


def plot(shares, estimates):
    import matplotlib.pyplot as plt
    from matplotlib.ticker import PercentFormatter

    ink, blue, teal, gold = "#132F48", "#235EB2", "#058477", "#AD461B"
    plt.rcParams.update({"text.color": ink, "axes.labelcolor": ink,
                         "xtick.color": ink, "ytick.color": ink, "font.size": 10,
                         "axes.spines.top": False, "axes.spines.right": False,
                         "axes.spines.left": False, "axes.spines.bottom": False})
    fig = plt.figure(figsize=(11, 8.5))
    fig.text(.06, .94, "FIELD DYNAMICS     /     NUCLEAR SHELL CLOSURE LAB                                        TESTS 55 – 58",
             color=teal, weight="bold", size=10)
    fig.text(.06, .865, "Where the energy difference comes from", weight="bold", size=24)
    fig.text(.06, .822, "At fixed profile, winding changes the current and redistributes power. The native energy stays constant.", size=12)
    for k, (key, title) in enumerate([("centre_share", "Local centres alone"), ("face_share", "All four tiles of each face")]):
        ax = fig.add_axes([.095+.465*k, .514, .37, .224])
        for j, (mode, col) in enumerate([("standing", blue), ("winding", teal)]):
            vals = [s[key] for s in shares if s["mode"] == mode]
            ax.bar(np.arange(4)+(j-.5)*.33, vals, .31, color=col, label=mode.capitalize())
        ax.set_title(title, loc="left", weight="bold", pad=10)
        ax.set_xticks(range(4), ["Face 0", "Face 1", "Face 2", "Face 3"])
        ax.tick_params(length=0)
        ax.set_yticks([0,.25,.50,.75])
        ax.yaxis.set_major_formatter(PercentFormatter(1, decimals=0))
        ax.set_ylim(0, .82)
        ax.set_axisbelow(True)
        ax.grid(axis="y", color="#DFE7ED")
        if k == 1:
            ax.legend(loc="upper right", ncol=2, frameon=False)
    fig.text(.06, .424, "Conditional energy comparisons", size=15, weight="bold")
    fig.text(.06, .386, "Scale assumed from Paper XI, 2.17174554 MeV per unit. Each row is a separate comparison.", size=11)
    ax = fig.add_axes([.315, .144, .615, .215])
    with (LAB/"test-56-chamber-phase/sensitivity.csv").open() as f:
        station = next(float(r["stationary_Y_minus_X_keV"]) for r in csv.DictReader(f) if float(r["t"]) == 1)
    vals = [0., estimates[1]["trial_keV"], estimates[0]["trial_keV"], estimates[2]["trial_keV"], station]
    labels = ["Native winding split", "Collective cost · faces", "Collective cost · centres",
              "Collective upper bound", "Stationary Y − X  (t = 1)"]
    ax.barh(range(5), vals, .58, color=[ink, teal, teal, "#94A9BA", blue])
    ax.set_yticks(range(5), labels)
    ax.tick_params(length=0, pad=8)
    ax.set_ylim(4.6, -.6)
    ax.set_xlim(0, 140)
    ax.set_xticks([])
    for i, val in enumerate(vals):
        ax.text(val-1.5 if val > 80 else val+1, i, f"{val:.2f}", va="center",
                ha="right" if val > 80 else "left", color="white" if val > 80 and i != 3 else ink,
                weight="bold", size=9)
    ax.axvline(target()*1000, color=gold, lw=1.6, ls="--")
    ax.text(target()*1000+2, 1.7, "Mass residual\n112.83 keV", va="center", color=gold, weight="bold")
    fig.text(.06, .081, "Closed evolution preserves exchange weights. The quarter-turn state is also linearly unstable.", weight="bold", size=11)
    fig.text(.06, .045, "AME2020 neutral atoms   ·   D = 2Q₃ − Q₄   ·   This residual compares nuclei. It is distinct from the 14.4367 MeV oxygen gain.", size=10)
    for ext in ("pdf", "png"):
        fig.savefig(HERE/f"settlement.{ext}", dpi=170)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--plot", action="store_true")
    args = parser.parse_args()
    certify()
    shares = measure()
    estimates = comparisons(shares)
    save(HERE/"weights.csv", shares)
    save(HERE/"bounds.csv", estimates)
    if args.plot:
        plot(shares, estimates)
    print("Full-sector trial upper bound in keV", estimates[-1]["trial_keV"])
