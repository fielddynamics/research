"""Exact spectral boundaries, full Jacobian and energy check at the filtered return."""
import sys
from pathlib import Path

import numpy as np
import sympy as sp
from scipy.linalg import block_diag

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/"test-59-boundary-ports"))
from verify_boundary import L, B, Y, X, state, sv, real, save, feedback
from verify_settlement import TRIAL, target

CHI = sp.Rational(59, 308)
K = np.array(feedback("filtered"), float)
LN, BN = np.array(L, float), np.array(B, float).ravel()
KAPPA = sp.Rational(320829093, 7132663)


def isolate():
    r, h = sp.symbols("r h")
    v = B.col_join(-B)
    m = sp.diag(L, L+r*B*B.T/2)
    poly = sp.Poly((sp.eye(4)*h+m*(m+v*v.T/CHI)).det(), h)
    zero = sp.Poly(poly.eval(0), r)
    assert sp.solve(zero.as_expr(), r) == [sp.Rational(1863, 229), KAPPA]
    disc = sp.Poly(poly.discriminant(), r)
    ranges = disc.intervals(eps=sp.Rational(1, 10**12))
    assert len(ranges) == 2 and all(n == 1 for _, n in ranges)
    roots = [float((a+b)/2) for (a, b), _ in ranges]
    assert 8.45 < roots[0] < 8.46 and 16.81 < roots[1] < 16.82
    # The count is constant up to a zero or a collision of squared rates.
    rows = []
    limits = [0., 1863/229, *roots, float(KAPPA), None]
    for lo, hi, sample, counts in zip(limits, limits[1:], [1, 8.25, 10, 21, 54],
                                       [(3, 1), (2, 2), (2, 0), (4, 0), (3, 1)]):
        test = sp.Poly(poly.as_expr().subs(r, sp.Rational(str(sample))), h)
        neg, pos = test.count_roots(-sp.oo, 0), test.count_roots(0, sp.oo)
        assert (neg, pos) == counts
        rows.append(dict(lower=lo, upper=hi, sample=sample, negative=int(neg),
                         positive=int(pos), nonreal=int(4-pos-neg)))
    save(HERE/"intervals.csv", rows)
    return roots[1], float(KAPPA)


def rates(r, t=1.):
    m = block_diag(LN, LN+r*np.outer(BN, BN)/2)
    v = np.r_[BN, -BN]/np.sqrt(2)
    return np.sqrt(np.linalg.eigvals(-m@(m+(1+t)/(t*sv.CHI)*np.outer(v, v))).astype(complex))


def full(psi, omega, r, t):
    v = sv.V@psi
    u = np.vdot(psi, v).real/2
    gain = sv.gain(u, t)
    h = sv.H0+gain*sv.V+r*K-omega*np.eye(33)
    assert np.linalg.norm(h@psi) < 2e-13
    slope = (1+t)*t*sv.CHI/(t*sv.CHI+abs(u))**2
    jac = np.block([[np.zeros_like(h), h], [-h, np.zeros_like(h)]])
    jac += slope*np.outer(real(-1j*v), real(v))
    return np.linalg.eigvals(jac)


def main():
    print("Open window", isolate())
    y, x = state(sv.Z, Y, np.pi/2), sv.B@X
    rows = []
    for t in (.5, 1., 2.):
        for r in (0, 1, 8.25, 10, 13, 16, 16.81, 16.82, 17, 21, 40, 44.98, 45, 54):
            spectrum = full(y, 1., r, t)
            predicted = rates(r, t)
            growth = float(max(predicted.real))
            assert abs(spectrum.real.max()-growth) < 2e-6
            assert all(min(abs(spectrum-a)) < 2e-6 for a in predicted)
            assert np.linalg.norm(K@y)+np.linalg.norm(K@x) < 1e-14
            comparison = sv.energy(y, t)-sv.energy(x, t)
            assert max(full(x, 1.1, r, t).real) < 2e-6 or t != 1
            rows.append(dict(t=t, rho=r, growth=growth, trial_gap_keV=1000*TRIAL*comparison,
                             residual_keV=1000*(TRIAL*comparison-target())))
    save(HERE/"feedback.csv", rows)
    print(len(rows), "full Jacobian comparisons verified.")


if __name__ == "__main__":
    main()
