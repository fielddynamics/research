"""Exact contrast certificate and numerical search for the proposed four external leads."""
from functools import lru_cache
from itertools import product

import numpy as np
import sympy as sp
from scipy.linalg import eigh, solve
from scipy.optimize import brentq

import boundary as b


def templates(size=3):
    x = b.compact(size)
    ports = np.zeros((72*size**3, 4), dtype=np.int64)
    for i,p in enumerate(b.SHIFTS):
        first = 36*b.index(p,size)
        ports[first:first+12,i] = x[first//72]
    return ports


def symmetry(perm, size=3):
    """Signed permutation acting on all cells and polar components.

    Source q_i goes to q_perm(i). Receiver q_i+q_j goes to q_perm(i)+q_perm(j).
    """
    from scipy.sparse import csr_matrix
    perm = list(perm)
    q = b.SHIFTS[perm]
    linear = q[0]-q[1:]
    polar = b.S[perm].T@b.S//4
    block = np.zeros((36,36), int)
    for off in (0,16):
        for n,(i,j) in enumerate(b.PAIRS):
            block[off+b.PAIRS.index((perm[i],perm[j])),off+n] = 1
        for k in range(4):
            block[off+12+perm[k],off+12+k] = 1
    block[32,32]=1
    block[33:,33:]=polar
    rows,cols=np.nonzero(block)
    rr,cc,vv=[],[],[]
    for p in product(range(size),repeat=3):
        for side in (0,1):
            m=p@linear+(side+1)*q[0]
            rr.extend(rows+36*(b.index(m,size)+side))
            cc.extend(cols+36*(b.index(p,size)+side))
            vv.extend(block[rows,cols])
    return csr_matrix((vv,(rr,cc)),shape=(72*size**3,)*2)


def contrast_certificate():
    """Exact leading minors of K.T@(9H-20I)@K using Python integers."""
    mat,scale=b.network()
    if scale != 9:
        raise ValueError("Certificate requires the full Flower interface scaled by nine")
    ports=templates()
    cols=[ports[:,0]-ports[:,1]]
    bound=int(np.max(abs(mat).sum(axis=1)))
    for _ in range(8):
        # Sparse matvec is int64. Check its worst-case absolute row bound first.
        if bound*int(np.max(abs(cols[-1]))) >= 2**63:
            raise ArithmeticError("Risk of sparse integer overflow")
        cols.append(mat@cols[-1])
    v=np.stack(cols,axis=1).astype(object)
    compressed=sp.Matrix(v[:,:8].T@(v[:,1:]-20*v[:,:8]))
    assert compressed==compressed.T
    return [int(compressed[:n,:n].det(method="domain-ge")) for n in range(1,9)]


def mean_resolvent(f):
    z=f-1
    return z*(z*z-1)/((z*z-1)**2-b.G*b.G*z*z)


@lru_cache(maxsize=1)
def spectrum():
    mat,scale=b.network()
    w,u=eigh(mat.toarray()/scale,driver="evd")
    v=templates()
    weights=(u.T@(v[:,0]-v[:,1]))**2/12
    return w,weights


def search(gamma=1.):
    """Find scalar cancellation frequencies, prefer separation from other poles.

    No target matrix or target frequency enters the bracket search.
    """
    if gamma<=0:
        raise ValueError("Positive uniform lead coupling required")
    freq,weights=spectrum()
    poles=freq[(freq>20/9)&(weights>1e-12)]
    poles=poles[np.r_[True,np.diff(poles)>1e-8]]
    def criterion(f):
        return 1+gamma**2*mean_resolvent(f)*np.sum(weights/(f-freq))
    roots=[]
    for first,last in zip(poles,poles[1:]):
        lo,hi=first+1e-10,last-1e-10
        if lo>=hi or not criterion(lo)>0>criterion(hi):
            continue
        t=brentq(criterion,lo,hi,xtol=1e-14)
        if abs(criterion(t))<1e-7:
            roots.append((min(abs(freq-t)),t))
    if not roots:
        raise RuntimeError("No resolved root in tested intervals")
    return float(max(roots)[1])


def scatter(f,gamma=1.):
    """Direct complex linear solve on the original 1,944 coordinates."""
    mat,scale=b.network()
    leads=templates()/np.sqrt(6)
    op=(f*np.eye(mat.shape[0])-mat.toarray()/scale).astype(complex)
    op+=1j*gamma*(leads@leads.T)
    solution=solve(op,leads,assume_a="sym")
    return np.eye(4)-2j*gamma*leads.T@solution


def phase_normalize(matrix):
    uniform=np.ones(4)/2
    mean=uniform@matrix@uniform
    return matrix*np.conj(mean)/abs(mean)
