"""Vacancy experiments on the chamber-even folded cube. See FOLDED_NONLINEAR.md."""
import os
os.environ['OPENBLAS_NUM_THREADS'] = '1'
from pathlib import Path
import json
import subprocess
import numpy as np
from scipy.integrate import solve_ivp
from folded import H, G, C, B, F, P, Q, X
from reference.gfd64.model import parity, contacts

ROOT = Path(__file__).resolve().parent
R = np.zeros((36,132))
R[:32,:128] = np.kron(np.eye(32), np.ones((1,4))/2)
R[32:,128:] = np.eye(4)
pairs = np.vstack([contacts,contacts+64])


def certify():
    # Integer/dyadic identities for the short-time laws.
    assert np.array_equal(H@C,2*B+3*C-2*X)
    assert not np.any(R@G) and not np.any(R@C) and not np.any(R@H@C)
    gold = np.zeros((36,4))
    for a in range(32):
        f,c = (a%16)//4, a%4
        if f!=c:
            u,k = sorted(set(range(4))-{f,c})
            gold[a,k] = -2*parity((c,u,k,f))
            gold[a,u] = -gold[a,k]
    assert np.array_equal(R@H@H@C,gold)
    assert np.array_equal(gold.T@gold,64*Q)
    # 48 and 64 are the Gram eigenvalues of G, multiplied by 3 or 4 to clear denominators.
    assert np.array_equal(G.T@G,48*P+64*Q)
    p192 = G@(4*P+3*Q)@G.T
    assert np.array_equal(4*C.T@(192*np.eye(132)-p192)@C,192*12*Q)
    print('PASS exact integer identities for leakage and cubic parent response')


def coefficients(v,g):
    r=2*abs(v)
    assert np.max(r)<1
    w=g*r*v/(1-r)
    leak=-2j*(C@w - F@(F.T@C@w))
    np.testing.assert_allclose(np.vdot(leak,leak),12*np.linalg.norm(Q@w)**2,atol=1e-14)
    parent=np.zeros(36,complex)
    for a in range(32):
        f,c = (a%16)//4, a%4
        if f==c:
            continue
        u,k = sorted(set(range(4))-{f,c})
        d=w[k]-w[u]
        corr=g*v[c]*(v[c].conjugate()*d).real/(r[c]*(1-r[c])**2) if r[c] else 0
        parent[a]=-2j*parity((c,u,k,f))*(d+corr)/3
    assert np.linalg.norm(parent)**2 + 1e-15 >= 64*np.linalg.norm(Q@w)**2/9
    return leak,parent


DRIVER = """
const {Engine}=require('./engine'),{project}=require('./memory')
const {cases,times}=JSON.parse(require('fs').readFileSync(0,'utf8'))
const responses=cases.map(([g,x,y])=>{
  const e=new Engine({mode:'fine',count:1,g,omega:0})
  e.x.set(x);e.y.set(y);e.reference=e.measure()
  return times.map(t=>{
    if(t>0)e.step(t-e.time)
    const p=project(e)
    return [[...e.x],[...e.y],[...p.x],[...p.y]]
  })
})
console.log(JSON.stringify(responses))
"""


def test():
    # All inputs have total norm one. Coordinates are in G, not F.
    args=[('uniform',1,[1,1,1,1]), ('channel',1,[1,0,0,0]),
          ('character',1,[1,1,-1,-1]), ('TIME helix',1,[0,1,np.exp(2j*np.pi/3),np.exp(-2j*np.pi/3)]),
          ('complex',1.5,[.5+.2j,-.1-.3j,.7j,.2]), ('linear',0,[1,1j,-1,-1j])]
    v0=[np.asarray(q,dtype=complex)/np.linalg.norm(G@q) for _,_,q in args]
    starts=[G@v for v in v0]
    times=np.array([0,.001,.002,.004,.008,.016,.032,.25,.5,1,np.pi/2,2])
    cases=[[g,x.real.tolist(),x.imag.tolist()] for (_,g,_),x in zip(args,starts)]
    payload=json.dumps(dict(cases=cases,times=times.tolist()))
    results=json.loads(subprocess.check_output(['node','-e',DRIVER],cwd=ROOT,input=payload.encode()))
    print('launch        g    leak/t²   parent/t⁶  leakage(1)  parent(1)  field error')
    for (name,g,_),v,x,batch in zip(args,v0,starts,results):
        z=np.array([np.array(a)+1j*np.array(b) for a,b,_,_ in batch])
        y=np.array([np.array(a)+1j*np.array(b) for _,_,a,b in batch])
        np.testing.assert_allclose(y,z@R.T,atol=2e-14)
        leak=z-z@F@F.T
        a,b=coefficients(v,g)
        def rhs(t,h):
            r=np.linalg.norm(h[pairs],axis=1)/np.sqrt(2)
            assert max(r)<1
            dz=H@h
            dz[pairs]+=h[pairs]*(g*r/(1-r))[:,None]
            return -1j*dz
        ref=solve_ivp(rhs,(0,2),x,t_eval=times,method='DOP853',rtol=2e-13,atol=2e-15)
        assert ref.success
        err=np.linalg.norm(z-ref.y.T,axis=1).max()
        assert err<1e-10
        la,lb=np.linalg.norm(a),np.linalg.norm(b)
        if name in ('linear','uniform'):
            assert np.linalg.norm(leak)<1e-11 and np.linalg.norm(y)<1e-11
            if name=='uniform':
                freq=1+g/(np.sqrt(48)-1)
                np.testing.assert_allclose(z,np.exp(-1j*freq*times[:,None])*x,atol=1e-11,rtol=0)
        else:
            # Extrapolate each vector, preserving its complex phase.
            for data,order,target in [(leak,1,a),(y,3,b)]:
                scaled=data[1:4]/times[1:4,None]**order
                est=(8*scaled[0]-6*scaled[1]+scaled[2])/3
                assert np.linalg.norm(est-target)<5e-6*np.linalg.norm(target),(name,order,est,target)
            assert np.linalg.norm(y[-3])>1e-4
        print(f'{name:12} {g:3g} {la**2:10.6g} {lb**2:10.6g} {np.linalg.norm(leak[-3])**2:10.6g} {np.linalg.norm(y[-3])**2:10.6g} {err:10.2g}')
    print('PASS 6 launches, JS vs independent DOP853, both complex short-time coefficients')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    certify()
    test()
