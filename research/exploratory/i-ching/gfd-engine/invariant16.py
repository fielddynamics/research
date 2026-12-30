"""Power, energy and bond-current tests on the lowest periodic branch. See INVARIANT16.md."""
import numpy as np
from scipy.linalg import solve
from acoustic import background, H, zero, pairs
from acoustic_geometry import periodic
from mass_audit import T

Q=6.
u,mu,L,D,_=background(Q)
z=u*np.sqrt(Q)
B0=H(1,zero).real+L
V=H(1,zero).real-H(0,zero).real
frozen=-u@V@u/2
# H'(k=0) / i for the three Cartesian components
tangent=np.array([H(1,np.pi*e/2).imag for e in np.eye(3)])
b=frozen-(tangent[0]@u)@solve(B0+np.outer(u,u),tangent[0]@u,assume_a='pos')


def currents(k,centered=False):
    """Three columns, each the source conjugate to the midpoint power current."""
    # Isolate each port by Walsh inversion of total and first moments.
    value=np.zeros((264,3),complex)
    for s in T:
        port=(V[:132,132:]+np.einsum('i,ijk->jk',s,tangent[:,:132,132:]))/4
        phase=np.exp(1j*(k@s)/2)
        value[:132]+=2*(1 if centered else phase)*np.outer(port@z[132:],s)
        value[132:]-=2*(phase.conjugate()**(2 if centered else 1))*np.outer(port.T@z[:132],s)
    return value


def sample(k,direction=(1.,0.,0.),centered=False):
    n=np.array(direction)/np.linalg.norm(direction)
    B=H(1,k*n)+L
    A=B+D
    n0=2*z
    reduced=B@z
    E=mu*n0+reduced
    p=np.column_stack((n0,E,reduced))
    r=(p.conj().T@solve(A,p,assume_a='pos')).real
    J=currents(k*n,centered)
    j=J.conj().T@solve(B,J,assume_a='pos')
    div=-2*reduced
    d=(div.conj()@solve(B,div,assume_a='pos')).real
    assert abs(d-4*(z@B@z).real)<1e-11
    if n[0]==1 and not centered:
        assert np.linalg.norm(div+2j*np.sin(k/2)*J[:,0])<1e-11
        assert abs(d-4*np.sin(k/2)**2*j[0,0])<1e-10
    return dict(k=k,power=float(r[0,0]),energy=float(r[1,1]),reduced=float(r[2,2]),
                longitudinal=float((n@j@n).real),
                transverse=float((j.trace().real-(n@j@n).real)/2),
                divergence=float(d)),j


def metadata():
    return dict(Q=Q,mu=float(mu),b=float(b),frozen=float(frozen),
                rows=[sample(k)[0] for k in (.005,.01,.02,.05,.1,.2,.4)])


def independent():
    # Circular slab with eight successive layers. Vary both quadratures
    # and compare first harmonics of raw site records to Bloch derivatives.
    N=8
    k=2*np.pi/N
    phase=np.exp(1j*k*np.arange(N))
    m=periodic(N)
    rng=np.random.default_rng(1601)
    x,y=rng.normal(size=(2,264))+1j*rng.normal(size=(2,264))
    ij=np.vstack([pairs+i*264 for i in range(N//2)])
    w=np.tile(z,N//2)
    phaseFull=np.repeat(phase,132)
    d=(np.tile(x,N//2)*phaseFull).real+1j*(np.tile(y,N//2)*phaseFull).real
    def read(v):
        q=abs(v)**2
        e=(v.conj()*(m@v)).real
        r=np.linalg.norm(v[ij],axis=1)/np.sqrt(2)
        e[ij]+=2*(-np.log1p(-r)-r-r*r/2)[:,None]
        p=phaseFull.conj()
        flux=0j
        for l in range(N):
            a,b=132*l,132*((l+1)%N)
            flux+=np.conj(phase[l]*np.exp(1j*k/2))*(-2*np.imag(
                np.vdot(v[a:a+132],m[a:a+132,b:b+132]@v[b:b+132])))
        return 4/N*np.array([p@q,p@e,flux])
    eps=1e-5
    measured=(read(w+eps*d)-read(w-eps*d))/(2*eps)
    vec=k*np.eye(3)[0]
    expected=[2*z@x,np.vdot(2*mu*z+(H(1,vec)+L)@z,x),np.vdot(currents(vec)[:,0],y)]
    err=np.max(abs(measured-expected))
    print('Independent site finite difference error',err)
    assert err<2e-7


def run():
    independent()
    meta=metadata()
    print('b and frozen b',b,frozen)
    for row in meta['rows']: print(row)
    for ray in ([1,0,0],[1,1,1],[1,2,3],[3,-2,1]):
        n=ray/np.linalg.norm(ray)
        a,j=sample(.005,n)
        ref=4*Q*((frozen-b)*np.eye(3)+b*np.outer(n,n))
        assert np.max(abs(j-ref))<1e-4
        assert abs(a['energy']/a['power']-mu**2)<1e-4
        d2=sample(.01,n)[0]['divergence']
        assert abs((4*a['divergence']/.005**2-d2/.01**2)/3-4*Q*frozen)<1e-7
        center=sample(.005,n,True)[1]
        assert np.max(abs(center-ref))<.02
        assert a['reduced']<1e-4
    print('PASS longitudinal identity and both scalar and vector limits')


if __name__=='__main__':
    run()
