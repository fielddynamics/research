#!/usr/bin/env python3
"""
Section E, part 3: screening rules with no fitted number
========================================================

Section I of explore_race_bond_ring.py writes the direct Coulomb energy of two
shells as a race of two clocks. This script compares three rules that follow
from it, and the second tower of Section J, with the tabulated effective
charges of Clementi and Raimondi (1963) and Clementi, Raimondi and Reinhardt
(1967), using the harness of research/atomic-properties/ unchanged.

Observational [O], post hoc. None of the rules below has a fitted number, but
all were written after the tabulated values had been seen. The functional of
rule 3 is the screened hydrogenic model of Layzer (1959); no novelty is claimed
for it.

  1  one tick each     s_ij = nu_ij = zeta_j/(zeta_i + zeta_j), the share of the
                       screening electron in exponents zeta = Z_eff/n. The first
                       pre-registration used the same law in radii r = n^2/Z_eff;
                       the two ratios agree only for equal shell numbers.
  2  nodeless race     s_ij = I_nu(2 n_j + 1, 2 n_i): the exact stationarity
                       condition for Slater orbitals with hydrogen-like energy
                       (check I5). Slater groups, as in the harness.
  3  hydrogenic        minimise E = sum N (zeta^2/2 - Z zeta/n) + sum pairs F0,
                       with every F0 a signed mixture of races (check I12).
                       Direct terms only: no exchange, no orthogonalisation.
  4  second tower      s_ij = mu_m(r_i/r_j) with mu_m the m-th iterate of
                       t -> 1/(1 + x t) (Section J), m = 3 and 5.

    python3 -B compare_races.py
"""
import math
import os
import re
import sys
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "atomic-properties"))

import numpy as np                                               # noqa: E402
import sympy as sp                                               # noqa: E402
import screening_bound as sb                                    # noqa: E402
from baseline_comparison import A0_PM, mape, spearman           # noqa: E402
from scipy.optimize import minimize                             # noqa: E402
from scipy.special import betainc                               # noqa: E402

CHECKS = []


def check(label, ok, detail=""):
    CHECKS.append(bool(ok))
    print(f"  [{'PASS' if ok else 'FAIL'}] {label}" + (f"   {detail}" if detail else ""))


# ---------------------------------------------------------------- rules 1, 2, 4 in the harness

def solve_groups(config, Z, screen, iters=6000, tol=1e-11):
    """Self-consistent Z_eff per Slater group; screen(n_i, zeta_i, n_j, zeta_j) is s_ij."""
    gr = sb.groups(config)
    zeff = [float(Z)] * len(gr)
    for _ in range(iters):
        zeta = [z / n for (n, _, _), z in zip(gr, zeff)]
        new = []
        for i in range(len(gr)):
            s = 0.0
            for j in range(len(gr)):
                count = gr[j][2] - (1 if i == j else 0)
                if count:
                    s += count * screen(gr[i][0], zeta[i], gr[j][0], zeta[j])
            new.append(max(Z - s, 0.05))
        done = max(abs(u - v) for u, v in zip(new, zeff)) < tol
        zeff = [0.5 * u + 0.5 * v for u, v in zip(new, zeff)]
        if done:
            break
    o = sb.outer_index(gr)
    return zeff[o], gr[o][0] ** 2 * A0_PM / zeff[o]


def one_tick(ni, zi, nj, zj):
    return zj / (zi + zj)


def nodeless_race(ni, zi, nj, zj):
    return betainc(2 * nj + 1, 2 * ni, zj / (zi + zj))


def tower(m):
    def law(ni, zi, nj, zj):
        x = (ni / zi) / (nj / zj)                    # r_i/r_j with r = n^2/Z_eff = n/zeta, as in the harness
        t = 1.0
        for _ in range(m):
            t = 1.0 / (1.0 + x * t)
        return 1.0 - t
    return law


# ---------------------------------------------------------------- rule 3: the hydrogenic functional

def hydrogenic_mixture(n, l):
    r = sp.symbols("r", positive=True)
    R = r ** l * sp.assoc_laguerre(n - l - 1, 2 * l + 1, r)
    dens = sp.expand(R ** 2 * r ** 2)
    norm = sp.integrate(dens * sp.exp(-r), (r, 0, sp.oo))
    P = sp.Poly(dens / norm, r)
    return {int(mn[0]) + 1: float(c * sp.factorial(mn[0])) for mn, c in zip(P.monoms(), P.coeffs())}


