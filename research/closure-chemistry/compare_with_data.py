#!/usr/bin/env python3
"""
Section E: comparisons with tabulated atomic data
=================================================

Part 1 screens by the depth tower and compares with tabulated effective
charges. Part 2 asks which function of the shell fill tracks electronegativity
and hardness (the reflection-odd and reflection-even descriptors of Section B).

Exploratory [E] / observational [O]. NOT pre-registered: the depth family and
the hybrid rule below were designed after the two pre-registered screening
tests in research/atomic-properties/ had been evaluated. Treat every number
here as a lead to be registered and tested on new elements, not as a result.

Rule under test. Electron j screens electron i by s_ij = mu_d(r_i / r_j), with
every Slater group's Z_eff and radius r = n^2 a0 / Z_eff solved
self-consistently (the harness of research/atomic-properties/screening_bound.py,
unchanged). mu_d is the law of depth d of Section A:

    x = q + q^2 + ... + q^(d+1),   odds  mu/(1-mu) = q + ... + q^d.

d = 1 is the bound law (pre-registration 2), d -> infinity the one-directional
law (pre-registration 1). The hybrid rule uses the bound law between electrons
of one group (each is source and response) and the one-directional law between
groups (the framework's reading of a completed block as a pointer).

    python3 -B compare_with_data.py
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "atomic-properties"))

import screening_bound as sb                                    # noqa: E402
from baseline_comparison import A0_PM, mape, spearman           # noqa: E402
from scipy.optimize import brentq                               # noqa: E402

CHECKS = []


def check(label, ok, detail=""):
    CHECKS.append(bool(ok))
    print(f"  [{'PASS' if ok else 'FAIL'}] {label}" + (f"   {detail}" if detail else ""))


def mu_depth(d):
    def law(x):
        if x <= 0:
            return 0.0
        q = brentq(lambda v: sum(v ** k for k in range(1, d + 2)) - x, 0.0, max(1.0, x) + 1.0,
                   xtol=1e-14, rtol=1e-14)
        r = sum(q ** k for k in range(1, d + 1))
        return r / (1.0 + r)
    return law


def solve(config, Z, same, other, iters=4000, tol=1e-11):
    """Self-consistent Z_eff per group; `same` acts within a group, `other` between groups."""
    gr = sb.groups(config)
    zeff = [float(Z)] * len(gr)
    for _ in range(iters):
        r = [n * n * A0_PM / z for (n, _, _), z in zip(gr, zeff)]
        new = []
        for a in range(len(gr)):
            s = 0.0
            for b in range(len(gr)):
                count = gr[b][2] - (1 if a == b else 0)
                if count:
                    s += count * (same if a == b else other)(r[a] / r[b])
            new.append(max(Z - s, 0.05))
        done = max(abs(u - v) for u, v in zip(new, zeff)) < tol
        zeff = [0.5 * u + 0.5 * v for u, v in zip(new, zeff)]
        if done:
            break
    o = sb.outer_index(gr)
    return zeff[o], gr[o][0] ** 2 * A0_PM / zeff[o]


def r_squared(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((a - mx) ** 2 for a in xs)
    sxy = sum((a - mx) * (b - my) for a, b in zip(xs, ys))
    syy = sum((b - my) ** 2 for b in ys)
    return sxy * sxy / (sxx * syy)


def fill_descriptors():
    """Part 2: which function of the fill k/8 tracks electronegativity and hardness."""
    import csv
    with open(os.path.join(HERE, "..", "atomic-properties", "data", "atomic_reference.csv")) as fh:
        ref = {int(r["Z"]): r for r in csv.DictReader(fh)}
    print("\n" + "=" * 86)
    print("  PART 2: FILL DESCRIPTORS   (s+p shell of capacity 8, k = 1..7; periods 2 and 3)")
    print("=" * 86)
    print(f"  {'':10s} {'quantity':22s} {'share diff.':>12} {'rapidity':>10} {'odds':>8} {'load':>8}")
    out = {}
    for name, zs in (("period 2", range(3, 10)), ("period 3", range(11, 18))):
        k = [z - zs[0] + 1 for z in zs]
        sigma = [(2 * a - 8) / 8 for a in k]                       # share difference 2 mu - 1
        rap = [0.5 * math.log(a / (8 - a)) for a in k]             # (1/2) ln(odds)
        odds = [a / (8 - a) for a in k]
        load = [a * (8 - a) / 8 for a in k]                        # 8 kappa_2
        ie = [float(ref[z]["ie_eV"]) for z in zs]
        ea = [float(ref[z]["ea_eV"]) for z in zs]
        series = {"Pauling electroneg.": [float(ref[z]["en_pauling"]) for z in zs],
                  "Mulliken (I+A)/2": [(a + b) / 2 for a, b in zip(ie, ea)],
                  "hardness (I-A)/2": [(a - b) / 2 for a, b in zip(ie, ea)]}
        for label, y in series.items():
            r2 = [r_squared(d, y) for d in (sigma, rap, odds, load)]
            out[(name, label)] = r2
            print(f"  {name:10s} {label:22s} {r2[0]:12.3f} {r2[1]:10.3f} {r2[2]:8.3f} {r2[3]:8.3f}")
    print("  (entries are R^2 of a straight-line fit; two fitted constants each)")
    check("E10 Pauling electronegativity is linear in the share difference sigma = 2 mu - 1 (R^2 > 0.98)",
          all(out[(p, "Pauling electroneg.")][0] > 0.98 for p in ("period 2", "period 3")))
    check("E11 the bare odds k/(8-k), the slope of the one-directional work potential, do not track it",
          all(out[(p, "Pauling electroneg.")][2] < 0.85 for p in ("period 2", "period 3")))
    check("E12 hardness does not follow the load kappa_2 (negative result: R^2 < 0.2)",
          all(out[(p, "hardness (I-A)/2")][3] < 0.2 for p in ("period 2", "period 3")))


def main():
    rows = sb.load_all()
    zc = [r["zeff"] for r in rows]
    sym = [r["symbol"] for r in rows]
    rcov = [r["r_cov"] for r in rows]
    first, second = list(range(20)), list(range(20, len(rows)))
    nn = [i for i in range(len(rows)) if sym[i] not in sb.NOBLE]
    pick = lambda v, idx: [v[i] for i in idx]

    def score(same, other):
        z, r = zip(*(solve(x["config"], x["Z"], same, other) for x in rows))
        return (mape(pick(z, first), pick(zc, first)), mape(pick(z, second), pick(zc, second)),
                spearman(list(z), zc), sb.radius_lrms(r, rcov, nn), z)

    zs, rs = zip(*(sb.slater(x["config"], x["Z"]) for x in rows))
    slater = (mape(pick(zs, first), pick(zc, first)), mape(pick(zs, second), pick(zc, second)),
              spearman(list(zs), zc), sb.radius_lrms(rs, rcov, nn))

    U, B = sb.mu_unbound, sb.mu_bound
    print("=" * 86)
    print("  SCREENING BY THE DEPTH TOWER   (exploratory, not pre-registered)")
    print("=" * 86)
    print(f"  {'rule':44s} {'Z=1-20':>8} {'Z=21-36':>8} {'rank':>7} {'radius':>8}")
    print(f"  {'':44s} {'err %':>8} {'err %':>8} {'corr':>7} {'log-RMS':>8}")
    line = lambda name, t: print(f"  {name:44s} {t[0]:8.1f} {t[1]:8.1f} {t[2]:7.3f} {t[3]:8.3f}")
    line("Slater's rules (1930)", slater)
    res = {}
    res["inf"] = score(U, U)
    res[1] = score(B, B)
    line("one-directional law, d = infinity (prereg 1)", res["inf"])
    line("bound law, d = 1 (prereg 2)", res[1])
    depths = list(range(2, 13))
    for d in depths:
        res[d] = score(mu_depth(d), mu_depth(d))
        line(f"depth {d}", res[d])
    hyb = score(B, U)
    line("hybrid: bound within a group, one-dir. between", hyb)
    hyb6 = score(B, mu_depth(6))
    line("hybrid: bound within a group, depth 6 between", hyb6)

    print("\n  Regression against the archived pre-registered results")
    check("E1  one-directional rule reproduces 10.5% (Z = 1-20) and 9.4% (Z = 21-36)",
          abs(res["inf"][0] - 10.5) < 0.06 and abs(res["inf"][1] - 9.4) < 0.06)
    check("E2  bound rule reproduces 37.9% and 100.0%",
          abs(res[1][0] - 37.9) < 0.06 and abs(res[1][1] - 100.0) < 0.06)
    check("E3  depth 1 of the tower is the bound law; depth 60 is the one-directional law to 1e-6",
          all(abs(mu_depth(1)(x) - B(x)) < 1e-12 for x in (0.3, 1.0, 4.0, 9.0))
          and all(abs(mu_depth(60)(x) - U(x)) < 1e-6 for x in (0.3, 1.0)))

    print("\n  Findings (post hoc)")
    better = [d for d in depths if res[d][0] < res["inf"][0] and res[d][1] < res["inf"][1]]
    check("E4  a band of finite depths beats the one-directional rule on both element sets",
          len(better) >= 3, f"depths {better}")
    beat_slater = [d for d in depths if res[d][0] < slater[0] and res[d][1] < slater[1]]
    check("E5  some finite depth beats Slater's rules on both sets", len(beat_slater) >= 1,
          f"depths {beat_slater}")
    d_first = min(depths, key=lambda d: res[d][0])
    d_second = min(depths, key=lambda d: res[d][1])
    print(f"       depth chosen on Z = 1-20 alone: d = {d_first}; its error on Z = 21-36 is "
          f"{res[d_first][1]:.1f}% (one-directional {res['inf'][1]:.1f}%, Slater {slater[1]:.1f}%)")
    print(f"       depth chosen on Z = 21-36 alone: d = {d_second}; its error on Z = 1-20 is "
          f"{res[d_second][0]:.1f}% (one-directional {res['inf'][0]:.1f}%, Slater {slater[0]:.1f}%)")
    check("E6  the depth chosen on one set still beats the one-directional rule on the other",
          res[d_first][1] < res["inf"][1] and res[d_second][0] < res["inf"][0])
    check("E7  the parameter-free hybrid beats both pre-registered rules and Slater on Z = 1-20",
          hyb[0] < min(res["inf"][0], res[1][0], slater[0]), f"{hyb[0]:.1f}%")
    check("E8  ... but not on Z = 21-36, where the one-directional rule stays ahead (a negative result)",
          hyb[1] > res["inf"][1], f"hybrid {hyb[1]:.1f}% vs {res['inf'][1]:.1f}%")

    # helium: the same-shell screening constant has an exact variational target, 5/16
    phi = (1 + math.sqrt(5)) / 2
    s_bound = B(1.0)
    fam = [mu_depth(d)(1.0) for d in range(1, 13)]
    check("E9  two 1s electrons: the tower gives s >= 1/phi^2 = 0.382 at every depth; the variational "
          "value is 5/16 = 0.3125, so no depth reaches it",
          abs(s_bound - 1 / phi ** 2) < 1e-12 and min(fam) > 5 / 16,
          f"Z_eff(He): bound law {2 - s_bound:.3f}, variational {27 / 16:.4f}, Clementi {zc[1]:.3f}")

    print("\n  Element by element: hybrid rule and depth 6")
    print(f"  {'':3} {'Z':>3} {'Clementi':>9} {'hybrid':>8} {'err%':>6} {'depth 6':>8} {'err%':>6}")
    for i, x in enumerate(rows):
        zh, z6 = hyb[4][i], res[6][4][i]
        print(f"  {sym[i]:3} {x['Z']:3d} {zc[i]:9.3f} {zh:8.3f} {100 * (zh - zc[i]) / zc[i]:+6.1f}"
              f" {z6:8.3f} {100 * (z6 - zc[i]) / zc[i]:+6.1f}")

    fill_descriptors()

    n_ok, n = sum(CHECKS), len(CHECKS)
    print("\n" + "=" * 86)
    print(f"  {n_ok}/{n} checks passed   (E4-E12 are post hoc comparisons, not evidence for a depth or a law)")
    print("=" * 86)
    return 0 if n_ok == n else 1


if __name__ == "__main__":
    sys.exit(main())
