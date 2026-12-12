#!/usr/bin/env python3
"""Transfer of observed two-neutron gap changes across paired shell boundaries."""

import argparse
import csv
import json
from itertools import combinations, permutations
from pathlib import Path

import numpy as np
import sympy as sp

from verify_alpha_isobars import data, gaps, liquid_drop
from verify_sierpinski_counts import shell_pairs, landmarks


SHELLS = [2*shell_pairs(i) for i in range(1, 9)]
REGIONS = list(zip(SHELLS, SHELLS[1:]))
LIGHT, HEAVY = REGIONS[4:6]  # (Z0,N0) = (50,82), (82,126)
J = np.arange(5)
C_XI = 17*.51099895/4  # MeV. Identifying this with a pair cost is a trial assumption.


def vacancy(j):
    """1 - mu_b(j^2), including the limit at j=0."""
    return 2/(1+np.sqrt(1+4*j*j))


def cumulative(j):
    return sum(vacancy(i) for i in range(1, j+1))


def vpn(b, z, n):
    return (b[z, n]-b[z-2, n]-b[z, n-2]+b[z-2, n-2])/4


def audit_differences(b, d):
    p, q, r, s, t, u = sp.symbols("p q r s t u")
    # Rows are successive Z, columns are N-2, N and N+2.
    drop = (2*q-p-r)-(2*t-s-u)
    assert sp.expand(drop-((u-r-t+q)-(t-q-s+p))) == 0
    count = 0
    for (z, n), value in d.items():
        if (z-2, n) in d:
            assert abs(d[z-2, n]-value-4*(vpn(b, z, n+2)-vpn(b, z, n))) < 5e-12
            count += 1
    return count


def grid(d, region, positions=J):
    z0, n0 = region
    return np.array([[d.get((z0+2*int(j), n0-2*r), np.nan) for j in positions]
                     for r in (0, 1)])


def contrast(a, j):
    # Both centers have mass Z0+N0+2j, so a common mass-only term drops out.
    return a[0, j]-a[1, j+1]


def mae(errors):
    return float(np.mean(np.abs(errors)))


def compare_models(b, d, target, source):
    x, y = grid(d, target), grid(d, source)
    assert np.isfinite(x).all() and np.isfinite(y).all()
    results = []
    for j in range(4):
        held = {target[0]+2*j, target[0]+2*j+2}
        train = J[(J != j) & (J != j+1)]
        # Mask both elements before recomputing the gaps and all predictors.
        allowed = gaps({k: v for k, v in b.items() if k[0] not in held})
        masked = grid(allowed, target)
        assert np.isnan(masked[:, [j, j+1]]).all()
        np.testing.assert_array_equal(masked[:, train], x[:, train])
        donor = grid(allowed, source)
        np.testing.assert_array_equal(donor, y)
        diff = (masked[:, train]-donor[:, train]).mean(axis=1)
        est = donor+diff[:, None]

        def fit(t, degree=1):
            return np.array([np.polyval(np.polyfit(t[train], row[train], degree), t)
                             for row in masked])

        h = np.array([cumulative(k) for k in J])
        # A second hypothesis fixes the same vacancy decrement on both rows.
        fixed = -C_XI*h
        hypotheses = {
            "transfer": est,
            "constant": fit(J, 0),
            "linear": fit(J),
            "quadratic": fit(J, 2),
            "log": fit(np.log1p(J)),
            "bound_fill": fit(1-vacancy(J)),
            "cumulative_vacancy": fit(h),
            "copy_donor": donor,
            "fixed_XI_vacancy": (masked[:, train]-fixed[train]).mean(axis=1)[:, None]+fixed,
        }
        predictions = {name: float(contrast(m, j)) for name, m in hypotheses.items()}
        results.append(dict(j=j, held_Z=sorted(held), train_positions=train.tolist(),
                            A=sum(target)+2*j, shifts=diff.tolist(),
                            measured_gaps=[float(x[0, j]), float(x[1, j+1])],
                            transferred_gaps=[float(est[0, j]), float(est[1, j+1])],
                            measured=float(contrast(x, j)), estimates=predictions))
    errors = {name: mae([r["estimates"][name]-r["measured"] for r in results])
              for name in results[0]["estimates"]}
    return {"folds": results, "MAE_MeV": errors}


def ordered_score(x, y):
    """Mean absolute contrast error from a common relative alignment."""
    return mae([contrast(x-y, j)-np.delete((x-y)[0]-(x-y)[1], [j, j+1]).mean()
                for j in range(4)])


def loo(x, y):
    # At a single row the error equals the offset minus its other-position mean.
    delta = x-y
    return mae(delta-delta.mean())*len(delta)/(len(delta)-1)


