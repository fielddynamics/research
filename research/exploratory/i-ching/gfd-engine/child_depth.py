"""Exact finite-depth spectral checks using the Study 19 shared-edge law."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from collections import defaultdict
from itertools import combinations
import numpy as np
from scipy import sparse
import sympy as sp
from reference.gfd64.model import full, tiles, T


def split(tile):
    a,b,c = map(np.array,tile)
    p,q,r = a+b,b+c,c+a
    return [tuple(sorted(map(tuple,v))) for v in
            ((p,q,r),(2*a,p,r),(2*b,p,q),(2*c,q,r))]


def mesh(d):
    """d>=1, primary parent order preserved, then permanent depth-1 tile order."""
    n = 2**d
    local = tiles
    for _ in range(d-1):
        local = [t for tri in local for t in split(tri)]
    all_tiles = local+[tuple(sorted(tuple(-x for x in v) for v in tri)) for tri in local]
    edges = defaultdict(list)
    for i,tri in enumerate(all_tiles):
        for e in combinations(tri,2):
            edges[e].append(i)
    rows,cols,vals = [],[],[]
    ni=no=0
    for group in edges.values():
        for i,j in combinations(group,2):
            inner = i//(n*n)==j//(n*n)
            if inner:
                rows.extend([i,j])
                cols.extend([i,j])
                vals.extend([n,n])
                ni+=1
            else:
                no+=1
            rows.extend([i,j])
            cols.extend([j,i])
            vals.extend([-n if inner else -n*n]*2)
    sites = len(all_tiles)
    origin = (2*full()[:128,128:]).astype(int)
    for i in range(sites):
        for j in np.flatnonzero(origin[i//((n//2)**2)]):
            rows.extend([i,sites+j])
            cols.extend([sites+j,i])
            vals.extend([origin[i//((n//2)**2),j]]*2)
    Hn = sparse.csr_matrix((vals,(rows,cols)),shape=(sites+4,sites+4))
    assert ni==48*n*(n-1) and no==96*n
    return Hn,all_tiles


def rank(matrix, p=1009):
    # Nonzero minor modulo p implies a nonzero minor over the rationals.
    a=matrix.toarray()%p
    r=0
    for col in range(a.shape[1]):
        pivots=np.flatnonzero(a[r:,col])
        if not len(pivots):
            continue
        i=r+pivots[0]
        a[[r,i]]=a[[i,r]]
        ids=r+pivots[1:]
        if len(ids):
            scale=(a[ids,col]*pow(int(a[r,col]),-1,p))%p
            used=col+np.flatnonzero(a[r,col:])
            ix=np.ix_(ids,used)
            a[ix]=(a[ix]-scale[:,None]*a[r,used])%p
        r+=1
    return r


def compact(Hn,geometry):
    # In each depth-1 corner child two boundary subtiles have inner degree 2.
    # Give them opposite signs, and solve the remaining shared-edge constraints.
    cols=[]
    for i in range(128):
        idx=4*i+np.flatnonzero(Hn.diagonal()[4*i:4*i+4]==8)
        if len(idx):
            assert len(idx)==2
            x=np.zeros(516,int)
            x[idx]=[1,-1]
            cols.append(x)
    X=np.array(cols).T
    assert X.shape==(516,96)
    A=Hn@X-24*X
    K=sp.Matrix.hstack(*sp.Matrix(A[np.any(A,axis=1)]).nullspace())
    assert K.shape==(96,9)
    V=X@np.array(K,dtype=int)
    assert not np.any(Hn@V-24*V) and np.array_equal(K, np.array(K,dtype=int))
    assert not np.any(V[:512].reshape(128,4,9).sum(axis=1)) and not V[-4:].any()
    loc={tri:i for i,tri in enumerate(geometry)}
    projectors=[]
    for label in ([0,1,2,3],[1,0,2,3],[1,0,3,2],[1,2,0,3],[1,2,3,0]):
        rot=T[label].T@T
        perm=[loc[tuple(sorted(tuple(rot@pt//4) for pt in tri))] for tri in geometry]
        projectors.append(perm+list(range(512,516)))
    swap=np.r_[256:512,0:256,512:516]
    print('chamber even, odd dimensions',*[sp.Matrix(V+s*V[swap]).rank() for s in [1,-1]])
    for s in [1,-1]:
        W=V+s*V[swap]
        W=sp.Matrix.hstack(*sp.Matrix(W).columnspace())
        P=(W.T*W).inv()*W.T
        chars=[]
        for g in projectors:
            M=P*W[g,:]
            assert W*M==W[g,:]
            chars.append(M.trace())
        print('characters',s,chars)
        assert chars==([4,-2,0,1,0] if s==1 else [5,-3,1,2,-1])
    return V


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    for d in (1,2,3):
        Hn,geom=mesh(d)
        n=2**d
        if d==1:
            assert np.array_equal(Hn.toarray(),2*full())
            F=sp.Matrix(Hn.toarray())
            assert [len((F-2*e*sp.eye(132)).nullspace()) for e in (1,2,5,6)]==[1,6,6,1]
        if d==2:
            V=compact(Hn,geom)
        bounds=[Hn.shape[0]-rank(Hn-n*e*sparse.eye(Hn.shape[0],dtype=int,format='csr'))
                for e in (1,2,5,6)]
        print('depth',d,'size',Hn.shape[0],'nullity upper bounds at 1,2,5,6',bounds,flush=True)
        assert bounds=={1:[1,6,6,1],2:[0,0,0,9],3:[0,0,0,0]}[d]
