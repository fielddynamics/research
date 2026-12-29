"""Native triangle vs signed aperture, Studies 19–22. Python 3, NumPy, SciPy.

Run python native/check.py. Optional --upstream PATH compares matrices to a
local fielddynamics/research checkout with its gravity dependencies installed.
"""
from itertools import permutations, product, combinations
import argparse
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import block_diag


def eye(n):
    return np.eye(n, dtype=int)


def equal(a, b):
    assert np.array_equal(a, b), (a, b)


D = range(4)
pairs = tuple(permutations(D, 2))
words = tuple(permutations(D))
chi = np.array([(-1)**sum(i > j for i, j in combinations(w, 2)) for w in words])
v = np.array([int((i, j) in [(1, 2), (2, 3), (3, 1)])
              - int((j, i) in [(1, 2), (2, 3), (3, 1)]) for i, j in pairs])
rows = np.array([[int(i == a) for i, j in pairs] for a in D])
cols = np.array([[int(j == a) for i, j in pairs] for a in D])
transpose = eye(12)[:, [pairs.index((j, i)) for i, j in pairs]]
M = rows.T @ rows - eye(12)
T = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])
TA = np.column_stack([np.ones(4, int), T])
TB = np.column_stack([np.ones(4, int), -T])
off = np.ones((4, 4), int) - eye(4)
zero = np.zeros((4, 4), int)
blank = np.zeros((4, 12), int)
# Study 19, reordered as lateral A, lateral B, bases A, bases B, origin.
H = -np.block([
    [M, transpose, rows.T, cols.T, blank.T],
    [transpose, M, cols.T, rows.T, blank.T],
    [rows, cols, zero, off, TA],
    [cols, rows, off, zero, TB],
    [blank, blank, TA.T, TB.T, zero],
])
R = np.array([[int(w[:2] == p) for w in words] for p in pairs])
A = eye(24)[:, [words.index((i, k, j, l)) for i, j, k, l in words]]
B = eye(24)[:, [words.index((j, i, k, l)) for i, j, k, l in words]]
shell = -2*eye(24) - A - B
link = eye(36)[:, 12:24] @ M @ R
K = np.block([[shell, link.T], [link, H]])
uA = eye(36)[:, :12] @ v
uB = eye(36)[:, 12:24] @ v
signed = np.r_[chi, np.zeros(36, int)]


def initial(eps):
    q = [(1., 0., -1.)[(i ^ j)-1] + eps*(i == 1) for i, j in pairs]
    return np.r_[np.zeros(36), q, np.zeros(12)].astype(complex)


def exact_checks():
    equal(K, K.T)
    equal(K @ signed, np.zeros(60, int))
    # Isolate Study 19 interchamber coupling V, with no links to origin sites.
    mask = np.isin(np.arange(36), list(range(12)) + list(range(24, 28)))
    V = H * (mask[:, None] != mask[None, :])
    V[-4:] = 0
    V[:, -4:] = 0
    equal(V @ uB, uA)
    equal(V @ uA, uB)
    equal((H - V) @ uB, uB)
    equal((H - V) @ uA, uA)
    equal(rows @ v, np.zeros(4, int))
    equal(cols @ v, np.zeros(4, int))
    # Independent Walsh read, normalized by eight on 64 addresses.
    h = 2*eye(4)-1
    h[:, 0] = h[0, :] = 1
    grid = tuple(product(D, repeat=3))
    w8 = np.kron(np.kron(h, h), h)
    L = np.array([[int(w[:2] == p) for w in grid] for p in pairs])
    embed = eye(64)[:, [grid.index(w[:3]) for w in words]]
    equal(L @ embed @ chi, 0*v)
    equal(L @ w8 @ embed @ chi, 16*v)
    equal(w8 @ embed @ chi, -16*embed @ (chi * [int(w[3] == 0) for w in words]))
    total = np.zeros(12, int)
    for a in D:
        def trans(xs):
            return eye(len(xs))[:, [xs.index(tuple(i ^ a for i in w)) for w in xs]]
        p2, p4 = trans(pairs), trans(words)
        P = block_diag(p4, p2, p2, trans([(i,) for i in D]),
                       trans([(i,) for i in D]), np.diag(TA[a]))
        equal(K @ P, P @ K)
        equal(P @ signed, signed)
        equal(P @ initial(0), initial(0))
        equal(p4 @ (R.T @ R), (R.T @ R) @ p4)
        total += p2 @ v
    equal(total, 0*v)
    # Integer Krylov check of the linear control. Truncate at degree four,
    # which is all the expansion needs. The note gives an all-time argument.
    for eps in (0, .25):
        x = (4*initial(eps).real).astype(int)
        for _ in range(5):
            assert uB @ x[24:] == uA @ x[24:] == 0
            x = K @ x
        s4 = M @ (4*initial(eps)[36:48].real).astype(int)
        assert v @ (s4*abs(s4)) == 16*4*eps
        corr = sum(z*abs(s4[pairs.index((i, j))])*s4[pairs.index((i, k))]
                   for z, (i, j, k, _) in zip(chi, words))
        assert corr == 16*(-8+4*eps)
    print('Exact matrix, Walsh, symmetry, and fourth-order checks passed')


