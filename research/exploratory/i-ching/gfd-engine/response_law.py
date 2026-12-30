"""Recover local response from phases and curvature. See RESPONSE_LAW.md."""
import json
from pathlib import Path
import subprocess

import numpy as np
import sympy as sp

from reference.gfd64.model import full, chi, contacts


def algebra():
    h = full()
    assert np.array_equal(np.sort(contacts.ravel()), np.flatnonzero(chi))
    for s in [1, -1]:
        mode = np.r_[chi, s*chi, np.zeros(4)]
        assert np.array_equal(h @ mode, (3-2*s)*mode)
    m, a, g = sp.symbols('m a g', positive=True)
    x0 = m/(1-m)
    x1 = m*sp.diff(x0, m)
    assert sp.simplify(x1*(1-m)**2-m) == 0
    assert sp.simplify(x1-x0*(1+x0)) == 0

    def f(r):
        return -sp.log(1-r)-r-r**2/2
    cost = 48*g*(f(m*sp.sqrt(2*a)) + f(m*sp.sqrt(2*(1-a))))
    c2 = sp.diff(cost, a, 2).subs(a, sp.Rational(1, 2))/2
    assert sp.simplify(c2-48*m*m*g*x1) == 0


def live():
    script = r"""
    const {Engine}=require('./engine'), {trace}=require('./probe')
    const mode=require('./action').recover().profile
    function cell(m,g,s,eps){
      const e=new Engine({g,seed:'origin'})
      e.x.fill(0)
      for(let j=0;j<64;j++){
        e.x[j]=mode[j]*m*(1+eps)
        e.x[j+64]=mode[j]*m*s*(1-eps)
      }
      return e
    }
    function frequency(m,g,s){
      const e=cell(m,g,s,0),i=mode.findIndex(t=>t>0),h=.01
      e.step(h)
      return -Math.atan2(e.y[i],e.x[i])/h
    }
    function curvature(m,g,s,eps,h){
      const e=cell(m,g,s,eps)
      const signal=()=>{
        const {power,norm}=e.measure()
        return (power[0]-power[1])/norm
      }
      const start=signal()
      e.step(h)
      const a=signal()/start
      e.step(h)
      const b=signal()/start
      // Even time dependence. Five-point stencil at zero.
      return (30-32*a+2*b)/(12*h*h)
    }
    const modes=[],probes=[]
    for(const m of [.05,.2,Math.sqrt(1/8),.5,.6,.65,.75])
      for(const g of [.5,1,2])for(const s of [1,-1]){
        const phase=frequency(m,g,s)-frequency(m,0,s)
        const w=eps=>curvature(m,g,s,eps,.006)
        const curv=(4*w(.0005)-w(.001))/3
        modes.push({m,g,s,phase,curv})
      }
    for(const amplitude of [.25,.5,1])for(const quadrature of [false,true]){
      const t=trace({amplitude,quadrature,steps:4})
      probes.push(t.distance**2*t.rows.at(-1).accel/amplitude**2)
    }
    console.log(JSON.stringify({modes,probes}))
    """
    return json.loads(subprocess.check_output(['node', '-e', script],
                                               cwd=Path(__file__).resolve().parent))


def run():
    algebra()
    data = live()
    errors = []
    print('    m       x0       x1     opposite curvature (g=1)')
    for row in data['modes']:
        m, g, d = row['m'], row['g'], 4*row['s']
        x0 = row['phase']/g
        x1 = (row['curv']/d-d)/g
        drained = x0/(1+x0)
        bound = 2*x1/(1+2*x1+np.sqrt(1+4*x1))
        errors.append([abs(drained-m), abs(bound-m)])
        assert abs(row['curv']-d*(d+g*m/(1-m)**2)) < 3e-5
        if d < 0 and g == 1:
            print(f"{m:8.5f} {x0:8.5f} {x1:8.5f} {row['curv']:12.6f}")
    print('Maximum inversion errors over 42 trials', np.max(errors, axis=0))
    assert np.max(errors, axis=0)[0] < 1e-10 and np.max(errors) < 1e-6
    probe = np.array(data['probes']).reshape(3, 2)
    print('G trial, powers 1/16, 1/4 and 1, in phase and in quadrature')
    print(probe)
    assert np.all(probe[:, 0] < 0) and np.all(probe[:, 1] > 0)
    assert np.all(np.abs(probe[0]) > 3*np.abs(probe[-1]))


if __name__ == '__main__':
    run()
