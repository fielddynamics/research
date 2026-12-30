"""Resolve the earliest common directed pulse on a fine time grid."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from tree21 import seed,operator,force,POWER
from square22 import RING

def pulse(depth,g,rtol,step):
    h,p=operator(depth)
    x=seed(depth,(1,7))
    def rhs(t,z):return -1j*force(z.reshape(x.shape),h,p,g).ravel()
    sol=solve_ivp(rhs,(0,2.5),x.ravel(),method='DOP853',rtol=rtol,atol=rtol*.0001,dense_output=True)
    assert sol.success
    def current(time):
        v=sol.sol(time).reshape(*x.shape,-1)[RING]
        return 4*(v.conj()*np.roll(v,-1,axis=0)).imag/POWER
    t=np.arange(0,2.5,step)
    j=np.concatenate([current(y) for y in np.array_split(t,1+len(t)//100)],axis=-1)
    def margin(j):return np.maximum(j.min(axis=0),-j.max(axis=0))
    v=margin(j)
    result=[]
    for threshold in (1e-10,1e-8,1e-7,1e-6,1e-5):
        def first(k):
            y=v[k] if k<2 else v.min(axis=0)
            winners=np.flatnonzero(y>threshold)
            if not len(winners):return []
            i=winners[0]
            ends=np.flatnonzero(y[i:]<=threshold)
            def crossing(index):
                def fn(time):
                    a=margin(current(time))
                    return (a[k,0] if k<2 else a.min())-threshold
                return float(brentq(fn,t[index-1],t[index]))
            return [crossing(i),crossing(i+ends[0]) if len(ends) else None]
        result.append(dict(floor=threshold,one=first(0),three=first(1),common=first(2)))
    return result

def metadata():
    rows=[]
    for d,g in [(2,1),(3,1),(4,1),(2,0)]:
        ref=pulse(d,g,2e-11,.001)
        check=pulse(d,g,2e-10,.002)
        for a,b in zip(ref,check,strict=True):
            for k in ('one','three','common'):
                np.testing.assert_allclose(a[k],b[k],rtol=0,atol=1e-6)
        rows.append(dict(depth=d,g=g,windows=ref))
        print(d,g,ref,flush=True)
    return rows

if __name__=='__main__':
    result=metadata()
    if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(result))
