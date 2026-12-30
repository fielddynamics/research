"""Check the return symmetry and directional current in the isolated linear cell."""
from itertools import combinations, permutations, product
import json
from pathlib import Path
import subprocess
import numpy as np
from reference.gfd64.model import grid, index, chi, full, f
from folded import G
from ranks import LOOP
from memory_audit import E

A = (2 * full()).astype(int)
assert np.array_equal(A, 2 * full()) and np.array_equal(A, A.T)
P = (2 * E.T).astype(int)
assert np.array_equal(P, 2 * E.T)


def address(a, b, order=(2, 1, 0)):
    i, j, k = [2*((a >> d) & 1) + ((b >> d) & 1) for d in order]
    return index[i ^ j ^ k, i, j]


def audit_lines():
    axes = np.zeros((8, 3), int)
    axes[[4, 2, 1]] = np.eye(3, dtype=int)
    axes[[3, 5, 6]] = np.eye(3, dtype=int)
    time_records = 0
    for a, b in product(range(8), repeat=2):
        t = address(a, b)
        assert chi[t] == -np.cross(axes[a], axes[b]).sum()
        if not chi[t] or f[t]:
            continue
        time_records += 1
        x, y = a, b
        for step, lower in enumerate((True, False)*6, start=1):
            flips = [(x ^ d, y) if lower else (x, y ^ d) for d in (1, 2, 4)]
            [(x, y)] = [pair for pair in flips if chi[address(*pair)]]
            assert (f[address(x, y)] == 0) == (step % 4 == 0)
            if step % 4 == 0:
                assert (x, y) == (b, a ^ b)
                a, b = x, y
        assert address(x, y) == t
    assert time_records == 6
    r = (0, 3, 1, 2)
    perm = np.array([index[r[h], r[i], r[j]] for h, i, j in grid])
    order = np.r_[perm, 64 + perm, 128 + np.array(r)]
    assert np.array_equal(A[np.ix_(order, order)], A)
    paths = []
    for path in combinations(range(1, 7), 4):
        if sum(x.bit_count() % 2 for x in path) != 2:
            continue
        signs = [chi[address(i,j)] for i,j in zip(path, path[1:])]
        if signs[0] and len(set(signs)) == 1:
            paths.append(path)
    assert paths == [(1, 2, 3, 6), (1, 4, 5, 6)]


def loop_matrix(side, face):
    i = 64*side + (LOOP ^ (21*face))
    j = np.roll(i, -1)
    R = np.zeros_like(A)
    R[i, j] = -A[i, j]
    return R - R.T


def check():
    audit_lines()
    launches, expected = [], []
    for order in permutations((2, 1, 0)):
        sign = (-1)**sum(i < j for i, j in combinations(order, 2))
        ids = [address(i, j, order) for i, j in [(1, 4), (4, 5), (5, 6)]]
        if order == (1, 2, 0):
            assert ids == [address(i, j) for i, j in [(1, 2), (2, 3), (3, 6)]]
        for relative in (1, -1):
            X = np.zeros((132, 3), int)
            X[ids] = np.eye(3, dtype=int)
            X[64+np.array(ids)] = relative*X[ids]
            for side, face in product(range(2), range(4)):
                R = loop_matrix(side, face)
                M = -X.T @ R @ A @ X
                assert np.array_equal(M+M.T, sign*24*np.diag([face==3,face==2,face==0]))
                N = G.T @ R @ A @ G
                assert not np.any(N + N.T)
            for w in ([4, 2, 1], [1, 1, 1]):
                z = X @ w
                norm = z @ z
                a, b, c = w
                slopes = sign*6*np.array([c*c, 0, b*b, a*a])/norm
                parent2 = ((P@A@z)@(P@A@z) - (P@z)@(P@A@A@z))/16
                assert (P@z)@(P@z) == norm
                if relative == 1 and order in [(2, 1, 0), (1, 2, 0)]:
                    if a == 4:
                        assert parent2 == (38 if sign == 1 else 32)
                        assert [z@np.linalg.matrix_power(A,k)@z/2**k for k in (1,2,3)] == [
                            42, 756, -436 if sign == 1 else -484]
                    else:
                        assert parent2 == 7
                launches.append((z/np.sqrt(norm)).tolist())
                expected.append([parent2/norm, *slopes, *slopes])
    driver = """
    const {Engine}=require('./engine'), {project,norm}=require('./memory');
    const states=JSON.parse(require('fs').readFileSync(0,'utf8'));
    const h=1e-4;
    console.log(JSON.stringify(states.map(state=>{
        const e=new Engine(); e.x.set(state); e.y.fill(0); e.reference=e.measure();
        e.step(h);
        return [(norm(project(e))-.25)/(h*h),
          ...Array.from({length:8},(_,i)=>e.ring(0,i>>2,i&3)/h)];
    })));
    """
    actual = json.loads(subprocess.check_output(
        ['node', '-e', driver], input=json.dumps(launches).encode(),
        cwd=Path(__file__).resolve().parent))
    np.testing.assert_allclose(actual, expected, atol=5e-6, rtol=0)
    print('Verified 6 TIME returns, 2 balanced paths and', len(actual), 'engine launches.')


if __name__ == '__main__':
    check()