MIX = {(n, l): hydrogenic_mixture(n, l) for n in range(1, 5) for l in range(n)}


def tail(N, p, j0):
    return sum(comb(N, j) * p ** j * (1 - p) ** (N - j) for j in range(j0, N + 1))


def inv_max(p, a, q, b):
    pb = b / (a + b)
    return 2 * a / (p - 1) * tail(p + q - 2, pb, q) + 2 * b / (q - 1) * tail(p + q - 2, 1 - pb, p)


def F0(k1, a, k2, b):
    return sum(c1 * c2 * inv_max(p, a, q, b) for p, c1 in MIX[k1].items() for q, c2 in MIX[k2].items())


L_OF = {"s": 0, "p": 1, "d": 2, "f": 3}


def subshells(config):
    return [(int(n), L_OF[l], int(k)) for n, l, k in re.findall(r"(\d)([spdf])(\d+)", config)]


def energy(zeta, sh, Z):
    E = 0.0
    for i, (n, l, N) in enumerate(sh):
        a = zeta[i]
        E += N * (a * a / 2 - Z * a / n) + N * (N - 1) / 2 * F0((n, l), a, (n, l), a)
        for j in range(i):
            n2, l2, N2 = sh[j]
            E += N * N2 * F0((n, l), a, (n2, l2), zeta[j])
    return E


def solve_hydrogenic(config, Z):
    sh = subshells(config)
    f = lambda v: energy([abs(t) + 1e-9 for t in v], sh, Z)
    best = None
    for scale in (1.0, 0.8, 1.25):
        x0 = [scale * max(Z - 1.5 * i, 1.0) / n for i, (n, l, N) in enumerate(sh)]
        res = minimize(f, x0, method="BFGS")
        if best is None or res.fun < best.fun - 1e-9:
            best = res
    zeff = [n * abs(t) for (n, l, N), t in zip(sh, best.x)]
    sp_shells = [i for i, (n, l, N) in enumerate(sh) if l <= 1]
    nmax = max(sh[i][0] for i in sp_shells)
    o = [i for i in sp_shells if sh[i][0] == nmax][-1]
    return zeff[o], sh[o][0] ** 2 * A0_PM / zeff[o], best.fun


# ---------------------------------------------------------------- main

