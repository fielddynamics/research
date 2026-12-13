#!/usr/bin/env python3
"""
Closure chemistry, round 2: races, the second tower, bonds and rings
====================================================================

Exploratory checks [E] continuing explore_closure_chemistry.py (sections A-H).
Exact statements use SymPy or rational arithmetic. The identities are exact;
the readings are the framework's and are labelled in the README.

    python3 -B explore_race_bond_ring.py

Sections
  I  The Coulomb pair energy as a race of two clocks: Catalan polynomials in
     the share variance, the screening constant as a race probability, and
     helium's 5/16.
  J  The second tower: the bound law as the continued fraction of the
     one-directional law.
  K  Proof 26's invariant grades are 1, V, V (x) V (plan task N4).
  L  The bond: Harrison's bond-orbital model in share variables, the metallic
     energy as the read clock, and the sp3 cell at the zone centre.
  M  Proof 32's direction test applied to the third cumulant (plan task N5).
  N  The projected cube pairs and the signed read of the 13 December 2026
     geometric study: an independent check, and three readings in chemistry.
(The comparisons with tabulated data are compare_with_data.py and compare_races.py.)
"""
import itertools
import math
import sys
from collections import Counter
from fractions import Fraction as Fr

import numpy as np
import sympy as sp

CHECKS = []


def check(label, ok, detail=""):
    CHECKS.append(bool(ok))
    tag = "PASS" if ok else "FAIL"
    print(f"  [{tag}] {label}" + (f"   {detail}" if detail else ""))


def section(title):
    print("\n" + "=" * 78 + f"\n  {title}\n" + "=" * 78)


def catalan(k):
    return math.comb(2 * k, k) // (k + 1)


def catalan_series(kappa, terms):
    """sum_{k < terms} C_k kappa^(k+1) in floating point, by the ratio C_(k+1)/C_k = 2(2k+1)/(k+2)."""
    term, total = kappa, 0.0
    for k in range(terms):
        total += term
        term *= kappa * 2 * (2 * k + 1) / (k + 2)
    return total


# =============================================================================
# I. The pair energy as a race of two clocks
# =============================================================================

a, b, mu, nu, r1, r2 = sp.symbols("a b mu nu r1 r2", positive=True)


def sto_density(n, z, r):
    """Radial density of the Slater orbital r^(n-1) exp(-z r): a gamma density of shape 2n+1."""
    return (2 * z) ** (2 * n + 1) / sp.factorial(2 * n) * r ** (2 * n) * sp.exp(-2 * z * r)


def J_integral(n1, n2):
    """Direct Coulomb integral F0 = <1/r_>> of two Slater shells with exponents a, b."""
    inner = (sp.integrate(sto_density(n2, b, r2), (r2, 0, r1)) / r1
             + sp.integrate(sto_density(n2, b, r2) / r2, (r2, r1, sp.oo)))
    return sp.simplify(sp.integrate(sp.expand(sto_density(n1, a, r1) * inner), (r1, 0, sp.oo)))


def tail(N, p, j0):
    """P(Binomial(N, p) >= j0)."""
    return sum(sp.binomial(N, j) * p ** j * (1 - p) ** (N - j) for j in range(j0, N + 1))


def J_race(n1, a_, n2, b_):
    """The same integral as a race: each clock ticks at its own exponent."""
    pb = b_ / (a_ + b_)
    N = 2 * n1 + 2 * n2
    return a_ / n1 * tail(N, pb, 2 * n2 + 1) + b_ / n2 * tail(N, 1 - pb, 2 * n1 + 1)


def hydrogenic_mixture(n, l):
    """Radial density of a hydrogenic orbital as a signed mixture of gamma shapes {shape: weight}."""
    r = sp.symbols("r", positive=True)
    R = r ** l * sp.assoc_laguerre(n - l - 1, 2 * l + 1, r)
    dens = sp.expand(R ** 2 * r ** 2)
    norm = sp.integrate(dens * sp.exp(-r), (r, 0, sp.oo))
    P = sp.Poly(dens / norm, r)
    return {int(m[0]) + 1: sp.Rational(c) * sp.factorial(m[0]) for m, c in zip(P.monoms(), P.coeffs())}


def inv_max(p, a_, q, b_):
    """E[1 / max(Gamma(p, 2a), Gamma(q, 2b))] by two races."""
    pb = sp.Rational(b_) / (a_ + b_)
    return (2 * a_ / sp.Integer(p - 1) * tail(p + q - 2, pb, q)
            + 2 * b_ / sp.Integer(q - 1) * tail(p + q - 2, 1 - pb, p))


def J_hydrogenic(k1, z1, k2, z2):
    """F0 of two hydrogenic orbitals (n, l) with effective charges z1, z2 (exponent z/n)."""
    m1, m2 = hydrogenic_mixture(*k1), hydrogenic_mixture(*k2)
    a_, b_ = sp.Rational(z1, k1[0]), sp.Rational(z2, k2[0])
    return sp.nsimplify(sum(c1 * c2 * inv_max(p, a_, q, b_) for p, c1 in m1.items() for q, c2 in m2.items()))


