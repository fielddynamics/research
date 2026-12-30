"""Circular relative equilibria of the native nonlinear isolated cell."""
import numpy as np
from scipy.linalg import eigh
from reference.gfd64.model import act, f, c
from oscillator23 import G, BASE, V, CIRC, lift, compare, oscillator
from tree21 import lattice, force
from gravity22 import RING

POWER = 0.52681762110043  # archive lower oscillator branch at r = 1
R = act([2, 3, 1, 0])


def basis():
    # Index representatives with f=0 cover all 16 orbits once.
    P = sum((-1j)**k * np.linalg.matrix_power(R, k) for k in range(4))/4
    B = P[:, :16]*2
    return np.vstack([B, B, np.zeros((4, 16))])/np.sqrt(2)


def state(power=POWER):
    """Return the real frequency and complex 132-vector at fixed power."""
    if not np.isfinite(power) or power <= 0:
        raise ValueError('Need positive finite power')
    _, _, h, pairs = lattice(0)
    B = basis()
    H = B.conj().T @ (h @ B)
    amp = np.sqrt(power)
    D = np.zeros(132)
    for _ in range(100):
        eigen, U = np.linalg.eigh(H + B.conj().T @ (D[:, None]*B))
        x = amp * (B @ U[:, 0])
        x *= x[1].conj()/abs(x[1])
        r = np.sqrt(np.mean(abs(x[pairs])**2, axis=1))
        if r.max() >= 1:
            raise ValueError('Outside resolved capacity')
        D[pairs] += .5*((r/(1-r))[:, None] - D[pairs])
        y = force(x[:, None], h, pairs)[:, 0]
        if np.linalg.norm(y - eigen[0]*x) < 2e-14*amp:
            return eigen[0], x
    raise RuntimeError('Stationary iteration failed')


def growth(mu, x):
    """Maximum real part of unrestricted rotating-frame linearization."""
    _, _, h, pairs = lattice(0)
    J = np.kron(np.eye(2), h.toarray()-mu*np.eye(132))
    for pair in pairs:
        r = np.sqrt(np.mean(abs(x[pair])**2))
        i = np.r_[pair, 132+pair]
        z = np.r_[x[pair].real, x[pair].imag]
        if r > 0:
            J[np.ix_(i, i)] += (r/(1-r)*np.eye(4)
                                + np.outer(z, z)/(2*r*(1-r)**2))
    J = np.vstack([J[132:], -J[:132]])
    # Check all columns together against independent evaluations of the force.
    eps = 1e-6
    delta = eps*np.hstack([np.eye(132), 1j*np.eye(132)])
    def rhs(z):
        return -1j*(force(z, h, pairs)-mu*z)
    diff = (rhs(x[:, None]+delta)-rhs(x[:, None]-delta))/(2*eps)
    np.testing.assert_allclose(J, np.vstack([diff.real, diff.imag]), atol=2e-9, rtol=0)
    return float(np.linalg.eigvals(J).real.max())


def metadata():
    _, _, h, pairs = lattice(0)
    B = basis()
    H = B.conj().T @ (h @ B)
    np.testing.assert_allclose(B.conj().T@B, np.eye(16), atol=1e-14)
    np.testing.assert_allclose(h@B, B@H, atol=1e-14)
    D = np.stack([lift(e, CIRC) for e in np.eye(3)], axis=1)
    ref = D @ eigh(G@(BASE+V), G)[1][:, 0]
    w, U = np.linalg.eigh(H)
    overlaps = abs(ref.conj()@B@U)**2
    assert overlaps.argmax() == 0
    archive = oscillator(1.)
    assert abs(archive['power']-POWER) < 1e-14
    rows = []
    for power in (.01, .1, POWER, .6, .7, 1., 6.):
        mu, x = state(power)
        residual = np.linalg.norm(force(x[:, None], h, pairs)[:, 0]-mu*x)/np.sqrt(power)
        assert abs(np.vdot(x, x)-power) < 1e-13 and residual < 2e-14
        t = x[:128].reshape(32, 4)
        detail = np.linalg.norm(t-t.mean(axis=1, keepdims=True))**2/power
        balanced = np.linalg.norm(D@np.linalg.solve(G, D.conj().T@x))**2/power
        v = x[RING]
        j = 4*(v.conj()*np.roll(v, -1)).imag/power
        np.testing.assert_allclose(j, -4*abs(v[0])**2/power, atol=1e-14)
        fit = compare(x[:, None])[0]
        assert fit > 1-1e-12 and j.max() < -.01 and detail > .3
        r = np.sqrt(np.mean(abs(x[pairs])**2, axis=1))
        shift = np.zeros(132)
        shift[pairs] = (r/(1-r))[:, None]
        levels = np.linalg.eigvalsh(H + B.conj().T@(shift[:, None]*B))
        assert abs(levels[0]-mu) < 1e-13 and levels[1]-mu > .01
        rows.append(dict(power=power, frequency=mu, residual=residual, radius=r.max(),
                         gap=levels[1]-mu, detail=detail, balanced=balanced,
                         core=np.linalg.norm(x[:64][f==c])**2*2/power,
                         overlap=abs(np.vdot(ref, x))**2/power, fit=fit,
                         edge=j[0], growth=growth(mu, x)))
    assert rows[2]['growth'] < 1e-6 and rows[4]['growth'] > .01
    return dict(linear=w[0], linearOverlap=overlaps[0], archive=archive, rows=rows)


if __name__ == '__main__':
    import json
    print(json.dumps(metadata(), indent=2, allow_nan=False))
