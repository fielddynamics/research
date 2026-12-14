"""Check the raw palindromic pulse echo. No scale-specific phase corrections."""
import numpy as np
from network import circuit,place,evolve,tree
from geometry import words,write
from itertools import product

def echo(d,mode='pulse'):
    net,source,dest,T=circuit(d,mode,1)
    x0=place(net.shape[0],source,np.eye(4**d))
    x=x0.copy()
    seq=range(1,d+1) if mode=='pulse' else [1]
    for j in seq:
        x=evolve(circuit(d,mode,j)[0],x)
    for j in reversed(seq):
        x=evolve(circuit(d,mode,j)[0],x)
    depth=np.array([0]+[len(p) for p in tree(d)[0] for _ in range(3)])
    signs=(-1.)**depth if mode=='pulse' else np.ones(len(T))
    predicted=T.T@(signs[:,None]*T)
    x=x*(-1)**d
    err=np.max(abs(x-place(net.shape[0],source,predicted)))
    assert err<1e-11
    G=(x[source[:,0]]-x[source[:,1]])/np.sqrt(2)
    assert np.max(abs(G@G-np.eye(len(T))))<1e-10
    assert np.max(abs(G.mean(1)-1/len(T)))<1e-11
    rot=np.array([0,3,1,2])
    col=rot[np.array(words(d))]@4**np.arange(d-1,-1,-1)
    R=np.eye(len(T))[col]
    Q=(np.eye(len(T))+R+R.T)/3-np.ones_like(T)/len(T)
    assert np.max(abs(Q@G-G@Q))<1e-11
    # Rotation invariant contrasts at every depth, independently.
    ranks=[]
    for h in range(d):
        S=T[depth==h]
        if h==0:S=S[1:]
        P=S.T@S
        assert abs(np.trace(P@Q)-4**h)<1e-9
        ranks.append(4**h)
        assert np.max(abs(P@G-((-1)**h if mode=='pulse' else 1)*P))<1e-10
    if d==3 and mode=='pulse':
        # Alternative construction of the middle projector.
        M=np.ones((4,4))/4
        D2=np.kron(np.eye(4),np.kron(np.eye(4)-M,M))
        assert np.max(abs(G-(np.eye(64)-2*D2)))<1e-10
    tr=lambda x:round(np.trace(x).real)
    out=dict(mode=mode,depth=d,invariant=sum(ranks),echo=tr(G@Q),
             mean_of_operators=tr((np.eye(len(T))+G)@Q/2),max_error=err)
    print(out,flush=True)
    return out
if __name__=='__main__':
    write('echo',[echo(d,k) for d,k in product(range(1,5),['pulse','static'])])
