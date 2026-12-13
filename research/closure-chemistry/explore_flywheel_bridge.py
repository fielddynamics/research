#!/usr/bin/env python3
"""
Closure chemistry, round 4: the flywheel read as a p shell
==========================================================

Exploratory checks [E] continuing explore_signed_read.py (sections O-R).
They ask how the Hadamard flywheel material (Stage VII, Proofs 24, 25 and 31,
the collective engine and the mobile-shell study) meets the chemistry
register of sections Q and R. Nothing in those packages is changed; their
objects are rebuilt here from their published definitions.

    python3 -B explore_flywheel_bridge.py

Sections
  S  The signed read is the flywheel's cycle frame, and the flywheel's
     chirality is the orbital angular momentum of a p state.
  T  Polar and axial frames: the cut frame is T2, the cycle frame is T1,
     and an equivariant map between them exists only without improper
     symmetry (the group condition for optical rotation).
  U  Perfect transfer to the antipode on the cube's edges, and the exact
     bound a chamber split puts on it (to set beside Proof 31).
  V  Spin-orbit coupling on the corner register (plan task S1).
The identities are exact. The readings are labelled in the README.
"""
import itertools
import math

import numpy as np
import sympy as sp
from scipy.linalg import expm

CHECKS = []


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


def levi(*idx):
    """Levi-Civita symbol on distinct-or-not integer labels."""
    if len(set(idx)) < len(idx):
        return 0
    return perm_sign(list(idx))


# ----------------------------------------------------------------------------
# Shared objects (as in sections N-R and in Proofs 24-25)
# ----------------------------------------------------------------------------
ROWS = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])   # s_0..s_3
M = ROWS.T.astype(float)                                              # 3x4 spatial frame, M^T M = G
G = 4 * np.eye(4) - np.ones((4, 4))
T = np.zeros((4, 4, 4))
for _i, _j, _k in itertools.product(range(4), repeat=3):
    T[_i, _j, _k] = round(np.linalg.det(ROWS[[_i, _j, _k]])) / 8
EDGES = list(itertools.combinations(range(4), 2))                    # 01,02,03,12,13,23
OPAIRS = [(i, j) for i in range(4) for j in range(4) if i != j]      # 12 ordered pairs
B = np.zeros((4, 6))
for e, (i, j) in enumerate(EDGES):
    B[i, e], B[j, e] = -1, 1
VX = list(itertools.product([0, 1], repeat=3))
IDX = {v: n for n, v in enumerate(VX)}
SIGNS = np.array([[(-1) ** b for b in v] for v in VX])               # corner sign vectors
PAR = np.array([np.prod(s) for s in SIGNS])                          # chamber parity xyz
ADJ = np.array([[1 if sum(a != b for a, b in zip(u, v)) == 1 else 0 for v in VX] for u in VX])
INV = np.array([[1 if all(a != b for a, b in zip(u, v)) else 0 for v in VX] for u in VX])
K = np.zeros((8, 8))
for _p in VX:
    for _q in VX:
        K[IDX[_p], IDX[_q]] = T[2 * _p[0] + _q[0], 2 * _p[1] + _q[1], 2 * _p[2] + _q[2]]
KT = np.diag(PAR) @ K @ np.diag(PAR)
LCOMP = [np.array([[-1j * levi(k, a, b) for b in range(3)] for a in range(3)]) for k in range(3)]


def chirality(z):
    """Stage VII's C = -i conj(z) x z."""
    return (-1j * np.cross(np.conj(z), z)).real


def td_matrix(p):
    """Orthogonal O with O s_i = s_p(i)."""
    return ROWS[list(p)].T @ ROWS / 4


