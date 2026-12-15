"""Power-only tomography. Exact commutator ranks and a separate clock experiment."""
from functools import cache
from math import comb
import numpy as np
from scipy.sparse import csr_matrix
import ring as r


@cache
def moments(unit, p):
    """Projected iterated commutators with K=9H. All residues fit in int64."""
    K = csr_matrix(r.graph())
    D = np.zeros((216,216), dtype=np.int64)
    D[72*unit,72*unit] = 1
    Y = r.LOAD@r.E
    out = []
    for n in range(465):
        out.append(Y.T@D[:72,:72]@Y % p)
        A = K@D % p
        # D transposes to (-1)^n D, so D K = (-1)^n A^T.
        D = (A-(-1)**n*A.T) % p
    return np.stack(out)


def binomial(unit,p,n):
    """Independent Leibniz expansion from the scalar rows used for amplitudes."""
    rows = np.vstack((np.zeros((1,21),dtype=np.int64),
                      r.jets(steps=464,prime=p)[unit]@r.E % p))
    return sum(((-1)**j*comb(n,j) % p)*np.outer(rows[n-j],rows[j])
               for j in range(n+1)) % p


def counts(unit,p):
    data = moments(unit,p)
    result = []
    for parity in (0,1):
        i,j = np.triu_indices(21,parity)
        pivots = r.echelon(data[parity::2,i,j].T,p)
        result.append((len(pivots),2*pivots[-1]+parity))
    return result


def design(A):
    """Orthonormal Hermitian coordinates, with +i on the upper triangle."""
    i,j = np.triu_indices(21,1)
    z = np.sqrt(2)*A[:,i].conj()*A[:,j]
    return np.column_stack((abs(A)**2,z.real,z.imag))


def pack(X):
    i,j = np.triu_indices(21,1)
    return np.r_[X.diagonal().real,np.sqrt(2)*X[i,j].real,np.sqrt(2)*X[i,j].imag]


def experiment(unit,n):
    """Time step 1. Generate by Bloch blocks and invert on the real periodic graph."""
    from demo import example
    A = r.from_bloch(unit,1,n)
    V = design(r.samples(unit,1,n))
    X = np.column_stack(example())
    y = abs(A@X)**2
    target = np.stack([pack(np.outer(x,x.conj())) for x in X.T],axis=1)
    out,_,rank,sv = np.linalg.lstsq(V,y,rcond=1e-13)
    powers = out[:21]
    exact = np.prod(target[:21],axis=0)
    return dict(samples=n,rank=int(rank),condition=float(sv[0]/sv[-1]),
                coordinate_error=float(abs(out-target).max()),
                product_relative_error=float(abs(np.prod(powers,axis=0)/exact-1).max()),
                ratio=float(np.prod(powers[:,0]/powers[:,1])))


if __name__ == '__main__':
    for unit in range(3):
        for p in (1009,1013):
            print('unit',unit,'mod',p,'(dimension, last pivot order) even, odd',counts(unit,p))
        if unit:
            for n in (441,1764):
                print(experiment(unit,n))


def noise_experiment(unit,n,diagonal):
    """Relative L2 perturbations to n power readings, with a fixed synthetic input."""
    from demo import example
    x = example()[0]
    A = r.samples(unit,1,n)
    if diagonal:
        V = abs(A)**2
        y = V@(abs(x)**2)
    else:
        V = design(A)
        y = abs(A@x)**2
    eps = np.random.default_rng(35).normal(size=(n,128))
    eps *= 1e-6*np.linalg.norm(y)/np.linalg.norm(eps,axis=0)
    answer,_,_,sv = np.linalg.lstsq(V,y[:,None]+eps,rcond=1e-13)
    errors = abs(np.prod(answer[:21],axis=0)/np.prod(abs(x)**2)-1)
    return np.array([sv[0]/sv[-1], np.median(errors),np.quantile(errors,0.95)])


if __name__ == '__main__':
    print('Diagonal pivots')
    for j in range(3):
        print(j,r.echelon(np.diagonal(moments(j,1009),axis1=1,axis2=2).T))
    print('Unit, diagonal, samples, condition, median and p95 relative product error')
    for j in (1,2):
        for diagonal in (False,True):
            for n in ((21,84,441) if diagonal else (441,1764)):
                print(j,diagonal,n,*noise_experiment(j,n,diagonal))
