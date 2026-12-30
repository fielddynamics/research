"""Stationary receiver frames and an all-time ambiguity in native records."""
import json
from itertools import permutations
from pathlib import Path

import numpy as np
from scipy.linalg import block_diag, eigh, null_space, qr, svdvals
from scipy.optimize import root

from acoustic import pairs
from read28 import Q, T, act, build, chi, pieces


def sectors(group):
    tile = sum(act(p) for p in group)/len(group)
    polar = sum(T[list(p)].T @ T for p in group)/(4*len(group))
    def basis(p):
        w, v = eigh(p)
        return v[:, w > .5]
    v = basis(tile)
    cell = block_diag(v, v, np.eye(1), basis(polar))
    return block_diag(cell, cell)


def contact(z):
    r = np.linalg.norm(z[pairs], axis=1)/np.sqrt(2)
    f = np.zeros_like(z)
    f[pairs] = z[pairs]*(r/(1-r))[:, None]
    return f


def mixed(h):
    b = sectors(list(permutations(range(4))))
    s = np.zeros((264, 4))
    for i, j in enumerate([0, 64, 132, 196]):
        s[j:j+64, i] = chi/np.sqrt(24)
    w, v = eigh(b.T@h@b)
    u, a = eigh(s.T@h@s)
    def unpack(x):
        return b@x[:-5] + 1j*(s@x[-5:-1]), x[-1]
    def equations(x):
        z, mu = unpack(x)
        y = h@z + contact(z) - mu*z
        return np.r_[b.T@y.real, s.T@y.imag, z.real@z.real-1]
    sol = root(equations, np.r_[v[:, 10], 2*a[:, 1], w[10]], tol=1e-12)
    z, mu = unpack(sol.x)
    assert sol.success and np.linalg.norm(z.imag) > 1
    return z, mu


def complete(h, z):
    b = sectors([(0, 1, 2, 3), (0, 2, 3, 1), (0, 3, 1, 2)])
    k = b.T@h@b
    w, v = eigh(k)
    q = Q.T@z[132:196]
    perp = null_space(np.stack([q.real, q.imag]))
    _, _, pivot = qr(perp.T@Q.T@b[132:196]@v, pivoting=True)
    states, frequencies = [], []
    for j in pivot[:19]:
        def equations(x):
            a = x[:-1]
            return np.r_[k@a + b.T@contact(b@a) - x[-1]*a, a@a-.01]
        sol = root(equations, np.r_[v[:, j]*.1, w[j]], tol=1e-12)
        # Polish the constrained root with the real contact Jacobian.
        for _ in range(3):
            a = sol.x[:-1]
            y = (b@a)[pairs]
            r = np.linalg.norm(y, axis=1)/np.sqrt(2)
            d = np.zeros_like(h)
            for ij, t, rho in zip(pairs, y, r):
                if rho:
                    d[np.ix_(ij, ij)] = (rho/(1-rho)*np.eye(2)
                                        + np.outer(t, t)/(2*rho*(1-rho)**2))
            jac = np.block([[k+b.T@d@b-sol.x[-1]*np.eye(len(a)), -a[:, None]],
                            [2*a[None, :], np.zeros((1, 1))]])
            sol.x -= np.linalg.solve(jac, equations(sol.x))
        assert np.linalg.norm(equations(sol.x)) < 1e-12
        states.append(b@sol.x[:-1])
        frequencies.append(sol.x[-1])
    return np.column_stack(states), frequencies, pivot[:19].tolist()


def metadata():
    local, ports = pieces()
    h = build(local, ports, [0]*4, 1).toarray()/36
    ring = build(local, ports, [1, 2, -2, -1], 5)/36
    z, mu = mixed(h)
    other, mus, pivots = complete(h, z)
    states = np.column_stack([other, z, z.conj()])
    frequencies = np.array(mus+[mu, mu])
    rhs = h@states + np.column_stack([contact(a) for a in states.T])
    lifted = np.tile(states, (5, 1))
    np.testing.assert_allclose(ring@lifted, np.tile(h@states, (5, 1)), atol=1e-14)
    residual = np.linalg.norm(rhs-states*frequencies, axis=0)/np.linalg.norm(states, axis=0)
    assert max(residual) < 1e-12
    radii = np.linalg.norm(states[pairs], axis=1)/np.sqrt(2)
    assert np.max(radii) < 1
    # Rank and volume refer to unit-normalized *readings*. No nonlinear
    # stationary solution is rescaled before the residual or record checks.
    m = Q.T@lifted[396:460]/np.linalg.norm(lifted, axis=0)
    def volume(a):
        s = svdvals(a)
        rank = int(np.sum(s > 1e-10))
        return dict(rank=rank, minimum=float(s[rank-1]),
                    log10Power=float(2*np.log10(s).sum()) if rank == 21 else None,
                    receivedPower=float(np.linalg.norm(a)**2))
    full = volume(m)
    dup = m.copy()
    dup[:, -1] = dup[:, -2]
    deficient = volume(dup)
    assert (full['rank'], deficient['rank']) == (21, 20)
    np.testing.assert_allclose(full['receivedPower'], deficient['receivedPower'])
    def records(a):
        cells = a.reshape(2, 132)
        parents = cells[:, :128].reshape(-1, 4).sum(axis=1)/2
        r = np.linalg.norm(a[pairs], axis=1)/np.sqrt(2)
        energy = np.real(a.conj()*(h@a))
        energy[pairs] += 2*(-np.log1p(-r)-r-r*r/2)[:, None]
        return dict(tilePower=abs(a)**2, siteEnergy=energy, pairRadius=r,
                    parent=parents, origin=cells[:, 128:],
                    contrastPower=abs(Q.T@a[132:196])**2)
    r, t = records(z), records(z.conj())
    gaps = {k: float(np.max(abs(r[k]-t[k]))) for k in r}
    assert max(gaps.values()) < 1e-13
    current = -2*h*np.imag(z.conj()[:, None]*z)
    assert np.max(abs(current.sum(axis=1))) < 1e-13
    assert np.max(abs(current)) > 1e-4
    # Unit-normalized signed channel has hidden phase. A controlled
    # superposition of the two columns accesses their cross-correlation.
    a, b = m[:, -2:].T
    residual2 = float(np.linalg.norm(b-a*(a.conj()@b)/(a.conj()@a))**2)
    assert residual2 > .001
    return dict(full=full, duplicate=deficient, gaps=gaps, mu=float(mu),
                maxResidual=float(max(residual)), maxRadius=float(radii.max()),
                originPower=float(5*np.linalg.norm(r['origin'])**2),
                powerPerUnit=float(np.linalg.norm(z)**2),
                peakCurrentGap=float(2*np.max(abs(current))),
                pairInnovation=residual2, pivots=pivots, frequencies=frequencies.tolist())


if __name__ == '__main__':
    data = json.dumps(metadata(), indent=2, allow_nan=False)
    path = Path(__file__).resolve().parent.parent/'scratch/close29/register29.json'
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(data+'\n')
    print(data)
