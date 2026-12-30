"""Independent checks for the record decoder and the external pulse experiment."""
from itertools import permutations
import json
from pathlib import Path
import numpy as np
from records19 import (lattice,launch,evolve,distances,minimum,first,PAIRS,TIMES)
from observer19 import clocks
from reference.gfd64.model import act,T
from scipy.sparse.linalg import expm_multiply
from scipy.optimize import brentq
from observer19 import probe

def structural():
    xyz,_,h,pairs=lattice(2)
    init=launch(2,range(8)).real
    H=(18*h).rint().astype(np.int64)
    assert abs(H-18*h).max()<1e-13
    u=(init*2).astype(np.int64)
    hu=H@u
    assert np.array_equal((u!=0)*hu,54*u)
    def parent(x,s):
        return x[132*s:132*s+128].reshape(32,4,8).sum(axis=1)
    for s in [0,1,2]:
        assert not parent(u,s).any() and not parent(hu,s).any()
    def exact(s):
        y=parent(H@hu,s)
        g=y.T@y
        # Optimize the relative sign of the real coefficients.
        num=np.array([g[i,i]+g[j,j]-2*abs(g[i,j]) for i,j in PAIRS])
        return num
    denom=24*4*18**4
    center=exact(0)
    assert min(center)==20*denom
    n,m=exact(1),exact(2)
    for q,bit in [(n,1),(m,2)]:
        assert [i^j for (i,j),x in zip(PAIRS,q) if x==0]==[bit]*4
    assert np.min(np.maximum(n,m))>0
    from fractions import Fraction
    print('Squared leading distances before factor 1/4',20,Fraction(int(min(np.maximum(n,m))),denom))
    # Verify every tetrahedral relabeling on the actual graph, including
    # the three polar Origin coordinates and the nonlinear contact matching.
    idx={tuple(x):j for j,x in enumerate(xyz)}
    edges={tuple(sorted(row)) for row in pairs}
    covered=set()
    for p in permutations(range(4)):
        O=T.T@T[list(p)]//4
        assert np.array_equal(T@O,T[list(p)])
        sites=np.array([idx[tuple(x)] for x in xyz@O])
        perm=act(p).argmax(axis=0)
        local=np.r_[perm,64+perm,128,129+abs(O).argmax(axis=1)]
        signed=np.tile(np.r_[np.ones(129,int),O.sum(axis=1)],len(xyz))
        ix=(132*sites[:,None]+local).ravel()
        assert {tuple(sorted(row)) for row in ix[pairs]}==edges
        a=H[ix,:][:,ix].tocoo()
        a.data*=signed[a.row]*signed[a.col]
        assert (a.tocsr()-H).nnz==0
        for w in range(8):
            if np.array_equal(u[ix,w]*signed,-u[:,w]):
                for f in range(4):
                    if p[f]==f:covered.add((w,f))
    assert len(covered)==32
    print('PASS exact parent coefficients, 24 symmetries, 32 silent reads',flush=True)

def ordering():
    # Independent vacuum solve with a sparse exponential, without
    # the nonlinear trajectory, interpolation or tangent integrator.
    h=lattice(2)[2]
    data=json.loads(Path('records19_data.js').read_text().splitlines()[0].split('=',1)[1])['clocks']
    times=[]
    for j,flip in enumerate([0,3],1):
        v=probe(flip)
        x=np.zeros(h.shape[0])
        x[196:260]=v
        def slope(t):
            y=expm_multiply((-1j*t)*h,x)
            a=v@y[132:196]
            b=-1j*(v@(h@y)[132:196])
            return 2*(a.conjugate()*b).real
        t=brentq(slope,.75,.76,xtol=1e-14)
        assert abs(t-data['vac'][j]['t'])<1e-10
        times.append(t)
    lag=[q['obs'][1]['t']-q['obs'][2]['t'] for q in data['rows']]
    assert times[1]-times[0]>1e-8 and min(lag)>.001
    print('PASS event ordering, vacuum difference',times[0]-times[1],
          'loaded range',min(lag),max(lag),flush=True)

def check_scans():
    s=json.loads(Path('records19_data.js').read_text().splitlines()[0].split('=',1)[1])
    d=s['distances']
    code=range(8)
    for depth,tol in [(2,2e-12),(3,2e-10)]:
        z=evolve(depth,rtol=tol)
        assert max(np.max(abs(z[k])) for k in ['faces','centers'])<1e-12
        a={k:distances(y) for k,y in z.items()}
        if depth==2:
            assert max(np.max(abs(a[k]-np.array(d[k]))) for k in a)<1e-7
            # Worst-case adversarial error can place both codewords at
            # their midpoint if the projective distance is <= 2 eps.
            rng=np.random.default_rng(190)
            for j in [4,11,12,19]:
                for word in range(8):
                    y=z['parents'][j] if j==4 else z['near'][j]
                    other=[] if j==4 else [z['second'][j]]
                    candidates=set(range(8))
                    for table in [y]+other:
                        for trial in range(4):
                            v=rng.normal(size=len(table))+1j*rng.normal(size=len(table))
                            read=table[:,word]*np.exp(2j*np.pi*rng.uniform())+.00999*v/np.linalg.norm(v)
                            err=np.sqrt(np.maximum(0,np.linalg.norm(read)**2+np.sum(abs(table)**2,axis=0)-2*abs(read.conj()@table)))
                            possible=set(np.flatnonzero(err<=.01))
                            assert word in possible
                            if trial==0:candidates&=possible
                    assert candidates=={word}
        joint=np.maximum(a['near'],a['second'])
        event=lambda d:first(minimum(d,code))
        assert event(joint)==.275 and event(a['parents'])==.1
        print('depth',depth,'source, one port, pooled, child',*[event(q) for q in [a['parents'],a['near'],joint,a['nearChild']]],'single-port maximum',max(minimum(a['near'],code)),flush=True)
    for w in [0,3]:
        ctr=clocks(w,depth=3,configs=((1,-1),(1,0),(1,3)))
        vac=clocks(None,depth=3,configs=((1,-1),(1,0),(1,3)))
        ppm=np.array([(1-v['t']/q['t'])*1e6 for q,v in zip(ctr,vac)])
        print('41 cells',w,ppm,flush=True)
        assert np.max(abs(ppm-s['clocks']['rows'][w]['ppm'][:3]))<1.
    linear=clocks(3,g=0,configs=((1,-1),(1,0),(1,3)))
    assert max(abs(q['t']-b['t']) for q,b in zip(linear,s['clocks']['vac']))<1e-8
    print('PASS direct noisy decoding, tighter tolerance, larger boundary and linear probes')

if __name__=='__main__':
    structural()
    ordering()
    check_scans()
