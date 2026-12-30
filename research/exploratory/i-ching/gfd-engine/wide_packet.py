"""Band-dependent response to a weak signed-amplitude gradient. See WIDE_PACKET.md."""
from functools import lru_cache
import numpy as np
from scipy.linalg import eigh, eigvals
from scipy.optimize import brentq
from scipy.sparse import csr_matrix
from metric_test import H, background, generator, pairs

bands = np.array([0, 60, 86])
t = (np.sqrt(37)-1)/6
mu = 7/3-2*t
h = H([0,0,0]).real
R = np.zeros_like(h)
R[:132,132:] = h[:132,132:]
R = R+R.T
J = H([np.pi/2,0,0]).imag
# Derivative of the particle block in lab frequency, a -> 0 from positive a.
F = np.zeros_like(h)
for i,j in pairs:
    f = 1. if i < 64 or i >= 196 else t
    F[np.ix_([i,j],[i,j])] = f*np.array([[5.,-1.],[-1.,5.]])/4
F = csr_matrix(F)


@lru_cache(maxsize=512)
def derivatives(k):
    c,s=np.cos(k),np.sin(k)
    Hk=h+(c-1)*R+1j*s*J
    E,V=eigh(Hk)
    v=V[:,bands]
    dH=csr_matrix(-s*R+1j*c*J)
    ddH=csr_matrix(-c*R-1j*s*J)
    matrix=V.conj().T@(dH@v)
    gaps=E[bands][None,:]-E[:,None]
    gaps[bands,np.arange(len(bands))]=np.inf
    assert min(abs(gaps).min(),abs(E[bands][None,:]+E[:,None]-2*mu).min())>.005
    dv=V@(matrix/gaps)
    inner=lambda u,w: np.sum(u.conj()*w,axis=0).real
    speed=inner(v,dH@v)
    curvature=inner(v,ddH@v)+2*inner(dv,dH@v)
    shift=inner(v,F@v)
    slope=2*inner(dv,F@v)
    return E[bands],speed,curvature,shift,speed*slope-curvature*shift


def mean(k0,sigma,n=10):
    nodes,weights=np.polynomial.hermite.hermgauss(n)
    values=np.array([derivatives(float(k)) for k in k0+np.sqrt(2)*sigma*nodes])
    return np.einsum('i,ijk->jk',weights/np.sqrt(np.pi),values)


def rows():
    out=[]
    for s in (0.,.00125,.0025,.005,.01):
        _,speed,_,_,acceleration=mean(0.,s)
        out.append(dict(sigma=s,acceleration=acceleration.tolist(),speed=speed.tolist()))
    return out


def metadata():
    e,_,curvature,shift,_=derivatives(0.)
    return dict(bands=bands.tolist(),energy=e.tolist(),curvature=curvature.tolist(),
                shift=shift.tolist(),rows=rows())


def check():
    E,v,K,q,A=derivatives(0.)
    print('Band numbers, energy, speed, curvature, shift and acceleration coefficient')
    print(bands,E,v,K,q,A)
    assert max(abs(v))<1e-12
    assert A[2]>0>A[0]>A[1]
    # Independent check in the full 528-dimensional dynamical matrix.
    def lab(a):
        p=background(a)
        w=eigvals(generator(np.zeros(3),p).real)+p[0]
        match=w[np.argmin(abs(E[:,None]-w[None,:]),axis=1)]
        assert max(abs(match.imag))<1e-10
        return match.real
    da=.0001
    offset=(4*lab(da)-lab(2*da)-3*E)/(2*da)
    print('BdG shift check',offset)
    assert max(abs(offset-q))<5e-7
    # Actual matrices in a different direction for the quadratic term.
    def radial(k):
        y=H(np.array([1,2,3])*k/np.sqrt(14))
        return (eigh(y,eigvals_only=True)[bands]-E)*2/k**2
    assert max(abs((4*radial(.001)-radial(.002))/3-K))<1e-7
    # Keep mean group velocity zero by symmetric Gaussian packets.
    error=np.inf
    for s in [.01,.005,.0025,.00125]:
        y=mean(0.,s)
        assert max(abs(y[1]))<1e-12
        assert max(abs(y[4]-mean(0.,s,14)[4]))<1e-7
        change=max(abs(y[4]-A))
        print('RMS wave number',s,'coefficients',y[4],'error',change)
        assert change<error*.35
        error=change
    records=metadata()['rows']
    assert len(records)==5 and np.allclose(records[0]['acceleration'],A)
    # Also match nonzero group velocity in the monochromatic limit.
    speed=.0005
    for i,j in enumerate(bands):
        k=brentq(lambda x:derivatives(x)[1][i]-speed,-.01,.01)
        result=derivatives(k)
        print('band, k, matched group velocity, coefficient',j,k,result[1][i],result[4][i])
        assert abs(result[1][i]-speed)<1e-11 and abs(result[4][i]-A[i])<.005


if __name__=='__main__':
    check()
