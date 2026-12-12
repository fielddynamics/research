#!/usr/bin/env python3
"""Explore proton-pair response and odd-Z staggering at neutron closures."""

import argparse
import json
from pathlib import Path

import numpy as np
import sympy as sp

from verify_walk_transfer import C_XI, LIGHT, HEAVY, REGIONS, SHELLS, data, gaps, mae, vacancy
from verify_sierpinski_counts import f

K = 4
WEIGHT = (K-1)/K
FACE = 1/(K*K)
RECIPROCAL = f(4, -1)/f(4, 0)
STEPS = np.arange(1, 2*K+1)
ODD = STEPS % 2 == 1


def all_gaps(b):
    """Keep even neutron counts and both proton parities."""
    return {(z, n): 2*v-b[z, n-2]-b[z, n+2] for (z, n), v in b.items()
            if n % 2 == 0 and (z, n-2) in b and (z, n+2) in b}


def staggering(d):
    return {(z, n): val-(d[z-1, n]+d[z+1, n])/2 for (z, n), val in d.items()
            if z % 2 and (z-1, n) in d and (z+1, n) in d}


def audit(b, d, odd):
    # The proton odd-even indicator, evaluated at three neutron counts.
    def pairing(z, n):
        return (b[z-1, n]+b[z+1, n])/2-b[z, n]

    for (z, n), observed in odd.items():
        value = pairing(z, n-2)+pairing(z, n+2)-2*pairing(z, n)
        assert abs(value-observed) < 4e-12
    assert {k: v for k, v in d.items() if k[0] % 2 == 0} == gaps(b)
    assert len(odd) == 455

    # Splitting a unit pulse is exact. Assigning the projected norms to
    # energy coefficients and choosing the relative sign are hypotheses.
    face = sp.ones(16)/16
    channels = sp.kronecker_product(sp.eye(4), sp.ones(4)/4)
    parts = (sp.eye(16)-channels, channels-face, face)
    for i, p in enumerate(parts):
        for j, q in enumerate(parts):
            assert p*q == (p if i == j else sp.zeros(16))
    assert [set(p.diagonal()) for p in parts] == [{sp.Rational(i, 16)} for i in (12, 3, 1)]
    assert sum(parts, sp.zeros(16)) == sp.eye(16)
    # Any aligned, opposite pair is pure local contrast.
    p, q, t = sp.symbols("p q t", nonnegative=True)
    kernel = p*parts[0]+q*parts[1]+t*parts[2]
    for i in range(0, 16, 2):
        first = sp.eye(16)[:, i]
        pair = first-sp.eye(16)[:, i+1]
        full = pair.dot(kernel*pair)
        offset = full/2-first.dot(kernel*first)
        assert full == 2*p and sp.expand(full/8-offset) == (3*q+t)/16
    # For arbitrary equal-cost pulses, the slack is a squared norm.
    cost, cross = sp.symbols("cost cross", real=True)
    full = 2*cost+2*cross
    assert sp.expand(full/4-(full/2-cost)-(2*cost-2*cross)/4) == 0
    v, d0, prev, c, a, h = sp.symbols("v d0 prev c a h")
    even = d0-c*(prev+a*v)
    middle = d0-c*(prev+a*v/2-h)
    assert sp.simplify(middle-(d0-c*prev+even)/2-c*h) == 0
    x = sp.Symbol("x", positive=True)
    vac = 2/(1+sp.sqrt(1+4*x))
    assert sp.simplify(x*vac**2+vac-1) == 0
    for j in range(1, 65):
        assert bool(WEIGHT*vacancy(j)/2 < FACE) == (j*j > 30)


