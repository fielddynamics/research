"""Extensions to the atlas: inherited collective ansatz and actual Flower interfaces.
Stage VII and IX are separate linear models; all units dimensionless.
"""
import numpy as np
from scipy.linalg import expm
from spatial_algebra import H,O,S,signs,F,bonds
rho=np.sqrt(3)/8
M7=np.array([[-2,.5,-2],[-.5,1,-1],[-5,-1,-8.9]])
M9=np.array([[-2,0,-1],[-1,1,-1],[-2,-2,1]])
G=np.array([[3,-1,0],[-1,3,0],[0,0,1]])

def circular(axis):
    n=np.array(axis,float);n/=np.linalg.norm(n)
    a=np.eye(3)[np.argmin(abs(n))];a-=n*np.dot(n,a);a/=np.linalg.norm(a)
    return (a+1j*np.cross(n,a))/np.sqrt(2)

def axial(z):return (-1j*np.cross(z.conj(),z)).real

def collective(z,u,v,w,parity=1):
    q=S@z;x=np.zeros(36,complex)
    for i in range(8):
        a=i%4; js=[j for j in range(4) if j!=a]
        x+=rho*(1 if i<4 else parity)*F[i]@np.r_[[u*q[a]+v*q[j] for j in js],w*q[a]]
    return x

def current_read(z,v,w):
    C=axial(z);j=abs(v)**2/16*(signs@C)
    I=np.array([[0 if i==k else 3*abs(w)**2/64*np.dot(np.cross(S[i],S[k]),C) for k in range(4)] for i in range(4)])
    return j,I

def source_power(z,m,v,w,filtered):
    """Per-port squared norm of -B_i^T psi, exact for unit z, u=m+v/3."""
    q2=abs(S@z)**2
    if filtered:return rho**2*39/54**2*abs(3*m+6*w)**2*q2
    return rho**2/81*((3*abs(4*m+w)**2+abs(3*m+6*w)**2)*q2+4*abs(v)**2*(4-4*q2/3))

def star(filtered):
    A=np.kron(np.eye(5),H).astype(float)
    for i,b in enumerate(bonds(filtered)):
        sl=slice(36*(i+1),36*(i+2));A[:36,sl]=-b;A[sl,:36]=-b.T
    return A

def early_power(z,filtered,t):
    x=np.r_[collective(z,1/3,1,0),np.zeros(144)]
    return np.linalg.norm((expm(-1j*t*star(filtered))@x)[36:])**2

def structure(k):return abs(np.exp(1j*S@k).mean())**2

def source_factor(z,k):return np.dot(S@z,np.exp(1j*S@k))

def ring_fourier(j,order):
    return np.fft.fft(np.array(j)[order])/np.sqrt(8)

def band_edge_source(z,u,v,w,filtered):
    """Actual Bloch band-edge source derivative, including receiver eigenvector change.

    Direct source on B from fixed A cell. Bloch sign is inherited from spatial_algebra.
    Gauge is parallel transport at zero. Returns band energy, amplitude at zero,
    full derivative and frozen-receiver contribution, and eigenvalue curvature tensor.
    """
    from scipy.linalg import eigh
    from spatial_algebra import bloch,offdiag
    e,V=eigh(bloch(np.zeros(3),filtered));g=V[:,0];g*=np.sign(g.sum())
    R=(V[:,1:]/(e[0]-e[1:]))@V[:,1:].T
    B=bonds(filtered);x=collective(z,u,v,w)
    f=np.r_[np.zeros(36),-np.einsum('ijk,j->k',B,x)]
    deriv=[];frozen=[];dg=[];h1=[]
    for i in range(3):
        h=offdiag(-1j*np.einsum('a,ajk->jk',S[:,i],B));h1.append(h)
        d=R@h@g;dg.append(d)
        df=np.r_[np.zeros(36),1j*np.einsum('a,ajk,j->k',S[:,i],B,x)]
        frozen.append(np.vdot(g,df));deriv.append(np.vdot(d,f)+np.vdot(g,df))
    curvature=np.array([[np.vdot(g,offdiag(np.einsum('a,ajk->jk',S[:,i]*S[:,j],B))@g).real+2*np.vdot(dg[i],h1[j]@g).real for j in range(3)] for i in range(3)])
    return e[0],np.vdot(g,f),np.array(deriv),np.array(frozen),curvature/2

def band_source_at(k,z,u,v,w,filtered):
    """Gauge align lowest eigenvector with its zero-momentum reference."""
    from scipy.linalg import eigh
    from spatial_algebra import bloch
    e0,V0=eigh(bloch(np.zeros(3),filtered));g0=V0[:,0];g0*=np.sign(g0.sum())
    e,V=eigh(bloch(k,filtered));g=V[:,0];ov=np.vdot(g0,g);g=g*ov.conjugate()/abs(ov)
    x=collective(z,u,v,w);f=np.r_[np.zeros(36),-np.einsum('a,ajk,j->k',np.exp(-1j*S@k),bonds(filtered),x)]
    return e[0],np.vdot(g,f)