def region_scan(d):
    scans = []
    for one, two in combinations(REGIONS, 2):
        x, y = grid(d, one)[0], grid(d, two)[0]
        mask = np.isfinite(x+y)
        if sum(mask) < 3:
            continue
        x, y = x[mask], y[mask]
        scans.append(dict(N=[one[1], two[1]], positions=J[mask].tolist(),
                          transfer=loo(x, y), first_flat=loo(x, 0.), second_flat=loo(y, 0.)))
    return scans


def windows(d):
    """All complete five-position windows in the same two neutron regions."""
    def starts(n):
        return [z for z in sorted({z for z, nn in d if nn == n})
                if np.isfinite(grid(d, (z, n))).all()]
    rows = []
    for z in starts(82):
        for w in starts(126):
            value = ordered_score(grid(d, (z, 82)), grid(d, (w, 126)))
            rows.append(dict(first_Z=z, second_Z=w, mae=value))
    return sorted(rows, key=lambda row: row["mae"])


def theory_controls(d):
    path = Path(__file__).with_name("walk-theory-controls.csv")
    with path.open(newline="") as source:
        rows = list(csv.DictReader(source))
    assert len(rows) == 43
    out = {}
    for name in ("FRDM2012_MeV", "HFB14_MeV"):
        # Hydrogen and neutron references are affine and vanish in the gap.
        theory = gaps({(int(r["Z"]), int(r["N"])): -float(r[name]) for r in rows})
        controls = {}
        for region in (LIGHT, HEAVY):
            t, a = grid(theory, region), grid(d, region)
            contrasts = [float(contrast(t, i)) for i in range(4)]
            controls[region[1]] = dict(contrasts=contrasts,
                mae=mae([c-contrast(a, i) for i, c in enumerate(contrasts)]))
        out[name] = dict(controls=controls, U218_gap=theory[92, 126])
    return out


def profile(b, d, region):
    z0, n = region
    rows = []
    for j in range(-1, 5):
        z = z0+2*j
        row = {"Z": z, "N": n, "A": z+n, "pair_step": j,
               "landmarks": landmarks(z), "gap_MeV": d[z, n],
               "gap_below_MeV": d[z, n-2]}
        if j >= 0:
            row.update(below_vpn=vpn(b, z, n), above_vpn=vpn(b, z, n+2),
                       drop_from_previous=d[z-2, n]-d[z, n])
        rows.append(row)
    return rows


def extrapolate(d):
    x, y = grid(d, LIGHT), grid(d, HEAVY)
    offset = (y-x).mean(axis=1)
    # Cross back to the hole side with the offset fixed by j=0,...,4.
    hole = grid(d, LIGHT, [-1])[0, 0]+offset[0]
    observed = grid(d, HEAVY, [-1])[0, 0]
    assert abs(hole-observed) > .8
    # Carry the first five matched points forward by one pair.
    assert (92, 126) not in d
    predicted = d[60, 82]+offset[0]
    alternatives = d[60, 82]+y[0]-x[0]
    return dict(hole_estimate=hole, hole_observed=observed,
                U218_gap_estimate=predicted, single_anchor_range=[min(alternatives), max(alternatives)],
                linear_extrapolation=float(np.polyval(np.polyfit(J, y[0], 1), 5)),
                constant_last=float(y[0, -1]))


def run():
    b, _ = data()
    d = gaps(b)
    checks = audit_differences(b, d)
    x, y = grid(d, LIGHT), grid(d, HEAVY)
    for j in J:
        assert landmarks(50+2*j) == landmarks(82+2*j)
    assert landmarks(50) == landmarks(52) and d[50, 82]-d[52, 82] > 1.
    lh = compare_models(b, d, LIGHT, HEAVY)
    hl = compare_models(b, d, HEAVY, LIGHT)
    score = ordered_score(x, y)
    assert abs(score-lh["MAE_MeV"]["transfer"]) < 1e-12
    # Reversing the two regions negates each error and adds no independent folds.
    for first, second in zip(lh["folds"], hl["folds"]):
        assert abs(sum(f["estimates"]["transfer"]-f["measured"] for f in (first, second))) < 1e-12
    scores = sorted((ordered_score(x, y[:, p]), p) for p in permutations(range(5)))
    assert scores[0][1] == tuple(range(5))
    scans = region_scan(d)
    shifted = windows(d)
    assert len(shifted) == 14 and abs(shifted[0]["mae"]-score) < 1e-12
    smooth = gaps({k: liquid_drop(*k) for k in b})
    subtracted = {k: d[k]-smooth[k] for k in d}
    smooth_score = ordered_score(grid(subtracted, LIGHT), grid(subtracted, HEAVY))
    step_vac = [cumulative(i) for i in J]
    for region, arr in ((LIGHT, x), (HEAVY, y)):
        print("Region", region, "gap losses from j=0:", (arr[0, 0]-arr[0]).round(6))
    print("Pairs checked:", checks, "Permutation runner-up:", scores[1])
    print("MAEs:", lh["MAE_MeV"])
    print("Shell comparisons:", len(scans))
    print("Stress tests and extrapolation:", extrapolate(d))
    return dict(units="MeV", profiles=[profile(b, d, r) for r in (LIGHT, HEAVY)],
                mixed_difference_checks=checks, tin_region=lh, lead_region=hl, scans=scans,
                shifted_windows=shifted, theory=theory_controls(d),
                next_best_permutation=dict(mae=scores[1][0], order=scores[1][1]),
                bw_subtracted_mae=smooth_score, fixed_XI_loss=[C_XI*h for h in step_vac],
                stress=extrapolate(d))



