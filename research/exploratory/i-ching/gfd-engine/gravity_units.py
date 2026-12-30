"""Collective normalization and equal transmission test. See GRAVITY_UNITS.md."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'

import numpy as np
from math import factorial, gcd
from scipy.linalg import eigh, expm, svdvals
from scipy.optimize import brentq

from collective_read import frame
from mass_audit import matrices
from reference.gfd64.model import chi

H=matrices('resolved')
alpha=1/137.035999177  # nominal dimensionless reference only, CODATA 2022


def frames():
    d,q=frame()
    # D columns have one triple and, on dependent pairs, a contribution at zero.
    grade=d.copy()
    grade[0,:]=-3
    p=np.linalg.qr(grade)[0]
    assert np.linalg.norm(p.T@np.ones(64))<1e-12
    for v in (q,p):
        assert np.linalg.norm(v@(v.T@chi)-chi)<1e-12
        assert np.linalg.norm(v.T@v-np.eye(21))<1e-12
    assert np.linalg.matrix_rank(np.column_stack((q,p)))==22
    return dict(orientation=q,grade=p)


def transfer(k,t):
    e,v=eigh(H(k,np.zeros(3)).real)
    return (v[132:196]*np.exp(-1j*t*e))@v[64:128].T


def summary(T,q):
    M=q.T@T@q
    v=svdvals(M)**2
    signed=np.linalg.norm(M@(q.T@chi))**2/24
    mean=np.mean(v)
    volume=np.prod(v)
    shape=volume/mean**21
    return dict(mean=float(mean),signed=float(signed),volume=float(volume),
                shape=float(shape),smallest=float(v[-1]),largest=float(v[0]))


def metadata():
    rows=[]
    for label,q in frames().items():
        for t in [.75,1.,1.25]:
            k=brentq(lambda x:summary(transfer(x,t),q)['mean']-alpha,.01,1.5,xtol=1e-13)
            gains=summary(transfer(k,t),q)
            rows.append(dict(frame=label,t=t,k=k,**gains))
    return dict(alpha=alpha,rows=rows)


def rank_exact(rows):
    """Fraction-free elimination with primitive integer row normalization."""
    basis={}
    for a in rows.tolist():
        for j in range(len(a)):
            if not a[j]:
                continue
            if j not in basis:
                basis[j]=a
                break
            b=basis[j]
            v,w=b[j],a[j]
            a=[v*x-w*y for x,y in zip(a,b)]
            g=gcd(*a)
            if g>1:
                a=[x//g for x in a]
    return len(basis)


def onset():
    h=H(1,np.zeros(3)).real*36
    assert np.array_equal(h,np.rint(h))
    h=np.rint(h).astype(int)
    i,j=np.nonzero(h)
    v=h[i,j,None].astype(object)
    for label in frames():
        d=frame()[0].astype(object)
        if label=='grade':
            d[0,:]=-3
        q=np.zeros((264,22),dtype=object)
        q[64:128,:21]=d
        q[64:128,21]=chi.astype(int)
        a=[]
        blank=np.zeros((21,21),dtype=int)
        ranks=[0]
        for n in range(1,8):
            z=np.zeros_like(q)
            np.add.at(z,i,v*q[j])
            q=z
            a.append((d.T@q[132:196,:21])*(factorial(7)//factorial(n)))
            assert all(type(y) is int for y in a[-1].flat)
            if n<=3:
                assert bool((d.T@q[132:196,21]).any())==(n==3)
            t=np.block([[a[l-k] if k<=l else blank for k in range(n)]for l in range(n)])
            ranks.append(rank_exact(t))
        counts=np.diff(np.diff(ranks),prepend=0)
        print(label,'ranks',ranks,'order multiplicities',counts,flush=True)
        assert list(counts)==[6,0,8,0,4,0,3]
        assert int(counts@np.arange(1,8))==71


def check():
    onset()
    base=transfer(1,1)
    m=metadata()
    powers=[]
    for name,q in frames().items():
        data=summary(base,q)
        print(name,'k=1,t=1',data)
        powers.append(data)
        vals=summary(q@q.T*np.sqrt(alpha),q)
        assert abs(vals['shape']-1)<1e-12
        for r in m['rows']:
            if r['frame']!=name:
                continue
            print(r)
            assert abs(r['mean']/alpha-1)<1e-11 and 1e-42<r['shape']<1e-26
            # Direct exponential and determinant, independent of eigensum and SVD.
            M=q.T@expm(-1j*r['t']*H(r['k'],np.zeros(3)))[132:196,64:128]@q
            assert abs(np.linalg.norm(M)**2/21-alpha)<1e-12
            assert abs(abs(np.linalg.det(M))**2/r['volume']-1)<1e-7
    assert abs(powers[0]['signed']-powers[1]['signed'])<1e-12
    assert 5<powers[1]['volume']/powers[0]['volume']<6
    print('PASS Taylor ranks, equal-gain control and six matched transmissions')


if __name__=='__main__':
    check()
