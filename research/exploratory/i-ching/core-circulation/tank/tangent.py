from probe import *
from scipy.integrate import solve_ivp
from scipy.sparse import csr_matrix
from pathlib import Path
L=I[:,np.r_[0:64,128:131]]
B=I[:,np.r_[64:128,131:134]]
Qp=(L+B)/np.sqrt(2)
Qm=(L-B)/np.sqrt(2)
hp=csr_matrix(Qp.T@H@Qp)
hm=csr_matrix(Qm.T@H@Qm)
assert np.linalg.norm(Qp.T@H@Qm)<1e-12
idx=pairs[:12]
def solve(r=.4,eps=5e-5,end=340,tol=1e-10):
    a=r*shell+eps*(I[6]+I[70])
    a*=r*np.sqrt(48)/np.linalg.norm(a)
    def f(t,z):
        u,d=z[:67],z[67:]
        v,w=hp@u,hm@d
        x,h=u[idx],d[idx]
        rho=np.sqrt(np.sum(abs(x)**2,axis=1,keepdims=True))/2
        assert max(rho)<1
        dr=(x.conj()*h).real.sum(axis=1,keepdims=True)/np.maximum(4*rho,1e-99)
        v[idx]+=rho*x/(1-rho)
        w[idx]+=rho*h/(1-rho)+x*dr/(1-rho)**2
        return -1j*np.r_[v,w]
    t=np.arange(end*20+1)*.05
    sol=solve_ivp(f,(0,end),np.r_[Qp.T@a,np.eye(67)[6]].astype(complex),t_eval=t,rtol=tol,atol=tol*1e-4,method='DOP853')
    assert sol.success
    y,d=sol.y[:67],sol.y[67:]
    assert np.ptp(np.linalg.norm(y,axis=0))<1e-6
    gain=np.linalg.norm(d,axis=0)
    w=np.imag(np.sum(y[64:].conj()*((np.ones((3,3))-np.eye(3))@d[64:]),axis=0))
    data=np.stack((t,gain,w,np.linalg.norm(y[64:],axis=0))).T
    for k in [0,80,120,160,200,240,280,320]:
        if k<=end:print(r,eps,k,gain[k*20],max(gain[:k*20+1]),flush=True)
    return data
if __name__=='__main__':
    for tag,params in [('nonlinear',{}),('unperturbed',dict(eps=0)),('refine',dict(tol=3e-12,end=265))]:
        np.savetxt(Path(__file__).with_name(tag+'.csv'),solve(**params),delimiter=',',header='time,gain,waistDerivative,coreNorm',comments='')
