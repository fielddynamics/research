"""Exploration: a circular field read through the tetrad's four coupling ports.

Paper V draws a spherical Field Envelope (signature pi) around a tetrahedral Field
Chamber whose four faces are the Coupling Ports, and converts between them with the
Port Ratio sqrt(k/pi). Paper IV uses that ratio to obtain the electron mass from H.
This file builds the picture as an exact model and checks what it gives.

Units: the cube is [-1, 1]^3. One tetrahedron has vertices s_i (the sign vectors with
product +1); its four faces are the ports. Face i is opposite s_i, lies in the plane
s_i . x = -1 and has outward unit normal n_i = -s_i / sqrt(3). The other tetrahedron
has vertices -s_i. Their overlap is the central octahedron |x| + |y| + |z| <= 1.

All checks are exact (sympy) except the two electron-mass values, which use CODATA
constants. Run: python -m pytest -q test_four_port_field.py
"""
import itertools
import math

import sympy as sp

S = [sp.Matrix(v) for v in [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]]
N = [-s / sp.sqrt(3) for s in S]                                  # outward port normals
K, Dm = 4, 3


def zero(e):
    return sp.simplify(e) == 0


def solid_angle(a, b, c):
    """Solid angle of the triangle abc seen from the origin (Van Oosterom and Strackee, 1983)."""
    na, nb, nc = [sp.sqrt(v.dot(v)) for v in (a, b, c)]
    num = sp.Abs(a.dot(b.cross(c)))
    den = na * nb * nc + a.dot(b) * nc + a.dot(c) * nb + b.dot(c) * na
    return 2 * sp.atan2(num, den)


def port(i):
    return [S[j] for j in range(4) if j != i]


# ----------------------------------------------------------- A. the model
def test_A1_three_nested_spheres():
    """Port planes touch the sphere of radius 1/sqrt(3); the octahedral core's six vertices,
    which are the tetrahedra's edge midpoints and the cube's face centres, lie on the sphere of
    radius 1; the eight tips of the stellated octahedron, the cube's corners, lie on radius sqrt(3)."""
    for i in range(4):
        assert zero(abs(S[i].dot(sp.zeros(3, 1)) + 1) / sp.sqrt(S[i].dot(S[i])) - 1 / sp.sqrt(3))
    mids = {tuple((S[a] + S[b]) / 2) for a, b in itertools.combinations(range(4), 2)}
    assert mids == {(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)}
    corners = [sp.Matrix(v) for v in itertools.product((-1, 1), repeat=3)]
    assert set(map(tuple, S)) | {tuple(-s) for s in S} == set(map(tuple, corners))
    assert all(c.dot(c) == 3 for c in corners)


def test_A2_each_port_takes_exactly_pi_of_the_sphere():
    """So 4 pi = K pi, and a point mass at the centre sends a flux pi G m through each port."""
    omegas = [sp.nsimplify(sp.simplify(solid_angle(*port(i)))) for i in range(4)]
    assert omegas == [sp.pi] * 4
    assert sum(omegas) == 4 * sp.pi
    assert sum(N, sp.zeros(3, 1)) == sp.zeros(3, 1)             # the four ports are balanced


def test_A3_a_displaced_source_writes_its_position_into_the_four_port_fluxes():
    """Moving the source by delta changes port i's share to pi + 4 n_i . delta at first order (in
    these units); the four changes sum to zero (Gauss) and the four of them give delta back exactly,
    delta = (3/16) sum_i dOmega_i n_i, because the ports form a tight frame."""
    d = sp.Matrix(sp.symbols("d1:4", real=True))
    eps = sp.Symbol("eps")
    first = []
    for i in range(4):
        Om = solid_angle(*[v - eps * d for v in port(i)])
        first.append(sp.simplify(sp.diff(Om, eps).subs(eps, 0)))
        assert zero(first[-1] - 4 * N[i].dot(d))
    assert zero(sum(first))
    rebuilt = sp.Rational(3, 16) * sum((first[i] * N[i] for i in range(4)), sp.zeros(3, 1))
    assert all(zero(rebuilt[a] - d[a]) for a in range(3))


