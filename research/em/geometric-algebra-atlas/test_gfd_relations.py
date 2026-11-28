"""Further algebra for plates 01-11 and its relation to GFD structures.

Each test checks one exact statement made in a chapter's section
"Further algebra and relation to GFD". Dimensionless throughout.
Run from this directory:  python -m pytest -q test_gfd_relations.py
"""
import itertools as it
import numpy as np
import pytest
import sympy as sp

from spatial_algebra import S
from atlas_algebra import U, J, pairs, oriented_edge_action, rotation, triangular_counts
from flywheel_recruitment import current_read, circular, axial, source_factor

CORNERS = list(it.product([1, -1], repeat=3))


def blade(s):
    """Cube corner -> Cl(3,0) blade bitmask; (+,+,+) is the scalar 1."""
    return sum(1 << i for i in range(3) if s[i] == -1)


def chamber(s):
    return 'A' if np.prod(s) == 1 else 'B'


# ---- minimal Cl(3,0) on bitmasks --------------------------------------------
def _sign(a, b):
    s, a = 0, a >> 1
    while a:
        s += bin(a & b).count('1'); a >>= 1
    return -1 if s & 1 else 1


def gp(X, Y):
    out = {}
    for a, x in X.items():
        for b, y in Y.items():
            out[a ^ b] = out.get(a ^ b, 0) + _sign(a, b) * x * y
    return {k: v for k, v in out.items() if abs(v) > 1e-12}


def grade(k):
    return bin(k).count('1')


def as_vec(M, g):
    """Coefficients of grade g: vectors on e1,e2,e3; bivectors as the axial b with I b."""
    if g == 1:
        return np.array([M.get(1, 0), M.get(2, 0), M.get(4, 0)])
    # I e1 = e23, I e2 = -e13 (=e31), I e3 = e12
    return np.array([M.get(6, 0), -M.get(5, 0), M.get(3, 0)])


def field(e, b):
    """F = e + I b as a multivector."""
    F = {1: e[0], 2: e[1], 4: e[2], 6: b[0], 5: -b[1], 3: b[2]}
    return {k: v for k, v in F.items() if abs(v) > 1e-15}


I = {7: 1.0}


# =============================================================================
# Plate 01 - fivefold order appears only when the Origin couples like a face
# =============================================================================
def hub_k4(g):
    M = np.zeros((5, 5))
    M[:4, :4] = np.ones((4, 4)) - np.eye(4)
    M[4, :4] = M[:4, 4] = g
    return M


def automorphisms(M):
    return sum(np.allclose(M[np.ix_(p, p)], M) for p in it.permutations(range(5)))


@pytest.mark.parametrize('g', [0.3, 0.7, 1.4])
def test_01_hub_common_sector(g):
    ev = np.sort(np.linalg.eigvalsh(hub_k4(g)))
    common = np.sort([(3 - np.sqrt(9 + 16 * g * g)) / 2, (3 + np.sqrt(9 + 16 * g * g)) / 2])
    np.testing.assert_allclose(np.sort(np.r_[common, [-1, -1, -1]]), ev, atol=1e-12)


def test_01_fivefold_symmetry_only_at_equal_coupling():
    assert automorphisms(hub_k4(1.0)) == 120          # S5, which contains 5-cycles
    assert automorphisms(hub_k4(0.7)) == 24           # S4: no element of order five
    np.testing.assert_allclose(np.sort(np.linalg.eigvalsh(hub_k4(1.0))), [-1, -1, -1, -1, 4], atol=1e-12)


def test_01_closure_selects_three_dimensions_not_four():
    assert [D for D in range(1, 12) if 2 * (D + 1) == 2 ** D] == [3]
    assert (2 * (4 + 1), 2 ** 4) == (10, 16)


