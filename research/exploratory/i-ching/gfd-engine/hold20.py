"""Follow a three-bit message or two independent sources through cell 21."""
import sys,json
import numpy as np
from scipy.integrate import solve_ivp
from records19 import lattice,launch,force,chi,c,POWER
from itertools import combinations

T=8.
DT=.05
RECEIVER=21
def block(i):
    return slice(132*i,132*(i+1))

def prepare(depth,kind):
    if kind=='single':
        return launch(depth,range(8))
    if kind!='pair':
        raise ValueError(kind)
    z=np.zeros((lattice(depth)[2].shape[0],4),complex)
    for b,site in enumerate([6,9]):
        signs=1-2*((c[:,None]==b)*((np.arange(4)[None,:]>>b)&1))
        z[block(site)][64:128]=chi[:,None]*signs/np.sqrt(8)
    assert np.allclose(np.sum(abs(z)**2,axis=0),POWER)
    assert np.max(abs(z.reshape(-1,132,4)[:,:128].reshape(-1,4,4).sum(axis=1)))==0
    return z

def budgets(z,h,p,g=1):
    r=np.sqrt(np.mean(abs(z[p])**2,axis=1))
    assert np.max(r)<1
    barrier=4*g*np.sum(-np.log1p(-r)-r-.5*r*r,axis=0)
    power=np.sum(abs(z)**2,axis=0)
    en=np.sum((z.conj()*(h@z)).real,axis=0)+barrier
    return power,en,barrier

def integrate(z,depth,duration=T,g=1,rtol=3e-10,site=RECEIVER):
    _,_,h,p=lattice(depth)
    b=block(site)
    local=lattice(0)
    p0,e0,_=budgets(z,h,p,g)
    def rhs(t,y):
        return -1j*force(y.reshape(z.shape),h,p,g).ravel()
    t=np.linspace(0,duration,round(duration/DT)+1)
    s=solve_ivp(rhs,(0,duration),z.ravel(),t_eval=t,method='DOP853',rtol=rtol,atol=rtol*1e-3)
    assert s.success
    paths=s.y.T.reshape(len(t),*z.shape)
    q=paths[:,b].copy()
    ext=h[b].copy()
    drive=[];flow=[];power=[];energy=[];cost=[];internal=[]
    for i,x in enumerate(paths):
        if i%20==0 or i==len(t)-1:
            ps,es,_=budgets(x,h,p,g)
            assert max(abs(ps-p0))<2e-7 and max(abs(es-e0))<2e-6
        incoming=ext@x-local[2]@x[b]
        link=(x[b].conj()*incoming).sum(axis=0)
        drive.append(np.linalg.norm(incoming,axis=0))
        flow.append(2*link.imag)
        ps,es,cs=budgets(x[b],*local[2:],g)
        power.append(ps)
        internal.append(es)
        energy.append(es+link.real)
        cost.append(cs)
    a=dict(t=t,q=q,power=np.array(power),energy=np.array(energy),internal=np.array(internal),
           cost=np.array(cost),drive=np.array(drive),flow=np.array(flow))
    return paths[-1].copy(),a

def flip(z):
    # Spatial inversion moves odd site 21 to the center of an even ball.
    return np.vstack((z[64:128],z[:64],z[128:129],-z[129:]))

def decode(q):
    curves={}
    a=q[:,:128]/np.sqrt(POWER)
    for name in ['child','parent','face']:
        D=[];U=[]
        for i,j in combinations(range(q.shape[-1]),2):
            x,y=a[:,:,i],a[:,:,j]
            d2=np.sum(abs(x)**2,axis=1)[:,None]+np.sum(abs(y)**2,axis=1)[None,:]-2*abs(x.conj()@y.T)
            D.append(np.diag(d2))
            U.append(d2.min())
        curves[name]=np.sqrt(np.maximum(np.min(D,axis=0),0))
        curves[name+'Unknown']=float(np.sqrt(max(0,min(U))))
        a=a.reshape(len(a),-1,4,a.shape[-1]).sum(axis=2)/2
    return curves

def summarize(a):
    return {**decode(a['q']),**{k:v for k,v in a.items() if k!='q'}}

def report(label,a):
    d=decode(a['q'])
    print(label,'child initial/min/end/unknown',d['child'][0],min(d['child']),d['child'][-1],d['childUnknown'],
          'parent min',min(d['parent']),'power initial/last mean',a['power'][0].mean(),a['power'][-1].mean(),
          'drive start/end/max',a['drive'][0].mean(),a['drive'][-1].mean(),a['drive'].mean(axis=1).max(),flush=True)

def run(depth,kind,folder,rtol=3e-10):
    z=prepare(depth,kind)
    _,e0,_=budgets(z,*lattice(depth)[2:])
    assert np.ptp(e0)<1e-11
    print('initial energy',e0,flush=True)
    mid,write=integrate(z,depth,rtol=rtol)
    report('arrival',write)
    np.savez(folder+'/capture.npz',mid=mid,**write)
    _,free=integrate(mid,depth,rtol=rtol)
    report('connected',free)
    np.savez(folder+'/free.npz',**free)
    x=mid.copy()
    x[block(RECEIVER)]=0
    _,empty=integrate(x,depth,rtol=rtol)
    report('exterior alone',empty)
    np.savez(folder+'/empty.npz',**empty)
    x=mid.copy()
    x[:]=0
    x[block(RECEIVER)]=mid[block(RECEIVER)]
    _,held=integrate(x,depth,rtol=rtol)
    report('receiver alone',held)
    np.savez(folder+'/held.npz',**held)
    print('PASS conservation and branches',flush=True)

if __name__=='__main__':
    run(int(sys.argv[1]),sys.argv[2],sys.argv[3])
