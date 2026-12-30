"""Vacuum nonlinear eigenstates on open diamond balls. See BOUND25.md."""
from functools import lru_cache
import json
import numpy as np
import vortex17
from throat25 import currents, A, B
from tree21 import lattice, force

ACTIVE = vortex17.pairs[vortex17.active]
PHASE = np.exp(2j*np.pi*np.arange(3)/3)


@lru_cache(None)
def first_cell(mu):
    return vortex17.carrier(mu)[:132]


def solve(depth, mu):
    """Fix phases of the three antisymmetric parts, then test all equations."""
    _, _, h, pairs = lattice(depth)
    x = np.zeros(h.shape[0], complex)
    x[:132] = first_cell(mu)
    active_rows = h[ACTIVE.ravel()]
    for iteration in range(2000):
        y = force(x[:, None], h, pairs)[:, 0]/mu
        u = x[ACTIVE].mean(axis=1)
        b = ((x[ACTIVE[:, 0]]-u)*PHASE.conj()).real
        v = active_rows@x
        left, right = v[::2], v[1::2]
        f = mu-((left-right)*PHASE.conj()).real/(2*b)
        r = f/(1+f)
        u = ((left+right)/2+u)/(mu+1-f)
        a = np.sqrt(r*r-abs(u)**2)*PHASE
        y[ACTIVE[:, 0]] = u+a
        y[ACTIVE[:, 1]] = u-a
        delta = np.linalg.norm(y-x)
        x = y
        if iteration >= 25 and delta < 3e-15:
            break
    residual = np.linalg.norm(force(x[:, None], h, pairs)[:, 0]-mu*x)
    assert residual < 1e-11
    return x, residual, iteration+1


def measure(depth, mu):
    _, shell, h, pairs = lattice(depth)
    x, residual, steps = solve(depth, mu)
    power = np.bincount(shell, weights=np.sum(abs(x.reshape(-1, 132))**2, axis=1))
    data = currents(x)
    reverse = currents(x.conj())
    for name in ('inlet', 'outlet', 'direct', 'timeSum', 'winding'):
        assert abs(data[name]+reverse[name]) < 1e-14
    assert data['winding'] == -5 and data['timeMax'] < -1e-4
    assert min(data['inlet'], data['outlet']) > 5e-8
    assert abs(data['inlet']-data['outlet']) < 1e-13
    assert power[0]/power.sum() > .999 and np.all(power[1:] < power[:-1])
    cuts = []
    for d in range(depth):
        n = 132*np.count_nonzero(shell <= d)
        cuts.append(-2*np.vdot(x[:n], h[:n, n:]@x[n:]).imag)
    assert np.max(np.abs(cuts)) < 1e-13
    def outward(part):
        return -2*np.vdot(x[part], h[part, 132:]@x[132:]).imag
    assert abs(outward(A)+data['inlet']+data['direct']) < 1e-13
    assert abs(outward(B)-data['outlet']-data['direct']) < 1e-13
    return dict(mu=mu, depth=depth, sites=len(shell), steps=steps, residual=residual,
                peak=np.linalg.norm(x[pairs], axis=1).max()/np.sqrt(2),
                totalPower=power.sum(), shellPower=power.tolist(), cutFlux=cuts,
                outwardA=outward(A), outwardB=outward(B), **data)