# =============================================================================
# Plate 02 - the hexagram is the six field corners seen along the 1-I axis
# =============================================================================
def test_02_projection_along_scalar_pseudoscalar_axis():
    n = np.ones(3) / np.sqrt(3)
    P = {blade(s): np.array(s) - (np.array(s) @ n) * n for s in CORNERS}
    centre = sorted(b for b, p in P.items() if np.allclose(p, 0))
    assert centre == [0, 7]                                    # the scalar 1 and pseudoscalar I
    radii = {round(float(np.linalg.norm(p)), 12) for b, p in P.items() if b not in (0, 7)}
    assert radii == {round(np.sqrt(8 / 3), 12)}
    tri_A = sorted(blade(s) for s in CORNERS if chamber(s) == 'A' and blade(s) != 0)
    tri_B = sorted(blade(s) for s in CORNERS if chamber(s) == 'B' and blade(s) != 7)
    assert tri_A == [3, 5, 6] and tri_B == [1, 2, 4]          # B corners (bivectors), E corners (vectors)
    for s in CORNERS:                                          # in-plane point reflection exchanges them
        t = tuple(-x for x in s)
        np.testing.assert_allclose(P[blade(t)], -P[blade(s)], atol=1e-12)


def test_02_invariants_sit_on_the_centre_pair():
    rng = np.random.default_rng(0)
    e, b = rng.normal(size=3), rng.normal(size=3)
    F2 = gp(field(e, b), field(e, b))
    assert set(F2) <= {0, 7}
    assert np.isclose(F2[0], e @ e - b @ b) and np.isclose(F2[7], 2 * e @ b)


# =============================================================================
# Plate 03 - each cube face carries one edge of each tetrahedron
# =============================================================================
def faces():
    for axis in range(3):
        for sign in (1, -1):
            yield axis, sign, [s for s in CORNERS if s[axis] == sign]


def test_03_faces_hold_one_edge_of_each_tetrahedron():
    plane_bivector = {0: 6, 1: 5, 2: 3}                        # x-faces: e23, y-faces: e13, z-faces: e12
    A_edges = set()
    for axis, sign, cs in faces():
        diag = [(a, b) for a, b in it.combinations(cs, 2) if sum(x != y for x, y in zip(a, b)) == 2]
        assert len(diag) == 2
        kinds = sorted(chamber(a) + chamber(b) for a, b in diag)
        assert kinds == ['AA', 'BB']
        d1, d2 = [np.subtract(a, b) for a, b in diag]
        assert d1 @ d2 == 0                                    # the two diagonals cross at right angles
        for a, b in diag:
            assert blade(a) ^ blade(b) == plane_bivector[axis]   # link = the face's own plane
            if chamber(a) == 'A':
                A_edges.add(frozenset((a, b)))
    assert len(A_edges) == 6                                   # six faces <-> six TetA edges


# =============================================================================
# Plate 04 - subdivision: the map is z U_m - D U_{m-1}; for m = 2 it is z^3 - K z
# =============================================================================
def subdivided(m):
    edges = [(a, b) for a, b in it.combinations(range(8), 2) if bin(a ^ b).count('1') == 1]
    n = 8 + m * len(edges)
    H = np.zeros((n, n))
    nxt = 8
    for a, b in edges:
        chain = [a] + list(range(nxt, nxt + m)) + [b]
        nxt += m
        for u, v in zip(chain, chain[1:]):
            H[u, v] = H[v, u] = 1
    return H


def predicted_spectrum(m, D=3):
    z = sp.symbols('z')
    U = lambda n: sp.chebyshevu(n, z / 2)
    roots = []
    for j in range(D + 1):
        poly = sp.Poly(sp.expand(z * U(m) - D * U(m - 1) - (D - 2 * j)), z)
        roots += [complex(r).real for r in poly.nroots()] * int(sp.binomial(D, j))
    interior = sp.Poly(sp.expand(U(m)), z)
    roots += [complex(r).real for r in interior.nroots()] * (12 - 8)
    return np.sort(roots)


@pytest.mark.parametrize('m', [1, 2, 3])
def test_04_general_subdivision_spectrum(m):
    np.testing.assert_allclose(np.sort(np.linalg.eigvalsh(subdivided(m))), predicted_spectrum(m), atol=1e-8)


