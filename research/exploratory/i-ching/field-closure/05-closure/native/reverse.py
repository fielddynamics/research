"""Time-reversed experiment on all 60 complex sites of the Study 22 model.
Also checks the four omitted-label phase control via an exact projector.
"""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from scipy.integrate import solve_ivp
import cell as c

K=c.K.astype(complex)

def rhs(t,y):
    q=y[:24].reshape(12,2)
    r=np.sqrt(np.mean(abs(q)**2,axis=1))
    assert np.max(r)<1
    f=K@y
    f[:24]+=np.repeat(r/(1-r),2)*y[:24]
    return -1j*f

def evolve(y,tol):
    sol=solve_ivp(rhs,(0,13.35),y,method='DOP853',rtol=tol,atol=tol*.01)
    assert sol.success
    return sol.y[:,-1]

def measure(y):
    a=abs(c.signed@y)/24
    d=np.linalg.norm(y-.5*c.signed*np.exp(1j*np.angle(c.signed@y)))/np.sqrt(6)
    diff=(y[:24:2]-y[1:24:2])/2
    f=2*np.linalg.norm(diff)**2/6
    b=np.linalg.norm(y[24:])**2/6
    return np.array([a,d,f,b])

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions must be enabled')
    omitted=np.array(c.words)[:,3]
    F=c.chi[:,None]*(omitted[:,None]==np.arange(4))
    c.equal(c.shell@F,np.zeros_like(F))
    for j in (1,2,3):
        p=c.eye(24)[:,[c.words.index(tuple(i^j for i in w)) for w in c.words]]
        c.equal(p@F,F[:,np.arange(4)^j])
        c.equal(p@c.chi,c.chi)
    print('Omitted-face phase subspace has zero shell energy. Three translation pairings checked.')
    y=.5*c.signed.astype(complex)
    y[:24]*=np.exp(1e-4j*(omitted==0))
    print('Columns: |alpha|, relative orbit distance, difference norm share, native cell norm share')
    print('Near-orbit seed',measure(y))
    s=evolve(y,1e-13).conj()
    print('Reversed input',measure(s))
    print('Change in reversed input under refinement',np.linalg.norm(evolve(y,8e-13).conj()-s))
    assert measure(s)[0]<.017
    for tol in (8e-13,1e-13):
        end=evolve(s,tol)
        err=np.linalg.norm(end-y.conj())
        print('After time 13.35, tolerance',tol,measure(end),'return error',err)
        assert err<1e-6
