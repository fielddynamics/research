"""Bloch propagation on a stationary signed Yang Hui wave. See METRIC_TEST.md."""
import numpy as np
from scipy.optimize import brentq
from scipy.linalg import eigh, eigvals, solve

from mass_audit import matrices
from rectify import X, pairs

matrix = matrices('resolved')


def H(k):
    return matrix(1, np.asarray(k))


def background(a=.25):
    """Stationary branch, signed A0 amplitude a, unit contact and bond."""
    if not (0 <= a < 1):
        raise ValueError('Use 0 <= a < 1')
    def gap(t):
        return 2/3+2*t-2/t+a*t/(1-a*t)-a/(1-a)
    t=brentq(gap, .5, 1, xtol=1e-15)
    mu=7/3-2*t+a/(1-a)
    z=X@np.array([a,a*t,-a*t,-a])
    r=abs(z)
    f=r/(1-r)
    B=np.zeros((264,264))
    for p,q in pairs:
        B[p,p]=B[q,q]=r[p]/(4*(1-r[p])**2)
        B[p,q]=B[q,p]=-B[p,p]
    return mu,z,f,B


def generator(k,parameters):
    mu,z,f,B=parameters
    A=H(k)+np.diag(f-mu)+B
    # H(-k)* == H(k), complex conjugation here means entrywise conjugation.
    return np.block([[A,B],[-B,-A]])


def tensor(a):
    """Return lab frequency, 3×3 tensor and full linearized spectrum at Γ."""
    zero=np.zeros(3)
    mu,z,f,B=parameters=background(a)
    h=H(zero).real
    e,v=eigh(h+np.diag(f))
    u=np.r_[v[:,0],np.zeros(264)]
    M=generator(zero,parameters).real
    w=e[0]-mu
    assert np.linalg.norm(M@u-w*u)<1e-11
    assert np.linalg.norm(M.T@u-w*u)<1e-11
    omega=eigvals(M)
    assert np.count_nonzero(abs(omega-w)<1e-7)==1
    # T[:,i] = sin(pi*T[:,i]/2) and T[:,i]*T[:,j] = T[:,k] if distinct.
    first=np.array([H(k*np.pi/2).imag for k in np.eye(3)])
    drive=np.vstack([(first@u[:264]).T,np.zeros((264,3))])
    D=-drive.T@solve(M-w*np.eye(len(M))+np.outer(u,u),drive)
    for i,j in np.ndindex(3,3):
        hop=h if i==j else first[3-i-j]
        D[i,j]-=u[:132]@hop[:132,132:]@u[132:264]
    assert np.max(abs(D-np.eye(3)*D.trace()/3))<1e-12
    return e[0],D,omega


def finite_k(a,ref,ray):
    """Check the dispersion through the squared frequency on 264 coordinates."""
    mu,z,f,B=background(a)
    ray=np.array(ray)/np.linalg.norm(ray)
    def at(h):
        m=H(ray*h)+np.diag(f-mu)
        spectrum=eigvals(m@(m+2*B))
        target=(ref-mu)**2
        y=spectrum[np.argmin(abs(spectrum-target))]
        assert abs(y.imag)<1e-9 and abs(y.real-target)<.1
        return (mu-np.sqrt(y.real)-ref)/h**2
    return (4*at(.01)-at(.02))/3


def live(a):
    """Check the stationary carrier and a perturbed trajectory via the JS solver."""
    from memory_audit import js
    from scipy.sparse import csr_matrix
    from scipy.sparse.linalg import expm_multiply
    mu,z,f,B=parameters=background(a)
    time=.625
    # A channel-dependent phase perturbation on B₀; this is a probe only.
    seed=np.zeros_like(z)
    seed[64:128]=z[64:128]*np.tile(np.repeat([1,-1,0,0],4),4)
    runs=js("""
    const m=require('./mass'), z=%s, seed=%s
    console.log(JSON.stringify([0,1e-5,-1e-5].map(eps=>{
        const q=m.periodic('resolved',1,1)
        q.x.set(z)
        q.y.set(seed.map(x=>x*eps))
        q.step(%s)
        return [Array.from(q.x),Array.from(q.y)]
    })))
    """%(z.tolist(),seed.tolist(),time))
    wave,plus,minus=np.array(runs)
    lab=lambda v: v[0]+1j*v[1]
    assert np.linalg.norm(lab(wave)-np.exp(-1j*mu*time)*z)<2e-10
    response=lab(plus-minus)*np.exp(1j*mu*time)/2e-5
    M=generator(np.zeros(3),parameters)
    direct=expm_multiply(-1j*time*csr_matrix(M),1j*np.r_[seed,-seed])[:264]
    err=np.linalg.norm(response-direct)
    assert err<1e-8
    print('a',a,'JS finite-difference tangent error',err)


def run():
    for a in [0,.1,.25,.4]:
        mu,z,f,B=background(a)
        assert np.linalg.norm(H(np.zeros(3))@z+(f-mu)*z)<1e-11
        e,D,omega=tensor(a)
        errors=[abs(finite_k(a,e,v)-D[0,0]) for v in ([1,0,0],[1,2,3])]
        print('a b Q mu lab D maxGrowth maxDispersionError',a,max(abs(z[64:128])),
              z@z,mu,e,D[0,0],max(omega.imag),max(errors),flush=True)
        assert max(errors)<1e-7
        if a:
            assert max(omega.imag)>.01
            live(a)
        else:
            assert max(omega.imag)<1e-9


if __name__=='__main__':
    run()
