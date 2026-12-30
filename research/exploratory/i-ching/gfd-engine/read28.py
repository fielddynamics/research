"""One scalar Origin sees a history of the B0 contrast launch. See READ28.md."""
from itertools import permutations
import json

import numpy as np
from scipy.linalg import block_diag, eigh, svdvals
from scipy.sparse import csr_matrix

from gravity_units import H, rank_exact
from reference.gfd64.model import act, T, chi
from singer27 import readout

Q, _, grade = readout()
F = np.rint(np.sqrt(192)*Q).astype(int)
D = np.arange(4)
ZERO = np.zeros(3)


def integer(a):
    np.testing.assert_array_equal(a, np.rint(a))
    return a.astype(np.int64)


def pieces():
    # Unscaled real-space bonds, with 36 clearing the denominators.
    local = integer(36*H(0, ZERO).real[:132, :132])
    ports = np.array([integer(36*H(x, ZERO).real[:132, 132:]) for x in np.eye(4)])
    for p in permutations(D):
        t = act(p)
        u = block_diag(t, t, 1, T[list(p)].T@T//4)
        np.testing.assert_array_equal(u.T@u, np.eye(132))
        np.testing.assert_array_equal(u@local@u.T, local)
        np.testing.assert_array_equal(u@ports@u.T, ports[list(p)])
    return local, ports


def build(local, ports, offsets, n):
    k = np.kron(np.eye(2*n, dtype=int), local)
    for j in range(n):
        for a, b in zip(offsets, ports):
            target = (j+a) % n
            left = slice(264*j, 264*j+132)
            right = slice(264*target+132, 264*target+264)
            k[left, right] += b
            k[right, left] += b.T
    return csr_matrix(k)


def lower(k, index, prime):
    v = np.eye(1, k.shape[0], index, dtype=np.int64).ravel()
    basis = {}
    orders = []
    for order in range(26):
        x = v[64:128]@F % prime
        for j in range(21):
            if not x[j]:
                continue
            if j not in basis:
                basis[j] = (x*pow(int(x[j]), -1, prime)) % prime
                orders.append(order)
                break
            x = (x-x[j]*basis[j]) % prime
        v = (k@v) % prime
    return orders


def history(k, d, n, unit, index, r):
    # Fourier inversion for a localized launch, positive-phase convention.
    wave = (np.pi/(2*n))*(T.T@d)
    np.testing.assert_allclose(T@wave, 2*np.pi*d/n)
    times = np.outer([1, np.pi/2, np.pi], np.arange(1, 22))
    rows = np.zeros((*times.shape, 21), complex)
    for j in range(n):
        phase = np.exp(2j*np.pi*j*np.arange(n)/n)
        h = H(1, j*wave)
        # Applying K to a plane wave gives 36 times its Bloch block.
        z = np.kron(phase[:, None], np.eye(264))
        np.testing.assert_allclose(k@z, np.kron(phase[:, None], 36*h), atol=1e-11)
        e, v = eigh(h)
        rows += phase[unit]/n*(np.exp(-1j*times[..., None]*e)*v[index])@(v[64:128].conj().T@Q)
    out = []
    for dt, mat in zip(times[:, 0], rows):
        s = svdvals(mat)
        assert np.count_nonzero(s > 1e-10) == r
        if r < 21:
            assert np.linalg.norm(mat[:, 9]-mat[:, 18]) < 1e-12
        out.append(dict(spacing=float(dt), condition=float(s[0]/s[r-1]),
                        logVolume=float(2*np.log10(s).sum()) if r == 21 else None,
                        singularValues=s.tolist()))
    return out


def metadata():
    local, ports = pieces()
    np.testing.assert_array_equal(F[:, 9]-F[:, 18], 4*chi)
    assert grade[9] == grade[18] == 3
    L, R = act((1, 0, 2, 3)), act((0, 1, 3, 2))
    I = np.eye(64, dtype=int)
    np.testing.assert_array_equal(L@chi, -chi)
    upper = [rank_exact(sum(act(p) for p in permutations(D))@F),
             rank_exact((I+L)@(I+R)@F), rank_exact((I+L)@F), 21]
    assert upper == [4, 14, 20, 21]
    # Distinct offsets in a four-unit ring. Each selected detector has an
    # odd symmetry fixing it and the launch cell.
    for j in range(4):
        for p in [(D+1) % 4, (2*j-D) % 4]:
            np.testing.assert_array_equal(act(p)@chi, -chi)
    rows = []
    for n, d, unit, rank in zip([1, 3, 3, 5],
                              [[0]*4, [0, 0, 1, -1], [0, 0, 1, -1], [1, 2, -2, -1]],
                              [0, 0, 1, 1], upper):
        k = build(local, ports, d, n)
        detectors = [unit] if unit == 0 else range(1, n)
        orders = []
        for u in detectors:
            for index in [128, 260]:
                a = lower(k, 264*u+index, 1009)
                b = lower(k, 264*u+index, 1013)
                assert len(a) == rank and a == b
                orders.append(a)
        sampled = history(k, np.array(d), n, unit, 128, rank)
        rows.append(dict(units=n, offsets=d, unit=unit, rank=rank, orders=orders, sampled=sampled))
    return dict(rows=rows, hiddenPair=[9, 18], minimumUnits=5)


if __name__ == '__main__':
    print(json.dumps(metadata(), indent=2, allow_nan=False))
