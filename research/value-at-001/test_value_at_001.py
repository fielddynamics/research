"""Exploration: what value could the triangle 001 hold?

Chapter 5 of the monograph follows one torsion component, T^0_01, and ends by
asking what sets its value. This file explores one candidate answer: in the
teleparallel (Weitzenboeck) rule of a static frame, T^0_01 is the gravitational
acceleration along x divided by c^2. It then checks what that answer does and
does not give, assembles TetB's value from Milgrom's BIMOND and Proof 9 (F),
places the field on Proof 23's 64 addresses (G) and applies Proof 26's Walsh
read to it (H).

Conventions follow Chapter 5 and Proof 6:
  nabla_mu e_nu = Gamma^lam_{mu nu} e_lam   (mu = direction of the step)
  T^lam_{mu nu} = Gamma^lam_{mu nu} - Gamma^lam_{nu mu}
  eta = diag(-1, +1, +1, +1), coordinates x^0 = ct, x^1..x^3 in metres.

All symbolic checks are exact (sympy). Run: python -m pytest -q test_value_at_001.py
"""
import functools
import itertools

import sympy as sp

R4 = range(4)
X = sp.symbols("x0 x1 x2 x3", real=True)
c, a0 = sp.symbols("c a_0", positive=True)
PHI = sp.Function("Phi")(*X[1:])
PSI = sp.Function("Psi")(*X[1:])
ETA = sp.diag(-1, 1, 1, 1)


def zero(expr):
    return sp.simplify(expr) == 0


# ---------------------------------------------------------------- geometry
def metric(e):
    return sp.simplify(e.T * ETA * e)


def weitzenboeck(e):
    """The rule that carries every leg of the frame parallel."""
    ei = sp.simplify(e.inv())
    return [[[sp.simplify(sum(ei[a, l] * sp.diff(e[a, n], X[m]) for a in R4))
              for n in R4] for m in R4] for l in R4]


def levi_civita(g):
    gi = sp.simplify(g.inv())
    return [[[sp.simplify(sum(gi[l, r] * (sp.diff(g[r, n], X[m]) + sp.diff(g[r, m], X[n])
                                          - sp.diff(g[m, n], X[r])) for r in R4) / 2)
              for n in R4] for m in R4] for l in R4]


def torsion(G):
    return [[[sp.simplify(G[l][m][n] - G[l][n][m]) for n in R4] for m in R4] for l in R4]


def lower(g, T):
    return [[[sp.simplify(sum(g[r, l] * T[l][m][n] for l in R4)) for n in R4]
             for m in R4] for r in R4]


def axial(e, T):
    """Axial vector A^mu = eps^{mu nu rho sig} T_{nu rho sig} / 6, read with the frame's hand."""
    g = metric(e)
    Tl = lower(g, T)
    dete = sp.simplify(e.det())
    out = []
    for mu in R4:
        tot = 0
        for nu, rho, sg in itertools.product(R4, R4, R4):
            sym = sp.LeviCivita(mu, nu, rho, sg)
            if sym:
                tot += sym * Tl[nu][rho][sg]
        # eps^{...} = -sgn(det e) [..] / |det e| for signature (-+++)
        out.append(sp.simplify(-tot / dete / 6))
    return out


@functools.lru_cache(maxsize=None)
def static(psi=True, root=+1):
    """Static frame: e^0 = N dx^0 with N = exp(Phi/c^2); e^i = exp(-Psi/c^2) dx^i.

    root = -1 reverses the three spatial legs (the other root, Chapter 2)."""
    N = sp.exp(PHI / c**2)
    A = sp.exp(-PSI / c**2) if psi else sp.Integer(1)
    e = sp.diag(N, root * A, root * A, root * A)
    g = metric(e)
    GW = weitzenboeck(e)
    GL = levi_civita(g)
    return e, g, GW, GL, torsion(GW), N