def test_04_trisection_map_is_z_cubed_minus_K_z():
    z, D = sp.symbols('z D')
    assert sp.expand(z * sp.chebyshevu(2, z / 2) - D * sp.chebyshevu(1, z / 2)) == sp.expand(z**3 - (D + 1) * z)


def test_04_registration_never_mixes_walsh_grades():
    H8 = np.array([[(-1) ** bin(a & b).count('1') for b in range(8)] for a in range(8)]) / np.sqrt(8)
    A = np.array([[1.0 if bin(a ^ b).count('1') == 1 else 0 for b in range(8)] for a in range(8)])
    for z in (0.37, 2.9, -1.7):
        K = ((z**3 - 4 * z) * np.eye(8) - A) / (z * z - 1)
        Kw = H8 @ K @ H8
        assert np.allclose(Kw, np.diag(np.diag(Kw)), atol=1e-12)
        grades = [bin(b).count('1') for b in range(8)]
        np.testing.assert_allclose(np.diag(Kw), [(z**3 - 4 * z - (3 - 2 * g)) / (z * z - 1) for g in grades], atol=1e-12)


# =============================================================================
# Plate 05 - the Flower of Life is the identical-cube tiling seen along 1-I
# =============================================================================
def test_05_cube_tiling_projects_to_the_flower_lattice():
    n = np.ones(3) / np.sqrt(3)
    pts = np.array([c for c in it.product(range(-5, 6, 2), repeat=3)], float)   # corners of the tiling
    P = pts - np.outer(pts @ n, n)
    uniq = np.unique(np.round(P, 9), axis=0)
    r = np.sqrt(8 / 3)
    origin = uniq[np.argmin(np.linalg.norm(uniq - P[np.argmin(np.linalg.norm(pts - 1, axis=1))], axis=1))]
    d = np.linalg.norm(uniq - origin, axis=1)
    near = uniq[np.isclose(d, r)]
    assert np.isclose(np.min(d[d > 1e-9]), r) and len(near) == 6
    e1 = np.array([1, -1, 0]) / np.sqrt(2); e2 = np.cross(n, e1)          # in-plane basis
    rel = near - origin
    ang = np.sort(np.degrees(np.arctan2(rel @ e2, rel @ e1)) % 360)
    np.testing.assert_allclose(np.diff(ang), 60, atol=1e-6)     # a triangular lattice of spacing r


def test_05_one_cube_is_the_seed_of_life():
    n = np.ones(3) / np.sqrt(3)
    P = {s: np.array(s) - (np.array(s) @ n) * n for s in CORNERS}
    r = np.sqrt(8 / 3)
    ring = [s for s in CORNERS if not np.allclose(P[s], 0)]
    assert all(np.isclose(np.linalg.norm(P[s]), r) for s in ring)        # centre circle through all six
    for s in ring:                                                        # each petal through centre + 2 ring
        through = [t for t in ring if t != s and np.isclose(np.linalg.norm(P[t] - P[s]), r)]
        assert len(through) == 2 and all(chamber(t) != chamber(s) for t in through)


