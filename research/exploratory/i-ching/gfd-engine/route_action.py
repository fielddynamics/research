"""Six I Ching paths. Exact local moments and independent engine return check."""
from itertools import permutations
from fractions import Fraction
from pathlib import Path
import json
import subprocess

import numpy as np
from reference.gfd64.model import index, chi, contacts, act, T, full


def address(x, y):
    i, j, k = [2*((x >> d) & 1)+((y >> d) & 1) for d in (2, 1, 0)]
    return index[i ^ j ^ k, i, j]


def routes():
    for a, b, _ in permutations((1, 2, 4)):
        path = (a, b, a+b, 7-a)
        yield ''.join(map(str, path)), np.array([address(i, j) for i, j in zip(path, path[1:])])


def check():
    h = (2*full()).astype(int)
    assert np.array_equal(h, 2*full())
    unit = np.eye(len(h), dtype=int)
    paths = dict(routes())
    assert len(np.unique(np.concatenate(list(paths.values())))) == 18
    scores = {}
    for name, ids in paths.items():
        assert abs(sum(chi[ids])) == 3
        assert np.isin(contacts, ids).sum(axis=1).max() == 1
        x = unit[:, np.r_[ids, ids+64]]
        assert np.array_equal(x.T @ h @ x, 2*np.eye(6))
        assert np.array_equal((h @ x).T @ (h @ x), 72*np.eye(6))

        # An orthogonal relabelling takes the unordered triple to the first.
        for p in permutations(range(4)):
            s = act(p).astype(int)
            if set(s[:, ids].argmax(axis=0)) == set(paths['1236']):
                break
        else:
            raise AssertionError('No permutation')
        cp = {tuple(sorted(i)) for i in contacts}
        assert {tuple(sorted(i)) for i in s.argmax(axis=0)[contacts]} == cp
        u = unit.copy()
        u[:64, :64] = u[64:128, 64:128] = s
        u[129:, 129:] = T[list(p)].T @ T // 4
        assert np.array_equal(u.T @ u, unit) and np.array_equal(h @ u, u @ h)

        w = x @ np.kron(np.eye(2, dtype=int), [[4], [2], [1]])
        y = h @ w
        z = h @ y
        m, rem = np.divmod(z.T @ z - 8*y.T @ z, 16)
        assert not rem.any() and m[0, 0] == m[1, 1] and m[0, 1] == m[1, 0]
        scores[name] = tuple(map(int, m[0]))
    assert scores == {'1236': (15522, 172), '1456': (15378, 460), '2135': (15522, 188),
                      '2465': (15378, 428), '4153': (15426, 380), '4263': (15426, 332)}
    print('Route scores:', scores)
    boundaries = [-1, 0, Fraction(1, 2), Fraction(3, 5), 1]
    winners = ['1236', '2135', '4153', '1456']
    for l, r, target in zip(boundaries, boundaries[1:], winners):
        for t in (l, r):
            values = {k: a+b*t for k, (a, b) in scores.items()}
            assert values[target] == max(values.values())
    assert len(set(scores.values())) == 6
    assert all(b > 0 for a, b in scores.values())
    best = sorted((a+b, name) for name, (a, b) in scores.items())
    assert best[-1] == (15838, '1456') and best[-2][0] == 15806

    script = """
    const {Engine}=require('./engine')
    const paths=JSON.parse(require('fs').readFileSync(0,'utf8'))
    const rows=[]
    for(const x of [-1,.25,.55,1]){
      const e=new Engine()
      const a=Math.sqrt((1+Math.sqrt(1-x*x))/2),b=x/(2*a)
      rows.push(paths.map(ids=>{
        e.x.fill(0);e.y.fill(0);e.time=0
        ids.forEach((i,k)=>{
          const w=(4>>k)/Math.sqrt(21)
          e.x[i]=a*w;e.x[i+64]=b*w
        })
        const s=e.x.slice()
        const dot=y=>s.reduce((t,v,i)=>t+v*y[i],0)
        e.step(.01)
        return dot(e.x)**2+dot(e.y)**2
      }))
    }
    console.log(JSON.stringify(rows))
    """
    results = json.loads(subprocess.check_output(['node', '-e', script],
                         input=json.dumps([v.tolist() for v in paths.values()]), text=True,
                         cwd=Path(__file__).resolve().parent))
    actual = [list(paths)[np.argmax(row)] for row in results]
    assert actual == winners
    print('Engine at t=.01, x in [-1, .25, .55, 1]:', actual)


if __name__ == '__main__':
    check()
