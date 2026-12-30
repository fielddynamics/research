"""Certify the equal-site-power sign bound on the isolated linear GFD64 cell."""
import os
os.environ['OPENBLAS_NUM_THREADS'] = '1'
import numpy as np
import sympy as sp
from scipy.linalg import eigh
from reference.gfd64.model import full, f, c, u, chi

# Work with twice H. In this convention every input to the rank test is integral.
H = full()
A = (2 * H).astype(np.int64)
assert np.array_equal(A, 2 * H) and np.array_equal(A, A.T)
I = np.eye(132, dtype=np.int64)
loop = np.array([4, 6, 3, 9, 8, 11, 1, 14, 12, 13, 2, 7])
R = np.zeros((8, 132, 132), dtype=np.int64)
for l in range(8):
    i = 64 * (l // 4) + (loop ^ (21 * (l % 4)))
    j = np.roll(i, -1)
    R[l, i, j], R[l, j, i] = -A[i, j], A[i, j]


def chambers(x, parity=-1):
    return np.r_[x, parity * x, np.zeros(4, dtype=np.int64)]


base = (f == c)
b = chambers(base * (1 - 2 * (u == f)))
h = chambers(base * (1 + 2 * (u == f)))  # h denotes the energy-2 pattern c in the text
w = chambers((base & (u != f)).astype(np.int64))
d = [chambers(base * np.array(row)[f ^ u]) for row in [(0, 1, -1, 0), (0, 1, 0, -1)]]
s = {5: chambers(chi), 1: chambers(chi, 1)}
C = I[s[5] != 0]
assert C.shape == (48, 132)
P = np.zeros((36, 132))
P[:32, :128] = np.kron(np.eye(32), np.ones((1, 4)) / 2)
P[32:, 128:] = np.eye(4)


def modular_ranks(blocks, prime=1009):
    """Lower bounds on real ranks from nonzero minors over a prime field."""
    pivots, bounds = {}, []
    for rows in blocks:
        for row in rows:
            v = row % prime
            for k in range(v.size):
                if v[k] == 0:
                    continue
                if k not in pivots:
                    pivots[k] = (pow(int(v[k]), -1, prime) * v) % prime
                    break
                v = (v - v[k] * pivots[k]) % prime
        bounds.append(len(pivots))
    return bounds


def powers(matrix, count, prime=1009):
    block = C.copy()
    for _ in range(count):
        yield block
        block = (block @ matrix) % prime


def exact():
    for v, energy in [(b, 6), (h, 2), (d[0], 5), (d[1], 5), (s[5], 5), (s[1], 1)]:
        assert np.array_equal(A @ v, 2 * energy * v)
    assert b @ b == 32 and h @ h == 96 and b @ h == 0
    assert np.array_equal(4 * w, 3 * b + h) and w @ w == 24
    assert np.array_equal((A - 8 * I) @ w, 3 * b - h)
    D = np.stack([b, h, *d])
    assert not np.any(C @ D.T) and modular_ranks([D]) == [4]
    ranks = modular_ranks(powers(A, 6))
    assert ranks == [48, 83, 110, 123, 127, 128]
    print('Disjoint rank bounds', ranks)
    expected = {
        5: ([48, 94, 116, 126, 127, 128], [47, 90, 112, 122, 123, 124]),
        1: ([48, 88, 116, 126, 127, 128], [47, 87, 115, 125, 126, 127]),
    }
    for energy, sign in s.items():
        assert sign @ sign == 48 and not np.any(P @ sign)
        channel = np.ones(8, dtype=np.int64)
        if energy == 1:
            channel[4:] = -1
        for partner in [b, h]:
            assert np.array_equal(partner @ (R @ sign).T, 24 * channel)
        # Six positive contributions of four per oriented loop.
        for l in range(8):
            i = 64 * (l // 4) + (loop ^ (21 * (l % 4)))
            j = np.roll(i, -1)
            terms = R[l, i, j] * (b[i] * sign[j] - b[j] * sign[i])
            assert np.array_equal(terms, np.tile([0, 4, 4, 0], 3) * channel[l])
        assert not np.any(np.stack(d) @ (R @ sign).T)
        shifted = A - 2 * energy * I
        blocks = list(powers(shifted, 12))
        even, odd = modular_ranks(blocks[::2]), modular_ranks(blocks[1::2])
        assert (even, odd) == expected[energy]
        # Exact nullspace over the rationals. Neither equal-energy directions
        # nor the two disjoint energy-5 modes can affect the sign contrast.
        V = sp.Matrix.hstack(*sp.Matrix(shifted).nullspace())
        assert V.cols == (6 if energy == 5 else 1)
        assert sp.Matrix(R @ sign) * V == sp.zeros(8, V.cols)
        assert not np.any(np.vstack(blocks[::2]) @ D.T % 1009)
        assert not np.any(np.vstack(blocks[1::2]) @ D.T % 1009)
        assert 132 - odd[-1] == (2 + V.cols if energy == 5 else 4 + V.cols)
        print('Sign energy', energy, 'even', even, 'odd', odd, 'equal-energy dimension', V.cols)


def witnesses():
    # Independent evolution by the full real symmetric eigensolve. No use of
    # the two-mode formula to construct the evolved states.
    values, vectors = eigh(H)
    t = np.linspace(0, 2 * np.pi, 241)
    propagators = np.exp(-1j * t[:, None] * values)
    def evolve(v):
        return (propagators * (vectors.T @ v)) @ vectors.T

    def currents(z):
        return np.stack([np.sum((z.real @ M) * z.imag, axis=1) for M in R])

    def close(x, y):
        np.testing.assert_allclose(x, y, atol=3e-12, rtol=0)

    for energy, sign in s.items():
        for partner in [b, w]:
            visible = partner / np.linalg.norm(partner)
            hidden = sign / np.sqrt(48)
            plus = evolve((visible + hidden) / np.sqrt(2))
            minus = evolve((visible - hidden) / np.sqrt(2))
            close(plus @ P.T, minus @ P.T)
            close(np.abs(plus)**2, np.abs(minus)**2)
            close(np.sum(np.abs(plus)**2, axis=1), np.ones(t.size))
            separation = np.sqrt(3 / 8) * np.sin((6 - energy) * t)
            if partner is w:
                separation = (3 * np.sin((6 - energy) * t) +
                              np.sin((2 - energy) * t)) / (4 * np.sqrt(2))
                if energy == 5:
                    close(separation, np.sin(t)**3 / np.sqrt(2))
            target = np.tile(separation, (8, 1))
            if energy == 1:
                target[4:] *= -1
            close(currents(plus), target / 2)
            close(currents(minus), -target / 2)
            close(np.max(np.abs(target)), np.sqrt(3 / 8) if partner is b else 1 / np.sqrt(2))
            print('Sign energy', energy, 'partner', 'b' if partner is b else 'W',
                  'peak separation', np.max(np.abs(target)))

    # Boundary of the single-sign theorem. Two coherent signed components
    # can concentrate their response on one chamber.
    both = (s[5] + s[1]) / np.sqrt(96)
    plus = evolve((w / np.sqrt(24) + both) / np.sqrt(2))
    minus = evolve((w / np.sqrt(24) - both) / np.sqrt(2))
    close(plus @ P.T, minus @ P.T)
    close(np.abs(plus)**2, np.abs(minus)**2)
    close((currents(plus) - currents(minus))[:, 60], np.r_[np.ones(4), np.zeros(4)])


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    exact()
    witnesses()
    print('PASS sharp bound · exact rank certificates and all eight current traces')
