"""Signed beat response to a static energy-template drive. See GRAVITY18.md."""
import numpy as np
from scipy.linalg import solve,eigvalsh
from scipy.sparse import bmat,csr_matrix,diags
from scipy.sparse.linalg import expm_multiply
from acoustic import H,pairs,zero,background
from rectify import X

Q=6.
u,mu,L,D,_=background(Q)
z=u*np.sqrt(Q)
V=X/np.sqrt(24.)
B0=H(1,zero).real+L
K=V.T@B0@V
assert np.linalg.norm(B0@V-V@K)<1e-11 and np.linalg.norm(D@V)<1e-11

def generator(A,B):
    return bmat([[None,csr_matrix(B)],[-csr_matrix(A),None]],format='csr')

def derivative(dx):
    a=z[pairs]
    da=dx[pairs]
    r=np.linalg.norm(a,axis=1)/np.sqrt(2)
    dr=(a*da).sum(axis=1)/(2*r)
    df=np.zeros_like(dx)
    df[pairs]=(dr/(1-r)**2)[:,None]
    dB=np.diag(df)
    dA=dB.copy()
    # Every pair has D = a a^T / (2r(1-r)^2). Extend real derivative linearly.
    dg=dr*(2/(1-r)-1/r)
    block=da[:,:,None]*a[:,None,:]+a[:,:,None]*da[:,None,:]+dg[:,None,None]*a[:,:,None]*a[:,None,:]
    dA[pairs[:,:,None],pairs[:,None,:]]+=block/(2*r*(1-r)**2)[:,None,None]
    return dA,dB

def launch(s):
    return np.r_[1.,0.,0.,s,np.zeros(4)]

def event(s):
    return np.pi/np.hypot(4,K[0,0]-K[1,1]+s*2/3)

def response(k,ray=(1.,0.,0.)):
    B=H(1,k*np.asarray(ray)/np.linalg.norm(ray))+L
    A=B+D
    src=2*mu*z+B@z
    dx=solve(A,src,assume_a='pos')
    dA,dB=derivative(dx)
    # 8 real uniform quadrature amplitudes feed one 528-dimensional Fourier harmonic.
    M=bmat([[generator(K,K),None],[generator(dA@V,dB@V),generator(A,B)]],format='csr')
    out={'k':k,'phase':float(k*k*(u@solve(B,u,assume_a='pos')).real)}
    for s,label in [(1,'Plus'),(-1,'Minus')]:
        T=event(s)
        y=expm_multiply(M*T,np.r_[launch(s),np.zeros(528)])
        def read(y):
            return y[[1,5]],y[8:].reshape(2,264)@V[:,1]
        p,dp=read(y)
        v,dv=read(M@y)
        assert abs(p@v)<1e-10
        delta=-(dp@v+p@dv)/(4*T)
        out[label.lower()]=float(delta.real)
        out['pole'+label]=float(k*k*delta.real)
        gap=K[0,0]-K[1,1]+s*2/3
        contrast=np.diag(V.T@dB@V)@np.array([1,-1,-1,1])/2
        out['proxy'+label]=float((gap*contrast/(16+gap**2)).real)
    return out

def metadata():
    return dict(rows=[response(k) for k in [.001,.002,.005,.01,.02,.05,.1]])

def plane(N=16):
    """Real-space check with no Bloch differentiation and event detection."""
    from scipy.integrate import solve_ivp
    from scipy.sparse import coo_matrix
    from scipy.sparse.linalg import spsolve
    from acoustic_geometry import periodic
    h=periodic(N)
    k=2*np.pi/N
    base=np.tile(z,N//2)
    cos=np.repeat(np.cos(k*np.arange(N)),132)
    ij=np.vstack([pairs+i*264 for i in range(N//2)])
    n=h.shape[0]
    def amplitude(x):
        a=x[ij]
        r=np.linalg.norm(a,axis=1)/np.sqrt(2)
        shift=np.zeros(n)
        shift[ij]=(r/(1-r))[:,None]
        D=a[:,:,None]*a[:,None,:]/(2*r*(1-r)**2)[:,None,None]
        delta=coo_matrix((D.ravel(),(ij.repeat(2,axis=1).ravel(),np.tile(ij,(1,2)).ravel())),shape=h.shape)
        B=h+diags(shift-mu)
        return B+delta,B
    _,B=amplitude(base)
    # Differentiate sum of site energies weighted by the standing cosine.
    src=2*mu*cos*base+B@(cos*base)
    assert abs(base@src)<1e-10
    def measure(eps):
        x=base.copy()
        for _ in range(4):
            A,B=amplitude(x)
            f=B@x-eps*src
            if np.linalg.norm(f)<1e-11:
                break
            x-=spsolve(A,f)
        assert np.linalg.norm(f)<1e-11
        T=generator(A,B)
        def peak(_,y):
            return 2*((y.reshape(2,-1)[:,:264]@V[:,1])@((T@y).reshape(2,-1)[:,:264]@V[:,1]))
        peak.direction=-1
        peak.terminal=True
        rates=[]
        for s in [1,-1]:
            start=np.tile(V@launch(s)[:4],N//2)
            result=solve_ivp(lambda t,y:T@y,(0,.94),np.r_[start,np.zeros(n)],method='DOP853',
                             rtol=1e-12,atol=1e-14,max_step=.02,events=peak)
            assert result.success and len(result.t_events[0])==1
            rates.append(-np.log(result.t_events[0][0]))
        return np.array(rates)
    eps=1e-6
    observed=(measure(eps)-measure(-eps))/(2*eps)
    q=response(k)
    expected=np.array([q['plus'],q['minus']])
    print('Independent stationary slab',N,'k',k,'measured',observed,'predicted',expected)
    assert max(abs(observed-expected))<1e-6

def audit():
    from metric16 import clocks
    assert min(eigvalsh(B0+D))>.01
    assert max(abs((B0+D)@z-D@z))<1e-11
    eps=1.e-4
    a,b=clocks(Q+eps),clocks(Q-eps)
    # Along the uniform family A(0) dz/dmu = z.
    dQ=2*z@solve(B0+D,z,assume_a='pos')
    limit=mu*dQ/eps*np.array([np.log(a[key]/b[key]) for key in ['plus','minus']])
    print('Limit from uniform clocks',limit)
    for row in metadata()['rows']: print(row)
    for ray in ([1,0,0],[1,1,1],[1,2,3],[-1,2,0]):
        v,w=[response(k,ray) for k in [.001,.002]]
        assert max(abs(limit-[v['plus'],v['minus']]))<2e-6
        assert abs(v['proxyPlus']-v['plus'])<1.e-6 and abs(v['proxyMinus']-v['minus'])<1.e-6
        assert abs(v['phase']/w['phase']-1)<1.e-5
        assert max(abs(v[key]/w[key]-.25) for key in ['polePlus','poleMinus'])<1e-5
    plane()
    print('PASS signed beat timing, uniform derivative, four directions and independent static slab')

if __name__=='__main__':
    audit()