# =============================================================================
# Plate 06 - the triangle counts are Proof 23's pointing partition
# =============================================================================
def test_06_pointing_recursion_and_proof23():
    u, v = 1, 0
    for d in range(6):
        up, down, total = triangular_counts(2**d)
        assert (u, v) == (up, down) == ((4**d + 2**d) // 2, (4**d - 2**d) // 2)
        u, v = 3 * u + v, u + 3 * v
    assert tuple(4 * x for x in triangular_counts(4)[:2]) == (40, 24)
    np.testing.assert_allclose(np.linalg.eigvalsh(np.array([[3, 1], [1, 3]])), [2, 4])   # D-1 and D+1 = K


# =============================================================================
# Plate 07 - the tetrahedron's edges and the cube's field corners are one representation
# =============================================================================
def phi(f):
    x = U.T @ f
    return field(x[:3], x[3:])


def outermorphism(R, M):
    """Act with orthogonal R on a multivector of grades 1 and 2."""
    e, b = as_vec(M, 1), as_vec(M, 2)
    return field(R @ e, np.linalg.det(R) * (R @ b))


def close(X, Y):
    return all(np.isclose(X.get(k, 0), Y.get(k, 0), atol=1e-12) for k in set(X) | set(Y))


def test_07_edge_space_intertwines_all_24_symmetries():
    rng = np.random.default_rng(3)
    f = rng.normal(size=6)
    for perm in it.permutations(range(4)):
        R = rotation(perm)
        assert close(phi(oriented_edge_action(perm) @ f), outermorphism(R, phi(f)))


def test_07_edge_duality_is_multiplication_by_I():
    rng = np.random.default_rng(4)
    for _ in range(3):
        f = rng.normal(size=6)
        assert close(phi(U @ J @ U.T @ f), gp(I, phi(f)))


def test_07_maxwell_symbol_is_the_geometric_product_with_k():
    rng = np.random.default_rng(5)
    for _ in range(3):
        k, f = rng.normal(size=3), rng.normal(size=6)
        Kx = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
        M = U @ np.block([[np.zeros((3, 3)), -Kx], [Kx, np.zeros((3, 3))]]) @ U.T
        kF = gp({1: k[0], 2: k[1], 4: k[2]}, phi(f))
        assert close(phi(M @ f), {g: v for g, v in kF.items() if grade(g) in (1, 2)})


# =============================================================================
# Plate 08 - phase conjugation is time reversal: reversion on the cube
# =============================================================================
def test_08_conjugate_windings_and_reversion():
    for m in range(1, 6):
        a = np.exp(2j * np.pi * m * np.arange(6) / 6) / np.sqrt(6)
        b = a.conj()
        cur = lambda x: np.imag(np.conj(x) * np.roll(x, -1))
        np.testing.assert_allclose(abs(a)**2, abs(b)**2)
        np.testing.assert_allclose(cur(a), -cur(b), atol=1e-15)
    rev = {k: (-1) ** (grade(k) * (grade(k) - 1) // 2) for k in range(8)}
    assert [k for k in range(8) if rev[k] == -1] == [3, 5, 6, 7]          # bivectors and I flip
    rng = np.random.default_rng(6)
    e, b = rng.normal(size=3), rng.normal(size=3)
    Fr = {k: rev[k] * v for k, v in field(e, b).items()}
    assert close(Fr, field(e, -b))                                        # E kept, B reversed
    z = circular((1, 2, -1)) * np.exp(0.4j)
    np.testing.assert_allclose(axial(z.conj()), -axial(z))
    np.testing.assert_allclose(abs(S @ z.conj())**2, abs(S @ z)**2)


# =============================================================================
# Plate 09 - the cube's corners are a Fano plane; Proof 26's 21 are three of them
# =============================================================================
def test_09_fano_plane_on_the_cube():
    pts = range(1, 8)
    lines = {frozenset((a, b, a ^ b)) for a in pts for b in pts if a < b}
    assert len(lines) == 7
    assert frozenset((3, 5, 6)) in lines                                  # TetA's bivectors: one line
    assert not any(l <= {1, 2, 4, 7} for l in lines)                      # TetB's four: no three collinear
    rot = lambda k: ((k << 1) | (k >> 2)) & 7                              # x -> y -> z on the bits
    assert {frozenset(map(rot, l)) for l in lines} == lines and rot(7) == 7


GF4_MUL = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]


def pg2(q_elems, mul):
    vecs = [v for v in it.product(q_elems, repeat=3) if any(v)]
    points, seen = [], set()
    for v in vecs:
        if v in seen:
            continue
        orbit = {tuple(mul[c][x] for x in v) for c in q_elems if c}
        seen |= orbit
        points.append(frozenset(orbit))
    return points


def test_09_proof26_plane_is_three_fano_planes():
    P = pg2(range(4), GF4_MUL)
    assert len(P) == 21 == 1 + 4 + 16
    dot = lambda u, v: [0, 1, 2, 3].__getitem__(
        GF4_MUL[u[0]][v[0]] ^ GF4_MUL[u[1]][v[1]] ^ GF4_MUL[u[2]][v[2]])
    rep = [min(p) for p in P]
    lines = [frozenset(i for i, r in enumerate(rep) if dot(r, d) == 0) for d in rep]
    assert all(len(l) == 5 for l in lines)

    def baer(sub):
        return all(len(sub & l) in (1, 3) for l in lines)

    rational = frozenset(i for i, r in enumerate(rep) if set(r) <= {0, 1})
    assert len(rational) == 7 and baer(rational)                          # the binary points: a Fano plane
    rest = sorted(set(range(21)) - rational)
    found = [frozenset(c) for c in it.combinations(rest, 7) if baer(frozenset(c))]
    partition = [(a, b) for a, b in it.combinations(found, 2) if not a & b]
    assert partition                                                      # 21 = 7 + 7 + 7


# =============================================================================
# Plate 10 - the flywheel is four vortex tubes through the Field Origin
# =============================================================================
@pytest.mark.parametrize('axis', [(1, 0, 0), (1, 2, -1), (0.3, -0.4, 0.9)])
def test_10_four_tubes_through_the_origin(axis):
    z = circular(axis)
    j, _ = current_read(z, 1.0, 0.0)
    A0, C = 1 / 16, axial(z)
    jA, jB = j[:4], j[4:]
    np.testing.assert_allclose(jB, -jA, atol=1e-15)                        # constant circulation along each tube
    np.testing.assert_allclose(jA, A0 * S @ C, atol=1e-15)                 # tube strength = s_i . C
    np.testing.assert_allclose(S.T @ jA / (4 * A0), C, atol=1e-14)          # four tubes rebuild the rotation
    assert np.isclose(j.sum(), 0)


def test_10_11_one_tetrahedral_tensor():
    d = np.einsum('ia,ib,ic->abc', S, S, S)
    for a, b, c in it.product(range(3), repeat=3):
        assert d[a, b, c] == (4 if len({a, b, c}) == 3 else 0)


# =============================================================================
# Plate 11 - twelve chamber-matched neighbours from four active directions
# =============================================================================
def test_11_twelve_directions_are_the_edge_neighbours():
    q = {tuple(S[i] - S[j]) for i in range(4) for j in range(4) if i != j}
    edge_nbrs = {c for c in it.product([-2, 0, 2], repeat=3) if np.count_nonzero(c) == 2}
    assert q == edge_nbrs and len(q) == 12


def test_11_contact_chambers_of_the_26_neighbours():
    kinds = {}
    for c in it.product([-2, 0, 2], repeat=3):
        if not any(c):
            continue
        c = np.array(c)
        shared = [np.array(s) for s in CORNERS if np.all(np.abs(np.array(s) - c) <= 1)]
        matched = [np.prod(s) == np.prod(s - c) for s in shared]
        kinds.setdefault(int(np.count_nonzero(c)), set()).add(tuple(matched))
    assert kinds == {1: {(False,) * 4}, 2: {(True, True)}, 3: {(False,)}}


def test_11_source_second_order_is_the_tetrahedral_tensor():
    rng = np.random.default_rng(7)
    z = rng.normal(size=3) + 1j * rng.normal(size=3)
    d = np.array([.3, -.7, .5]); d /= np.linalg.norm(d)
    ratios = []
    for eps in (1e-2, 5e-3, 2.5e-3):
        k = eps * d
        pred = 4j * (k @ z) - 4 * (z[0] * k[1] * k[2] + z[1] * k[2] * k[0] + z[2] * k[0] * k[1])
        ratios.append(abs(source_factor(z, k) - pred) / eps**3)
    assert max(ratios) < 5 and abs(ratios[-1] - ratios[-2]) < 1e-2 * ratios[-1]
