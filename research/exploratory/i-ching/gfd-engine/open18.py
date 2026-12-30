"""Extrema of the original signed transfer as the surrounding lattice opens."""
from functools import lru_cache
from scipy.integrate import solve_ivp
import numpy as np
from lattice_scale import build
from reference.gfd64.model import chi
from ticks18 import row

graph=lru_cache(maxsize=3)(build)

def run(R,depth=2,rtol=2e-10):
    _,_,h,pairs=graph(depth)
    z=np.zeros(h.shape[0],complex)
    z[64:128]=R*chi
    def rhs(t,x):
        y=h@x
        v=x[pairs]
        r=np.linalg.norm(v,axis=1)/np.sqrt(2)
        assert r.max()<1
        y[pairs]+=v*(r/(1-r))[:,None]
        return -1j*y
    def event(t,x):
        return np.vdot(x[:64],rhs(t,x)[:64]).real
    event.terminal=True
    event.direction=-1
    sol=solve_ivp(rhs,(0,6),z,method='DOP853',rtol=rtol,atol=rtol*.001,
                  events=event,max_step=.0125)
    assert sol.success and sol.status==1 and sol.t[-1]>.02
    x=sol.y[:,-1]
    norm=24*R**2
    assert abs(np.vdot(x,x)-norm)<1e-7
    share=abs(chi@x[:64]/(24*R))**2
    assert abs(share-np.vdot(x[:64],x[:64]).real/norm)<1e-11
    iso=row(R)
    return dict(R=R,peak=sol.t[-1],share=share,escaped=np.vdot(x[132:],x[132:]).real/norm,
                isolated=iso['peak'],maximum=iso['share'])

def metadata():
    return dict(rows=[run(r) for r in [.1,.3,.5,.7,.8,.85,.9,.91,.92,.925,.92566,.92568,.93,.94,.95,.98]])

if __name__=='__main__':
    for q in metadata()['rows']:print(q,flush=True)
    for r in (.5,.92566,.93):
        rows=[]
        for d in (1,2,3,4):
            v=run(r,d,rtol=2e-11)
            rows.append(v)
            print(r,d,v,flush=True)
        assert max(abs(rows[1][k]-rows[3][k]) for k in ['peak','share'])<2e-6
        assert rows[3]['share']<.92
    print('PASS open signed peaks and boundary convergence')
