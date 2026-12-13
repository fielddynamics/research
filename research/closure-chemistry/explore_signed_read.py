#!/usr/bin/env python3
"""
Closure chemistry, round 3: the signed read, its Hodge dual and what they are
==============================================================================

Exploratory checks [E] continuing explore_race_bond_ring.py (sections I-N).
Section N rebuilt the exact part of the 13 December 2026 geometric study.
A follow-on note of the same date makes further claims about its operator
K_ab = T_{w_x w_y w_z}. This script tests those claims one by one, corrects
three of them, and then asks what the objects are in terms of the proofs and
of standard chemistry.

    python3 -B explore_signed_read.py

Sections
  O  The note's operator claims: the Hodge dual, the Kronecker forms, the
     u(2) algebra, the shell supports, the quadratic profiles, the flows.
  P  The note's invariant claims, and its question about the constitutive
     law: L^p shapes, the sextic invariant, and what F does.
  Q  What the tensor is on the 64-address register: the sign vector of S4,
     the witness of Proof 23's obstruction, an invariant contrast of
     Proof 26's read, and a function on the 21 points of PG(2,4).
  R  What the operators are in chemistry: orbital angular momentum about the
     trigonal axis, the T-P equivalence, the ring current, the pairing
     theorem of alternant systems, and p-d mixing as a chamber share
     (the Walsh proof's mixing when the chambers differ).
The identities are exact. The readings are labelled in the README.
"""
import itertools
import math
import sys
from collections import Counter

import numpy as np
import sympy as sp
from scipy.linalg import expm
from scipy.optimize import brentq, minimize_scalar
from sympy.physics.wigner import gaunt

CHECKS = []
S3 = math.sqrt(3)


def check(label, ok, detail=""):
    CHECKS.append(bool(ok))
    tag = "PASS" if ok else "FAIL"
    print(f"  [{tag}] {label}" + (f"   {detail}" if detail else ""))


def section(title):
    print("\n" + "=" * 78 + f"\n  {title}\n" + "=" * 78)


def perm_sign(p):
    s = 1
    for a in range(len(p)):
        for b in range(a + 1, len(p)):
            if p[a] > p[b]:
                s = -s
    return s


# ----------------------------------------------------------------------------
# Shared objects, defined exactly as in section N
# ----------------------------------------------------------------------------
VX = list(itertools.product([0, 1], repeat=3))            # cube corners as bit triples
IDX = {v: i for i, v in enumerate(VX)}
ROWS = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])   # the four tetrahedral rows
T = np.zeros((4, 4, 4))
for _i, _j, _k in itertools.product(range(4), repeat=3):
    T[_i, _j, _k] = round(np.linalg.det(ROWS[[_i, _j, _k]])) / 8
K = np.zeros((8, 8))
for _p in VX:
    for _q in VX:
        K[IDX[_p], IDX[_q]] = T[2 * _p[0] + _q[0], 2 * _p[1] + _q[1], 2 * _p[2] + _q[2]]
X = np.array([[(-1) ** p[i] for i in range(3)] for p in VX])           # grade-1 Walsh columns x, y, z
D = np.diag([(-1) ** sum(p) for p in VX])                              # chamber parity xyz
Y = D @ X                                                              # grade-2 columns yz, xz, xy
NC = np.array([[0, -1, 1], [1, 0, -1], [-1, 1, 0]])                    # v -> (1,1,1) x v
KT = D @ K @ D                                                         # the Hodge dual of K
INV = np.zeros((8, 8))                                                 # antipode a -> 1 - a
for _p in VX:
    INV[IDX[_p], IDX[tuple(1 - a for a in _p)]] = 1
TURN = np.zeros((8, 8))                                                # three-turn x -> y -> z
for _p in VX:
    TURN[IDX[(_p[2], _p[0], _p[1])], IDX[_p]] = 1
ADJ = np.array([[1.0 if sum(a != b for a, b in zip(p, q)) == 1 else 0.0 for q in VX] for p in VX])
XOR = lambda p, q: tuple(a ^ b for a, b in zip(p, q))


def radius2(p, q):
    d = [q[i] - p[i] for i in range(3)]
    u, v = d[0] - d[2], d[1] - d[2]
    return u * u - u * v + v * v


def support(M):
    """Squared weight of M by (projected radius^2, same chamber?)."""
    c = Counter()
    for p in VX:
        for q in VX:
            m = M[IDX[p], IDX[q]]
            if abs(m) > 1e-12:
                c[(radius2(p, q), sum(p) % 2 == sum(q) % 2)] += m * m
    tot = sum(c.values())
    return {k: round(v / tot, 9) for k, v in c.items()}


def ring_order():
    e1, e2 = np.array([1, -1, 0]) / math.sqrt(2), np.array([1, 1, -2]) / math.sqrt(6)
    return sorted((i for i, p in enumerate(VX) if sum(p) in (1, 2)),
                  key=lambda i: math.atan2((np.array(VX[i]) - 0.5) @ e2, (np.array(VX[i]) - 0.5) @ e1))


