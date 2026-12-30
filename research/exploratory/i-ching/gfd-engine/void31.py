"""Cube partition and the earliest read of each tile. All checks use integers or fractions."""
import json
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, prod
import numpy as np
from reference.gfd64.model import grid, T, chi, tiles, full


def det(a,b,c):
    return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3]) for i in range(3))


def geometry():
    # Independent cone sums from the actual triangular mesh. Vertices scaled by four.
    cones=[Q(abs(int(det(*tri))),6*4**3) for tri in tiles]
    assert set(cones)=={Q(1,24)}
    axial=[]
    for h in range(3):
        # The projected hull includes all four square corners.
        assert set(map(tuple,np.delete(T,h,axis=1)))==set(product((-1,1),repeat=2))
        # Front and back sheets cover the same convex shadow.
        double=sum(abs(int(det(np.eye(3,dtype=int)[h],np.subtract(b,a),np.subtract(c,a))))
                   for a,b,c in tiles)
        axial.append(Q(double,2*4**2*2))
    assert axial==[4]*3
    central=[]
    for j,tri in enumerate(tiles):
        f,c,u=grid[j]
        touches=sum(max(abs(t) for t in p)==4 and sum(map(abs,p))==4 for p in tri)
        face=all(sum(map(abs,p))==4 for p in tri)
        assert face==(f==c)
        if face:
            central.append(j)
            assert touches==int(u!=f)
    core=8*Q(1,6)
    assert 2*sum(cones[j] for j in central)==core
    chamber=sum(cones)
    occupied=2*chamber-core
    fractions=[core/8,(chamber-core)/8,(chamber-core)/8,1-occupied/8]
    assert fractions==[Q(1,6)]*3+[Q(1,2)]
    return dict(chamber=str(chamber),core=str(core),union=str(occupied),void=str(8-occupied),
                fractions=list(map(str,fractions)),axialArea=int(axial[0]))


def metadata():
    cube=geometry()
    H=full()
    M=np.rint(2*H).astype(np.int64)
    assert np.array_equal(M,2*H)
    assert np.array_equal(M[128:,:128]@M[:128,128:],32*np.eye(4))
    w=np.eye(132,dtype=np.int64)[128:]
    reach=np.abs(w)
    distance=np.zeros(128,int)
    coefficient=np.zeros(128,int)
    for d in range(1,5):
        w=w@M
        reach=reach@(M!=0).astype(np.int64)
        a=(w[:,:128]**2).sum(axis=0)
        first=(distance==0)&(reach[:,:128].sum(axis=0)>0)
        assert (a[first]>0).all() and (a[first]%4**d==0).all()
        distance[first]=d
        coefficient[first]=a[first]//4**d
    # All I Ching line pairs, using two separate tests for the Pascal shell.
    for i,(f,c,u) in enumerate(grid):
        word=[c,u,f^c^u]
        lower,upper=[sum(((j>>k)&1)*p for j,p in zip(word,[4,2,1])) for k in (1,0)]
        hits=sum(comb(a,b)%2 for a,b in product([lower,7-lower],[upper,7-upper]))
        exponents=[sum(p for j,p in zip(word,[4,2,1]) if j==l) for l in range(4)]
        weight=factorial(7)//prod(map(factorial,exponents))
        d=1 if f==c else 3 if f==u else 4 if c==u else 2
        assert (d==2)==(hits==1)==(weight==105)==bool(chi[i])
        for j in [i,i+64]:
            assert distance[j]==d and coefficient[j]==[0,1,12,48,48][d]
    for sign,rate in [(1,1),(-1,5)]:
        state=np.r_[chi,sign*chi,[0]*4]
        assert np.array_equal(M@state,2*rate*state)
    # Reconstruct the corner model's two extra read directions from triangle coordinates.
    axes=list(map(tuple,np.vstack([np.eye(3,dtype=int)*i for i in (4,-4)])))
    C=np.zeros((6,128),dtype=np.int64)
    for j in range(128):
        f,c,u=grid[j%64]
        if f==c:
            for pt in tiles[j%64]:
                if pt in axes:
                    C[(axes.index(pt)+3*(j//64))%6,j]=1
    assert C.sum()==24
    q6=np.kron(np.ones((2,2),int),np.eye(3,dtype=int)*3-1)
    assert np.array_equal(q6@q6,6*q6) and np.trace(q6)==12
    assert np.all(q6@np.column_stack((np.ones(6,int),axes))==0)
    assert np.all(M[:128,:128]%2==0)
    dark=q6@C
    assert np.all(dark@np.r_[chi,chi]==0) and np.all(dark@np.r_[chi,-chi]==0)
    for d in range(1,5):
        for j in np.where(distance==d)[0]:
            f,c,u=grid[j%64]
            extra=Q(int(dark[:,j]@dark[:,j]),36*factorial(d)**2)
            assert extra==([0,Q(1,3),Q(4,3),Q(4,27),Q(1,108)][d] if f!=c or c!=u else 0)
        dark=dark@(M[:128,:128]//2)
    counts=np.bincount(distance[:64])[1:].tolist()
    assert counts==[16,24,12,12]
    return dict(cube=cube,perChamber=counts,leadingPower=[str(Q(c,factorial(d)**2)) for d,c in enumerate([1,12,48,48],1)])


if __name__=='__main__':
    print(json.dumps(metadata(),indent=2))
