"""Check multiplicities, Walsh probes and suffix normalization."""
from math import factorial, prod
from fractions import Fraction
from itertools import product
import numpy as np
import cell as c

def rec(e):
    return factorial(sum(e))//prod(factorial(a) for a in e)
def check_pascal():
    for n in range(3,8):
        h=2**(n-3)
        m=8*h-1
        extremal=np.array([4*h,2*h,h,h-1])
        target=rec(extremal)
        cnt=0
        for word in product(range(4),repeat=n):
            e=[sum(1<<(n-j-1) for j,d in enumerate(word) if d==i) for i in range(4)]
            val=rec(e)
            assert val%2==1 and val<=target
            assert (val==target)==(sorted(e,reverse=True)==list(extremal))
            assert (4*sum(t*t for t in e)-m*m>=24*h*h+8*h+3)
            if val==target: cnt+=1
            if n<=4:
                r0=Fraction(factorial(2*m+1),factorial(m))*prod(Fraction(factorial(t),factorial(2*t)) for t in e)
                weights=[rec([2*t+(i==a) for i,t in enumerate(e)]) for a in range(4)]
                assert all(Fraction(v,val)==r0/(2*e[i]+1) for i,v in enumerate(weights))
                if n==3 and val==target:
                    assert [Fraction(x,sum(weights)) for x in sorted(weights,reverse=True)]==[Fraction(x,74) for x in [45,15,9,5]]
        assert cnt==24
    print('Extrema and multiplicities through depth 7, exact transition ratios at 3 and 4.')

def fourier():
    W=np.array(c.words)
    L=c.R
    V=np.column_stack([L@(c.chi*(W[:,2]==i)) for i in c.D])
    H=c.TA
    Q=V@H[:,1:]
    c.equal(H@H,4*c.eye(4))
    c.equal(Q.T@Q,32*c.eye(3))
    probes=np.array([L*H[W[:,2],a] for a in (1,2,3)])
    c.equal(np.einsum('aij,bij->ab',probes,probes),24*c.eye(3))
    rows=np.array([Q[:,j]@probes[j] for j in range(3)])
    c.equal(rows.sum(axis=0),4*c.chi)
    c.equal(rows@rows.T,32*(c.eye(3)+1))
    for d in c.D:
        perm=[c.pairs.index((i^d,j^d)) for i,j in c.pairs]
        c.equal(Q[perm],Q*H[d,1:])
    print('Walsh sector vectors, probe maps, scalar score Gram and reconstruction passed.')
    for m in range(1,7):
        n=m+3
        shell=np.zeros([4]*n,int)
        for w,sgn in zip(c.words,c.chi):
            shell[tuple(w[:3])+tuple([w[3]]*m)]=sgn
        for ax in range(n):
            shell=np.moveaxis(np.tensordot(H,shell,axes=(1,ax)),0,ax)
        Y=np.array(list(product(range(4),repeat=m)))
        tau=np.bitwise_xor.reduce(Y,axis=1)
        table=np.zeros((4,4,4,4),int)
        for w,s in zip(c.words,c.chi):
            table[w]=s
        c.equal(shell.reshape(64,-1),-16*table.reshape(64,4)[:,tau])
        W3=shell.reshape(4,4,4,-1)
        Z=np.array([W3[i,j].sum(axis=0) for i,j in c.pairs])
        c.equal(Z,16*V[:,tau])
        # Reduced density after the contact read, normalized to trace one.
        c.equal(24*Z@Z.T,np.trace(Z@Z.T)*V@V.T)
        law=np.array([13,1,1,1],dtype=int)  # rho=(13,1,1,1)/16
        p=np.prod(law[Y],axis=1)
        selector=np.array([p[tau==a].sum() for a in c.D])
        c.equal(H@selector,np.array([16**m]+[12**m]*3))
        c.equal(Z@p,16*12**m*V[:,0])
        groups=np.column_stack([Z[:,tau==a].sum(axis=1) for a in c.D])
        c.equal(groups,16*4**(m-1)*V)
        c.equal(groups@selector,16*4**(m-1)*12**m*V[:,0])
        print(f'm={m}  avg={2**(1-m)*.75**m:.8f}  normalized={.75**m:.8f}  raw sum={2**(m-1)*.75**m:.8f}')
if __name__=='__main__':
    check_pascal()
    fourier()
