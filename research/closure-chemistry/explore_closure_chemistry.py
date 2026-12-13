#!/usr/bin/env python3
"""
Closure chemistry: algebraic exploration
========================================

Exploratory checks [E] for the plan in PLAN.md. Each section tests one
candidate bridge between the Hadamard read (Proofs 26 and 31), the shell
reflection obstruction (Proof 32), the AQUAL energy and its bound branch, and
standard atomic structure. Exact statements use SymPy or integer arithmetic.
Nothing here is a derivation of chemistry: the identities are exact, the
readings are the framework's and are labelled in the README.

    python3 -B explore_closure_chemistry.py

Sections
  A  The depth tower: the bound work potential is the cubic truncation of the
     one-directional one, and both are iterates of one nesting map.
  B  Occupancy statistics: the constitutive law as a two-state partition
     function, its cumulants, Walsh contrast power, and Proof 32's reflection.
  C  Shell ladders on the frame space V = R^4.
  D  The Hadamard read as hybridisation, Grover's diffusion and a Hurwitz unit.
  F  Completed blocks and Unsold's theorem.
  G  The Coulomb problem as an oscillator on V in closure-cycle time.
  H  Which law acts inside an atom: the pointwise law against the Rydberg scaling.
(Section E, the comparison with tabulated data, is compare_with_data.py.)
"""
import itertools
import math
import sys
from collections import Counter
from fractions import Fraction as Fr

import numpy as np
import sympy as sp
from scipy.linalg import expm
from scipy.optimize import brentq

CHECKS = []


def check(label, ok, detail=""):
    CHECKS.append(bool(ok))
    tag = "PASS" if ok else "FAIL"
    print(f"  [{tag}] {label}" + (f"   {detail}" if detail else ""))


def section(title):
    print("\n" + "=" * 78 + f"\n  {title}\n" + "=" * 78)


# =============================================================================
# A. The depth tower
# =============================================================================

def X(m, q):
    """X_m(q) = q + q^2 + ... + q^m."""
    return sum(q ** k for k in range(1, m + 1))


def depth_law(d):
    """Numerical law of depth d: x = X_{d+1}(q), odds r = X_d(q). Returns mu(x), q(x)."""
    def q_of(x):
        if x <= 0:
            return 0.0
        return brentq(lambda q: X(d + 1, q) - x, 0.0, max(1.0, x) + 1.0, xtol=1e-15, rtol=1e-15)

    def mu(x):
        r = X(d, q_of(x))
        return r / (1.0 + r)
    return mu, q_of


