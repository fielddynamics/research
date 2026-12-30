"""Signed exchange clock. Run with python -B native_clock.py."""
from math import log1p, pi, sin, cos, sqrt
from pathlib import Path
import json
import subprocess

import numpy as np
from scipy.integrate import quad
from folded import H
from reference.gfd64.model import chi, contacts

def exact():
    basis=np.zeros((132,2),int)
    basis[:64,0]=chi
    basis[64:128,1]=chi
    assert np.array_equal(2*H@basis,basis@np.array([[6,-4],[-4,6]]))
    assert np.array_equal(basis.T@basis,24*np.eye(2))
    assert sorted(contacts.ravel())==list(np.flatnonzero(chi))
    assert not chi.reshape(16,4).sum(1).any()
    print("PASS signed pair cover, Hamiltonian, zero parent means")

def half_transfer(g):
    """Time between opposite extrema. 'half' means half the power period."""
    def F(r):
        return -log1p(-r)-r-r*r/2
    def inverse_speed(theta):
        a,b=sin(theta)/2,cos(theta)/2
        delta=F(.5)-F(a)-F(b)
        return .5/sqrt(1-(g*delta/(2*a*b))**2)
    return quad(inverse_speed,0,pi/2,epsabs=1e-13,epsrel=1e-13)[0]

def scan():
    # Event search sees no analytic period, phase or digit tape. A second
    # pass over the first interval integrates the observed bond quadrature.
    code=r"""
    const {Engine}=require('./engine')
    function run(cfg,h){
      const e=new Engine(cfg),N=e.reference.norm
      const [a,b,c,d]=e.scratch
      e.multiply(e.x,e.y,a,b)
      e.multiply(a,b,c,d)
      let curvature=0
      for(let j=0;j<128;j++)
        curvature+=(j<64?2:-2)*(a[j]**2-e.x[j]*c[j])/N
      function velocity(){
        e.multiply(e.x,e.y,a,b)
        let q=0
        for(let j=0;j<128;j++)
          q+=(j<64?2:-2)*(e.x[j]*b[j]-e.y[j]*a[j])/N
        return q
      }
      let drift=0
      const events=[]
      e.step(h)
      for(let k=0;k<4000&&events.length<4;k++){
        const sign=Math.sign(velocity()),t=e.time,x=e.x.slice(),y=e.y.slice()
        e.step(h)
        drift=Math.max(drift,Math.abs(e.measure().energy-e.reference.energy))
        if(sign*velocity()>0)continue
        function at(dt){ e.x.set(x);e.y.set(y);e.time=t;e.step(dt) }
        let lo=0,hi=h
        for(let i=0;i<40;i++){
          const mid=(lo+hi)/2
          at(mid)
          if(sign*velocity()>0)lo=mid;else hi=mid
        }
        at((lo+hi)/2)
        const [A,B]=e.measure().power
        events.push([e.time,(A-B)/N,e.ring(0,0,0)-e.ring(0,1,0)])
        e.step(h)
      }
      let integral=null
      if(cfg.seed==='transfer'&&!cfg.count){
        const s=new Engine(cfg),m=256
        // Composite Simpson from actual chamber coefficients, endpoints by continuity.
        let sum=2
        for(let i=1;i<m;i++){
          s.step(events[0][0]/m)
          const j=s.local.nodes.findIndex(n=>n.chi===1)
          const x=s.x[j],y=s.y[j],u=s.x[64+j],v=s.y[64+j]
          const quadrature=Math.abs(x*v-y*u)/(Math.hypot(x,y)*Math.hypot(u,v))
          sum+=(i%2?4:2)*quadrature
        }
        integral=Math.sqrt(curvature)*events[0][0]*sum/(3*m)
      }
      return {cfg,curvature,events,drift,integral}
    }
    const cfgs=[0,.25,.5,1,2].map(g=>({seed:'transfer',g}))
    cfgs.push({seed:'transfer',omega:1,g:1},{seed:'transfer',count:2},
      {seed:'transfer',count:2,interface:'uniform'},{seed:'pulse'},{seed:'tile'},{seed:'bbp'})
    console.log(JSON.stringify(cfgs.map(cfg=>run(cfg,.002))))
    """
    rows=json.loads(subprocess.check_output(['node','-e',code],cwd=Path(__file__).resolve().parent))
    for row in rows:
        cfg=row['cfg']
        events=np.array(row['events'])
        assert events.shape==(4,3)
        assert row['drift']<1e-7
        t=events[0,0]
        if cfg['seed']=='transfer' and (cfg.get('count',1)==1 or cfg.get('interface')=='uniform'):
            g=cfg.get('g',0)
            assert abs(row['curvature']-16)<1e-11
            T=half_transfer(g)
            assert max(abs(events[:,0]-np.arange(1,5)*T))<1e-8
            assert max(abs(events[:,1]-np.array([1,-1,1,-1])))<1e-8
            assert max(abs(events[:,2]))<1e-12
            if row['integral'] is not None:assert abs(row['integral']-pi)<1e-8
            print(cfg,'4T',4*T,'event error',abs(t-T),'weighted',row['integral'],'energy drift',row['drift'])
        else:
            print(cfg, 'D curvature', row['curvature'], 'first 4 extrema', events[:,0], 'D at first', events[0,1])
            if cfg['seed']=='bbp':
                assert abs(t-pi/4)<1e-10
            else:
                assert abs(t*sqrt(row['curvature'])-pi)>1e-4
    print('PASS isolated transfer quadrature and event checks, prepared clock and controls')

if __name__=='__main__':
    exact()
    scan()
