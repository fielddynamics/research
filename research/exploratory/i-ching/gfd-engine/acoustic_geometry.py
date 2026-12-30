"""Free release of a power modulation on the resolved background. See GEOMETRY.md."""
import numpy as np
from scipy.linalg import eigh, solve
from scipy.sparse import csr_matrix, block_diag
from scipy.integrate import solve_ivp
from acoustic import background,H,pairs,zero


def response(Q,k,axis=(1,0,0)):
    u,mu,L,D,_=background(Q)
    direction=np.array(axis)/np.linalg.norm(axis)
    B=H(1,k*direction)+L
    A=B+D
    ia=solve(A,np.eye(264),assume_a='pos')
    w2,V=eigh(B,ia)
    assert w2[0]>0 and w2[1]>.1
    inv=(u@ia@u).real
    weight=abs(u@ia@V)**2/inv
    assert abs(weight.sum()-1)<1e-11
    assert abs(weight@w2-(u@B@u).real/inv)<1e-11
    start=ia@u/(2*np.sqrt(Q)*inv)
    return np.sqrt(w2),weight,start


def periodic(N):
    # One pair per two x coordinates. Bond phase is exp(i k S_j,x).
    assert N%2==0 and N>=6
    h=H(0,zero).real
    cross=(H(1,zero).real-h)[:132,132:]
    signed=H(1,[np.pi/2,0,0]).imag[:132,132:]
    mat=block_diag([csr_matrix(h)]*(N//2),format='lil')
    for i in range(0,N,2):
        for side in [-1,1]:
            j=(i+side)%N
            r,s=132*i,132*j
            link=(cross+side*signed)/2
            mat[r:r+132,s:s+132]=link
            mat[s:s+132,r:r+132]=link.T
    return mat.tocsr()


def release(Q,N,epsilon,save=False):
    u,mu,L,D,_=background(Q)
    k=2*np.pi/N
    w,weight,seed=response(Q,k)
    M=periodic(N)
    ij=np.vstack([pairs+264*i for i in range(N//2)])
    z=np.tile(np.sqrt(Q)*u,N//2)
    phase=np.repeat(np.exp(1j*k*np.arange(N)),132)
    initial=np.tile(seed,N//2)*phase
    assert np.linalg.norm(M@initial-np.tile(H(1,[k,0,0])@seed,N//2)*phase)<1e-10
    def rhs(t,p):
        y=M@p-mu*p
        r=np.linalg.norm(p[ij],axis=1)/np.sqrt(2)
        assert r.max()<1
        y[ij]+=p[ij]*(r/(1-r))[:,None]
        return -1j*y
    assert np.linalg.norm(rhs(0,z))<1e-11
    tau=np.linspace(0,np.pi,33)
    time=tau/w[0]
    p0=(z+epsilon*initial.real).astype(complex)
    sol=solve_ivp(rhs,(0,time[-1]),p0,method='DOP853',t_eval=time,rtol=1e-11,atol=2e-13)
    assert sol.success
    power=abs(sol.y)**2
    assert np.ptp(power.sum(axis=0))<1e-8
    signal=4*(phase.real@power)/(N*epsilon)
    expected=weight@np.cos(np.outer(w,time))
    err=max(abs(signal-expected))
    print('period, Q amplitude, wave speed, fundamental weight, midpoint, end, max error',
          N,epsilon,w[0]/k,weight[0],signal[16],signal[-1],err,flush=True)
    if save:
        cells=power.reshape(N,132,-1).sum(axis=1)
        return dict(Q=Q,N=N,epsilon=epsilon,k=k,omega=w[0],weight=weight[0],
                    rows=[dict(t=t,full=x,linear=y,profile=((cells[:,i]-Q/2)*2/epsilon).tolist())
                          for i,(t,x,y) in enumerate(zip(time,signal,expected))])
    return err


def audit():
    for k in [.4,.2,.1,.05,.025,.0125]:
        w,a,_=response(6,k)
        print('k, speed, weight, RMS speed',k,w[0]/k,a[0],np.sqrt(a@(w*w))/k,flush=True)
    coarse=release(6,16,.12)
    fine=release(6,16,.06)
    assert fine<.35*coarse and fine<1e-3
    print('PASS nonlinear planar release and spectral sum rules')


if __name__=='__main__':
    audit()
