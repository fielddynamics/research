"""Which shifted Yang Hui patterns appear on a native open lattice? See CHANGE_TEST.md."""
from fractions import Fraction
from itertools import permutations
import numpy as np

from line_gate import s, t, x
from reference.gfd64.model import T, chi, act, parity
from lattice_scale import build, evolve


def patterns():
    z = np.zeros((64,64),dtype=int)
    z[t,:] = s[x[:,None]^x[None,:]]
    m = np.array([10,11,17,19,25,26])
    v = z[:,m]
    a = s[m].astype(int)
    assert np.array_equal(v.T@v,16*np.eye(6,dtype=int)+8*np.outer(a,a))
    assert np.array_equal(v.sum(axis=1),2*chi)
    w = v@a
    assert w@w==384 and not w@chi
    for i in range(6):
        same = np.flatnonzero((z==v[:,i,None]).all(axis=0))
        assert len(same)==4 and np.all(s[same]==a[i])
        print('Identical launches',same,'sign',a[i])
    assert np.count_nonzero(s)==24
    # Check all masks as operators, including their degeneracy on this input.
    for m0 in x:
        assert np.array_equal(z[:,m0],z[:,0][t[np.argsort(t)^m0]])
    group=[]
    for p in permutations(range(4)):
        P=act(p)
        assert np.array_equal(P@w,w)
        moved=parity(p)*P@v
        assert all(np.any(np.all(v==q[:,None],axis=0)) for q in moved.T)
        group.append((list(p),moved))
    assert len({tuple(g[:,0]) for _,g in group})==6
    return v,w,group


def obstruction(xyz,layers,group):
    code=(xyz@T.T+(layers%2)[:,None])//4
    assert np.array_equal(code@T,xyz)
    assert np.array_equal(code.sum(axis=1),layers%2)
    free=[]
    for i,c in enumerate(code):
        if layers[i]>5: continue
        stabilizer=[q for p,q in group if np.array_equal(c[p],c)]
        v=sum(stabilizer)
        if len(stabilizer)==1:
            assert layers[i]==5 and sorted(c)==[-2,0,1,2]
            free.append(i)
        else:
            den=24*len(stabilizer)**2
            assert np.all(3*(v*v).sum(axis=0)<=den)
            if layers[i]<2:
                assert np.array_equal(3*v,len(stabilizer)*np.tile(chi[:,None],(1,6)))
    assert len(free)==24 and 134 in free
    assert np.array_equal(xyz[134],[-5,-3,-1])
    return np.array(free)


def exact(h,w):
    # Arbitrary-precision integer products. Every compressed row has an entry.
    M=(36*h).tocsr()
    assert np.all(M.data==np.rint(M.data)) and np.min(np.diff(M.indptr))>0
    vals=M.data.astype(int).astype(object)
    z=np.zeros(h.shape[0],object)
    z[64:128]=chi.astype(int).astype(object)
    for k in range(1,17):
        z=np.add.reduceat(vals*z[M.indices],M.indptr[:-1])
        v=z.reshape(-1,132)[134]
        if k<15: assert not np.any(v)
        if k==15:
            assert not v[128]
            assert [Fraction(n,36**15) for n in v[:128].reshape(2,64)@w]==[
                Fraction(385024,2187),Fraction(-962560,2187)]
        if k==16:
            assert Fraction(v[128],36**16)==Fraction(96256,729)


def run():
    v,w,group=patterns()
    for depth in (5,6,7):
        xyz,layers,h,_=build(depth)
        free=obstruction(xyz,layers,group)
        exact(h,w)
    print('Powers 1 to 16 verified exactly at depths 5, 6, 7')
    for depth in (5,6):
        xyz,layers,z=evolve(depth,times=(2.,))
        local=z[0,:,:128].reshape(len(layers),2,64)
        overlap=local@v/np.sqrt(24)
        q=(abs(overlap)**2).sum(axis=(0,1))/6
        assert np.ptp(q)<1e-13
        invariant=local@w/np.sqrt(384)
        scalar=z[0,:,128]
        assert np.max(abs(invariant[layers<=4]))<1e-13
        assert np.max(abs(scalar[layers<=4]))<1e-13
        assert np.min(abs(invariant[free]))>1e-9
        assert np.max(abs(abs(scalar[free])-5.330525e-9))<1e-14
        assert abs(scalar[free].sum())<1e-17
        assert np.max(abs(invariant[free].sum(axis=0)))<1e-17
        assert np.max(abs(overlap[layers<=1]-overlap[layers<=1,:,:1]))<1e-13
        assert np.max(abs(overlap[layers==2]-overlap[layers==2,:,:1]))>1e-4
        print('Depth',depth,'scalar at (-5,-3,-1)',scalar[134],abs(scalar[134]),
              'invariant overlaps',invariant[134],'global template fractions',q)


if __name__=='__main__':
    run()