@functools.lru_cache(maxsize=None)
def turning(root=+1):
    """Flat spacetime, rulers turning at angular rate Omega = k c about z."""
    k = sp.Symbol("k", real=True)
    th = k * X[0]
    e = sp.Matrix([[1, 0, 0, 0],
                   [0, sp.cos(th), sp.sin(th), 0],
                   [0, -sp.sin(th), sp.cos(th), 0],
                   [0, 0, 0, 1]])
    e = sp.diag(1, root, root, root) * e
    GW = weitzenboeck(e)
    return e, GW, torsion(GW), k


def time_leg_acceleration(e, g, GL):
    """Lowered acceleration a_mu of the clock leg u = e_0 under the Levi-Civita rule."""
    ei = sp.simplify(e.inv())
    u = [ei[0, m] for m in R4]
    acc = [sp.simplify(sum(u[n] * (sp.diff(u[l], X[n]) + sum(GL[l][n][r] * u[r] for r in R4))
                           for n in R4)) for l in R4]
    return [sp.simplify(sum(g[m, l] * acc[l] for l in R4)) for m in R4]


# ------------------------------------------------- A. the rule and its value
def test_A1_rule_carries_every_leg_parallel():
    e, g, GW, GL, T, N = static()
    ei = sp.simplify(e.inv())
    for a, l, m in itertools.product(R4, R4, R4):
        assert zero(sp.diff(ei[a, l], X[m]) + sum(GW[l][m][n] * ei[a, n] for n in R4))


def test_A2_rule_keeps_the_metric():
    e, g, GW, GL, T, N = static()
    for m, n, r in itertools.product(R4, R4, R4):
        assert zero(sp.diff(g[n, r], X[m]) - sum(GW[l][m][n] * g[l, r] + GW[l][m][r] * g[n, l]
                                                  for l in R4))


def test_A3_rule_has_no_curvature():
    e, g, GW, GL, T, N = static()
    for r, s_, m, n in itertools.product(R4, R4, R4, R4):
        Rc = (sp.diff(GW[r][n][s_], X[m]) - sp.diff(GW[r][m][s_], X[n])
              + sum(GW[r][m][l] * GW[l][n][s_] - GW[r][n][l] * GW[l][m][s_] for l in R4))
        assert zero(Rc)


def test_A4_value_at_001_is_the_field_along_x():
    """T^0_01 = -d_x Phi / c^2 = g_x / c^2, exactly, for the lapse N = exp(Phi/c^2)."""
    e, g, GW, GL, T, N = static()
    assert zero(T[0][0][1] + sp.diff(PHI, X[1]) / c**2)
    assert zero(T[0][0][2] + sp.diff(PHI, X[2]) / c**2)
    assert zero(T[0][0][3] + sp.diff(PHI, X[3]) / c**2)


def test_A5_boost_torsion_is_minus_the_clock_legs_acceleration():
    e, g, GW, GL, T, N = static()
    acc = time_leg_acceleration(e, g, GL)
    for i in (1, 2, 3):
        assert zero(T[0][0][i] + acc[i])
    assert zero(acc[0])


def test_A6_sst_y_is_the_squared_boost_torsion():
    """y = c^4 a.a / a0^2 (Proof 14) equals c^4 g^{ij} T^0_0i T^0_0j / a0^2."""
    e, g, GW, GL, T, N = static()
    acc = time_leg_acceleration(e, g, GL)
    gi = sp.simplify(g.inv())
    y_leg = c**4 * sum(gi[m, n] * acc[m] * acc[n] for m in R4 for n in R4) / a0**2
    y_tor = c**4 * sum(gi[i, j] * T[0][0][i] * T[0][0][j] for i in (1, 2, 3) for j in (1, 2, 3)) / a0**2
    assert zero(y_leg - y_tor)


def test_A7_rule_is_fixed_by_its_torsion():
    """Theorem 3 of Proof 6: rule = Levi-Civita + contorsion built from the torsion alone."""
    e, g, GW, GL, T, N = static()
    Tl = lower(g, T)
    for r, m, n in itertools.product(R4, R4, R4):
        K = (Tl[r][m][n] + Tl[m][r][n] + Tl[n][r][m]) / 2
        diff = sum(g[r, l] * (GW[l][m][n] - GL[l][m][n]) for l in R4)
        assert zero(diff - K)


