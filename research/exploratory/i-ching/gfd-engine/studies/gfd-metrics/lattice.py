"""Extract the five-cell star and assemble the infinite-lattice Bloch family."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
import numpy as np
from pathlib import Path
from scipy.linalg import eigh
import json,subprocess
from scipy.sparse import csr_matrix
from functools import lru_cache
ROOT=Path(__file__).resolve().parent
points=dict(G=np.zeros(3),X=np.array([2.,0,0])*np.pi/4,L=np.ones(3)*np.pi/4,W=np.array([2.,1,0])*np.pi/4)
@lru_cache(None)
def star(law='resolved',kappa=1.,omega=0.):
    source="""const {Engine}=require('./engine')
    const [law,k,w]=process.argv.slice(1)
    const e=new Engine({count:5,kappa:+k,omega:+w,interface:law})
    const seeds={}
    for(const seed of ['origin','beam','opposite','pulse','transfer','tile','vortex']){
      const q=new Engine({seed})
      seeds[seed]=[[...q.x],[...q.y]]
    }
    console.log(JSON.stringify([e.cells.sites.slice(1),[...e.H.v],[...e.H.j],[...e.H.ptr],seeds]))"""
    t,v,j,p,seeds=json.loads(subprocess.check_output(['node','-e',source,law,str(kappa),str(omega)],cwd=ROOT))
    H=csr_matrix((v,j,p),shape=(660,660)).toarray()
    assert np.array_equal(H,H.T)
    return np.array(t),H[:132,:132],H[:132,132:].reshape(132,4,132).transpose(1,0,2),seeds
class Model:
    def __init__(self,law='resolved',kappa=1.,omega=0.):
        self.law,self.kappa,self.omega=law,kappa,omega
        self.t,self.h,self.m,self.seeds=star(law,kappa,omega)
    def mat(self,k,axes=()):
        phase=np.exp(1j*(self.t@k))
        for a in axes:phase*=1j*self.t[:,a]
        z=np.einsum('i,ijk->jk',phase,self.m)
        h=self.h if not axes else np.zeros_like(self.h)
        return np.block([[h,z],[z.conj().T,h]])
    def gamma(self):
        k=points['G']
        e,u=eigh(self.mat(k).real)
        if e[1]-e[0]<1e-9:raise ValueError('lowest band is degenerate')
        c=np.array([self.mat(k,[i])@u[:,0] for i in range(3)])@u
        hess=np.array([[np.vdot(u[:,0],self.mat(k,[i,j])@u[:,0]) for j in range(3)] for i in range(3)])
        hess+=2*(c[:,1:]/(e[0]-e[1:]))@c[:,1:].conj().T
        D=hess.real.trace()/6
        assert abs(hess.real-2*D*np.eye(3)).max()<2e-12
        return e[0],e[1]-e[0],D,u[:,0]
    def bottom(self,k,n=2):
        return eigh(self.mat(k),subset_by_index=(0,n-1),eigvals_only=True)
def groups(e,tol=1e-8):
    return np.split(np.arange(len(e)),np.where(np.diff(e)>tol)[0]+1)
