"""Two-frequency example. Run with Study 36 on PYTHONPATH."""
import numpy as np
from classical36 import linear_cell
H=linear_cell()
w,V=np.linalg.eigh(H)
cap=np.exp(2j*np.pi*np.arange(3)/3)/np.sqrt(3)
def state(target,s):
    seeds=np.r_[np.zeros(128),cap,s*cap]/np.sqrt(2)
    m=np.abs(w-target)<1.e-6
    assert m.sum()==(2 if s==1 else 3)
    u=V[:,m]@(V[:,m].T@seeds)
    u/=np.linalg.norm(u)
    freq=np.mean(w[m])
    assert np.linalg.norm(H@u-freq*u)<1.e-12
    return freq,u
a,u=state(-8.864770367299476,1)
b,v=state(-8.88274487480673,-1)
T=2*np.pi/(a-b)
def trial(t):
    y=(u[:,None]+v[:,None]*np.exp(1j*((a-b)*(t-80)-np.pi/2)))/np.sqrt(2)
    def flux(X,Y):
        return -2*np.imag(np.sum(y[X].conj()*(H[X,Y]@y[Y]),axis=0))
    A,B,O,L,U=slice(64),slice(64,128),slice(128,134),slice(131,134),slice(128,131)
    waist=flux(L,U)
    sw=np.imag(y[128:].conj()*y[[129,130,128,132,133,131]])
    return np.vstack((flux(A,O),waist,flux(O,B),flux(A,B),sw))
print('rows: A to core, waist, core to B, A bypass B, six cap currents')
m=trial(np.linspace(0,160,3201))
print('min, max along t=0..160',np.column_stack((m.min(axis=1),m.max(axis=1))))
assert np.all(m[1]>1.e-8) and np.all(m[4:]>1.e-8)
r=trial(np.arange(4096)*T/4096)
print('whole period',T,'means',r.mean(axis=1))
assert np.max(np.abs(r[:4].mean(axis=1)))<1.e-12
