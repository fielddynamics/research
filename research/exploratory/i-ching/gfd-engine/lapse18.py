"""Local weak clocks on an unforced localized background. See LAPSE18.md."""
from functools import lru_cache
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from localized17 import localized,tangent
from reference.gfd64.model import chi,contacts

@lru_cache(maxsize=4)
def _run(depth=2,mu=48.,rtol=3e-11,sites=(1,5),balanced=False,flips=(),incoherent=False):
    xyz,_,h,ij,x=localized(depth,mu)
    A,B,_=tangent(depth,mu)
    n=h.shape[0]
    signed=chi/np.sqrt(24)
    for pair in flips:
        signed[contacts[pair]]*=-1
    launches=np.zeros((n,len(sites)))
    for j,s in enumerate(sites):
        launches[132*s+64:132*s+128,j]=signed
        if balanced:
            launches[132*(s+1)+64:132*(s+1)+128,j]=-signed
            launches[:,j]/=np.sqrt(2)
            assert abs(x@launches[:,j])<1.e-13
    w=np.hstack((launches,1j*launches))
    def solve(bg):
        L,R=(B,A) if bg else (h,h)
        v=w if bg else launches
        def rhs(t,y):
            a,b=y.reshape(2,n,-1)
            return np.stack((L@b,-R@a)).ravel()
        def read(y):
            a,b=y.reshape(2,n,-1)
            return np.array([signed@(a[s*132:s*132+64,j]+1j*b[s*132:s*132+64,j])
                             for j,s in enumerate(sites*(2 if bg else 1))])
        initial=np.stack((v.real,v.imag)).ravel()
        tgrid=np.linspace(.002,1.1,550)
        sol=solve_ivp(rhs,(0,tgrid[-1]),initial,method='DOP853',rtol=rtol,
                      atol=rtol*.001,dense_output=True)
        assert sol.success
        # Angular sweeps reuse two real solutions for each site.
        angles=np.linspace(0,np.pi,13) if bg else np.zeros(1)
        def extract(t):
            y=sol.sol(t)
            def project(z):
                a=read(z)
                if not bg:
                    return a[None,:]
                c,d=np.split(a,2)
                return np.outer(np.cos(angles),c)+np.outer(np.sin(angles),d)
            z=project(y)
            obs=2*(z.conj()*project(rhs(t,y))).real, abs(z)**2
            if incoherent and bg:
                # The power of cos(theta)*c + sin(theta)*d averages
                # exactly to (|c|^2+|d|^2)/2. Average before timing.
                return tuple((q[:1]+q[6:7])/2 for q in obs)
            return obs
        scan=np.array([extract(t)[0] for t in tgrid])
        out=np.zeros((scan.shape[1],len(sites),2))
        for i,j in np.ndindex(out.shape[:2]):
            turn=np.flatnonzero(scan[:,i,j]<0)
            if not len(turn):
                raise ValueError('No first peak within the observation window')
            first=turn[0]
            assert first
            t=brentq(lambda t:extract(t)[0][i,j],*tgrid[first-1:first+1],xtol=1e-13)
            out[i,j]=[t,extract(t)[1][i,j]]
        return out
    vac=solve(False)[0]
    v=solve(True)
    if incoherent:
        return [dict(site=s,vac=vac[j,0],vacPower=vac[j,1],time=v[0,j,0],
                     power=v[0,j,1],ppm=1e6*(1-vac[j,0]/v[0,j,0]))
                for j,s in enumerate(sites)]
    rows=[dict(site=s,distance=float(np.linalg.norm(xyz[s])),vac=vac[j,0],vacPower=vac[j,1],
               time=v[0,j,0],power=v[0,j,1],rate=vac[j,0]/v[0,j,0],
               time90=v[6,j,0],power90=v[6,j,1],rate90=vac[j,0]/v[6,j,0])
          for j,s in enumerate(sites)]
    phases=[dict(theta=t,near=vac[0,0]/v[i,0,0],far=vac[1,0]/v[i,1,0])
            for i,t in enumerate(np.linspace(0,np.pi,13))]
    return dict(rows=rows,phases=phases)

def rates(depth=2,mu=48.,rtol=3e-11,sites=(1,5)):
    return _run(depth,mu,rtol,sites)['rows']

def metadata():
    return _run(2,48.,3e-11,(1,5))

def nonlinear(near,eps,flip=-1,incoherent=False):
    # Finite differences of the actual JS nonlinear trajectories, retaining
    # the carrier phase. Fit the local peak of the power of the difference.
    from memory_audit import js
    import json
    z=localized(2,48.)[-1]
    read=js("""
        const {Engine}=require('./engine')
        const z="""+json.dumps(z.tolist())+"""
        const t="""+repr(float(near['time']))+"""
        const eps="""+repr(float(eps))+"""
        const h=.0001
        const flip="""+str(flip)+"""
        const traces="""+('[0,1]' if incoherent else '[0]')+""".map(quad=>[-1,1].map(s=>{
           const e=new Engine({count:17,g:1,seed:'transfer'})
           const v=e.x.slice(64,128).map(x=>2*x/Math.sqrt(24))
           if(flip>=0)for(const j of e.pairs[flip])v[j]*=-1
           e.x.set(z)
           const w=quad?e.y:e.x
           for(let i=0;i<64;i++)w[132+64+i]+=s*eps*v[i]
           return Array.from({length:3},(_,i)=>{
               if(i)e.step(h);else for(let k=0;k<16;k++)e.step((t-h)/16)
               return [e.x,e.y].map(w=>v.reduce((a,q,j)=>a+q*w[132+j],0))
           })
        }))
        console.log(JSON.stringify(traces))
    """)
    data=np.array(read)
    p=np.sum(((data[:,1]-data[:,0])/(2*eps))**2,axis=2).mean(axis=0)
    assert p[1]>max(p[0],p[2])
    delta=.0001*(p[0]-p[2])/(2*(p[0]-2*p[1]+p[2]))
    return delta

def audit():
    data=metadata()
    near,far=data['rows']
    print('17 sites',near,far,flush=True)
    for row in data['phases']:
        assert row['near']<.99973 and .9999999<row['far']<1.
    assert abs(data['phases'][0]['near']-data['phases'][-1]['near'])<1e-11
    for dep in [3,4]:
        a,b=rates(depth=dep)
        print('Depth',dep,a,b,flush=True)
        assert abs(a['rate']-near['rate'])<1e-8
        assert a['rate']-a['rate90']>1e-5 and a['rate']<b['rate']<1
    tight,other=rates(rtol=3e-12)
    assert abs(tight['rate']-near['rate'])<1e-9
    assert abs(other['rate']-far['rate'])<1e-9
    balanced=_run(balanced=True)['rows'][0]
    print('Zero overlap control',balanced,flush=True)
    assert abs(balanced['rate']-balanced['rate90'])>8e-7
    e=nonlinear(near,1e-5)
    print('JS nonlinear peak time discrepancy',e)
    assert abs(e)<5e-7
    print('PASS local peak times, phase sensitivity, amplitude control and depth checks')

if __name__=='__main__':
    audit()
