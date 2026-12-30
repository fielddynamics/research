"""Local probe clocks on the same evolving field that carries each record."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from records19 import lattice, launch, chi, contacts, audit

def probe(i):
    v=chi/np.sqrt(24)
    if i>=0:
        v[contacts[i]]*=-1
    return v

CLOCKS=((1,-1),(1,0),(1,3),(2,-1),(5,-1))
def clocks(word,depth=2,configs=CLOCKS,rtol=1e-10,g=1,background=None):
    _,_,h,pairs=lattice(depth)
    m=len(configs)
    v=np.array([probe(i) for s,i in configs])
    tiles=132*np.array([s for s,i in configs])[:,None]+np.arange(64)
    x=np.zeros((h.shape[0],1+2*m),complex)
    if background is not None:
        if word is not None or background.shape!=(h.shape[0],):
            raise ValueError("Supply a single matching background")
        x[:,0]=background
    elif word is not None:
        x[:,:1]=launch(depth,[word])
    for j in range(m):
        x[tiles[j]+64,1+2*j:3+2*j]=v[j,:,None]*np.array([1,1j])
    def rhs(t,y):
        z=y.reshape(x.shape)
        a=z[pairs]
        base=a[:,:,:1]
        r=np.sqrt(np.mean(abs(base)**2,axis=1))
        assert r.max()<1
        dr=(base.conj()*a[:,:,1:]).real.sum(axis=1)/(2*np.maximum(r,1e-100))
        dy=h@z
        nonlinear=a*(g*r/(1-r))[:,None,:]
        nonlinear[:,:,1:]+=g*base*(dr/(1-r)**2)[:,None,:]
        dy[pairs]+=nonlinear
        return -1j*dy.ravel()
    def amps(y):
        return np.array([v[j]@y[tiles[j],1+2*j:3+2*j] for j in range(m)])
    grid=np.arange(1,221)*.005
    sol=solve_ivp(rhs,(0,grid[-1]),x.ravel(),method='DOP853',rtol=rtol,atol=rtol*.001,dense_output=True)
    assert sol.success
    if word is not None and g==1:
        audit(sol.y[:,-1].reshape(x.shape)[:,:1],h,pairs)
    def flux(t):
        y=sol.sol(t)
        a=amps(y.reshape(x.shape))
        b=amps(rhs(t,y).reshape(x.shape))
        return np.sum((a.conj()*b).real,axis=1)
    sweep=np.array([flux(t) for t in grid])
    out=[]
    for j,(s,i) in enumerate(configs):
        n=np.flatnonzero(sweep[:,j]<0)[0]
        assert n>0
        t=brentq(lambda t:flux(t)[j],grid[n-1],grid[n],xtol=1e-13)
        amp=amps(sol.sol(t).reshape(x.shape))[j]
        out.append(dict(site=s,flip=i,t=t,power=float(np.mean(abs(amp)**2))))
    return out

def sweep():
    baseline=clocks(None)
    rows=[]
    for w in range(8):
        obs=clocks(w)
        ppm=[(1-b['t']/a['t'])*1e6 for a,b in zip(obs,baseline)]
        rows.append(dict(word=w,obs=obs,ppm=ppm))
        print(w,np.round(ppm,4),flush=True)
    return dict(vac=baseline,rows=rows)

if __name__=='__main__':
    import json
    print(json.dumps(sweep()))
