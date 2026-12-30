"""From the signed shell to a folded cube and the GFD loop signal.
Run python -B trigram_bridge.py [--csv signal.csv]. No network or fitting.
"""
import argparse
import csv
from itertools import combinations, product
import json
from math import comb, factorial, prod
from pathlib import Path
import subprocess
import numpy as np
import sympy as sp
from reference.gfd64.model import T, full, grid, index, chi, f, c, u

ROOT = Path(__file__).resolve().parent
I4 = np.eye(4, dtype=int)


def shell():
    """Build in word order from two trigrams, compare with all three atlases."""
    X = np.zeros((64, 4), dtype=int)
    expected = []
    with (ROOT / 'reference/gfd64/atlas.csv').open() as stream:
        atlas = {r['address']: r for r in csv.DictReader(stream)}
    assert len(atlas) == 64
    for a, b in product(range(8), repeat=2):
        bits = f'{a:03b}{b:03b}'
        word = tuple(2*int(bits[p])+int(bits[p+3]) for p in range(3))
        name = ''.join(map(str, word))
        i, j, k = word
        face = i ^ j ^ k
        assert face == 2*(a.bit_count() % 2) + b.bit_count() % 2
        tile = index[face, i, j]
        hits = sum(comb(r, s) % 2 for r in (a, 7-a) for s in (b, 7-b))
        assert hits == 4-len(set(word))
        powers = [sum(4 >> p for p, x in enumerate(word) if d == x) for d in range(4)]
        weight = factorial(7)//prod(factorial(e) for e in powers)
        assert (hits == 1) == (weight == 105)
        # Alternating sign, evaluated with integers.
        flag = word + (face,)
        sign = (-1)**sum(x > y for x, y in combinations(flag, 2)) if hits == 1 else 0
        r = atlas[name]
        assert bits == r['lower_bits']+r['upper_bits']
        assert weight == int(r['C']) and sign == int(r['chi']) == chi[tile]
        X[index[word], face] = sign
        expected.append(dict(bits=bits, word=name, tile=tile, hits=hits, weight=weight, sign=sign))
    js = "console.log(JSON.stringify(require('./circulation').pascal()))"
    assert json.loads(subprocess.check_output(['node', '-e', js], cwd=ROOT)) == expected
    assert np.array_equal(X.T @ X, 6*I4)
    print('PASS 64 paired addresses, reflected Yang Hui entries, atlas and JS. Six signs per face.')
    return X