def certificate():
    """Integer enclosure in Z[omega], using the C3 action. See BOUND25.md."""
    from fractions import Fraction
    from math import isqrt
    from swirl import loop, tail
    from reference.gfd64.model import act
    xyz, shell, h, pairs = lattice(6)
    n = h.shape[0]
    m = 10**20
    z = solve(5, 30.)[0]
    sites = {tuple(r): i for i, r in enumerate(xyz)}
    q = np.array([sites[tuple(np.roll(r, 1))] for r in xyz])
    p = act([0, 2, 3, 1]).argmax(axis=0)
    g = (132*q[:, None]+np.r_[p, 64+p, 128, 130, 131, 129]).ravel()
    assert np.array_equal(g[ACTIVE], np.roll(ACTIVE, -1, axis=0))
    assert np.array_equal(g[g[g]], np.arange(n))
    assert (h[g][:, g]-h).nnz == 0
    assert {tuple(sorted(a)) for a in pairs} == {tuple(sorted(a)) for a in g[pairs]}

    mat = h.copy()
    assert np.max(abs(mat.data*36-np.rint(mat.data*36))) < 1e-12
    mat.data = np.rint(mat.data*36).astype(np.int64)
    assert np.max(abs(mat).sum(axis=1)) <= 17*36
    weights = np.ones(n, dtype=np.int64)
    weights[ACTIVE] = 3
    assert max(abs(mat)@weights) <= 24*36
    assert max(abs(mat[ACTIVE.ravel()]).sum(axis=1)) <= 10*36
    np.testing.assert_array_equal(mat[ACTIVE.ravel()][:, ACTIVE.ravel()].toarray(),
                                  36*np.kron(np.eye(3, dtype=int), [[1, -2], [-2, 1]]))

    def rounded(a):
        d = round(2*a.imag*m/np.sqrt(3))
        return round(a.real*m+d/2), d

    def rotate(a):
        c, d = a
        return -d, c-d

    def square(a):
        c, d = a
        return c*c-c*d+d*d

    # Represent x_i = (c_i + omega*d_i)/m. Force exact cyclic symmetry.
    x = np.zeros((n, 2), dtype=object)
    for i in range(len(z)):
        j, k = g[i], g[g[i]]
        if i < min(j, k):
            x[i] = rounded(z[i])
            x[j] = rotate(x[i])
            x[k] = rotate(x[j])
    i, j = ACTIVE[0]
    u = np.array(rounded((z[i]+z[j])/2), dtype=object)
    b = round((z[i]-z[j]).real*m/2)
    for k, sign in [(i, 1), (j, -1)]:
        x[k] = u+[sign*b, 0]
        x[g[k]] = rotate(x[k])
        x[g[g[k]]] = rotate(x[g[k]])
    assert all(tuple(x[g[k]]) == rotate(x[k]) for k in range(n))
    assert not x[132*np.count_nonzero(shell < 6):].any()
    assert 963*m < 1000*b < 965*m and square(u)*10**8 < m*m
    rest = np.ones(n, bool)
    rest[ACTIVE] = False
    assert max(map(square, x[rest]))*10000 < 49*m*m

    hx = np.add.reduceat(mat.data[:, None]*x[mat.indices], mat.indptr[:-1], axis=0)
    # Floor the ordinary radii and compare both coefficients after clearing denominators.
    radius = np.zeros(n, dtype=object)
    for a, c in pairs:
        if rest[a]:
            radius[a] = radius[c] = isqrt((square(x[a])+square(x[c]))//2)
    err = (hx-1080*x)*(m-radius[:, None])+36*x*radius[:, None]
    assert max(abs(err[rest]).ravel())*10**14 < 1080*m*(m-max(radius))
    # Only the first active pair is needed by symmetry. Its phase is 1.
    f = 30-Fraction(2*(hx[i, 0]-hx[j, 0])-(hx[i, 1]-hx[j, 1]), 144*b)
    r = f/(1+f)
    v = [(Fraction(t, 72)+s)/(31-f) for t, s in zip(hx[i]+hx[j], u)]
    assert Fraction(53, 2) < f < 27
    assert sum(abs(a-c) for a, c in zip(u, v))*10**14 < m
    assert abs((m*r)**2-square(v)-b*b)*10**15 < m*m

    def current(src, dst):
        a, b = x[src].T
        c, d = x[dst].T
        return -(a@(mat[src, dst].toarray()@d)-b@(mat[src, dst].toarray()@c))

    # J = sqrt(3) times this integer divided by 36 m^2.
    origin = slice(128, 132)
    assert current(A, origin)*10**8 > 36*m*m
    assert current(B, origin)*10**8 < -36*m*m
    assert current(A, B)*10**6 < -36*m*m
    a, b = x[loop].T
    c, d = x[tail].T
    assert np.all(np.asarray(mat[loop, tail]).ravel() < 0)
    assert max(a*d-b*c)*10**5 < -m*m
    assert min(abs(b))*10**10 > m
    assert np.count_nonzero((b > 0) & (d < 0)) == 5
    return dict(mu=30, radius=1e-12, lipschitzBound=.88, winding=-5,
                inletLowerBound=1e-8, directUpperBound=-1e-6)


def metadata():
    rows = []
    for mu in (10., 30.):
        runs = [measure(depth, mu) for depth in (1, 3, 5)]
        for key in ('inlet', 'direct', 'timeSum', 'totalPower'):
            assert abs(runs[-1][key]-runs[-2][key]) < 1e-11
        rows.extend(runs)
    return dict(rows=rows, certificate=certificate())


if __name__ == '__main__':
    print(json.dumps(metadata(), indent=2, allow_nan=False))
