"""Check nonlinear parent reductions by full-field evolution and exact controls."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import json
import subprocess
import numpy as np
from scipy.integrate import solve_ivp
from scipy.sparse import csr_matrix
from reference.gfd64.model import contacts, chi
from reduction_audit import geometry, ROOT

DRIVER = """
const R=require('./reduction')
const {cfg,x,y,times}=JSON.parse(require('fs').readFileSync(0,'utf8'))
const bank=R.contact(cfg)
const z=bank.encode({x,y}),a=bank.decode(z)
const readings=times.map((t,i)=>{
 if(i)bank.step(z,t-times[i-1])
 const p=bank.read(z)
 return [[...p.x],[...p.y]]
})
console.log(JSON.stringify({dim:bank.dimension,readings,projected:[[...a.x],[...a.y]]}))
"""

def test(count,law,port,dimension):
    h,e,*_=geometry(count,law,port)
    n=len(h)
    H=csr_matrix(h)
    pairs=np.vstack([contacts+132*c+64*j for c in range(count) for j in (0,1)])
    rng=np.random.default_rng(98+port)
    z=rng.standard_normal(n)+1j*rng.standard_normal(n)
    z[:128]+=np.r_[chi,-chi]
    z/=np.linalg.norm(z)
    t=[0,.02,.2,.7,1.5,3.]
    g=1.25
    def rhs(_,a):
        b=H@a
        r=np.sqrt(np.mean(abs(a[pairs])**2,axis=1))
        b[pairs]+=a[pairs]*(g*r/(1-r))[:,None]
        return -1j*b
    sol=solve_ivp(rhs,(0,t[-1]),z,t_eval=t,method='DOP853',rtol=2e-12,atol=1e-14)
    assert sol.success
    payload=dict(cfg=dict(count=count,interface=law,port=port,g=g),times=t,
                 x=z.real.tolist(),y=z.imag.tolist())
    report=json.loads(subprocess.check_output(['node','-e',DRIVER],cwd=ROOT,input=json.dumps(payload).encode()))
    assert report['dim']==dimension
    a,b=np.asarray(report['projected'])
    rem=z-(a+1j*b)
    assert np.linalg.norm(rem[pairs])<1e-10 and np.linalg.norm(H@rem-5*rem)<1e-10
    assert (np.linalg.norm(rem)<1e-10 if dimension==n else np.linalg.norm(rem)>.001)
    p=np.asarray(report['readings'])
    error=np.max(np.linalg.norm(sol.y.T@e-(p[:,0]+1j*p[:,1]),axis=1))
    assert error<1e-9
    print('PASS contact parent solver vs full DOP853',count,law,port,dimension,'maximum error',error)

if __name__=='__main__':
    test(1,'resolved',0,130)
    test(2,'uniform',2,260)
    test(2,'resolved',3,264)