def bridge(X):
    """Use integer multiples of normalized operators so all identities are exact."""
    H4 = np.column_stack([np.ones(4, dtype=int), T])
    W8 = np.kron(H4, np.kron(H4, H4))  # 8 times the unitary Walsh transform
    assert np.array_equal(W8 @ X, -4*X @ H4)
    assert np.array_equal(W8 @ X.sum(1), -16*X[:, 0])
    D = np.diag([1, -1, -1, -1])
    Y = X @ D
    A4 = np.ones((4, 4), dtype=int)-I4
    assert np.array_equal(4*Y+W8 @ Y, 4*Y @ A4)
    # Trigram pairs follow the even tetrahedron in the GFD sign frame.
    A = np.array([[(i ^ j).bit_count() == 1 for j in range(8)] for i in range(8)], int)
    Q = np.zeros((8, 4), int)
    for h, v in enumerate(T):
        i = int(((1-v)//2) @ [4, 2, 1])
        Q[[i, i ^ 7], h] = 1
    assert np.array_equal(Q.T @ Q, 2*I4) and np.array_equal(A @ Q, Q @ A4)
    assert [sum(1 for i in range(8) if i.bit_count() == j) for j in range(4)] == [1, 3, 3, 1]
    print('PASS Walsh on four signed faces = -H4/2. Gauged I+2 Walsh = folded Q3 adjacency.')
    H2 = (2*full()).astype(int)
    assert np.array_equal(H2, 2*full())
    def odd(p):
        return np.r_[p, -p, np.zeros(4, int)]
    V = np.column_stack([odd(((f == c) & ((f ^ u) == j)).astype(int)) for j in range(4)])
    assert np.array_equal(V.T @ V, 8*I4)
    assert np.array_equal(H2 @ odd(chi), 10*odd(chi))
    # Center first, then the three outer classes. The transverse block
    # differs from the cube even though the radial restriction matches.
    M = np.zeros((4, 4), int)
    M[0, :] = M[:, 0] = -1
    M[0, 0] = -2
    assert np.array_equal((H2-10*np.eye(132, dtype=int)) @ V, 2*V @ M)
    radial = np.column_stack([I4[:, 0], I4[:, 1:].sum(1)])
    assert np.array_equal(A4 @ radial, radial @ [[0, 3], [1, 2]])
    assert np.array_equal(M @ radial, radial @ [[-2, -3], [-1, 0]])
    contrast = I4[:, 1:3] - I4[:, 3:4]
    assert not np.any(M @ contrast) and np.array_equal(A4 @ contrast, -contrast)
    # Normalizing the columns, then exchanging center and outer sum
    # converts one radial matrix to the negative of the other.
    w, z = V[:, 1:].sum(1), V[:, 0]
    assert np.array_equal(H2 @ w, 10*w-6*z)
    assert np.array_equal(H2 @ z, -2*w+6*z)
    assert np.array_equal((H2-8*np.eye(132, dtype=int)) @ w, 2*(w-3*z))
    assert np.array_equal(W8 @ (2*X[:, 0]), -8*X.sum(1))
    print('PASS two radial modes intertwine after normalization and swap. Two transverse modes fail.')
    # A full folded-cube embedding would require three independent energy-6 modes.
    ker = sp.Matrix(H2-12*np.eye(132, dtype=int)).nullspace()
    assert len(ker) == 1
    assert sp.Matrix.hstack(ker[0], sp.Matrix(w-z)).rank() == 1
    print('PASS exact nullity(H-6I) = 1. At most two folded-cube modes fit at this shift.')
    # The oriented action on the base generates the actual signed columns.
    loop = np.array(json.loads(subprocess.check_output(
        ['node', '-e', "console.log(JSON.stringify([...require('./engine').loop]))"], cwd=ROOT)))
    word_tiles = [index[i ^ j ^ k, i, j] for i, j, k in grid]
    R = np.zeros((4, 132, 132), int)
    for t in range(4):
        start = loop ^ (21*t)
        end = np.roll(start, -1)
        R[t, start, end] = -H2[start, end]
        R[t, end, start] = H2[start, end]
    assert np.array_equal((R @ w)[:, word_tiles].T, -4*X)
    assert not np.any(R @ z)
    # 6 times the map Phi in word order. Phi(w)=2X_0, Phi(z)=-2/3 sum_{f>0}X_f.
    Phi12 = -(6*R[0]+R[1:].sum(0) @ (H2-10*np.eye(132, dtype=int)))[word_tiles]
    assert not np.any(Phi12 % 2)
    Phi6 = Phi12//2
    U = np.column_stack([w, z])
    assert np.array_equal(Phi6 @ U, np.column_stack([12*X[:, 0], -4*X[:, 1:].sum(1)]))
    assert np.array_equal((Phi6 @ U).T @ (Phi6 @ U), 36*U.T @ U)
    assert np.array_equal(2*Phi6 @ ((H2-8*np.eye(132, dtype=int)) @ U), -W8 @ (Phi6 @ U))
    print('PASS loop reconstruction of the signed isometry and reflection on W,Z.')
    return A, Q, w, z, odd(chi)


DRIVER = """
const {Engine}=require('./engine')
const {project}=require('./memory')
const {times,g,states}=JSON.parse(require('fs').readFileSync(0,'utf8'))
const result=states.map(state=>{
  const e=new Engine({mode:'fine',count:1,g,omega:0})
  e.x.set(state); e.y.fill(0)
  e.reference=e.measure()
  return times.map(t=>{
    if(t>0) e.step(t-e.time)
    const p=project(e)
    return {x:[...e.x],y:[...e.y],p:[...p.x,...p.y],
            j:Array.from({length:8},(_,l)=>e.ring(0,l>>2,l&3))}
  })
})
console.log(JSON.stringify(result))
"""


def engine(A, Q, w, z, s, stream):
    times = np.linspace(0, 2*np.pi, 257)
    # Independent 8-vertex propagation, with each choice of marked pair.
    eig, U = np.linalg.eigh(A)
    walk = np.exp(-1j*np.outer(times, eig)) @ ((U.T @ Q)**2 / 2)
    np.testing.assert_allclose(walk, (np.cos(times)**3+1j*np.sin(times)**3)[:, None]*np.ones((1, 4)),
                               atol=2e-14, rtol=0)
    def launch(x):
        return [(x/np.sqrt(2)+a*s/np.sqrt(96)).tolist() for a in (1, -1)]

    def data(pair, key):
        return np.array([[v[key] for v in trial] for trial in pair])

    states = launch(w/np.sqrt(24))
    for g in [0, 1]:
        payload = json.dumps(dict(times=times.tolist(), g=g, states=states))
        pair = json.loads(subprocess.check_output(['node', '-e', DRIVER], cwd=ROOT, input=payload.encode()))
        power = data(pair, 'x')**2 + data(pair, 'y')**2
        parent = data(pair, 'p')
        loops = data(pair, 'j')
        delta = loops[0]-loops[1]
        pred = (np.exp(-1j*g*times/(np.sqrt(96)-1))*walk[:, 0]).imag/np.sqrt(2)
        errors = [abs(delta-pred[:, None]).max(), abs(loops[0]+loops[1]).max(),
                  abs(power[0]-power[1]).max(), abs(parent[0]-parent[1]).max()]
        assert max(errors) < 1e-10, errors
        if g == 0:
            assert abs(delta[64, 0]-1/np.sqrt(2)) < 1e-12
        print(f'PASS g={g}, 257 times × 8 loops. Max errors (signal, sum, powers, parent):',
              *map('{:.3g}'.format, errors))
        if stream:
            for t, p, row in zip(times, pred, delta):
                stream.writerow([g, t, p, *row])

    # Recover both real coordinates from two current observations.
    for alpha, beta in [(0, 1), (3/5, -4/5), (-12/13, 5/13)]:
        states = launch(alpha*w/np.sqrt(24)+beta*z/np.sqrt(8))
        payload = json.dumps(dict(times=[np.pi/4, np.pi/2], g=0, states=states))
        pair = json.loads(subprocess.check_output(['node', '-e', DRIVER], cwd=ROOT, input=payload.encode()))
        plus, minus = data(pair, 'j')
        early, late = plus-minus
        recovered = np.sqrt(2)*late
        assert abs(recovered-alpha).max() < 1e-12
        assert abs((recovered-4*early)/np.sqrt(3)-beta).max() < 1e-12
    print('PASS two-time inversion on three preparations, eight loops each.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--csv', type=Path)
    output = parser.parse_args().csv
    args = bridge(shell())
    if output:
        with output.open('w', newline='') as handle:
            writer = csv.writer(handle)
            writer.writerow(['g', 'time', 'predicted_delta', *[a+str(f) for a in 'AB' for f in range(4)]])
            engine(*args, writer)
    else:
        engine(*args, None)
