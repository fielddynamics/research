"""Independent integration of the 134-coordinate isolated corner cell."""
import numpy as np, csv
from pathlib import Path
from scipy.integrate import solve_ivp
from classical36 import linear_cell
from transfer31 import pairs
from scipy.sparse import csr_matrix
root=Path(__file__).resolve().parent
H=csr_matrix(linear_cell())
def rhs(t,z):
    out=H@z
    r=np.linalg.norm(z[pairs],axis=1)/np.sqrt(2)
    assert max(r)<1
    out[pairs]+=z[pairs]*(r/(1-r))[:,None]
    return -1j*out

t=np.arange(32001)/400
order=np.array([0,5,1,3,2,4])
def solve(i,stop=80):
    z0=np.eye(134,dtype=complex)[i]
    sol=solve_ivp(rhs,(0,stop),z0,t_eval=t[t<=stop],method='DOP853',atol=2e-13,rtol=2e-12)
    assert sol.success
    z=sol.y.T
    q=z[:,128+order]
    rates=np.array([2*np.imag(q.conj()*(H[128+order,k:k+64]@z[:,k:k+64].T).T).sum(axis=1) for k in (0,64)]).T
    return q,rates
def test(q):
    p1=q.conj()*np.roll(q,-1,axis=1)
    p2=q.conj()*np.roll(q,-2,axis=1)
    wind=np.angle(p1).sum(axis=1)/(2*np.pi)
    side=np.stack([np.angle(p2[:,k::2]).sum(axis=1)/(2*np.pi) for k in [0,1]],axis=1)
    moment=(p1.imag+p2.imag).sum(axis=1)/np.sqrt(3)
    active=np.min(abs(q)**2,axis=1)>1e-7
    peri=active&(abs(abs(wind)-1)<1e-8)&(np.min(wind[:,None]*p1.imag,axis=1)>1e-9)
    full=peri&(np.min(wind[:,None]*p2.imag,axis=1)>1e-9)
    assert np.allclose(side[full],wind[full,None])
    return moment,peri,full,wind,side
q,rates=solve(6)
m,peri,full,w,side=test(q)
print('Intervals of simultaneous current on 12 bonds, unit winding on all three cycles')
for start,end in np.flatnonzero(np.diff(np.r_[False,full,False])).reshape(-1,2):
    print(t[start],t[end-1],round(w[start]),'A into core, B out?',np.all(rates[start:end,0]>0),np.all(rates[start:end,1]<0))
i=round(53.05*400)
print('t=53.05',m[i],rates[i],w[i],side[i],abs(q[i])**2,full.sum(),peri.sum())
assert full[i]
mirror,mir_rates=solve(7,54)
np.testing.assert_allclose(test(mirror)[0],-m[:len(mirror)],atol=1e-9)
np.testing.assert_allclose(mir_rates,rates[:len(mirror)],atol=1e-9)
print('Mirror A013 reverses the moment and preserves both chamber rates to t=54')
with (root/'trajectory.csv').open() as fp:
    rows=[r for r in csv.DictReader(fp) if r['launch']=='late']
other=np.array([[complex(float(r['re'+str(k)]),float(r['im'+str(k)])) for k in range(6)] for r in rows])
print('max difference from JS core amplitude',np.max(abs(other-q[::10])))
np.testing.assert_allclose(other,q[::10],atol=1e-8)
np.savez(root/'highres.npz',time=t,q=q,rates=rates,m=m,peri=peri,full=full,w=w,side=side)
# Independent linear control via direct spectral propagation.
ev,V=np.linalg.eigh(H.toarray())
linear=(np.exp(-1j*t[:,None]*ev)*V[6])@V[128+order].T
linear_full=test(linear)[2]
print('Linear limit, aligned samples',linear_full.sum())
for start,end in np.flatnonzero(np.diff(np.r_[False,linear_full,False])).reshape(-1,2):
    print('linear',t[start],t[end-1])
