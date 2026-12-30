"""Periodic susceptibility to one-cell forcing near Γ. See GRAVITY_POLE.md."""
import json
import subprocess

import numpy as np
from scipy.linalg import eigh, solve

from reference.gfd64.model import T, act
from spectral import Lattice, ROOT, ZERO, I
from mass_audit import matrices


def inputs(law):
    script = """
    const {Engine}=require('./engine'),m=require('./mass')
    const e=m.periodic(process.argv[1]),q=m.ground(e)
    const summary=require('./gravity_pole').measure(process.argv[1])
    const seeds=['origin','tile102','transfer','whirl','reverseWhirl']
    const states=seeds.map(seed=>{
      const s=new Engine({seed})
      return [[...s.x],[...s.y]]
    })
    console.log(JSON.stringify([summary,[...q.u],seeds,states]))
    """
    summary,u,seeds,states=json.loads(subprocess.check_output(
        ['node','-e',script,law],cwd=ROOT))
    x,y=np.asarray(states).transpose(1,2,0)
    src=x+1j*y
    src/=np.linalg.norm(src,axis=0)
    assert seeds==[r['seed'] for r in summary['rows']]
    results=np.array([[r['amplitude'],r['density']] for r in summary['rows']])
    return (summary['energy'],np.array(u),summary['curvature'],seeds,
            np.vstack([src,np.zeros_like(src)]),results,summary['contrast'])


def run(law):
    e_js,u_js,d,seeds,src,results,contrast=inputs(law)
    lattice=Lattice(law)
    ref=matrices(law)
    h=lattice.mat(ZERO).real
    np.testing.assert_array_equal(h,ref(1,ZERO))
    energies,modes=eigh(h)
    e0=energies[0]
    u=modes[:,0]
    assert energies[1]-e0 > .5
    assert abs(e_js-e0)<1e-11 and abs(abs(u@u_js)-1)<1e-12

    # Explicit tetrahedral permutation generators at Γ.
    for p in ([0,2,1,3],[0,2,3,1],[1,0,2,3]):
        r=np.eye(132)
        r[:64,:64]=r[64:128,64:128]=act(p)
        r[129:,129:]=T[p].T@T/4
        perm=np.kron(np.eye(2),r)
        np.testing.assert_array_equal(perm@h@perm.T,h)
        np.testing.assert_allclose(perm@u,u,atol=1e-12)
        if p==[0,2,1,3]:
            np.testing.assert_allclose(perm@src[:,2],-src[:,2],atol=1e-13)
        if p==[0,2,3,1]:
            np.testing.assert_allclose((I+perm+perm@perm)@src[:,3:],0,atol=1e-12)

    drives=np.column_stack([src,abs(src)**2])
    residue=abs(u@drives)**2/d
    np.testing.assert_allclose(results.T.ravel(),residue,atol=1e-12,rtol=0)
    assert max(residue[2:5])<1e-24 and min(residue[5:])>1e-3
    print(law,'E0',e0,'D',d)
    for j,name in enumerate(seeds):
        print(f'{name:14s} amplitude {residue[j]:.10f} density {residue[5+j]:.10f}')
    # Signed density projection, and the two-site cancellation.
    rho_b=abs(src[:,2])**2
    rho_a=np.roll(rho_b,-64)
    if u@u_js<0:
        u=-u
    qa,qb=u@rho_a,u@rho_b
    np.testing.assert_allclose([qa,qb],[contrast['A'],contrast['B']],atol=1e-12,rtol=0)
    print('Density coefficients',qa,qb)
    for p in [.01,.1,.25,.5,.8]:
        D=2*np.sqrt(p*(1-p))
        power=(1+D*np.cos(np.arange(24)*2*np.pi/24))/2
        density=np.outer(power,rho_a)+np.outer(1-power,rho_b)
        assert abs((density@u).mean()-.5*(qa+qb))<1e-12
        assert abs((density@u).var()-(qa-qb)**2*D**2/8)<1e-14
        assert np.ptp((density+np.roll(density,132,axis=1))@u)<1e-12
    # Full directly forced solve for all columns. No band truncation.
    for ray in ([1,0,0],[1,1,1],[1,2,3]):
        direction=np.array(ray)/np.linalg.norm(ray)
        for k in [.05,.01,.002]:
            b=lattice.mat(k*direction)
            np.testing.assert_allclose(b,ref(1,k*direction),atol=1e-14)
            inv=solve(b-e0*I,drives,assume_a='her')
            scaled=(drives.conj()*inv).sum(axis=0).real*k*k
            if ray==[1,2,3]:
                print('k',k,'scaled response',np.round(scaled[:4],9))
            assert np.max(abs(scaled-residue))<.25*k*k
            assert max(scaled[2:5])<.12*k*k
        # Independent finite-difference check of isotropic leading curvature.
        energy=eigh(b,subset_by_index=[0,0],eigvals_only=True)[0]
        assert abs((energy-e0)/(k*k)-d)<1e-6
        delta=.01
        detuned=solve(b+(delta-e0)*I,drives,assume_a='her')
        # Inner response bounded by inverse detuning and loses the pole.
        norm=(drives.conj()*detuned).sum(axis=0).real
        assert min(norm)>0 and max(norm)<1/delta
        assert k*k*norm[0]<1e-4


if __name__=='__main__':
    for law in ('resolved','uniform'):
        run(law)
