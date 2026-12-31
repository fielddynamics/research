"""Run with PYTHONPATH pointing at the Study 36 engine. No engine source changes."""
import json, subprocess, os
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix
from scipy.integrate import solve_ivp
from classical36 import q, bulk, G, R, Y, root, linear_cell
from gravity_units import alpha
out=Path(__file__).resolve().parent
js="""const e=require('./cluster35').start({depth:3}),p=require('./paths35').paths(e)[3]
console.log(JSON.stringify([Array.from(e.H.ptr),Array.from(e.H.j),Array.from(e.H.v),e.pairs,e.cells.sites,p.cells]))"""
depth=int(os.environ.get('DRAIN_DEPTH','3'))
assert depth in [3,4]
js=js.replace('depth:3','depth:'+str(depth))
ptr,j,v,pairs,sites,ring=json.loads(subprocess.check_output(['node','-e',js],cwd=root))
pairs=np.array(pairs)
n=len(sites)*134
H=csr_matrix((v,j,ptr),shape=(n,n))
assert (H-H.T).nnz==0 and len(sites)=={3:41,4:83}[depth]
np.testing.assert_allclose(H[:134,:134].toarray(),linear_cell(),atol=1e-14)
axis=np.ones(3)/np.sqrt(3)
rc=np.array(sites)[ring]
rp=rc-(rc@axis)[:,None]*axis
rn=np.roll(rp,-1,axis=0)
turns=np.arctan2(np.cross(rp,rn)@axis,(rp*rn).sum(axis=1)).sum()/(2*np.pi)
assert abs(abs(turns)-1)<1e-13
print('route',ring,'projected turns around TIME',turns,flush=True)
tidx=q.index((1,1,1))
t=G[:,tidx]
zeta=np.exp(2j*np.pi/3)
x=np.sqrt(2)*(np.eye(64)+zeta.conjugate()*R+zeta*R.T)@Y[:,bulk.index(tidx)]/3
assert np.linalg.norm(R@x-zeta*x)<1e-12
ports=[q.index(tuple(a)) for a in np.vstack([np.eye(3),1-np.eye(3)])]
fano=G[:,ports].sum(axis=1)/np.sqrt(6)
def simulate(tag,seed,delta,contact=1,T=8,rtol=3e-10):
    init=np.zeros(n,complex)
    if seed=='outer':
        for k in [2,3,4]:init[k*134:k*134+64]=.75*fano/np.sqrt(3)
    else:
        init[:64]=.75*dict(plus=x,minus=x.conj(),gate=t,
                          mixed=np.sqrt(alpha)*t+np.sqrt(1-alpha)*x)[seed]
    assert abs(np.linalg.norm(init)-.75)<1e-12
    # Use +delta P_111 on the central A register only. This is a test perturbation.
    def rhs(_,y):
        h=H@y
        h[:64]+=delta*t*(t@y[:64])
        if contact:
            u=y[pairs]
            r=np.sqrt((abs(u)**2).mean(axis=1))
            h[pairs]+=u*(r/(1-r))[:,None]
        return -1j*h
    grid=np.arange(1,50*T+1)/50
    sol=solve_ivp(rhs,(0,T),init,t_eval=grid,method='DOP853',rtol=rtol,atol=rtol*.0002)
    assert sol.success
    y=sol.y
    drift=np.max(abs(np.sum(abs(y)**2,axis=0)-.75**2))
    assert drift<1e-8
    def cell(k):return slice(k*134,(k+1)*134)
    def flux(a,b):return -2*np.imag((y[a].conj()*(H[a,b]@y[b])).sum(axis=0))
    currents=np.array([flux(cell(a),cell(b)) for a,b in zip(ring,ring[1:]+ring[:1])])
    q0=abs(t@y[:64])**2
    center=np.sum(abs(y[:134])**2,axis=0)
    inward=flux(slice(134,None),cell(0))
    lo,hi=slice(131,134),slice(128,131)
    waist=flux(lo,hi)
    cap=np.array([(y[a].conj()*y[b]).imag for a,b in [(128,129),(129,130),(130,128),(131,132),(132,133),(133,131)]])
    def sign(arr,eps):return (arr.min(axis=0)>eps)*1-(arr.max(axis=0)<-eps)*1
    cs=sign(cap,1e-8)
    directed=sign(currents,1e-10)
    # Phase winding of one registered observable, not a Wilson loop.
    amp=np.array([t@y[k*134:k*134+64] for k in ring])
    step=np.angle(amp.conj()*np.roll(amp,-1,axis=0))
    good=(abs(amp).min(axis=0)>1e-7)&(abs(step).max(axis=0)<np.pi-1e-5)
    wind=np.where(good,np.rint(step.sum(axis=0)/(2*np.pi)),np.nan)
    if seed in ['plus','minus']:
        m=1 if seed=='plus' else -1
        assert np.max(abs(np.roll(amp,-4,axis=0)-zeta**(-m)*amp))<1e-10
        assert np.all((wind[good]+m)%3==0)
    rows=np.column_stack((grid,center,q0,inward,waist,cs,currents.mean(axis=0),directed,wind,currents.T))
    np.savetxt(out/(tag+'.csv'),rows,delimiter=',',header='time,center_power,TIME_gate_power,net_inward,waist,cap_direction,ring_mean,ring_direction,TIME_winding,'+','.join('edge%d'%i for i in range(12)),comments='')
    print(tag,dict(drift=float(drift),center_mean=float(center.mean()),center_final=float(center[-1]),maxTIME=float(max(q0)),caps=int(sum(cs!=0)),maxmean=float(max(abs(currents.mean(axis=0)))),directed=int(sum(directed!=0)),valid=int(sum(good)),winds=np.unique(wind[good],return_counts=True)),flush=True)
    return rows
if __name__=='__main__':
    plus=simulate('plus','plus',0)
    minus=simulate('minus','minus',0)
    d=simulate('plus_shift','plus',-1)
    np.testing.assert_allclose(plus,d,atol=2e-9,rtol=0)
    np.testing.assert_allclose(plus[:,6],-minus[:,6],atol=2e-10,rtol=0)
    for seed in ['outer','gate','mixed']:
        for delta in [0,-1,1]:simulate(seed+str(delta),seed,delta)
    simulate('outer_linear','outer',0,0)
    simulate('outer_linear_shift','outer',-1,0)
    simulate('plus_linear','plus',0,0)