def section_A():
    section("A. Depth tower: one nesting map behind the bound and one-directional laws")
    q, x = sp.symbols("q x", positive=True)

    # A1  work potentials
    W0 = -q - sp.log(1 - q)
    ser = sp.series(W0, q, 0, 9).removeO()
    check("A1  one-directional work potential -q - ln(1-q) = sum_{k>=2} q^k/k (to q^8)",
          sp.simplify(ser - sum(q ** k / k for k in range(2, 9))) == 0)
    Wb = q ** 2 / 2 + q ** 3 / 3
    check("A2  bound work potential q^2/2 + q^3/3 is that series cut after the cubic term",
          sp.simplify(Wb - sum(q ** k / k for k in range(2, 4))) == 0)

    def W(d):
        return sum(q ** k / k for k in range(2, d + 3))

    # A3  stationarity W_d'(q) = x gives x = X_{d+1}(q)
    check("A3  W_d'(q) = q + ... + q^(d+1) for d = 1..6",
          all(sp.simplify(sp.diff(W(d), q) - X(d + 1, q)) == 0 for d in range(1, 7)))

    # A4  odds r = mu/(1-mu) with q = x(1-mu)  =>  r = x/q - 1 = X_d(q)
    ok = True
    for d in range(1, 7):
        xd = X(d + 1, q)
        mu = 1 - q / xd
        ok &= sp.simplify(mu / (1 - mu) - X(d, q)) == 0
    check("A4  odds at depth d are the drive of depth d-1: r_d = X_d(q), x_d = X_{d+1}(q)", ok)

    # A5  nesting map T_q(r) = q(1+r)
    r = sp.Integer(0)
    ok = True
    for d in range(1, 8):
        r = sp.expand(q * (1 + r))
        ok &= sp.simplify(r - X(d, q)) == 0
    rstar = sp.symbols("rstar")
    fix = sp.solve(sp.Eq(rstar, q * (1 + rstar)), rstar)[0]
    check("A5  r_d = T_q^d(0) with T_q(r) = q(1+r); fixed point r* = q/(1-q)",
          ok and sp.simplify(fix - q / (1 - q)) == 0)

    # A6  d = 1 is the bound law, the fixed point is the one-directional law
    mu1 = 1 - q / X(2, q)
    check("A6  depth 1 satisfies x(1-mu)^2 = mu (bound law)",
          sp.simplify(X(2, q) * (1 - mu1) ** 2 - mu1) == 0)
    xinf = q / (1 - q)                       # x = q(1 + r*) = r*
    check("A7  at the fixed point x = r and mu = q = x/(1+x) (one-directional law)",
          sp.simplify(xinf / (1 + xinf) - q) == 0)

    # A8  envelope: L_d = x^2/2 - x q + W_d(q) has dL/dx = x - q = x mu
    ok = True
    for d in range(1, 5):
        xd = X(d + 1, q)
        L = xd ** 2 / 2 - xd * q + W(d)
        ok &= sp.simplify(sp.diff(L, q) / sp.diff(xd, q) - (xd - q)) == 0
    check("A8  reduced energy L_d(x) = x^2/2 - xq + W_d(q) has dL_d/dx = x mu_d  (d = 1..4)", ok)

    # A9  bound branch closed form F_1 of the aether-dictionary note
    y = sp.symbols("y", positive=True)
    F1 = y + sp.sqrt(y) - sp.Rational(1, 6) * (4 * sp.sqrt(y) + 1) ** sp.Rational(3, 2) + sp.Rational(1, 6)
    xb = X(2, q)
    L1 = xb ** 2 / 2 - xb * q + W(1)
    diff = sp.simplify((F1.subs(y, xb ** 2) / 2 - L1).subs(q, sp.Rational(3, 7)))
    diff2 = sp.simplify((F1.subs(y, xb ** 2) / 2 - L1).subs(q, sp.Rational(11, 5)))
    check("A9  L_1 = F_1(x^2)/2 with the known closed form F_1 (exact at q = 3/7, 11/5)",
          diff == 0 and diff2 == 0)

    # A10 clock factor w = 1/(1-mu) = x/q = 1 + q + ... + q^d ; depth 2 is f(q,+1)
    K = sp.symbols("K")
    f = lambda Kv, s: 1 + s * Kv + Kv ** 2
    w2 = sp.expand(X(3, q) / q)
    check("A10 clock factor w = 1/(1-mu) = 1 + q + ... + q^d; at depth 2 it is f(q,+1) = 1+q+q^2",
          sp.simplify(w2 - f(q, 1)) == 0 and f(4, 1) == 21)

    # A11 response of the correction: radial dq/dx, transverse q/x
    ok = sp.simplify(1 / sp.diff(X(2, q), q) - 1 / (1 + 2 * q)) == 0
    ok &= sp.simplify(q / X(2, q) - 1 / (1 + q)) == 0
    check("A11 depth-1 correction response 1/(1+2q) radial, 1/(1+q) transverse (algebraic-bridges)", ok)

    # A12 numerical limits
    rows = []
    ok_deep, ok_tail, ok_stab, ok_pull = True, True, True, True
    for d in (1, 2, 3, 5, 8):
        mu, qf = depth_law(d)
        ok_deep &= abs(mu(1e-6) / 1e-6 - 1) < 1e-5
        x1, x2 = 1e8, 1e10
        slope = (math.log(1 - mu(x2)) - math.log(1 - mu(x1))) / (math.log(x2) - math.log(x1))
        ok_tail &= abs(slope + d / (d + 1)) < 2e-2
        qslope = (math.log(qf(x2)) - math.log(qf(x1))) / (math.log(x2) - math.log(x1))
        ok_pull &= abs(qslope - 1 / (d + 1)) < 2e-2
        grid = np.logspace(-4, 4, 400)
        mus = np.array([mu(v) for v in grid])
        qs = np.array([qf(v) for v in grid])
        ok_stab &= bool(np.all(np.diff(mus) > 0) and np.all(np.diff(qs) > 0))
        rows.append((d, mu(1.0), slope, qslope))
    check("A12 deep field: mu_d -> x for every depth", ok_deep)
    check("A13 strong field: 1 - mu_d ~ x^(-d/(d+1)); TetB pull q ~ x^(1/(d+1)), uncapped at finite depth",
          ok_tail and ok_pull)
    check("A14 Flanagan-type monotonicity: mu_d and the TetB pull q both increase with x", ok_stab)
    phi = (1 + math.sqrt(5)) / 2
    check("A15 mu_1(1) = 1/phi^2 = 0.3820 and mu_d(1) -> 1/2 as d grows",
          abs(depth_law(1)[0](1.0) - 1 / phi ** 2) < 1e-12 and abs(depth_law(60)[0](1.0) - 0.5) < 1e-9)
    print("       d   mu_d(1)   tail exponent   pull exponent")
    for d, m1, s, qs in rows:
        print(f"      {d:2d}   {m1:.4f}    {s:+.4f}        {qs:+.4f}")

    # A16 exchange defect: r(x) r(1/x) = 1 only at the fixed point
    defects = []
    for d in (1, 2, 4, 8, 16, 64):
        mu, _ = depth_law(d)
        r = lambda v: mu(v) / (1 - mu(v))
        defects.append(abs(r(2.0) * r(0.5) - 1))
    check("A16 exchange defect |r(2) r(1/2) - 1| is nonzero at finite depth and falls to 0",
          all(a > b for a, b in zip(defects, defects[1:])) and defects[0] > 0.1 and defects[-1] < 1e-9,
          " ".join(f"{v:.2e}" for v in defects))


# =============================================================================
# B. Occupancy statistics
# =============================================================================

def walsh64():
    H2 = np.array([[1, 1], [1, -1]], dtype=np.int64)
    H = np.array([[1]], dtype=np.int64)
    for _ in range(6):
        H = np.kron(H, H2)
    return H


