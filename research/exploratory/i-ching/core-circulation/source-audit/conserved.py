"""Exact finite matrix checks for the resolved corner model. Run from gfd-engine."""
from pathlib import Path
import subprocess,json
import numpy as np
from scipy.sparse.csgraph import connected_components
from transfer31 import S,W,J,axes,pairs
from reference.gfd64.model import f,c,u
from classical36 import V,q,root

def ints(m):
    assert np.array_equal(m,np.rint(m))
    return m.astype(np.int64)
def modrank(mat,p=101):
    # Pivot rows are normalized in F_p. This certifies a lower bound over Q.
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

def run():
    # Check the contact blocks without any floating eigenvectors.
    h=ints(S)
    assert pairs.shape==(24,2) and len(np.unique(pairs))==48
    assert not J[:,pairs.ravel()].any() and not W[:,pairs.ravel()].any()
    for p in pairs:assert np.array_equal(h[np.ix_(p,p)],[[1,-2],[-2,1]])
    # Off-diagonal pair block of H squared with just one nonzero entry forces
    # both 2 x 2 commuting blocks to be scalar and equal.
    h2=h@h
    edge=h2[np.ix_(pairs[0],pairs[1])]
    assert np.count_nonzero(edge)==1
    M=h2[np.ix_(pairs.ravel(),pairs.ravel())].reshape(24,2,24,2)
    adj=((M!=0).sum(axis=(1,3))==1)|(M[:,0,:,0]*M[:,1,:,1]!=M[:,0,:,1]*M[:,1,:,0])
    assert connected_components(adj,directed=False)[0]==1
    print('Contact H² block (0,1)',edge.tolist(),'connected components: 1')
    # Lift axial q to (U^T q,Q q) in 4+6 dimensions, with Q q restricted
    # to the 2D even zero-sum plane. L is exactly 6 times the lifted H.
    Q6=6*np.eye(6,dtype=int)-np.ones((6,6),int)-3*axes@axes.T
    assert np.array_equal(Q6@Q6,6*Q6) and modrank(Q6)==2
    L=ints(np.block([[6*h,6*W.T,J.T@Q6],
                    [6*W,np.diag([-6,6,6,6]),np.zeros((4,6))],
                    [Q6@J,np.zeros((6,4)),12*np.eye(6)]]))
    assert np.array_equal(L,L.T)
    k=np.eye(138,dtype=int)[:,pairs.ravel()]
    cols=[k]
    for i in range(5):
        k=L@k%101
        cols.append(k)
    ranks=[modrank(np.column_stack(cols[:j])) for j in range(1,7)]
    print('Contact Krylov ranks modulo 101',ranks)
    assert ranks[-1]==130
    # Four modes avoiding the nonlinear contact pairs exactly.
    Z=(f==c)[:,None]*np.eye(4,dtype=int)[f^u]
    X=np.r_[Z,-Z]
    A=np.array([[3,-1,-1,-1],[-1,5,0,0],[-1,0,5,0],[-1,0,0,5]])
    assert np.array_equal(X.T@X,8*np.eye(4))
    assert not X[pairs].any() and not (ints(2*W)@X).any() and not (Q6@J@X).any()
    assert np.array_equal(h@X,X@A)
    gate=V[:,q.index((1,1,1))]
    assert not (Z.T@gate).any() and gate@gate==192
    assert gate@h[:64,64:]@gate==192
    print('Four exact contact-free modes, all odd under chamber exchange and orthogonal to both TIME gates')
    # Four directional resolved link matrices in both directions. Scaling by
    # 9 makes the links integral. The 6 core entries have no external links.
    js="console.log(JSON.stringify(require('./core31').launch(6,5,1,'corner').interfaces))"
    links=json.loads(subprocess.check_output(['node','-e',js],cwd=root))
    assert len(links)==4
    P8=8*np.eye(128,dtype=int)-X@X.T
    for i,group in enumerate(links):
        B=np.zeros((128,128),int)
        assert len(group)==49
        for a,b,w in group:
            assert a<128 and b//134==i+1 and b%134<128 and abs(9*w-round(9*w))<1e-12
            B[b%134,a]+=round(9*w)
        ranks=[modrank(P8@B@X),modrank(P8@B.T@X),modrank(P8@B@P8)]
        assert ranks[0]==ranks[1]==4 and ranks[2]>0
        print('Port',i,'ranks modulo 101 (out, back, active-active)',ranks)
    print('All certificate checks passed.')
if __name__=='__main__':run()