# ------------------------------------- B. Chapter 5's two worked rules
def test_B1_flat_legs_give_example_1s_single_torsion():
    """With flat spatial legs and a field along x, the only torsion is T^0_01 = -T^0_10 = g_x/c^2."""
    e, g, GW, GL, T, N = static(psi=False)
    for l, m, n in itertools.product(R4, R4, R4):
        val = sp.simplify(T[l][m][n].subs({sp.Derivative(PHI, X[2]): 0, sp.Derivative(PHI, X[3]): 0}))
        if (l, m, n) == (0, 0, 1):
            assert zero(val + sp.diff(PHI, X[1]) / c**2)
        elif (l, m, n) == (0, 1, 0):
            assert zero(val - sp.diff(PHI, X[1]) / c**2)
        else:
            assert zero(val)


def test_B2_turning_rulers_give_example_2s_rotation_rule():
    """At t = 0 the rule has Gamma^1_02 = k, Gamma^2_01 = -k and nothing else: Example 2, k = Omega/c."""
    e, GW, T, k = turning()
    for l, m, n in itertools.product(R4, R4, R4):
        val = sp.simplify(GW[l][m][n].subs(X[0], 0))
        want = k if (l, m, n) == (1, 0, 2) else (-k if (l, m, n) == (2, 0, 1) else 0)
        assert zero(val - want)
    assert zero(T[1][0][2].subs(X[0], 0) - k)
    assert zero(T[2][0][1].subs(X[0], 0) + k)


def test_B3_static_field_has_no_axial_torsion():
    for root in (+1, -1):
        e, g, GW, GL, T, N = static(root=root)
        assert all(zero(A) for A in axial(e, T))


def test_B4_turning_rulers_have_an_axial_torsion_that_reverses_with_the_root():
    eA, _, TA, k = turning(+1)
    eB, _, TB, _ = turning(-1)
    AA = [sp.simplify(v.subs(X[0], 0)) for v in axial(eA, TA)]
    AB = [sp.simplify(v.subs(X[0], 0)) for v in axial(eB, TB)]
    assert not zero(AA[3])
    assert all(zero(a + b) for a, b in zip(AA, AB))


def test_B5_handing_over_a_zero_spin_connection_keeps_the_value():
    """Proposition 2(c) with omega = 0: both roots have the same rule, so the same T^0_01."""
    TA = static(root=+1)[4]
    TB = static(root=-1)[4]
    for l, m, n in itertools.product(R4, R4, R4):
        assert zero(TA[l][m][n] - TB[l][m][n])


# --------------------------------------------- C. the law of motion
def test_C1_autoparallels_of_the_rule_do_not_fall():
    e, g, GW, GL, T, N = static()
    for i in (1, 2, 3):
        assert zero(GW[i][0][0])


def test_C2_geodesics_fall_towards_lower_potential():
    """A body at rest, u^0 = 1/N: d^2x^i/dtau^2 = -Gamma^i_00 / N^2 = -e^{2 Psi/c^2} d_i Phi / c^2."""
    e, g, GW, GL, T, N = static()
    for i in (1, 2, 3):
        accel = -GL[i][0][0] / N**2
        assert zero(accel + sp.exp(2 * PSI / c**2) * sp.diff(PHI, X[i]) / c**2)


def test_C3_contorsion_cancels_gravity_exactly_for_a_body_at_rest():
    e, g, GW, GL, T, N = static()
    for i in (1, 2, 3):
        K = GW[i][0][0] - GL[i][0][0]
        assert zero(K + GL[i][0][0])
        assert not zero(K)


# ------------------------------------------------- D. the vortex picture
def _rankine_spin(r, Om, Rc):
    v_in, v_out = Om * r, Om * Rc**2 / r
    curl_in = sp.simplify(sp.diff(r * v_in, r) / r)
    curl_out = sp.simplify(sp.diff(r * v_out, r) / r)
    return curl_in / 2, curl_out / 2


