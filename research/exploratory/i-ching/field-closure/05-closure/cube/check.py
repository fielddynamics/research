"""An explicit 64-to-60 comparison, exact projection tests and all 64 line patterns."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from pathlib import Path
import csv
from math import factorial, prod
from itertools import product
from collections import Counter
import numpy as np
from scipy.linalg import block_diag
import sympy as sp
import cell as c
root=Path(__file__).resolve().parent
D=c.D
X=list(product(D,repeat=3))
chi=np.zeros(64,int)
sel=lambda items:c.eye(64)[[X.index(a) for a in items]]
distinct=sel([w[:3] for w in c.words])
A=sel([(i,i,j) for i,j in c.pairs])
B=sel([(i,j,i) for i,j in c.pairs])
F=sel([(i,j,j) for i,j in c.pairs])
O=sel([(i,i,i) for i in D])
chi=distinct.T@c.chi
H=c.TA
W8=np.kron(H,np.kron(H,H))
W=W8/8.
turn=(0,3,1,2)
def perm(items,p):
    return c.eye(len(items))[:,[items.index(tuple(p[i] for i in w)) for w in items]]
def orbit_check(write=False):
    rows=[]
    turns=set()
    bits=[tuple(map(int,f'{a:03b}')) for a in range(8)]
    corners=1-2*np.array(bits)
    for parity in [0,1]:
        u=corners[np.sum(bits,axis=1)%2==parity]
        c.equal(u@u.T,4*c.eye(4)-1)
    with (root/'upstream.csv').open() as f:
        src={a['lines_bottom_up']:a for a in csv.DictReader(f)}
    for a,b in product(range(8),repeat=2):
        x,y=bits[a],bits[b]
        digit=tuple(2*i+j for i,j in zip(x,y))
        idx=X.index(digit)
        p=2*(sum(x)%2)+(sum(y)%2)
        assert p==digit[0]^digit[1]^digit[2]
        e=[sum(h for h,i in zip((4,2,1),digit) if i==k) for k in D]
        C=factorial(7)//prod(factorial(u) for u in e)
        pos=np.array(e)@c.T
        c.equal(pos,[7-2*a,7-2*b,7-2*(a^b)])
        assert (C==105)==(len(set(digit))==3)
        if C==105: assert set(digit)|{p}==set(D)
        w=lambda d:''.join(map(str,d))
        k=w(x+y)
        check=src[k]
        assert check['word']==w(digit) and int(check['multinomial'])==C
        assert int(check['chi'])==chi[idx] and int(check['W_chi'])==(W@chi)[idx]
        assert (int(check['shared_111'])==1)==(C!=105)
        assert ((a in (0,7)) or (b in (0,7)) or ((a^b) in (0,7)))==(C!=105)
        orbit=min((a,b),(b,a^b),(a^b,a))
        turns.add(orbit)
        assert tuple(turn[i] for i in digit)==tuple(2*i+(i^j) for i,j in zip(y,x))
        rows.append([w(x),w(y),check['lower'],check['upper'],w(digit),*pos,C,p if C==105 else '',chi[idx],int((W@chi)[idx]),int(C==105 and p==0)])
    assert len(src)==len(rows)==64 and len(turns)==22
    grades=Counter(max([k for k,(i,j) in enumerate(zip(bits[a],bits[b]),1) if i or j] or [0]) for a,b in turns)
    assert grades=={0:1,1:1,2:4,3:16}
    assert sum(r[-1] for r in rows)==6
    print('All 64 labels checked against the GFD concordance. Invariant orbits',dict(sorted(grades.items())))
    print('TIME parity selector (lower, upper, address, sign):')
    for r in rows:
        if r[-1]: print(r[0],r[1],r[4],int(r[-3]))
    if write:
        with (root/'atlas.csv').open('w',newline='') as f:
            out=csv.writer(f,lineterminator='\n')
            out.writerow(['lower_bits','upper_bits','lower','upper','address','8x','8y','8z','C','omitted_face','chi','W_chi','TIME_incidence'])
            out.writerows(rows)
    else:
        with (root/'atlas.csv').open() as f:
            x=list(csv.reader(f))[1:]
            assert x==[list(map(str,r)) for r in rows]
    for t in D:
        trans=perm(X,[i^t for i in D])
        mask=np.array([i^j^k==t for i,j,k in X])
        c.equal(trans@W8@chi,-16*mask*chi)
        v=c.R@(c.chi*(np.array(c.words)[:,2]==t))
        c.equal(c.M@c.R@distinct@(mask*chi),v)
    print('All four Walsh parity selectors and signs verified.')

def check_density():
    # Two unit states, represented here before division by sqrt(2).
    # The aperture vanishes, so its nonlinear force is exactly zero.
    assert c.K.shape == (60,60) and c.H.shape == (36,36)
    assert c.pairs[0] == (0,1)
    core = slice(48,56)
    for sign in (1,-1):
        state = sp.zeros(60,1)
        state[48] = 1
        state[24] = sign*sp.I
        rate = -sp.I*sp.Matrix(c.K.tolist())*state
        z, dz = state[core,:], rate[core,:]
        assert (state.H*state)[0] == 2
        assert z*z.H/2 == sp.diag(sp.Rational(1,2), *([0]*7))
        drho = (dz*z.H+z*dz.H)/2
        assert drho[0,0] == drho.trace() == -sign
    print('Identical 64 real core density coordinates, opposite core occupation rates -1 and +1.')

def check_map():
    # Every result to this point and each rank below uses integer or exact rational arithmetic.
    U=np.vstack([c.rows,c.cols])
    raw=np.vstack([distinct,A,B,U@F,H.T@O])
    rank=lambda v: sp.Matrix(v.tolist()).rank()
    assert rank(raw)==59
    dark=np.r_[np.zeros(48,int),np.ones(4,int),-np.ones(4,int),np.zeros(4,int)]
    c.equal(c.K@dark,3*dark)
    c.equal(dark@raw,np.zeros(64,int))
    read=c.eye(60)[:24]
    stack=np.zeros((0,60),int)
    ranks=[]
    for k in range(5):
        stack=np.vstack([stack,read])
        ranks.append(rank(stack))
        read=read@c.K
    assert ranks==[24,36,48,55,59]
    c.equal(stack@dark,np.zeros(stack.shape[0],int))
    print('Cumulative aperture observability ranks:',ranks)
    null=sp.Matrix.hstack(*sp.Matrix(U.tolist()).nullspace())
    ker=sp.Matrix(F.T.tolist())*null
    assert ker.rank()==5 and sp.Matrix(raw.tolist())*ker==sp.zeros(60,5)
    assert sp.Matrix(F.tolist())*sp.Matrix(W8.tolist())*ker==sp.zeros(12,5)
    assert rank(np.vstack([raw,raw@W8]))==64
    # The same generator cannot intertwine both preparations with K.
    c.equal(c.K@raw@chi,np.zeros(60,int))
    c.equal(c.K@raw@W8@chi,np.r_[np.zeros(36,int),-16*c.v,np.zeros(12,int)])
    assert sp.Matrix((A-B)@W8)*ker==sp.zeros(12,5)
    print('Common-generator obstruction: difference A minus B vanishes for W ker and not for K W chi.')
    print('One read 59, joint rank with Walsh read 64. Hidden dimensions',null.shape[1])
    def action(p):
        pair=perm(c.pairs,p)
        tip=c.eye(4)[:,p]
        trans=H.T@tip@H
        assert not np.any(trans%4)
        return block_diag(perm(c.words,p),pair,pair,tip,tip,trans//4)
    Ux=perm(X,turn)
    Uy=action(list(turn))
    Xfix=c.eye(64)+Ux+Ux@Ux
    Yfix=c.eye(60)+Uy+Uy@Uy
    assert rank(Xfix)==rank(Yfix)==22 and rank(raw@Xfix)==21
    assert rank(raw@Xfix@(64*c.eye(64)-1))==20
    assert rank(np.vstack([raw,raw@W8])@Xfix@(64*c.eye(64)-1))==21
    c.equal(Ux@W8,W8@Ux)
    c.equal(raw@F.T@c.v,0*dark)
    c.equal(Xfix@F.T@c.v,3*F.T@c.v)
    print('Proper turns: 22 fixed on both sides. Image 21, centered image 20, centered dual read 21.')
    sx=np.zeros_like(Ux)
    sy=np.zeros_like(Uy)
    for p in c.words:
        px,py=perm(X,p),action(list(p))
        c.equal(py@raw,raw@px)
        c.equal(c.K@py,py@c.K)
        sx+=px
        sy+=py
    assert rank(sx)==5 and rank(sy)==6
    print('Verified the equivariance for all 24 permutations. Scalar multiplicities 5 and 6.')
    # Normalize row/column sums by the polar factor. The positive
    # eigenvalues of UU^T are 6 once, 2 and 4 each three times.
    eig,Q=np.linalg.eigh(U@U.T)
    fn=Q[:,1:]@np.diag(eig[1:]**(-.5))@Q[:,1:].T
    J=np.vstack([distinct,A,B,fn@U@F,H.T@O/2])
    P=np.eye(64)-J.T@J
    close=lambda a,b: np.testing.assert_allclose(a,b,atol=2e-13,rtol=0)
    close(J@J.T,np.eye(60)-np.outer(dark,dark)/8)
    close(J.T@J+P@W@J.T@J@W,np.eye(64))
    # Lift the standard TetB preparation and the signed half-capacity orbit
    # into the 64-address field with zero hidden component.
    for x0,y0 in [(B.T@c.initial(0)[36:48], c.initial(0)),
                  (chi/2, c.signed/2)]:
        close(J@x0,y0)
        close(P@x0,0)
    print('64-address lifts verified for the TetB input and signed half-capacity state.')
    for p in c.words:
        close(action(list(p))@J,J@perm(X,p))
    # A nonlinear closure on the address space for the visible quotient.
    rng=np.random.default_rng(417)
    def vector(z,eta):
        pairs=z[:24].reshape(-1,2)
        m,d=(pairs[:,0]+pairs[:,1])/2,(pairs[:,0]-pairs[:,1])/2
        r=np.sqrt(abs(m)**2+eta*abs(d)**2)
        assert max(r)<1
        n=((r/(1-r))[:,None]*np.column_stack([m+eta*d,m-eta*d])).ravel()
        return c.K@z+np.r_[n,np.zeros(36)]
    for eta in (0,.5,1):
        for trial in range(10):
            x=.1*(rng.normal(size=64)+1j*rng.normal(size=64))
            z=J@x
            f=vector(z,eta)
            close(J@(J.T@f),f)
            close(vector(z+.1j*dark,eta),f+.3j*dark)
            close(P@J.T@f,0)
            close(J.T@z+P@W@J.T@(J@W@x),x)
    print('Isometry on the 59-dimensional complement, exact recovery and nonlinear lifting checks passed.')

if __name__=='__main__':
    import sys
    orbit_check('--atlas' in sys.argv)
    check_density()
    check_map()
