"""Finite-contact signed transfer. See RECTIFY.md."""
import json
import subprocess

import numpy as np
from scipy.integrate import solve_ivp, quad, simpson
from scipy.linalg import eigh, block_diag

from mass_audit import ROOT, matrices
from reference.gfd64.model import chi, contacts

X = block_diag(*([np.array(chi, int)[:, None]]*2))
X = np.pad(X, ((0, 4), (0, 0)))
X = block_diag(X, X)
pairs = np.vstack([contacts + o for o in (0, 64, 132, 196)])
sig_columns = X**2


def F(x):
    return -np.log1p(-x)-x-x*x/2


def isolated(g, sigma):
    # First transfer from the conserved scalar speed, no imposed period.
    def sample(t, which):
        r, s = .5*np.sin(t), .5*np.cos(t)
        delta = F(.5)-F(r)-F(s)
        weight = 1/np.sqrt(4-(g*delta/(r*s))**2)
        shift = g*(sigma[0]*r/(1-r)+sigma[1]*s/(1-s))
        cost = 48*g*(F(r)+F(s)-2*F(np.sqrt(1/8)))
        return weight*(1,shift,cost)[which]
    T, acc, excess = [quad(sample, 0, np.pi/2, args=(i,), epsabs=1e-12)[0]
                      for i in range(3)]
    return T, acc/T, excess/T


def live():
    js = """
    const M=require('./mass'),A=require('./action'),{Engine}=require('./engine')
    const read=(law,isolated)=>{
      const lattice=M.periodic(law,1,1),{u}=M.ground(lattice)
      const e=isolated?new Engine({g:1,seed:'transfer'}):lattice
      if(!isolated){
        e.x.fill(0);e.x.set(new Engine({seed:'transfer'}).x)
      }
      const n=isolated?512:128,end=isolated?A.trip(1,32).end:4
      const rows=[]
      for(let k=0;k<=n;k++){
        const m=e.measure()
        let a=0,b=0,d=0,c=0
        for(const [i,j] of e.pairs){
          const v=Math.hypot(e.x[i],e.y[i],e.x[j],e.y[j])/Math.SQRT2
          const f=v/(1-v)
          for(const l of [i,j]){
            a+=u[l]*e.x[l]*f;b+=u[l]*e.y[l]*f
            d+=u[l]**2*f
          }
          c+=4*(-Math.log1p(-v)-v-v*v/2)
        }
        rows.push([e.time,d,c,Math.hypot(a,b),m.signed,m.energy])
        if(k<n)e.step(end/n)
      }
      return rows
    }
    console.log(JSON.stringify([read('resolved',true),read('resolved',false),read('uniform',false)]))
    """
    return [np.array(rows) for rows in json.loads(subprocess.check_output(
        ['node', '-e', js], cwd=ROOT))]


def check(law, data, single):
    h=matrices(law)(1,np.zeros(3)).real
    assert np.array_equal(36*h,np.rint(36*h))
    a=np.rint(36*h).astype(np.int64)
    b=np.diag([3,3,3,3])*36
    b[0,1]=b[1,0]=b[2,3]=b[3,2]=-72
    if law=='resolved':
        b[0,3]=b[3,0]=24
    assert np.array_equal(a@X,X@b)
    assert np.array_equal(X.T@X,24*np.eye(4))
    assert not np.any(X[pairs].sum(axis=1))
    assert np.array_equal(np.sort(pairs.ravel()),np.flatnonzero(sig_columns.sum(axis=1)))
    vals,vecs=eigh(h)
    u=vecs[:,0]
    assert vals[1]-vals[0]>.5
    assert np.max(abs(u[pairs[:,0]]-u[pairs[:,1]]))<1e-13
    sigma=u**2 @ sig_columns
    if law=='resolved':
        T,shift,cost=isolated(1,sigma)
        print('Isolated half period, mean shift, excess cost',T,shift,cost)
        np.testing.assert_allclose(
            [single[-1,0]/2,*simpson(single[:,1:3],axis=0)/512-[0,96*F(np.sqrt(1/8))]],
            [T,shift,cost],atol=2e-9,rtol=0)
        assert single[:,3].max()<1e-12
    def rhs(t,z):
        r=abs(z)
        return -1j*((b/36)@z + r/(1-r)*z)
    t=data[:,0]
    sol=solve_ivp(rhs,(0,t[-1]),[0j,.5,0,0],t_eval=t,method='DOP853',
                  rtol=1e-12,atol=2e-14,max_step=.015)
    assert sol.success
    radii=abs(sol.y)
    d=sigma@(radii/(1-radii))
    cost=48*F(radii).sum(axis=0)
    assert d.min()>=min(sigma)-1e-12 and d.max()<=np.linalg.norm(sigma)+1e-12
    np.testing.assert_allclose(data[:,1],d,rtol=0,atol=1e-9)
    np.testing.assert_allclose(data[:,2],cost,rtol=0,atol=1e-8)
    assert data[:,3].max()<1e-12
    assert np.max(abs(data[:,4]-6))<1e-9
    assert np.ptp(data[:,5])/data[0,5]<3e-9
    print(law,'sigma',sigma,'min/max sampled tangent shift',min(d),max(d),
          'force projection max',data[:,3].max())


if __name__=='__main__':
    iso,res,uniform=live()
    check('resolved',res,iso)
    check('uniform',uniform,iso)