def gate(address):
    """Number of inverted digits at a zero-based position in a 64-step cycle."""
    return sum((address//stride) % 4 == 3 for stride in (1, 4, 16))


def loss(k, a=WEIGHT, h=FACE, *, start=None):
    """Cumulative loss of gap after k protons. Terminal odd step is half a pair."""
    assert k >= 0
    total = 0.
    for i in range(k):
        # Literal depth control applies the published attenuation per slot.
        coeff = a if start is None else WEIGHT**gate(start+i)
        total += coeff*vacancy(1+i//2)/2
    return float(C_XI*(total-h*(k % 2)))


def predicted(region, steps=STEPS):
    z, n = region
    methods = {
        "unscaled": dict(a=1., h=0.),
        "one_gate": dict(h=0.),
        "inverse_ratio": dict(a=RECIPROCAL, h=0.),
        "literal_restart": dict(start=0, h=0.),
        "literal_Z": dict(start=z, h=0.),
        "literal_A": dict(start=z+n, h=0.),
        "one_gate_face": {},
        "inverse_ratio_face": dict(a=RECIPROCAL),
    }
    return {name: np.array([loss(k, **kw) for k in steps]) for name, kw in methods.items()}


def measured(d, region, steps=STEPS):
    z, n = region
    return np.array([d[z, n]-d[z+int(k), n] for k in steps])


def errors(residual):
    return {"even": mae(residual[~ODD]), "odd": mae(residual[ODD]),
            "all": mae(residual), "worst": float(np.max(abs(residual)))}


def fit_shape(train, coord):
    # Least squares with zero loss at the closure and a separate odd shift.
    design = np.column_stack((coord, -ODD.astype(int)))
    beta = np.linalg.lstsq(design, train, rcond=None)[0]
    return beta, design @ beta


def compare(d):
    results, residuals = {}, {}
    for region, other in ((LIGHT, HEAVY), (HEAVY, LIGHT)):
        z, n = region
        truth, donor = measured(d, region), measured(d, other)
        guesses = predicted(region)
        raw = guesses["unscaled"]
        coeffs = {}
        for name, coord in (("vacancy", raw), ("linear", STEPS), ("log", np.log1p(STEPS/2)),
                            ("fill", 1-vacancy(STEPS/2))):
            beta, guesses["other_"+name] = fit_shape(donor, coord)
            coeffs[name] = beta.tolist()
        guesses["other_measured"] = donor
        even = truth[~ODD]
        step_ratio = np.diff(np.r_[0., even])/np.diff(np.r_[0., raw[~ODD]])
        for name, estimate in guesses.items():
            residuals.setdefault(name, []).append(estimate-truth)
        results[n] = {
            "anchor": d[z, n], "loss": truth.tolist(),
            "observed_step_multipliers": step_ratio.tolist(),
            "four_pair_ratio": float(even[-1]/raw[-1]),
            "effective_odd_deferral_MeV": (WEIGHT*raw[ODD]-truth[ODD]).tolist(),
            "coefficients_from_other": coeffs,
            "predictions": {name: vals.tolist() for name, vals in guesses.items()},
            "error": {name: errors(est-truth) for name, est in guesses.items()},
        }
    pooled = {}
    for name, rows in residuals.items():
        arr = np.array(rows)
        pooled[name] = dict(even=mae(arr[:, ~ODD]), odd=mae(arr[:, ODD]), all=mae(arr))
    return results, pooled


def summarize(values):
    v = np.asarray(values)
    return dict(count=len(v), positive=int(sum(v > 0)), median=float(np.median(v)),
                mean=float(np.mean(v)), mae_zero=mae(v), mae_face=mae(v-C_XI*FACE))


def offset_checks(odd):
    out = {}
    for group, rule in (
            ("first_four", lambda z, n: any(n == nn and z0 < z < z0+9 for z0, nn in (LIGHT, HEAVY))),
            ("all_closed", lambda z, n: n in SHELLS),
            ("all_open", lambda z, n: n not in SHELLS),
            ("heavy_closed", lambda z, n: n >= 50 and n in SHELLS),
            ("heavy_open", lambda z, n: n >= 50 and n not in SHELLS)):
        selected = {key: val for key, val in odd.items() if rule(*key)}
        out[group] = summarize(list(selected.values()))
        local = [v-(odd[z, n-2]+odd[z, n+2])/2 for (z, n), v in selected.items()
                 if (z, n-2) in odd and (z, n+2) in odd]
        out[group]["adjacent_control"] = {"n": len(local), "positive": sum(v > 0 for v in local),
                                           "median": float(np.median(local))}
    out["by_shell"] = {n: summarize([v for (z, m), v in odd.items() if m == n])
                       for n in SHELLS if any(m == n for z, m in odd)}
    out["negative_heavy"] = [dict(z=z, n=n, observed=v) for (z, n), v in odd.items()
                             if n in SHELLS and n >= 50 and v < 0]
    return out


def regional_checks(d):
    regions = []
    for z, n in REGIONS:
        # The first complete sample can begin after the proposed origin.
        idx = [k for k in range(9) if (z+k, n) in d]
        if len(idx) < 2:
            continue
        first = idx[0]
        observed = [d[z+first, n]-d[z+k, n] for k in idx[1:]]
        expected = [loss(k)-loss(first) for k in idx[1:]]
        regions.append(dict(z=z, n=n, positions=idx, error=mae(np.subtract(observed, expected)),
                            flat=mae(observed)))
    shifted = []
    for z, n in sorted(d):
        if z % 2 or n not in SHELLS or not all((z+i, n) in d for i in range(9)):
            continue
        target = measured(d, (z, n))
        shifted.append({"Z": z, "N": n, "mae": mae(predicted((z, n))["one_gate_face"]-target)})
    return regions, sorted(shifted, key=lambda r: r["mae"])



def pair_bounds(d, odd):
    """Necessary inequalities for an additive, isolated pair cost."""
    rows = []
    for z0, n in (LIGHT, HEAVY):
        for j in range(1, K+1):
            z = z0+2*j-1
            delta = d[z-1, n]-d[z+1, n]
            o = odd[z, n]
            assert delta > 0
            assert abs(o-delta/2-(d[z, n]-d[z-1, n])) < 1e-12
            rows.append(dict(Z=z, N=n, pair=j, drop=delta, offset=o, ratio=o/delta,
                             face_excess=o-delta/8, equal_cost_excess=o-delta/4,
                             nonnegative_excess=o-delta/2))
    counts = {key: sum(row[key] > 0 for row in rows)
              for key in ("face_excess", "equal_cost_excess", "nonnegative_excess")}
    assert list(counts.values()) == [7, 4, 2]
    return dict(rows=rows, violations=counts)


def local_prediction(d, z, n, offset):
    """Estimate D(z+1,n) using the odd center z and the lower even neighbor."""
    return 2*d[z, n]-d[z-1, n]-2*offset


def local_checks(d, odd):
    heavy = [n for n in SHELLS if 50 <= n <= 126]
    chosen = [(z, n) for (z, n) in odd if n in heavy]
    remaining = [(z, n) for z, n in chosen
                 if not any(n == nn and 0 < z-z0 < 9 for z0, nn in (LIGHT, HEAVY))]
    out = {"other_centers": summarize([odd[k] for k in remaining])}
    for label, rows in [("all", chosen), ("outside", remaining)]+[
            (str(m), [(z, n) for z, n in chosen if n == m]) for m in heavy]:
        err = []
        for z, n in rows:
            # No mass from the target neutron row or its two neighbors in the median.
            other = np.median([odd[k] for k in chosen if k[1] != n])
            estimates = [d[z, n], local_prediction(d, z, n, 0.),
                         local_prediction(d, z, n, FACE*C_XI),
                         local_prediction(d, z, n, other)]
            err.append(np.array(estimates)-d[z+1, n])
        out[label] = dict(zip(("carry", "linear", "face", "other_shell_median"),
                              np.mean(np.abs(err), axis=0).tolist()))
    return out


def extrapolations(d):
    out = {}
    for z, n in (LIGHT, HEAVY):
        i = z+9
        limit = local_prediction(d, i, n, 0.)
        walk = d[z, n]-loss(10)
        row = dict(even=d[i-1, n], odd=d[i, n], sign_limit=limit,
                   face=local_prediction(d, i, n, FACE*C_XI),
                   walk=walk, walk_implied_stagger=(limit-walk)/2,
                   observed=d.get((i+1, n)))
        if (z, n) == HEAVY:
            transfer = d[60, 82]+np.mean([d[82+j, 126]-d[50+j, 82] for j in range(0, 9, 2)])
            row.update(transfer=transfer, transfer_implied_stagger=(limit-transfer)/2)
        out[n] = row
    return out


def run():
    binding, _ = data()
    d = all_gaps(binding)
    odd = staggering(d)
    audit(binding, d, odd)
    fits, pooled = compare(d)
    regions, shifted = regional_checks(d)
    offsets = offset_checks(odd)
    bounds = pair_bounds(d, odd)
    print("Pair bound violations", bounds["violations"])
    checks = local_checks(d, odd)
    extrap = extrapolations(d)
    later = {}
    for z, n in (LIGHT, HEAVY):
        later[n] = [dict(k=k, observed=d[z, n]-d[z+k, n], predicted=loss(k))
                    for k in range(9, 33) if (z+k, n) in d]
    assert len(shifted) == 17
    assert [(r["Z"], r["N"]) for r in shifted[:2]] == [LIGHT, HEAVY]
    assert offsets["heavy_closed"]["positive"] == 21 and offsets["heavy_open"]["positive"] == 157
    assert abs(pooled["one_gate_face"]["all"]-.04250588659) < 1e-10
    assert abs(extrap[126]["transfer"]-2.426177086) < 1e-9
    assert extrap[126]["observed"] is None
    assert abs(extrap[82]["observed"]-extrap[82]["face"]) < .05
    print("Verified mixed difference at", len(odd), "odd-proton centers.")
    for label, record in pooled.items():
        print(label, *(f"{key}={v:.6f}" for key, v in record.items()))
    print("Local gap checks", checks)
    print("Fifth-pair tests", extrap)
    return dict(units="MeV", XI_scale=C_XI, common_face_cost=C_XI*FACE,
                fit=fits, errors=pooled, regions=regions, starts=shifted,
                later=later, offsets=offsets, bounds=bounds, local=checks, next_pair=extrap,
                centers=[dict(Z=z, N=n, stagger=v) for (z, n), v in sorted(odd.items())])


def draw(r, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    navy, grey, green, red = "#142E46", "#526B7F", "#047771", "#B94C29"
    with plt.rc_context({"font.size": 10, "text.color": navy, "axes.labelcolor": grey,
                         "xtick.color": grey, "ytick.color": grey, "font.family": "DejaVu Sans"}):
        fig, (walk, mid) = plt.subplots(1, 2, figsize=(12.6, 5.85),
                                        gridspec_kw={"width_ratios": [1.2, 1]})
        fig.subplots_adjust(top=.73, left=.068, right=.976, bottom=.228, wspace=.27)
        fig.text(.032, .91, "Adding one proton at a time after tin and lead",
                 weight="bold", fontsize=19)
        fig.text(.033, .844, "AME2020    /    Two-neutron gaps at fixed neutron number    /    Energies in MeV",
                 fontsize=11, color=grey)
        for ax in (walk, mid):
            ax.spines[:].set_visible(False)
            ax.set_axisbelow(True)
            ax.grid(axis="y", lw=.7, color="#dce5ed")
            ax.tick_params(length=0, pad=6)
        walk.set_title("A    Gap loss from the closed nucleus", loc="left", pad=15, weight="bold")
        walk.axvspan(8.5, 14.3, color="#eef3f7", zorder=-1)
        t = np.arange(15)
        walk.plot(t, [loss(i) for i in t], lw=1.6, ls="--", color=navy, label="Trial response")
        for n, title, col, marker in ((82, "After Sn", green, "o"), (126, "After Pb", red, "s")):
            values = [0.]+r["fit"][n]["loss"]+[p["observed"] for p in r["later"][n]]
            positions = list(range(9))+[p["k"] for p in r["later"][n]]
            walk.scatter(positions, values, s=35, marker=marker,
                         color=col, edgecolor="white", lw=.65, label=title, zorder=4)
        walk.set(xlabel="Protons added", ylabel="Gap loss (MeV)", xlim=(-.25, 14.3), ylim=(-.15, 3.73))
        walk.set_xticks(np.arange(0, 15, 2))
        walk.legend(frameon=False, loc="upper left")
        walk.text(11.4, .35, "Beyond four pairs", ha="center", color=grey)
        mid.set_title("B    Odd-proton gap above the midpoint", loc="left", pad=15, weight="bold")
        mid.axhline(0, color=grey, lw=1)
        mid.axhline(FACE*C_XI, color=navy, ls="--", lw=1.5)
        for i, n in enumerate((50, 82, 126)):
            points = [p for p in r["centers"] if p["N"] == n]
            locs = np.linspace(i-.29, i+.29, len(points))
            for loc, val in zip(locs, points):
                mid.scatter(loc, val["stagger"], s=38, zorder=3,
                            color=green if val["stagger"] > 0 else red)
        mid.set_xticks([0, 1, 2], ["N = 50", "N = 82", "N = 126"])
        mid.set(ylabel="Odd gap minus neighbor mean (MeV)", ylim=(-.51, .76), xlim=(-.48, 2.48))
        mid.text(2, .20, "Trial  +0.136", ha="center", color=navy)
        mid.text(1.32, -.415, "Tb-147", color=red, va="center")
        fig.text(.035, .100, "A    The first eight steps helped select the model. Later measurements test how far the pattern extends.",
                 color=grey, fontsize=9.6)
        fig.text(.035, .055, "B    Each group runs from lower to higher proton count. A positive value means the odd element retains a larger gap.",
                 color=grey, fontsize=9.6)
        fig.savefig(path, dpi=185)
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
