"""Exploration: which tiles carry the field's torsion, and where TetB's share is read.

Proof 23's rules (face digit = upper index, with-pointing <-> symmetric, against-pointing
<-> torsion, A4 covariance) leave two families for the torsion of a static field: the
corners of each face's central child, (i, i, k), or the centres of its corner children,
(i, k, i) (see test_value_at_001.py, section G). This file checks the ingredients of one
candidate principle that would choose between them, and how TetB's share enters the
SST's static field equation. The principle itself is a reading, not a theorem.

All checks are exact (sympy and fractions). Run: python -m pytest -q test_which_tiles.py
"""
from fractions import Fraction as Fr
import itertools

import sympy as sp

from test_value_at_001 import (A4, ADDR, R4, X, PHI, PSI, a0, c, _perm, alternative_basis,
                               axial, pointing, proof23_basis, static, turning, zero)

# Proof 23's solids: conv(S) and conv(-S), with S the four sign vectors s_i. Face i of
# conv(S) omits s_i and lies in the plane s_i . x = -1. A point is in conv(-S) iff
# s_l . x <= 1 for every l, and in conv(S) iff s_l . x >= -1 for every l.
S = ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def _mid(a, b):
    return tuple(Fr(x + y, 2) for x, y in zip(a, b))


def tile(i, j, k):
    """Vertices of address (i, j, k) on face i of conv(S), built as in Proof 23's verifier:
    the central child of a triangle is labelled by the face digit i, a corner child by its corner."""
    T = {l: tuple(map(Fr, S[l])) for l in R4 if l != i}

    def child(T, j):
        if j == i:
            C = tuple(sum(v[d] for v in T.values()) / 3 for d in range(3))
            return {l: tuple((3 * C[d] - v[d]) / 2 for d in range(3)) for l, v in T.items()}
        return {l: _mid(v, T[j]) for l, v in T.items()}

    return list(child(child(T, j), k).values())


def in_other_solid(x):
    return all(_dot(s, x) <= 1 for s in S)


def in_this_solid(x):
    return all(_dot(s, x) >= -1 for s in S)


def _centroid(vs):
    return tuple(sum(v[d] for v in vs) / 3 for d in range(3))


def incident(l, m, n):
    return l in (m, n)


# ----------------------------------------------- I. which tiles (exploration)
def test_I1_central_child_tiles_lie_in_both_solids_corner_child_tiles_in_one():
    """Every tile whose child digit equals the face digit, (i, i, k), lies in the other solid too:
    it is on the central octahedron, where the two chambers overlap. Every other tile has its
    centroid outside the other solid. Spatial parity x -> -x keeps the overlap and carries each
    solid's exposed tiles out of that solid."""
    for x in ADDR:
        vs = tile(*x)
        assert all(in_this_solid(v) for v in vs)
        if x[1] == x[0]:
            assert all(in_other_solid(v) for v in vs)
            assert all(in_other_solid(tuple(-t for t in v)) and in_this_solid(tuple(-t for t in v))
                       for v in vs)
        else:
            cen = _centroid(vs)
            assert not in_other_solid(cen)
            assert not in_this_solid(tuple(-t for t in cen))
    # the two torsion candidates for T^0_01
    assert all(in_other_solid(v) for v in tile(0, 0, 1))
    assert not in_other_solid(_centroid(tile(0, 1, 0)))


def test_I2_the_roots_read_the_incident_slots_alike_and_only_the_nonincident_slots_oppositely():
    """Incident torsion slots, T^l_{mn} with l in {m, n}, hold every static field and the whole
    vector torsion v_k = T^l_{lk}; both roots give the same v. Nonincident slots hold the turning
    rulers' torsion and the whole axial vector A ~ eps T, which reverses with the root (B4)."""
    e, g, GW, GL, T, N = static(psi=True)
    assert all(incident(l, m, n) for l, m, n in itertools.product(R4, R4, R4)
               if m < n and not zero(T[l][m][n]))
    eA, GWt, Tt, k = turning(+1)
    T0 = [[[sp.simplify(Tt[l][m][n].subs(X[0], 0)) for n in R4] for m in R4] for l in R4]
    nz = [(l, m, n) for l, m, n in itertools.product(R4, R4, R4) if m < n and not zero(T0[l][m][n])]
    assert nz and all(not incident(*t) for t in nz)
    # index content of the two readings, for a generic torsion and a diagonal metric
    t = {(l, m, n): sp.Symbol(f"t{l}{m}{n}") for l, m, n in itertools.product(R4, R4, R4) if m < n}
    Tg = lambda l, m, n: t[(l, m, n)] if m < n else (-t[(l, n, m)] if m > n else 0)
    gd = sp.symbols("g0:4")
    vec = [sum(Tg(l, l, kk) for l in R4) for kk in R4]
    ax = [sum(sp.LeviCivita(mu, nu, r, s_) * gd[nu] * Tg(nu, r, s_)
              for nu, r, s_ in itertools.product(R4, R4, R4)) for mu in R4]
    inc = {t[key] for key in t if incident(*key)}
    assert set().union(*[v.free_symbols for v in vec]) <= inc
    assert set().union(*[a.free_symbols for a in ax]) & inc == set()
    # root behaviour: the static vector torsion agrees on both roots; the turning axial reverses
    TB = static(psi=True, root=-1)[4]
    for kk in R4:
        assert zero(sum(T[l][l][kk] - TB[l][l][kk] for l in R4))
    eB, _, TtB, _ = turning(-1)
    AA = [sp.simplify(v.subs(X[0], 0)) for v in axial(eA, Tt)]
    AB = [sp.simplify(v.subs(X[0], 0)) for v in axial(eB, TtB)]
    assert not zero(AA[3]) and all(zero(a + b) for a, b in zip(AA, AB))


