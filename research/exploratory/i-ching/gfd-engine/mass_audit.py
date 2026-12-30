"""Reconstruct the periodic Hamiltonian from the GFD64 model and port tables.
Check the JavaScript Γ projections and curvature against dense solves and DOP853.
"""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from pathlib import Path
import subprocess,json,csv
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import csr_matrix
from scipy.integrate import solve_ivp
from reference.gfd64.model import T,full,contacts,standard
ROOT=Path(__file__).resolve().parent

def matrices(law):
    labels=lambda s:(s[0]=='B')*64+16*int(s[1])+4*int(s[2])+int(s[3])
    ports=np.zeros((4,132,132))
    with (ROOT/'interface_weights.csv').open() as f:
        for i,a,b,r,u in list(csv.reader(f))[1:]:
            ports[int(i),labels(a),labels(b)]=-int(r)/9 if law=='resolved' else -int(u)/36
    h=full()
    def H(kappa,k):
        v=np.einsum('i,ijk->jk',kappa*np.exp(1j*(T@k)),ports)
        return np.block([[h,v],[v.conj().T,h]])
    return H

def test():
    js="""const M=require('./mass')
    const e=M.periodic(),g=M.ground(e)
    console.log(JSON.stringify({u:[...g.u],E:g.E,d:[0,1,2].map(i=>M.curvature(e,g,i)),cases:M.mass.map(c=>c.run())}))"""
    res=json.loads(subprocess.check_output(['node','-e',js],cwd=ROOT))
    c=res['cases'][0]
    err=0
    for law,s in zip(('resolved','uniform'),c['series'],strict=True):
        matrix=matrices(law)
        for k,m in zip(c['x'],s['values'],strict=True):
            def bottom(q):
                return eigh(matrix(k,q),subset_by_index=(0,0),eigvals_only=True)[0]
            e0=bottom(np.zeros(3))
            ray=np.array([1.,2.,3.])/np.sqrt(14.)
            curvature=lambda v:(bottom(ray*v)-e0)/v**2
            d=(4*curvature(.005)-curvature(.01))/3
            err=max(err,abs(d-.5/m))
    assert err<5e-9
    print('PASS independent dispersion along (1,2,3), both laws and ten couplings, max |ΔD|',err)
    h=matrices('resolved')(1,np.zeros(3)).real
    e,v=eigh(h)
    u=v[:,0]
    assert abs(e[0]-res['E'])<1e-11 and abs(abs(u@res['u'])-1)<1e-12
    assert np.ptp(res['d'])<1e-11
    H=csr_matrix(h)
    pairs=np.vstack([contacts+offset for offset in [0,64,132,196]])
    assert len(np.unique(pairs))==pairs.size
    origin=np.zeros(264);origin[[128,260]]=1
    equal=np.tile(np.r_[np.ones(128),np.zeros(4)],2)
    pulse=np.tile(np.r_[np.zeros(64),standard(),np.zeros(4)],2)
    inputs=[origin-u*(u@origin),origin,equal,pulse,u]
    for case,seed in zip(res['cases'][1:],inputs,strict=True):
        y=seed.astype(complex)/np.linalg.norm(seed)
        t=case['x']
        err=0
        for g,trace in enumerate(case['series']):
            if g==0:
                pred=100*abs(u@y)**2
            else:
                def rhs(_,x):
                    b=H@x
                    r=np.sqrt(np.mean(abs(x[pairs])**2,axis=1))
                    b[pairs]+=g*x[pairs]*(r/(1-r))[:,None]
                    return -1j*b
                sol=solve_ivp(rhs,[0,t[-1]],y,t_eval=t,method='DOP853',rtol=2e-12,atol=1e-14)
                assert sol.success
                pred=100*abs(u@sol.y)**2
            err=max(err,np.max(abs(np.array(trace['values'])-pred)))
        assert err<1e-7
        rho=1/np.sqrt(2)
        vmax=8*(-np.log1p(-rho)-rho-rho**2/2)
        r=np.sqrt(np.mean(abs(y[pairs])**2,axis=1))
        energy=np.vdot(y,H@y).real+8*(-np.log1p(-r)-r-r**2/2).sum()
        upper=min(1.,(e[-1]+vmax-energy)/(e[-1]-e[0]))
        peak=max(case['series'][2]['values'])
        assert peak<=100*upper+1e-9
        print('PASS',case['stats'][0][1],'initial, g=2 sampled peak %.9g%%, energy ceiling %.5f%%, DOP853 max error %.2g percentage points'%(peak,100*upper,err))
if __name__=='__main__':
    test()
