"""Study 29. Relative phase, reduced reads and octal coverage. See CLOCK29.md."""
import json
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

from clock_audit import atan_bracket
from dual29 import H, PAIRS, X, Y, force
from native_walk import address
from reference.gfd64.model import f, c, u
from singer27 import readout


a = (f == c)*(((f ^ u) == 1).astype(int) - ((f ^ u) == 2))
W = np.r_[a, -a, np.zeros(4, int)]
B = np.stack([X, Y, W])


def basis():
    K = (2*H).astype(int)
    assert np.array_equal(K, 2*H)
    assert np.array_equal(B@B.T, np.diag([48, 96, 16]))
    assert np.array_equal(B@K, 2*np.array([1, 2, 5])[:, None]*B)
    assert np.array_equal(np.flatnonzero(X), np.sort(PAIRS.ravel()))
    assert not B[1:, PAIRS].any()
    assert (H[6, 3], X[6], Y[3], W[3], Y[1], W[1]) == (-2, -1, 1, 0, 1, 1)
    R = np.rint(readout()[0]*np.sqrt(192)).astype(int)
    read = np.kron(np.eye(2, dtype=int), R)
    projected = B[:, :128]@read
    assert np.array_equal(projected@projected.T, 192*np.diag([48, 78, 0]))
    return read/np.sqrt(192)


def distance(x, y):
    return float(np.linalg.norm(y-x*(np.vdot(x, y)/np.vdot(x, x)))/np.linalg.norm(y))


def trial(read, amplitudes):
    r, b, d = amplitudes
    omega = 1/(1-r)
    rates = np.array([omega, 2, 5])
    def state(t):
        return (amplitudes*np.exp(-1j*t*rates))@B

    z = state(0)
    assert abs(np.vdot(z, z)-6) < 1e-13
    tau = 2*np.pi/(2-omega)
    times = np.linspace(0, tau, 65)
    exact = np.stack([state(t) for t in times])
    def integrate(offset):
        sol = solve_ivp(lambda t, v: -1j*(force(v, 1)+offset*v), (0, tau), z,
                        method='DOP853', t_eval=times, rtol=2e-12, atol=2e-14)
        assert sol.success
        return float(np.linalg.norm(sol.y.T*np.exp(1j*offset*times[:, None])-exact,
                                    axis=1).max())
    error = max(integrate(0), integrate(-omega))
    assert error < 1e-9
    current = -2*H[6, 3]*(exact[:, 6].conj()*exact[:, 3]).imag
    np.testing.assert_allclose(current, 4*r*b*np.sin((2-omega)*times), atol=1e-13)
    np.testing.assert_allclose(abs(exact[:, 1])**2, b*b+d*d+2*b*d*np.cos(3*times),
                               atol=1e-13)
    projections = exact[:, :128]@read
    assert distance(projections[0], projections[-1]) < 1e-13
    ray_at_tick = distance(z, exact[-1])
    if b and d:
        assert ray_at_tick > .1
    if not d:
        assert ray_at_tick < 1e-13
        assert np.max(abs(abs(exact)**2-abs(z)**2)) < 1e-13
    if not b:
        assert max(distance(projections[0], x) for x in projections) < 1e-13
        assert abs(distance(z, state(np.pi/(5-omega)))-1) < 1e-13
    return dict(omega=omega, amplitudes=amplitudes,
                rayPeriod=None if b and d else float(2*np.pi/((2 if b else 5)-omega)),
                readPeriod=float(tau) if b else None, readConstant=not b,
                currentAmplitude=4*r*b, powerModulation=2*b*d,
                rayDistanceAtReadPeriod=ray_at_tick if b else None,
                maxIntegrationError=error)


def coverage():
    # Bracket the exact integer part of pi times 8^332 by Machin's identity.
    lo, hi = atan_bracket(5, 360)
    a0, a1 = atan_bracket(239, 110)
    n = 332
    k = int((16*lo-4*a1)*8**n)
    assert k == int((16*hi-4*a0)*8**n)
    digits = format(k, 'o')
    assert len(digits) == n+1 and digits[0] == '3'
    weights = 2*X[:64]**2+Y[:64]**2
    assert weights.sum() == 96 and np.count_nonzero(weights) == 40
    def run(stream):
        x, first, hits = 3, {}, []
        for j, s in enumerate(stream, 1):
            y = (x+int(s)) % 8
            tile = address(x, y)
            first.setdefault(tile, j)
            hits.append(int(weights[tile]))
            x = y
        return dict(tiles=len(first), fullAt=max(first.values()) if len(first)==64 else None,
                    zeroHits=hits.count(0), meanShare=str(Fraction(sum(hits), 96*n)),
                    lastVertex=x)
    stream = digits[1:]
    rows = dict(original=run(stream), reversed=run(stream[::-1]), sorted=run(sorted(stream)))
    assert rows['original']['fullAt'] == n and rows['original']['zeroHits'] == 121
    assert rows['sorted']['tiles'] == 43 and {r['lastVertex'] for r in rows.values()} == {2}
    return rows


def metadata():
    read = basis()
    rows = dict(visible=trial(read, [1/4, np.sqrt(2)/8, 0]),
                hidden=trial(read, [1/4, 0, np.sqrt(3)/4]),
                quasiperiodic=trial(read, [1/np.sqrt(24), 1/np.sqrt(48), 1/np.sqrt(8)]))
    return dict(power=6, g=1, projectedNorm2=[48, 78, 0], trials=rows, walk=coverage())


if __name__ == '__main__':
    path = Path(__file__).resolve().parents[1]/'scratch/close29/clock29.json'
    path.parent.mkdir(parents=True, exist_ok=True)
    result = json.dumps(metadata(), indent=2, allow_nan=False)
    path.write_text(result+'\n')
    print(result)
