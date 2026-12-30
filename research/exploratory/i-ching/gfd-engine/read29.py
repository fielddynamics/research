"""Study 29. Native Origin read, Walsh covariance and projected closure."""
import json
import numpy as np
from reference.gfd64.model import T, chi, c, u, k, f, index
from singer27 import readout, times
from stationary import H, PAIRS, action_density


def chambers(a, sign=1):
    return np.r_[a, sign*a, np.zeros(4, dtype=a.dtype)]


def frames():
    h = np.column_stack((np.ones(4, int), T))
    d = np.diag([1, -1, -1, -1])
    base = np.array([(f == i) & (c == i) for i in range(4)], int)
    origin2 = -np.column_stack((d @ h.T @ base, h.T @ base))
    np.testing.assert_array_equal(origin2, 2*H[128:, :128])
    np.testing.assert_array_equal(origin2 @ origin2.T, 32*np.eye(4))
    # Word and tile addresses differ by an invertible binary map.
    w = np.kron(h, np.kron(h, h))
    p = [index[v] for v in zip(c, u, k)]
    word = w[np.ix_(p, p)]
    np.testing.assert_array_equal(word @ chi, -16*(f == 0)*chi)
    def character(a, b):
        t = times(a, b)
        return (-1)**(t ^ times(t, t))
    g = np.array([[character(a,b) for b in range(4)] for a in range(4)])
    singer = np.kron(g, np.kron(g, g))
    return dict(word=word, singerTile=singer)


def force(z):
    return action_density(z, 1)[0]


def test_walsh(w):
    U = np.eye(132)
    U[:128, :128] = np.kron(np.eye(2), w/8)
    np.testing.assert_array_equal(U.T @ U, np.eye(132))
    # Assemble directly in read coordinates using transported pair rows.
    K = U @ H @ U.T
    rows = U.T[PAIRS]
    def transformed(y):
        pair = rows @ y
        r = np.sqrt(np.mean(abs(pair)**2, axis=1))
        assert max(r) < 1
        return K @ y + np.einsum('pij,pi->j', rows, pair*(r/(1-r))[:,None])
    z = chambers(chi)/4
    mu = 4/3
    y = U @ z
    np.testing.assert_allclose(force(z), mu*z, atol=1e-14)
    err = np.linalg.norm(transformed(y) - mu*y)
    rng = np.random.default_rng(29)
    a = (rng.normal(size=132) + 1j*rng.normal(size=132))/8
    off = np.linalg.norm(transformed(U@a) - U@force(a))
    assert max(err, off) < 1e-13
    wrong = force(y)
    best = (y @ wrong)/(y @ y)
    perpendicular = np.linalg.norm(wrong - best*y)**2
    # Even the untransformed linear term has this much transverse power.
    hy = H @ y
    assert y@hy == y@y == 3
    np.testing.assert_allclose(wrong-hy, y/(np.sqrt(8)-1), atol=1e-14)
    np.testing.assert_allclose(perpendicular, (hy-y)@(hy-y), atol=1e-13)
    np.testing.assert_array_equal(np.count_nonzero(y[:64]), 6)
    return dict(closureError=err, complexForceError=off,
                naiveMu=best, naiveResidual2=float((hy-y)@(hy-y)),
                naiveFixedMuResidual2=np.linalg.norm(wrong-mu*y)**2,
                naiveMaxRadiusAtFourFifths=float((4/5)*np.sqrt(2)))


def hidden_pair():
    Q, _, _ = readout()
    # Scaled contrasts are integer-valued by singer27.readout().
    R = np.rint(Q*np.sqrt(192)).astype(int)
    np.testing.assert_allclose(R/np.sqrt(192), Q)
    read = np.eye(132, dtype=int)[-4:].tolist()
    P = np.vstack((np.pad(np.kron(np.eye(2, dtype=int), R.T), ((0,0),(0,4))), read))
    np.testing.assert_array_equal(P @ P.T, np.diag([192]*42 + [1]*4))
    a = (f == c)*(((f ^ u) == 1).astype(int) - ((f ^ u) == 2))
    b = 2*(np.eye(64, dtype=int)[1] - np.eye(64, dtype=int)[2])
    # Scale both states by five. All occupied contacts have radius 4/5.
    z = 4*chambers(chi)
    states = np.array([z + chambers(x,-1) for x in (a,b)])
    np.testing.assert_array_equal(abs(states[:, PAIRS]), 4*np.ones((2,24,2)))
    np.testing.assert_array_equal(P @ states[0], P @ states[1])
    np.testing.assert_array_equal((states**2).sum(axis=1), [784,784])
    H2 = (2*H).astype(int)
    np.testing.assert_array_equal(H2, 2*H)
    residual10 = states @ H2.T + 8*z - 10*states
    np.testing.assert_array_equal(residual10 @ P.T, np.zeros((2,46)))
    np.testing.assert_array_equal((residual10**2).sum(axis=1), [0,2560])
    np.testing.assert_array_equal(residual10 @ z, [0,0])
    np.testing.assert_allclose(force(states/5)-states, residual10/10, atol=1e-13)
    return dict(rank=46, nullity=86, power=784/25, mu=5,
                projectedResidual2=[0,0], fullResidual2=[0,128/5])


def metadata():
    tests = {name:test_walsh(w) for name,w in frames().items()}
    assert [v['naiveResidual2'] for v in tests.values()] == [36,39]
    return dict(originRank=4, originTileNullity=124, walsh=tests,
                singerAndOrigin=hidden_pair())


if __name__ == '__main__':
    print(json.dumps(metadata(), allow_nan=False, indent=2))
