"""Integer certificate for leakage from the uniform balanced parent subspace."""
from itertools import product
import sympy as sp
import numpy as np
from oscillator23 import S,c,f,G,lattice,lift
from reference.gfd64.model import contacts

def certify():
    _,_,h,_=lattice(0)
    # Columns are sqrt(32) times each of the nine normalized lifting columns.
    X=np.zeros((132,9),dtype=int)
    for i,j in product(range(3),repeat=2):
        b=lift(np.eye(3)[i],np.eye(3)[j])
        X[:,3*i+j]=np.rint(np.sqrt(32)*b.real).astype(int)
        assert np.allclose(X[:,3*i+j]/np.sqrt(32),b)
    gram=np.kron(G.astype(int),np.eye(3,dtype=int))
    assert np.array_equal(X.T@X,32*gram)
    twice=(2*h).toarray().astype(int)
    assert np.array_equal(twice,2*h.toarray())
    Y=twice@X
    # Remove the average ONLY among unpaired children in each parent.
    residual=[]
    for k in range(32):
        ix=[i for i in range(4*k,4*k+4) if i%64 not in contacts]
        assert len(ix) in (2,4)
        part=Y[ix]
        assert np.all(X[ix]==X[ix[0]])
        residual.extend(4*part-(4//len(ix))*part.sum(axis=0))
    Z=np.array(residual)
    K=np.array([[10,2,2],[2,6,2],[2,2,3]])
    assert np.array_equal(Z.T@Z,32*64*np.kron(K,np.eye(3,dtype=int)))
    a=sp.Symbol('a')
    poly=sp.factor((sp.Matrix(K)-a*sp.Matrix(G.astype(int))).det())
    assert sp.expand(poly+4*(a-2)*(2*a*a-15*a+15))==0
    print('PASS exact leakage Gram, all nine directions, determinant',poly)
    return float(np.sqrt((15-np.sqrt(105))/4))

if __name__=='__main__':
    print('rate floor',certify())
