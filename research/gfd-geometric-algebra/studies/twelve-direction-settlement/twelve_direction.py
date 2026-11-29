"""Twelve-direction settlement: native linear response and conditional nonlinear discretization.
The latter imports Proof 27's energy, not a derivation of it from Stage VII.
Coordinates are dimensionless unless length scale a and acceleration a0 are specified.
"""
import numpy as np
from scipy.optimize import brentq
from scipy.linalg import eigh
import continuation as native
S=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],int)
Q=np.array([s-t for i,s in enumerate(S) for j,t in enumerate(S) if i!=j])
P=S@S.T/4


def lap_symbol(k,a=1.):
    """Positive graph Laplacian; direct twelve displacement sum."""
    return np.sum(1-np.cos(a*Q@k))


def lap_quartic(k,a=1.):
    """Taylor expansion through degree four."""
    x=np.asarray(k)**2
    return 16*a*a*x.sum()-a**4*(16/3*np.sum(x*x)+16*(x[0]*x[1]+x[1]*x[2]+x[2]*x[0]))


def response_derivative(w,eta,filtered):
    """Analytic derivative of inherited d,b using derivatives of inverse matrices."""
    W2=native.QSYM.T@(native.Wf if filtered else native.W)@native.QSYM
    Z=w*np.eye(2)-native.RING; c=np.array([0.,-1.])
    z,p,m=[np.linalg.solve(X,c) for X in (Z,Z+eta*W2,Z-eta*W2)]
    return 1+4*z@z+2*(p@p+m@m),(-p@p+m@m)/2


def scalar_edge(filtered,eta=1.):
    """Upper scalar band edge at k=0, not necessarily upper edge of full H66."""
    def fun(w):
        d,b=native.unloaded_scalar_response(w,eta,filtered);return d+4*b
    w=brentq(fun,1.1,1.2,xtol=1e-14)
    d,b=native.unloaded_scalar_response(w,eta,filtered);dp,bp=response_derivative(w,eta,filtered)
    Z=dp+4*bp
    return dict(omega=w,d=d,b=b,Z=Z,D=-2*b/Z,upper=native.background_edge(eta,filtered))


def scalar_length(w,filtered,eta=1.,a=1.):
    d,b=native.unloaded_scalar_response(w,eta,filtered)
    return 4*a*abs(b)/np.sqrt(d*d-16*b*b)


def tetra_gradient(y,a=1.):
    """B-centred tetrahedron at positions -a*s_i. Exact on affine functions."""
    return -S.T@np.asarray(y)/(4*a)


def vacancy_energy(R):
    """Proof 27 effective energy; stable evaluation near R=0."""
    if abs(R)<1e-3:
        return sum((-1)**(n+1)*R**n/n for n in range(3,10))
    return R*R/2-R+np.log1p(R)


def star_energy(y,a=1.,a0=1.):
    """Energy per represented volume, without 1/(4 pi G)."""
    return a0*a0*vacancy_energy(np.linalg.norm(tetra_gradient(y,a))/a0)


def star_flux(y,a=1.,a0=1.):
    """Gradient of star energy: exact conservative weighted six-edge flux."""
    R=np.linalg.norm(tetra_gradient(y,a))/a0; mu=R/(1+R)
    return mu*(4*np.asarray(y)-np.sum(y))/(16*a*a)


def star_hessian(y,a=1.,a0=1.):
    g=tetra_gradient(y,a);R=np.linalg.norm(g)/a0
    if R==0:return np.zeros((4,4))
    n=g/np.linalg.norm(g); M=R/(1+R)*np.eye(3)+R/(1+R)**2*np.outer(n,n)
    return S@M@S.T/(16*a*a)


def star_indices(N):
    """Periodic primitive FCC coordinates: B-star has A sites n,n+e1,n+e2,n+e3.
    Primitive physical vectors are a*(s1-sj), j=2..4, if B=n+a*s1.
    """
    ids=np.arange(N**3).reshape((N,)*3)
    return np.stack([ids]+[np.roll(ids,-1,axis=j) for j in range(3)],axis=-1).reshape(-1,4)


def lattice_energy(phi,stars,a=1.,a0=1.):
    return sum(star_energy(phi[ix],a,a0) for ix in stars)


def lattice_flux(phi,stars,a=1.,a0=1.):
    out=np.zeros_like(phi,dtype=float)
    for ix in stars:np.add.at(out,ix,star_flux(phi[ix],a,a0))
    return out


def fft_norms(kappas,N=128):
    """Discrete Fourier Parseval response to unit point and nearest-neighbour difference.
    Operator L12 +16*kappa**2 I (a=1), no physical source normalization.
    """
    t=2*np.pi*np.fft.fftfreq(N); e=np.exp(1j*t)
    L=16-abs(1+e[:,None,None]+e[None,:,None]+e[None,None,:])**2
    dip=abs(1-e[:,None,None])**2
    return np.array([(k,np.mean(1/(L+16*k*k)**2),np.mean(dip/(L+16*k*k)**2)) for k in kappas])
