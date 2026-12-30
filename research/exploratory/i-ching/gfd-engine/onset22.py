"""Two central square loops. Integer shortest paths and exact swap constraints."""
from fractions import Fraction
from math import factorial
import numpy as np
from scipy.sparse.linalg import expm_multiply
from reference.gfd64.model import act
from tree21 import run,seed,operator,POWER
from tree21_audit import audit as check_launch

RINGS=((1,107,20,126),(65,43,84,62))
BITS=np.array([[(w>>i)&1 for w in range(16)] for i in range(4)])
R=BITS[0]+BITS[1]-BITS[2]-BITS[3]
D=BITS[0]-BITS[1]+BITS[2]-BITS[3]
SIGN=R*D
WEIGHT=BITS.sum(axis=0)
TERMS=((1,20,6,R,Fraction(23,7290)),(107,126,5,D,Fraction(-13,2430)),
       (65,84,8,R,Fraction(-13,102060)),(43,62,7,D,Fraction(1,3402)))

def squares(h):
    def swap(p):
        m=act(p).argmax(axis=0)
        return np.r_[m,64+m]
    s,u=swap([1,0,2,3]),swap([0,1,3,2])
    a=np.flatnonzero(u==np.arange(128))
    b=np.flatnonzero(s==np.arange(128))
    M=h[:128,:128].toarray()
    edges={(int(i),int(j)) for i in a for j in b if M[i,j]}
    assert len(a)==len(b)==16
    expected=set()
    for i,j,k,l in RINGS:
        assert s[i]==k and u[j]==l
        expected.update((r,q) for r in [i,k] for q in [j,l])
    assert edges==expected and all(M[i,j]==-2 for i,j in edges)

def coefficients(depth):
    check_launch(depth)
    h,p=operator(depth)
    squares(h)
    X=(4*seed(depth,range(16))).real.astype('int64')
    M=(18*h).rint().astype('int64')
    A=abs(M)
    v=abs(X)
    # Diagonal contact force at launch is g/3 times identity on this support.
    assert np.array_equal(np.flatnonzero(v[:,0]),np.sort(p[v[p[:,0],0]>0].ravel()))
    assert np.all(v==v[:,:1])
    for n in range(9):
        for i,k,r,pattern,coef in TERMS:
            distance=7 if i==65 else r
            if n<distance:
                assert not v[[i,k]].any()
            if n==distance:
                assert v[[i,k]].min()>0
            if n<r:
                assert not (X[i]-X[k]).any()
            if n==r:
                raw=coef*4*18**n*factorial(n)
                assert raw.denominator==1
                assert np.array_equal(X[i]-X[k],int(raw)*pattern)
        if n<8:
            assert int(v.max())*int(A.sum(axis=1).max())<2**63
            v,X=A@v,M@X
    return [Fraction(4,int(POWER))*a[-1]*b[-1] for a,b in zip(TERMS[::2],TERMS[1::2])]

def circulation(x,ring):
    a,b,c,d=ring
    v=x[:,list(ring)]
    net=4*(v.conj()*np.roll(v,-1,axis=1)).imag.sum(axis=1)/POWER
    reduced=4*((x[:,a]-x[:,c]).conj()*(x[:,b]-x[:,d])).imag/POWER
    np.testing.assert_allclose(net,reduced,atol=1e-16)
    return reduced

def metadata():
    assert np.array_equal(SIGN,(BITS[0]^BITS[3])-(BITS[1]^BITS[2]))
    assert np.array_equal(abs(SIGN),WEIGHT%2)
    coefs=coefficients(2)
    assert coefs==[Fraction(-299,26572050),Fraction(-13,520812180)]
    t,z=run(words=(1,7),duration=8.25,rtol=2e-11)
    near_t,near_z=run(words=(1,7),duration=.1,rtol=2e-13)
    h,_=operator(2)
    linear=expm_multiply((-8.25j)*h,seed(2,range(16)))[:132]
    rows=[]
    for ring,coef,n in zip(RINGS,coefs,[11,15],strict=True):
        y=circulation(z[:,0],ring)
        short=circulation(near_z[:,0],ring)
        ratio=short[1]/(float(coef)*near_t[1]**n)
        coarse=short[2]/(float(coef)*near_t[2]**n)
        assert np.max(abs((4*ratio-coarse)/3-1))<1e-4
        assert np.max(abs(ratio-1))<.01
        control=circulation(linear[None],ring)[0]
        np.testing.assert_allclose(control,SIGN*control[1],atol=1e-14)
        rows.append(dict(ring=list(ring),power=n,numerator=coef.numerator,denominator=coef.denominator,
                         near=ratio.tolist(),native=y[-1].tolist(),linear=float(control[1])))
    return dict(sign=SIGN.tolist(),time=float(t[-1]),rows=rows)

def audit():
    data=metadata()
    for depth in [3,4]:
        assert coefficients(depth)==[Fraction(-299,26572050),Fraction(-13,520812180)]
    # All odd words fall into two orbits with different current envelopes.
    t,z=run(words=range(16),duration=8.25)
    for ring,row in zip(RINGS,data['rows'],strict=True):
        y=circulation(z[:,0],ring)
        expected=SIGN*np.where(WEIGHT==3,y[:,7,None],y[:,1,None])
        np.testing.assert_allclose(y,expected,atol=1e-14)
        np.testing.assert_allclose(y[-1,[1,7]],row['native'],atol=1e-10)
    return data

if __name__=='__main__':
    import json
    print(json.dumps(audit(),allow_nan=False))
    print('PASS central squares, integer coefficients, linear control and nonlinear orbits')
