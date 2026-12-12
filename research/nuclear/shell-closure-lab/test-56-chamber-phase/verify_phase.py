"""Relative chamber phase, stationary controls, and symmetry audit."""
import sys
from pathlib import Path

import numpy as np
import sympy as sp
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/"test-55-native-settlement"))
from verify_settlement import TRIAL, X, exact, save, states, sv, target

Y = np.array([1., 3., 0.])/np.sqrt(24)
SWAP = np.eye(33)
SIDE = []
for mapping in (sv.outer, sv.inner):
    for (s, *idx), k in mapping.items():
        SWAP[k] = np.eye(33)[mapping[(1-s, *idx)]]
        if s:
            SIDE.append(k)


def state(z, x, angle):
    p = sv.embed(z)@x
    p[SIDE] *= np.exp(1j*angle)
    return p


def stationary_gap(t):
    return 1-sv.energy(sv.B@X, t)


def main():
    for m in (sv.H0, sv.V):
        assert np.array_equal(m@SWAP, SWAP@m)
    assert np.array_equal(SWAP@SWAP, np.eye(33))
    a, g, c = map(exact, (sv.A, sv.G, sv.C))
    y = sp.Matrix([1, 3, 0])/sp.sqrt(24)
    assert a*y == y and y.dot(g*y) == 1 and y.dot(g*c*y)/2 == -sp.Rational(1, 12)
    l = sp.Symbol("l")
    assert a.charpoly(l).as_expr().expand() == ((l-1)*(l*l+sp.Rational(119,10)*l+sp.Rational(78,10))).expand()
    assert np.linalg.norm(sv.A@X-X) > 0.1
    rows = []
    for name, x in (("X", X), ("Y", Y)):
        for deg in (0, 45, 90, 135, 180, -90):
            d = np.deg2rad(deg)
            for _, z in states():
                p = state(z, x, d)
                u = np.vdot(p, sv.V@p).real/2
                assert abs(u-np.cos(d)*(x@sv.G@sv.C@x)/2) < 1e-14
                even = np.linalg.norm((p+SWAP@p)/2)**2
                assert abs(even-np.cos(d/2)**2) < 1e-14
                rhs = sv.rhs(p)
                assert abs(np.vdot(SWAP@p, rhs).real) < 1e-14
                if abs(deg) == 90:
                    assert np.linalg.norm(rhs+1j*sv.H0@p) < 1e-13
                freq = np.vdot(p, 1j*rhs).real
                residual = np.linalg.norm(rhs+1j*freq*p)
                assert (residual < 1e-12) == (deg % 180 == (0 if name == "X" else 90))
            rows.append(dict(profile=name, phase_deg=deg, even_fraction=float(even),
                             overlap=float(u) if abs(u)>1e-14 else 0., energy_t1=float(sv.energy(p)),
                             stationary_residual=float(residual)))
    save(HERE/"phases.csv", rows)
    estimates = []
    for t in (0.5, 1., 2.):
        fixed = 2*(1+t)*sv.CHI*(1-t*np.log1p(1/t))
        assert sv.CHI < fixed < 2*sv.CHI
        assert abs(sv.energy(sv.B@X,t)-sv.energy(state(sv.Z,X,np.pi/2),t)-fixed) < 1e-14
        gap = stationary_gap(t)
        assert abs(gap-(2*sv.CHI-0.1-fixed)) < 1e-14
        estimates.append(dict(t=t, fixed_X_keV=1000*TRIAL*fixed, stationary_Y_minus_X_keV=1000*TRIAL*gap,
                              target_keV=1000*target(), error_percent=100*(TRIAL*gap/target()-1)))
    save(HERE/"sensitivity.csv", estimates)
    fit = brentq(lambda t: TRIAL*stationary_gap(t)-target(), 1, 2)
    print("Stationary trial at t=1:", estimates[1], "Inverse fit only, t =", fit)


if __name__ == "__main__":
    main()