def prefix_projectors():
    """P_j: average over addresses sharing the first j base-4 digits (j = 0..3)."""
    P = []
    for j in range(4):
        block = 4 ** (3 - j)
        M = np.zeros((64, 64))
        for a in range(64):
            lo = (a // block) * block
            M[a, lo:lo + block] = 1.0 / block
        P.append(M)
    return P


def section_B():
    section("B. Occupancy statistics: the law as a two-state partition function")
    x, p, t = sp.symbols("x p t", positive=True)
    lnZ = sp.log(1 + x)
    mu = x / (1 + x)
    check("B1  mu = x d/dx ln(1+x): the share is the occupation of one two-state mode at fugacity x",
          sp.simplify(x * sp.diff(lnZ, x) - mu) == 0)

    # cumulants by repeated x d/dx, against Bernoulli cumulants from the generating function
    kap = []
    k = lnZ
    for n in range(1, 7):
        k = sp.simplify(x * sp.diff(k, x))
        kap.append(k)
    cgf = sp.log(1 - p + p * sp.exp(t))
    ok = True
    for n in range(1, 7):
        bern = sp.diff(cgf, t, n).subs(t, 0)
        ok &= sp.simplify(kap[n - 1].subs(x, p / (1 - p)) - bern) == 0
    check("B2  (x d/dx)^n ln(1+x) are the Bernoulli cumulants kappa_n(mu), n = 1..6", ok)

    ok = sp.simplify(kap[0].subs(x, 1 / x) - (1 - kap[0])) == 0
    for n in range(2, 7):
        ok &= sp.simplify(kap[n - 1].subs(x, 1 / x) - (-1) ** n * kap[n - 1]) == 0
    check("B3  exchange x -> 1/x: kappa_1 -> 1 - kappa_1 and kappa_n -> (-1)^n kappa_n", ok)

    y = sp.symbols("y", positive=True)
    F = y - 2 * sp.sqrt(y) + 2 * sp.log(1 + sp.sqrt(y))
    check("B4  F(x^2)/2 = x^2/2 - [x - ln(1+x)]: Newtonian term minus (Boltzmann - Fermi) potential",
          sp.simplify(F.subs(y, x ** 2) / 2 - (x ** 2 / 2 - (x - lnZ))) == 0)

    check("B5  AQUAL response eigenvalues: transverse kappa_1, longitudinal kappa_1 + kappa_2",
          sp.simplify(sp.diff(x * mu, x) - (kap[0] + kap[1])) == 0
          and sp.simplify((kap[0] + kap[1]) / kap[0] - (2 - mu)) == 0)

    # Walsh contrast power on the 64 addresses
    H = walsh64()
    rng = np.random.default_rng(26)
    ok_power, ok_ph = True, True
    for _ in range(200):
        A = int(rng.integers(0, 65))
        n = np.zeros(64, dtype=np.int64)
        n[rng.permutation(64)[:A]] = 1
        c = H @ n
        ok_power &= int((c[1:] ** 2).sum()) == A * (64 - A) and int(c[0]) == A
        cbar = H @ (1 - n)
        ok_ph &= bool(np.all(cbar[1:] == -c[1:])) and int(cbar[0]) == 64 - A
    check("B6  any occupancy of A addresses: c_0 = A, sum_{a!=0} c_a^2 = A(64-A) = 64^2 kappa_2", ok_power)
    check("B7  particle-hole conjugation flips every contrast and sends x = A/(64-A) to 1/x", ok_ph)

    # grade resolution of the contrast for sequential filling
    P = prefix_projectors()
    D = [P[j] - P[j - 1] for j in (1, 2, 3)]
    ok_sum, ok_form, ok_block = True, True, True
    for A in range(65):
        n = np.zeros(64)
        n[:A] = 1
        pw = [float(n @ Dj @ n) for Dj in D]
        ok_sum &= abs(sum(pw) - A * (64 - A) / 64) < 1e-9
        a, rem = divmod(A, 16)
        b, c = divmod(rem, 4)
        tt = (4 * b + c) / 16.0
        u = c / 4.0
        pred3 = 4 * (u - u * u) if c else 0.0            # c(4-c)/4
        pred2 = 4 * (b + u * u - (b + u) ** 2 / 4)
        pred1 = 16 * (a + tt * tt - (a + tt) ** 2 / 4)
        ok_form &= max(abs(pw[2] - pred3), abs(pw[1] - pred2), abs(pw[0] - pred1)) < 1e-9
        if A % 4 == 0:
            ok_block &= abs(pw[2]) < 1e-12
        if A % 16 == 0:
            ok_block &= abs(pw[1]) < 1e-12
    check("B8  the three detail grades resolve A(64-A)/64 into nested loads (closed forms, A = 0..64)",
          ok_sum and ok_form)
    check("B9  a completed block carries no contrast in the grades below it (Proof 26, Theorem 6)", ok_block)

    # Proof 32: loads are kappa_2; reflection symmetry and what breaks it
    L = 6
    U = lambda kk: Fr(kk * (L - kk), L)
    check("B10 Proof 32's pair load U(k) = k(L-k)/L equals L kappa_2 at fill k/L",
          all(U(kk) == L * Fr(kk, L) * (1 - Fr(kk, L)) for kk in range(L + 1)))

    def mixed(T, i, j):
        return T(i, j) - T(i - 1, j) - T(i, j - 1) + T(i - 1, j - 1)

    R = lambda i: L + 1 - i
    Phi = lambda u, v: u * v / (u + v) if (u + v) else Fr(0)
    T_even = lambda i, j: Phi(U(i), U(j)) + 3 * U(i) ** 2 * U(j) + U(j) ** 3
    ok = all(mixed(T_even, R(i), R(j)) == mixed(T_even, i, j) for i in range(1, L + 1) for j in range(1, L + 1))
    check("B11 mixed differences of any function of the loads agree at reflected steps (Proof 32, Thm 1)", ok)
    sig = lambda kk: Fr(2 * kk - L, L)                      # share difference at fill k/L
    T_odd = lambda i, j: sig(i) * U(j) + U(i) * sig(j)      # L (kappa_3-type) signed load
    ok = all(mixed(T_odd, R(i), R(j)) == -mixed(T_odd, i, j) for i in range(1, L + 1) for j in range(1, L + 1))
    nz = any(mixed(T_odd, i, i) != 0 for i in range(1, L + 1))
    check("B12 a signed load sigma(i)U(j) + U(i)sigma(j) reverses sign at reflected steps and is nonzero",
          ok and nz)
    # general split: reflection-even tables have symmetric mixed differences, odd ones antisymmetric
    rng = np.random.default_rng(32)
    tab = rng.integers(-9, 10, size=(L + 1, L + 1))
    ref = tab[::-1, ::-1]
    ev, od = tab + ref, tab - ref                           # twice the even and odd parts
    md = lambda M, i, j: M[i, j] - M[i - 1, j] - M[i, j - 1] + M[i - 1, j - 1]
    ok = all(md(ev, R(i), R(j)) == md(ev, i, j) and md(od, R(i), R(j)) == -md(od, i, j)
             for i in range(1, L + 1) for j in range(1, L + 1))
    check("B13 for an arbitrary table the reflected-step asymmetry comes only from its reflection-odd part",
          ok)


# =============================================================================
# C. Shell ladders on V = R^4
# =============================================================================

def tetra(n):
    return n * (n + 1) * (n + 2) // 6


def madelung_closures(max_sum=8):
    """Cumulative electron count at the end of each n+l group, filled by the n+l rule."""
    out, Z = [], 0
    for s in range(1, max_sum + 1):
        for n in range(1, s + 1):
            l = s - n
            if 0 <= l < n:
                Z += 2 * (2 * l + 1)
        out.append(Z)
    return out


def su2_weights(twoj):
    return list(range(-twoj, twoj + 1, 2))


def so4_decompose(weights):
    """Peel highest weights of an SU(2)xSU(2) weight multiset. Weights are (2m1, 2m2)."""
    c = Counter(weights)
    out = Counter()
    while sum(c.values()):
        top = max(k for k, v in c.items() if v > 0)
        mult = c[top]
        out[top] += mult
        for a in su2_weights(top[0]):
            for b in su2_weights(top[1]):
                c[(a, b)] -= mult
        assert all(v >= 0 for v in c.values())
    return out


def section_C():
    section("C. Shell ladders on the frame space V = R^4")
    check("C1  dim Sym^k(V) = C(k+3,3) = tetrahedral number T(k+1), k = 0..8",
          all(math.comb(k + 3, 3) == tetra(k + 1) for k in range(9)))
    osc = [2 * tetra(n) for n in range(1, 7)]
    cum, tot = [], 0
    for N in range(6):
        tot += (N + 1) * (N + 2)                      # 3D oscillator shell, two spin states
        cum.append(tot)
    check("C2  3D oscillator closures 2, 8, 20, 40, 70, 112 = 2 dim Sym^N(V)", osc == cum, str(osc))

    harm = [math.comb(k + 3, 3) - (math.comb(k + 1, 3) if k >= 2 else 0) for k in range(8)]
    check("C3  harmonic polynomials of degree k on V: dim (k+1)^2, the Coulomb shell n = k+1",
          harm == [(k + 1) ** 2 for k in range(8)])
    check("C4  Coulomb closures: sum_{n<=N} n^2 = T(N) + T(N-1)",
          all(sum(n * n for n in range(1, N + 1)) == tetra(N) + tetra(N - 1) for N in range(1, 10)))

    jan = madelung_closures(8)
    formula = [tetra(m) + ((m + 1) // 2 if m % 2 else 0) for m in range(1, 9)]
    check("C5  n+l filling closes at 2, 4, 12, 20, 38, 56, 88, 120 = T(m) + [m odd](m+1)/2",
          jan == [2, 4, 12, 20, 38, 56, 88, 120] and jan == formula, str(jan))
    check("C6  every second closure is one odd level: T(2j) = dim Sym^(2j-1)(V) = 4 sum_{i<=j} i^2",
          all(tetra(2 * j) == math.comb(2 * j + 2, 3) == 4 * sum(i * i for i in range(1, j + 1))
              for j in range(1, 6)))

    def M(n):                                           # Paper XI
        gate = n * (n - 1) // 2 if n >= 4 else 0
        return 2 * (tetra(n) - gate)
    check("C7  Paper XI gate: M(n) = 2[T(n) - C(n,2)] = n(n^2+5)/3 for n >= 4 (28, 50, 82, 126)",
          [M(n) for n in range(1, 8)] == [2, 8, 20, 28, 50, 82, 126]
          and all(3 * M(n) == n * (n * n + 5) for n in range(4, 12)))

    # 4D oscillator level N: charge sectors (a+1)(b+1), a+b = N
    ok = all(sum((a + 1) * (N - a + 1) for a in range(N + 1)) == math.comb(N + 3, 3) for N in range(12))
    zero_charge = [[(a + 1) * (N - a + 1) for a in range(N + 1) if a == N - a] for N in range(0, 13, 2)]
    ok &= zero_charge == [[n * n] for n in range(1, 8)]
    check("C8  4D oscillator level N splits by fibre charge a-b into (a+1)(b+1); zero charge at N = 2(n-1) is n^2",
          ok)

    # SO(4) content of the 64 = V x V x V and of the 40 + 24 split
    V = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
    add = lambda u, v: (u[0] + v[0], u[1] + v[1])
    sym2 = [add(V[i], V[j]) for i in range(4) for j in range(i, 4)]
    alt2 = [add(V[i], V[j]) for i in range(4) for j in range(i + 1, 4)]
    v3 = [add(add(a, b), c) for a in V for b in V for c in V]
    chris = [add(a, s) for a in V for s in sym2]
    tors = [add(a, s) for a in V for s in alt2]
    d3, dc, dt = so4_decompose(v3), so4_decompose(chris), so4_decompose(tors)
    dim = lambda dec: sum(m * (k[0] + 1) * (k[1] + 1) for k, m in dec.items())
    check("C9  V x Sym^2 V (40) and V x Lambda^2 V (24) decompose under SO(4); dimensions 40, 24, 64",
          dim(dc) == 40 and dim(dt) == 24 and dim(d3) == 64)
    check("C10 the Coulomb n = 4 multiplet (3/2,3/2) occurs once in the 40 and not at all in the 24",
          dc[(3, 3)] == 1 and dt[(3, 3)] == 0 and d3[(3, 3)] == 1,
          f"40 = {dict(dc)}; 24 = {dict(dt)}")
    ls = Counter()
    for a in su2_weights(3):
        for b in su2_weights(3):
            ls[(a + b) // 2] += 1
    content = []
    while sum(ls.values()):
        top = max(k for k, v in ls.items() if v > 0)
        content.append(top)
        for m in range(-top, top + 1):
            ls[m] -= 1
    check("C11 under the diagonal SO(3) that multiplet is l = 0, 1, 2, 3: dimensions 1 + 3 + 5 + 7 = 16",
          sorted(content) == [0, 1, 2, 3])


# =============================================================================
# D. The Hadamard read as hybridisation, diffusion and a Hurwitz unit
# =============================================================================

def qmul(a, b):
    a0, a1, a2, a3 = a
    b0, b1, b2, b3 = b
    return (a0 * b0 - a1 * b1 - a2 * b2 - a3 * b3,
            a0 * b1 + a1 * b0 + a2 * b3 - a3 * b2,
            a0 * b2 - a1 * b3 + a2 * b0 + a3 * b1,
            a0 * b3 + a1 * b2 - a2 * b1 + a3 * b0)


def qconj(a):
    return (a[0], -a[1], -a[2], -a[3])


def Lmat(a):
    E = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
    return sp.Matrix([[qmul(a, e)[r] for e in E] for r in range(4)])


def Rmat(a):
    E = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
    return sp.Matrix([[qmul(e, a)[r] for e in E] for r in range(4)])


def is_signed_perm(M):
    return all(sorted(abs(v) for v in M.row(i)) == [0, 0, 0, 1] for i in range(4)) and \
        all(sorted(abs(v) for v in M.col(i)) == [0, 0, 0, 1] for i in range(4))


def section_D():
    section("D. The Hadamard read as hybridisation, Grover diffusion and a Hurwitz unit")
    half = sp.Rational(1, 2)
    H4 = sp.Matrix([[1, 1, 1, 1], [1, 1, -1, -1], [1, -1, 1, -1], [1, -1, -1, 1]])
    S = H4[:, 1:]                                   # rows: tetrahedral corner signs
    P = sp.ones(4, 4) / 4
    Rf = 2 * P - sp.eye(4)
    J = sp.diag(-1, 1, 1, 1)
    check("D1  Proof 31: -J R J = H_4/2 with R = 2P - I", -J * Rf * J == H4 / 2)

    # sp^3 hybrids are the rows of H_4/2 over (s, px, py, pz)
    hyb = H4 / 2
    ok = hyb * hyb.T == sp.eye(4)
    cosines = {sp.nsimplify((S.row(i) * S.row(j).T)[0] / 3) for i in range(4) for j in range(i + 1, 4)}
    check("D2  the rows of H_4/2 are four orthonormal sp^3 hybrids pointing at cos(theta) = -1/3",
          ok and cosines == {sp.Rational(-1, 3)})

    # Coulson: orthogonal hybrids with s-characters s_i, s_j meet at cos = -sqrt(x_i x_j), x = s/(1-s)
    si, sj, c = sp.symbols("s_i s_j c", positive=True)
    overlap = sp.sqrt(si * sj) + sp.sqrt((1 - si) * (1 - sj)) * c
    sol = sp.solve(overlap, c)[0]
    xi, xj = si / (1 - si), sj / (1 - sj)
    check("D3  Coulson orthogonality: cos(theta_ij) = -sqrt(x_i x_j), with odds x = s/(1-s) of s-character",
          sp.simplify(sol ** 2 - xi * xj) == 0 and sol.subs({si: half, sj: half}) == -1)
    table = {"sp3": (sp.Rational(1, 4), sp.Rational(-1, 3)), "sp2": (sp.Rational(1, 3), -half),
             "sp": (half, sp.Integer(-1)), "p": (sp.Integer(0), sp.Integer(0))}
    ok = all(-(s / (1 - s)) == cth and sp.simplify((-cth) / (1 - cth) - s) == 0 for s, cth in table.values())
    check("D4  equivalent hybrids: s-character = mu(x) at x = -cos(theta): sp^3 1/4, sp^2 1/3, sp 1/2", ok)
    Kd, Dd = sp.symbols("K D", positive=True)
    check("D5  K = D+1 equivalent hybrids: s-character 1/K, odds 1/D, the forced frame's cos = -1/D",
          sp.simplify((1 / Kd) / (1 - 1 / Kd) - 1 / (Kd - 1)) == 0)
    # water: two bond hybrids at the measured angle fix the lone pairs by the sum rule (input 104.5 deg)
    cth = math.cos(math.radians(104.5))
    sb_ = -cth / (1 - cth)
    slp = (1 - 2 * sb_) / 2
    lp_angle = math.degrees(math.acos(-slp / (1 - slp)))
    check("D6  water: bond s-character 0.200 from the 104.5 deg angle; lone pairs then sit near 115 deg",
          abs(sb_ - 0.2003) < 1e-3 and 114 < lp_angle < 116, f"s = {sb_:.4f}, lone-pair angle {lp_angle:.1f}")

    # Grover
    e1 = sp.Matrix([1, 0, 0, 0])
    unif = sp.ones(4, 1) / 2
    check("D7  R is Grover's diffusion: (R J) uniform = marked corner at N = 4; Proof 31's return is its inverse",
          Rf * J * unif == e1 and Rf * e1 == sp.Matrix([-1, 1, 1, 1]) / 2 and J * Rf * e1 == unif)
    hits = []
    for N in range(2, 200):
        theta = math.asin(1 / math.sqrt(N))
        pr = math.sin(3 * theta) ** 2
        if abs(pr - 1) < 1e-12:
            hits.append(N)
    check("D8  one-step certainty sin^2(3 theta) = 1 with sin(theta) = 1/sqrt(N) holds only at N = 4 (N < 200)",
          hits == [4])

    # equal-coupling tetrahedron performs the read; the atom in the hybrid basis is that tetrahedron
    Jm = np.ones((4, 4))
    Rn = np.array(Rf, dtype=float)
    Uq = expm(-1j * (math.pi / 4) * (Jm - np.eye(4)))
    check("D9  a tetrahedron with equal links returns exp(-i(pi/4)(J-I)) = -e^{i pi/4} R",
          np.allclose(Uq, -np.exp(1j * math.pi / 4) * Rn))
    es, ep = -1.7, -0.6                                   # any s and p energies
    Hh = np.array(hyb, dtype=float)
    Hat = Hh @ np.diag([es, ep, ep, ep]) @ Hh.T
    target = ep * np.eye(4) + (es - ep) * np.ones((4, 4)) / 4
    tret = math.pi / abs(es - ep)
    Ut = expm(-1j * tret * Hat)
    phase = Ut[0, 1] / Rn[0, 1]
    check("D10 in the hybrid basis the s-p splitting is that coupling: links (e_s - e_p)/4, read at t = pi/|e_s - e_p|",
          np.allclose(Hat, target) and np.allclose(Ut, phase * Rn) and abs(abs(phase) - 1) < 1e-12)
    Udeg = expm(-1j * 3.7 * (Hh @ np.diag([ep] * 4) @ Hh.T))
    check("D11 with degenerate s and p (pure Coulomb) the hybrids are stationary: no read at any time",
          np.allclose(Udeg, np.exp(-1j * 3.7 * ep) * np.eye(4)))

    # Hurwitz units
    units = [tuple(sp.Integer(s) if i == k else sp.Integer(0) for i in range(4))
             for k in range(4) for s in (1, -1)]
    units += [tuple(half * s for s in signs) for signs in itertools.product((1, -1), repeat=4)]
    closed = all(qmul(a, b) in set(units) for a in units for b in units)
    check("D12 the 24 Hurwitz units close under multiplication (binary tetrahedral group)",
          len(set(units)) == 24 and closed)
    nperm = sum(is_signed_perm(Lmat(u)) for u in units[:8])
    nhad = sum(all(abs(v) == 1 for v in 2 * Lmat(u)) and (2 * Lmat(u)) * (2 * Lmat(u)).T == 4 * sp.eye(4)
               for u in units[8:])
    check("D13 left multiplication: 8 units are signed permutations, 16 are half a Hadamard matrix",
          nperm == 8 and nhad == 16)
    w = (half, half, half, half)
    Lw, Rw = Lmat(w), Rmat(qconj(w))
    Cw = Lw * Rw                                           # conjugation v -> w v w^-1
    ok = Lw ** 3 == -sp.eye(4) and Lw ** 6 == sp.eye(4) and Cw ** 3 == sp.eye(4) and Cw != sp.eye(4)
    ok &= Cw * sp.Matrix([0, 1, 0, 0]) == sp.Matrix([0, 0, 1, 0])     # i -> j
    ok &= Cw * sp.Matrix([0, 0, 1, 0]) == sp.Matrix([0, 0, 0, 1])     # j -> k
    ok &= Cw * sp.Matrix([1, 0, 0, 0]) == sp.Matrix([1, 0, 0, 0])
    check("D14 w = (1+i+j+k)/2: as a read it has order 6 (w^3 = -1); by conjugation it is the 3-turn i->j->k",
          ok)
    check("D15 that 3-turn is two commuting reads: C_w = L_w R_w^-1, both half-Hadamard",
          Lw * Rw == Rw * Lw and all(abs(v) == half for v in Rw))
    Sg = Lw.T * (H4 / 2)
    check("D16 Proof 31's read H_4/2 is L_w followed by a signed relabelling of the ports", is_signed_perm(Sg))
    # quotient by +-1 is A_4 = translations (Klein four) with the 3-turn; cosets of Q8 are cycled by w
    lip = set(units[:8])
    c1 = {qmul(w, u) for u in lip}
    c2 = {qmul(w, u) for u in c1}
    c3 = {qmul(w, u) for u in c2}
    par = lambda u: sum(1 for v in u if v < 0) % 2
    ok = c3 == lip and c1 | c2 == set(units[8:]) and not (c1 & c2) and len({par(u) for u in c1}) == 1 \
        and len({par(u) for u in c2}) == 1
    orders = Counter()
    seen = set()
    for u in units:
        key = frozenset([u, tuple(-v for v in u)])
        if key in seen:
            continue
        seen.add(key)
        g, n = u, 1
        while g not in ((1, 0, 0, 0), (-1, 0, 0, 0)):
            g, n = qmul(g, u), n + 1
        orders[n] += 1
    check("D17 w cycles the three cosets of the signed-permutation units (16-cells: axes, even, odd signs)", ok)
    check("D18 modulo sign the group has 12 elements of orders 1, 2 (x3), 3 (x8): the rotation group A_4",
          dict(orders) == {1: 1, 2: 3, 3: 8})

    # Hopf images and the Kustaanheimo-Stiefel square
    def hopf(u, n):
        return qmul(qmul(u, n), qconj(u))
    img_axis = {hopf(u, (0, 1, 0, 0)) for u in units}
    check("D19 Hopf map u i u^-1 sends the 24 units onto the 6 octahedron vertices, 4 units to each",
          len(img_axis) == 6 and all(sum(abs(v) for v in q_) == 1 for q_ in img_axis))
    diag = (0, 1, 1, 1)
    img_diag = {hopf(u, diag) for u in units}
    prods = {q_[1] * q_[2] * q_[3] for q_ in img_diag}
    check("D20 with the body diagonal as axis the same units give 4 cube corners: one tetrahedron",
          len(img_diag) == 4 and prods == {1} and all(q_[0] == 0 for q_ in img_diag))
    u = sp.symbols("u0:4", real=True)
    xk = qmul(qmul(u, (0, 1, 0, 0)), qconj(u))
    norm2 = sp.expand(sum(v ** 2 for v in xk))
    check("D21 Kustaanheimo-Stiefel square: |u i u*| = |u|^2 and L_u L_u^T = |u|^2 I",
          sp.expand(norm2 - sum(v ** 2 for v in u) ** 2) == 0
          and sp.expand(Lmat(u) * Lmat(u).T - sum(v ** 2 for v in u) * sp.eye(4)) == sp.zeros(4, 4))
    check("D22 at the uniform point u = (1,1,1,1) the Kustaanheimo-Stiefel matrix is a Hadamard matrix",
          Lmat((1, 1, 1, 1)) * Lmat((1, 1, 1, 1)).T == 4 * sp.eye(4)
          and all(abs(v) == 1 for v in Lmat((1, 1, 1, 1))))


# =============================================================================
# F. Completed blocks and Unsold's theorem
# =============================================================================

def section_F():
    section("F. Completed blocks and Unsold's theorem")
    X_, Y_, Z_ = sp.symbols("X Y Z", real=True)
    r2 = X_ ** 2 + Y_ ** 2 + Z_ ** 2
    shells = {
        1: [X_, Y_, Z_],
        2: [X_ * Y_, Y_ * Z_, X_ * Z_, (X_ ** 2 - Y_ ** 2) / 2, (2 * Z_ ** 2 - X_ ** 2 - Y_ ** 2) / (2 * sp.sqrt(3))],
        3: [X_ * Y_ * Z_, Z_ * (X_ ** 2 - Y_ ** 2) / 2, X_ * (Y_ ** 2 - Z_ ** 2) / 2, Y_ * (Z_ ** 2 - X_ ** 2) / 2,
            X_ * (2 * X_ ** 2 - 3 * Y_ ** 2 - 3 * Z_ ** 2) / (2 * sp.sqrt(15)),
            Y_ * (2 * Y_ ** 2 - 3 * X_ ** 2 - 3 * Z_ ** 2) / (2 * sp.sqrt(15)),
            Z_ * (2 * Z_ ** 2 - 3 * X_ ** 2 - 3 * Y_ ** 2) / (2 * sp.sqrt(15))],
    }
    ok = True
    for l, fs in shells.items():
        harmonic = all(sp.simplify(sum(sp.diff(f, v, 2) for v in (X_, Y_, Z_))) == 0 for f in fs)
        tot = sp.expand(sum(f ** 2 for f in fs))
        ratio = sp.simplify(tot / r2 ** l)
        ok &= harmonic and ratio.is_number
    check("F1  Unsold: the squares of a complete set of p, d or f harmonics sum to a function of r alone", ok)
    part = sp.expand(sum(f ** 2 for f in shells[1][:2]))
    check("F2  an incomplete subshell is not spherical (p_x^2 + p_y^2 depends on direction)",
          not sp.simplify(part / r2).is_number)

    H = walsh64()
    n = np.zeros(64, dtype=np.int64)
    n[16:32] = 1                                           # one completed first-digit block
    c = H @ n
    nonzero = {a for a in range(64) if c[a] != 0}
    check("F3  address analogue: a completed first-digit block has contrasts only on first-digit characters",
          nonzero <= {a for a in range(64) if a % 16 == 0} and c[0] == 16)
    n = np.zeros(64, dtype=np.int64)
    n[16:24] = 1                                           # half of that block, one binary sub-channel
    c = H @ n
    check("F4  half of a block along one binary digit is again blind below that digit (half-filled analogue)",
          {a for a in range(64) if c[a] != 0} <= {a for a in range(64) if a % 8 == 0})


# =============================================================================
# G. The Coulomb problem as an oscillator on V in closure-cycle time
# =============================================================================

def section_G():
    section("G. Coulomb shells as even levels of the 4D oscillator on V (closure-cycle time)")
    rho, r, E, Z, om, eps = sp.symbols("rho r E Z omega epsilon", real=True)
    l = sp.symbols("l", integer=True, nonnegative=True)
    Rr = sp.Function("R")
    # hydrogen radial operator on R(r), then r = rho^2 on f(rho) = R(rho^2)
    f = sp.Function("f")
    dR = sp.diff(f(rho), rho) / (2 * rho)                       # dR/dr
    d2R = sp.diff(dR, rho) / (2 * rho)                          # d2R/dr2
    hyd = d2R + (2 / rho ** 2) * dR + (2 * E + 2 * Z / rho ** 2 - l * (l + 1) / rho ** 4) * f(rho)
    Lang = 2 * l
    osc = sp.diff(f(rho), rho, 2) + (3 / rho) * sp.diff(f(rho), rho) \
        - Lang * (Lang + 2) / rho ** 2 * f(rho) - om ** 2 * rho ** 2 * f(rho) + 2 * eps * f(rho)
    resid = sp.simplify(4 * rho ** 2 * hyd - osc.subs({om ** 2: -8 * E, eps: 4 * Z}))
    check("G1  r = rho^2 turns the Coulomb radial equation into the 4D oscillator's with L = 2l, "
          "omega^2 = -8E, energy 4Z", resid == 0)
    n = sp.symbols("n", positive=True, integer=True)
    N = 2 * (n - 1)
    om_n = sp.solve(sp.Eq(om * (N + 2), 4 * Z), om)[0]
    check("G2  oscillator levels omega(N+2) = 4Z at N = 2(n-1) give E_n = -Z^2/(2n^2), clock omega_n = 2Z/n",
          sp.simplify(-om_n ** 2 / 8 + Z ** 2 / (2 * n ** 2)) == 0 and sp.simplify(om_n - 2 * Z / n) == 0)
    Zp = sp.symbols("Z", positive=True)
    ground = sp.exp(-Zp * rho ** 2)                             # e^{-Zr} at r = rho^2
    osc0 = (sp.diff(ground, rho, 2) + (3 / rho) * sp.diff(ground, rho)
            - (2 * Zp) ** 2 * rho ** 2 * ground + 2 * (4 * Zp) * ground)
    check("G3  the 1s state e^(-Zr) is the oscillator's Gaussian ground state at omega = 2Z",
          sp.simplify(osc0) == 0)
    # Sundman time: with dt = r ds the Kepler radial motion is harmonic in s
    s_ = sp.symbols("s", real=True)
    a, ecc = sp.symbols("a e", positive=True)
    r_s = a * (1 - ecc * sp.cos(s_ / sp.sqrt(a)) )              # Z = 1 units: r(s), s = sqrt(a) * eccentric anomaly
    Eorb = -1 / (2 * a)
    lhs = sp.diff(r_s, s_, 2) - (2 * Eorb * r_s + 1)            # r'' = 2 E r + Z
    check("G4  in the time s with dt = r ds a Kepler orbit obeys r'' = 2E r + Z: harmonic about a, frequency sqrt(-2E)",
          sp.simplify(lhs) == 0)
    # quarter period of an oscillator is a Fourier transform: Hermite functions are eigenvectors, (-i)^n
    xx, kk = sp.symbols("x k", real=True)
    ok = True
    for nn in range(4):
        psi = sp.hermite(nn, xx) * sp.exp(-xx ** 2 / 2)
        ft = sp.integrate(psi * sp.exp(-sp.I * kk * xx), (xx, -sp.oo, sp.oo)) / sp.sqrt(2 * sp.pi)
        ok &= sp.simplify(ft - (-sp.I) ** nn * psi.subs(xx, kk)) == 0
    check("G5  a quarter period is a Fourier transform: level N returns with (-i)^N, so Coulomb shell n with (-1)^(n-1)",
          ok and all((-sp.I) ** (2 * (m - 1)) == (-1) ** (m - 1) for m in range(1, 6)))


# =============================================================================
# H. Which law acts inside an atom
# =============================================================================

def section_H():
    section("H. The pointwise law inside an atom breaks the Rydberg scaling")
    # atomic units, a_0v = 1 (the Coulomb acceleration at the Bohr radius for Z = 1).
    # circular orbits with L = v r = n and v^2/r = g_t, g_s = Z/r^2:
    #   Coulomb (drainless):        v = Z/n
    #   spherical field equation:   v^4 = Z (v^3/n + 1)
    def v_law(n, Zc=1.0):
        return brentq(lambda v: v ** 4 - Zc * (v ** 3 / n + 1.0), 1e-9, 10 * Zc + 10)

    xs, v, n_ = sp.symbols("x v n", positive=True)
    gs = xs ** 2 / (1 + xs)                                 # g_s = g_t^2/(1 + g_t)
    r_ = n_ / v
    lhs = sp.simplify((gs.subs(xs, v ** 2 / r_) - 1 / r_ ** 2) * n_ * (n_ + v ** 3))
    check("H1  spherical field equation + L = n gives v^4 = Z(v^3/n + 1) (Z = 1 shown)",
          sp.simplify(lhs - v ** 2 * (v ** 4 - v ** 3 / n_ - 1)) == 0)
    v1 = v_law(1)
    check("H2  ground state under the pointwise law: v = 1.380 instead of 1 (in units of alpha c)",
          abs(v1 ** 4 - v1 ** 3 - 1) < 1e-9 and abs(v1 - 1.3803) < 1e-3, f"v_1 = {v1:.4f}")
    vs = [v_law(n) for n in (10, 100, 1000)]
    check("H3  orbital speed has a floor Z^(1/4): v_n = 1.026, 1.003, 1.000 at n = 10, 100, 1000 (Coulomb: 1/n)",
          all(v_ > 1.0 for v_ in vs) and abs(vs[-1] - 1.0) < 1e-3, " ".join(f"{v_:.4f}" for v_ in vs))
    # orbital frequency v/r = v^2/n: scaling exponent between n = 100 and n = 1000
    f = lambda n: v_law(n) ** 2 / n
    slope = (math.log(f(1000)) - math.log(f(100))) / math.log(10)
    check("H4  orbital frequency then falls as n^-1, not the n^-3 of the Rydberg series",
          abs(slope + 1) < 0.01, f"exponent {slope:+.3f}")
    print("       Reading: the Rydberg formula is observed for n in the hundreds, so the nucleus's own")
    print("       field cannot go through mu. The atom is drainless (llms.txt Rule 16): Coulomb unmodified.")


def main():
    section_A()
    section_B()
    section_C()
    section_D()
    section_F()
    section_G()
    section_H()
    n_ok, n = sum(CHECKS), len(CHECKS)
    print("\n" + "=" * 78)
    print(f"  {n_ok}/{n} checks passed")
    print("=" * 78)
    return 0 if n_ok == n else 1


if __name__ == "__main__":
    sys.exit(main())
