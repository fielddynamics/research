"""Two initially empty receivers beyond the four-input comparison."""
from fractions import Fraction
from itertools import combinations
from math import factorial
import numpy as np
from tree21 import POWER,act,lattice,run,seed
from registration21 import windows
from tree21_audit import swap

WORDS=tuple(range(16))
ODD=np.array([w.bit_count()%2 for w in WORDS],bool)
CASES={'native':{},'large':dict(depth=3),'offset':dict(phase=np.pi/2)}

def perm(p):
    idx=act(p).argmax(axis=0)
    return np.r_[idx,idx+64]

S=perm([1,0,2,3])
U=perm([0,1,3,2])

def norm(x):
    return np.linalg.norm(x,axis=1)

def distance(a,b):
    """Independent cell phases. Form the residual before taking its norm."""
    ip=(a*b.conj()).sum(axis=1)
    return norm(a-b*np.exp(1j*np.angle(ip))[:,None])

def observe(z,aligned=True):
    x=z[:,1,:128]/np.sqrt(POWER)
    y=z[:,2,S]/np.sqrt(POWER)
    if aligned:
        assert abs(x[:,:,[swap(w,1) for w in WORDS]]+y).max()<1e-9
        assert abs(x[:,:,[swap(w,2) for w in WORDS]]+x[:,U]).max()<1e-9
    p,q=(x+x[:,U])/2,(y+y[:,U])/2
    a=norm(p+q)/np.sqrt(2)
    b=norm(x+y-p-q)/np.sqrt(2)
    c=norm(p-q)/np.sqrt(2)
    curves={'pair':np.minimum(a,b),'median':np.median([a,b,c],axis=0),
            'free':distance(p,q),'single':norm(p)}
    result={}
    for k,v in curves.items():
        low=v[:,ODD].min(axis=1)
        high=v[:,~ODD].max(axis=1)
        result[k]=dict(low=low.tolist(),high=high.tolist())
        if aligned and k!='single':assert high.max()<1e-10
        else:assert (low-high).max()<1e-10
    # Same single-site test, allowing a lower AND an upper cutoff.
    if aligned:
        left=curves['single'][:,ODD].min(axis=1)
        right=curves['single'][:,ODD].max(axis=1)
        v=curves['single'][:,~ODD]
        assert np.maximum(left[:,None]-v,v-right[:,None]).min(axis=1).max()<1e-10
    result['allWords']=np.minimum.reduce([distance(x[:,:,i],x[:,:,j])
                                        for i,j in combinations(WORDS,2)]).tolist()
    return result

def metadata():
    out={}
    for label,kw in CASES.items():
        t,z=run(words=WORDS,**kw)
        out[label]=observe(z,label!='offset')
        del z
    return dict(t=t.tolist(),**out)

def exact(depth):
    """Onset by integer paths, homogeneous projected norms and real inner product."""
    h=lattice(depth)[2]
    M=(18*h).rint().astype(np.int64)
    assert abs(18*h-M).max()<1e-12
    v=(4*seed(depth,WORDS)).real.astype(np.int64)
    upper=abs(v)
    for _ in range(8):
        assert not upper[132:396].any()
        assert int(upper.max())*int(abs(M).sum(axis=1).max())<2**63
        v=M@v
        upper=abs(M)@upper
    x=v[132:260].astype(object)
    y=v[264:392][S].astype(object)
    p=x+x[U]
    q=y+y[U]
    d=3*(16*18**8*factorial(8))**2
    K=Fraction(110963,80996710233600)
    L=Fraction(27653,26998903411200)
    a,b,c=[(r*r).sum(axis=0) for r in (p+q,2*(x+y)-p-q,p-q)]
    free=(p*p+q*q).sum(axis=0)-2*abs((p*q).sum(axis=0))
    for i in WORDS:
        if ODD[i]:
            assert [Fraction(vv[i],d) for vv in (a,b,c)]==[K,L,K]
            assert Fraction(2*free[i],d)==2*K
        else:
            assert sorted([a[i],b[i],c[i]])[1]==free[i]==0
    print('depth',depth,'t^8 squared coefficients',K,L,K,2*K)

def audit(data):
    for depth in (2,3):exact(depth)
    t=np.array(data['t'])
    for name,expected in zip(CASES,[(11.60,7.70,10.30),(10.45,7.85,9.30),None]):
        row=data[name]
        for j,k in enumerate(('pair','median','free','single')):
            v=row[k]
            low,high=np.array(v['low']),np.array(v['high'])
            hits=(low>.01)&(high<=.01)
            if j<3 and expected:
                assert abs(t[hits][0]-expected[j])<1e-8
            else:assert not hits.any()
            print(name,k,low[-1],high[-1],windows(t,hits,.5))
        v=np.array(row['allWords'])
        print(name,'full site 1',v[-1],windows(t,v,.01))
    print('PASS receiver symmetry, exact first response and sampled intervals')

if __name__=='__main__':
    audit(metadata())