def test_D1_rankine_fluid_elements_spin_in_the_core_only():
    r, Om, Rc = sp.symbols("r Omega R", positive=True)
    s_in, s_out = _rankine_spin(r, Om, Rc)
    assert zero(s_in - Om)
    assert zero(s_out)


def test_D2_a_frame_carried_by_the_fluid_has_rotation_torsion_spin_over_c():
    """Rulers turning with a fluid element (B2 with Omega = local spin): k = Omega/c in the core, 0 outside."""
    r, Om, Rc = sp.symbols("r Omega R", positive=True)
    s_in, s_out = _rankine_spin(r, Om, Rc)
    e, GW, T, k = turning()
    T102 = sp.simplify(T[1][0][2].subs(X[0], 0))
    assert zero(T102.subs(k, s_in / c) - Om / c)
    assert zero(T102.subs(k, s_out / c))


# ------------------- F. TetB's value at 001, assembled from the proofs
# The two-frame dynamics is Milgrom's BIMOND (Phys. Rev. D 80, 123536, 2009): two
# metrics, matter on one, and the weak field reduced to QUMOND when the couplings
# satisfy alpha + beta = 0. Proof 9 (Lemma 1, Theorems 1-3, Lean) adds that the
# sign follows from carrying the second metric on a frame of the negative root,
# det e < 0, and that realising mu(x) = x/(x+1) fixes Milgrom's free function and
# gives |grad phi_hat| = a0 mu(x). Section A shows that each frame's boost torsion
# is its own field over c^2. Together they give TetB's value at 001.
x = sp.Symbol("x", positive=True)
MU = x / (1 + x)
PHIH = sp.Function("phihat")(*X[1:])
PSIH = sp.Function("psihat")(*X[1:])


def two_frames():
    eA = sp.diag(sp.exp(PHI / c**2), *([sp.exp(-PSI / c**2)] * 3))
    eB = sp.diag(sp.exp(PHIH / c**2), *([-sp.exp(-PSIH / c**2)] * 3))   # second root
    return eA, eB, torsion(weitzenboeck(eA)), torsion(weitzenboeck(eB))


def test_F1_each_root_carries_its_own_value_on_all_four_faces():
    """Clock face: T^0_0k = -d_k(lapse potential)/c^2. Spatial faces: T^i_ik = d_k(leg potential)/c^2."""
    eA, eB, TA, TB = two_frames()
    for k in (1, 2, 3):
        assert zero(TA[0][0][k] + sp.diff(PHI, X[k]) / c**2)
        assert zero(TB[0][0][k] + sp.diff(PHIH, X[k]) / c**2)
        for i in (1, 2, 3):
            if i != k:
                assert zero(TA[i][i][k] - sp.diff(PSI, X[k]) / c**2)
                assert zero(TB[i][i][k] - sp.diff(PSIH, X[k]) / c**2)


def test_F2_the_second_frame_is_on_the_negative_root():
    """det e = -sqrt(-det g): Lemma 1 of the two-potential proof gives its opposite coupling sign."""
    eA, eB, TA, TB = two_frames()
    dA, dB = sp.simplify(eA.det()), sp.simplify(eB.det())
    assert zero(dA**2 + metric(eA).det()) and zero(dB**2 + metric(eB).det())
    assert zero(dA - sp.exp((PHI - 3 * PSI) / c**2))       # positive root
    assert zero(dB + sp.exp((PHIH - 3 * PSIH) / c**2))     # negative root


def test_F3_their_difference_is_the_field_of_phi_minus_phihat():
    eA, eB, TA, TB = two_frames()
    for i in (1, 2, 3):
        assert zero(TA[0][0][i] - TB[0][0][i] + sp.diff(PHI - PHIH, X[i]) / c**2)