# --------------------------------------- B. what four ports read exactly
def test_B1_four_ports_read_every_quadratic_quantity_of_the_sphere_exactly():
    """Weighting each port by its solid angle pi, the ports reproduce the sphere's zeroth, first and
    second moments: sum pi = 4 pi, sum pi n = 0, sum pi n n^T = (4 pi / 3) I. So any quantity quadratic
    in the field direction reads the same through the four ports as over the whole sphere: the
    tetrahedron is a spherical 2-design (Delsarte, Goethals and Seidel, 1977)."""
    M2 = sum((sp.pi * n * n.T for n in N), sp.zeros(3))
    assert M2 == sp.Rational(4, 3) * sp.pi * sp.eye(3)
    Q = sp.Matrix(3, 3, lambda a, b: sp.Symbol(f"q{min(a, b)}{max(a, b)}"))
    ports = sum(sp.pi * (n.T * Q * n)[0] for n in N)
    th, ph = sp.symbols("theta phi")
    u = sp.Matrix([sp.sin(th) * sp.cos(ph), sp.sin(th) * sp.sin(ph), sp.cos(th)])
    sphere = sp.integrate(sp.integrate(sp.expand((u.T * Q * u)[0] * sp.sin(th)), (ph, 0, 2 * sp.pi)),
                          (th, 0, sp.pi))
    assert zero(ports - sphere)


def test_B2_at_third_order_one_chamber_is_handed_and_both_together_are_not():
    """The cubic moment sum pi n_a n_b n_c with a, b, c all different is -4 pi / (3 sqrt 3) for these
    ports and +4 pi / (3 sqrt 3) for the other chamber's; over the sphere it is zero, and the eight
    ports of both chambers (the cube's corners, a 3-design) give zero. This is the chiral read of
    the mountain-scale proof (Theorem 7)."""
    cub = lambda ns: sum(sp.pi * n[0] * n[1] * n[2] for n in ns)
    other = [-n for n in N]
    assert zero(cub(N) + 4 * sp.pi / (3 * sp.sqrt(3)))
    assert zero(cub(other) - 4 * sp.pi / (3 * sp.sqrt(3)))
    assert zero(cub(N) + cub(other))


def test_B3_a_rotating_field_drives_the_ports_like_a_balanced_four_phase_stator():
    """A vector turning in a plane, v = x cos wt + y sin wt, gives four port signals n_i . v that sum to
    zero at every instant and give v back exactly. With q_i = s_i . (x + i y), the phase wedge
    Im(conj(q_i) q_j) of Proof 24 equals (s_i x s_j) . (x x y): the turning vector's axis, read on
    the six edges. Nothing moves in the ports; the phase lag carries the rotation."""
    x = sp.Matrix(sp.symbols("x1:4", real=True))
    y = sp.Matrix(sp.symbols("y1:4", real=True))
    t = sp.Symbol("t", real=True)
    v = x * sp.cos(t) + y * sp.sin(t)
    sig = [n.dot(v) for n in N]
    assert zero(sum(sig))
    back = sp.Rational(3, 4) * sum((sig[i] * N[i] for i in range(4)), sp.zeros(3, 1))
    assert all(zero(back[a] - v[a]) for a in range(3))
    q = [s.dot(x) + sp.I * s.dot(y) for s in S]
    for i, j in itertools.product(range(4), range(4)):
        assert zero(sp.im(sp.conjugate(q[i]) * q[j]) - S[i].cross(S[j]).dot(x.cross(y)))


# ---------------------------------------------------- C. the port ratio
def test_C1_no_quadratic_read_produces_a_port_ratio():
    """Because of B1, the conversion factor between the sphere and the four ports is exactly 1 for
    every quadratic quantity: energy densities |g|^2, second moments, Newtonian and curvature
    parts. A factor sqrt(K/pi) cannot come from a quadratic read; it needs a non-quadratic one, or a
    comparison between different objects."""
    g = sp.Matrix(sp.symbols("g1:4", real=True))
    ports = sum(sp.pi * (n.dot(g))**2 for n in N)
    assert zero(ports - sp.Rational(4, 3) * sp.pi * g.dot(g))   # = integral of (u.g)^2 over the sphere
    # A non-quadratic read, the unsigned flux sum |n . u|, differs by an algebraic factor: equal along a
    # port normal, 2/sqrt(3) along a cube axis. The sphere gives 2 pi (Archimedes: 2 pi times the
    # integral of |t| over [-1, 1]); the ports give pi times an algebraic sum. No sqrt(pi) appears.
    t = sp.Symbol("t", real=True)
    sphere_abs = 2 * sp.pi * sp.integrate(sp.Abs(t), (t, -1, 1))
    along_port = sum(sp.pi * sp.Abs(n.dot(N[0])) for n in N)
    along_axis = sum(sp.pi * sp.Abs(n.dot(sp.Matrix([1, 0, 0]))) for n in N)
    assert zero(along_port / sphere_abs - 1)
    assert zero(along_axis / sphere_abs - 2 / sp.sqrt(3))


