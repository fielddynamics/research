"""Parity-preserving instability of the upper zero-gain state."""
import sys
from pathlib import Path

import numpy as np
import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/"test-56-chamber-phase"))
from verify_phase import Y, SWAP, state
from verify_settlement import TRIAL, X, exact, save, states, sv


def reduction():
    g, a, c = map(exact, (sv.G, sv.A, sv.C))
    y = sp.Matrix([1, 3, 0])/sp.sqrt(24)
    p = sp.diag(1/sp.sqrt(3), 0, 1)[:, [0, 2]]
    assert p.T*g*p == sp.eye(2) and p.T*g*y == sp.zeros(2, 1)
    l = p.T*g*(a-sp.eye(3))*p
    b = p.T*g*c*y
    assert l[0, 0] < 0 and l.det() > 0
    q = -(b.T*l.inv()*b)[0]
    chi = sp.Rational(59, 308)
    assert q == sp.Rational(458, 1863) > chi
    k, f = sp.symbols("k f")
    assert sp.simplify((l+k*b*b.T).det()-l.det()*(1-k*q)) == 0
    # An eigenfrequency shared by the two parity blocks requires a zero resultant.
    poly = (f*sp.eye(3)-a-k*c).det()
    r = sp.resultant(poly, poly.subs(k, -k), f)
    assert sp.expand(r-k**3*(122500*k**6+201975*k**4-7488180*k**2-44558199)/5000) == 0
    assert 122500*2**6+201975*2**4 < 44558199
    assert sp.resultant(poly.subs(k, 0), poly.diff(k).subs(k, 0), f) != 0
    return np.array(p, float), np.array(l, float), np.array(b, float).ravel()


def real(v):
    return np.r_[v.real, v.imag]


def verify(t, z, p, l, b):
    # The mode has an additional relative-phase component along the Y profile.
    psi = state(z, Y, np.pi/2)
    wp = ((1+1j)*sv.embed(z)-(1-1j)*sv.embed(z, True))/2
    slope = (1+t)/(t*sv.CHI)
    values, vectors = np.linalg.eig(-l@(l+slope*np.outer(b, b)))
    i = values.argmax()
    assert values.min() < 0 < values[i]
    rate = np.sqrt(values[i])
    a = vectors[:, i]
    d = np.linalg.solve(l, rate*a)
    phase = -slope*(Y@sv.G@sv.C@Y)*(b@a)/rate
    delta = wp@(p@(a+1j*d)+1j*phase*Y)
    for eta in (-1, 1):
        assert abs(np.vdot(psi+eta*SWAP@psi, delta).real) < 1e-13
    v = sv.V@psi
    h = sv.H0-np.eye(33)
    j = np.block([[np.zeros_like(h), h], [-h, np.zeros_like(h)]])
    jac = j+slope*np.outer(real(-1j*v), real(v))
    np.testing.assert_allclose(jac@real(delta), rate*real(delta), atol=1e-12, rtol=1e-12)
    assert min(abs(np.linalg.eigvals(jac)-rate)) < 1e-10
    # Independently differentiate the nonlinear field, without using the reduced matrices.
    def rotating(q):
        return sv.rhs(q, t)+1j*q
    u = delta/np.linalg.norm(delta)
    eps = 1e-7
    diff = (rotating(psi+eps*u)-rotating(psi-eps*u))/(2*eps)
    assert np.linalg.norm(diff-rate*u)/rate < 3e-6
    return float(rate)


def main():
    p, l, b = reduction()
    rows = []
    for t in (.5, 1., 2.):
        rates = [verify(t, z, p, l, b) for _, z in states()]
        assert np.ptp(rates) < 1e-12
        rows.append(dict(t=t, squared_growth=rates[0]**2, growth_per_model_time=rates[0],
                         efold_model_time=1/rates[0]))
    save(HERE/"growth.csv", rows)
    controls = []
    freq, profiles = sv.eigh(sv.R@sv.A@sv.Ri)
    for f, x in zip(freq, (sv.Ri@profiles).T):
        psi = state(sv.Z, x, np.pi/2)
        assert np.linalg.norm(sv.rhs(psi)+1j*f*psi) < 1e-12
        assert abs(sv.energy(psi)-f) < 1e-12
        h, v = sv.H0-f*np.eye(33), sv.V@psi
        j = np.block([[np.zeros_like(h), h], [-h, np.zeros_like(h)]])
        jac = j+2/sv.CHI*np.outer(real(-1j*v), real(v))
        growth = np.linalg.eigvals(jac).real
        growing = growth[growth > 1e-6]
        assert len(growing) == int(f > 0)
        controls.append(dict(frequency=float(f), energy=float(sv.energy(psi)),
                             signed_trial_keV=float(1000*TRIAL*(f-sv.energy(sv.B@X))),
                             growing_modes_above_1e_6=len(growing)))
    save(HERE/"branches.csv", controls)
    print("Growing mode at fixed parity weights, all positive t. Default rate:", rows[1])


if __name__ == "__main__":
    main()