def section_I():
    section("I. THE PAIR ENERGY AS A RACE OF TWO CLOCKS")
    kap = mu * (1 - mu)
    to_mu = {a: mu * b / (1 - mu)}          # mu = a/(a+b)
    to_nu = {a: (1 - nu) * b / nu}          # nu = b/(a+b), the share of the screening electron

    J = {(n1, n2): J_integral(n1, n2) for n1, n2 in [(1, 1), (2, 2), (3, 3), (1, 2), (1, 3), (2, 3)]}

    P11 = sp.simplify((J[(1, 1)] / (a + b)).subs(to_mu))
    check("I1  1s-1s: J = (a+b)(kappa + kappa^2), kappa = mu(1-mu), mu = a/(a+b)",
          sp.expand(P11 - (kap + kap ** 2)) == 0, f"J = {sp.factor(J[(1, 1)])}")

    ok = True
    for n in (1, 2, 3):
        P = sp.simplify((n * J[(n, n)] / (a + b)).subs(to_mu))
        ok &= sp.expand(P - sum(catalan(k) * kap ** (k + 1) for k in range(2 * n))) == 0
    check("I2  like Slater shells n = 1, 2, 3: n J/(a+b) = sum_{k<2n} C_k kappa^(k+1), C_k the Catalan numbers",
          ok, "coefficients 1, 1, 2, 5, 14, 42")

    ok = True
    for m in range(1, 13):
        lhs = mu * tail(2 * m, 1 - mu, m + 1) + (1 - mu) * tail(2 * m, mu, m + 1)
        ok &= sp.expand(lhs - sum(catalan(k) * kap ** (k + 1) for k in range(m))) == 0
    check("I3  race identity: mu P(Bin(2m,1-mu) > m) + (1-mu) P(Bin(2m,mu) > m) = sum_{k<m} C_k kappa^(k+1), m = 1..12",
          ok, "a like shell n is the case m = 2n")

    ok = True
    for mval in (0.07, 0.31, 0.5, 0.82):
        k = mval * (1 - mval)
        closed = (1 - math.sqrt(1 - 4 * k)) / 2
        ok &= abs(closed - min(mval, 1 - mval)) < 1e-12
        if abs(mval - 0.5) > 1e-9:
            ok &= abs(catalan_series(k, 4000) - closed) < 1e-9
    check("I4  the full series is the minority share: sum C_k kappa^(k+1) = (1 - sqrt(1-4 kappa))/2 = min(mu, 1-mu)",
          ok, "large-n limit J -> min(a, b)/n")

    ok = True
    for n in (1, 2, 3):
        s = sp.simplify((n * sp.diff(J[(n, n)], a)).subs(to_nu))
        ok &= sp.expand(s - tail(4 * n, nu, 2 * n + 1)) == 0
    s1 = sp.factor(sp.simplify((sp.diff(J[(1, 1)], a)).subs(to_nu)))
    check("I5  screening constant s = n dJ/da = P(Bin(4n, nu) >= 2n+1) = I_nu(2n+1, 2n), nu = b/(a+b)",
          ok, f"n = 1: s = {s1}")

    s_he = tail(4, sp.Rational(1, 2), 3)
    Z, zeta = sp.symbols("Z zeta", positive=True)
    E = zeta ** 2 - 2 * Z * zeta + sp.Rational(5, 8) * zeta
    zstar = sp.solve(sp.diff(E, zeta), zeta)[0]
    check("I6  helium: s = 5/16 is 5 of the 16 outcomes of four ticks; Z_eff = Z - 5/16, E = -(Z - 5/16)^2",
          s_he == sp.Rational(5, 16) and sp.simplify(zstar - (Z - sp.Rational(5, 16))) == 0
          and sp.simplify(E.subs(zeta, zstar) + (Z - sp.Rational(5, 16)) ** 2) == 0,
          "a majority of at least 3 ticks in 4")

    ok = True
    same = []
    for n in range(1, 6):
        lhs = tail(4 * n, nu, 2 * n + 1) + tail(4 * n, 1 - nu, 2 * n + 1)
        ok &= sp.expand(lhs - (1 - sp.binomial(4 * n, 2 * n) * (nu * (1 - nu)) ** (2 * n))) == 0
        same.append(tail(4 * n, sp.Rational(1, 2), 2 * n + 1))
    check("I7  mutual deficit: s_ij + s_ji = 1 - C(4n,2n) kappa^(2n), the probability of a tied race",
          ok and same[:3] == [sp.Rational(5, 16), sp.Rational(93, 256), sp.Rational(793, 2048)],
          "same-shell s = " + ", ".join(str(v) for v in same[:4]))
    check("I8  [O] Slater's empirical same-group constants 0.30 (1s) and 0.35 lie within 0.02 of 5/16 and 93/256",
          abs(float(same[0]) - 0.30) < 0.02 and abs(float(same[1]) - 0.35) < 0.02,
          f"{float(same[0]):.4f}, {float(same[1]):.4f}; n = 3 gives {float(same[2]):.4f}")

    x = sp.symbols("x", positive=True)
    ok = True
    exps = []
    for m in (1, 2, 3):
        Pm = tail(2 * m - 1, mu, m)                       # P(Gamma(m, b) < Gamma(m, a)), share mu of b
        ok &= sp.expand(Pm + Pm.subs(mu, 1 - mu) - 1) == 0
        odds = sp.series(sp.simplify((Pm / (1 - Pm)).subs(mu, x / (1 + x))), x, 0, m + 1).removeO()
        exps.append(sp.Poly(odds, x).monoms()[-1][0])
    check("I9  one tick each: P(first) = own rate / total, the tug-of-war share; m ticks each is exchange-symmetric",
          ok and sp.simplify(tail(1, mu, 1) - mu) == 0 and exps == [1, 2, 3],
          f"deep-field odds exponents {exps}: only one tick gives odds = x")

    ok = True
    odd_parts = []
    for n1, n2 in [(1, 2), (1, 3), (2, 3)]:
        ok &= sp.simplify(J[(n1, n2)] - J_race(n1, a, n2, b)) == 0
        P = sp.simplify((J[(n1, n2)] / (a + b)).subs(to_mu))
        odd_parts.append(sp.expand(P - P.subs(mu, 1 - mu)) != 0)
    check("I10 unlike shells: J = (a/n1) P(Bin(N,nu) > 2 n2) + (b/n2) P(Bin(N,1-nu) > 2 n1), N = 2 n1 + 2 n2",
          ok and all(odd_parts), "unlike shells carry a part odd under mu <-> 1-mu; like shells do not")

    s_exact = sp.Rational(5, 16)
    lead = sp.series(tail(4, x / (1 + x), 3), x, 0, 4).removeO()
    check("I11 the exact law lies outside the depth tower of Section A: s(1/2) = 5/16 < 1/phi^2, deep field ~ 4 x^3",
          float(s_exact) < (3 - math.sqrt(5)) / 2 and sp.expand(lead - 4 * x ** 3) == 0)

    vals = {"1s,1s": J_hydrogenic((1, 0), 1, (1, 0), 1), "1s,2s": J_hydrogenic((1, 0), 1, (2, 0), 1),
            "2s,2s": J_hydrogenic((2, 0), 1, (2, 0), 1), "2p,2p": J_hydrogenic((2, 1), 1, (2, 1), 1),
            "1s,2p": J_hydrogenic((1, 0), 1, (2, 1), 1), "2s,2p": J_hydrogenic((2, 0), 1, (2, 1), 1)}
    known = {"1s,1s": sp.Rational(5, 8), "1s,2s": sp.Rational(17, 81), "2s,2s": sp.Rational(77, 512),
             "2p,2p": sp.Rational(93, 512), "1s,2p": sp.Rational(59, 243), "2s,2p": sp.Rational(83, 512)}
    check("I12 orbitals with nodes are signed mixtures of races: the textbook hydrogenic F0 values are reproduced",
          all(vals[k] == known[k] for k in known), ", ".join(f"{k}: {vals[k]}" for k in known))


