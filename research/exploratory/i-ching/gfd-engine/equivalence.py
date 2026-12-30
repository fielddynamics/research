"""Direct tangent response of matched moving probes. See EQUIVALENCE.md."""
import numpy as np
from scipy.integrate import solve_ivp

from lattice_scale import build
from potential import template, local
from reference.gfd64.model import chi

# In each pair, the first index is in cell 1, the second in cell 5.
links = [(70,36),(100,6),(103,54),(71,52)]


def packet(h):
    v=template()
    p=np.zeros((h.shape[0],1+len(links)),complex)
    p[132:264,0]=v[1]
    p[660:792,0]=-1j*v[0]
    for k,(i,j) in enumerate(links,1):
        assert i in local and j in local
        assert np.isclose(h[132+i,660+j],-2/3)
        p[132+i,k]=1
        p[660+j,k]=-1j
    p/=np.sqrt(2)
    assert np.allclose((p.conj()*(h@p)).sum(0)[1:],1)
    return p


def simulate(depth=2,g=1.,step=.005,phase=0.):
    xyz,_,h,pairs=build(depth)
    p=np.exp(1j*phase)*packet(h)
    axis=np.repeat(xyz@xyz[5]/np.linalg.norm(xyz[5]),132)
    def moment(w):
        q=abs(w)**2
        return axis@q/q.sum(axis=0)
    speed=2*axis@(p.conj()*(h@p)).imag
    assert np.allclose(moment(p),3/np.sqrt(2))
    assert np.allclose(speed[1:],-2*np.sqrt(2)/3)
    assert np.isclose(speed[0],-.143858807764)
    def rhs(_,x):
        a=x.reshape(y.shape)
        f=h@a
        q=a[pairs,:n]
        z=q[:,:,0]
        r=np.sqrt((abs(z)**2).sum(axis=1)/2)
        assert r.max()<1
        f[pairs,:n]+=(g*r/(1-r))[:,None,None]*q
        # Treat the derivative at the empty pair by continuity.
        dr=(z.conj()[:,:,None]*q[:,:,1:]).real.sum(axis=1)/(2*np.where(r,r,1)[:,None])
        f[pairs,1:n]+=g*z[:,:,None]*dr[:,None,:]/(1-r[:,None,None])**2
        return -1j*f.ravel()
    n=1+p.shape[1]
    y=np.zeros((h.shape[0],2*n-1),complex)
    y[64:128,0]=chi/2
    y[:,1:n]=p
    y[:,n:]=p
    times=np.array([.5,1.])[:,None]+np.arange(-2,3)*step
    sol=solve_ivp(rhs,(0,times.max()),y.ravel(),t_eval=times.ravel(),method='DOP853',
                  rtol=5e-12,atol=1e-14,max_step=.015)
    assert sol.success
    live=sol.y.T.reshape(-1,*y.shape)
    assert np.max(abs((abs(live[:,:,0])**2).sum(axis=1)-6))<1e-9
    # Compute vacuum and source response side by side. Differentiate positions,
    # not fields, as a cross-check of the analytic JS acceleration.
    records=[]
    for k in range(len(times)):
        free=live[5*k:5*k+5,:,n:]
        assert np.max(abs((abs(free)**2).sum(axis=1)-1))<1e-9
        delta=np.array([moment(q[:,1:n])-moment(w) for q,w in zip(live[5*k:5*k+5],free)])
        acc=np.array([-1,16,-30,16,-1])@delta/(12*step**2)
        records.append(np.stack([delta[2],acc]))
    return np.stack(records)


def run():
    from memory_audit import js
    measured=js("""
      const p=require('./packet').run()
      console.log(JSON.stringify([p[10],p[20]].map(q=>[q.delta,q.acceleration])))
    """)
    a=simulate()
    assert np.max(abs(a[:,:,0]-measured))<1e-7
    assert np.max(abs(simulate(g=0)))<1e-9
    refined=simulate(step=.0025)
    assert np.max(abs(a-refined))<1e-7
    for d,m in ((2,a),(3,simulate(3)),(4,simulate(4))):
        assert np.max(abs(m[:,:,1]-m[:,:,4]))<5e-9
        assert m[0,1,2]>.015 and m[0,1,3]<-.00016
        print('Depth',d,'columns gamma, links',links,flush=True)
        print(m,flush=True)
    print('PASS vacuum, zero contact, time refinement, matched links, reflection and JS packet')


if __name__=='__main__':
    run()