# ============================================================================
def section_S():
    section("S. The signed read is the flywheel's cycle frame; C is <L> of a p state")

    # S1: T on unordered pairs is the oriented cycle frame of Proofs 24-25
    Dt = np.array([[2 * T[i, j, m] for m in range(4)] for (i, j) in EDGES])
    eps_ok = all(Dt[e, m] == (levi(i, j, m, [l for l in range(4) if l not in (i, j, m)][0])
                              if m not in (i, j) else 0)
                 for e, (i, j) in enumerate(EDGES) for m in range(4))
    Dbr = np.zeros((6, 4))                      # geometry-bridge convention
    for om in range(4):
        a, b, c = [l for l in range(4) if l != om]
        for (u, v), sgn in (((b, c), 1), ((a, c), -1), ((a, b), 1)):
            Dbr[EDGES.index((u, v)), om] = (-1) ** om * sgn
    col_sign = [int(round(Dt[:, m] @ Dbr[:, m] / 3)) for m in range(4)]
    check("S1 2T on the six edges equals the Levi-Civita symbol eps_ijml",
          eps_ok)
    check("S1 it is a cycle frame: (2T)^T(2T) = G = 4I - J and B(2T) = 0",
          np.allclose(Dt.T @ Dt, G) and np.allclose(B @ Dt, 0))
    check("S1 it equals the geometry bridge's oriented boundaries d_m, (-1)^m times each triangle",
          col_sign == [1, 1, 1, 1] and np.allclose(Dt, Dbr),
          "entry for entry, with no sign change")

    # S2: on the twelve ordered core bonds it is the collective engine's D
    D12 = np.zeros((12, 4))
    for r, (i, j) in enumerate(OPAIRS):
        k, l = [m for m in range(4) if m not in (i, j)]
        cr = np.cross(ROWS[i], ROWS[j])
        e = int(round(cr @ (ROWS[k] - ROWS[l]) / 8))
        assert np.allclose(cr, e * (ROWS[k] - ROWS[l]))
        D12[r, k], D12[r, l] = e, -e
    D2T = np.array([[2 * T[i, j, m] for m in range(4)] for (i, j) in OPAIRS])
    check("S2 the collective engine's edge matrix (Dj)_ij = eps_ij(j_k - j_l) is 2T_ijm",
          np.allclose(D12, D2T) and np.allclose(D12.T @ D12, 2 * G),
          "D^T D = 8I - 2J, as that README states")

    # S3: the core current law is a contraction with T
    rng = np.random.default_rng(4)
    ok = True
    for _ in range(20):
        C = rng.normal(size=3)
        for (i, j) in OPAIRS:
            lhs = np.cross(ROWS[i], ROWS[j]) @ C
            rhs = 2 * sum(T[i, j, m] * (ROWS[m] @ C) for m in range(4))
            ok &= abs(lhs - rhs) < 1e-12
    check("S3 (s_i x s_j).C = 2 sum_m T_ijm (s_m.C): core currents are T applied to the leg reads",
          ok, "so A0 I = B0 (2T) j over the twelve bonds")

    # S4: C is the orbital angular momentum of the p state sum_i z_i p_i
    ok = True
    for _ in range(20):
        z = rng.normal(size=3) + 1j * rng.normal(size=3)
        z /= np.linalg.norm(z)
        Lexp = np.array([np.vdot(z, Lk @ z) for Lk in LCOMP])
        ok &= np.allclose(Lexp.imag, 0) and np.allclose(Lexp.real, chirality(z))
    zr = np.array([0.3, -0.5, 0.8])
    check("S4 C = -i conj(z) x z equals <L> with (L_k)_ab = -i eps_kab on real p orbitals",
          ok and np.allclose(chirality(zr), 0),
          "real z (a real p orbital) carries no current")

    # S5: the mobile-shell phasor picks m = +-1 about the silent leg
    w = np.exp(2j * np.pi / 3)
    res = []
    for q in (np.array([0, 1, w, w.conjugate()]), np.array([0, 1, w.conjugate(), w])):
        z = M @ q / 4
        z /= np.linalg.norm(z)
        res.append(chirality(z) @ ROWS[0] / math.sqrt(3))
    check("S5 the three-leg phasor (0,1,w,w*) gives <L.s0/|s0|> = +1, its conjugate -1",
          np.allclose(res, [1, -1]), "the silent leg is the rotation axis")

    # S6: the ring currents form a grade-1 Walsh function on the eight stellations
    C = rng.normal(size=3)
    j = SIGNS @ C
    walsh = {S: np.array([np.prod([s[i] for i in S]) for s in SIGNS])
             for r in range(4) for S in itertools.combinations(range(3), r)}
    other = [abs(j @ walsh[S]) for S in walsh if len(S) != 1]
    check("S6 j_s = s.C over the eight stellations has no Walsh grade 0, 2 or 3 part",
          max(other) < 1e-12 and np.allclose(j[::-1], -j),
          "a p pattern on the corners; TetB's rings carry the opposite current")
    ev = [3 - 2 * sum(1 for b in s if b < 0) for s in SIGNS]
    eig_ok = all(np.allclose(ADJ @ walsh[tuple(i for i in range(3) if s[i] < 0)],
                             (3 - 2 * sum(1 for b in s if b < 0)) *
                             walsh[tuple(i for i in range(3) if s[i] < 0)]) for s in SIGNS)
    check("S6 with C along (1,1,1) the ring currents s.(1,1,1) are the cube's Hueckel spectrum",
          eig_ok and np.allclose(SIGNS @ np.ones(3), ev),
          "value at stellation s = adjacency eigenvalue of the Walsh mode labelled by s")

    # S7: what the leg-intensity and current reads see of the p density matrix
    basis = []
    for a in range(3):
        E = np.zeros((3, 3), complex); E[a, a] = 1; basis.append(E)
    for a, b in itertools.combinations(range(3), 2):
        E = np.zeros((3, 3), complex); E[a, b] = E[b, a] = 1; basis.append(E)
        E = np.zeros((3, 3), complex); E[a, b], E[b, a] = -1j, 1j; basis.append(E)

    def read(rho):          # rho_ab = z_a conj(z_b)
        C = [(-1j * sum(levi(k, a, b) * rho[b, a] for a in range(3) for b in range(3))).real
             for k in range(3)]
        I4 = [(s @ rho @ s).real for s in ROWS]
        return np.array(C + I4)

    Rm = np.array([read(E) for E in basis]).T
    ker = sp.Matrix(np.round(Rm).astype(int)).nullspace()
    kmats = [sum(complex(v[n]) * basis[n] for n in range(9)) for v in ker]
    e_type = all(np.allclose(Km, np.diag(np.diag(Km)).real) and abs(np.trace(Km)) < 1e-12
                 for Km in kmats)
    check("S7 legs + currents read 7 of the 9 real parameters of a p density matrix",
          np.linalg.matrix_rank(Rm) == 7 and len(ker) == 2 and e_type,
          "kernel = the traceless diagonal (E, e_g-type) quadrupole")
    px, py = np.array([1, 0, 0], complex), np.array([0, 1, 0], complex)
    same = all(np.allclose(read(np.outer(u, u.conj())), read(np.outer(px, px.conj())))
               for u in (py, np.array([0, 0, 1], complex)))
    check("S7 so real p_x, p_y and p_z are indistinguishable to these reads",
          same, "unit intensity on all four legs, zero current")

    def read_full(rho):     # add the six octahedral vertex directions of the Field Origin
        return np.concatenate([read(rho), [rho[a, a].real for a in range(3)]])

    Rf = np.array([read_full(E) for E in basis]).T
    check("S8 adding the Field Origin's six vertex directions (+-e_a) reads the full p density matrix",
          np.linalg.matrix_rank(Rf) == 9,
          "the octahedral axes see exactly the E part the legs miss")


