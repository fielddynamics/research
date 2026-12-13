"""Exact single-field edge reads on the 15-site vortex graph. No fitted constants."""
import csv
from itertools import combinations, product
from pathlib import Path
import sympy as sp

ROOT = Path(__file__).resolve().parent
S = [sp.Matrix(q) for q in ((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1))]
e = [sp.eye(3)[:,j] for j in range(3)]
F = [s*v for v in e for s in (1,-1)]
pairs = [(i,j) for i in range(4) for j in range(4) if i!=j]
# A_i and B_j are opposite-parity cube corners. They share a core edge.
edges = {(i,j):tuple(k for k,f in enumerate(F) if f.dot(S[i])==1 and f.dot(S[j])==-1)
         for i,j in pairs}
D = {(i,j):(S[i]-S[j])/2 for i,j in pairs}
zero = sp.zeros(3,1)
cp,cm = (1+sp.I)/2,(1-sp.I)/2

def read(b):
    u=[q.dot(b) for q in S]
    return {(i,j):sp.expand_complex(sp.conjugate(u[i])*u[j]).as_real_imag()[1].expand()
            for i,j in pairs}

def geometry():
    assert len(set(edges.values()))==12
    for k,(a,b) in edges.items():
        assert F[a].dot(F[b])==0 and F[a]+F[b]==D[k]
    def balanced(mask): return sum((D[k] for k in mask),zero)==zero
    def rank(mask): return sp.Matrix.hstack(*(D[k] for k in mask)).rank()
    valid=set()
    counts={2:0,3:0}
    for perm in product(*[[j for j in range(4) if j!=i] for i in range(4)]):
        mask=tuple(enumerate(perm))
        assert balanced(mask)==(len(set(perm))==4)
        if not balanced(mask): continue
        r=rank(mask)
        counts[r]+=1
        assert (r==2)==all(perm[perm[i]]==i for i in range(4))
        if r==3:
            assert len({0,perm[0],perm[perm[0]],perm[perm[perm[0]]]})==4
            valid.add(frozenset(mask))
    assert counts=={2:3,3:6}
    assert valid=={frozenset(m) for m in combinations(pairs,4) if balanced(m) and rank(m)==3}
    print("495 quartets, 81 one per A label, 9 balanced among these, 6 spanning (3 inverse pairs)")
    return valid

def graph():
    E,ea,eb,ga,gb,h=sp.symbols('E ea eb ga gb h',real=True)
    t0,tf,ta,tb=sp.symbols('t0 tf ta tb',real=True)
    ka,kb=ga**2/(E-ea),gb**2/(E-eb)
    df=E-2*ka-2*kb
    H=sp.diag(t0,*([df]*6+[ea]*4+[eb]*4))
    for i,g in enumerate([tf]*6+[ta]*4+[tb]*4,1):
        H[0,i]=H[i,0]=g
    for l,r in edges.values():
        H[1+l,1+r]=H[1+r,1+l]=h
    for k,f in enumerate(F):
        for i,q in enumerate(S):
            corner=7+i if f.dot(q)==1 else 11+i
            H[1+k,corner]=H[corner,1+k]=ga if corner<11 else gb
    assert len([1 for i,j in combinations(range(15),2) if H[i,j]!=0])==50
    x=sp.Matrix(sp.symbols('x:3',real=True))
    y=sp.Matrix(sp.symbols('y:3',real=True))
    b=x+sp.I*y
    u=[q.dot(b) for q in S]
    psi=sp.Matrix([0]+[f.dot(b) for f in F]+[ga*z/(E-ea) for z in u]+[-gb*z/(E-eb) for z in u])
    assert all(sp.cancel(t)==0 for t in H*psi-E*psi)
    def current(i,j):
        val=sp.conjugate(psi[j])*H[j,i]*psi[i]
        return sp.expand((val-sp.conjugate(val))/sp.I)
    def norm2(v): return sp.expand(v*sp.conjugate(v))
    C=read(b)
    assert sp.simplify(cp/cm)==sp.I
    for (i,j),(l,r) in edges.items():
        a,d=u[i],u[j]
        assert sp.expand(C[i,j]-S[i].cross(S[j]).dot(x.cross(y)))==0
        assert sp.expand(norm2(cp*a+cm*d)-norm2(cm*a+cp*d)-2*C[i,j])==0
        assert sp.cancel(current(7+i,1+l)+current(7+i,1+r)-ka*C[i,j])==0
        assert sp.cancel(current(11+j,1+l)+current(11+j,1+r)+kb*C[i,j])==0
        assert sp.expand(current(1+l,1+r)+2*h*F[l].cross(F[r]).dot(x.cross(y)))==0
    for i in range(4):
        assert sp.expand(sum(C[i,j] for j in range(4) if i!=j))==0
    print("Verified 15 eigen-equations, 12 BBP differences, both corner reads and direct bond currents")

def verify():
    valid=geometry()
    graph()
    found=set()
    rows=[]
    for k,sgn in product(range(3),(1,-1)):
        b=e[(k+1)%3]+sgn*sp.I*e[(k+2)%3]
        assert sp.simplify(cp/cm)==sp.I
        C=read(b)
        forward=frozenset(pair for pair in pairs if C[pair]>0)
        backward=frozenset(pair for pair in pairs if C[pair]<0)
        equator=frozenset(pair for pair in pairs if C[pair]==0)
        assert forward in valid and backward in valid and len(equator)==4
        assert backward=={(j,i) for i,j in forward}
        assert backward=={ij for ij,c in read(b.conjugate()).items() if c>0}
        assert sum((S[i].cross(S[j]) for i,j in forward),zero)/8==sgn*e[k]
        assert sum((D[pair]*D[pair].T for pair in forward),sp.zeros(3))/2==sp.eye(3)+e[k]*e[k].T
        assert sp.Matrix.hstack(*(D[ij] for ij in equator)).rank()==2
        found.add(forward)
        for i,j in pairs:
            ratio=sp.simplify(S[j].dot(b)/S[i].dot(b))
            assert ratio=={2:sp.I,-2:-sp.I,0:-1}[int(C[i,j])]
            a,r=edges[i,j]
            direct=-2*F[a].cross(F[r]).dot(sgn*e[k])
            assert bool(direct)==((i,j) in equator)
            label=lambda v:("+" if v%2==0 else "-")+"xyz"[v//2]
            rows.append([("+" if sgn==1 else "-")+"xyz"[k],i,j,label(a),label(r),
                         str(ratio),C[i,j],direct])
    assert found==valid
    # All algebraic counts of nonzero cross-product components on a sample grid.
    support=set()
    for xyz in product(range(-2,3),repeat=3):
        n=sp.Matrix(xyz)
        count=sum(int(bool(S[i].cross(S[j]).dot(n)>0)) for i,j in pairs)
        assert (count==4)==(sum(int(v!=0) for v in xyz)==1)
        support.add(count)
    assert support=={0,3,4,5,6}
    # Elliptic polarisation still selects four even though its phases are not quadrature.
    assert read(e[0]+2*sp.I*e[1])=={ij:2*v for ij,v in read(e[0]+sp.I*e[1]).items()}
    with (ROOT/'channels.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['axis','i','j','from_vertex','to_vertex','u_j_over_u_i','C_ij','direct_J_over_h'])
        w.writerows(rows)
    print("Six axis windings exhaust all spanning balanced quartets, paired by transposition")
    print("Polarization grid: 125 tests, positive counts",sorted(support))
    print("All exact checks passed.")
if __name__=='__main__':
    verify()
