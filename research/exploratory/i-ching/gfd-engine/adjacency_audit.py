"""Power-based adjacency test in asymmetric chains and single address launches."""
from collections import Counter
from itertools import permutations
from math import comb, factorial
from fractions import Fraction
import numpy as np
from core_chain import pair_blocks,chain
from octal_traffic import table,plus,word
from reference.gfd64.model import chi,index

C=np.array(table(plus),int)
D=np.array([[-1,1,0,0,1,-1,0,0],[0,0,-1,1,0,0,1,-1]])
assert np.array_equal(D[1],C[3])
b=np.array([0,4,0,0,-2,-1,-1,0])
target=22*C-np.outer(b,b@C)
def bins(p=(0,1,2,3)):
    m=np.zeros((8,64),int)
    for a in range(8):
        for y in range(8):
            i,j,k=word(a,y)
            m[(y-a)%8,index[p[i^j^k],p[i],p[j]]]=1
    assert (m.sum(axis=0)==1).all()
    # Row H_{p(site),site} takes the source orientation to new labels.
    return m

def edges36(h):
    a=36*h.tocoo()
    assert np.max(abs(a.data-np.rint(a.data)))<1e-14
    return list(zip(a.row.tolist(),a.col.tolist(),np.rint(a.data).astype(int).tolist()))

def moments(h,z,n=16):
    edges=edges36(h)
    cols=[np.array(z.tolist(),dtype=object)]
    for _ in range(n):
        v=[0]*len(z)
        w=cols[-1]
        for i,j,weight in edges:
            v[i]+=weight*w[j]
        cols.append(np.array(v,dtype=object))
    powers=[]
    for degree in range(0,n+1,2):
        q=sum((-1)**(degree//2+j)*comb(degree,j)*cols[j]*cols[degree-j] for j in range(degree+1))
        powers.append(q.reshape(-1,132)[:,:128].reshape(-1,2,64).sum(axis=1))
    return np.array(powers)

def order(values):
    return next((2*k for k,row in enumerate(values) if row.any()),None)
def exact(blocks):
    chain_z=np.r_[np.zeros(64,int),chi,np.zeros(400,int)]
    h=chain(blocks,(0,1,2))
    moments_z=moments(h,chain_z)
    shifted=[]
    for p in permutations(range(4)):
        inv=np.argsort(p)
        B=bins(inv)
        shifted.append(moments_z@B.T)
    records=np.array(shifted)
    for i in range(4):
        v=records[:,:,i]
        for test in [D,target]:
            assert Counter(order(w@test.T) for w in v)=={[0,4,10,16][i]:24}
    print("PASS chain first residual orders 0, 4, 10, 16 on all 24 port triples")
    t=[]
    for x in range(64):
        z=np.zeros(132,int)
        z[x+64]=1
        t.append(moments(blocks[0],z,4)[:,0,:]@bins().T)
    assert Counter(order(w@D.T) for w in t)=={0:64}
    assert Counter(order(w@target.T) for w in t)=={0:56,2:8}
    print('PASS tile test, outer residual order 0 for all, BBP order 0 or 2')

S=10**46

def quarter():
    # Machin's formula for pi/4. Each alternating series gives a rational interval.
    def atan(q):
        return sum(Fraction((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(48))
    a=4*atan(5)-atan(239)
    assert Fraction(4,97*5**97)+Fraction(1,97*239**97)<Fraction(1,S)
    assert 0<a<Fraction(4,5)
    assert Fraction(14**129,factorial(129))<Fraction(1,10**69)
    return int(S*a)

def ticks(h,z):
    assert abs(h).sum(axis=1).max()<=17
    edges=edges36(h)
    t=quarter()
    x=[S*int(v) for v in z]
    y=[0]*len(x)
    for _ in range(8):
        r,s=x.copy(),y.copy()
        for degree in range(1,129):
            a,b=[0]*len(x),[0]*len(x)
            for i,j,w in edges:
                a[i]+=w*s[j]
                b[i]-=w*r[j]
            den=36*S*degree
            r=[v*t//den for v in a]
            s=[v*t//den for v in b]
            x=[u+v for u,v in zip(x,r)]
            y=[u+v for u,v in zip(y,s)]
        P=np.array([u*u+v*v for u,v in zip(x,y)],dtype=object)
        assert sum(P)<36*S*S
        yield P.reshape(-1,132)[:,:128].reshape(-1,2,64).sum(axis=1)

def check(g):
    total=sum(g)
    assert total>10**70
    # The unnormalized tile-power vector has l1 error <1e-30.
    # Include a 1e-27 safety margin on the two linear residuals.
    for test in [D,target]:
        assert max(abs(test@g))>S*S//10**27
    return np.array([np.linalg.norm(np.asarray(test@g,float))/float(total)
                     for test in (D,target/22)])

def check_ticks(blocks):
    chains=chain(blocks,(0,1,2))
    z=np.r_[np.zeros(64,int),chi,np.zeros(400,int)]
    M=[bins(np.argsort(p)) for p in permutations(range(4))]
    values=[[[check(m@cell) for cell in q] for m in M] for q in ticks(chains,z)]
    print('PASS 24 chains, 4 cells, 8 ticks. Minimum normalized residuals by cell')
    print(np.min(values,axis=(0,1)))
    # Five word equality classes represent the 64 inputs under relabelling.
    values={}
    for i,j,k in [(0,0,0),(0,0,1),(0,1,0),(1,0,0),(0,1,2)]:
        seed=np.zeros(132,int)
        seed[64+index[i^j^k,i,j]]=1
        P=list(ticks(blocks[0],seed))
        for p,m in zip(permutations(range(4)),M):
            address=index[p[i^j^k],p[i],p[j]]
            vals=np.array([check(m@q[0]) for q in P])
            if address in values:
                assert np.max(np.abs(values[address]-vals))<1e-12
            values[address]=vals
    assert len(values)==64
    print('PASS 64 isolated tiles, 8 ticks. Minimum normalized residuals')
    print(np.min(list(values.values()),axis=(0,1)))

if __name__=='__main__':
    system=pair_blocks('resolved')
    exact(system)
    check_ticks(system)
