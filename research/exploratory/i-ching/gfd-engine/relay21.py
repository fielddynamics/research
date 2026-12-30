"""Uninterrupted two-arm launch using the signed 24-tile shell of Study 20."""
from functools import lru_cache
import numpy as np
from scipy.integrate import solve_ivp
from scipy.sparse import csr_matrix
from hold20 import block, budgets, lattice, force, chi, c, POWER

def prepare(depth=2,phase=0.):
    if depth<1 or not np.isfinite(phase):
        raise ValueError('Need two senders and a finite relative phase')
    z=np.zeros((lattice(depth)[2].shape[0],4),complex)
    for b,site in enumerate((1,2)):
        mark=1-2*((c[:,None]==1-b)*((np.arange(4)[None,:]>>b)&1))
        z[block(site)][:64]=chi[:,None]*mark*np.exp(1j*phase*b)/np.sqrt(8)
    return z

def operator(depth,cut=()):
    _,_,h,p=lattice(depth)
    if cut:
        m=h.tocoo()
        a,b=m.row//132,m.col//132
        keep=np.ones(len(a),bool)
        for s,t in cut:
            sel=((a==s)&(b==t))|((a==t)&(b==s))
            if s==t or not sel.any():
                raise ValueError('Invalid bond')
            keep[sel]=False
        h=csr_matrix((m.data[keep],(m.row[keep],m.col[keep])),shape=h.shape)
        assert (h-h.T).nnz==0
    return h,p

@lru_cache(maxsize=3)
def _run(depth,phase,duration,g,step,cut,rtol):
    h,p=operator(depth,cut)
    x=prepare(depth,phase)
    p0,e0,_=budgets(x,h,p,g)
    assert np.max(abs(p0-POWER))<1e-12 and np.ptp(e0)<1e-10
    t=np.linspace(0,duration,round(duration/step)+1)
    def rhs(_,y):
        return -1j*force(y.reshape(x.shape),h,p,g).ravel()
    sol=solve_ivp(rhs,(0,duration),x.ravel(),t_eval=t,method='DOP853',
                  rtol=rtol,atol=rtol*.001)
    assert sol.success
    z=sol.y.T.reshape(len(t),-1,132,4)
    for i in np.unique(np.linspace(0,len(t)-1,13,dtype=int)):
        a,b,_=budgets(z[i].reshape(x.shape),h,p,g)
        assert max(abs(a-p0))<1e-6 and max(abs(b-e0))<1e-5
    t.setflags(write=False)
    z.setflags(write=False)
    return t,z

def simulate(depth=2,phase=0.,duration=12.,g=1.,step=.05,cut=(),rtol=2e-10):
    return _run(depth,float(phase),float(duration),float(g),float(step),
                tuple(tuple(pair) for pair in cut),rtol)

if __name__=='__main__':
    from mirror20 import even
    t,z=simulate()
    for s in (0,3,13):
        a=even(z[:,s])
        print(s,lattice(2)[0][s],a[::20,1],a[:,0].max())
