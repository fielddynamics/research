"""Exact vertex and increment response, plus an order control using engine digits."""
from itertools import combinations, product
import json
from pathlib import Path
import subprocess
import sympy as sp
from reference.gfd64.model import parity, chi

V=range(8)
def word(a,b):
    return tuple(2*(a>>i&1)+(b>>i&1) for i in (2,1,0))

def signed(a,b):
    i,j,k=word(a,b)
    f=i^j^k
    value=parity((i,j,k,f))
    assert value==chi[16*f+4*i+j]
    return value

def plus(a,d):
    return (a+d)%8

def xor(a,d):
    return a^d

def table(rule):
    return sp.Matrix([[signed(a,rule(a,d)) for d in V] for a in V])

def admissible(a,b):
    i,j,k=word(a,b)
    return i!=j!=k

def check():
    X=sp.Matrix([[signed(a,b) for b in V] for a in V])
    D=sp.Matrix([[(b-a)%8 for b in V] for a in V])
    H=sp.Matrix([[(-1)**(a&b).bit_count() for b in V] for a in V])
    W=H*X*H
    assert W[3,5]==W[5,6]==W[6,3]==-16 and W.T==-W
    assert W.norm()**2==6*16**2
    assert len((H*D*H).todok())==16 and not W.multiply_elementwise(H*D*H).todok()
    print('PASS six signed Walsh coefficients and 16 disjoint modular decoder coefficients')
    b=sp.Matrix([0,4,0,0,-2,-1,-1,0])
    for rule in (plus,xor):
        C=table(rule)
        counts=[C[:,d].norm()**2 for d in V]
        valid=[sum(admissible(a,rule(a,d)) for a in V) for d in V]
        print(rule.__name__, 'admissible',valid,'signed',counts)
        assert sum(valid)==36 and sum(counts)==24 and sp.ones(1,8)*C==sp.zeros(1,8)
        for a,d in product(V,repeat=2):
            y=rule(a,d)
            assert rule(7-y,d)==7-a if rule==plus else rule(y,d)==a
            assert C[a,d]==-C[7-y if rule==plus else y,d]
        # Exact independent labels per vertex, then promise signed arrivals only.
        rows={tuple(C[i,:]) for i in V}
        same={pair for pair in combinations(range(1,7),2)
              if all(C[pair[0],d]*C[pair[1],d]>=0 for d in V)}
        if rule==plus:
            assert counts==[0,4,4,2,4,2,4,4]
            assert len(rows)==7 and same=={(1,6)}
            assert C[1:6,1:6].det()==4
            row=sp.Matrix([[1,2,1,0,-1,0]])
            assert row*C[1:7,:]==sp.Matrix([[0,4,0,0,0,0,0,-4]])
            assert (row*b[1:7,:])[0]==5
            print('signed minor',C[1:6,1:6].det())
            K=sp.Matrix([[int(i==0),int(i in (2,4,6)),i%2] for i in V])
            assert K.rank()==3 and C*K==sp.zeros(8,3)
            g=sp.Matrix([0,11,0,0,5,9,6,6])
            assert C*g==4*b and C.rank()==5
            assert all(min(g[i] for i in V if K[i,j])==0 for j in range(3))
            assert all(len({g[i] for i in V if K[i,j]})==sum(K[:,j]) for j in range(3))
        else:
            assert counts==[0,4,4,4,4,4,4,0]
            assert len(rows)==4 and same=={(1,6),(2,5),(3,4)}
            assert C.rank()==2 and C.row_join(b).rank()==3
        # Mealy equivalence, checking all digit strings of length two.
        histories={tuple((C[a,d],C[rule(a,d),j]) for d,j in product(V,repeat=2)) for a in V}
        assert len(histories)==(8 if rule==plus else 4)
        print('PASS',rule.__name__,'rank',C.rank(),'one-step labels',len(rows),'stream states',len(histories))

def schedules():
    code="console.log(JSON.stringify(require('./core_clock').walk().steps.map(s=>s.digit)))"
    digits=json.loads(subprocess.check_output(['node','-e',code],cwd=Path(__file__).resolve().parent))
    assert len(digits)==332
    for rule in (plus,xor):
        C=table(rule)
        hist=sp.Matrix([digits.count(i) for i in V])
        print(rule.__name__,'histogram',list(hist),'all-start signed read',list(C*hist))
        for tag,seq in [('original',digits),('reverse',digits[::-1]),('sorted',sorted(digits))]:
            totals=[]
            for start in V:
                a=start
                counts=sp.zeros(8,1)
                for d in seq:
                    counts[a]+=C[a,d]
                    a=rule(a,d)
                totals.append(counts)
            assert sum(totals,sp.zeros(8,1))==C*hist
            print(tag,'single-start signed total',sum(totals[3]))
if __name__=='__main__':
    check()
    schedules()