def test_I3_matching_roots_to_regions_selects_the_corner_family():
    """Candidate principle: what the two roots read alike sits where the two chambers overlap;
    what they read oppositely sits where the chambers are apart. Any A4-equivariant, face-
    preserving, graded dictionary is fixed on the incident orbit by the face-0 address given to
    f_0 (x) f_0^f_1. Exactly the three corner choices (001, 002, 003) send every incident slot
    to an overlap tile, and then every nonincident slot to an exposed tile. Proof 23's table is
    one of them; the alternative is not. On face 0 all three choices fill 001, 002, 003."""
    overlap = {x for x in ADDR if all(in_other_solid(v) for v in tile(*x))}
    against0 = [x for x in ADDR if x[0] == 0 and pointing(x) == -1]
    good = []
    for x0 in against0:
        image = {(p[0], p[1]): _perm(p, x0) for p in A4}         # f_p0 (x) f_p0^f_p1 -> p.x0
        assert all(a[0] == s[0] for s, a in image.items())
        if all(a in overlap for a in image.values()):
            good.append(x0)
            rest = {x for x in ADDR if pointing(x) == -1} - set(image.values())
            assert not (rest & overlap)                          # nonincident -> exposed tiles
            assert {image[(0, kk)] for kk in (1, 2, 3)} == {(0, 0, 1), (0, 0, 2), (0, 0, 3)}
    assert good == [(0, 0, 1), (0, 0, 2), (0, 0, 3)]

    def where(basis):
        inc = {x for x in ADDR if basis(x)[0] == "a" and basis(x)[1] in basis(x)[2:4]}
        return inc <= overlap, not ({x for x in ADDR if basis(x)[0] == "a"} - inc) & overlap

    assert where(proof23_basis) == (True, True)
    assert where(alternative_basis) == (False, False)


# ------------------------------------ J. where TetB's share enters the SST
def test_J1_tetb_share_enters_the_static_field_equation_only_through_the_clock_face():
    """Static SST Lagrangian in Proof 13's form, with p = grad Phi and q = grad Psi:
        L = [|q|^2 - 2 p.q - a0^2 H(y)] / 8 pi G - rho Phi,  H = F - y,  y = |p|^2 / a0^2.
    In torsion, the clock face is A = -p/c^2 (T^0_0k) and the spatial faces carry b = q/c^2
    (T^i_ik = b_k). The curvature part is c^4 (|b|^2 + 2 A.b): no clock-face square. The added
    term reads the clock face alone. In the flux of the Phi equation it contributes -(1 - mu) p,
    of size (1 - mu) g = mu a0, TetB's value at 001 times c^2; the curvature part contributes q."""
    G = sp.Symbol("G", positive=True)
    p = sp.symbols("p1:4", real=True)
    q = sp.symbols("q1:4", real=True)
    y = sum(t**2 for t in p) / a0**2
    F = y - 2 * sp.sqrt(y) + 2 * sp.log(1 + sp.sqrt(y))
    curv = sum(t**2 for t in q) - 2 * sum(a * b for a, b in zip(p, q))
    L = (curv - a0**2 * (F - y)) / (8 * sp.pi * G)
    A = [-t / c**2 for t in p]
    bvec = [t / c**2 for t in q]
    assert zero(curv - c**4 * (sum(t**2 for t in bvec) + 2 * sum(a * b for a, b in zip(A, bvec))))
    # fluxes: the Phi equation is div J_phi = d L / d Phi = -rho
    J_phi = [sp.diff(L, t) for t in p]
    J_psi = [sp.diff(L, t) for t in q]
    x = sp.Symbol("x", positive=True)
    mu = x / (1 + x)
    pp = (x * a0, 0, 0)                                        # |grad Phi| = g = x a0
    sub = {p[0]: pp[0], p[1]: 0, p[2]: 0}
    face0 = [sp.simplify(sp.diff(-a0**2 * (F - y) / (8 * sp.pi * G), t).subs(sub)) for t in p]
    assert zero(face0[0] - (1 - mu) * pp[0] / (4 * sp.pi * G))    # -4 pi G dL/dp gains -(1 - mu) p
    assert zero(sp.simplify((1 - mu) * pp[0] - mu * a0))                     # size mu a0
    # with Psi = Phi (q = p): the Psi flux vanishes and the Phi flux is the Newtonian mu p
    sub2 = {**sub, q[0]: pp[0], q[1]: 0, q[2]: 0}
    assert all(zero(j.subs(sub2)) for j in J_psi)
    assert zero(sp.simplify(-J_phi[0].subs(sub2) * 4 * sp.pi * G - mu * pp[0]))
