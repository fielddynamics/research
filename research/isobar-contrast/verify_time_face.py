"""Three equal faces, a fourth sector, and two independent tests of a decay threshold."""

import argparse
import csv
import hashlib
from itertools import permutations
import json
from pathlib import Path

import numpy as np
from scipy.linalg import expm

from verify_alpha_isobars import data
from verify_contrast import native as cell

HERE = Path(__file__).resolve().parent
TABLE = HERE / "time-face-ground-states.csv"
SOURCE_HASH = "8aee5dc431af1e35fcb49746387b83e927b3c300e7787defbda621a08212c795"
TABLE_HASH = "440afd638783a5a9b189aa1005c1a30e05e222e7b5eff7d8baf85e0d09b79194"
FIELDS = "z n symbol half_life operator_hl unc_hl unit_hl half_life_sec decay_1 decay_1_% decay_2 decay_2_% Extraction_date".split()


def extract(source):
    """Optional rebuild from the original IAEA LiveChart snapshot."""
    assert hashlib.sha256(source.read_bytes()).hexdigest() == SOURCE_HASH
    with source.open(newline="") as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows) == 3386 and all(r["Extraction_date"] == "2023-10-18" for r in rows)
    with TABLE.open("w", newline="") as out:
        writer = csv.DictWriter(out, FIELDS, extrasaction="ignore", lineterminator="\n")
        writer.writeheader()
        writer.writerows(r for r in rows if 180 <= int(r["z"])+int(r["n"]) <= 224)


def outlet():
    s = cell.S
    p = np.eye(4)-np.ones((4, 4))/4
    np.testing.assert_array_equal(s @ s.T, 4*p)
    np.testing.assert_array_equal(s.T @ s, 4*np.eye(3))
    # Columns inject four inner amplitudes into one chamber.
    e, other = [np.eye(33)[:, [cell.inner[k, j] for j in range(4)]] for k in (0, 1)]
    y = np.column_stack([e @ s, other @ s])/2
    loss = y @ y.T
    np.testing.assert_array_equal(loss @ loss, loss)
    assert np.trace(loss) == 6
    for perm in permutations(range(4)):
        ix = np.arange(33)
        for (k, i), a in cell.inner.items():
            ix[a] = cell.inner[k, perm[i]]
        for (k, i, j), a in cell.outer.items():
            ix[a] = cell.outer[k, perm[i], perm[j]]
        for m in (cell.H0, cell.V, loss):
            np.testing.assert_array_equal(m[np.ix_(ix, ix)], m)
    rng = np.random.default_rng(192)
    a = rng.normal(size=(4, 1000))+1j*rng.normal(size=(4, 1000))
    mean = a[1:].mean(axis=0)
    mismatch = (np.abs(a[1:]-mean)**2).sum(axis=0)+.75*np.abs(a[0]-mean)**2
    np.testing.assert_allclose(mismatch, (abs(y.T @ e @ a)**2).sum(axis=0), atol=1e-13)
    # Counterfactual outlet at the shared scalar Origin, not Stage VIII.
    origin = np.zeros_like(loss)
    origin[cell.O, cell.O] = 1
    np.testing.assert_array_equal(cell.H[cell.O] @ e, -np.ones(4))
    residuals, scalar_residuals = [], []
    for gamma in (0, .1, 1, 3):
        for t in (.01, .3, 1, 10, 100):
            u = expm((-1j*cell.H-gamma*loss)*t) @ e
            q = np.eye(4)-u.conj().T @ u
            eta = q.trace().real/3
            assert -1e-11 <= eta <= 1+1e-11
            if gamma == 0:
                assert abs(eta) < 1e-11
            residuals.append(float(np.max(abs(q-eta*p))))
            v = expm((-1j*cell.H-gamma*origin)*t) @ e
            r = np.eye(4)-v.conj().T @ v
            scalar_residuals.append(float(np.max(abs(r-r.trace().real*(np.eye(4)-p)))))
    assert max(residuals+scalar_residuals) < 1e-11
    examples = {}
    for mass in (192, 208, 256):
        f = (mass-192)/64
        examples[mass] = {}
        rho = np.exp(2j*np.pi/3)
        for (label, state), expected in zip([
                ("aligned", [np.sqrt(f), 1, 1, 1]),
                ("opposed", [-np.sqrt(f), 1, 1, 1]),
                ("rotating", [np.sqrt(f), 1, rho, rho**2])], fractions(f)):
            v = np.array(state)
            result = np.linalg.norm(y.T @ e @ v)**2/np.vdot(v, v).real
            np.testing.assert_allclose(result, expected, atol=1e-14)
            examples[mass][label] = float(expected)
    return dict(max_directional_error=max(residuals), max_origin_error=max(scalar_residuals),
                fractions=examples)


