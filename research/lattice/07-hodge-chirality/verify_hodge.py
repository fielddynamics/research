#!/usr/bin/env python3
"""Lattice 07. Build both incidences from geometry, before introducing any spin matrix.

Run with Python 3, SymPy and NumPy. All exact comparisons raise explicitly.
The numerical experiments at the end are controls, not additional proofs.
"""
from itertools import combinations, permutations, product

import numpy as np
import sympy as sp


def block(h):
    """Symmetric interaction for a map from the first space to the second."""
    m, n = h.shape
    return sp.zeros(n).row_join(h.T).col_join(h.row_join(sp.zeros(m)))


def realify(h):
    a, b = h.as_real_imag()
    return a.row_join(-b).col_join(b.row_join(a))


def cross(x):
    a, b, c = x
    return sp.Matrix([[0, -c, b], [c, 0, -a], [-b, a, 0]])


def geometry():
    # Corner labels of the preprint. Midpoints in order 01,02,03,23,13,12.
    s = sp.Matrix([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])
    pairs = [(0, 1), (0, 2), (0, 3), (2, 3), (1, 3), (1, 2)]
    r = sp.Matrix(4, 6, lambda i, j: int(i in pairs[j]))
    v = r.T * s / 2
    signs = s.col_join(-s)
    edges = [(i, j) for i, j in combinations(range(6), 2)
             if v.row(i).dot(v.row(j)) == 0]
    l, d = sp.zeros(6, 12), sp.zeros(12, 8)
    for e, (i, j) in enumerate(edges):
        l[i, e], l[j, e] = -1, 1
    for k in range(8):
        normal = signs.row(k)
        face = [i for i in range(6) if v.row(i).dot(normal) == 1]
        a, b, c = [v.row(i) for i in face]
        if (b - a).cross(c - a).dot(normal) < 0:
            face.reverse()
        for i, j in zip(face, face[1:] + face[:1]):
            e = edges.index((min(i, j), max(i, j)))
            d[e, k] = 1 if i < j else -1
    return s, r, v, signs, l, d


def local_map(x, v, l, d):
    # Average the scalar values at the two ends of each edge.
    w = sp.diag(*list(abs(l).T * v * x / 2))
    return d.T * w * l.T, w


class Checks:
    def __init__(self):
        self.count = 0

    def equal(self, name, a, b):
        err = a - b
        if isinstance(err, sp.MatrixBase):
            ok = all(sp.simplify(t) == 0 for t in err)
        else:
            ok = sp.simplify(err) == 0
        if not ok:
            raise AssertionError(f"{name}: {err}")
        self.count += 1
        print(f"{self.count:02d}  PASS  {name}")