# ----------------------------------------------------------------------------
def section_O():
    section("O. THE NOTE'S OPERATOR CLAIMS")
    walsh = {(): np.ones(8)}
    for s in ((0,), (1,), (2,), (0, 1), (0, 2), (1, 2), (0, 1, 2)):
        walsh[s] = np.prod(X[:, list(s)], axis=1)
    hodge = all(np.array_equal(D @ walsh[s], walsh[tuple(sorted(set(range(3)) - set(s)))]) for s in walsh)
    check("O1  K = Y N Y^T/8 with Y = D X; its dual D K D = X N X^T/8; D sends Walsh grade k to grade 3 - k",
          np.allclose(K, Y @ NC @ Y.T / 8) and np.allclose(KT, X @ NC @ X.T / 8) and hodge,
          "confirmed: K lives on the bivector triple, its dual on the vector triple")

    axial = [IDX[(0, 0, 0)], IDX[(1, 1, 1)]]
    check("O2  K X = 0, K~ Y = 0; K is even and K~ odd under the antipode; the two axial corners have zero rows",
          np.allclose(K @ X, 0) and np.allclose(KT @ Y, 0)
          and np.allclose(K @ INV, K) and np.allclose(INV @ K, K)
          and np.allclose(KT @ INV, -KT) and np.allclose(INV @ KT, -KT)
          and np.allclose(K[axial], 0) and np.allclose(KT[axial], 0), "confirmed")

    tm = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    order = [IDX[p] for p in tm] + [IDX[tuple(1 - a for a in p)] for p in tm]
    pp, pm = np.array([[1, 1], [1, 1]]) / 2, np.array([[1, -1], [-1, 1]]) / 2
    check("O3  in chamber order K = Pi_+ (x) N and K~ = Pi_- (x) N, so K K~ = K~ K = 0",
          np.allclose(K[np.ix_(order, order)], np.kron(pp, NC))
          and np.allclose(KT[np.ix_(order, order)], np.kron(pm, NC))
          and np.allclose(K @ KT, 0) and np.allclose(KT @ K, 0), "confirmed")

    ring = ring_order()
    C = np.zeros((6, 6))
    for k in range(6):
        C[(k + 1) % 6, k] = 1
    Kr, Ktr = K[np.ix_(ring, ring)], KT[np.ix_(ring, ring)]
    check("O4  K + K~ joins corners of one chamber at radius sqrt 3 only; K - K~ joins the two chambers at radius 1 only",
          support(K + KT) == {(3, True): 1.0} and support(K - KT) == {(1, False): 1.0}
          and np.allclose(Kr - Ktr, -(C - C.T)) and np.allclose(Kr + Ktr, C @ C - C.T @ C.T),
          "on the ring: K - K~ = -(C - C^-1), K + K~ = C^2 - C^-2")

    Z, T1, T2 = (K + KT) / S3, (K - KT) / (2 * S3), D @ (K + KT) / (2 * S3)
    Ptr = -(Z @ Z)
    T3 = D @ INV @ Ptr / 2
    com = lambda a, b: a @ b - b @ a
    check("O5  with Z, T1, T2, T3 as the note defines them: [T1,T2] = T3, [T2,T3] = T1, [T3,T1] = T2, and Z is central",
          np.allclose(com(T1, T2), T3) and np.allclose(com(T2, T3), T1) and np.allclose(com(T3, T1), T2)
          and all(np.allclose(com(Z, t), 0) for t in (T1, T2, T3))
          and np.allclose(Ptr @ Ptr, Ptr) and round(np.trace(Ptr)) == 4
          and np.allclose(T1 @ T1 + T2 @ T2 + T3 @ T3, -0.75 * Ptr),
          "confirmed: u(2) on a 4-dimensional space; Casimir -3/4")

    s3 = support(T3)
    check("O6  CORRECTION: T3 is not confined to radius 2; one third of its squared weight is on radius 1",
          support(Z) == {(3, True): 1.0} and support(T1) == {(1, False): 1.0} and support(T2) == {(3, True): 1.0}
          and abs(s3[(4, False)] - 2 / 3) < 1e-9 and abs(s3[(1, False)] - 1 / 3) < 1e-9,
          "the generators do not map one-to-one onto the three shells")

    by_d, by_dP, by_dA = Counter(), Counter(), {}
    for p in VX:
        for q in VX:
            dv = tuple(q[i] - p[i] for i in range(3))
            by_d[dv] += K[IDX[p], IDX[q]]
            by_dP[dv] += (-1) ** sum(p) * K[IDX[p], IDX[q]]
            by_dA[dv] = by_dA.get(dv, np.zeros(3)) + X[IDX[p]] * K[IDX[p], IDX[q]]
    face = [dv for dv in by_d if sum(1 for c in dv if c == 0) == 1]
    edge = [dv for dv in by_d if sum(1 for c in dv if c == 0) == 2]
    nz = lambda dv: [c for c in dv if c != 0]
    check("O7  linear sums by displacement: plain sums vanish; parity-weighted sums live on the six face diagonals d_i = -d_j",
          all(abs(v) < 1e-12 for v in by_d.values())
          and all(abs(by_dP[dv]) < 1e-12 for dv in by_dP if dv not in face)
          and all(abs(by_dP[dv]) < 1e-12 for dv in face if nz(dv)[0] == nz(dv)[1])
          and all(abs(abs(by_dP[dv]) - 1) < 1e-12 for dv in face if nz(dv)[0] == -nz(dv)[1])
          and all(abs(by_dA[dv].sum()) < 1e-12 and np.linalg.norm(by_dA[dv]) > 0.5 for dv in edge)
          and all(K[IDX[p], IDX[tuple(1 - a for a in p)]] == 0 for p in VX),
          "confirmed; vector-weighted edge sums are transverse; antipodal entries of K are zero")

    def profile(M):
        c = Counter()
        for p in VX:
            for q in VX:
                dv = [q[i] - p[i] for i in range(3)]
                c[(dv[0] - dv[2], dv[1] - dv[2])] += M[IDX[p], IDX[q]]
        out = {}
        for (u, v), val in c.items():
            out.setdefault(u * u - u * v + v * v, set()).add(round(val, 9))
        return out
    check("O8  quadratic profiles per site: K^2 gives -6, +1, +1, -1 and K~^2 gives -6, -1, +1, +1 at radii 0, 1, sqrt 3, 2",
          profile(K @ K) == {0: {-6.0}, 1: {1.0}, 3: {1.0}, 4: {-1.0}}
          and profile(KT @ KT) == {0: {-6.0}, 1: {-1.0}, 3: {1.0}, 4: {1.0}}, "confirmed")

    M = Kr - Ktr
    check("O9  CORRECTION: (K - K~)^2 = (K + K~)^2 = K^2 + K~^2 is the ring's second difference at double step",
          np.allclose(M @ M, C @ C + C.T @ C.T - 2 * np.eye(6))
          and np.allclose((K - KT) @ (K - KT), (K + KT) @ (K + KT)),
          "an angular operator on six corners shown by displacement, not a radial Laplacian on the 19 sites")

    th = 0.37
    rod = lambda A: np.eye(8) + math.sin(S3 * th) / S3 * A + (1 - math.cos(S3 * th)) / 3 * A @ A
    check("O10 both flows close in Rodrigues form and commute; exp[(2 pi/3 sqrt 3)(K + K~)] is the three-turn of the cube",
          np.allclose(expm(th * K), rod(K)) and np.allclose(expm(th * KT), rod(KT))
          and np.allclose(expm(th * K) @ expm(0.9 * KT), expm(0.9 * KT) @ expm(th * K))
          and np.allclose(expm(2 * math.pi / (3 * S3) * (K + KT)), TURN),
          "so K + K~ = (3 sqrt 3/2 pi) log(three-turn); the note's angle 2 pi/3 is in the Z normalisation")

    E = expm(math.pi / (2 * S3) * (K - KT))
    inv4 = np.array([np.ones(8), X.sum(axis=1), Y.sum(axis=1), np.diag(D)]).T
    check("O11 CORRECTION: the flow of K - K~ at a quarter turn is not a swap of the two chambers' corners",
          np.allclose(E, np.eye(8) - Ptr + (K - KT) / S3) and np.allclose(E @ inv4, inv4)
          and not np.allclose(np.sort(np.abs(E).ravel()), np.sort(np.eye(8).ravel()))
          and all(not np.allclose(np.abs(expm(t * (K - KT))).round(9) % 1, 0) for t in np.linspace(0.05, 3.6, 300)
                  if abs(math.sin(S3 * t)) > 1e-3),
          "it fixes the four turn-invariant functions and is a swap times a quarter turn on the rest; never a permutation")


