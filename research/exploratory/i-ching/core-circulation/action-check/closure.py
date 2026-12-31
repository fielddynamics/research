"""Exact finite checks using Study 36 register conventions."""
import numpy as np
from classical36 import R,E,I,q,V,G,Y,bulk,T,L,D,blocks
from transfer36 import triples
from itertools import product
lookup=lambda m: q.index(tuple((m>>k)&1 for k in range(3)))
idx=[lookup(j) for j in range(1,8)]
A=V[:,idx].astype(int)
B=Y[:,[bulk.index(i) for i in idx]]
C=(R.T-R)@B/np.sqrt(3)
Z=np.rint(B*np.sqrt(384)).astype(int)
X=np.rint(C*np.sqrt(128)).astype(int)
def check(a,b):assert np.linalg.norm(a-b)<1e-11
check(B,Z/np.sqrt(384))
check(C,X/np.sqrt(128))
check(L@A/np.sqrt(192),B)
check((R.T-R)@Z,3*X)
check(E@Z,Z)
check(E@X,-X)
assert np.array_equal(R@A,A) and np.array_equal(E@A,A)
F=np.column_stack((np.ones(64)/8,G[:,idx]))
check((I-2*D)@F,F*np.array([(-1)**j.bit_count() for j in range(8)]))
# Fano columns in triples have norms sqrt(192) and are sums of three real signs.
assert np.array_equal(triples().sum(axis=0)[:,idx],A)
def modrank(mat,p=101):
    a=mat.copy()%p
    i=0
    for j in range(a.shape[1]):
        nz=np.flatnonzero(a[i:,j])
        if not len(nz):continue
        k=i+nz[0]
        a[[i,k]]=a[[k,i]]
        a[i]=(a[i]*pow(int(a[i,j]),-1,p))%p
        a[i+1:]=(a[i+1:]-a[i+1:,j,None]*a[i])%p
        i+=1
        if i==len(a):break
    return i
def sign(i,j):
    return (-1)**sum(((i>>m)&1)*((j>>n)&1) for m in range(3) for n in range(m))
gammas=np.array([np.eye(8,dtype=int)[:,np.arange(8)^m]*np.array([sign(m,j) for j in range(8)]) for m in (1,2,4)])
if __name__=='__main__':
    pr=(I+R+R.T)//1
    assert np.array_equal(R@R,R.T) and np.array_equal(E@R@E,R.T)
    assert np.trace(pr)==66
    print('Fixed dimensions R, E, both',np.trace(pr)//3,np.trace(I+E)//2,np.trace((I+E)@pr)//6)
    assert np.trace((I+E)@pr)==90 and np.trace(I+E)==72
    # Construct the 7 missing symmetric partners.
    partners=[]
    for a in range(1,8):
        for b in range(a+1,8):
            v=A[:,a-1]*A[:,b-1]
            w=V.T@v
            labels=np.flatnonzero(w).tolist()
            assert len(labels)==3 and lookup(a^b) in labels
            assert np.array_equal(v,V[:,labels].sum(axis=1))
            labels.remove(lookup(a^b))
            assert np.array_equal(E@V[:,labels[0]],V[:,labels[1]])
            key=tuple(labels)
            if key not in partners:
                partners.append(key)
                print('Fano line',a,b,a^b,'adds pair',q[key[0]],q[key[1]])
    assert len(set(sum(partners,())))==14
    # Exact lower bounds by minors modulo 101, upper bounds by distinct row types.
    for M,n in [(A,15),(np.c_[A,Z],36),(np.c_[A,Z,X],64)]:
        m=np.column_stack((np.ones(64,dtype=int),M))
        rows=len(np.unique(m,axis=0))
        products=(m[:,:,None]*m[:,None,:]).reshape(64,-1)
        rk=modrank(products)
        print('initial columns, row types, product rank',m.shape[1],rows,rk)
        assert rows==rk==n
    # Normalized quartic matrix element.
    for e in (1,2,4):
        f=7^e
        assert A[:,6]@(A[:,e-1]*A[:,f-1])==192
        check(2*np.sum(F[:,0]*F[:,7]*F[:,e]*F[:,f]),1/(32*np.sqrt(3)))
    print('Fano Hamiltonian coefficient per g times conjugate v0:',1/(32*np.sqrt(3)))
    print('quartic sums for w0+e and w0-e:',[sum((F[:,0]+s*F[:,1])**4) for s in (1,-1)])
    for i,j,k in product(range(8),repeat=3):
        assert sign(i,j)*sign(i^j,k)==sign(j,k)*sign(i,j^k)
    for i,j in product(range(3),repeat=2):
        u,v=gammas[i],gammas[j]
        assert np.array_equal(u@v+v@u,2*int(i==j)*np.eye(8))
    print('Clifford sign twist associative and anticommutators verified.')
    # Additional multiplication for doubling. The time unit interchanges the
    # two chamber coefficients while applying the grading automorphism.
    grading = np.diag([(-1)**j.bit_count() for j in range(8)])
    swap = np.array([[0,1],[1,0]])
    time = np.kron(swap, grading)
    spacetime = [time]+[np.kron(np.eye(2),u)@time for u in gammas]
    for i,j in product(range(4),repeat=2):
        u,v = spacetime[i],spacetime[j]
        assert np.array_equal(u@v+v@u,2*int(i==j)*(1 if i==0 else -1)*np.eye(16))
    print('Spacetime anticommutators with added graded swap verified.')
    # Grade sign is not a symmetry of the quartic in position space.
    check(np.sum((F[:,0]+F[:,1])**4-(F[:,0]-F[:,1])**4),1/(4*np.sqrt(3)))