def exact():
    tests = Checks()
    eq = tests.equal
    s, r, v, signs, l, d = geometry()
    t, u, f = s / 2, v / sp.sqrt(2), signs / sp.sqrt(8)
    x = sp.Matrix(sp.symbols("x y z", real=True))
    r2 = x.dot(x)
    h, w = local_map(x, v, l, d)
    n = cross(x)
    eq("outward face boundaries close", l * d, sp.zeros(6, 8))
    eq("Hadamard contrast isometry", t.T * t, sp.eye(3))
    eq("odd midpoint isometry", u.T * u, sp.eye(3))
    eq("face dipole isometry", f.T * f, sp.eye(3))
    eq("normalized preprint corner transfer", r * u / sp.sqrt(2), t)
    eq("vertex Hodge stiffness", l * l.T * u, 4 * u)
    eq("face Hodge stiffness", d.T * d * f, 2 * f)
    eq("constant shift makes no mixed work", d.T * (w + sp.eye(12)) * l.T, h)
    eq("constant midpoint input drops out", h * sp.ones(6, 1), sp.zeros(8, 1))
    eq("face response to all odd midpoint probes", h * u, f * n)
    eq("adjoint sends face dipoles back into odd midpoints", h.T * f, -u * n)
    p = h * r.T / sp.sqrt(2)
    eq("full eight-by-four identity before projection", p, f * n * t.T)
    eq("aligned probe is silent", p * t * x, sp.zeros(8, 1))
    j = block(p)
    basis = sp.diag(t, f)
    spin = sp.I * n
    eq("realified spin on all twelve port variables", j, basis * realify(spin) * basis.T)
    eq("cubic identity for every field", j**3, r2 * j)
    eq("two positive and two negative nonzero eigenvalues for r > 0", sp.trace(j**2), 4*r2)
    eq("cross-product norm", cross(x).T * cross(x), r2*sp.eye(3) - x*x.T)
    # Real space reflection changes the sign of the oriented face coordinates.
    for perm in permutations(range(3)):
        for signs3 in product((-1, 1), repeat=3):
            o = sp.diag(*signs3) * sp.eye(3)[list(perm), :]
            a = sp.diag(o, o.det() * o)
            if a * realify(spin) * a.T != realify(sp.I * cross(o * x)):
                raise AssertionError("polar/axial covariance")
    print("    PASS  all 48 signed axis permutations, including reflections")

    # Retain every midpoint variable. This negative control is computed from H,
    # without first imposing the dipole ansatz on the vertex/face spaces.
    e = abs(u)
    g = sp.Matrix([[b*c, c*a, a*b] for a, b, c in signs.tolist()]) / sp.sqrt(8)
    pi = sp.eye(3) - sp.ones(3)/3
    lap = 8*sp.eye(6) - r.T*r
    eq("even traceless midpoint sector is invisible", r*e*pi, sp.zeros(4, 3))
    eq("cavity projector", e*pi*e.T, sp.eye(6)-r.T*(r*r.T).inv()*r)
    eq("cavity eigenvalue eight", lap*e*pi, 8*e*pi)
    eq("transmitting midpoint eigenvalue six", lap*u, 6*u)
    eq("scalar midpoint eigenvalue two", lap*sp.ones(6, 1), 2*sp.ones(6, 1))
    b = -sp.diag(*list(x))*cross(sp.ones(3, 1))
    eq("full decomposition with face grade two", h, f*n*u.T + g*b*e.T)
    eq("constant part of even sector is silent", b*pi, b)
    eq("face grade two is orthogonal to grade one", f.T*g, sp.zeros(3))
    eq("face grade two isometry", g.T*g, sp.eye(3))
    z = sp.Symbol("zeta")
    q = sum(x[i]**2*x[k]**2 for i, k in combinations(range(3), 2))
    eq("additional squared singular values", (b.T*b).charpoly(z).as_expr(),
       z*(z**2 - 2*r2*z + 3*q))
    eq("axis cavity squared values", (b.T*b).subs(dict(zip(x, [1, 0, 0]))).charpoly(z).as_expr(),
       z**2*(z-2))
    eq("diagonal cavity squared values", (b.T*b).subs(dict(zip(x, [1/sp.sqrt(3)]*3))).charpoly(z).as_expr(),
       z*(z-1)**2)
    # The whole weighted square has the same compression but does not close.
    a = l.T.row_join(d)
    y = sp.diag(u, f)
    whole = a.T*w*a
    eq("compression of full weighted square", y.T*whole*y, realify(spin))
    leak = (sp.eye(14)-y*y.T)*whole*y
    eq("full weighted square leaks", sp.trace(leak.T*leak), 8*r2)
    eq("cross-degree interaction closes exactly", block(h)*y, y*realify(spin))

    # Paired weak-field stability on the enlarged Gaussian space.
    eps = sp.Symbol("eta", real=True)
    h_extra = h*(u*u.T + eps*e*pi*e.T)
    eq("weighting only the cavity keeps the dipole", h_extra*u, f*n)
    eq("enlarged squared trace", sp.trace(block(h_extra)**2), 4*(1+eps**2)*r2)
    tau = sp.Symbol("tau", positive=True)
    gain_t = tau-sp.log(1+tau)
    eq("one-sided quadratic coefficient", sp.limit(gain_t/tau**2, tau, 0), sp.Rational(1, 2))
    eq("cubic residual after quadratic cancellation",
       sp.limit((tau**2/2-gain_t)/tau**3, tau, 0), sp.Rational(1, 3))
    # Spectral calculus on the REAL Gaussian space (no complex constraint).
    radius = sp.Symbol("r", positive=True)
    # Dummy unit axis from a rational parameterization of the sphere.
    a0, b0 = sp.symbols("a b", real=True)
    vec = sp.Matrix([2*a0, 2*b0, 1-a0**2-b0**2])/(1+a0**2+b0**2)
    eq("unit axis", vec.dot(vec), 1)
    k = sp.I * cross(vec)
    plus = (sp.eye(3) - vec*vec.T + k)/2
    minus = plus.conjugate()
    eq("positive circular projector", plus*plus, plus)
    eq("helicity complementarity", plus*minus, sp.zeros(3))
    eq("spin resolution", plus-minus, k)
    eq("unit circular trace", sp.trace(plus), 1)
    eq("three chiral reads", sp.Matrix([sp.trace(plus*sp.I*cross(sp.eye(3).col(i))) for i in range(3)]), vec)
    pp = t*t.T
    axial = t*vec*vec.T*t.T
    eq("face read contains transverse projector and rotation", 2*t*plus*t.T,
       pp-axial+sp.I*t*cross(vec)*t.T)
    beta = radius/(1+radius)
    m = beta*plus
    sigma = sp.eye(3)+radius*plus
    eq("inverse precision", (sp.eye(3)-m)*sigma, sp.eye(3))
    eq("KKT dual slack", sigma-sp.eye(3)-radius*k, radius*minus)
    cost = -beta-sp.log(1-beta)
    gain = radius-sp.log(1+radius)
    eq("Jeffreys equality", cost+gain, radius*beta)
    eq("radial flux", sp.diff(radius**2/2-gain, radius), radius*beta)
    eq("two directions realize the conditional precision",
       sigma, sp.eye(3) + radius*plus.conjugate().T*plus)
    print(f"Exact identities passed: {tests.count}.")
    return s, r, v, signs, l, d