# ----------------------------------------------------------------------------
def section_P():
    section("P. THE NOTE'S INVARIANT CLAIMS AND THE CONSTITUTIVE LAW")
    main = np.array([0, 3, -3]) / math.sqrt(6)      # N r on a main ray, |r| = 1
    mid = np.array([1, 1, -2]) / math.sqrt(2)       # N r on an intermediate ray, |r| = 1
    lp = lambda w, p: (np.abs(w) ** p).sum() ** (1 / p)
    rmid = lambda p: 2 * lp(main, p) / lp(mid, p)
    formula = lambda p: 2 * S3 / (1 + 2 ** (p - 1)) ** (1 / p)
    check("P1  L^p norm of the circulation N r, pinned at 2 on the main rays: r_mid(p) = 2 sqrt 3/(1 + 2^(p-1))^(1/p)",
          all(abs(rmid(p) - formula(p)) < 1e-12 for p in (1, 1.5, 2, 3, 4, 6, 9, 40))
          and abs(formula(2) - 2) < 1e-12 and abs(formula(4) - 2) < 1e-12
          and abs(formula(6) - 2 * S3 / 33 ** (1 / 6)) < 1e-12 and abs(formula(400) - S3) < 1e-2,
          "confirmed: circle at p = 2 and 4, 1.934 at p = 6, sqrt 3 as p grows")
    check("P2  ADDITION: the family is not monotone: p = 1 also gives the flat hexagon, and p = 3 pushes outward",
          abs(formula(1) - S3) < 1e-12 and formula(3) > 2 and abs(formula(3) - 2 * S3 / 5 ** (1 / 3)) < 1e-12
          and all(formula(p) < 2 for p in (1.2, 1.9, 4.1, 8)) and all(formula(p) > 2 for p in (2.1, 3, 3.9)),
          f"r_mid = sqrt 3, 2, {formula(3):.4f}, 2 at p = 1, 2, 3, 4")

    x, y, z = sp.symbols("x y z", real=True)
    i3, it, r2 = x * y * z, (x - y) * (y - z) * (z - x), x * x + y * y + z * z
    on_plane = lambda e: sp.expand(e.subs(z, -x - y))
    check("P3  on x + y + z = 0: sum x^4 = (sum x^2)^2/2, and (x-y)^2(y-z)^2(z-x)^2 + 27 (xyz)^2 = r^6/2",
          on_plane(x ** 4 + y ** 4 + z ** 4 - r2 ** 2 / 2) == 0 and on_plane(it ** 2 + 27 * i3 ** 2 - r2 ** 3 / 2) == 0,
          "confirmed: Newton's identities and the discriminant of the depressed cubic")

    t = sp.symbols("t")

    def molien(n):
        tot = sum(1 / (1 - 2 * sp.cos(2 * sp.pi * k / n) * t + t * t) + 1 / (1 - t * t) for k in range(n)) / (2 * n)
        return sp.simplify(tot)
    check("P4  Molien series: the hexagon's invariants are generated in degrees 2 and 6; one chamber triangle's in 2 and 3",
          sp.simplify(molien(6) - 1 / ((1 - t ** 2) * (1 - t ** 6))) == 0
          and sp.simplify(molien(3) - 1 / ((1 - t ** 2) * (1 - t ** 3))) == 0,
          "standard invariant theory: no sixfold anisotropy below degree six")

    lam = 74 / 27
    r_sext = lambda a: 2 * (1 + lam / 2 * math.sin(3 * a) ** 2) ** (-1 / 6)
    r_hex = lambda a: S3 / math.cos((a % (math.pi / 3)) - math.pi / 6)
    grid = np.linspace(0, math.pi / 3, 6001)
    dev = np.array([r_sext(a) / r_hex(a) - 1 for a in grid])
    check("P5  CORRECTION: r^6 + (74/27) I~^2 = 64 meets the hexagon at its 12 marked points only; it is not the flat hexagon",
          abs(r_sext(0) - 2) < 1e-12 and abs(r_sext(math.pi / 6) - S3) < 1e-12
          and abs(dev.max() - 0.0348) < 2e-4 and abs(math.degrees(grid[dev.argmax()]) - 7.74) < 0.05,
          f"it bulges outside the straight side by up to {100 * dev.max():.2f}% at {math.degrees(grid[dev.argmax()]):.2f} degrees")

    def F(yy):                                            # the kinetic function, stable at small argument
        u = math.sqrt(yy)
        if u < 1e-2:
            return 2 * sum((-1) ** (k + 1) * u ** k / k for k in range(3, 12))
        return yy - 2 * u + 2 * math.log1p(u)
    check("P6  the SST's F depends on |grad Phi| alone: equal on a main and an intermediate ray at every strength",
          abs(main @ main - mid @ mid) < 1e-12
          and all(math.isclose(F((s * main) @ (s * main)), F((s * mid) @ (s * mid)), rel_tol=1e-9)
                  for s in (1e-3, 0.1, 1, 7, 300)),
          "the action is isotropic: it has no term that could carry a lattice anisotropy of any degree")

    def ratio(level):
        f = lambda u, w: math.log(sum(F((10 ** u * wi) ** 2) for wi in w if wi != 0) / level)
        return 10 ** (brentq(f, -8, 8, args=(mid,), xtol=1e-14) - brentq(f, -8, 8, args=(main,), xtol=1e-14))
    levels = np.logspace(-9, 7, 65)
    rat = np.array([ratio(L) for L in levels])
    best = minimize_scalar(lambda u: -ratio(10 ** u), bounds=(-3, 3), method="bounded")
    deep = S3 / 5 ** (1 / 3)
    check("P7  NEGATIVE: applying F to each circulation channel separately bulges the intermediate rays outward, never inward",
          (rat > 1).all() and abs(rat[0] - deep) < 1e-4 and abs(rat[-1] - 1) < 1e-4
          and abs(-best.fun - 1.0170) < 2e-4,
          f"ratio r_mid/r_main from {deep:.5f} (deep field) through {-best.fun:.5f} to 1; the flat hexagon needs 0.86603")

    def couples(l1, k, l2, qs):
        return any(gaunt(l1, k, l2, a, q, b) != 0 for a in range(-l1, l1 + 1) for b in range(-l2, l2 + 1) for q in qs)
    check("P8  selection rules: a sixfold in-plane term acts only for l >= 3; the cubic quartic for l >= 2; xyz joins p to d",
          not couples(1, 6, 1, (6, -6)) and not couples(2, 6, 2, (6, -6)) and couples(3, 6, 3, (6, -6))
          and not couples(1, 4, 1, (0, 4, -4)) and couples(2, 4, 2, (0, 4, -4))
          and couples(1, 3, 2, (2, -2)) and not couples(1, 3, 1, (2, -2)) and not couples(2, 3, 2, (2, -2)),
          "standard crystal-field theory (Gaunt coefficients); xyz is Proof 29's first tetrahedral invariant")