def fractions(f):
    return (.75*(1-np.sqrt(f))**2/(3+f), .75*(1+np.sqrt(f))**2/(3+f),
            (3+.75*f)/(3+f))


def walk():
    i = np.arange(1, 257)
    mean = np.cumsum(1-2/(1+np.sqrt(1+4*i**2)))/i
    w = np.r_[0, mean/mean[63]]
    d = w[128]-1
    a = i[i >= 129]
    branches = np.array([w[a], 2-w[a], 2-1.5*d-w[a-64],
                         2-2.25*d-w[a-128]])
    diff = 8756*(branches[3]-branches[2])
    k = np.flatnonzero(branches.argmin(axis=0) == 3)[0]
    assert a[k] == 208 and branches[:, 192-129].argmin() == 2
    return dict(first_third=int(a[k]), interpolated=float(a[k]-1+diff[k-1]/(diff[k-1]-diff[k])),
                third_minus_second_keV_per_nucleon={j: float(diff[j-129]) for j in (192, 207, 208)})



def measurements():
    assert hashlib.sha256(TABLE.read_bytes()).hexdigest() == TABLE_HASH
    with TABLE.open(newline="") as stream:
        states = {(int(r["z"]), int(r["n"])): r for r in csv.DictReader(stream)}
    assert len(states) == 574
    stable = [str(z+n)+r["symbol"] for (z, n), r in states.items()
              if z+n > 192 and r["half_life"] == "STABLE"]
    b, _ = data()
    q = {(z, n): b[z-2, n-2]+b[2, 2]-v for (z, n), v in b.items()
         if (z-2, n-2) in b and z % 2 == n % 2 == 0}
    jumps = {(z, n): q[z, n+2]-v for (z, n), v in q.items() if (z, n+2) in q}
    for (z, n), v in jumps.items():
        np.testing.assert_allclose(v, b[z-2, n]-b[z-2, n-2]-b[z, n+2]+b[z, n], atol=1e-10)

    def label(z, n):
        row = states[z, n]
        return " ".join(x for x in (row["half_life"], row["unit_hl"], row["decay_1"]) if x)

    def pair(z, n):
        return dict(Z=z, N=n, symbol=states[z, n]["symbol"], A=z+n,
                    Q_MeV=[round(q[z, j], 6) for j in (n, n+2)],
                    jump_MeV=round(jumps[z, n], 6),
                    total_half_life_and_first_mode=[label(z, j) for j in (n, n+2)])

    gate = [pair(z, n) for z, n in sorted(jumps) if z+n == 192]
    shell = []
    for z, n in sorted(jumps):
        if n != 126:
            continue
        same_z = [j for i, j in jumps if i == z]
        same_a = [v for (i, j), v in jumps.items() if i+j == z+n and i != z]
        shell.append(dict(**pair(z, n), chain_steps=len(same_z),
                          peak_N=max(same_z, key=lambda j: jumps[z, j]),
                          same_A_controls=len(same_a),
                          margin_over_largest_control_MeV=round(jumps[z, n]-max(same_a), 6)))
    assert len(gate) == len(shell) == 5
    assert all(row["jump_MeV"] < 0 for row in gate)
    assert all(row["peak_N"] == 126 and row["margin_over_largest_control_MeV"] > 0 for row in shell)
    return dict(stable_labels_193_to_224=stable, at_192=gate, at_N126=shell,
                Po_210_to_212_half_life_ratio=float(states[84, 126]["half_life_sec"]) /
                float(states[84, 128]["half_life_sec"])), jumps