# =============================================================================
# J. The second tower
# =============================================================================

def mu_bound(x):
    return ((2 * x + 1) - math.sqrt(4 * x + 1)) / (2 * x)


def section_J():
    section("J. THE SECOND TOWER: THE BOUND LAW AS A CONTINUED FRACTION")
    x, t = sp.symbols("x t", positive=True)
    mub = ((2 * x + 1) - sp.sqrt(4 * x + 1)) / (2 * x)
    tb = 1 - mub
    check("J1  bound law x(1-mu)^2 = mu  <=>  t = 1/(1 + x t) for the TetB share t = 1 - mu",
          sp.simplify(tb - 1 / (1 + x * tb)) == 0 and sp.simplify(x * tb ** 2 - mub) == 0)

    conv = [sp.Integer(1)]
    for _ in range(9):
        conv.append(sp.cancel(1 / (1 + x * conv[-1])))
    check("J2  the first iterate from t = 1 is the one-directional law: 1 - t_1 = x/(1+x)",
          sp.simplify(1 - conv[1] - x / (1 + x)) == 0)

    fib = [0, 1]
    while len(fib) < 14:
        fib.append(fib[-1] + fib[-2])
    at1 = [1 - c.subs(x, 1) for c in conv]
    check("J3  at x = 1 the iterates are Fibonacci ratios: mu_m(1) = F_m/F_(m+2) -> 1/phi^2",
          all(at1[m] == sp.Rational(fib[m], fib[m + 2]) for m in range(10)),
          ", ".join(str(v) for v in at1[1:7]))

    ser = sp.series(tb, x, 0, 9).removeO()
    check("J4  1 - mu_b(x) = sum (-1)^k C_k x^k: the Catalan generating function at -x, C = 1 + kappa C^2",
          sp.expand(ser - sum((-1) ** k * catalan(k) * x ** k for k in range(9))) == 0,
          "the same function gives the minority share in I4 at +kappa")

    ok = True
    for xv in (0.2, 1.0, 5.0):
        fp = 1 - mu_bound(xv)
        seq = [float(c.subs(x, xv)) for c in conv]
        ok &= all((seq[m] - fp) * (seq[m + 1] - fp) < 0 for m in range(8))
        ok &= all(abs(seq[m + 1] - fp) < abs(seq[m] - fp) for m in range(8))
    check("J5  the iterates alternate about the bound law and close on it", ok)

    lim = [sp.limit(1 - c, x, sp.oo) for c in conv]
    check("J6  strong field: odd iterates reach mu -> 1; the even iterate 2j saturates at mu -> j/(j+1)",
          all(lim[m] == 1 for m in (1, 3, 5, 7)) and [lim[2], lim[4], lim[6]] == [sp.Rational(1, 2), sp.Rational(2, 3), sp.Rational(3, 4)])

    ok = True
    for xv in (0.3, 1.0, 4.0):
        E = 1j / math.sqrt(xv)                           # hopping 1, so tau^2/E^2 = -x
        for m in range(1, 8):
            H = np.diag(np.ones(m - 1), 1) + np.diag(np.ones(m - 1), -1)
            G = np.linalg.inv(E * np.eye(m) - H)[0, 0]
            ok &= abs(E * G - complex(conv[m - 1].subs(x, xv))) < 1e-10
    check("J7  t_(m-1) = E G_11 for a chain of m sites with (hopping/E)^2 = -x: the end-site resolvent", ok,
          "the bound law is the half-infinite chain")

    q = sp.symbols("q", positive=True)
    check("J8  the two towers are dual: depth 1 of Section A is the limit here, and depth 1 here is the limit there",
          sp.simplify((q + q ** 2) * (1 / (1 + q)) ** 2 - q / (1 + q)) == 0          # A, depth 1: x = q+q^2, mu = q/(1+q)
          and sp.simplify((1 - conv[1]).subs(x, q / (1 - q)) - q) == 0                # A's fixed point: x = q/(1-q), mu = q
          and all(abs(float(conv[9].subs(x, xv)) - (1 - mu_bound(xv))) < tol
                  for xv, tol in ((0.1, 1e-9), (1.0, 1e-4), (3.0, 3e-3))),
          "nine steps reach the bound law to 2e-11, 6e-5 and 2e-3 at x = 0.1, 1, 3")


# =============================================================================
# K. The invariant grades
# =============================================================================

def register(K, turn):
    """Addresses (d1,d2,d3) in radix K; `turn` permutes the labels, fixing 0."""
    addr = list(itertools.product(range(K), repeat=3))
    idx = {t: i for i, t in enumerate(addr)}
    C = np.zeros((K ** 3, K ** 3))
    for t in addr:
        C[idx[tuple(turn[d] for d in t)], idx[t]] = 1
    P = []
    for j in range(4):
        M = np.zeros((K ** 3, K ** 3))
        for s in addr:
            for t in addr:
                if s[:j] == t[:j]:
                    M[idx[s], idx[t]] = 1.0 / K ** (3 - j)
        P.append(M)
    return addr, idx, C, P


def so4_product(reps1, reps2):
    """Clebsch-Gordan for SO(4) labels (2 j1, 2 j2) with multiplicities."""
    out = Counter()
    for (p1, q1), m1 in reps1.items():
        for (p2, q2), m2 in reps2.items():
            for p in range(abs(p1 - p2), p1 + p2 + 1, 2):
                for q in range(abs(q1 - q2), q1 + q2 + 1, 2):
                    out[(p, q)] += m1 * m2
    return out