# ============================================================================
def section_T():
    section("T. Polar and axial frames; equivariance needs no improper symmetry")
    perms = list(itertools.permutations(range(4)))
    dets = [round(np.linalg.det(td_matrix(p))) for p in perms]
    orth = all(np.allclose(td_matrix(p).T @ td_matrix(p), np.eye(3)) for p in perms)
    check("T1 label permutations act on the legs as T_d, det O = sgn(p)",
          orth and all(d == perm_sign(p) for d, p in zip(dets, perms)),
          "odd permutations are the improper elements (mirrors, S4)")
    cov = all(np.isclose(T[p[i], p[j], p[k]], perm_sign(p) * T[i, j, k])
              for p in perms for i, j, k in itertools.product(range(4), repeat=3))
    check("T2 T is a pseudo-tensor: T_p(i)p(j)p(k) = sgn(p) T_ijk",
          cov, "the cut frame M is polar (T2); the cycle frame 2T is axial (T1)")

    def commutant_dim(group, twist):
        rowsA = []
        for p in group:
            O = td_matrix(p)
            s = perm_sign(p) if twist else 1
            rowsA.append(np.kron(np.eye(3), s * O) - np.kron(O.T, np.eye(3)))
        return 9 - np.linalg.matrix_rank(np.vstack(rowsA))

    even = [p for p in perms if perm_sign(p) == 1]
    dS4, dA4 = commutant_dim(perms, True), commutant_dim(even, True)
    nS4, nA4 = commutant_dim(perms, False), commutant_dim(even, False)
    check("T3 polar-to-axial equivariant maps: none under T_d, a one-dimensional family under T",
          dS4 == 0 and dA4 == 1 and nS4 == 1 and nA4 == 1,
          f"dims {dS4}, {dA4}; polar-to-polar {nS4}, {nA4}")
    # Proof 24's L = D F^T / 4 is that map, carried to the edge space
    Dt = np.array([[2 * T[i, j, m] for m in range(4)] for (i, j) in EDGES])
    Lmap = Dt @ M.T / 4
    check("T3 Proof 24's L = D M^T/4 satisfies L M = D, L^T L = I3",
          np.allclose(Lmap @ M, Dt) and np.allclose(Lmap.T @ Lmap, np.eye(3)),
          "isometry from the polar legs onto the axial cycle space")


