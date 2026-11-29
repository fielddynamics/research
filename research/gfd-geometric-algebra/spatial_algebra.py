"""Paired-port Bloch reduction. Native dimensionless H36; inherited interfaces.
No inferred physical wavelength, clock, charge, or identification with photons.
"""
import numpy as np
import sympy as sp
from scipy.linalg import eigh
from native_h36 import native

H, O, S, signs, F, C, base, W = native()
P, Q = C[:4].T/np.sqrt(54), C[4:].T/np.sqrt(54)
u = np.ones(4)/2
z = sp.symbols('z')
D_s = (z-3)*(z+1)*(z**3+6*z**2-11*z-24)
N_s = (13*z**4+38*z**3-83*z**2-220*z-96)/18
D_r = (z**3-7*z+2)*(z**4+2*z**3-19*z**2-4*z+32)
N_r = (39*z**6+36*z**5-557*z**4-74*z**3+1176*z**2-24*z-448)/54
s, r = N_s/D_s, N_r/D_r


def structure(k):
    """Squared overlap of the two common port directions."""
    return abs(np.exp(1j*S@k).mean())**2


def bonds(filtered=True):
    w = np.outer([1,1,1,6],[1,1,1,6])/54 if filtered else W
    return np.array([F[i]@w@F[i+4].T for i in range(4)])


def offdiag(x):
    return np.block([[np.zeros((36,36)),x],[x.conj().T,np.zeros((36,36))]])


def bloch(k, filtered=True):
    """Two-site diamond candidate, in the inherited sign-vector convention."""
    return np.kron(np.eye(2),H)+offdiag(-np.einsum('i,ijk->jk',np.exp(1j*S@k),bonds(filtered)))


def exact_port_response(v, norm):
    """Independent rational Krylov projection of the original integer H."""
    h=sp.Matrix(H); cols=[v]
    while True:
        K=sp.Matrix.hstack(*cols); new=h*cols[-1]
        if K.row_join(new).rank()==K.cols: break
        cols.append(new)
    A=(K.T*K).inv()*K.T*h*K
    return sp.factor((v.T*K*(z*sp.eye(K.cols)-A).inv()*sp.eye(K.cols)[:,0])[0]/norm), K.cols


def polynomial_roots(poly):
    """Use separate low-degree polynomial factors, not expanded degree 72."""
    return np.roots(np.array(sp.Poly(poly,z).all_coeffs(),float))


def factor_spectrum(k):
    """All 72 eigenvalues from the reduced characteristic factors."""
    t=np.sqrt(structure(k)); flat=np.r_[np.zeros(10),np.full(10,2.),np.tile(polynomial_roots(D_r-N_r),2),np.tile(polynomial_roots(D_r+N_r),2)]
    a=D_s*D_r-N_s*N_r; b=N_s*D_r-N_r*D_s
    moving=np.r_[polynomial_roots(a-t*b),polynomial_roots(a+t*b)]
    vals=np.r_[flat,moving]; assert np.max(abs(vals.imag))<1e-5
    return np.sort(vals.real),np.sort(flat.real),np.sort(moving.real)


def quadratic_triplet(target,filtered=True):
    """Kato second-order projected operator, retaining coupling to other bands.
    Basis is aligned to the three polar Origin coordinates in sublattice A.
    """
    B=bonds(filtered); e,V=eigh(bloch(np.zeros(3),filtered)); mask=abs(e-target)<1e-7
    assert mask.sum()==3
    E=e[mask].mean(); U=(V[:,mask]@V[:,mask].T)@np.eye(72)[:,O[1:]]
    U=U@np.linalg.inv(np.linalg.cholesky(U.T@U).T)
    R=(V[:,~mask]/(E-e[~mask]))@V[:,~mask].T
    def effective(k):
        h1=offdiag(-1j*np.einsum('i,ijk->jk',S@k,B))
        h2=offdiag(.5*np.einsum('i,ijk->jk',(S@k)**2,B))
        return U.T@(h2+h1@R@h1)@U
    return E,effective


def compact_loop(eps, omega, triplet=(0,1,2)):
    """Construct six-cell real-space eigenstate at a contrast root r(omega)=eps.
    Fourier convention exp(+ik.R); A at s_i0-s_j, B at s_i0-s_j-s_l.
    The three cyclic differences impose sum(x)=sum(D^* x)=0 identically.
    """
    from collections import defaultdict
    R=np.linalg.solve(omega*np.eye(36)-H,np.eye(36))
    cells=defaultdict(lambda:np.zeros(36))
    anchor=S[triplet[0]]
    for i,j,l in (triplet,triplet[1:]+triplet[:1],triplet[2:]+triplet[:2]):
        for q,sign in [(j,1),(l,-1)]:
            cells[(0,tuple(anchor-S[q]))]+=eps*sign*R@P[:,i]
            cells[(1,tuple(anchor-S[q]-S[i]))]-=sign*R@Q[:,i]
    return dict(cells)


def apply_realspace(cells):
    """Apply inherited filtered hopping to finite support including empty exterior."""
    from collections import defaultdict
    out=defaultdict(lambda:np.zeros(36)); B=bonds(True)
    for (a,R),v in cells.items():
        R=np.array(R);out[(a,tuple(R))]+=H@v
        for i,si in enumerate(S):
            if a==0: out[(1,tuple(R-si))]-=B[i].T@v
            else: out[(0,tuple(R+si))]-=B[i]@v
    return dict(out)
