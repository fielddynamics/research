"""Exact finite Hamiltonian and the four-layer gain read."""
import csv
from itertools import combinations, product
import json
from math import prod
from pathlib import Path
import sympy as sp

HERE = Path(__file__).resolve().parent
SIGNS = list(product((-1, 1), repeat=3))
S = sp.Matrix(SIGNS)
p = sp.Matrix(list(map(prod, SIGNS)))
T = sp.ones(8, 1).row_join(S)
h = sp.Matrix([1 if sum(s) > 0 else -1 for s in SIGNS])


def build():
    # The first 8 sites are the central triangles indexed by their own normals.
    # The next 24 are lateral triangles, followed by the four Origin coordinates.
    centers, outside = {}, []
    for parity in [-1, 1]:
        for face in combinations([s for s in SIGNS if prod(s)==parity], 3):
            edges = {frozenset([a,b]):tuple((x+y)//2 for x,y in zip(a,b))
                     for a,b in combinations(face,2)}
            normal = tuple(map(sum,zip(*face)))
            centers[normal] = set(edges.values())
            for a in face:
                outside.append({a} | {v for k,v in edges.items() if a in k})
    tiles = [centers[s] for s in SIGNS] + outside
    H = sp.zeros(36)
    for i,j in combinations(range(32),2):
        if len(tiles[i] & tiles[j]) == 2:
            H[i,j] = H[j,i] = -1
    H[:8,32:] = -T
    H[32:,:8] = -T.T
    assert H == H.T and len(H.todok())==256
    return H


def verify():
    H = build()
    E = sp.eye(36)[:,:8]
    P = E*p
    assert T.T*T == 8*sp.eye(4)
    assert H*P == 3*P and T.T*p == sp.zeros(4,1)
    assert 2*h == S*sp.ones(3,1)-p
    assert (h.dot(p)) == -4
    # Core response to origin inputs. One power reaches all 4 bright characters.
    O = sp.eye(36)[:,32:]
    assert E.T*H*O == -T and (E.T*H*O).rank() == 4
    assert (h-T*T.T*h/8).dot(h-T*T.T*h/8) == 2
    # Reachable core vectors and their intensities have zero parity.
    R = O
    while True:
        Q = sp.Matrix.hstack(R,H*R)
        _,independent = Q.rref()
        if len(independent)==R.cols:
            break
        R = Q[:,list(independent)]
    core = E.T*R
    assert core.rank()==4 and T*T.T*core==8*core
    assert core.T*sp.diag(*p)*core==sp.zeros(R.cols)
    # Alternative coherent source on the four parity-positive core triangles.
    # It breaks the Origin-only restriction. Test all four layer means.
    A = E*sp.diag(*[int(v==1) for v in p])
    assert P.T*A*sp.ones(8,1)==sp.Matrix([[4]])
    mixed = E.T*sp.Matrix.hstack(H*O,A)
    assert mixed.rank()==8
    assert mixed.row_join(h).rank()==8
    x = sp.Symbol('x')
    # Exact Krylov identity and moments prove the quoted polar resolvent.
    den = x**4 + 2*x**3 - 19*x**2 - 4*x + 32
    num = x*(x**2+x-4)
    K = [E*S]
    for _ in range(4):
        K.append(H*K[-1])
    assert K[4]+2*K[3]-19*K[2]-4*K[1]+32*K[0] == sp.zeros(36,3)
    for j in range(3):
        moments = [K[0][:,j].dot(v[:,j])/8 for v in K[:4]]
        assert sp.div(sp.expand(den*sum(v*x**(3-i) for i,v in enumerate(moments))),x**4)[0]==sp.expand(num)
    # Exact zero cross channel and pure polar reading for arbitrary layer values.
    g = sp.symbols('g1:5')
    F = sp.Matrix([g[s.count(1)] for s in SIGNS])
    a,b,c,d = g
    J = (c+d-a-b)/2
    assert S.T*F == 2*J*sp.ones(3,1)
    assert sp.expand(p.dot(F)-2*((b-a)+(d-c)-J))==0
    assert (H*E*F)[33:,:] == -2*J*sp.ones(3,1)
    u,v = b-a,d-c
    assert sp.expand(4*(u**2+v**2)/2-(u+v)**2-(u-v)**2)==0
    return dict(reachable_dimension=R.cols,shape_ceiling='4/5',links=len(H.todok())//2,polar_fraction='3/4',parity_fraction='1/4',
                polar_resolvent=str(num/den),parity_resolvent='1/(x - 3)',
                step_resolvent=str(sp.factor((3*num/den+1/(x-3))/4)),
                zero_frequency_step=str((3*num/den+1/(x-3)).subs(x,0)/4))


def read_data():
    with (HERE.parent/'test-34-four-gains/gains.csv').open() as f:
        rows = list(csv.DictReader(f))
    out = []
    for r in rows:
        g = [float(r['g'+str(i)]) for i in range(1,5)]
        F = [g[s.count(1)] for s in SIGNS]
        b = [sum(f*s[i] for f,s in zip(F,SIGNS))/8 for i in range(3)]
        d = sum(f*prod(s) for f,s in zip(F,SIGNS))/8
        assert all(abs(4*v-float(r['jump']))<1e-8 for v in b)
        assert abs(4*(b[0]+d)-float(r['left'])-float(r['right']))<1e-8
        out.append(dict(end=r['end'],mid=r['mid'],polar_MeV=round(b[0],10),
                        parity_MeV=round(d,10),parity_plus_polar_MeV=round(d+b[0],10)))
    with (HERE/'reads.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(out[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(out)
    return len(out)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run without -O to verify identities.')
    report = verify()
    report['sequences'] = read_data()
    (HERE/'results.json').write_text(json.dumps(report,indent=2)+'\n')
    print(report)
