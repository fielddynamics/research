"""Finite port calculation. No measured constants or calibrated input amplitudes."""
import sys
from pathlib import Path
from functools import lru_cache
from itertools import combinations
from collections import Counter
import numpy as np
import sympy as s
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'frobenius-action'))
from experiment import H, E, O, cell, LABELS, vertices, parity, loads

C=s.Matrix(cell.C.tolist()).T
I=s.eye(36)
PRIME=1009


def flip(i):
    c=C[:,i]
    return I-2*c*c.T/39


@lru_cache(None)
def bright(ids):
    """Joint cyclic span. Termination by exact H-invariance."""
    B=C[:,list(ids)]
    while True:
        new=s.Matrix.hstack(*B.row_join(H*B).columnspace())
        if new.cols==B.cols:
            break
        B=new
    P=B*(B.T*B).inv()*B.T
    return B,P


def restriction(B,T):
    """Coordinates in a possibly nonorthonormal rational basis."""
    r=list(B.T.rref()[1])
    Y=T*B
    A=B[r,:].inv()*Y[r,:]
    if B*A!=Y:
        raise ValueError('space not invariant')
    return A


def reduce_mod(M,p):
    return np.array([int(x.p)*pow(int(x.q),-1,p)%p for x in M],
                    dtype=np.int64).reshape(M.shape)


def modular_lie(ids,p=PRIME):
    """Lower bound from iterated brackets of iH and iRHR on the bright span.
    Store the real and imaginary parts separately. Overall signs do not affect spans.
    """
    B,_=bright(ids)
    n=B.cols
    ops=[H]+[flip(i)*H*flip(i) for i in ids]
    generators=[reduce_mod(restriction(B,T),p) for T in ops]
    spaces=[[],[]]
    def insert(A,kind):
        v=A.flatten()
        for pivot,row in spaces[kind]:
            if v[pivot]:
                v=(v-v[pivot]*row)%p
        nz=v.nonzero()[0]
        if not len(nz):
            return
        j=nz[0]
        v=(v*pow(int(v[j]),-1,p))%p
        spaces[kind].append((j,v))
        todo.append((v.reshape(n,n),kind))
    todo=[]
    for g in generators:
        insert(g,1)
    for a,kind in todo:
        for g in generators:
            insert((g@a-a@g)%p,1-kind)
            if len(todo)==n*n:
                break
        if len(todo)==n*n:
            break
    return tuple(map(len,spaces))


def skew(d,k):
    return s.Matrix(8,8,lambda i,j: int(vertices[i]==(vertices[j]^d))*parity(k&vertices[j]))


def powers(ids):
    """Raw mean squared readings for a unit vector in the accessible span."""
    B,P=bright(ids)
    G=E.T*P*E
    return s.Matrix([-((G*skew(d,k))**2).trace() for d,k,g in LABELS])/(B.cols*(B.cols+1))


def bonds(ids):
    B,P=bright(ids)
    return {(i,j):2*H[i,j]**2*(P[i,i]*P[j,j]-P[i,j]**2)/(B.cols*(B.cols+1))
            for i,j in combinations(range(36),2) if H[i,j]}


def score(v):
    return s.cancel(sum(y*y for y in v)/sum(v)**2)


def snapshot():
    # Conditional isotropic plane moments for normalized powers at one instant.
    fourth=s.Rational(3,7*9*16)
    cross=s.S.Zero
    commute=[]
    for g in range(7):
        pairs=[(d,k) for d,k,h in LABELS if h==g]
        c=sum(parity(d&l)==parity(k&e) for (d,k),(e,l) in combinations(pairs,2))
        commute.append(c)
        cross+=(6+s.Rational(2,5)*c)/(7*9*16)
    return commute,28*fourth,(28*fourth+2*cross)/4


if __name__=='__main__':
    for k in range(1,5):
        ids=tuple(range(k))
        B,P=bright(ids)
        v=powers(ids)
        print(k, 'ports. dimension',B.cols,'core rank',(P*E).rank(),
              'mean H',(P*H).trace()/B.cols)
        if k<=3:
            print('Lie ranks (real, imaginary)',modular_lie(ids))
        print('raw power multiplicities',Counter(v))
        print('normalized costs',score(v),score(loads(v))/4)
    j=bonds((0,1,2))
    print('bond powers',Counter(j.values()),'sum',sum(j.values()),'cost',score(j.values()))
    print('commuting pairs per group and snapshot costs',snapshot())
