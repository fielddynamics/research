"""Matched 3-bit record ensembles in the native GFD lattice."""
from functools import lru_cache
from itertools import combinations
import json, sys
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from lattice_scale import build
from reference.gfd64.model import chi,c,contacts
from clock18_data import compare

R=.5
POWER=24*R**2
ENERGY=3*POWER+48*(-np.log1p(-R)-R-R**2/2)
STEP=.025
TIMES=np.arange(121)*STEP
PAIRS=list(combinations(range(8),2))
SUBSETS=[(0,1),(0,1,2,3),tuple(range(8))]
READS=['children','parents','faces','centers','nearChild','near','second','far','farChild']

@lru_cache(None)
def lattice(depth):
    return build(depth)

def launch(depth,words):
    _,_,h,pairs=lattice(depth)
    z=np.zeros((h.shape[0],len(words)),complex)
    signs=np.where((np.array(words)[None,:]>>c[:,None])&1,-1,1)
    z[64:128]=R*chi[:,None]*signs
    assert np.all(z[64+contacts].sum(axis=1)==0)
    assert np.all(z[64:128].reshape(16,4,-1).sum(axis=1)==0)
    audit(z,h,pairs)
    return z

def audit(z,h,pairs):
    r=np.sqrt(np.mean(abs(z[pairs])**2,axis=1))
    assert np.max(r)<1
    E=np.sum(z.conj()*(h@z),axis=0)+4*np.sum(-np.log1p(-r)-r-r**2/2,axis=0)
    assert max(abs(np.sum(abs(z)**2,axis=0)-POWER))<1e-7
    assert max(abs(E-ENERGY))<2e-6

def force(z,h,pairs,g=1.):
    v=z[pairs]
    r=np.sqrt(np.mean(abs(v)**2,axis=1))
    assert r.max()<1
    y=h@z
    y[pairs]+=v*(g*r/(1-r))[:,None]
    return y

def project(x):
    # input (steps,sites,132,words)
    def children(j):
        return x[:,j,:128,:].reshape(len(x),2,4,4,4,x.shape[-1])
    def parents(j):
        return children(j).sum(axis=4)/2
    p=parents(0)
    a=np.arange(4)
    arrays=[children(0),p,p.sum(axis=3)/2,p[:,:,a,a,:],children(1),parents(1),parents(2),parents(5),children(5)]
    return {k:y.reshape(len(x),-1,x.shape[-1])/np.sqrt(POWER) for k,y in zip(READS,arrays)}

def evolve(depth=2,times=TIMES,g=1,rtol=1e-10):
    _,_,h,pairs=lattice(depth)
    z=launch(depth,range(8))
    def rhs(t,q):
        return -1j*force(q.reshape(z.shape),h,pairs,g).ravel()
    sol=solve_ivp(rhs,(0,times[-1]),z.ravel(),t_eval=times,method='DOP853',rtol=rtol,atol=rtol*.001)
    assert sol.success
    if g==1:
        for i in range(0,len(times),10):
            audit(sol.y[:,i].reshape(z.shape),h,pairs)
    return project(sol.y.T.reshape(len(times),-1,132,8))

def distances(x):
    a,b=np.array(PAIRS).T
    A,B=x[:,:,a],x[:,:,b]
    ip=np.sum(A.conj()*B,axis=1)
    phase=ip.conj()/np.maximum(abs(ip),1e-100)
    phase[abs(ip)<1e-100]=1
    return np.linalg.norm(A-B*phase[:,None,:],axis=1)

def minimum(d,code):
    return d[:,[i for i,(a,b) in enumerate(PAIRS) if a in code and b in code]].min(axis=1)

def first(y,eps=.01):
    ok=np.flatnonzero(y>2*eps)
    return None if not len(ok) else float(TIMES[ok[0]])

def scan(depth=2,g=1):
    data=evolve(depth,g=g)
    return {k:distances(x) for k,x in data.items()}

def alternatives(a):
    return [list(group) for group in combinations(range(8),a) if 0 in group]

def history(d):
    # Three samples separated by 0.15. Each has an independent
    # phase ambiguity and a separate bounded error.
    h=np.zeros_like(d)
    h[12:]=np.maximum.reduce((d[12:],d[6:-6],d[:-12]))
    return h

def analyze(s):
    for k,d in s.items():
        print(k,'single', [first(minimum(d,C)) for C in SUBSETS],
              'triple', [first(minimum(history(d),C)) for C in SUBSETS],
              'peak',max(minimum(d,range(8))),flush=True)
        for b in (1,2):
            t=[first(minimum(d,C)) for C in alternatives(2**b)]
            print(' alternatives',b,sorted(set(x for x in t if x is not None)),t.count(None))

if __name__=='__main__':
    from observer19 import sweep
    s=scan()
    analyze(s)
    linear=scan(g=0)
    data=dict(t=TIMES.tolist(),pairs=PAIRS,distances={k:v.round(12).tolist() for k,v in s.items()},
              linear={k:minimum(v,range(8)).round(12).tolist() for k,v in linear.items()},clocks=sweep())
    path=Path('records19_data.js')
    prefix='const RecordData19='
    if '--write' in sys.argv:
        path.write_text(prefix+json.dumps(data,separators=(',',':'),allow_nan=False)+"\nif(typeof module!=='undefined')module.exports=RecordData19\n")
    compare(json.loads(json.dumps(data)),json.loads(path.read_text().splitlines()[0][len(prefix):]))
    print('PASS record data')
