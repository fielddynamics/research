"""From gfd-engine run OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python -B ../scratch/lift28.py"""
import numpy as np
from scipy.sparse import block_diag,kron,eye
from read28 import build, pieces, F, act, T
p=[3,2,1,0]
K=build(*pieces(),[1,2,-2,-1],5)
U=block_diag([act(p),act(p),np.eye(1,dtype=int),T[p].T@T//4])
S=kron(np.eye(5,dtype=int)[::-1],kron(eye(2,dtype=int),U)).tocsr()
assert (S@K-K@S).nnz==0 and (S@S-eye(1320)).nnz==0
Y=np.zeros((1320,21),dtype=np.int64)
Y[264+132:264+196]=F
Z=np.column_stack([Y,S@Y])
D=264*2+128
assert not np.any(Y.T@(S@Y))
assert (S[D]-eye(1320,format='csr')[D]).nnz==0
assert (S[D+1]+eye(1320,format='csr')[D+1]).nnz==0

def det_mod(m,p):
    det=1
    for k in range(len(m)):
        piv=np.flatnonzero(m[k:,k]%p)
        if not len(piv):return 0
        r=piv[0]+k
        if r!=k:
            det=-det
            m[[k,r]]=m[[r,k]]
        det=det*m[k,k]%p
        m[k,k:]=m[k,k:]*pow(int(m[k,k]),-1,p)%p
        m[k+1:,k+1:]-=m[k+1:,k,None]*m[k,k+1:]
        # Up to three updates before modular reduction. Bounds below 2^63.
        if not k%3:m[k+1:,k+1:]%=p
    return det

for p in [2003,2011]:
    w=np.zeros(1320,dtype=np.int64)
    w[D:D+2]=1
    a=[]
    for t in range(1809):
        a.append((w@Z)%p)
        w=K@w%p*pow(t+1,-1,p)%p
    a=np.array(a,dtype=float)
    assert not a[:2].any()
    b=a*np.where(np.arange(len(a))[:,None]%2,-1,1)
    # All dot products of small integers are exact in binary64, even before reduction.
    assert len(a)*p*p < 2**53
    for par in range(2):
        i,j=np.triu_indices(42,k=par)
        orders=range(4+par,4+par+2*len(i),2)
        m=np.array([(b[:t+1].T@a[:t+1][::-1].copy())[i,j]%p for t in orders],dtype=np.int64)
        det=det_mod(m,p)
        print('prime',p,'orders',orders[0],orders[-1],'dimension',len(i),'det',det,flush=True)
        assert det
