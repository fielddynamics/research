"""Shortest projective round trip via the opposite chamber. See TRANSFER_OPT.md."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.sparse import csr_matrix
from sympy import Matrix

from ranks import integer_matrix, kernel
from reference.gfd64.model import chi, contacts, full


def recover():
    """All linear geodesic candidates from the isolated cell, without signs as input."""
    H = full()
    A, V = H[:64, :64].astype(int), H[:64, 64:128].astype(int)
    P, Q = (2*H[128:, :64]).astype(int), (2*H[128:, 64:128]).astype(int)
    assert np.array_equal(H[:128, :128], np.block([[A, V], [V.T, A]]))
    assert np.array_equal(2*H[128:, :128], np.hstack([P, Q]))
    gram = V.T @ V
    spectrum = Matrix(gram).eigenvals()
    assert spectrum == {0: 40, 4: 6, 12: 12, 36: 6}
    candidates = []
    ranks = {}
    for d in sorted(map(int, spectrum)):
        if d == 0:
            continue
        X = np.vstack([Q, P@V, A@V - V@A, gram - d*np.eye(64, dtype=int)])
        space = kernel(integer_matrix(np.vstack([X, X@A])))
        ranks[d] = 64 - space.shape[1]
        candidates.extend(np.array(space.to_Matrix().tolist(), dtype=int).T)
    assert ranks == {4: 63, 12: 64, 36: 64}
    b, = candidates
    b *= np.sign(b[np.flatnonzero(b)[0]])
    assert np.array_equal(A@b, 3*b) and np.array_equal(V@b, -2*b)
    assert abs(b@chi) == b@b == chi@chi == 24
    return b, ranks


def measure(b, g):
    """Locate first B to A exchange from a current reversal. Symmetry doubles the leg."""
    H = csr_matrix(full())
    pairs = np.vstack([contacts, contacts + 64])
    initial = np.zeros(133, complex)
    initial[64:128] = b/2
    norm2 = np.vdot(initial, initial).real

    def velocity(z):
        v = H @ z
        r = np.sqrt(np.mean(abs(z[pairs])**2, axis=1))
        assert r.max() < 1
        v[pairs] += (g*r/(1-r))[:, None]*z[pairs]
        return -1j*v

    def rhs(t, y):
        z = y[:-1]
        v = velocity(z)
        n = np.vdot(z, z).real
        speed = np.linalg.norm(v - z*(np.vdot(z, v)/n))/np.sqrt(n)
        return np.append(v, speed)

    def turnover(t, y):
        return np.vdot(y[:64], velocity(y[:-1])[:64]).real

    turnover.terminal = True
    turnover.direction = -1
    sol = solve_ivp(rhs, (0, 4), initial, method="DOP853", events=turnover,
                    rtol=2e-12, atol=2e-14, max_step=.025)
    assert sol.status == 1
    z = sol.y[:-1, -1]
    assert np.linalg.norm(z[64:]) < 1e-10
    assert abs(abs(b@z[:64])**2/(b@b) - norm2) < 1e-10
    return sol.t[-1], 2*sol.y[-1, -1].real


def run():
    b, ranks = recover()
    print("Squared cross singular value -> stacked rank", ranks)
    rows = [(g, *measure(b, g)) for g in (0, .25, .5, 1, 2)]
    print("  g     first transfer     round-trip projective length")
    for g, t, length in rows:
        print(f"{g:4.2f}    {t:.12f}        {length:.12f}")
    # Compare only after identifying the profile and integrating all trajectories.
    assert abs(rows[0][2] - np.pi) < 1e-10
    assert all(length > np.pi for _, _, length in rows[1:])
    return rows


if __name__ == "__main__":
    run()