def figure(jumps):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import PercentFormatter
    from matplotlib.colors import TwoSlopeNorm
    plt.rcParams.update({"text.color": "#183045", "axes.labelcolor": "#183045",
                         "xtick.color": "#41556b", "ytick.color": "#41556b",
                         "axes.spines.top": False, "axes.spines.right": False,
                         "axes.spines.left": False, "axes.spines.bottom": False})
    fig, (left, right) = plt.subplots(1, 2, figsize=(13, 5.6), width_ratios=(.9, 1.32))
    fig.subplots_adjust(left=.065, bottom=.235, top=.77, right=.985, wspace=.23)
    fig.text(.042, .92, "What changes when the fourth sector opens?", size=20, weight="bold")
    a = np.linspace(192, 256, 600)
    left.set_title("Model   /   Fraction coupled to loss", loc="left", weight="bold", pad=15)
    left.grid(axis="y", color="#e2e9ed")
    left.axvline(208, color="#8897a1", ls="--", lw=1)
    for curve, c, name, y in zip(fractions((a-192)/64), ["#007166", "#b3411a", "#574a9a"],
                                 ["In phase", "Opposite phase", "Sides 120° apart"], [.115, .56, .84]):
        left.plot(a, curve, lw=2.6, color=c)
        left.text(248, y, name, ha="right", color=c, weight="bold")
    left.set(xlim=(192, 256), ylim=(-.02, 1.03), xticks=np.arange(192, 257, 16),
             xlabel="Assumed mass number A")
    left.yaxis.set_major_formatter(PercentFormatter(1))
    masses = np.arange(188, 223, 2)
    zs = range(76, 92, 2)
    grid = np.array([[jumps.get((z, m-z), np.nan) for m in masses] for z in zs])
    right.set_title("Mass data   /   Change in α-decay energy (MeV)", loc="left", weight="bold", pad=15)
    cm = plt.get_cmap("RdBu_r").copy()
    cm.set_bad("#eff2f4")
    im = right.imshow(grid, cmap=cm, norm=TwoSlopeNorm(0, -4, 4), aspect="auto",
                      extent=(187, 223, 7.5, -.5))
    right.set(xticks=masses[::2], xlabel="Starting mass number A  (step to A + 2)",
              yticks=range(8), yticklabels="Os Pt Hg Pb Po Rn Ra Th".split())
    right.set_xticks(masses[1::2], minor=True)
    right.tick_params(length=0, which="both")
    for j, z in enumerate(zs):
        for m in masses:
            if (z, m-z) in jumps and (m == 192 or m-z == 126):
                right.add_patch(plt.Rectangle((m-.94, j-.47), 1.88, .94, ec="#132c40", fc="none", lw=1))
                v = jumps[z, m-z]
                right.text(m, j, f"{v:.1f}", ha="center", va="center", size=8,
                           color="#112433" if v < 2 else "white", weight="bold")
    bar = fig.colorbar(im, ax=right, fraction=.048, pad=.022, ticks=[-4, -2, 0, 2, 4])
    bar.outline.set_visible(False)
    fig.text(.042, .073, "The same fill admits different phases.\nFractions are dimensionless, not decay rates.", size=10)
    fig.text(.503, .073, "Boxes mark A = 192 and the diagonal N = 126.\nGrey cells lack a complete even-even AME2020 comparison.", size=10)
    fig.savefig(HERE/"time-face.png", dpi=180)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, help="original IAEA ground_states CSV to re-extract")
    parser.add_argument("--plot", action="store_true")
    args = parser.parse_args()
    if args.source:
        extract(args.source)
    measured, jumps = measurements()
    results = dict(chamber=outlet(), paper_XIII=walk(), measurements=measured)
    (HERE/"time-face.json").write_text(json.dumps(results, indent=2)+"\n")
    if args.plot:
        figure(jumps)
    print("Verified chamber projection, walk, mass differences and evaluated ground states.")