def test_F4_realising_mu_splits_the_field_into_newtonian_and_tetb_parts():
    """In units of a0: total x, Newtonian y = x^2/(1+x) = mu x, TetB |grad phi_hat| = x - y = mu = (1-mu) x."""
    y = x**2 / (1 + x)
    assert zero(x - (y + MU))                     # x = y + mu(x), the spherical field equation
    assert zero(y - MU * x)                       # Newtonian part = mu g
    assert zero((x - y) - (1 - MU) * x)           # TetB part = (1 - mu) g = mu a0


def test_F5_the_two_energies_are_legendre_duals():
    """Theorem 3: F(x^2) + y^2 + M = 2 x y with M = 2x - 1 + 2b - b^2 + 2 ln b, b = 1/(1+x)."""
    y = x**2 / (1 + x)
    b = 1 / (1 + x)
    F = x**2 - 2 * x + 2 * sp.log(1 + x)          # F(y') at y' = x^2
    M = 2 * x - 1 + 2 * b - b**2 + 2 * sp.log(b)
    assert zero(sp.expand_log(F + y**2 + M - 2 * x * y, force=True))


def test_F6_tetb_value_at_001():
    """Matter's frame holds g/c^2; TetB's frame holds mu a0/c^2 = (1-mu) g/c^2 < a0/c^2;
    their difference, mu g/c^2, is the Newtonian share; Newtonian : TetB = x."""
    g = x * a0
    tetb = MU * a0 / c**2
    newton = g / c**2 - tetb
    assert zero(tetb - (1 - MU) * g / c**2)
    assert zero(newton - MU * g / c**2)
    assert zero(newton / tetb - x)
    assert sp.limit(tetb, x, sp.oo) == a0 / c**2
    assert zero(tetb.subs(x, 1) - a0 / (2 * c**2))


# ------------------- G. where the static field sits on the 64 addresses
# Proof 23, Theorem 5, gives an explicit A4-equivariant graded dictionary from the
# 64 addresses (i, j, k) to the connection slots: 40 symmetric, f_i (x) f_a f_b, and
# 24 antisymmetric, f_i (x) f_a ^ f_b. The face digit i is the upper index. The
# function below is copied from the proof's verifier. The proof also says that
# covariance does not select a unique dictionary (its line 91), so the addresses
# found here hold for this dictionary; G3 shows how far they move under another.
ADDR = list(itertools.product(range(4), repeat=3))
A4 = [p for p in itertools.permutations(range(4))
      if sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4)) % 2 == 0]


def _sgn(p):
    return (-1) ** sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4))


def _perm(p, x):
    return tuple(p[i] for i in x)


def _act(p, t):
    s, i, j, k, sign = t
    a, b = p[j], p[k]
    return (s, p[i], min(a, b), max(a, b), sign * (-1 if s == "a" and a > b else 1))


def proof23_basis(x):
    """Proof 23's dictionary: address -> (kind, upper i, a, b, sign), a <= b."""
    i, j, k = x
    if j == i and k == i:
        return ("s", i, i, i, 1)
    if j == i:
        return ("a", i, min(i, k), max(i, k), 1 if i < k else -1)
    if k == i:
        a, b = sorted(set(range(4)) - {i, j})
        a, b = (a, b) if _sgn((i, j, a, b)) == 1 else (b, a)
        return ("a", i, min(a, b), max(a, b), 1 if a < b else -1)
    if j == k:
        return ("s", i, j, j, 1)
    l = next(iter(set(range(4)) - {i, j, k}))
    a, b = (i, l) if _sgn((i, j, k, l)) == 1 else (j, k)
    return ("s", i, min(a, b), max(a, b), 1)


def alternative_basis(x):
    """Another A4-equivariant, face-preserving, graded dictionary: the two negative
    families are exchanged, so f_0 (x) f_0^f_1 goes to address 010 instead of 001."""
    i, j, k = x
    if j == i != k:                                  # (i, i, k) -> old images of (i, k', i)
        p = next(p for p in A4 if _perm(p, (0, 0, 1)) == x)
        return _act(p, proof23_basis((0, 1, 0)))
    if k == i != j:                                  # (i, j, i) -> old images of (i, i, k')
        p = next(p for p in A4 if _perm(p, (0, 1, 0)) == x)
        return _act(p, proof23_basis((0, 0, 1)))
    return proof23_basis(x)