def numerical(graph):
    """Independent dense diagonalizations and arbitrary noncommuting probes."""
    _, r, v, _, l, d = (np.array(m, float) for m in graph)
    rng = np.random.default_rng(7041)
    eye = np.eye(12)

    def operator(x, corners=True):
        h = d.T @ np.diag(abs(l).T @ v @ x/2) @ l.T
        if corners:
            h = h @ r.T / np.sqrt(2)
        return np.block([[np.zeros((h.shape[1],)*2), h.T],
                         [h, np.zeros((8, 8))]])

    generators = np.stack([operator(e) for e in np.eye(3)])

    def read(m):
        return np.einsum("kij,ji->k", generators, m)/2

    def entropy(m):
        sign, ld = np.linalg.slogdet(eye-m)
        if sign != 1:
            raise AssertionError("invalid precision")
        return (-np.trace(m)-ld)/2

    def gain(t):
        return t-np.log1p(t)

    def eliminate(x, corners=True):
        vals = np.maximum(np.linalg.eigvalsh(operator(x, corners)), 0)
        return gain(vals).sum()/2

    def close(a, b):
        np.testing.assert_allclose(a, b, rtol=2e-9, atol=2e-10)

    largest_error = 0.
    for j in range(256):
        x = rng.standard_normal(3)
        x *= (0 if j == 0 else 10**rng.uniform(-3, 2)) / np.linalg.norm(x)
        radius = np.linalg.norm(x)
        a = operator(x)
        values, basis = np.linalg.eigh(a)
        pos = np.maximum(values, 0)
        m = (basis * (pos/(1+pos))) @ basis.T
        slack = np.linalg.inv(eye-m) - eye - a
        close(slack@m, 0)
        if np.linalg.eigvalsh(slack)[0] < -1e-9:
            raise AssertionError("negative KKT multiplier")
        close(read(m), x/(1+radius))
        close(read(np.linalg.inv(eye-m)), x)
        close(entropy(m)-np.trace(m@a)/2, -gain(radius))
        close(eliminate(x), gain(radius))
        largest_error = max(largest_error, abs(eliminate(x)-gain(radius)))
        # Two observation rows reproduce the full conditional covariance.
        obs = np.sqrt(pos[-2:])[:, None]*basis[:, -2:].T
        conditional = eye - obs.T @ np.linalg.solve(np.eye(2)+obs@obs.T, obs)
        close(conditional, eye-m)
        # A general admissible real M need not commute with A or be complex-linear.
        orth, _ = np.linalg.qr(rng.standard_normal((12, 12)))
        trial = (orth * rng.uniform(0, .99, 12)) @ orth.T
        b = np.linalg.norm(read(trial))
        if b >= 1 or entropy(trial) < -b-np.log1p(-b)-1e-10:
            raise AssertionError("fixed-current lower bound")
        if entropy(trial)-read(trial)@x < -gain(radius)-1e-10:
            raise AssertionError("work bound")
        # Check the unfiltered extra block independently of the exact expansion.
        pair = sum(x[i]**2*x[k]**2 for i, k in combinations(range(3), 2))
        split = np.sqrt(max(0, radius**4-3*pair))
        extra = np.sqrt(np.maximum(0, radius**2+np.array([-split, split])))
        close(eliminate(x, False), gain(radius)+gain(extra).sum()/2)

    print("PASS  256 dense real KKT, conditioning and noncommuting trial checks (seed 7041)")
    print(f"Maximum absolute error in reduced gain: {largest_error:.2e}")
    print("Unit drive                    axis       body diagonal")
    axis, diag = np.eye(3)[0], np.ones(3)/np.sqrt(3)
    for corners, name in [(True, "corner gain"), (False, "full midpoint gain")]:
        g1, g2 = eliminate(axis, corners), eliminate(diag, corners)
        print(f"{name:24s}  {g1:.9f}  {g2:.9f}")
        close(g1, gain(1.) + (0 if corners else gain(np.sqrt(2))/2))
        close(g2, gain(1.) * (1 if corners else 2))
    # General symmetric extension, with no requirement of paired eigenvalues.
    for _ in range(64):
        x = rng.standard_normal(3)
        a = operator(x)
        z = rng.standard_normal((12, 3))/4
        b = rng.standard_normal((3, 3))/4
        b = (b+b.T)/2
        c = np.block([[a, z], [z.T, b]])
        vals = np.linalg.eigvalsh(c)
        curvature = 2*x@x - (np.maximum(vals, 0)@np.maximum(vals, 0)
                              + np.minimum(vals, 0)@np.minimum(vals, 0))/2
        close(curvature, -np.sum(z*z)-np.sum(b*b)/2)
        if curvature >= 0:
            raise AssertionError("stability obstruction")
        # Evaluate the two reduced energies at finite, small drive.
        tau = 1e-6
        two_energies = tau**2*(x@x) - gain(abs(vals)*tau).sum()/2
        if two_energies >= 0 or abs(2*two_energies/tau**2-curvature) > 1e-3:
            raise AssertionError("finite drive stability control")
    print("PASS  64 independent extra-block stability controls, both drive signs")
    print("All checks passed.")


if __name__ == "__main__":
    numerical(exact())
