"""Spherical spin-DFT control. Conventional physics, no GFD energy scale.
Use OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1. All energies in Hartree internally.
"""
from pathlib import Path
import sys, csv
import numpy as np
from scipy.linalg import eigh
from scipy.constants import physical_constants
from pyscf import gto, dft, scf, lib
sys.path.insert(0,str(Path(__file__).resolve().parents[3]/'electron-configurations'))
import promotion_rule_check as ref

EV=physical_constants['Hartree energy in eV'][0]
lib.num_threads(1)

def radial_basis(z,grid,rel):
    a=gto.M(atom=ref.SYM[z]+' 0 0 0',basis='unc-ano-rcc',spin=z%2,verbose=0)
    h=scf.RHF(a)
    if rel: h=h.sfx2c1e()
    h=h.get_hcore()
    s=a.intor_symmetric('int1e_ovlp')
    coord=np.zeros((len(grid),3));coord[:,2]=grid
    psi=a.eval_gto('GTOval_sph_deriv1',coord)
    basis=[]
    for l in range(4):
        g=2*l+1
        # Only one real spherical harmonic per l is nonzero on the z axis.
        offsets=a.ao_loc_nr()
        ix=[k for i in range(a.nbas) if a.bas_angular(i)==l
              for k in range(offsets[i],offsets[i+1],g)]
        if not ix:continue
        m=np.argmax(np.linalg.norm(psi[0,:,ix[0]:ix[0]+g],axis=0))
        ix=np.array(ix)+m
        S=s[np.ix_(ix,ix)]
        u,v=np.linalg.eigh(S)
        C=v/np.sqrt(u)
        R=psi[0][:,ix]@C*np.sqrt(4*np.pi/g)
        dR=psi[3][:,ix]@C*np.sqrt(4*np.pi/g)
        basis.append((l,C.T@h[np.ix_(ix,ix)]@C,R,dR))
    return basis

def grid(n):
    x=np.linspace(-17,5,n)
    r=np.exp(x)
    return r,r**3*(x[1]-x[0])

def solve(z,cfg,basis,r,w,xc='PBE',mix=.32):
    occ=[]
    for l,h,R,dR in basis:
        pop=np.array([cfg.get((l+1+i,l),0) for i in range(len(h))])
        occ.append(np.array([np.minimum(pop,2*l+1),np.maximum(pop-2*l-1,0)]))
        np.testing.assert_allclose(R.T@(w[:,None]*R),np.eye(len(h)),atol=2e-7)
    assert sum(o.sum() for o in occ)==sum(cfg.values())
    # Thomas-Fermi-like screened start for fixed angular occupations
    phi=np.exp(-r*z**(1/3))
    v=np.tile((z-1)*(1-phi)/r,(2,1))
    vr=np.zeros_like(v)
    previous=None
    for it in range(320):
        den=np.zeros_like(v); dr=np.zeros_like(v)
        one=0.
        for o,(l,h,R,dR) in zip(occ,basis):
            for spin in range(2):
                if not o[spin].any():continue
                F=R.T@((v[spin]*w)[:,None]*R)
                G=R.T@((vr[spin]*w)[:,None]*dR)
                _,C=eigh(h+F+G+G.T,check_finite=False)
                D=(C*o[spin])@C.T
                one+=np.sum(D*h)
                t=R@D
                den[spin]+=np.sum(R*t,axis=1)
                dr[spin]+=2*np.sum(dR*t,axis=1)
        q=den.sum(axis=0)*w
        vH=np.cumsum(q)/r+np.cumsum((q/r)[::-1])[::-1]-q/r
        rho=np.zeros((2,4,len(r)))
        rho[:,0]=np.maximum(den/(4*np.pi),1e-30)
        rho[:,3]=dr/(4*np.pi)
        if xc=='LDA,VWN':
            ex,der,*_=dft.libxc.eval_xc(xc,rho[:,0],spin=1,deriv=1)
            grad=0.
        else:
            ex,der,*_=dft.libxc.eval_xc(xc,rho,spin=1,deriv=1)
            aa,ab,bb=der[1].T
            u,d=rho[:,3]
            grad=np.array([2*aa*u+ab*d,2*bb*d+ab*u])
        energy=one+q@(.5*vH+ex)
        if previous is not None and abs(previous-energy)<1e-9 and np.linalg.norm((den-old)*w)<1e-7:
            return energy,it
        old=den;previous=energy
        v+=mix*(vH+der[0].T-v)
        vr+=mix*(grad-vr)
    raise ValueError((z,cfg,xc,energy))

def candidates(z):
    start=ref.g.fill_madelung(z)
    return [start]+[ref.clean(item[0]) for item in ref.candidates(start,False,2)]

def calc(z,n,rel,xc):
    r,w=grid(n)
    basis=radial_basis(z,r,rel)
    for i,cfg in enumerate(candidates(z)):
        for speed in (.35,.16,.08):
            try:
                E,it=solve(z,cfg,basis,r,w,xc,mix=speed)
                break
            except ValueError:
                if speed==.08:raise
        yield [z,ref.SYM[z],n,int(rel),xc,i,ref.g.config_to_string(cfg),E,it,speed]

def run():
    import argparse
    ap=argparse.ArgumentParser()
    ap.add_argument('--grid',type=int,default=1200)
    ap.add_argument('--nonrel',action='store_true')
    ap.add_argument('--lda',action='store_true')
    ap.add_argument('--z',nargs='+',type=int)
    args=ap.parse_args()
    writer=csv.writer(sys.stdout,lineterminator='\n')
    writer.writerow(['Z','symbol','grid','rel','xc','candidate','config','E_hartree','iterations','mix'])
    for z in args.z or range(1,84):
        if len(candidates(z))==1:continue
        writer.writerows(calc(z,args.grid,not args.nonrel,'LDA,VWN' if args.lda else 'PBE'))
        sys.stdout.flush()

if __name__=='__main__':run()