def upstream(path):
    # Check the state ordering and the reconstructed dynamical matrices.
    sys.path.insert(0, str(path.resolve() / 'research/gravity/aperture-source'))
    import source as st22
    st19 = st22.m.previous.st19
    E = eye(36)
    U = np.column_stack((st19.A, st19.B, E[:, st19.cell.base], E[:, st19.O]))
    equal(U.T @ U, E)
    equal(U.T @ st19.H @ U, H)
    U60 = block_diag(eye(24), U)
    equal(U60.T @ np.asarray(st22.m.joint(), int) @ U60, K)
    equal(chi, np.asarray(st22.CHI, int).ravel())
    equal(st19.TRI, v)
    print('Matched upstream H36, H60, chi and triangle exactly')


def simulate(eps, eta):
    # All sites evolve. Neither chi nor the test triangle enters the ODE.
    k = K.astype(complex)
    y0 = initial(eps)
    def rhs(t, y):
        f = k @ y
        z = y[:24].reshape(-1, 2)
        m, d = (z[:, 0]+z[:, 1])/2, (z[:, 0]-z[:, 1])/2
        r = np.sqrt(abs(m)**2+eta*abs(d)**2)
        assert np.max(r) < 1
        f[:24] += ((r/(1-r))[:, None]*np.column_stack([m+eta*d, m-eta*d])).ravel()
        return -1j*f
    times = np.array([.005, .01, .16, .32])
    sol = solve_ivp(rhs, (0, times[-1]), y0, method='DOP853', t_eval=times,
                    rtol=1e-13, atol=1e-15, max_step=.002)
    assert sol.success
    y = sol.y
    assert max(abs((abs(y)**2).sum(axis=0) - np.vdot(y0, y0))) < 2e-12
    alpha, cb, ca = (chi @ y[:24])/24, (v @ y[36:48])/6, (v @ y[24:36])/6
    def onset(z):
        scaled = z.imag/times**4
        return 2*scaled[0] - scaled[1]
    if eps == 0:
        assert max(abs(cb)) < 1e-13 and max(abs(ca)) < 1e-13
    assert abs(onset(alpha) - eta*(2-eps)/48) < 2e-5
    if eta == 0:
        assert max(abs(alpha)) < 1e-13
    assert abs(onset(cb) + eps/9) < 2e-5
    print(f'{eps:5.3f} {eta:4.2f} {abs(alpha[-1]):12.6g} {abs(cb[-1]):12.6g} '
          f'{abs(ca[-1]):12.6g} {onset(alpha):14.8g} {onset(cb):14.8g}')


if __name__ == '__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--upstream', type=Path)
    args = parser.parse_args()
    exact_checks()
    if args.upstream:
        upstream(args.upstream)
    print('  eps  eta   |alpha|.32      |cB|.32      |cA|.32    Im alpha/t4       Im cB/t4')
    for epsilon, eta in product((0, .125, .25, .5), (0, .25, 1)):
        simulate(epsilon, eta)
