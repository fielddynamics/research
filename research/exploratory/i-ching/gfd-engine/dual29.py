"""Chamber inversion, signed solutions and current controls. See DUAL29.md."""
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from reference.gfd64.model import chi, contacts, f, full, surface, T, u, c

H = full()
PAIRS = np.vstack([contacts, contacts + 64])
X = np.r_[chi, chi, np.zeros(4, int)]
h = (f == c) * (1 + 2 * (f == u))
Y = np.r_[h, -h, np.zeros(4, int)]


def force(z, g):
    r = np.sqrt(np.mean(abs(z[PAIRS])**2, axis=1))
    assert max(r) < 1
    F = H @ z
    F[PAIRS] += (g*r/(1-r))[:, None] * z[PAIRS]
    return F


def evaluate(z, g):
    F = force(z, g)
    power = np.vdot(z, z).real
    mu = np.vdot(z, F).real / power
    error = np.linalg.norm(F - mu*z)
    J = -2*(z.conj()[:, None]*H*z[None, :]).imag
    return dict(power=float(power), mu=float(mu), residual=float(error),
                normalized=float(error/np.sqrt(power)), maxEdge=float(abs(J).max()),
                maxDivergence=float(abs(J.sum(axis=1)).max()),
                netAB=float(J[:64, 64:128].sum()))


def sectors():
    I = np.eye(64, dtype=int)
    R = np.zeros((132, 132), int)
    R[:64, 64:128] = R[64:128, :64] = I
    R[128:, 128:] = np.diag([1, -1, -1, -1])
    K = (2*H).astype(int)
    assert np.array_equal(K, 2*H) and np.array_equal(K@R, R@K)
    # Unnormalized integer embeddings. Only surface columns have squared norm 2.
    bases = []
    for sign, origin in [(1, slice(128, 129)), (-1, slice(129, 132))]:
        O = np.eye(132, dtype=int)[:, origin]
        W = np.c_[np.vstack([I, sign*I, np.zeros((4, 64), int)]), O]
        assert np.array_equal(R@W, sign*W)
        M = W.T@K@W
        assert np.array_equal(M[:64, :64], 4*surface(sign))
        B = -(f == c).astype(int)[:, None]*(1 if sign == 1 else -T[f])
        assert np.array_equal(M[:64, 64:], 2*B)
        assert not M[64:, 64:].any()
        bases.append(W/np.linalg.norm(W, axis=0))
    assert not (X*Y).any() and not Y[PAIRS].any()
    assert np.array_equal(np.flatnonzero(X), np.sort(PAIRS.ravel()))
    assert X@X == 48 and Y@Y == 96
    assert np.array_equal(K@X, 2*X) and np.array_equal(K@Y, 4*Y)
    odd = np.r_[chi, -chi, np.zeros(4, int)]
    assert np.array_equal(K@odd, 10*odd)
    rng = np.random.default_rng(29)
    errors = []
    for _ in range(24):
        z = (rng.normal(size=132)+1j*rng.normal(size=132))/9
        F = force(z, 1)
        errors.append(np.linalg.norm(force(R@z, 1)-R@F))
        p, freq, costs = [], [], []
        for W in bases:
            x, y = W.T@z, W.T@F
            p.append(np.vdot(x, x).real)
            freq.append(np.vdot(x, y).real/p[-1])
            costs.append(np.linalg.norm(y-freq[-1]*x)**2)
        total = sum(costs) + p[0]*p[1]/sum(p)*(freq[0]-freq[1])**2
        errors.append(abs(total-evaluate(z, 1)['residual']**2)/total)
    assert max(errors) < 1e-12
    return dict(dimensions=[W.shape[1] for W in bases], trials=24, maxError=float(max(errors)))


def metadata():
    rows = {}
    a, b = Q(3, 10), Q(2, 5)
    for g in [Q(1), Q(49, 10)]:
        A = 3+g*a/(1-a)+2*b/a
        B = 3+g*b/(1-b)+2*a/b
        mu = (a*a*A+b*b*B)/(a*a+b*b)
        rho = a*b*abs(A-B)/(a*a+b*b)
        assert (mu, rho) == ((Q(2888, 525), Q(78, 175)) if g == 1 else (Q(233, 30), 0))
        row = evaluate(np.r_[float(a)*chi, -float(b)*chi, np.zeros(4)], float(g))
        assert row['maxEdge'] == 0 and abs(row['mu']-float(mu)) < 1e-13
        assert abs(row['normalized']-float(rho)) < 1e-13
        rows[str(g)] = dict(row, muA=str(A), muB=str(B), exactMu=str(mu), exactNorm=str(rho))
    assert abs(4*(1-1/np.sqrt(8))**2*np.sqrt(8) - (9*np.sqrt(2)-8)) < 1e-13
    mixtures = []
    for g in (1, 3):
        wx = 1+g/3
        for phase in (1, 1j):
            for t in (0, 0.7, 2.1):
                x = X*np.exp(-1j*wx*t)/4
                y = Y*phase*np.sqrt(2)*np.exp(-2j*t)/8
                z = x+y
                assert np.linalg.norm(force(z, g)-wx*x-2*y) < 1e-13
                row = evaluate(z, g)
                assert abs(row['power']-6) < 1e-13 and row['maxDivergence'] < 1e-13
                assert abs(row['netAB']) < 1e-13
                assert abs(row['normalized']-abs(2-wx)/2) < 1e-13
                relative = phase*np.exp(1j*(wx-2)*t)
                assert abs(row['maxEdge']-abs(relative.imag)*np.sqrt(2)/8) < 1e-13
                if t == 0:
                    mixtures.append(dict(row, g=g, phase=str(phase), muEven=wx, muOdd=2))
    return dict(sectors=sectors(), signed=rows, mixtures=mixtures,
                signedThreshold=float(9*np.sqrt(2)-8))


if __name__ == '__main__':
    path = Path(__file__).resolve().parents[1]/'scratch/close29/dual29.json'
    path.parent.mkdir(parents=True, exist_ok=True)
    result = json.dumps(metadata(), indent=2, allow_nan=False)
    path.write_text(result+'\n')
    print(result)
