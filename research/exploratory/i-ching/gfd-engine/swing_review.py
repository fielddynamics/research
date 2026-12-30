"""Audit the periodic chamber read and test temporal sampling. See SWING_REVIEW.md."""
from itertools import combinations, combinations_with_replacement
from math import comb

import numpy as np
import sympy as sp

from memory_audit import js
from ranks import integer_matrix


def pair_poly(f, g):
    """Newton sums of every cross pair or distinct unordered internal pair."""
    m, n = f.degree(), g.degree()
    deg = m*n if f != g else m*(m-1)//2

    def moments(poly):
        d = poly.degree()
        a = list(map(int, poly.all_coeffs()))
        assert a[0] == 1
        s = [d]
        for i in range(1, deg+1):
            t = i*a[i] if i <= d else 0
            s.append(-t-sum(a[k]*s[i-k] for k in range(1, min(i-1, d)+1)))
        return s
    u, v = moments(f), moments(g)
    w, coeff = [deg], [1]
    for i in range(1, deg+1):
        t = sum(comb(i, k)*u[k]*v[i-k] for k in range(i+1))
        if f == g:
            t, rem = divmod(t-(1 << i)*u[i], 2)
            assert not rem
        w.append(t)
        q, rem = divmod(-sum(coeff[k]*w[i-k] for k in range(i)), i)
        assert not rem
        coeff.append(q)
    return sp.Poly.from_list(coeff, f.gen, domain='ZZ')


def certificate():
    matrix = np.array(js("""
      const e=new (require('./engine').Engine)({seed:'origin'})
      console.log(JSON.stringify(Array.from({length:132},(_,i)=>
        Array.from({length:132},(_,j)=>e.weight(i,j)))))
    """))
    h = (matrix*2).astype(np.int64)
    assert np.array_equal(h, matrix*2) and np.array_equal(h, h.T)
    p = sp.Poly.from_list(integer_matrix(h).charpoly(), sp.Symbol('x'))
    factors = p.factor_list()[1]
    polys = [f for f, _ in factors if f.degree() > 1]
    assert sorted(f.degree() for f in polys) == [3,3,5,5,6,6,9,11]
    degrees = []
    for f, g in combinations_with_replacement(polys, 2):
        q = pair_poly(f, g)
        assert q.is_irreducible
        degrees.append(q.degree())
    print('Irreducible pair sums, degrees', degrees)
    eig = {-int(f.nth(0))//2: d for f, d in factors if f.degree() == 1}
    assert eig == {1:1, 2:6, 5:6, 6:1}
    A = sp.Matrix(h.tolist())
    blocks = {}
    for k, dim in eig.items():
        blocks[k] = sp.Matrix.hstack(*(A-2*k*sp.eye(132)).nullspace())
        assert blocks[k].shape == (132, dim)
    for i, j in combinations(sorted(blocks), 2):
        assert (blocks[i][:64,:].T * blocks[j][:64,:]).rank() == int((i,j) == (1,5))
    cols = {k: np.array(b[:,0], float).ravel() for k, b in blocks.items()}
    cols[5] = cols[1].copy()
    cols[5][64:] *= -1
    for k, z in cols.items():
        z /= np.linalg.norm(z)
        assert np.linalg.norm(matrix @ z - k*z) < 1e-12
    return cols


def samples(cols):
    # T of the 1,5 pair from current reversals. T of the 4-mode state is 4T.
    cases = [([1,5],1), ([1,2],4), ([1,2,5,6],4), ([1,5],3)]
    seeds = [(np.mean([cols[k] for k in keys],axis=0)*np.sqrt(len(keys))).tolist()
             for keys,_ in cases]
    import json
    data = js("""
      const {Engine}=require('./engine'),T=require('./action').trip().end
      const data=SEEDS.map((seed,j)=>{
        const e=new Engine({seed:'origin'})
        e.x.set(seed)
        e.step(.037)
        const k=MULTIPLIERS[j]
        return Array.from({length:48},()=>{
          const z=[Array.from(e.x),Array.from(e.y)]
          e.step(k*T/48)
          return z
        })
      })
      console.log(JSON.stringify(data))
    """.replace('SEEDS', json.dumps(seeds)).replace(
          'MULTIPLIERS', json.dumps([n for _,n in cases])))
    def read(z):
        a = (abs(z[:,:64])**2).sum(axis=1)
        gram = z @ z.conj().T
        return np.array([8*np.var(a), 1-np.mean(abs(gram)**2)])
    expected = [([1,.5],[1,.5]), ([0,.5],[0,.5]), ([.25,.75],[.25,.625]),
                ([1,.5],[0,0])]
    for case, raw, ref in zip(cases, data, expected):
        x, y = np.array(raw).transpose(1,0,2)
        z = x+1j*y
        obs = np.array([read(z), read(z[::16])])
        print(case, '48 and 3 samples [8 Var(a), density variance]', obs.round(9).tolist())
        assert np.max(abs(obs-ref)) < 1e-10


if __name__ == '__main__':
    samples(certificate())
