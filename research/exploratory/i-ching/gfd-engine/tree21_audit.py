"""Verify launch covariance, the seven word orbits, and the first nonzero term."""
from fractions import Fraction
from math import factorial,sqrt
import numpy as np
from tree21 import REPS,seed,lattice
from reference.gfd64.model import T,act
from registration21 import check_symmetry

def swap(w,n):
    return sum(((w>>(j^n))&1)<<j for j in range(4))

def audit(depth):
    check_symmetry(depth)
    xyz,_,h,_=lattice(depth)
    table={tuple(r):j for j,r in enumerate(xyz)}
    x=(4*seed(depth,range(16))).real.astype(np.int64)
    assert np.all(np.sum(x*x,axis=0)==96)
    assert tuple(sorted({min(swap(w,n) for n in range(4)) for w in range(16)}))==REPS
    perm=[]
    for n,p in enumerate(((1,0,2,3),(0,1,3,2)),1):
        idx=act(p).argmax(axis=0)
        perm.append(np.r_[idx,64+idx])
        sites=[table[tuple(r)] for r in xyz@(T.T@T[list(p)]//4)]
        q=x.reshape(-1,132,16)
        assert np.array_equal(q[sites,:128][:,perm[-1]],-q[:,:128,[swap(w,n) for w in range(16)]])
    s,u=perm
    M=(18*h).rint().astype(np.int64)
    v=abs(x)
    for k in range(5):
        assert not np.any(v[:132])
        assert v.max()*int(abs(M).sum(axis=1).max())<2**62
        x=M@x
        v=abs(M)@v
    y=x[:128]
    norms=[]
    for sign in (1,-1):
        a=y+y[s]+sign*(y[u]+y[s[u]])
        norms.append([Fraction(sum(int(r)**2 for r in col),6*(16*18**5*factorial(5))**2) for col in a.T])
    coef=norms[0][1]
    assert coef==Fraction(7,629856)
    for w,(l,r) in enumerate(zip(*norms)):
        if w.bit_count()%2:assert l==r==coef
        else:assert min(l,r)==0
    print('PASS depth',depth,'squared coefficient',coef,'amplitude',sqrt(coef))
    return coef

if __name__=='__main__':
    assert len({audit(d) for d in (2,3,4)})==1
