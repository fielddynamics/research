"""Test local and collective conjugate drives against the native child force."""
import json
import numpy as np
from scipy.integrate import solve_ivp
from tree21 import lattice, force, chi, budgets, run
from oscillator23 import lift, oscillator
from study23 import interior, transduce


def measure(z, h, pairs, g=1.):
    """Measure one cell's contacts in the full lattice (single state)."""
    if z.shape != (h.shape[0],) or pairs.shape != (24, 2):
        raise ValueError('Expected one vector and the 24 contacts of one cell')
    n = (force(z[:, None], h, pairs, g)[:, 0] - h @ z)[pairs]
    y = z[pairs] + n
    x = np.sqrt(np.mean(abs(y)**2, axis=1))
    xx = x @ x
    if xx == 0:
        raise ValueError('No conjugate drive to project onto')
    # Infer the best real scalar and its orthogonal error BEFORE testing a law.
    mu = np.vdot(y, n).real / (2*xx)
    transverse = np.linalg.norm(n - mu*y) / np.sqrt(2*xx)
    local = transduce(interior(x))
    defect = np.max(abs(n - local[:, None]*y))
    total = np.sqrt(xx)
    rms = np.sqrt(xx / len(pairs))
    low, high = rms/(1+rms), total/(1+total)
    if g == 1:
        assert defect < 2e-13
        assert low-1e-13 <= mu <= high+1e-13
        weights = x*x / xx
        np.testing.assert_allclose([mu, transverse],
            [weights @ local, np.sqrt(weights @ (local-mu)**2)], atol=2e-13, rtol=0)
    return dict(norm=total, rms=rms, lower=low, upper=high, mu=mu,
                transverse=transverse, localError=defect)


def isolated(tol):
    _, _, h, p = lattice(0)
    shell = np.zeros((132, 2), complex)
    shell[:64, 0] = shell[64:128, 1] = chi
    np.testing.assert_array_equal(h @ shell, shell @ [[3,-2],[-2,3]])
    directions = np.tril(np.ones((3,3)))
    directions /= np.linalg.norm(directions, axis=1, keepdims=True)
    init = np.column_stack([shell[:, 1]/2, *(lift([0,0,1], d) for d in directions)])
    np.testing.assert_allclose(np.sum(abs(init)**2, axis=0), [6,1,1,1])
    assert np.all(init[p, 1:] == 0)
    t = np.array([0., .125, .25, .5, 1.])
    def integrate(rhs, state):
        s = solve_ivp(rhs, (0,1), state.ravel(), method='DOP853', t_eval=t,
                      rtol=tol, atol=tol*.001)
        assert s.success
        return s.y.T.reshape(len(t), *state.shape)
    states = integrate(lambda _, z: -1j*force(z.reshape(init.shape), h, p).ravel(), init)
    ab = integrate(lambda _, a: -1j*((3 + abs(a)/(1-abs(a)))*a - 2*a[::-1]),
                   np.array([0.,.5], complex))
    error = np.max(abs(states[:,:,0] - ab @ shell.T))
    assert error < 5e-9
    for z in states:
        np.testing.assert_allclose(budgets(z,h,p)[:2], budgets(init,h,p)[:2],
                                   rtol=0, atol=5e-9)
    rows = [dict(time=time, **measure(z[:,0],h,p)) for time,z in zip(t, states)]
    core = [dict(direction=d, **measure(states[-1,:,i],h,p))
            for i,d in enumerate(('100','110','111'),1)]
    return init, rows, core, error


def metadata():
    init, rows, core, err = isolated(2e-12)
    _, coarse, controls, _ = isolated(2e-11)
    dt = max(abs(r[k]-s[k]) for r,s in zip(rows+core,coarse+controls) for k in r
             if k != 'direction')
    assert dt < 1e-8
    _, _, h, p = lattice(0)
    off = measure(init[:,0],h,p,g=0)
    assert off['mu'] == 0 and off['localError'] > .15
    assert abs(rows[0]['mu'] - oscillator(1.)['mu']) < 1e-13
    assert rows[0]['transverse'] < 1e-13 and rows[2]['transverse'] > .04
    # Read the root in the unmodified Study 21 tree, including all incoming bonds.
    times, states = run(words=(0,1),duration=8.25)
    _, _, h, p = lattice(2)
    root = p[(p < 132).all(axis=1)]
    assert times[-1] == 8.25 and len(root) == 24
    tree = []
    for word,z in enumerate(states[-1].reshape(-1,2).T):
        row = measure(z,h,root)
        # Verify restricting the contact list leaves the 48 root entries intact.
        np.testing.assert_allclose(force(z[:,None],h,p)[root],
                                   force(z[:,None],h,root)[root], rtol=0, atol=0)
        tree.append(dict(word=word, time=times[-1], **row))
    return dict(shell=rows,core=core,tree=tree,withoutBarrier=off,
                reductionError=err,repeatError=dt)


if __name__ == '__main__':
    print(json.dumps(metadata(), indent=2, allow_nan=False))