# ============================================================================
def section_U():
    section("U. Transfer to the antipode on the cube, and a chamber split")
    U = expm(-1j * np.pi / 2 * ADJ)
    check("U1 exp(-i pi A/2) = i * antipode on the cube's corners",
          np.allclose(U, 1j * INV), "every TetA corner goes to the opposite TetB corner")
    ok = True
    worst = 0
    for eps in (0.0, 0.3, 1.0, 2.5):
        H = ADJ + eps * np.diag(PAR)
        ok &= np.allclose(H @ H, ADJ @ ADJ + eps ** 2 * np.eye(8))
        O3, O1 = math.sqrt(9 + eps ** 2), math.sqrt(1 + eps ** 2)
        for t in np.linspace(0, 12, 241):
            amp = expm(-1j * t * H)[IDX[(1, 1, 1)], IDX[(0, 0, 0)]]
            pred = -0.75j * (math.sin(O3 * t) / O3 - math.sin(O1 * t) / O1)
            worst = max(worst, abs(amp - pred))
    check("U2 with a chamber split eps: H^2 = A^2 + eps^2, and the antipode amplitude is",
          ok and worst < 1e-10,
          "-(3i/4)[sin(W3 t)/W3 - sin(W1 t)/W1], W3 = sqrt(9+eps^2), W1 = sqrt(1+eps^2)")
    eps = sp.symbols("epsilon", positive=True)
    bound = sp.Rational(3, 4) * (1 / sp.sqrt(9 + eps ** 2) + 1 / sp.sqrt(1 + eps ** 2))
    check("U3 the antipode probability never exceeds [(3/4)(1/W3 + 1/W1)]^2, which is 1 only at eps = 0",
          sp.simplify(bound.subs(eps, 0)) == 1 and sp.diff(bound, eps).subs(eps, 1) < 0
          and float(bound.subs(eps, 1) ** 2) < 1,
          f"eps = 1: {float(bound.subs(eps, 1) ** 2):.4f}; eps = 0 gives i sin^3 t")