def main():
    rows = sb.load_all()
    zc = [r["zeff"] for r in rows]
    sym = [r["symbol"] for r in rows]
    rcov = [r["r_cov"] for r in rows]
    first, second = list(range(20)), list(range(20, len(rows)))
    nn = [i for i in range(len(rows)) if sym[i] not in sb.NOBLE]
    pick = lambda v, idx: [v[i] for i in idx]

    def score(pairs):
        z, r = zip(*pairs)
        return (mape(pick(z, first), pick(zc, first)), mape(pick(z, second), pick(zc, second)),
                spearman(list(z), zc), sb.radius_lrms(r, rcov, nn), list(z))

    res = {}
    res["Slater's rules (1930)"] = score([sb.slater(x["config"], x["Z"]) for x in rows])
    res["one-directional rule (pre-registration 1)"] = score([sb.solve(x["config"], x["Z"], sb.mu_unbound) for x in rows])
    res["1  one tick each: s = nu"] = score([solve_groups(x["config"], x["Z"], one_tick) for x in rows])
    res["2  nodeless race: s = I_nu(2n_j+1, 2n_i)"] = score([solve_groups(x["config"], x["Z"], nodeless_race) for x in rows])
    hyd = [solve_hydrogenic(x["config"], x["Z"]) for x in rows]
    res["3  hydrogenic functional, direct terms"] = score([(z, r) for z, r, _ in hyd])
    res["4  second tower, m = 1 (consistency)"] = score([solve_groups(x["config"], x["Z"], tower(1)) for x in rows])
    res["4  second tower, m = 3"] = score([solve_groups(x["config"], x["Z"], tower(3)) for x in rows])
    res["4  second tower, m = 5"] = score([solve_groups(x["config"], x["Z"], tower(5)) for x in rows])

    print("=" * 86)
    print("  SCREENING RULES WITH NO FITTED NUMBER   (post hoc; outer s/p effective charge)")
    print("=" * 86)
    print(f"  {'rule':44s} {'Z=1-20':>8} {'Z=21-36':>8} {'rank':>7} {'radius':>8}")
    print(f"  {'':44s} {'err %':>8} {'err %':>8} {'corr':>7} {'log-RMS':>8}")
    for name, t in res.items():
        print(f"  {name:44s} {t[0]:8.1f} {t[1]:8.1f} {t[2]:7.3f} {t[3]:8.3f}")

    z2, z3 = res["2  nodeless race: s = I_nu(2n_j+1, 2n_i)"][4], res["3  hydrogenic functional, direct terms"][4]
    print("\n  element   tabulated   nodeless race   hydrogenic     E (hartree)")
    for i in range(18):
        print(f"  {sym[i]:8s} {zc[i]:10.3f} {z2[i]:15.3f} {z3[i]:12.3f} {hyd[i][2]:15.3f}")

    print()
    base = res["one-directional rule (pre-registration 1)"]
    check("E13 helium is exact under both race rules: Z_eff = 27/16 against the tabulated 1.688",
          abs(z2[1] - 27 / 16) < 1e-6 and abs(z3[1] - 27 / 16) < 1e-4 and abs(hyd[1][2] + (27 / 16) ** 2) < 1e-6,
          f"{z2[1]:.4f}, {z3[1]:.4f}; E = {hyd[1][2]:.4f} hartree")
    same = [1, 4, 5, 6, 7, 8, 9]                      # He, B..Ne: the outer orbital is 1s or 2p, which has no node
    err_same = mape(pick(z3, same), pick(zc, same))
    worst = max(abs(z3[i] - zc[i]) / zc[i] for i in same) * 100
    check("E14 where the outer orbital has no node (He, B to Ne) the hydrogenic functional is within 1.5% of the table",
          worst < 1.5, f"mean {err_same:.2f}%, worst {worst:.2f}%, seven elements, no fitted number")
    t3 = res["3  hydrogenic functional, direct terms"]
    check("E15 overall it does not beat the one-directional rule on Z = 21-36 (negative: nodes, exchange, 3d)",
          t3[1] > base[1], f"{t3[0]:.1f}% and {t3[1]:.1f}% against {base[0]:.1f}% and {base[1]:.1f}%")
    t2 = res["2  nodeless race: s = I_nu(2n_j+1, 2n_i)"]
    check("E16 the nodeless race over-screens the valence shell: worse than Slater on both sets (negative)",
          t2[0] > res["Slater's rules (1930)"][0] and t2[1] > res["Slater's rules (1930)"][1]
          and abs(z2[2] - 1.0) < 0.03, f"{t2[0]:.1f}% and {t2[1]:.1f}%; lithium {z2[2]:.3f} against 1.279")
    t1 = res["1  one tick each: s = nu"]
    check("E17 one tick each, taken in exponents, is worse than the same law taken in radii (negative: the ratio matters)",
          t1[0] > base[0] and t1[1] > base[1], f"{t1[0]:.1f}% and {t1[1]:.1f}% against {base[0]:.1f}% and {base[1]:.1f}%")
    t41 = res["4  second tower, m = 1 (consistency)"]
    check("E19 the second tower at m = 1 reproduces the first pre-registration exactly (harness consistency)",
          abs(t41[0] - base[0]) < 1e-6 and abs(t41[1] - base[1]) < 1e-6)
    t43, t45 = res["4  second tower, m = 3"], res["4  second tower, m = 5"]
    check("E18 the second tower moves from the one-directional rule towards the bound rule and gets worse (negative)",
          t43[0] > base[0] and t45[0] > t43[0] and t43[1] > base[1],
          f"m = 3: {t43[0]:.1f}%, {t43[1]:.1f}%; m = 5: {t45[0]:.1f}%, {t45[1]:.1f}%")

    print("\n" + "=" * 86)
    print(f"  {sum(CHECKS)}/{len(CHECKS)} checks passed   (comparisons with tabulated values, post hoc)")
    print("=" * 86)
    return 0 if all(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
