"""Static phase and amplitude susceptibility of the 21 Paper 07 contrasts."""
import json
import numpy as np
from scipy.linalg import eigvalsh, solve, svdvals
from acoustic import H, zero, background
from gravity24 import stiffness
from reference.gfd64.model import act, chi
from singer27 import readout


def conditional(alpha):
    # Separate comparison, with CODATA 2022 constants in SI.
    hbar = 6.62607015e-34/(2*np.pi)
    value = (17/13)*alpha**21
    return dict(alpha=alpha, strength=value, Gtree=value*hbar*299792458/9.1093837139e-31**2)


def metadata():
    q, cycle, grades = readout()
    launch, read = np.zeros((2, 264, 21))
    launch[64:128], read[132:196] = q, q
    u, _, L, D, _ = background(6.)
    B = H(1, zero).real+L
    assert np.linalg.norm(B@u) < 1e-12
    assert eigvalsh(B)[1] > .6 and eigvalsh(B+D)[0] > .09
    beta = stiffness(u, B)
    a = launch.T@u
    np.testing.assert_allclose(read.T@u, a, atol=2e-14)
    # Translation average of the integer Walsh columns selects five lines.
    F = np.rint(q*np.sqrt(192)).astype(int)
    P = sum(act(np.arange(4)^j) for j in range(4))
    support = np.any(P@F, axis=0)
    np.testing.assert_array_equal(P@F, 4*F*support)
    np.testing.assert_allclose(P@u[64:128], 4*u[64:128], atol=1e-13)
    assert np.array_equal(support, abs(a)>1e-13) and support.sum()==5
    np.testing.assert_array_equal(F[:,9]-F[:,18], 4*chi)
    signed = q.T@chi/np.sqrt(24)
    assert abs(signed@a)<1e-14
    residue = np.outer(a,a)/beta
    peak = np.trace(residue)
    pos = grades!=2
    positive = np.diag(residue)[pos].sum()
    negative = peak-positive
    ratio = positive/(positive-negative)
    assert 2.4 < ratio < 2.6
    rays = [*np.eye(3), np.array([1.,2.,3.])]
    scans = []
    for ray in rays:
        rows = []
        for k in (.1, .01, .002, .001):
            b = H(1, k*ray/np.linalg.norm(ray))+L
            m = k*k*read.T@solve(b, launch, assume_a='pos')
            amp = k*k*read.T@solve(b+D, launch, assume_a='pos')
            control = k*k*(u@solve(b,u,assume_a='pos')).real
            s = svdvals(m)
            diag = m.diagonal().real
            rows.append(dict(k=k, first=s[0], second=s[1], amplitude=svdvals(amp)[0],
                             signed=(signed@m@signed).real, cross=m[14,15].real,
                             gradeRatio=diag[pos].sum()/(diag[pos].sum()-diag[~pos].sum()),
                             control=control, error=svdvals(m-residue)[0]))
        r, t = rows[-2:]
        assert t['error'] < 1e-3 and abs(t['first']-peak)<2e-6
        assert abs(t['control']*beta-1)<2e-6 and abs(t['gradeRatio']-ratio)<2e-5
        for key in ('amplitude','second','signed'):
            assert abs(t[key]/r[key]-.25)<2e-5
        scans.append(dict(ray=ray.tolist(), rows=rows))
    return dict(beta=beta, phaseControl=1/beta, indices=np.flatnonzero(support).tolist(),
                overlaps=a.tolist(), peak=peak, cross=residue[14,15],
                shiftedTrace=np.trace(cycle.T@residue), positive=positive, negative=negative,
                gradeRatio=ratio, scans=scans,
                conditional=[conditional(a) for a in (28/3837,1/137.035999177)])


if __name__ == '__main__':
    print(json.dumps(metadata(), indent=2, allow_nan=False))
