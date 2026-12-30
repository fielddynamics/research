"""Study 24. Eliminate all 96 child contrasts at prescribed parent reads."""
from math import isqrt
import numpy as np
from scipy.optimize import brentq, root
from sympy import Matrix
from oscillator23 import S, lift
from relay21 import lattice, force, budgets


def certificate(h, p, B, D, Y):
    """Exact descent ray, nonsingularity and rational stationary lift."""
    H = (2*h.toarray()).astype(int)
    np.testing.assert_array_equal(H, 2*h.toarray())
    ray = np.zeros(64, int)
    ray[[1, 20, 43, 62]] = 1
    ray[[3, 22, 41, 60]] = -1
    w = np.r_[ray, ray, np.zeros(4, int)]
    assert not w[p].any() and not w[:128].reshape(-1, 4).sum(1).any()
    assert w@H@w == -96 and w@w == 16
    U = (2*D).astype(int)
    np.testing.assert_array_equal(U, 2*D)
    np.testing.assert_array_equal(U.T@U, 4*np.eye(96, dtype=int))
    assert Matrix(U.T@H@U).to_DM().det() != 0
    X = np.rint(B*np.sqrt(32)).astype(int)
    np.testing.assert_allclose(X/np.sqrt(32), B, atol=1e-15, rtol=0)
    Z = np.rint(Y*235*np.sqrt(32)).astype(int)
    diff = Z-235*X
    assert not diff[128:].any() and not diff[:128].reshape(32, 4, 3).sum(1).any()
    assert not (U.T@H@Z).any()
    np.testing.assert_array_equal(Z.T@H@Z, -556*235*64*np.eye(3, dtype=int))
    # r^2 = n/d for the three unit directions. Bound each radical
    # from below and above on the 10^-12 grid by integer square root.
    grid = 10**12
    bounds = []
    for axis in np.tri(3, dtype=int):
        n = ((Z[p]@axis)**2).sum(axis=1)
        d = 64*235**2*int(axis@axis)
        floor = [isqrt(int(v)*grid**2//d) for v in n]
        bounds.append([4*sum((r+s)**3 for r in floor) for s in (0, 1)])
    assert bounds[0][0] > bounds[1][1] and bounds[1][0] > bounds[2][1]
    return np.array(bounds, float)/(3*grid**3)


def metadata():
    _, _, h, p = lattice(0)
    B = np.array([lift([0, 0, 1], z) for z in np.eye(3)]).T
    D = np.zeros((132, 96))
    D[:128] = np.kron(np.eye(32), S/2)
    A, R = D.T@(h@D), D.T@(h@B)
    eig = np.linalg.eigvalsh(A)
    assert eig[18] < -1 and eig[19] > .5

    def extension(mu):
        return B-D@np.linalg.solve(A+mu*np.eye(96), R)

    def quadratic(mu):
        y = extension(mu)[:, 0]
        return y@(h@y)

    bounds = certificate(h, p, B, D, extension(0))

    def branch(mu):
        Y = extension(mu)
        q = quadratic(mu)
        ratio = np.linalg.norm(Y[:, 0]-B[:, 0])
        np.testing.assert_allclose(Y.T@(h@Y), q*np.eye(3), atol=1e-13)
        np.testing.assert_allclose(Y.T@Y, (1+ratio**2)*np.eye(3), atol=1e-13)
        cubic, checks = [], []
        for k, axis in enumerate(np.tri(3)):
            z = axis/np.linalg.norm(axis)
            y, b = Y@z, B@z
            r = np.sqrt(np.mean(y[p]**2, axis=1))
            C = 4*np.sum(r**3)/3
            cubic.append(C)
            if mu == 0:
                assert bounds[k, 0] <= C <= bounds[k, 1]
            # Solve for normalized contrasts and (if constrained) multiplier.
            # Keep the native finite-amplitude force and energy independent.
            init = D.T@y
            init[abs(init) < 1e-13] = 0.
            if mu:
                init = np.r_[init, mu]
            for a in (.04, .02, .01):
                def equations(t):
                    d = t[:96]
                    x = a*(b+D@d)
                    g = D.T@force(x[:, None], h, p)[:, 0]/a
                    if mu:
                        return np.r_[g+t[-1]*d, d@d-ratio**2]
                    return g
                sol = root(equations, init, tol=1e-11)
                err = np.linalg.norm(equations(sol.x))
                assert sol.success and err < 1e-11
                if mu:
                    assert sol.x[-1]+eig[0] > 0
                x = a*(b+D@sol.x[:96])
                power, energy, _ = budgets(x[:, None], h, p)
                if mu:
                    assert abs(power[0]/a**2-1-ratio**2) < 1e-11
                observed = (energy[0]/a**2-q)/a
                checks.append(dict(direction=('100','110','111')[k], amplitude=a,
                                   cubicEstimate=observed, residual=err))
            extrap = 2*checks[-1]['cubicEstimate']-checks[-2]['cubicEstimate']
            assert abs(extrap/C-1) < .001
        assert cubic[0] > cubic[1] > cubic[2]
        return dict(multiplier=mu, detailRatio=ratio, quadratic=q, cubic=cubic,
                    axisOverDiagonal=cubic[0]/cubic[2], checks=checks)

    fixed = brentq(lambda m: np.linalg.norm(extension(m)[:, 0]-B[:, 0])-.25, 8, 20)
    tuned = brentq(quadratic, 8, 20)
    return dict(unbounded=True, rayEnergy=-48, rayPower=16, negativeModes=19,
                minimumEigenvalue=eig[0], directions=['100', '110', '111'],
                stationary=branch(0), constrained=branch(fixed), tuned=branch(tuned))


if __name__ == '__main__':
    import json
    import sys
    from pathlib import Path
    data = metadata()
    for key in ('stationary', 'constrained', 'tuned'):
        row = data[key]
        print(key, {k:v for k,v in row.items() if k != 'checks'})
        print('max residual', max(c['residual'] for c in row['checks']))
    if len(sys.argv) > 1:
        Path(sys.argv[1]).write_text(json.dumps(data, allow_nan=False))
    print('PASS descent witness, exact saddle and cubic separation, fixed power and tuned controls')
