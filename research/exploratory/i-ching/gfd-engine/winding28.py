"""Does the standing TIME current route the Singer contrasts? See WINDING28.md."""
from fractions import Fraction
import json
from math import gcd

import numpy as np
from scipy.linalg import block_diag, expm
from scipy.optimize import linear_sum_assignment
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import expm_multiply

from rotor27 import IN, OUT, MU, cyclic_carrier, generator
from singer27 import readout
from swirl import loop, tail
from vortex17 import h, pairs

Q, C, _ = readout()
N = len(C)
STEPS = [s for s in range(1, N) if gcd(s, N) == 1]


def embed(chamber):
    a = np.zeros((264, N))
    a[chamber] = Q
    return block_diag(a, a)


X, Y = embed(IN), embed(OUT)


def projected(m):
    """Extract both linear and conjugate parts from both measured quadratures."""
    x, y = np.hsplit(m[:N] + 1j*m[N:], 2)
    return (x-1j*y)/2, (x+1j*y)/2


def blocks(k):
    """Extra identity feedback, tested separately from the free propagation."""
    def power(a):
        r = np.linalg.matrix_power(a, N)
        return (abs(r)**2).sum()
    base = power(k)
    return [power(k*(np.arange(N) != i))/base for i in range(N)]


def exact_onset():
    f = np.rint(np.sqrt(192)*Q).astype(int)
    H = np.rint(36*h).astype(int)
    np.testing.assert_array_equal(36*h, H)
    np.testing.assert_array_equal(f.T@f, 192*np.eye(N))
    contact = np.isin(np.arange(264), pairs)
    assert not H[OUT, IN][contact[OUT]].any()
    assert not H[OUT, IN][:, contact[IN]].any()
    b = f.T @ H[OUT, IN] @ f
    assert not (b % 192).any()
    b = b // 192
    np.testing.assert_array_equal(b, b.T)
    assert np.count_nonzero(b) == 233
    # Even if a controller re-injects every received column in the same
    # frame, no single blockade kills the leading return amplitude.
    m = b.astype(object)
    r = np.linalg.matrix_power(m, N)
    ratios = []
    for j in range(N):
        u = np.linalg.matrix_power(m*(np.arange(N) != j), N)
        ratios.append(Fraction((u*u).sum(), (r*r).sum()))
    assert min(ratios) > 0
    return dict(nonzero=int(np.count_nonzero(b)),
                forwardFraction=str(Fraction(int((C*b*b).sum()), int((b*b).sum()))),
                minimumBlockedRatio=str(min(ratios)), minimumBlockedValue=float(min(ratios)))


def score(k):
    p = np.asarray(abs(k)**2, dtype=float)
    p /= p.sum()
    i = np.arange(N)
    share = p[(i[:, None]+i) % N, i].sum(axis=1)
    assert abs(share.sum()-1) < 1e-13
    # A derangement may have several cycles, so this is an upper bound.
    w = p.copy()
    np.fill_diagonal(w, -1)
    row, col = linear_sum_assignment(-w)
    assert np.all(row != col)
    upper = float(p[row, col].sum())
    assert max(share[1:]) <= upper+1e-14
    return dict(forward=float(share[1]), reverse=float(share[-1]),
                bias=float(share[1]-share[-1]), shifts=share.tolist(),
                bestGeneratorSteps=[s for s in STEPS if max(share[STEPS])-share[s] < 1e-12],
                bestGeneratorShare=float(max(share[STEPS])), cycleUpper=upper,
                blockedRatios=list(map(float, blocks(k))))


def bias_series(g):
    u = X
    coeff = []
    for order in range(1, 5):
        u = g@u/order
        a, b = projected(Y.T@u)
        assert np.linalg.norm(b) < 1e-10
        coeff.append(a)
    ans = []
    for degree in range(2, 6):
        p = sum((coeff[j-1].conj()*coeff[degree-j-1]).real for j in range(1, degree))
        ans.append(float(((C-C.T)*p).sum()))
    return ans


def metadata():
    onset = exact_onset()
    z, _, correction, residual = cyclic_carrier(Q)
    control = score(C)
    assert control['forward'] > .999999 and max(control['blockedRatios']) == 0
    assert score(C.T)['reverse'] > .999999
    times = [2*np.pi/MU, np.pi/4, 1.]
    rows, series = [], {}
    for name, state in [('vacuum', z*0), ('vortex', z), ('reversed', z.conj())]:
        g = generator(state)
        rev = generator(state.conj())
        # Reversing the background exchanges the two quadratures of G^T.
        swap = np.roll(np.arange(528), 264)
        np.testing.assert_allclose(rev, g.T[np.ix_(swap, swap)], rtol=0, atol=1e-13)
        winding = round(float(np.angle(state[loop].conj()*state[tail]).sum()/(2*np.pi)))
        g = csr_matrix(g)
        series[name] = bias_series(g)
        for t in times:
            a, b = projected(Y.T @ expm_multiply(t*g, X))
            back, _ = projected(X.T @ expm_multiply(csr_matrix(t*rev), Y))
            error = float(np.linalg.norm(back.T-a))
            assert error < 1e-11 and np.linalg.norm(b) < 1e-12
            row = score(a)
            if t == 1.:
                dense, _ = projected(Y.T @ expm(g.toarray()) @ X)
                row['denseError'] = float(np.linalg.norm(dense-a))
                assert row['denseError'] < 1e-10
            assert row['cycleUpper'] < .21 and min(row['blockedRatios']) > 0
            if name == 'vacuum':
                assert abs(row['bias']) < 1e-12
            else:
                assert row['bias'] > .002 if t == times[0] else row['bias'] < -.01
                assert abs(winding) == 5
            rows.append(dict(background=name, winding=winding, t=float(t),
                             transposeError=error, conjugateNorm=float(np.linalg.norm(b)), **row))
    np.testing.assert_allclose(series['vortex'][:2], 0, atol=1e-12)
    np.testing.assert_allclose(series['vortex'], np.array(series['reversed'])*[1,-1,1,-1],
                               rtol=0, atol=1e-12)
    assert .23 < series['vortex'][2] < .24 and 1e-5 < series['vortex'][3] < 2e-5
    return dict(mu=MU, correction=correction, residual=residual, onset=onset,
                generatorSteps=STEPS, forced=control, biasCoefficients2to5=series, rows=rows)


if __name__ == '__main__':
    print(json.dumps(metadata(), indent=2, allow_nan=False))
