"""Spectra seen by the marked cell of actual GFD port clusters."""
import os
os.environ['OPENBLAS_NUM_THREADS'] = os.environ['OMP_NUM_THREADS'] = '1'
from pathlib import Path
import subprocess
import json
import numpy as np
from scipy import sparse, linalg
import sympy as sp
from functools import lru_cache
from reference.gfd64.model import chi, f, c, u

ROOT = Path(__file__).resolve().parent


def native(count, routing, kappa=1):
    script="""
    const {Engine}=require('./engine')
    const e=new Engine(JSON.parse(process.argv[1]))
    const {ptr,j,v}=e.H
    console.log(JSON.stringify([[...v],[...j],[...ptr]]))
    """
    data=json.loads(subprocess.check_output(['node','-e',script,
        json.dumps(dict(count=count,interface=routing,kappa=kappa))],cwd=ROOT))
    h = sparse.csr_matrix(tuple(data), shape=(132*count,132*count))
    assert (h-h.T).nnz==0
    return h


def seeds(count):
    base=f==c
    delta=f^u
    p=[base*(1-2*(delta==0)),base*(1+2*(delta==0)),
       base*np.array([0,1,-1,0])[delta], base*np.array([0,1,1,-2])[delta],chi]
    x=np.array([np.r_[z,-z,np.zeros(132*count-128)] for z in p]).T
    x/=np.linalg.norm(x,axis=0)
    return x


def integral(h):
    out=(36*h).tocsr()
    assert np.array_equal(np.rint(out.data),out.data)
    return out.astype(np.int64)


def nullity_bound(h,energy,prime=1000003):
    """Leaf-first sparse elimination. Nonzero minors prove rational rank lower bounds."""
    a=(h-36*energy*sparse.eye(h.shape[0],dtype=int)).tocsr()
    pivots={}
    for i in reversed(range(a.shape[0])):
        rows=slice(a.indptr[i],a.indptr[i+1])
        v=dict(zip(a.indices[rows].tolist(),a.data[rows].tolist()))
        while v:
            j=max(v)
            scale=v.pop(j)%prime
            if not scale:
                continue
            if j not in pivots:
                inv=pow(scale,-1,prime)
                pivots[j]={k:(inv*x)%prime for k,x in v.items() if x%prime}
                break
            for k,x in pivots[j].items():
                v[k]=(v.get(k,0)-scale*x)%prime
    return a.shape[0]-len(pivots)


@lru_cache(None)
def eigenspace(energy):
    a=sp.Matrix(integral(native(1,'resolved')).toarray())
    basis=sp.Matrix.hstack(*(a-36*energy*sp.eye(132)).nullspace())
    assert basis.cols==(1 if energy==6 else 6)
    return basis


def localized(h,energy):
    """Independent exact modes on disjoint cells, through their neighbor kernels."""
    n=h.shape[0]//132
    V=eigenspace(energy)
    result=[]
    for i in range(n):
        other=h[:,132*i:132*(i+1)].tolil()
        other[132*i:132*(i+1)]=0
        other=other.tocsr()
        rows=np.flatnonzero(np.diff(other.indptr))
        if len(rows):
            null=(sp.Matrix(other[rows].toarray())*V).nullspace()
            if i==0 and energy==2 and null:
                # The radial eigenvector at E=2 is orthogonal to all these remnants.
                p=(f==c)*(1+2*(f==u))
                b=sp.Matrix(np.r_[p,-p,[0]*4])
                assert (b.T*V*sp.Matrix.hstack(*null)).is_zero_matrix
            result.append(len(null))
        else:
            result.append(V.cols)
    return result


def rotation(h,n):
    """Simultaneous cycle of axes and the three nonzero tip labels."""
    sites=json.loads(subprocess.check_output(['node','-e',
        f"console.log(JSON.stringify(require('./engine').cluster({n}).sites))"],cwd=ROOT))
    r=np.array([0,2,3,1])
    tile=16*r[f]+4*r[c]+r[u]
    order=np.r_[tile,64+tile,128+r]
    perm=np.concatenate([132*sites.index([z,x,y])+order for x,y,z in sites])
    assert (h[perm,:][:,perm]-h).nnz==0
    seeds0=seeds(n)
    assert np.array_equal(seeds0[perm][:,[0,1,4]],seeds0[:,[0,1,4]])
    assert np.allclose((seeds0+seeds0[perm]+seeds0[perm[perm]])[:,2:4],0)


def bands(h,n):
    e,V=linalg.eigh(h.toarray()/36,driver='evd')
    p=seeds(n)
    groups=np.split(np.arange(len(e)),np.where(np.diff(e)>1e-8)[0]+1)
    def report(j):
        a=groups[j]
        return f'{e[a[0]]:.8f} x{len(a)} ({weights[j]:.7g})'
    distance=np.array([abs(e[g[0]]-6) for g in groups])
    result=[]
    for label,x in [('B',p[:,0:1]),('T',p[:,2:4]),('S',p[:,4:5])]:
        coeff=V.T@x
        weights=np.array([np.linalg.norm(coeff[g])**2/x.shape[1] for g in groups])
        assert abs(weights.sum()-1)<1e-12
        if label=='T':
            assert np.max(abs(coeff.T@(e[:,None]*coeff)-5*np.eye(2)))<1e-11
        visible=np.flatnonzero(weights>1e-10)
        result.append((label,report(distance.argmin()),report(visible[distance[visible].argmin()]),
                       report(weights.argmax())))
    for name,near,seen,main in result:
        print(f'  {name} nearest {near}, nearest visible {seen}, strongest {main}',flush=True)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    for n in (1,2,5,17):
        for routing in (['uniform','resolved'] if n>1 else ['resolved']):
            h=integral(native(n,routing))
            rotation(h,n)
            for energy in (2,5,6):
                bounds=nullity_bound(h,energy)
                lower=localized(h,energy)
                print(n,routing,energy,bounds,lower,flush=True)
                assert bounds==sum(lower)
            bands(h,n)