def pointing(x):
    i, j, k = x
    return (-1) ** ((j == i) + (k == i))


def entries(G, basis):
    """Address entries of a rule G[l][m][n]: T^i_ab on a torsion slot, Gamma^i_ab + Gamma^i_ba
    on a symmetric slot, sqrt2 Gamma^i_aa on the diagonal (sqrt2 times orthonormal components)."""
    out = {}
    for x in ADDR:
        kind, i, a, b, sign = basis(x)
        if kind == "a":
            v = G[i][a][b] - G[i][b][a]
        elif a == b:
            v = sp.sqrt(2) * G[i][a][a]
        else:
            v = G[i][a][b] + G[i][b][a]
        out[x] = sp.simplify(sign * v)
    return out


def static_rule(E):
    """Weitzenboeck rule of a static frame with gamma = 1 (Psi = Phi) at a point where the potential
    has gradient c^2 E: clock leg Gamma^0_{i0} = E_i, spatial legs Gamma^i_{ki} = -E_k (as G2 computes)."""
    G = [[[0] * 4 for _ in R4] for _ in R4]
    for i in (1, 2, 3):
        G[0][i][0] = E[i - 1]
        for k in (1, 2, 3):
            G[i][k][i] = -E[k - 1]
    return G


def _filled(G, basis):
    ent = entries(G, basis)
    return {x: v for x, v in ent.items() if not zero(v)}


def _per_face(addresses):
    return {f: sum(1 for x in addresses if x[0] == f) for f in R4}


TORSION_P23 = {(0, 0, 1), (0, 0, 2), (0, 0, 3), (1, 1, 2), (1, 1, 3),
               (2, 2, 1), (2, 2, 3), (3, 3, 1), (3, 3, 2)}


def test_G1_the_dictionary_is_proof_23s_and_is_graded_and_equivariant():
    for basis in (proof23_basis, alternative_basis):
        images = [basis(x) for x in ADDR]
        assert len({t[:4] for t in images}) == 64                       # a bijection onto the slots
        assert all((basis(x)[0] == "s") == (pointing(x) == 1) for x in ADDR)   # 40 <-> sym, 24 <-> torsion
        assert all(basis(x)[1] == x[0] for x in ADDR)                     # face digit = upper index
        assert all(basis(_perm(p, x)) == _act(p, basis(x)) for p in A4 for x in ADDR)
    assert any(proof23_basis(x) != alternative_basis(x) for x in ADDR)


def test_G2_the_static_field_fills_all_four_faces():
    """Under Proof 23's dictionary the computed Weitzenboeck rule of a static field with gamma = 1
    (Psi = Phi) puts torsion on all four faces: the clock leg's T^0_0k = g_k/c^2 at 001, 002, 003,
    and on each spatial face i the two components off its own leg, T^i_ik = -g_k/c^2, at (i, i, k).
    Each spatial face holds minus the clock face's value. With flat spatial legs only face 0 fills."""
    e, g, GW, GL, T, N = static(psi=True)
    ent = {x: sp.simplify(v.subs(PSI, PHI).doit()) for x, v in entries(GW, proof23_basis).items()}
    filled = {x for x, v in ent.items() if not zero(v)}
    torsion = {x for x in filled if pointing(x) == -1}
    assert torsion == TORSION_P23
    assert _per_face(torsion) == {0: 3, 1: 2, 2: 2, 3: 2}
    assert len(filled - torsion) == 12                                   # symmetric partners
    for k in (1, 2, 3):
        assert zero(ent[(0, 0, k)] + sp.diff(PHI, X[k]) / c**2)          # g_k / c^2
        for i in (1, 2, 3):
            if i != k:
                assert zero(ent[(i, i, k)] + ent[(0, 0, k)])              # minus the clock face's value
    e0, g0, GW0, *_ = static(psi=False)
    flat = {x for x, v in entries(GW0, proof23_basis).items() if not zero(v)}
    assert {x[0] for x in flat} == {0} and len(flat) == 6