def test_C2_K_over_pi_is_a_cube_face_over_the_fields_cross_section():
    """The sphere of radius 1 through the octahedral core's vertices is the cube's insphere. Its
    shadow on a cube face is a disc of area pi; the face has area 2^(D-1). That equals D + 1 = K exactly
    when 2^D = 2(D + 1), the closure condition that selects D = 3. So K/pi = face / shadow, and
    sqrt(K/pi) = 2/sqrt(pi) is the face's side over the side of a square with the shadow's area."""
    for Dd in range(1, 11):
        assert (2**(Dd - 1) == Dd + 1) == (2**Dd == 2 * (Dd + 1)) == (Dd == 3)
    face, shadow = sp.Integer(2)**(Dm - 1), sp.pi * 1**2
    assert face == K
    assert zero(sp.sqrt(face / shadow) - 2 / sp.sqrt(sp.pi))
    assert abs(float(2 / sp.sqrt(sp.pi)) - 1.1284) < 1e-4


def test_C3_other_natural_ratios_of_the_same_model_are_different():
    """Look-elsewhere control. The same model offers other sphere-to-polyhedron ratios: cube volume or
    surface over the insphere's, and the cube's mean shadow over the insphere's shadow (Cauchy), all
    6/pi; the tetrahedron's mean shadow over that disc, 2 sqrt(3)/pi. The face ratio K/pi is singled out
    only by reading along a cube axis, so selecting it is a choice the model does not make."""
    vol, surf, mean_shadow_cube = sp.Integer(8), sp.Integer(24), sp.Integer(24) / 4
    tet_surface = 4 * sp.sqrt(3) / 4 * (2 * sp.sqrt(2))**2
    ratios = {"volume": vol / (sp.Rational(4, 3) * sp.pi), "surface": surf / (4 * sp.pi),
              "cube mean shadow": mean_shadow_cube / sp.pi, "tetrahedron mean shadow": tet_surface / 4 / sp.pi,
              "cube face": sp.Integer(4) / sp.pi}
    assert zero(ratios["volume"] - 6 / sp.pi) and zero(ratios["surface"] - 6 / sp.pi)
    assert zero(ratios["cube mean shadow"] - 6 / sp.pi)
    assert zero(ratios["tetrahedron mean shadow"] - 2 * sp.sqrt(3) / sp.pi)
    assert len({sp.nsimplify(r) for r in ratios.values()}) == 3


# ------------------------------------------------ D. the electron mass
def test_D1_the_two_electron_mass_calculations():
    """Paper IV: m_e = (H e^4 sqrt(k/pi) / (2 pi k^2 G (4 pi eps0)^2 c^3))^(1/3) gives 9.100e-31 kg at
    H = 70 km/s/Mpc, 0.10% below CODATA. The a0 route, m_e = (a0 alpha^2 hbar^2 / (K^2 G c^2))^(1/3),
    gives 9.097e-31 kg at a0 = 1.22e-10 m/s^2, 0.14% below."""
    e, eps0, G, c = 1.602176634e-19, 8.8541878128e-12, 6.6743e-11, 299792458.0
    hbar, alpha, me = 1.054571817e-34, 7.2973525693e-3, 9.1093837015e-31
    H = 70.0e3 / 3.0856775814913673e22
    m4 = (H * e**4 * math.sqrt(K / math.pi) / (2 * math.pi * K**2 * G * (4 * math.pi * eps0)**2 * c**3)) ** (1 / 3)
    ma = (1.22e-10 * alpha**2 * hbar**2 / (K**2 * G * c**2)) ** (1 / 3)
    assert abs(m4 / me - 1 + 0.0010) < 1e-4
    assert abs(ma / me - 1 + 0.0014) < 1e-4