# ----------------------------------------------------------------------------
def section_Q():
    section("Q. WHAT THE TENSOR IS ON THE 64-ADDRESS REGISTER")
    eps4 = np.zeros((4, 4, 4, 4))
    for p in itertools.permutations(range(4)):
        eps4[p] = perm_sign(p)
    distinct = [a for a in itertools.product(range(4), repeat=3) if len(set(a)) == 3]
    check("Q1  T_ijk = (1/2) sum_l eps_ijkl: nonzero exactly on the 24 addresses with three distinct labels",
          np.allclose(T, eps4.sum(axis=3) / 2) and all(abs(T[a]) == 0.5 for a in distinct)
          and np.count_nonzero(T) == 24)

    ADDR = list(itertools.product(range(4), repeat=3))
    ai = {a: i for i, a in enumerate(ADDR)}
    perms = list(itertools.permutations(range(4)))

    def pmat(p):
        M = np.zeros((64, 64))
        for a in ADDR:
            M[ai[tuple(p[c] for c in a)], ai[a]] = 1
        return M
    proj = sum(perm_sign(p) * pmat(p) for p in perms) / 24
    tv = T.reshape(64)
    check("Q2  under S4 acting on all three labels at once, the sign representation occurs once on the 64 addresses: T spans it",
          round(np.trace(proj)) == 1 and np.allclose(proj @ tv, tv),
          "T is the one function on the register that changes sign under every transposition of labels")

    point = lambda a: (-1) ** ((a[1] == a[0]) + (a[2] == a[0]))
    pos = [ai[a] for a in ADDR if point(a) == 1]
    neg = [ai[a] for a in ADDR if point(a) == -1]
    chi = lambda p: sum(p[i] == i for i in range(4))
    chi2 = lambda p: chi(tuple(p[p[i]] for i in range(4)))
    m_sym = sum(perm_sign(p) * chi(p) * (chi(p) ** 2 + chi2(p)) / 2 for p in perms) / 24
    m_ant = sum(perm_sign(p) * chi(p) * (chi(p) ** 2 - chi2(p)) / 2 for p in perms) / 24
    check("Q3  the sign vector sits in Proof 23's pointing-positive 40, but in the connection's torsion 24: it is the obstruction",
          len(pos) == 40 and len(neg) == 24 and all(point(a) == 1 for a in distinct)
          and round(np.trace(proj[np.ix_(pos, pos)])) == 1 and round(np.trace(proj[np.ix_(neg, neg)])) == 0
          and (m_sym, m_ant) == (0, 1),
          "sign multiplicities (1, 0) against (0, 1): an explicit witness for Proof 23, Theorem 5")
    check("Q4  read directly as a connection slot (i; jk), T is totally antisymmetric: the torsion proof's sign vector",
          np.allclose(T, -np.transpose(T, (0, 2, 1))) and np.allclose(T, -np.transpose(T, (1, 0, 2)))
          and np.allclose(T, np.transpose(T, (1, 2, 0))),
          "axial torsion with axial vector (1,1,1,1); that direct labelling is not Proof 23's dictionary")

    rot = (0, 2, 3, 1)                                   # Proof 26's label rotation
    rmat = np.zeros((64, 64))
    for a in ADDR:
        rmat[ai[tuple(rot[c] for c in a)], ai[a]] = 1
    avg = (np.eye(64) + rmat + rmat @ rmat) / 3
    last = np.kron(np.eye(16), np.eye(4) - np.ones((4, 4)) / 4)   # mean-zero in the last digit
    grade3 = avg @ last
    Hn = np.hstack([np.ones((4, 1)), ROWS])
    read = np.einsum("ia,jb,kc,ijk->abc", Hn, Hn, Hn, T) / 8
    eps3 = np.zeros((4, 4, 4))
    for p in itertools.permutations((1, 2, 3)):
        eps3[p] = perm_sign(p)
    check("Q5  T is invariant under Proof 26's label rotation and has zero sum over every digit: it lies in the invariant grade 16",
          np.allclose(rmat @ tv, tv) and all(np.allclose(T.sum(axis=ax), 0) for ax in range(3))
          and np.allclose(avg @ last, last @ avg) and round(np.trace(grade3)) == 16 and np.allclose(grade3 @ tv, tv),
          "one of the 21 invariant contrasts, wholly in the top grade")
    check("Q6  the three-sweep Walsh read of T is the Levi-Civita symbol on the three non-constant frequencies",
          np.allclose(read, eps3), "six nonzero coefficients, each +1 or -1")

    same_map = all([2 * XOR(p, q)[i] + p[i] for i in range(3)] == [rot[2 * p[i] + q[i]] for i in range(3)]
                   for p in VX for q in VX)
    orbits = {frozenset([(p, q), (XOR(p, q), p), (q, XOR(p, q))]) for p in VX for q in VX}
    check("Q7  on cube-corner pairs Proof 26's rotation is (a, b) -> (a xor b, a), and K_ab = K_(a xor b, a)",
          same_map and all(abs(K[IDX[p], IDX[q]] - K[IDX[XOR(p, q)], IDX[p]]) < 1e-12 for p in VX for q in VX)
          and Counter(len(o) for o in orbits) == {3: 21, 1: 1},
          "K is a function on the 21 orbits, the points of PG(2,4), and vanishes at the fixed pair")

    live = [o for o in orbits if abs(K[IDX[next(iter(o))[0]], IDX[next(iter(o))[1]]]) > 0]
    lines = {frozenset([p, q, XOR(p, q)]) for o in live for (p, q) in o}
    on = Counter(v for line in lines for v in line)
    check("Q8  K is nonzero on 8 orbits: the four lines of the Fano plane that miss the axis point 111, in both orientations",
          len(live) == 8 and len(lines) == 4 and all((1, 1, 1) not in line and (0, 0, 0) not in line for line in lines)
          and len(on) == 6 and set(on.values()) == {2},
          "six points, four lines, two lines through each point (the Pasch configuration)")

    def mul(a, b):                                       # F8 = F2[t]/(t^3 + t^2 + 1)
        r = 0
        for i in range(3):
            if (b >> i) & 1:
                r ^= a << i
        for i in (4, 3):
            if (r >> i) & 1:
                r ^= 0b1101 << (i - 3)
        return r
    nb = [2, mul(2, 2), mul(mul(2, 2), mul(2, 2))]

    def coords(e):
        return next(c for c in VX if (c[0] * nb[0]) ^ (c[1] * nb[1]) ^ (c[2] * nb[2]) == e)
    frob = lambda e: mul(e, e)
    tr = lambda e: e ^ frob(e) ^ frob(frob(e))
    cube1 = lambda e: mul(mul(e, e), e) ^ mul(e, e) ^ 1
    cube2 = lambda e: mul(mul(e, e), e) ^ e ^ 1
    check("Q9  in a normal basis of F8 the three-turn is the Frobenius map and chamber parity is the field trace",
          all(coords(frob(e)) == (coords(e)[2], coords(e)[0], coords(e)[1]) for e in range(8))
          and all(tr(e) == sum(coords(e)) % 2 for e in range(8))
          and [[tr(mul(a, b)) for b in nb] for a in nb] == [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
          and sorted(sum(coords(e)) for e in range(8) if cube1(e) == 0) == [1, 1, 1]
          and sorted(sum(coords(e)) for e in range(8) if cube2(e) == 0) == [2, 2, 2],
          "the two chamber triangles are the roots of x^3+x^2+1 and x^3+x+1; pairs are F8^2, digits are F4^3")

    ringv = [v for v in VX if sum(v) in (1, 2)]
    ri = {v: i for i, v in enumerate(ringv)}
    phi = np.zeros((6, 6, 6))
    for p in ringv:
        for q in ringv:
            r = XOR(p, q)
            if r in ri:
                phi[ri[p], ri[q], ri[r]] = K[IDX[p], IDX[q]]
    eps6 = np.zeros((6,) * 6)
    for p in itertools.permutations(range(6)):
        eps6[p] = perm_sign(p)
    Kh = np.einsum("aijklm,bij,klm->ab", eps6, phi, phi)
    lam = np.trace(Kh @ Kh) / 6
    rows = []
    for a in range(6):
        for b in range(6):
            A = np.zeros((6, 6))
            A[a, b] = 1
            rows.append((np.einsum("ia,ajk->ijk", A, phi) + np.einsum("ja,iak->ijk", A, phi)
                         + np.einsum("ka,ija->ijk", A, phi)).reshape(-1))
    stab = 36 - np.linalg.matrix_rank(np.array(rows).T)
    anti = np.array([[1.0 if ringv[j] == tuple(1 - a for a in ringv[i]) else 0.0 for j in range(6)] for i in range(6)])
    check("Q10 as a 3-form on the six ring corners K has positive Hitchin invariant: the split type, not the complex type",
          np.allclose(phi, -np.transpose(phi, (1, 0, 2))) and np.allclose(phi, -np.transpose(phi, (0, 2, 1)))
          and lam > 0 and stab == 16 and np.allclose(Kh / math.sqrt(lam), anti),
          "stabiliser SL(3,R) x SL(3,R); its product structure is the antipode. K alone gives no complex structure")


# ----------------------------------------------------------------------------
def section_R():
    section("R. WHAT THE OPERATORS ARE IN CHEMISTRY")
    x, y, z = sp.symbols("x y z")
    xs = [x, y, z]
    mons = [sp.Integer(1), x, y, z, y * z, z * x, x * y, x * y * z]

    def L111(f):                                          # L.(1,1,1) = -i ((1,1,1) x r).grad
        c = sp.Matrix([1, 1, 1]).cross(sp.Matrix(xs))
        return sp.expand(-sp.I * sum(c[i] * sp.diff(f, xs[i]) for i in range(3)))

    def reduce(f):                                        # values on the corners: x^2 = y^2 = z^2 = 1
        out = 0
        for (a, b, c), co in sp.Poly(sp.expand(f), x, y, z).terms():
            out += co * x ** (a % 2) * y ** (b % 2) * z ** (c % 2)
        return sp.expand(out)
    ev = lambda f: np.array([complex(sp.sympify(f).subs({x: (-1) ** p[0], y: (-1) ** p[1], z: (-1) ** p[2]}))
                             for p in VX])
    B = np.array([ev(m) for m in mons]).T
    LB = np.array([ev(reduce(L111(m))) for m in mons]).T
    check("R1  on functions of the cube's corners, orbital angular momentum about the diagonal is L.(1,1,1) = -i (K - K~)",
          np.allclose(LB @ np.linalg.inv(B), -1j * (K - KT))
          and reduce(x ** 2 - y ** 2) == 0 and reduce(3 * z ** 2 - (x ** 2 + y ** 2 + z ** 2)) == 0,
          "the corners hold s, p, d(yz, zx, xy) and f(xyz); the e_g pair vanishes on them identically")

    A = sp.Matrix([[0, -1, 1], [1, 0, -1], [-1, 1, 0]])
    Lq = lambda Q: -sp.I * (A.T * Q + Q * A)              # L.(1,1,1) on the quadratic form x^T Q x

    def Qof(f):
        P = sp.Poly(f, x, y, z)
        return sp.Matrix(3, 3, lambda i, j: P.coeff_monomial(xs[i] * xs[j]) / (1 if i == j else 2))
    ip = lambda Q1, Q2: (Q1.H * Q2).trace()
    t2 = [Qof(y * z), Qof(z * x), Qof(x * y)]
    Mt = sp.Matrix(3, 3, lambda i, j: sp.simplify(ip(t2[i], Lq(t2[j])) / ip(t2[i], t2[i])))
    Mp = sp.Matrix(3, 3, lambda i, j: sp.Poly(L111(xs[j]), x, y, z).coeff_monomial(xs[i]))
    w = sp.exp(2 * sp.pi * sp.I / 3)
    ok = sp.simplify(Mt + Mp) == sp.zeros(3, 3)
    vals = []
    for s in (1, -1):
        c = [1, w ** s, w ** (2 * s)]
        Q = sum((c[i] * t2[i] for i in range(3)), sp.zeros(3, 3))
        v = sp.Matrix(c)
        vals.append((sp.nsimplify(sp.simplify(ip(Q, Lq(Q)) / ip(Q, Q) / sp.sqrt(3))),
                     sp.nsimplify(sp.simplify(ip(Q, Lq(Lq(Q))) / ip(Q, Q) / 3)),
                     sp.nsimplify(sp.simplify((v.H * Mp * v)[0] / (v.H * v)[0] / sp.sqrt(3)))))
    check("R2  the T-P equivalence: L projected on the d triple is minus L on the p triple under x <-> yz",
          ok and vals == [(-1, 3, 1), (1, 3, -1)],
          "in the full d shell the same state has <L> = -1 and <L^2> = 3: two thirds m = -2, one third m = +1")

    ring = ring_order()
    C = np.zeros((6, 6))
    for k in range(6):
        C[(k + 1) % 6, k] = 1
    M = (K - KT)[np.ix_(ring, ring)]
    har = lambda m: np.exp(2j * math.pi * m * np.arange(6) / 6)
    eig = {m: complex((har(m).conj() @ M @ har(m)) / 6) for m in range(-2, 4)}
    check("R3  K - K~ is the nearest-neighbour circulation of the six-ring, the ring-current operator of Hueckel theory",
          np.allclose(M, -(C - C.T)) and all(abs(eig[m] - eig[3 - m]) < 1e-12 for m in (1, 2))
          and abs(abs(eig[1]) - S3) < 1e-12 and abs(eig[0]) < 1e-12 and abs(eig[3]) < 1e-12
          and abs(eig[1] + eig[-1]) < 1e-12,
          "harmonics m = 1 and m = 2 carry the same current: m = 2 turns like m = -1 but circulates like m = +1")

    grades = np.array([0, 1, 1, 1, 2, 2, 2, 3])
    wal = np.array([np.ones(8), X[:, 0], X[:, 1], X[:, 2], Y[:, 0], Y[:, 1], Y[:, 2], np.diag(D)]).T
    check("R4  the pairing theorem: D A D = -A for the cube's hopping A; Walsh grade k has energy 3 - 2k and D pairs k with 3 - k",
          np.allclose(D @ ADJ @ D, -ADJ) and np.allclose(ADJ @ wal, wal * (3 - 2 * grades))
          and np.allclose(D @ (K - KT) + (K - KT) @ D, 0) and np.allclose(D @ (K + KT), (K + KT) @ D)
          and np.allclose(ADJ @ K, K @ ADJ) and np.allclose(ADJ @ KT, KT @ ADJ),
          "the two chambers are the starred and unstarred atoms of an alternant system (Coulson and Rushbrooke 1940)")

    cp = [i for i, p in enumerate(VX) if sum(p) % 2 == 0]
    cm = [i for i, p in enumerate(VX) if sum(p) % 2 == 1]
    Bm = ADJ[np.ix_(cp, cm)]
    G = 4 * np.eye(4) - np.ones((4, 4))
    check("R5  hopping between the chambers, squared, is the tetrahedral Gram matrix within one: B B^T = 9 I - 2 G",
          np.allclose(Bm @ Bm.T, 9 * np.eye(4) - 2 * G) and np.allclose(Bm.T @ Bm, 9 * np.eye(4) - 2 * G),
          "G = 4I - J is the common Gram of Proofs 24 and 25")

    om = D @ INV
    shares = []
    for th in (0, math.pi / 12, math.pi / 8, math.pi / 4):
        f = math.cos(th) * X[:, 0] + math.sin(th) * Y[:, 0]
        shares.append(abs(sum(f[i] ** 2 for i in cp) / (f @ f) - (1 + math.sin(2 * th)) / 2) < 1e-12)
    rot = expm(-(math.pi / 4) * om) @ X[:, 0]
    check("R6  mixing p with d: cos t |x> + sin t |yz> has chamber share (1 + sin 2t)/2, and D I generates the mixing",
          all(shares) and np.allclose(om @ om, -np.eye(8)) and np.allclose(om, -om.T)
          and np.allclose(rot, (X[:, 0] + Y[:, 0]) / math.sqrt(2))
          and np.allclose(rot[cm], 0),
          "at a quarter turn the state lives on one chamber: the sp3 = sd3 coincidence of check N13")

    ok, uniform = True, True
    for eps in (0.0, 0.3, 1.0, 4.0):
        Hm = ADJ + eps * D                                # chamber P = +1 raised by eps, P = -1 lowered
        ev_, vec = np.linalg.eigh(Hm)
        ok &= np.allclose(np.sort(ev_), np.sort([sg * math.sqrt((3 - 2 * k) ** 2 + eps * eps)
                                                 for k in (0, 1, 1, 1) for sg in (1, -1)]))
        low = vec[:, ev_ < -1e-9]
        occ = (low ** 2).sum(axis=1)                      # one electron per filled level
        want = sum(0.5 * (1 + eps / math.sqrt(lam * lam + eps * eps)) for lam in (3, 1, 1, 1)) / 4
        ok &= np.allclose(occ[cm], want) and np.allclose(occ[cp], 1 - want)
        if eps == 0.0:
            uniform = np.allclose(occ, 0.5)
    check("R7  with the chambers split by +-eps each Walsh pair (k, 3 - k) is a two-level bond: share (1 + eps/sqrt(lam^2 + eps^2))/2",
          ok and uniform,
          "lam = 3 - 2k; at eps = 0 every corner holds exactly 1/2 at half filling (Coulson-Rushbrooke): no contrast")


def main():
    section_O()
    section_P()
    section_Q()
    section_R()
    print("\n" + "=" * 78)
    print(f"  {sum(CHECKS)}/{len(CHECKS)} checks passed")
    print("=" * 78)
    return 0 if all(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
