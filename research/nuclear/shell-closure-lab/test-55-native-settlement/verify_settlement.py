"""Exact reduction of the inherited 33-site graph, with independent dynamics checks."""
import csv
import sys
from pathlib import Path

import numpy as np
import sympy as sp

HERE = Path(__file__).resolve().parent
LAB = HERE.parent
sys.path.insert(0, str(LAB.parents[1]/"hadamard-null-cone-vortex-flywheel/closure-audit"))
sys.path.insert(0, str(LAB/"test-34-four-gains"))
import stage_vii as sv
from verify_gains import save

TRIAL = 2.17174554  # Paper XI per polynomial increment, no derived conversion to this graph
X = np.array([5., 15., -4.])/np.sqrt(616)


def target():
    with (LAB/"test-44-oxygen-screening/drives.csv").open() as f:
        q = {int(r["n"]): sp.Rational(r["Q"]) for r in csv.DictReader(f)}
    return float(2*q[3]-q[4])


def states():
    w = (-1+1j*np.sqrt(3))/2
    for name, phase in zip(("standing", "winding", "reverse"), (1, w, w.conjugate())):
        yield name, np.array([1, phase, phase**2], complex)/np.sqrt(3)
    yield "native_axis_pair", sv.Z


def exact(a):
    return sp.Matrix([[sp.Rational(str(v)) for v in row] for row in a])


def blocks(eta):
    b = sp.zeros(33, 9)
    for (s, i, j), k in sv.outer.items():
        for a in range(3):
            b[k, 3*a] = int(eta**s*sv.S[i, a])
            b[k, 3*a+1] = int(eta**s*sv.S[j, a])
    for (s, i), k in sv.inner.items():
        for a in range(3):
            b[k, 3*a+2] = int(eta**s*sv.S[i, a])
    return b


def certify():
    g, a, c, h, v = map(exact, (sv.G, sv.A, sv.C, sv.H0, sv.V))
    x = sp.Matrix([5, 15, -4])/sp.sqrt(616)
    chi = sp.Rational(59, 308)
    assert float(chi) == sv.CHI and x.dot(g*x) == 1 and x.dot(g*c*x)/2 == chi
    assert (a+c)*x == sp.Rational(11, 10)*x
    assert (g*c).is_symmetric() and (g*a).is_symmetric()
    assert blocks(1).T*blocks(-1) == sp.zeros(9)
    for eta in (1, -1):
        b = blocks(eta)
        assert b.T*b == 8*sp.kronecker_product(sp.eye(3), g)
        assert h*b == b*sp.kronecker_product(sp.eye(3), a)
        assert v*b == b*sp.kronecker_product(sp.eye(3), eta*c)
        for _, z in states():
            np.testing.assert_allclose(np.array(b, float)@np.kron(z, X)/np.sqrt(8),
                                       sv.embed(z, eta < 0)@X, atol=1e-15)


def main():
    certify()
    rows = []
    for name, z in states():
        p = sv.embed(z)@X
        u = np.vdot(p, sv.V@p).real/2
        assert abs(u-sv.CHI) < 1e-14
        for t in (0.01, 1, 100):
            assert abs(sv.gain(u, t)-1) < 1e-14
            assert np.linalg.norm(sv.rhs(p, t)+1.1j*p) < 1e-13
            assert abs(sv.energy(p, t)-sv.energy(sv.B@X, t)) < 1e-13
        moment = sv.core_moment(p, 1)
        spin = np.cross(z.conj(), z).imag
        np.testing.assert_allclose(moment, -4*X[2]**2/9*spin, atol=1e-14)
        rows.append(dict(mode=name, norm=float(np.vdot(p, p).real), overlap=float(u),
                         energy_t1=float(sv.energy(p)), current_norm=float(np.linalg.norm(moment)),
                         **{f"moment_{a}": float(m) if abs(m)>1e-14 else 0.
                            for a, m in zip("xyz", moment)}))
    save(HERE/"native.csv", rows)
    print("Exact graph identities passed in both parities. Fixed-profile energy split = 0.")


if __name__ == "__main__":
    main()
