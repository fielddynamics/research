"""Four-view registration on actual diamond hexagons."""
from itertools import permutations
import json
import numpy as np
from scipy.integrate import solve_ivp
from reference.gfd64.model import act
from lattice_scale import A
from state24 import state
from tree21 import lattice, force, budgets, block

TIMES = np.array([0., 1e-6, .25, .5, 1.])


def hexagons(xyz, h):
    lookup = {tuple(x): i for i, x in enumerate(xyz)}
    loops = []
    for i, j, k in permutations(range(4), 3):
        if i > k:
            continue  # reversal
        steps = np.array([A[i], -A[j], A[k], -A[i], A[j], -A[k]])
        path = [0]+[lookup[tuple(x)] for x in np.cumsum(steps, axis=0)]
        assert path[-1] == 0 and len(set(path)) == 6
        for s, t in zip(path, path[1:]):
            assert h[block(s), block(t)].nnz > 0
        loops.append(path[:-1])
    assert len({tuple(sorted(p)) for p in loops}) == 12
    loops = np.array(loops)
    delta = xyz[loops[:, 1]]-xyz[loops[:, -1]]
    np.testing.assert_array_equal(delta.T@delta, 32*np.eye(3))
    return loops


def frame():
    L = np.repeat(A.T, 16, axis=1)/8
    views = []
    for i in range(4):
        p = np.arange(4)
        other = p[p != i]
        p[other] = np.roll(other, 1)
        R = act(p)
        Q = (np.eye(64)+R+R@R)/3
        np.testing.assert_allclose(L@Q, np.outer(A[i], A[i])@L/3, atol=1e-15)
        views.append(L@Q)
    np.testing.assert_allclose(.75*sum(views), L, atol=1e-15)
    return L, views


def polar(w):
    v = w.reshape(-1, 132)[:, :128]
    return v[:, 64:]-v[:, :64]


def edges(xyz, loops, u):
    x, q = xyz[loops], u[loops]
    return np.sum((np.roll(x, -1, 1)-x)*(q+np.roll(q, -1, 1))/2, axis=2)


def experiment(depth, tol):
    xyz, layers, h, pairs = lattice(depth)
    loops = hexagons(xyz, h)
    L, views = frame()
    M = np.array([[1, 2, 3], [2, -4, 1], [3, 1, 5]])
    phi = ((xyz@M)*xyz).sum(axis=1)/2
    np.testing.assert_array_equal(edges(xyz, loops, xyz@M),
                                  np.roll(phi[loops], -1, 1)-phi[loops])
    z0 = np.zeros(h.shape[0], complex)
    z0[:132] = state()[1]

    def rhs(_, z):
        return -1j*force(z[:, None], h, pairs)[:, 0]

    # Root changes by pure phase. Empty cells have |Y|'(0+) = |z'(0)|.
    rate = np.zeros_like(z0.real)
    rate[pairs] = abs(rhs(0, z0)[pairs])
    rate[:132] = 0
    assert np.all(rate.reshape(-1, 132)[layers > 1] == 0)
    slopes = edges(xyz, loops, polar(rate)@L.T).sum(axis=1)
    sol = solve_ivp(rhs, (0., TIMES[-1]), z0, method='DOP853',
                    t_eval=TIMES, rtol=tol, atol=tol*.001)
    assert sol.success
    power, en, _ = budgets(sol.y, h, pairs)
    assert max(np.ptp(power), np.ptp(en)) < 1e-8
    rows, err = [], 0.
    for t, z in zip(TIMES, sol.y.T):
        r = np.sqrt(np.mean(abs(z[pairs])**2, axis=1))
        w = np.zeros_like(z.real)
        w[pairs] = abs(z[pairs])/(1-r[:, None])
        record = polar(w)
        u = record@L.T
        err = max(err, np.max(abs(u-.75*sum(record@v.T for v in views))))
        links = edges(xyz, loops, u)
        circ = links.sum(axis=1)
        p = edges(xyz, loops, polar(abs(z)**2)@L.T)
        if t == TIMES[1]:
            np.testing.assert_allclose(circ/t, slopes, atol=3e-7)
        rows.append(dict(t=t, edges=links[0].tolist(), integral=circ[0],
                         maxLoop=max(abs(circ)), nonzero=int(sum(abs(circ)>1e-10)),
                         powerIntegral=p[0].sum(), loops=circ.tolist()))
    assert err < 1e-14 and rows[0]['nonzero'] == 0
    assert slopes[0] < -.012 and rows[-1]['nonzero'] == 12
    assert rows[-1]['powerIntegral'] < -.0006
    return dict(loop=loops[0].tolist()+[0], xyz=xyz[loops[0]].tolist(),
                slope=slopes[0], rows=rows, viewsError=err, sites=len(xyz))


def metadata():
    obj = experiment(3, 2e-11)
    def compare(depth, tol):
        alt = experiment(depth, tol)
        assert abs(alt['slope']-obj['slope']) < 1e-14
        vals = lambda a: np.array([row['loops'] for row in a['rows']])
        return np.max(abs(vals(obj)-vals(alt)))
    obj['toleranceError'] = compare(3, 2e-10)
    obj['depthChange'] = compare(4, 2e-11)
    assert obj['toleranceError'] < 1e-9 and obj['depthChange'] < 1e-4
    return obj


if __name__ == '__main__':
    print(json.dumps(metadata(), indent=2, allow_nan=False))