def section_K():
    section("K. PROOF 26'S INVARIANT GRADES ARE 1, V, V (x) V   (task N4)")
    addr, idx, C, P = register(4, {0: 0, 1: 2, 2: 3, 3: 1})
    order = 1
    M = C.copy()
    while not np.allclose(M, np.eye(64)):
        M = M @ C
        order += 1
    Q = sum(np.linalg.matrix_power(C, k) for k in range(order)) / order
    det = [P[j] - P[j - 1] for j in (1, 2, 3)]
    dims = [int(round(np.trace(D))) for D in det]
    inv = [int(round(np.trace(Q @ D))) for D in det]
    check("K1  detail spaces have ranks 3, 12, 48 and invariant ranks 1, 4, 16 under the three-turn",
          dims == [3, 12, 48] and inv == [1, 4, 16] and order == 3)

    F0 = np.eye(4) - np.ones((4, 4)) / 4                 # mean-zero functions of one label
    turn4 = np.zeros((4, 4))
    for d, e in {0: 0, 1: 2, 2: 3, 3: 1}.items():
        turn4[e, d] = 1
    chars = [np.trace(np.linalg.matrix_power(turn4, k) @ F0) for k in range(3)]
    check("K2  the last digit's mean-zero functions carry the regular representation of the three-turn",
          np.allclose(chars, [3, 0, 0]), "character (3, 0, 0)")

    ok = True
    e = np.array([-0.25, 0.75, -0.25, -0.25])            # delta_1 minus its mean: a cyclic vector
    for j in (1, 2, 3):
        cols = []
        for w in itertools.product(range(4), repeat=j - 1):       # a basis of functions of digits 1..j-1
            f = np.zeros(64)
            for t in addr:
                if t[:j - 1] == w:
                    f[idx[t]] = e[t[j - 1]] / 4 ** (3 - j)
            cols.append(Q @ f * 3)
        Phi = np.array(cols).T
        ok &= np.linalg.matrix_rank(Phi) == 4 ** (j - 1)
        ok &= np.allclose(C @ Phi, Phi) and np.allclose(det[j - 1] @ Phi, Phi)
    check("K3  w -> sum_g g(w (x) e) is a linear bijection from functions of the first j-1 digits onto invariant grade j",
          ok, "so the grades are 1, V, V (x) V as vector spaces: 1 + K + K^2")

    V = Counter({(1, 1): 1})
    VV = so4_product(V, V)
    VVV = so4_product(VV, V)
    check("K4  V (x) V = (1,1)+(1,0)+(0,1)+(0,0), dimensions 9+3+3+1: it has no 16-dimensional irreducible part",
          dict(VV) == {(2, 2): 1, (2, 0): 1, (0, 2): 1, (0, 0): 1} and (3, 3) not in VV and VVV[(3, 3)] == 1,
          "the n = 4 Coulomb shell (3/2,3/2) first occurs in V (x) V (x) V: the match 16 = 4^2 is a count")

    ok = True
    found = {}
    for K, turn in ((3, {0: 0, 1: 2, 2: 1}), (5, {0: 0, 1: 2, 2: 4, 4: 3, 3: 1})):
        _, _, Ck, Pk = register(K, turn)
        Mk, o = Ck.copy(), 1
        while not np.allclose(Mk, np.eye(K ** 3)):
            Mk, o = Mk @ Ck, o + 1
        Qk = sum(np.linalg.matrix_power(Ck, k) for k in range(o)) / o
        found[K] = [int(round(np.trace(Qk @ (Pk[j] - Pk[j - 1])))) for j in (1, 2, 3)]
        ok &= found[K] == [1, K, K * K] and o == K - 1
    check("K5  the same holds in radix 3 and 5 with the multiplicative group of the field: grades 1, K, K^2",
          ok, f"{found}; total (K^3 - 1)/(K - 1)")


# =============================================================================
# L. The bond
# =============================================================================

def section_L():
    section("L. THE BOND IN SHARE VARIABLES   (after research/diamond-tetrad-lattice, result 9)")
    V1, V2, V3, es, ep = sp.symbols("V1 V2 V3 epsilon_s epsilon_p", positive=True)
    H = sp.Matrix([[-V3, -V2], [-V2, V3]])
    gap = sp.sqrt(V2 ** 2 + V3 ** 2)
    vec = sp.Matrix([V2, gap - V3])                      # lower eigenvector, energy -gap
    share = sp.simplify(vec[0] ** 2 / (vec[0] ** 2 + vec[1] ** 2))
    pol, cov = V3 / gap, V2 / gap
    check("L1  Harrison's bond: share mu = (1 + polarity)/2 and covalency^2 = 4 mu (1-mu) = 4 kappa_2",
          sp.simplify(H * vec + gap * vec) == sp.zeros(2, 1)
          and sp.simplify(share - (1 + pol) / 2) == 0 and sp.simplify(4 * share * (1 - share) - cov ** 2) == 0)

    ok = True
    for c in (0.3, 0.6, 0.9):
        m = (1 - math.sqrt(1 - c * c)) / 2
        ok &= abs(catalan_series(c * c / 4, 600) - m) < 1e-9
    check("L2  minority share = (1 - |polarity|)/2 = sum C_k (covalency^2/4)^(k+1): the series of I4 and J4", ok)

    si, sj, ct = sp.symbols("s_i s_j c", real=True)
    ortho = sp.solve(sp.sqrt(si * sj) + sp.sqrt((1 - si) * (1 - sj)) * ct, ct)[0]
    elem = sp.sqrt(si * sj) * es + sp.sqrt((1 - si) * (1 - sj)) * ortho * ep
    Hd = sp.Matrix([[1, 1, 1, 1], [1, 1, -1, -1], [1, -1, 1, -1], [1, -1, -1, 1]]) / 2
    Hat = Hd.T * sp.diag(es, ep, ep, ep) * Hd
    check("L3  two orthogonal hybrids on one atom couple by sqrt(s_i s_j)(eps_s - eps_p); sp3 gives (eps_s - eps_p)/4",
          sp.simplify(elem - sp.sqrt(si * sj) * (es - ep)) == 0
          and all(sp.simplify(Hat[i, j] - (es - ep) / 4) == 0 for i in range(4) for j in range(4) if i != j)
          and all(sp.simplify(Hat[i, i] - (es + 3 * ep) / 4) == 0 for i in range(4)),
          "Harrison's metallic energy V1; it is the link of check D10, so the read time is pi/(4 V1)")

    eh = (es + 3 * ep) / 4
    v1 = (ep - es) / 4
    onA = sp.eye(4) * (eh - V3) - v1 * (sp.ones(4, 4) - sp.eye(4))
    onB = sp.eye(4) * (eh + V3) - v1 * (sp.ones(4, 4) - sp.eye(4))
    cell = sp.Matrix(sp.BlockMatrix([[onA, -V2 * sp.eye(4)], [-V2 * sp.eye(4), onB]]))
    U = sp.Matrix(sp.BlockMatrix([[Hd, sp.zeros(4)], [sp.zeros(4), Hd]]))
    T = sp.simplify(U * cell * U.T)
    blocks_ok = True
    for i in range(4):
        level = es if i == 0 else ep
        blocks_ok &= sp.simplify(T[i, i] - (level - V3)) == 0 and sp.simplify(T[i + 4, i + 4] - (level + V3)) == 0
        blocks_ok &= sp.simplify(T[i, i + 4] + V2) == 0
    off = [T[i, j] for i in range(8) for j in range(8) if i != j and abs(i - j) != 4]
    check("L4  at the zone centre H4/2 on each atom splits the 64-entry sp3 cell into four bonds with one share",
          blocks_ok and all(sp.simplify(v) == 0 for v in off),
          "levels eps_s -+ gap and eps_p -+ gap (x3), every block with polarity V3/gap (the folder's T13)")