# ============================================================================
def section_V():
    section("V. Spin-orbit coupling on the corner register (plan task S1)")
    x, y, z = sp.symbols("x y z")
    mono = [sp.Integer(1), x, y, z, y * z, z * x, x * y, x * y * z]
    grade = [0, 1, 1, 1, 2, 2, 2, 3]

    def reduce(expr):
        """Restrict a polynomial to the corners: x^2 = y^2 = z^2 = 1."""
        poly = sp.Poly(sp.expand(expr), x, y, z)
        out = 0
        for (a, b, c), coef in poly.terms():
            out += coef * x ** (a % 2) * y ** (b % 2) * z ** (c % 2)
        return sp.expand(out)

    def coords(expr):
        expr = reduce(expr)
        poly = sp.Poly(expr, x, y, z)
        d = dict(poly.terms())
        return [d.get(tuple(sp.Poly(m, x, y, z).monoms()[0]), 0) for m in mono]

    Lops = [lambda f: -sp.I * (y * sp.diff(f, z) - z * sp.diff(f, y)),
            lambda f: -sp.I * (z * sp.diff(f, x) - x * sp.diff(f, z)),
            lambda f: -sp.I * (x * sp.diff(f, y) - y * sp.diff(f, x))]
    Lm = [np.array([coords(Lop(m)) for m in mono], dtype=complex).T for Lop in Lops]
    blocks_ok = all(abs(Lk[a, b]) < 1e-12 for Lk in Lm for a in range(8) for b in range(8)
                    if grade[a] != grade[b])
    p = slice(1, 4)
    d2 = slice(4, 7)
    check("V1 the corner-restricted L keeps each Walsh grade; zero on s (1) and f (xyz)",
          blocks_ok and all(np.allclose(Lk[0], 0) and np.allclose(Lk[:, 7], 0) for Lk in Lm))
    check("V1 on p (x,y,z) it is the true l = 1; on t2 (yz,zx,xy) it is minus that",
          all(np.allclose(Lk[p, p], LCOMP[k]) for k, Lk in enumerate(Lm))
          and all(np.allclose(Lk[d2, d2], -LCOMP[k]) for k, Lk in enumerate(Lm)),
          "the T-P equivalence with its sign")
    comm = Lm[0][d2, d2] @ Lm[1][d2, d2] - Lm[1][d2, d2] @ Lm[0][d2, d2]
    check("V2 on t2 the restricted L obeys [Lx, Ly] = -i Lz",
          np.allclose(comm, -1j * Lm[2][d2, d2]),
          "so it is not an angular momentum on the whole register")

    # cross-check with section R: L.(1,1,1) = -i(K - K~) on corner values
    E = np.array([[complex(m.subs({x: s[0], y: s[1], z: s[2]})) for m in mono] for s in SIGNS])
    Ln = sum(Lm)
    Lcorner = E @ Ln @ np.linalg.inv(E)
    check("V3 agrees with section R: L.(1,1,1) on corner values = -i(K - K~)",
          np.allclose(Lcorner, -1j * (K - KT)))

    sx = np.array([[0, 1], [1, 0]]) / 2
    sy = np.array([[0, -1j], [1j, 0]]) / 2
    sz = np.array([[1, 0], [0, -1]]) / 2
    LS = sum(np.kron(Lk, s) for Lk, s in zip(Lm, (sx, sy, sz)))
    def spec(sl):
        idx = [2 * n + q for n in range(8) if sl(grade[n]) for q in range(2)]
        return sorted(np.round(np.linalg.eigvalsh(LS[np.ix_(idx, idx)]), 10))
    check("V4 xi L.S: p splits +1/2 (x4), -1 (x2); t2 splits -1/2 (x4), +1 (x2); s, f stay 0",
          spec(lambda g: g == 1) == [-1, -1, .5, .5, .5, .5]
          and spec(lambda g: g == 2) == [-.5, -.5, -.5, -.5, 1, 1]
          and spec(lambda g: g in (0, 3)) == [0, 0, 0, 0],
          "inverted t2 order, as for an effective l = 1 with k = -1")


if __name__ == "__main__":
    section_S()
    section_T()
    section_U()
    section_V()
    print("\n" + "=" * 78)
    print(f"  {sum(CHECKS)}/{len(CHECKS)} checks passed")
    print("=" * 78)
