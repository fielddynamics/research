"""A weighted 64-row harmonic isometry obtained directly from displacements."""
from collections import Counter
import sympy as sp
from angular import x,y,z,H4,H6,WEIGHTS,subspaces,avg,value,r2
from geometry import words,Y,T,S,W
from recovery import diff

def modes():
    polynomials=[sp.Integer(1),x,y,z]+[m for group in subspaces().values() for m in group]
    return [m/sp.sqrt(avg(m*m)) for m in polynomials]

def lift():
    counts=Counter(map(diff,words))
    basis=modes()
    rows={}
    for d,n in counts.items():
        k=sum(t*t for t in d)
        if k:
            weight=sp.sqrt(WEIGHTS[k-1]/n)
            rows[d]=[sp.simplify(weight*value(f,d)) for f in basis]
        else:
            rows[d]=[0]*16
    return sp.Matrix([rows[diff(w)] for w in words])

def galerkin(h):
    b=modes()
    return sp.Matrix([[avg(a*h*c) for c in b] for a in b])

def sampled(h,L):
    v=sp.diag(*(value(h,diff(w)) if any(diff(w)) else 0 for w in words))
    return sp.simplify(L.T*v*L)

if __name__=='__main__':
    mat=lift()
    print('Gram identity',mat.T*mat==sp.eye(16))
    print('Y overlap',sp.simplify(mat.T*Y).T)
    print('S and T overlap',mat.T*S==mat.T*T==sp.zeros(16,1))
    for h in [H4,H6]:
        full=galerkin(h)
        direct=sampled(h,mat)
        print('Exact p-f',full[1,10],'sampled',direct[1,10],
              'exact d difference',full[4,4]-full[6,6],'sampled',direct[4,4]-direct[6,6])