# =============================================================================
# M. Proof 32's direction test
# =============================================================================

def section_M():
    section("M. PROOF 32'S DIRECTION TEST FOR THE THIRD CUMULANT   (task N5)")
    r = [Fr(40, 171), Fr(24, 187), Fr(8, 195)]
    s = [Fr(-5, 18), Fr(1, 78), Fr(2, 153)]
    t = [2 * v for v in s]
    cross = lambda u, v: [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]
    dot = lambda u, v: sum(p * q for p, q in zip(u, v))
    w = cross(r, t)
    n1 = sum(abs(v) for v in w)
    wn = [float(v / n1) for v in w]
    d = [8.00912100, 4.61371103, 3.05470986]
    floor = abs(dot([float(v) for v in w], d)) / (2 * float(n1))
    check("M1  Proof 32's test direction and its signed floor are reproduced",
          all(abs(abs(p) - q) < 5e-7 for p, q in zip(wn, (0.021228, 0.266404, 0.712368))) and abs(floor - 0.558491) < 5e-7,
          f"w/|w|_1 = ({wn[0]:.6f}, {wn[1]:.6f}, {wn[2]:.6f}); floor {floor:.6f} MeV")

    L = 6
    k2 = [Fr(k * (L - k), L * L) for k in range(L + 1)]
    k3 = [k2[k] * (1 - Fr(2 * k, L)) for k in range(L + 1)]
    v = [2 * (k2[i] - k2[i - 1]) * (k3[i] - k3[i - 1]) for i in range(1, L + 1)]
    check("M2  the term kappa_3(i) kappa_2(j) + kappa_2(i) kappa_3(j) has a diagonal mixed difference odd under reflection",
          all(v[i] == -v[L - 1 - i] for i in range(L)) and any(v), "v = " + ", ".join(str(x) for x in v[:3]))

    p = [2 * v[i] for i in range(3)]
    wp = dot(w, p)
    Mx = sp.Matrix([[sp.Rational(x.numerator, x.denominator) for x in col] for col in (r, t, p)]).T
    coef = Mx.solve(sp.Matrix([sp.nsimplify(x, rational=True) for x in d]))
    check("M3  w.v is nonzero, so r, t and v span the three pair differences: the six targets can be fitted exactly",
          wp != 0 and Mx.det() != 0,
          f"w.v/|w|_1 = {float(wp / n1):+.5f}; coefficients a, b, c = {float(coef[0]):.2f}, {float(coef[1]):.2f}, {float(coef[2]):.2f} MeV")
    sig = [Fr(2 * k, L) - 1 for k in range(L + 1)]
    U = [Fr(k * (L - k), L) for k in range(L + 1)]
    vb = [2 * (sig[i] - sig[i - 1]) * (U[i] - U[i - 1]) for i in range(1, L + 1)]
    pb = [2 * vb[i] for i in range(3)]
    check("M4  the signed load of check B12 also leaves the plane of r and t (interpolation, not evidence)",
          dot(w, pb) != 0, f"w.v/|w|_1 = {float(dot(w, pb) / n1):+.5f}; six targets, six free numbers")


# =============================================================================
# N. Projected cube pairs and the signed read
# =============================================================================

