"""Nonuniform stationary wave of period four on the resolved diamond lattice."""
import numpy as np
from scipy.linalg import eigh, solve
from acoustic import H, pairs

k0=np.array([np.pi/2,0,0])
U=np.r_[np.ones(132),1j*np.ones(132)]
def matrix(delta=(0.,0.,0.)):
    return U.conj()[:,None]*H(1,k0+delta)*U[None,:]


def shifts(z):
    a=z[pairs]
    r=np.linalg.norm(a,axis=1)/np.sqrt(2.)
    assert r.max()<1
    f=np.zeros_like(z)
    f[pairs]=(r/(1-r))[:,None]
    D=np.zeros((264,264))
    D[pairs[:,:,None],pairs[:,None,:]]=a[:,:,None]*a[:,None,:]/(2*np.maximum(1e-30,r)*(1-r)**2)[:,None,None]
    return np.diag(f),D


def background(Q=6.):
    """Unit real carrier, frequency, diagonal shift minus frequency, radial correction."""
    assert Q>0
    h=matrix().real
    w,V=eigh(h,subset_by_index=[0,1])
    _,R=eigh(V[:132].T@V[:132])
    z=np.sqrt(Q)*V@R[:,-1]
    if z[128]<0:
        z=-z
    mu=w[0]
    for _ in range(20):
        F,D=shifts(z)
        L=F-mu*np.eye(264)
        residual=(h+L)@z
        if np.linalg.norm(residual)<5e-13 and abs(z@z-Q)<5e-13:
            return z/np.sqrt(Q),mu,L,D
        aug=np.block([[h+L+D,z[:,None]],[z[None,:],np.zeros((1,1))]])
        step=solve(aug,np.r_[residual,(z@z-Q)/2],assume_a='sym')
        z-=step[:-1]
        mu+=step[-1]
    raise AssertionError('No convergence')


def metadata():
    from scipy.linalg import eig
    from scipy.integrate import solve_ivp
    from acoustic_geometry import periodic
    Q=6.
    N=24
    k=2*np.pi/N
    epsilon=1e-4
    u,mu,L,D=background(Q)
    B=matrix([k,0,0])+L
    A=B+D
    val,V=eig(B@A)
    j=np.argmax(val.imag)
    omega=np.sqrt(val[j])
    x=V[:,j]*np.exp(-1j*np.angle(V[128,j]))
    assert abs(x[128])>1e-6
    y=A@x/(1j*omega)
    assert np.linalg.norm(B@y+1j*omega*x)<1e-9
    assert .01<omega.imag<.02
    M=periodic(N)
    ij=np.vstack([pairs+264*i for i in range(N//2)])
    signs=np.repeat(np.tile([1,-1,-1,1],N//4),132)
    phase=np.repeat(np.exp(1j*k*np.arange(N)),132)
    def extend(v):
        return signs*np.tile(v,N//2)
    z=extend(u)*np.sqrt(Q)
    perturb=(phase*extend(x)).real+1j*(phase*extend(y)).real
    perturb*=np.linalg.norm(z)/np.linalg.norm(perturb)
    assert abs(z@perturb)<1e-10
    assert np.linalg.norm(M@(phase*extend(x))-phase*extend(matrix([k,0,0])@x))<1e-11

    def rhs(t,v):
        b=M@v-mu*v
        r=np.linalg.norm(v[ij],axis=1)/np.sqrt(2)
        assert r.max()<1
        b[ij]+=v[ij]*(r/(1-r))[:,None]
        return -1j*b
    assert np.linalg.norm(rhs(0,z))<1e-11
    times=np.linspace(0,100,21)
    def evolve(init):
        res=solve_ivp(rhs,[0,times[-1]],init.astype(complex),method='DOP853',t_eval=times,rtol=2e-11,atol=1e-13)
        assert res.success
        assert np.ptp(np.sum(abs(res.y)**2,axis=0))<1e-9
        return res.y.T
    control=evolve(z)
    out=evolve((z+epsilon*perturb)/np.sqrt(1+epsilon**2))
    def err(v):
        return np.linalg.norm(v-z,axis=1)/np.linalg.norm(z)
    reference=err(control)
    error=err(out)
    linear=epsilon*np.exp(omega.imag*times)
    assert reference.max()<1e-8
    assert np.max(abs(error/linear-1))<.001
    def profile(v):
        return np.sum(abs(v.reshape(N,132))**2,axis=1).tolist()
    return dict(Q=Q,mu=float(mu),N=N,k=k,growth=float(omega.imag),epsilon=epsilon,initial=profile(z),
                rows=[dict(t=t,reference=a,error=b,linear=c,profile=profile(v))
                      for t,a,b,c,v in zip(times,reference,error,linear,out)])


if __name__=='__main__':
    from reference.gfd64.model import chi
    for Q in (1.,3.,6.,12.):
        u,mu,L,D=background(Q)
        assert abs(u@u-1)<1e-12 and np.linalg.norm((matrix()+L)@u)<1e-12
        shell=np.sqrt(Q)*u.reshape(2,132)[:,:128].reshape(2,2,64)
        assert np.max(abs(shell@chi))<1e-11
        assert np.max(abs(shell[1]@(chi**2)))<1e-10
        print("active Pascal support power by site",np.sum((shell*chi)**2,axis=(1,2)))
        print('power, frequency, even share',Q,mu,u[:132]@u[:132])
    a=metadata()
    print('growth',a['growth'])
    for r in a['rows'][::4]:
        print('time, stationary drift, perturbed deviation, linear prediction',r['t'],r['reference'],r['error'],r['linear'])
    print('PASS stationary profile and nonlinear sideband growth')
