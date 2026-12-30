"""Native one-probe versus 21-probe transmission. See COLLECTIVE_READ.md."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import json
from math import factorial
import subprocess

import numpy as np
from scipy.linalg import eigh, expm_frechet, svdvals

from mass_audit import matrices, ROOT
from reference.gfd64.model import c, u, k, chi


def frame():
    a=4*(c>>1)+2*(u>>1)+(k>>1)
    b=4*(c&1)+2*(u&1)+(k&1)
    perm=np.argsort(8*a+b)[8*b+(a^b)]
    dep=(a==0)|(b==0)|(a==b)
    common=dep.astype(int)+2*((a==0)&(b==0))
    cols=[]
    for i in range(1,64):
        orbit=[i,perm[i],perm[perm[i]]]
        if min(orbit)==i:
            x=np.zeros(64,int)
            x[orbit]=1
            x[0]=-int(dep[i])
            cols.append(x)
    d=np.array(cols).T
    assert d.shape==(64,21) and np.array_equal(d[perm],d) and not (common@d).any()
    q=np.linalg.qr(d)[0]
    assert np.linalg.norm(q@(q.T@chi)-chi)<1e-12
    return d,q


def certify(h,d):
    """Prove both transmission and its weak-coupling coefficient nonsingular at t=1."""
    # Since each n-th power in the off-diagonal block needs an odd number
    # of hops, also retain the terms with exactly one intersite hop.
    m=np.rint(36*h).astype(int)
    assert np.array_equal(m,36*h) and abs(m).sum(1).max()<=36*17
    assert np.array_equal(m[:132,:132],m[132:,132:])
    i,j=np.nonzero(m)
    v=m[i,j,None].astype(object)
    i0,j0=np.nonzero(m[132:,132:])
    v0=m[132+i0,132+j0,None].astype(object)
    i1,j1=np.nonzero(m[132:,:132])
    v1=m[132+i1,j1,None].astype(object)
    # Full powers and first derivative powers. Site 0 at zero coupling
    # follows H00 alone. All powers here use the common scale 36.
    x=np.zeros((264,21),object)
    x[64:128]=d.astype(object)
    y=x[:132].copy()
    z=np.zeros_like(y)
    N=84
    den=36**N*factorial(N)
    a=np.zeros((2,2,21,21),object)
    coeff=den
    for n in range(1,N+1):
        xu=np.zeros_like(x)
        yu=np.zeros_like(y)
        zu=np.zeros_like(z)
        np.add.at(xu,i,v*x[j])
        np.add.at(yu,i0,v0*y[j0])
        np.add.at(zu,i0,v0*z[j0])
        np.add.at(zu,i1,v1*y[j1])
        x,y,z=xu,yu,zu
        coeff//=36*n
        for l,w in enumerate((x[132:],z)):
            a[l,n%2]+=(-1)**((n+1)//2)*coeff*(d.T@w[:64])
    # Error bound on the unnormalized 21x21 blocks. Use ||D||² <= 10.
    assert abs(d.T@d).sum(1).max()==10
    assert 20*(N+1)*17**(N+1)*10**16 < factorial(N+1)
    for re,im in a:
        p=np.asarray(re/den,float)+1j*np.asarray(im/den,float)
        scale=10**8
        inv=np.linalg.inv(p)*scale
        b=np.rint(inv.real).astype(np.int64).astype(object)
        f=np.rint(inv.imag).astype(np.int64).astype(object)
        assert (abs(b)+abs(f)).sum() < 10**8*scale
        err=re@b-im@f-(den*scale)*np.eye(21,dtype=int).astype(object)
        assert 10*(abs(err)+abs(re@f+im@b)).sum()<den*scale
        print('Certified nonsingular. Smallest singular value in integer basis',svdvals(p)[-1])


def run():
    d,q=frame()
    signed=q.T@chi/np.sqrt(24)
    matrix=matrices('resolved')
    h=matrix(1,np.zeros(3)).real
    certify(h,d)
    h0=matrix(0,np.zeros(3)).real
    born=q.T@expm_frechet(-1j*h0,-1j*(h-h0),compute_expm=False)[132:196,64:128]@q
    def gains(k):
        v=svdvals(k)
        return np.array([np.linalg.norm(k@signed)**2,np.mean(v**2),np.prod(v**2)])
    lead=gains(born)
    print('Signed power, mean power, volume intensity. Leading factors',lead)
    for coupling in (1.,.25,.125,.0625,.03125):
        vals,vec=eigh(matrix(coupling,np.zeros(3)).real)
        tr=(q.T@vec[132:196]*np.exp(-1j*vals))@(vec[64:128].T@q)
        print('coupling',coupling,gains(tr))
        if coupling==1:
            expected=tr
        if coupling==.03125:
            assert np.max(abs(gains(tr/coupling)/lead-1))<.001
    # Independently evolve all 21 orthonormal columns through the JS stepper.
    script="""
    const m=require('./mass'),e=m.periodic(),q=JSON.parse(process.argv[1])
    console.log(JSON.stringify(q.map(col=>{
      e.x.fill(0);e.y.fill(0);e.x.set(col,64);e.time=0;e.step(1)
      return [[...e.x.slice(132,196)],[...e.y.slice(132,196)]]
    })))
    """
    r=json.loads(subprocess.check_output(['node','-e',script,json.dumps(q.T.tolist())],cwd=ROOT))
    x,y=np.array(r).transpose(1,2,0)
    actual=q.T@(x+1j*y)
    assert np.linalg.norm(actual-expected)<1e-11
    assert abs(gains(actual)[2]/gains(expected)[2]-1)<1e-9
    print('JS gain check',gains(actual))
    # Uniform interface leaves the two signed columns at site 0 invariant.
    l=np.zeros((264,2),int)
    l[:64,0]=l[64:128,1]=chi
    uniform=matrices('uniform')(1,np.zeros(3)).real
    assert np.allclose(uniform@l,l@np.array([[3,-2],[-2,3]]),rtol=0,atol=1e-14)
    # Conditional resolvent, independent of the finite-time propagation.
    vals,vec=eigh(h)
    a=q.T@vec[64:128]
    w=a[:,0]
    assert vals[1]-vals[0]>.6 and .2<w@w<.22 and abs(w@signed)<1e-12
    def regular(delta):
        return (a[:,1:]/(vals[1:]-vals[0]+delta))@a[:,1:].T
    r=regular(0)
    limit=np.linalg.det(r)*(w@np.linalg.solve(r,w))
    assert np.linalg.eigvalsh(r).min()>.01
    print('Pole weight and determinant residue',w@w,limit)
    for delta in (1e-3,1e-5,1e-7):
        p=regular(delta)+np.outer(w,w)/delta
        print(delta,delta*np.linalg.det(p),signed@p@signed)
    assert abs(delta*np.linalg.det(p)/limit-1)<1e-6


if __name__=='__main__':
    run()