def draw(out, filename):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    ink, gray, teal, rust = "#132d47", "#4a6277", "#007d78", "#bf4e2a"
    with plt.rc_context({"font.family": "DejaVu Sans", "font.size": 10,
                         "text.color": ink, "axes.labelcolor": gray,
                         "xtick.color": gray, "ytick.color": gray}):
        fig, (top, low) = plt.subplots(1, 2, figsize=(12.3, 5.85),
                                       gridspec_kw={"width_ratios": [1.18, 1]})
        fig.subplots_adjust(left=.081, right=.974, top=.728, bottom=.245, wspace=.29)
        fig.text(.035, .91, "A similar loss of neutron shell gap after tin and lead",
                 fontsize=19, weight="bold")
        fig.text(.036, .843, "AME2020    /    Each step adds two protons at fixed neutron number. The shaded step removes two.",
                 fontsize=11, color=gray)
        for ax in (top, low):
            ax.spines[:].set_visible(False)
            ax.set_axisbelow(True)
            ax.grid(axis="y", color="#dbe5eb")
            ax.tick_params(length=0, pad=7)
        top.set_title("A    Gap lost relative to the closed nucleus", loc="left", weight="bold", pad=14)
        top.axvspan(-1.23, -.5, color="#f1f4f7", zorder=-1)
        top.plot(J, out["fixed_XI_loss"], lw=1.7, color=gray, ls="--", label="Trial vacancy law")
        for region, color, marker, label in zip(out["profiles"], (teal, rust), ("o", "s"),
                                                ("Tin region, N = 82", "Lead region, N = 126")):
            loss = np.array([region[1]["gap_MeV"]-row["gap_MeV"] for row in region])
            top.plot(np.arange(-1, 5), loss, color=color, lw=2.15,
                     marker=marker, ms=6, label=label)
        top.set_xticks(range(-1, 5), ["−1\nCd / Hg", "0\nSn / Pb", "1\nTe / Po", "2\nXe / Rn",
                                     "3\nBa / Ra", "4\nCe / Th"])
        top.set(xlim=(-1.23, 4.25), ylim=(-.16, 3.68), ylabel="Loss of two-neutron gap (MeV)")
        top.legend(loc="upper left", frameon=False, fontsize=9.7)
        low.set_title("B    Withhold both named elements", loc="left", weight="bold", pad=14)
        folds = out["tin_region"]["folds"]
        positions = np.arange(4)
        low.plot(positions, [f["measured"] for f in folds], "o", color=ink, ms=9, label="Measured")
        low.plot(positions, [f["estimates"]["transfer"] for f in folds], "D",
                 ms=7.4, markerfacecolor="white", markeredgewidth=1.8, color=teal, label="From lead region")
        low.plot(positions, [f["estimates"]["linear"] for f in folds], "x", color=rust,
                 ms=9, mew=2, label="Linear extrapolation or interpolation")
        low.set_xticks(positions, ["Sn / Te\n132", "Te / Xe\n134", "Xe / Ba\n136", "Ba / Ce\n138"])
        low.set(xlim=(-.36, 3.36), ylim=(2.8, 7.47), ylabel="Same-mass gap difference (MeV)")
        low.legend(loc="upper right", frameon=False, fontsize=9.5)
        fig.text(.037, .105, "A    The two patterns diverge on the proton-hole side. The dashed line uses the Paper XI scale with a restarted pair walk.",
                 color=gray, fontsize=9.5)
        fig.text(.037, .057, "B    Each estimate uses the lead-region curve and offsets from three other elements. The four comparisons share data.",
                 color=gray, fontsize=9.5)
        fig.savefig(filename, dpi=180)
        plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", type=Path)
    parser.add_argument("--figure", type=Path)
    args = parser.parse_args()
    results = run()
    if args.json:
        args.json.write_text(json.dumps(results, indent=2, allow_nan=False)+"\n")
    if args.figure:
        draw(results, args.figure)
