"""Shared test fixtures only; no production engine or new physical assumptions.
Native Stage IX construction transcribed from research/distributed-vortex-recruitment/
research/gfd-causal-workload-research/native_cell.py (main tree read 2026-11-28).
"""
from itertools import combinations
import numpy as np
import pytest


@pytest.fixture(scope='session')

def native():
    """Reconstruct the pinned Stage IX native cell and validate fixture integrity.

    Returns (H, O, A, S, F, C, base, W); coordinate and port order match the source.
    All numbers are dimensionless model quantities.
    """
    A = np.array([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)])
    S = np.vstack((A, -A))
    tiles = [('O', frozenset([(0, 0, 0)]))]
    for tag, T in [('A', A), ('B', -A)]:
        for f in combinations(range(4), 3):
            tri = T[list(f)]
            mid = lambda a, b: tuple((a + b) // 2)
            tiles.append(('C' + tag, frozenset((mid(tri[i], tri[j]) for i, j in combinations(range(3), 2)))))
            for i in range(3):
                tiles.append(('E' + tag, frozenset([tuple(tri[i])] + [mid(tri[i], tri[j]) for j in range(3) if j != i])))
    pos = np.array([np.mean(list(v), axis=0) for _, v in tiles])
    O = [0, 33, 34, 35]
    outer = [i for i, (k, _) in enumerate(tiles) if k[0] == 'E']
    inner = [i for i, (k, _) in enumerate(tiles) if k[0] == 'C']
    edges = [(i, j) for i, j in combinations(range(1, 33), 2) if len(tiles[i][1] & tiles[j][1]) == 2]
    base = []
    idx = {}
    for f, s in enumerate(S):
        ids = [i for i in outer if tuple(s) in tiles[i][1]]
        base.append(next((i for i in inner if np.allclose(pos[i], s / 3))))
        for i in ids:
            t = next((g for g in range(4 * (f // 4), 4 * (f // 4) + 4) if g != f and tuple((s + S[g]) // 2) not in tiles[i][1]))
            idx[f, t] = i
    H = np.zeros((36, 36), int)
    for i, j in edges:
        H[i, j] = H[j, i] = -1
    T = np.column_stack([np.ones(8, dtype=int), S])
    H[np.ix_(base, O)] = -T
    H[np.ix_(O, base)] = -T.T
    F = [np.eye(36, dtype=int)[:, [idx[i, j] for j in range(4 * (i // 4), 4 * (i // 4) + 4) if j != i] + [base[i]]] for i in range(8)]
    w = np.array([1, 1, 1, 6])
    C = np.array([f @ w for f in F])
    W = np.array([[0, 2, 2, 1], [2, 0, 2, 1], [2, 2, 0, 1], [1, 1, 1, 6]]) / 9
    assert H.shape == (36, 36) and np.array_equal(H, H.T)
    assert np.count_nonzero(np.triu(H, 1)) == 128
    assert len(F) == 8 and len(set(base)) == 8
    for port in F:
        np.testing.assert_array_equal(port.T @ port, np.eye(4))
    assert np.linalg.matrix_rank(W) == 4
    return (H, O, A, S, F, C, base, W)
