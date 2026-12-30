"""Exact single-cell contact frame and projected current checks. See CONTACT_FRAME.md."""
import csv
from itertools import permutations
import json
from pathlib import Path
import subprocess

import numpy as np
from scipy.sparse import csr_matrix
from reference.gfd64.model import T, chi, full, index, parity, tiles

ROOT = Path(__file__).resolve().parent
FLAGS = tuple(permutations(range(4)))
I3 = np.eye(3, dtype=int)
I = np.eye(132, dtype=int)


def native():
    js = """
    const {Engine,loop}=require('./engine')
    const e=new Engine({mode:'fine',count:1,g:0,omega:0})
    const {v,j,ptr}=e.H
    console.log(JSON.stringify([[...v],[...j],[...ptr],loop]))
    """
    a, j, p, loop = json.loads(subprocess.check_output(['node', '-e', js], cwd=ROOT))
    h2 = (2*full()).astype(int)
    np.testing.assert_array_equal(csr_matrix((a, j, p), shape=h2.shape).toarray(), h2/2)
    return h2, np.array(loop)


def records(h2):
    with (ROOT/'reference/gfd64/atlas.csv').open() as f:
        atlas = {row['address']: row for row in csv.DictReader(f)}
    assert len(atlas) == 64
    edges = {}
    frames = {}
    for i, j, k, f in FLAGS:
        lateral, partner, base = index[f, i, j], index[k, i, j], index[f, f, k]
        sign = parity((i, j, k, f))
        row = atlas[f'{i}{j}{k}']
        assert int(row['chi']) == chi[lateral] == sign == -chi[partner]
        assert int(row['omitted_face']) == f and int(row['C']) == 105
        pos8 = np.array([int(row['8'+axis]) for axis in 'xyz'])
        assert np.array_equal(pos8+T[f], 3*T[i]+T[j])

        # Mesh vertex coordinates are stored in units of 1/4.
        m = 2*(T[i]+T[j])
        x = 3*T[i]+T[j]
        y, z = T[i]-T[f], T[i]-T[k]
        assert np.array_equal(x, y+z) and x@x == 24
        assert set(tiles[lateral]) == {tuple(m), tuple(x), tuple(y)}
        assert set(tiles[partner]) == {tuple(m), tuple(x), tuple(z)}
        assert set(tiles[lateral]) & set(tiles[base]) == {tuple(m), tuple(y)}
        assert h2[lateral, base] == -4
        assert (m-y)@(m-y) == (m-z)@(m-z) == (y-z)@(y-z) == 8
        assert T[j]@y == T[j]@z == 0
        assert np.array_equal(y-2*z, 3*T[k]+T[j])
        frames[i, j, k, f] = np.column_stack([y, z])
        edges[f, base, lateral] = sign
    assert len(edges) == 24
    print('PASS 24 flags, atlas, triangle vertices, shared edges and endpoint sums')
    return frames, edges


def current(h2, loop, edges):
    def opposite(profile):
        a = np.array([profile(f, c, u) for f, c, u in index], dtype=int)
        return np.r_[a, -a, np.zeros(4, int)]

    w = opposite(lambda f, c, u: f == c and u != f)
    d = opposite(lambda f, c, u: f == c == u)
    b, c = w-d, w+3*d
    s = np.r_[chi, -chi, np.zeros(4, int)]
    basis = np.column_stack([b, c, s])
    assert np.array_equal(basis.T@basis, np.diag([32, 96, 48]))
    assert np.array_equal(h2@basis, basis*np.array([12, 4, 10]))
    # Columns represent 2√48 times the Riesz vector L and its image KL.
    pair = np.column_stack([2*w, w-3*d])
    assert np.array_equal((h2-8*I)@pair, 4*pair[:, ::-1])
    assert np.array_equal(pair[:, 0]+pair[:, 1], 3*b)
    assert np.array_equal(pair[:, 0]-pair[:, 1], c)
    for side in range(2):
        seen = {}
        for face in range(4):
            offset = 64*side
            ii = offset+(loop ^ (21*face))
            jj = np.roll(ii, -1)
            r = np.zeros_like(h2)
            r[ii, jj] = -h2[ii, jj]
            r -= r.T.copy()
            assert b@r@s == c@r@s == 24
            # Equality of linear functionals on span{b,c}, after clearing √48.
            assert np.array_equal(basis[:, :2].T@(r@s), basis[:, :2].T@w)
            for i, j in zip(ii, jj):
                if w[i]*s[j] or w[j]*s[i]:
                    a, z = (i, j) if w[i] else (j, i)
                    seen[face, a-offset, z-offset] = 1 if i == a else -1
                    assert w[a]*r[a, z]*s[z] == 4
        assert seen == edges
    print('PASS all eight loops, six equal contributions each, eigenvalues and reflection')
    return pair


def geometry(frames, pair):
    for (i, j, k, f), y in frames.items():
        assert np.array_equal(pair.T@pair, 12*y.T@y)
        assert np.array_equal(frames[i, j, f, k], y[:, ::-1])
        # Integer tip actions verify covariance including improper symmetries.
        for g in FLAGS:
            action4 = T[list(g)].T@T
            assert np.array_equal(action4@y, 4*frames[g[i], g[j], g[k], g[f]])
    a = np.stack([y for flag, y in frames.items() if parity(flag) == 1])
    assert a.shape == (12, 3, 2)
    y, z = a[:, :, 0], a[:, :, 1]  # 4Y_f, 4Y_k
    p, d = y+z, y-z                # 8P, 8D
    assert np.array_equal(y.T@y, 32*I3) and np.array_equal(z.T@z, 32*I3)
    assert np.array_equal(y.T@z, 16*I3)
    assert np.array_equal(p.T@p, 96*I3) and np.array_equal(d.T@d, 32*I3)
    assert not (p.T@d).any()
    for (i, j, k, f), frame in frames.items():
        p8, d8 = frame.sum(axis=1), frame[:, 0]-frame[:, 1]
        # J Jᵀ is the orthogonal projector onto v_j^⊥, multiplied here by 24.
        assert np.array_equal(np.outer(p8, p8)+3*np.outer(d8, d8),
                              24*I3-8*np.outer(T[j], T[j]))
    print('PASS 24 Gram matches, 576 permutation tests, 12-contact tight frames')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable Python assertions for this certificate')
    h2, loop = native()
    frames, edges = records(h2)
    geometry(frames, current(h2, loop, edges))
