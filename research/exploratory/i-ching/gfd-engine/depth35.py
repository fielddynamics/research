"""True triangle refinement of one dual 3+1 cell in the linear regime."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import json
from fractions import Fraction
import numpy as np
from scipy.sparse.linalg import expm_multiply
from child_depth import mesh
from cycle34 import gate_rotation
from reference.gfd64.model import chi,full,act


def inputs():
    q,V,_=gate_rotation()
    x,y=[V[:,q.index(t)] for t in [(2,3,1),(3,2,1)]]
    a=x-y
    b=x+y
    assert np.array_equal(a,4*chi)
    assert np.array_equal(act((0,2,1,3))@a,-a)
    assert np.array_equal(act((0,2,1,3))@b,b)
    assert a@b==0 and a@a==b@b==384
    t=np.zeros(64,dtype=int)
    t[[6,13,11]]=1
    return np.stack([a,b,t],axis=1)


def check(d):
    # nH is integral. Each address has L² descendants at this depth.
    n=2**d
    L=n//2
    H,_=mesh(d)
    if d==1:
        np.testing.assert_array_equal(H.toarray(),2*full())
    X=np.repeat(inputs(),L*L,axis=0)
    m=len(X)
    norm2=(X**2).sum(axis=0)
    P=np.pad(X,((0,m+4),(0,0)))
    Y=P
    cut=H[:2*m,:2*m]
    Z=P[:2*m]
    moments=[]
    child=[]
    for r in [1,2,3]:
        Y=H@Y
        Z=cut@Z
        divisor=int(norm2[0])*n**r
        K=X[:,:2].T@Y[m:2*m,:2]
        J=X[:,:2].T@Z[m:,:2]
        assert not K[0,1] and not K[1,0] and np.array_equal(K,J)
        assert not Y[-4:,0].any()
        moments.append(dict(r=r,chi=str(Fraction(int(K[0,0]),divisor)),
            partner=str(Fraction(int(K[1,1]),divisor)),
            partnerNoOrigin=str(Fraction(int(J[1,1]),divisor))))
        if r==1:
            assert K[0,0]==-2*divisor and not Y[m:,1].any()
            assert not Y[-4:].any()
            assert Y[m:2*m,0]@Y[m:2*m,0]==(8*L-4)*norm2[0]*n*n
            # Initial power coefficient outside the lifted 128+4 coordinates.
            sums=Y[:2*m].reshape(128,L*L,3).sum(axis=1)
            lost=L*L*(Y[:2*m]**2).sum(axis=0)-(sums**2).sum(axis=0)
            child=[str(Fraction(int(v),int(z)*n*n*L*L)) for v,z in zip(lost,norm2)]
        if r==2:
            assert not K[1,1] and Y[m:2*m,1].any()
            assert Y[-4:,1]@Y[-4:,1]==6*norm2[1]*n**4
    third=Fraction(moments[-1]['partner'])
    assert third==(-18 if d==1 else -8*L-Fraction(2,L))
    # Fixed dimensionless time. Compare coarse and fine records.
    a=P/np.sqrt(norm2)
    z=expm_multiply((-1j/n)*H,a)
    coarse=z[:2*m].reshape(128,L*L,3).sum(axis=1)/L
    hidden=(abs(z[:2*m])**2).sum(axis=0)-(abs(coarse)**2).sum(axis=0)
    np.testing.assert_allclose((abs(z)**2).sum(axis=0),1,rtol=0,atol=1e-11)
    assert hidden.min()>-1e-11
    orig=(abs(z[-4:])**2).sum(axis=0)
    assert orig[0]<1e-20
    match=a[:m,:2].T@z[m:2*m,:2]
    assert abs(match[0,1])+abs(match[1,0])<1e-11
    if d==1:
        assert abs(abs(match[0,0])**2-np.sin(2)**2)<1e-11
    return dict(depth=d,dimension=H.shape[0],moments=moments,
        pairVolumeT8=str((third/3)**2),hiddenT2=child,
        atOne=dict(hidden=hidden.tolist(),origin=orig.tolist(),
            B=(abs(z[m:2*m])**2).sum(axis=0).tolist(),
            matchedB=(abs(match.diagonal())**2).tolist()))


def run():
    return dict(order=['signed Pascal','symmetric partner','equal-phase TIME'],
                rows=[check(d) for d in range(1,5)])


if __name__=='__main__':
    print(json.dumps(run(),indent=2))