def test_G3_another_equivariant_dictionary_moves_the_torsion_within_each_face():
    """Under the alternative the torsion sits at (i, k, i) instead of (i, i, k): 010, 020, 030 on
    face 0 and two corner-child centres on each spatial face. Which face, and how many per face,
    are the same under both; the symmetric entries do not move."""
    E = sp.symbols("E1:4")
    A = _filled(static_rule(E), proof23_basis)
    B = _filled(static_rule(E), alternative_basis)
    tA = {x for x in A if pointing(x) == -1}
    tB = {x for x in B if pointing(x) == -1}
    assert tA == TORSION_P23
    assert tB == {(0, 1, 0), (0, 2, 0), (0, 3, 0), (1, 2, 1), (1, 3, 1),
                  (2, 1, 2), (2, 3, 2), (3, 1, 3), (3, 2, 3)}
    assert _per_face(tA) == _per_face(tB)
    assert {x: A[x] for x in A if pointing(x) == 1} == {x: B[x] for x in B if pointing(x) == 1}


# ------------------- H. what Proof 26's Walsh read makes of it (exploration)
# Proof 26 reads the 64 addresses with three radix-4 Walsh sweeps, W = H_64 / 8, and
# keeps the directions invariant under the label rotation 0 -> 0, 1 -> 2 -> 3 -> 1:
# the common record and 21 contrasts (its Theorem 5). The verifier's encoding is
# used: address (d0, d1, d2) has index 16 d0 + 4 d1 + d2. The Walsh read is
# orthogonal and commutes with the rotation, so a field's share in the invariant
# directions is the same in address coordinates as after the read.
def _walsh():
    Hm = [[(-1) ** bin(a & b).count("1") for b in range(64)] for a in range(64)]
    rot = (0, 2, 3, 1)
    perm = [ADDR.index(tuple(rot[d] for d in x)) for x in ADDR]
    reps = sorted({min(a, perm[a], perm[perm[a]]) for a in range(1, 64)})
    invariant = [Hm[0]] + [[Hm[a][y] + Hm[perm[a]][y] + Hm[perm[perm[a]]][y] for y in range(64)]
                           for a in reps]
    return rot, perm, invariant


def test_H1_the_invariant_read_sees_only_the_fields_component_along_the_time_face_normal():
    """The rotation Proof 26 keeps is A4's stabiliser of label 0, the even permutations of the three
    spatial legs. Because the dictionary commutes with it, the 22 invariant directions see the whole
    four-face static field only through E1 + E2 + E3, its component along (1, 1, 1): the fraction of
    the field in those directions is cos^2 of the angle to (1, 1, 1). Both dictionaries."""
    rot, perm, invariant = _walsh()
    assert {p for p in A4 if p[0] == 0} == {(0, 1, 2, 3), rot, tuple(rot[rot[i]] for i in range(4))}
    assert len(invariant) == 22
    for basis in (proof23_basis, alternative_basis):
        def vec(E):
            ent = entries(static_rule(E), basis)
            return [sp.expand(ent[x]) for x in ADDR]

        def read(v):
            return [sp.expand(sum(r[y] * v[y] for y in range(64))) for r in invariant]

        reads = [read(vec(Ek)) for Ek in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
        assert reads[0] == reads[1] == reads[2] and any(reads[0])
        for E in ((1, -1, 0), (0, 1, -1)):
            v = vec(E)
            assert any(v) and all(r == 0 for r in read(v))
        E = (3, -1, 7)
        v = vec(E)
        avg = [sp.expand((v[a] + v[perm[a]] + v[perm[perm[a]]]) / 3) for a in range(64)]
        assert avg == vec((3, 3, 3))                                       # = field averaged over the rotation
        norm2 = sp.expand(sum(t**2 for t in v))
        assert norm2 == 8 * sum(t**2 for t in E)                           # the address vector is isotropic
        assert sp.simplify(sum(t**2 for t in avg) / norm2 - sp.Rational(sum(E)**2, 3 * sum(t**2 for t in E))) == 0
