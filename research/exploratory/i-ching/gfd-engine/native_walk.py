"""Independent certificates for the autonomous address-to-address test."""
from fractions import Fraction
from math import gcd, isqrt
from itertools import permutations, product
from collections import Counter
import json
from pathlib import Path
import subprocess
import numpy as np
from reference.gfd64.model import full, grid, index, contacts, T

def address(a,b):
    c,u,k = [2*((a>>r)&1) + ((b>>r)&1) for r in (2,1,0)]
    return index[c^u^k,c,u]

def exact_projection(H,src,sign):
    # Fraction-free symmetric Lanczos. All preceding vectors except the last
    # two are already orthogonal to H v by symmetry and the recurrence.
    edges=[(int(i),int(j),int(H[i,j])) for i,j in zip(*np.nonzero(H))]
    v=[0]*132
    v[src],v[src+64]=1,sign
    basis,norm=[],[]
    scores=[Fraction(0)]*64
    while any(v):
        assert len(basis)<132
        assert all(sum(x*y for x,y in zip(v,u))==0 for u in basis)
        ns=sum(x*x for x in v)
        basis.append(v)
        norm.append(ns)
        for j in range(64):
            scores[j]+=Fraction((v[j]+sign*v[j+64])**2,2*ns)
        w=[0]*132
        for i,j,h in edges:
            w[i]+=h*v[j]
        for u,n in zip(basis[-2:],norm[-2:]):
            dot=sum(x*y for x,y in zip(w,u))
            w=[n*x-dot*y for x,y in zip(w,u)]
            g=gcd(*w) or 1
            w=[x//g for x in w]
        v=w
    assert scores[src]==1
    return scores,len(basis)

def operators():
    h=2*full()
    assert np.array_equal(h,h.astype(int)) and np.array_equal(h,h.T)
    swap=np.zeros((132,132),int)
    swap[:64,64:128]=swap[64:128,:64]=np.eye(64,dtype=int)
    swap[128:,128:]=np.diag([1,-1,-1,-1])
    assert np.array_equal(h@swap,swap@h)
    perms=[]
    for p in permutations(range(4)):
        q=np.array([index[tuple(p[z] for z in w)] for w in grid])
        U=np.zeros((132,132),int)
        U[q,np.arange(64)]=U[q+64,np.arange(64)+64]=1
        U[128,128]=1
        U[129:,129:]=T[list(p)].T@T//4
        assert np.array_equal(U@U.T,np.eye(132)) and np.array_equal(U@h,h@U)
        assert {tuple(sorted(q[row])) for row in contacts}=={tuple(sorted(row)) for row in contacts}
        perms.append(q)
    return h.astype(int),np.array(perms)

def bounds(h,perms):
    out=np.zeros((64,64))
    majorants=[]
    estimates=[]
    for sign in [1,-1]:
        exact=np.empty((64,64),object)
        exact[:]=None
        ranks=[]
        for i in range(64):
            if exact[i,i] is not None: continue
            col,size=exact_projection(h,i,sign)
            ranks.append(size)
            for q in perms:
                if exact[q[i],q[i]] is not None:
                    assert list(exact[q[i],q])==col
                exact[q[i],q]=col
        assert all(exact[i,j] < Fraction(967,1000) for i,j in permutations(range(64),2))
        assert exact[22,44]<Fraction(326,1000)
        print('Exact Lanczos',sign,'dimensions',ranks,'max other power bound',
              float(max(exact[i,j] for i,j in permutations(range(64),2))),
              'first',float(exact[22,44]))
        # Numerical envelope and independent check of the squared projections.
        E=np.vstack([np.eye(64),sign*np.eye(64),np.zeros((4,64))])/np.sqrt(2)
        dist,U=np.linalg.eigh(h/2)
        envelope=np.zeros((64,64))
        projection=envelope.copy()
        for val in np.unique(dist.round(8)):
            W=U[:,np.abs(dist-val)<1e-8].T@E
            P=W.T@W
            envelope+=np.abs(P)
            m=P.diagonal()>1e-12
            projection[m]+=P[m]**2/P.diagonal()[m,None]
        np.testing.assert_allclose(projection,exact.astype(float),rtol=0,atol=1e-10)
        # Rational upward bound in millionths. Reciprocity allows both directions.
        cells=np.minimum(exact,exact.T)
        majorants.append(np.array([[isqrt(x.numerator*10**12//x.denominator)+1
                                    for x in row] for row in cells],dtype=object))
        estimates.append(envelope)
        out=np.maximum(out,envelope**2)
    assert out[22,44]<.225 and np.max(out-np.eye(64))<.768
    return out,majorants,estimates

def average_bound(seq,majorants,estimates):
    counts=np.bincount(seq,minlength=64).astype(object)
    size=len(seq)
    cert=Fraction(0)
    for A in majorants:
        z=np.ones(64,dtype=object)
        for _ in range(12):
            w=A@(z*counts)
            z,w=w,z
        cert=max(cert,max(Fraction(a,b*size*10**6) for a,b in zip(z,w)))
    assert float(cert)<.7
    approx=max(np.linalg.eigvalsh(A[np.ix_(seq,seq)])[-1] for A in estimates)/size
    print('Mean bound over',size,'occupancies, exact rounded up',(cert*1000000).__ceil__()/1000000,
          'numerical envelope',approx)

def audit():
    h,perms=operators()
    envelope,majorants,estimates=bounds(h,perms)
    # The reference digits enter only after all transition bounds are fixed.
    code="""
    const {Engine}=require('./engine')
    const paths=[{}, {omega:1}, {g:1}, {omega:1,g:1}].map(options=>{
      const e=new Engine(options)
      e.x.fill(0); e.y.fill(0)
      e.x[22]=.6; e.y[64+22]=.8; e.reference=e.measure()
      const pow=i=>[i,64+i].reduce((u,j)=>u+e.x[j]**2+e.y[j]**2,0)
      return Array.from({length:100},()=>{e.step(.04);return [pow(44),pow(35)]})
    })
    console.log(JSON.stringify({paths,walk:require('./core_clock').walk().steps}))
    """
    data=json.loads(subprocess.check_output(['node','-e',code],cwd=Path(__file__).resolve().parent))
    paths=np.array(data['paths'])
    assert paths.max()>.001 and np.max(abs(paths[:,:,0]-paths[:,:,1]))<1e-12
    print('Live 122 to 301 and 031 tie, max error',np.max(abs(paths[:,:,0]-paths[:,:,1])))
    seq=data['walk']
    ids=[address(s['a'],s['b']) for s in seq]
    assert ids[:2]==[22,44] and len(set(ids))==64
    x,y=np.array(ids[:-1]),np.array(ids[1:])
    sizes,overlap=[],[]
    for i,j,row in zip(x,y,seq):
        orbit=set(perms[perms[:,i]==i,j])
        sizes.append(len(orbit))
        overlap.append(len(orbit & {address(row['b'],b) for b in range(8)}))
    assert Counter(sizes)=={1:131,2:178,3:16,6:6}
    assert Counter(overlap)=={1:253,2:78}
    print('Stabilizer orbit sizes',Counter(sizes),'with overlap',Counter(overlap))
    assert np.sum(x==y)==4
    assert np.sum((x!=y)&(h[x,y]!=0))==16
    assert np.sum(h[x,64+y]!=0)==4
    print('Spectral envelope max',np.max(envelope-np.eye(64)),'first',envelope[22,44],
          'mean over 331 moves',np.mean(envelope[x,y]))
    average_bound(ids,majorants,estimates)
    average_bound(list(range(64)),majorants,estimates)
    print('PASS 4032 distinct transfers and 331 archived moves')

if __name__=='__main__':
    audit()
