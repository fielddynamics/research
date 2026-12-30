"""Signed hexagram line changes and the hidden folded cube. See LINE_ORBITS.md."""
from itertools import product
from math import comb
from collections import Counter
import numpy as np
from scipy.sparse.csgraph import connected_components
from folded import G, H, I, J, X as chamber_faces

states = list(product(range(8),repeat=2))


def word(a,b):
    return tuple(2*((a>>k)&1)+((b>>k)&1) for k in (2,1,0))


def rotate(h):
    a,b=h
    return b,a^b


def turn(h):
    return tuple((t>>1)+4*(t&1) for t in h)


def flip(h,d,p):
    a,b=h
    return a^((d>>1)<<p),b^((d&1)<<p)


def make_register():
    X=np.zeros((64,4),int)
    tile=[]
    for i,(a,b) in enumerate(states):
        w=word(a,b)
        face=w[0]^w[1]^w[2]
        tile.append(16*face+4*w[0]+w[1])
        odd=sum(comb(r,c)%2 for r in (a,7-a) for c in (b,7-b))
        assert odd==4-len(set(w))
        if odd==1:
            flag=w+(face,)
            X[i,face]=(-1)**sum(u>v for j,u in enumerate(flag) for v in flag[j+1:])
    assert sorted(tile)==list(range(64))
    assert np.array_equal(X,chamber_faces[tile])
    return X


def moves(d):
    M=np.zeros((64,64),int)
    for j,h in enumerate(states):
        for p in range(3):
            M[states.index(flip(h,d,p)),j]=1
    assert np.array_equal(M,M.T)
    return M


def check():
    X=make_register()
    shell=np.flatnonzero(np.any(X,axis=1))
    assert np.array_equal(X.T@X,6*I)
    idx=np.arange(4)
    M={d:moves(d) for d in range(1,4)}
    T={d:I[:,idx^d] for d in M}
    steps={}
    for d in M:
        assert np.array_equal(M[d]@X,-X@T[d])
        induced=M[d][np.ix_(shell,shell)]
        assert np.all(induced.sum(0)==1)
        steps[d]=induced.argmax(0)
    L=M[1]+M[2]
    N=L+M[3]
    assert np.array_equal(M[3]@X,-M[1]@M[2]@X)
    assert np.array_equal(N@X,X@(I-J))
    polynomial=10*np.eye(64,dtype=int)+2*L-L@L
    assert np.array_equal(polynomial@X,2*X@(5*I-J))
    # G X^T maps X x to 6 G x. Clear the half in the polynomial.
    assert np.array_equal(G@X.T@polynomial,(2*H).astype(int)@G@X.T)
    assert not np.array_equal(L@X,X@(I-J))
    for graph,sizes in [(L,[12,12]), (N,[24])]:
        _,labels=connected_components(graph[np.ix_(shell,shell)])
        assert sorted(Counter(labels).values())==sizes
    print('PASS line graph: two 12-cycles, augmented graph connected on 24, exact quadratic intertwiner')
    def walk(i,path):
        for d in path:
            i=steps[d][i]
        return i
    path=(2,1,2,1)
    for i,j in enumerate(shell):
        h=states[j]
        f=int(np.argmax(abs(X[j])))
        def translate(pair):
            return pair[0]^(7*(f>>1)),pair[1]^(7*(f&1))
        out=states[shell[walk(i,path)]]
        assert out==translate(rotate(translate(h)))
        assert out==(turn(h) if X[j,f]<0 else turn(turn(h)))
        assert walk(i,path*3)==i and walk(i,path)!=i
        assert walk(i,path[::-1])==walk(i,path*2)
        # A triangular face loop exchanges two nonmissing labels, reversing sign.
        assert np.array_equal(X[shell[walk(i,(2,1,3))]],-X[j])
    print('PASS 24 square lifts, TIME rotation R, conjugate fibers, triangle orientation reversal')
    for d in M:
        b=(4*I-J+I-T[d])[:,0]
        assert np.array_equal((4*np.eye(64,dtype=int)+N+M[d])@X[:,0],X@b)
        # p(z) = b0 + b1 z^3 + b2 z^4 + b3 z^5, z=i sqrt(2).
        residual=(int(b[0]+4*b[2]),int(-2*b[1]+4*b[3]))
        assert (residual==(0,0))==(d==1)
        print('doubled XOR',d,'weights',b.tolist(),'residual in (1,i√2)',residual)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    check()
