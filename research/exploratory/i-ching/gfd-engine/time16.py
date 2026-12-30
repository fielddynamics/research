"""The native clock versus six TIME sign operations. See TIME16.md."""
from fractions import Fraction
from itertools import permutations

import numpy as np
from lattice_scale import build, evolve
from line_gate import t, s, x
from memory_audit import js
from reference.gfd64.model import act, chi, full, parity

MASKS = np.array([29,30,43,46,51,53])
density = chi**2


def frames():
    """Return six unnormalized target columns in physical order, and their signs."""
    v=np.empty((64,6),int)
    v[t]=np.array([[(-1)**int(i&m).bit_count()*s[i] for m in MASKS] for i in x])
    return v,s[MASKS]


def certify():
    v,sigma=frames()
    assert np.array_equal(v.sum(1),2*chi)
    assert np.array_equal(v@sigma,4*density)
    assert np.array_equal(v.T@v,16*np.eye(6)+8*np.outer(sigma,sigma))
    assert np.all(v.T@chi==8)
    assert np.array_equal(v.T@density,16*sigma)
    # Coordinates for the six translation orbits on the Yang Hui support.
    orbits=t[MASKS[:,None]^np.array([0,7,56,63])]
    assert np.array_equal(np.sort(orbits.ravel()),np.flatnonzero(chi))
    assert not np.any(np.diff(v[orbits],axis=1))
    assert np.linalg.matrix_rank(v[orbits[:,0]])==6
    # Compare the two six-spaces, projecting first onto the XOR-address span.
    u=np.empty_like(v)
    u[t]=s[x[:,None]^np.array([10,11,17,19,25,26])]
    q=16*chi[:,None]@chi[None,:]
    def projector384(w):
        # (16I+8ss^T)^-1 = I/16 - ss^T/128
        a=w.T@w
        inv128=8*np.eye(6,dtype=int)-(a-16*np.eye(6,dtype=int))//8
        assert np.array_equal(inv128@a,128*np.eye(6))
        tmp=384*w@inv128@w.T
        assert not np.any(tmp%128)
        return tmp//128
    V,U=projector384(v),projector384(u)
    assert np.array_equal(4*V@U@V,384**2*(V+3*q))
    assert np.array_equal(V@chi,384*chi) and np.array_equal(U@chi,384*chi)
    # The stabilizer of one port forces the same one-ninth bound.
    targets=set()
    for p in permutations(range(4)):
        alt=parity(p)*act(p)@v
        assert {tuple(z) for z in alt.T}=={tuple(z) for z in v.T}
        targets.add(tuple(alt[:,0]))
    assert len(targets)==6
    for fixed in range(4):
        proj=sum(parity(p)*act(p)@v for p in permutations(range(4)) if p[fixed]==fixed)
        assert np.array_equal(proj,np.tile(2*chi[:,None],(1,6)))
    P=np.zeros((132,2),int)
    P[:64,0]=P[64:128,1]=chi
    assert np.array_equal(full()@P,P@np.array([[3,-2],[-2,3]]))
    assert chi@full()[:64,:64]@chi==72
    assert np.all(np.diag(v.T@full()[:64,:64]@v)==8)
    print('PASS six phase masks, support orbits, density, clock, energies and XOR angles')


def reads(z):
    """z[...,64] is the tile field. Power is unnormalized."""
    v,_=frames()
    overlap=z@v/np.sqrt(24)
    orbit=z[...,t[MASKS[:,None]^np.array([0,7,56,63])]].sum(-1)/2
    clock=z@chi/np.sqrt(24)
    common=z@density/np.sqrt(24)
    total=np.sum(abs(orbit)**2,axis=-1)
    detail=total-abs(clock)**2-abs(common)**2
    assert detail.min()>-1e-12
    assert np.allclose(np.sum(abs(overlap)**2,axis=-1),2*total/3+2*abs(common)**2,rtol=2.e-12,atol=1.e-28)
    return overlap,clock,common,detail


def clock_test():
    data=js("""
      const {Engine}=require('./engine')
      console.log(JSON.stringify([0,1,2].map(g=>{
        const e=new Engine({seed:'transfer',g})
        return [0,Math.PI/8,Math.PI/4,1,2].map(t=>{
          e.step(t-e.time)
          return [[...e.x],[...e.y]]
        })
      })))
    """)
    z=np.asarray(data)
    z=(z[:,:,0]+1j*z[:,:,1])[:,:,:128].reshape(3,5,2,64)
    r,c,a,d=reads(z)
    assert np.max(abs(a))<1e-12 and np.max(abs(d))<1e-12
    assert np.max(abs(r-c[...,None]/3))<1e-12
    assert np.max(abs((abs(r)**2).sum(2)/6-1/9))<1e-12
    print('JS matched fractions at t=2 for g=0,1,2',(abs(r[:,-1])**2).sum(1)/6)


def onset():
    xyz,_,h,_=build(5)
    assert np.array_equal(xyz[134],[-5,-3,-1])
    M=(36*h).tocsr()
    assert np.all(M.data==np.rint(M.data)) and np.min(np.diff(M.indptr))>0
    vals=M.data.astype(int).astype(object)
    z=np.zeros(h.shape[0],object)
    z[64:128]=chi.astype(int).astype(object)
    for k in range(1,17):
        z=np.add.reduceat(vals*z[M.indices],M.indptr[:-1])
        y=z.reshape(-1,132)[134,:128].reshape(2,64)@density
        y=[Fraction(n,2*36**k) for n in y]
        if k<15:assert y==[0,0]
        if k==15:assert y==[0,Fraction(-385024,2187)]
        if k==16:assert y[0]==Fraction(192512,243)
    print('PASS density-template amplitude first reached at orders 15 (B), 16 (A)')


def spatial():
    for depth in [5,6]:
        xyz,layers,z=evolve(depth,times=(2.,))
        z=z[0,:,:128].reshape(-1,2,64)
        v,c,a,d=reads(z)
        primary=np.square(xyz).sum(1)==35
        assert np.max(abs(a[layers<=4]))<1e-13
        assert np.min(abs(a[primary]))>1e-8
        assert np.max(abs(a[primary].sum(0)))<1e-15
        assert np.max(abs(v[layers<=1]-v[layers<=1,:,:1]))<1e-13
        assert np.max(abs(v[layers==2]-v[layers==2,:,:1]))>.006
        fp=(abs(v)**2).sum((0,1))/6
        assert np.ptp(fp)<1e-12
        print('Depth',depth,'matched fractions',fp,'clock, density and detail fractions',
              (abs(c)**2).sum()/6,(abs(a)**2).sum()/6,d.sum()/6)
        print('Amplitudes at (-5,-3,-1)',a[134])


if __name__=='__main__':
    certify()
    clock_test()
    onset()
    spatial()