def section_N():
    section("N. PROJECTED CUBE PAIRS AND THE SIGNED READ   (geometric study of 13 December 2026)")
    Vx = list(itertools.product([0, 1], repeat=3))
    pairs = [(p, q) for p in Vx for q in Vx]
    disp = lambda p, q: tuple(q[i] - p[i] for i in range(3))

    def radius2(dv):
        u, v = dv[0] - dv[2], dv[1] - dv[2]
        return u * u - u * v + v * v

    pos = Counter()
    for p, q in pairs:
        dv = disp(p, q)
        pos[(dv[0] - dv[2], dv[1] - dv[2])] += 1
    table = Counter((radius2((u, v, 0)), c) for (u, v), c in pos.items())
    check("N1  projected along (1,1,1), the 64 ordered pairs fall on 19 positions with multiplicities 10, 6, 2, 1",
          len(pos) == 19 and dict(table) == {(0, 10): 1, (1, 6): 6, (3, 2): 6, (4, 1): 6},
          "radii 0, 1, sqrt 3, 2")

    by_d = Counter(disp(p, q) for p, q in pairs)
    heights = Counter(sum(disp(p, q)) for p, q in pairs)
    check("N2  a displacement with k zero components occurs 2^k times; heights along the axis are binomial C(6, k)",
          all(c == 2 ** sum(1 for x in dv if x == 0) for dv, c in by_d.items())
          and [heights[h] for h in range(-3, 4)] == [math.comb(6, k) for k in range(7)],
          "generating function (2 + z + 1/z)^3")

    rng = np.random.default_rng(7)
    ok = True
    for _ in range(20):
        k = rng.uniform(-6, 6, 3)
        patt = sum(c * np.exp(1j * np.dot(k, dv)) for dv, c in by_d.items())
        ok &= abs(patt - 64 * np.prod(np.cos(k / 2) ** 2)) < 1e-9
    check("N3  the pair map is the cube's Patterson function: its transform is |structure factor|^2 = 64 prod cos^2(k_i/2)", ok)

    H2 = np.array([[1, 1], [1, -1]])
    H64 = H2
    for _ in range(5):
        H64 = np.kron(H64, H2)
    ok = True
    for _ in range(100):
        n = (rng.random(64) < rng.random()).astype(int)
        A = int(n.sum())
        auto = np.array([sum(n[x] * n[x ^ dd] for x in range(64)) for dd in range(64)])
        c = H64 @ n
        ok &= np.array_equal(c * c, H64 @ auto)
        ok &= int((c[1:] ** 2).sum()) == 64 * auto[0] - auto.sum() == A * (64 - A)
    check("N4  on the register, contrast power = 64 x (self-pairs) - (all ordered pairs): check B6 as pair counting", ok,
          "Wiener-Khinchin for Walsh characters")

    classes = Counter(sum(1 for i in range(3) if p[i] != q[i]) for p, q in pairs)
    rad = {}
    for p, q in pairs:
        rad.setdefault(sum(1 for i in range(3) if p[i] != q[i]), set()).add(radius2(disp(p, q)))
    check("N5  by corners moved: 8 self, 24 cube edges, 24 same-chamber, 8 antipodal: the entry classes of the sp3 cell",
          [classes[k] for k in range(4)] == [8, 24, 24, 8] and rad == {0: {0}, 1: {1}, 2: {1, 3}, 3: {0, 4}},
          "on-site, non-bonded cross, metallic (V1), bond (V2)")

    sgn = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])
    T = np.zeros((4, 4, 4))
    for i, j, k in itertools.product(range(4), repeat=3):
        T[i, j, k] = round(np.linalg.det(sgn[[i, j, k]])) / 8
    Hn = np.hstack([np.ones((4, 1)), sgn]) / 2
    eps = np.zeros((4, 4, 4))
    for (i, j, k), sg in {(1, 2, 3): 1, (2, 3, 1): 1, (3, 1, 2): 1, (1, 3, 2): -1, (3, 2, 1): -1, (2, 1, 3): -1}.items():
        eps[i, j, k] = sg
    T2 = np.einsum("ia,jb,kc,abc->ijk", Hn, Hn, Hn, eps)
    nz = T[np.abs(T) > 1e-12]
    check("N6  T = H^(x3) eps = det(s_i, s_j, s_k)/8 has 24 nonzero entries, each +1/2 or -1/2",
          np.allclose(T, T2) and len(nz) == 24 and set(np.abs(nz)) == {0.5})

    Kab = np.zeros((8, 8))
    for ia, p in enumerate(Vx):
        for ib, q in enumerate(Vx):
            Kab[ia, ib] = T[2 * p[0] + q[0], 2 * p[1] + q[1], 2 * p[2] + q[2]]
    plain, signed = Counter(), Counter()
    for ia, p in enumerate(Vx):
        for ib, q in enumerate(Vx):
            plain[disp(p, q)] += Kab[ia, ib]
            dv = disp(p, q)
            signed[(dv[0] - dv[2], dv[1] - dv[2])] += (-1) ** sum(p) * Kab[ia, ib]
    live = {k: v for k, v in signed.items() if abs(v) > 1e-12}
    ang = lambda uv: math.atan2(math.sqrt(3) / 2 * uv[1], uv[0] - uv[1] / 2)
    ring = [live[k] for k in sorted(live, key=ang)]
    check("N7  summed by displacement the read vanishes; weighted by source parity it is +1, -1 around the six sqrt 3 sites",
          all(abs(v) < 1e-12 for v in plain.values()) and len(live) == 6
          and all(radius2((u, v, 0)) == 3 for u, v in live)
          and all(abs(ring[i] + ring[(i + 1) % 6]) < 1e-12 and abs(abs(ring[i]) - 1) < 1e-12 for i in range(6)))

    X = np.array([[(-1) ** p[i] for i in range(3)] for p in Vx])
    D = np.diag([(-1) ** sum(p) for p in Vx])
    Nc = np.array([[0, -1, 1], [1, 0, -1], [-1, 1, 0]])          # v -> (1,1,1) x v
    e1, e2 = np.array([1, -1, 0]) / math.sqrt(2), np.array([1, 1, -2]) / math.sqrt(6)
    outer = sorted((i for i, p in enumerate(Vx) if sum(p) in (1, 2)),
                   key=lambda i: math.atan2((np.array(Vx[i]) - 0.5) @ e2, (np.array(Vx[i]) - 0.5) @ e1))
    Kr = Kab[np.ix_(outer, outer)]
    pred = np.array([[math.sin(2 * math.pi * (n - m) / 3) / math.sqrt(3) for n in range(6)] for m in range(6)])
    axial = [i for i, p in enumerate(Vx) if sum(p) in (0, 3)]
    check("N8  K: zero on the axial corners, sin(2 pi (n-m)/3)/sqrt 3 on the ring, rank 2, K^3 = -3K, K = D X N X^T D/8",
          np.allclose(Kr, pred) and np.allclose(Kab[axial], 0) and np.allclose(Kab[:, axial], 0)
          and np.linalg.matrix_rank(Kab) == 2 and np.allclose(Kab @ Kab @ Kab, -3 * Kab)
          and np.allclose(Kab, D @ X @ Nc @ X.T @ D / 8) and np.allclose(Kab @ X, 0) and np.allclose(D @ Kab @ D @ X, X @ Nc))

    Cs = np.roll(np.eye(6), 1, axis=1)
    form = 0.5 * ((Cs - Cs.T) - (Cs @ Cs - Cs.T @ Cs.T))
    eig = [1j * (math.sin(math.pi * m / 3) - math.sin(2 * math.pi * m / 3)) for m in range(6)]
    okeig = True
    for m in range(6):
        psi = np.exp(2j * math.pi * m * np.arange(6) / 6)
        okeig &= np.allclose(Kr @ psi, eig[m] * psi)
    check("N9  on the ring K = [(C - C^-1) - (C^2 - C^-2)]/2: first-neighbour circulation minus second-neighbour",
          np.allclose(Kr, form) and okeig and all(abs(eig[m]) < 1e-12 for m in (0, 1, 3, 5))
          and abs(eig[2] - 1j * math.sqrt(3)) < 1e-12,
          "it is blind to ring harmonics m = 0, +-1, 3 and reads m = +-2 with eigenvalues +-i sqrt 3")

    Adj = np.array([[1.0 if sum(abs(p[i] - q[i]) for i in range(3)) == 1 else 0.0 for q in Vx] for p in Vx])
    walsh = {"1": np.ones(8), "x": X[:, 0], "y": X[:, 1], "z": X[:, 2], "yz": X[:, 1] * X[:, 2],
             "xz": X[:, 0] * X[:, 2], "xy": X[:, 0] * X[:, 1], "xyz": X[:, 0] * X[:, 1] * X[:, 2]}
    level = {k: (Adj @ v)[0] / v[0] for k, v in walsh.items()}
    dead = [k for k, v in walsh.items() if np.allclose(Kab @ v, 0)]
    Bv = D @ X
    check("N10 the six outer corners and their cube edges are a six-ring; K commutes with the cube's couplings",
          np.allclose(Adj[np.ix_(outer, outer)], Cs + Cs.T) and np.allclose(Kab @ Adj, Adj @ Kab)
          and sorted(dead) == sorted(["1", "x", "y", "z", "xyz"]) and np.allclose(Kab @ Bv, Bv @ Nc)
          and [level[k] for k in ("1", "x", "yz", "xyz")] == [3, 1, -1, -3],
          "K acts only on the bivector triple (yz, xz, xy), as the turn generator (1,1,1) x")

    def s6_label(f):
        """Ring harmonic content of a Walsh function on the six outer corners."""
        g = f[outer]
        amps = [abs(np.vdot(np.exp(2j * math.pi * m * np.arange(6) / 6), g)) for m in range(6)]
        return {m for m in range(6) if amps[m] > 1e-9}
    labels = {k: s6_label(v) for k, v in walsh.items()}
    comb = {"x+y+z": s6_label(X.sum(axis=1)), "yz+xz+xy": s6_label(Bv.sum(axis=1))}
    check("N11 ring harmonics of the Walsh modes: vectors carry m = +-1 and 3, bivectors m = 0 and +-2",
          labels["1"] == {0} and labels["xyz"] == {3} and comb["x+y+z"] == {3} and comb["yz+xz+xy"] == {0}
          and all(labels[k] <= {1, 3, 5} for k in ("x", "y", "z")) and all(labels[k] <= {0, 2, 4} for k in ("yz", "xz", "xy")))

    corners = [np.array([(-1) ** p[i] for i in range(3)]) for p in Vx]

    def cubic_hybrid(c, u):
        x_, y_, z_ = u[..., 0], u[..., 1], u[..., 2]
        return (1 + math.sqrt(3) * (c[0] * x_ + c[1] * y_ + c[2] * z_)
                + math.sqrt(15) * (c[1] * c[2] * y_ * z_ + c[0] * c[2] * x_ * z_ + c[0] * c[1] * x_ * y_)
                + math.sqrt(105) * c[0] * c[1] * c[2] * x_ * y_ * z_) / math.sqrt(8)
    i_ = np.arange(40000) + 0.5
    ph, th = math.pi * (1 + 5 ** 0.5) * i_, np.arccos(1 - 2 * i_ / 40000)
    sph = np.stack([np.cos(ph) * np.sin(th), np.sin(ph) * np.sin(th), np.cos(th)], axis=-1)
    ok = True
    for c in corners:
        vals = cubic_hybrid(c, sph)
        best = sph[np.argmax(vals)]
        ok &= np.linalg.norm(best - c / math.sqrt(3)) < 0.03
        ok &= vals.max() <= cubic_hybrid(c, c / math.sqrt(3)) + 1e-9
    Wm = np.array([walsh[k] for k in ("1", "x", "y", "z", "yz", "xz", "xy", "xyz")])
    check("N12 the eight Walsh rows are cubic hybrids of s, p, d (yz, xz, xy) and f (xyz) type: each points at its corner",
          ok and np.allclose(Wm @ Wm.T, 8 * np.eye(8)), "H8/sqrt 8 as a hybrid matrix; Kimball (1940) lists sp3d3f for the cube")

    tetA = [i for i, p in enumerate(Vx) if (-1) ** sum(p) == 1]
    tetB = [i for i in range(8) if i not in tetA]
    same = all(np.array_equal(walsh[u][tetA], walsh[v][tetA]) and np.array_equal(walsh[u][tetB], -walsh[v][tetB])
               for u, v in (("1", "xyz"), ("x", "yz"), ("y", "xz"), ("z", "xy")))
    check("N13 on one chamber the vector and bivector rows coincide: sp3 and sd3 hybrids are the same four rows", same,
          "Paper C's restricted Walsh kernel; on the other chamber they differ by a sign")

    ok = True
    closed = []
    for Nr in (6, 10):
        j = np.arange(Nr)
        orb = {m: np.exp(2j * math.pi * m * j / Nr) / math.sqrt(Nr) for m in range(-(Nr // 2) + 1, Nr // 2 + 1)}
        cur = lambda psi: 2 * np.imag(np.conj(psi) * np.roll(psi, -1))
        for top in range(0, Nr // 2):
            occ = [0] + [s * m for m in range(1, top + 1) for s in (1, -1)]
            dens = sum(abs(orb[m]) ** 2 for m in occ)
            flow = sum(cur(orb[m]) for m in occ)
            ok &= np.allclose(dens, dens[0]) and np.allclose(flow, 0)
            if Nr == 6:
                closed.append(2 * len(occ))
        for m in range(1, (Nr - 1) // 2 + 1):
            for _ in range(50):
                amp = rng.normal(size=2) + 1j * rng.normal(size=2)
                amp /= np.linalg.norm(amp)
                psi = amp[0] * orb[m] + amp[1] * orb[-m]
                dens = abs(psi) ** 2
                ok &= (dens.max() - dens.min()) + abs(cur(psi)).max() > 1e-6
    check("N14 on a ring, a filled +-m pair has uniform density and no current; one state of a pair cannot have both",
          ok and closed == [2, 6, 10], "closed counts 4n + 2 (Hueckel); the ring's form of check F1")

    # ---- claims of the follow-on summary sheet of the same date, tested against the exact construction
    dx, dy, dz = sp.symbols("d_x d_y d_z", real=True)
    om = sp.Rational(-1, 2) + sp.sqrt(3) * sp.I / 2
    zc = dx + dy * om + dz * sp.expand(om ** 2)
    u_, v_ = dx - dz, dy - dz
    Pd = sp.Matrix([dx, dy, dz]) - sp.Rational(1, 3) * (dx + dy + dz) * sp.ones(3, 1)
    check("N15 complex coordinate z = d_x + d_y w + d_z w^2: |z|^2 = u^2 - uv + v^2 = (3/2)|P d|^2 with P = I - J/3",
          sp.expand(sp.re(zc) ** 2 + sp.im(zc) ** 2 - (u_ ** 2 - u_ * v_ + v_ ** 2)) == 0
          and sp.simplify(sp.Rational(3, 2) * (Pd.T * Pd)[0] - (u_ ** 2 - u_ * v_ + v_ ** 2)) == 0)

    kinds = {}
    for p, q in pairs:
        kinds.setdefault(radius2(disp(p, q)), Counter())[sum(1 for i in range(3) if p[i] != q[i])] += 1
    word_weight = Counter(sum(q) + sum(1 - x for x in p) for p, q in pairs)
    grade_dims = [math.comb(6, k) for k in range(7)]
    check("N16 the radius classes 10, 36, 12, 6 are multiplicities, not grades: radius 0 and radius 1 each mix two pair types",
          dict(kinds[0]) == {0: 8, 3: 2} and dict(kinds[1]) == {1: 24, 2: 12}
          and not any(sorted(c) == [6, 10, 12, 36] for c in itertools.combinations(grade_dims, 4))
          and [word_weight[k] for k in range(7)] == grade_dims,
          "the 64 pairs do carry a binomial grading 1, 6, 15, 20, 15, 6, 1, but by height along the viewing axis")

    sites = sorted(pos)
    sidx = {sv: i for i, sv in enumerate(sites)}
    dist2 = lambda p_, q_: radius2((q_[0] - p_[0], q_[1] - p_[1], 0))
    edges = [(i, j) for i in range(19) for j in range(i + 1, 19) if dist2(sites[i], sites[j]) == 1]
    eidx = {e: i for i, e in enumerate(edges)}
    tris = [(i, j, k) for i, j, k in itertools.combinations(range(19), 3)
            if (i, j) in eidx and (j, k) in eidx and (i, k) in eidx]
    d0 = np.zeros((len(edges), 19))
    for (i, j), e in eidx.items():
        d0[e, i], d0[e, j] = -1, 1
    d1 = np.zeros((len(tris), len(edges)))
    for ti, (i, j, k) in enumerate(tris):
        d1[ti, eidx[(i, j)]], d1[ti, eidx[(j, k)]], d1[ti, eidx[(i, k)]] = 1, 1, -1
    n0, n1c, n2 = 19, len(edges), len(tris)
    Dop = np.zeros((n0 + n1c + n2, n0 + n1c + n2))
    Dop[n0:n0 + n1c, :n0] = d0
    Dop[:n0, n0:n0 + n1c] = d0.T
    Dop[n0 + n1c:, n0:n0 + n1c] = d1
    Dop[n0:n0 + n1c, n0 + n1c:] = d1.T
    evals = np.linalg.eigvalsh(Dop)
    from scipy.linalg import expm
    grow = np.linalg.norm(expm(0.7 * Dop), 2)
    unit = expm(-0.7j * Dop)
    check("N17 the 19 sites span a triangulated disc (19, 42, 24; Euler 1); D = d + delta is symmetric with one zero mode",
          (n0, n1c, n2) == (19, 42, 24) and np.allclose(d1 @ d0, 0) and np.allclose(Dop, Dop.T)
          and int(np.sum(np.abs(evals) < 1e-9)) == 1 and grow > 1.5 and np.allclose(unit.conj().T @ unit, np.eye(len(Dop))),
          f"so dPsi/dt = D Psi grows (norm x{grow:.1f} at t = 0.7); a wave needs i dPsi/dt = D Psi")

    def direction(uv):
        return round(math.degrees(ang(uv))) % 60
    dirs = {}
    for (uu, vv) in [(uu, vv) for uu in range(-6, 7) for vv in range(-6, 7) if (uu, vv) != (0, 0)]:
        dirs.setdefault(direction((uu, vv)), set()).add(radius2((uu, vv, 0)))
    check("N18 no lattice site lies at radius 2 between the six rays: there the lattice has radii sqrt 3, 2 sqrt 3, ...",
          4 not in dirs[30] and {3, 12} <= dirs[30] and 4 in dirs[0]
          and all(direction(k) == 30 for k in live),
          "the lattice gives arrangement B only; arrangement A's intermediate marks are off the lattice")


def main():
    section_I()
    section_J()
    section_K()
    section_L()
    section_M()
    section_N()
    print("\n" + "=" * 78)
    print(f"  {sum(CHECKS)}/{len(CHECKS)} checks passed")
    print("=" * 78)
    return 0 if all(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
