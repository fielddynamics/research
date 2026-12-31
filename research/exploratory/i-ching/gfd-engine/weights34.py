"""Test the three sector-resolved projective frames of the periodic pair."""
from fractions import Fraction
from itertools import product
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
import json
import numpy as np
from scipy.linalg import eigh, block_diag
from gravity_units import H, alpha
from singer27 import times, readout
from transfer31 import S, modes
from reference.gfd64.model import c, u, k, act


def frames():
    # Each projective frequency contributes three Walsh columns.
    x=np.array([0,2,1,3])[np.array([c,u,k]).T]
    q=np.array([t for t in product(range(4),repeat=3) if any(t)
                and next(a for a in reversed(t) if a)==1])
    mask=(q.max(axis=1)==1)&(q.sum(axis=1)%2==1)
    mul=np.array([[times(i,j) for j in range(4)] for i in range(4)])
    tr=np.array([0,0,1,1])
    d=np.bitwise_xor.reduce(mul[x[:,None,:],q[None,:,:]],axis=2)
    W=1-2*tr[mul[[1,2,3]][:,d]]
    z=np.exp(2j*np.pi/3)
    V=W.sum(axis=0)
    A,B=W[0]-W[1],W[2]-W[1]
    F=np.column_stack([V,A+z*B,A+z.conjugate()*B])/np.sqrt(192)
    assert mask.sum()==4
    assert np.array_equal(V,4*(d==0)-1)
    assert np.allclose(abs(readout()[0].T@F[:,:21]).sum(axis=0),1)
    U=np.column_stack((np.ones(64)/8,F))
    assert np.allclose(U.conj().T@U,np.eye(64))
    assert np.allclose(act((0,3,1,2)).T@F,F*np.repeat([1,z,z.conjugate()],21))
    return F,mask,(V,A,B)


def leading(T,columns,mask):
    # Integer arithmetic with z² = -1-z, conjugation z -> z².
    V,A,B=columns
    Z=np.rint(36*T).astype(np.int64)
    assert np.allclose(Z,36*T)
    real=A.T@Z@A+B.T@Z@B-B.T@Z@A
    imag=A.T@Z@B-B.T@Z@A
    zero=((V.T@Z@V)**2).sum(axis=0)
    plus=(real**2-real*imag+imag**2).sum(axis=0)
    ratios=[]
    for w in [zero,plus,zero+2*plus]:
        a,b=int(w[~mask].sum()),int(w[mask].sum())
        ratios.append(str(Fraction(a,a-b)))
    assert ratios[0]=='331/235'
    return ratios


def result(power,mask):
    # power[m,q] includes all output contrasts in the corresponding sector.
    outer=power[...,~mask].sum(axis=-1)
    inner=power[...,mask].sum(axis=-1)
    return dict(ratio=(outer/(outer-inner)).tolist(),
                cv=(power.std(axis=-1)/power.mean(axis=-1)).tolist(),
                mean=power.mean(axis=-1).tolist())


def audit(name,h,F,mask):
    e,U=eigh(h)
    n=len(h)//2
    X=U[64:128].T@F
    Y=U[n:n+64].T@F
    def transfer(t):
        return Y.conj().T@(np.exp(-1j*t*e)[:,None]*X)
    def powers(M):
        p=(np.abs(M)**2).sum(axis=0).reshape(3,21)
        return np.vstack([p,p.mean(axis=0)])
    unit=transfer(1)
    blocks=[slice(i,i+21) for i in (0,21,42)]
    K=[unit[b,b] for b in blocks]
    assert np.linalg.norm(unit-block_diag(*K))<1e-12
    assert np.linalg.norm(K[1]-K[2].T)<1e-12
    product=[float(np.exp(2*np.linalg.slogdet(m)[1])) for m in K]
    rows=[]
    for count in [1,2,4,8,16,21]:
        free=transfer(count)
        reset=np.linalg.matrix_power(unit,count)
        rows.append(dict(steps=count,free=result(powers(free),mask),
                         reinsert=result(powers(reset),mask)))
    # Cesàro average, with eigenprojectors grouped before taking absolute squares.
    def mean_power(tol):
        groups=np.split(np.arange(len(e)),np.where(np.diff(e)>tol)[0]+1)
        a=sum(powers(Y[idx].conj().T@X[idx]) for idx in groups)
        return a,len(groups)
    a,g=mean_power(1e-10)
    b,j=mean_power(1e-8)
    assert g==j and np.allclose(a,b)
    summary=result(a,mask)
    assert min(summary['cv'])>.05
    assert min(abs(np.array(summary['ratio'])-17/13))>.003
    assert rows[-1]['free']['mean'][-1]>.2
    assert rows[-1]['reinsert']['mean'][-1]<1e-20
    assert max(product)<alpha**21*1e-15
    # A unit transfer followed by 20 copies equals uninterrupted evolution
    # at time 21 if we keep all coordinates between time steps.
    unitary=(U*np.exp(-1j*e))@U.T
    raw=np.linalg.matrix_power(unitary,21)[n:n+64,64:128]
    assert np.linalg.norm(F.conj().T@raw@F-free)<2e-12
    return dict(model=name,rows=rows,detSquared=product,frequencies=g,
                meanLimit=summary)


def run():
    F,mask,cols=frames()
    h=H(1,np.zeros(3)).real
    ratios=leading(h[132:196,64:128],cols,mask)
    assert ratios==['331/235','23/11','233/137']
    onset=F.conj().T@h[132:196,64:128]@F
    power=(abs(onset)**2).sum(axis=0).reshape(3,21)
    expected=np.array([float(Fraction(x)) for x in ratios])
    np.testing.assert_allclose(result(np.vstack([power,power.mean(axis=0)]),mask)['ratio'],
                               expected[[0,1,1,2]],rtol=1e-11)
    # Keep all four resolved interfaces of the periodic pair. Replace each local core.
    D,K=modes['corner']
    local=np.block([[S,D.T],[D,K]])
    link=np.zeros_like(local)
    link[:128,:128]=h[:128,132:260]
    assert np.allclose(S,h[:128,:128])
    ext=np.block([[local,link],[link.T,local]])
    data=[audit(name,matrix,F,mask) for name,matrix in [('original',h),('corner',ext)]]
    return dict(order=['invariant contrasts','positive','negative','equal mixture'],
                onset=[ratios[0],ratios[1],ratios[1],ratios[2]],alpha21=alpha**21,models=data)


if __name__=='__main__':
    print(json.dumps(run(),indent=2))
