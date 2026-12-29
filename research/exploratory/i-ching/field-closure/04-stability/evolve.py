"""Full nonlinear tests and finite-time transverse evolution for the unit Study 22 model."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
import cell as c
from scipy.integrate import solve_ivp
from scipy.linalg import block_diag
from math import sqrt
from study import H
W=np.array(c.words)
V=np.column_stack([c.R@(c.chi*(W[:,2]==t)) for t in c.D])
had=c.TA
U=V@had[:,1:]/np.sqrt(32)
K=c.K.astype(complex)

def embed(t):
    Y=np.zeros((60,6),int)
    Y[:24,:4]=c.chi[:,None]*(W==t)
    Y[24:36,4]=Y[36:48,5]=V[:,t]
    c.equal(c.K@Y,Y@np.array(H,int))
    c.equal(Y.T@Y,6*c.eye(6))
    return Y

def grad(y):
    z=y[:24].reshape(12,2)
    r=np.sqrt(np.mean(abs(z)**2,axis=1))
    assert max(r)<1.
    f=K@y
    f[:24]+=np.repeat(r/(1-r),2)*y[:24]
    return f,r

def rhs(t,y):
    return -1j*grad(y)[0]

def energy(y):
    r=grad(y)[1]
    return np.vdot(y,K@y).real + 4*sum(-r-np.log1p(-r)-r*r/2)

def integrate(y,times,tol=1.e-12):
    sol=solve_ivp(rhs,(0,times[-1]),y,method='DOP853',t_eval=times,rtol=tol,atol=tol*.01)
    assert sol.success
    for state in sol.y.T:
        assert abs(energy(state)-energy(y))<2000*tol
        assert abs(np.linalg.norm(state)-np.linalg.norm(y))<300*tol
    return sol.y

def exact_mode():
    gamma=sqrt(sqrt(3)-1)
    b=(1+sqrt(3))/2
    x=np.array([1+3*b,0,-1-2*b,-b,-b,1.])
    # 1+3b=(5+3sqrt3)/2
    y=-np.array([1+3*b,b,-1-b,-3*b,1,1])/gamma
    times=np.arange(9)
    ref=.5*c.signed.astype(complex)
    stable=integrate(ref,times)
    assert abs(stable-ref[:,None]*np.exp(-1j*times)).max()<1e-10
    print('Half-capacity signed orbit, max unperturbed triangle coefficient',
          np.max(abs(V.T@stable[36:48])/6))
    print('oriented seed     time     |cB|        gain      predicted   relative mode error')
    for t in c.D:
        Y=embed(t)
        mode=Y@(x+1j*y)
        assert abs(np.vdot(c.signed,mode))<1.e-12
        for eps in (1.e-7,1.e-8):
            state=integrate(ref+eps*mode,times,1.e-13)
            a,bB=[V[:,t]@state[j:j+12]/6 for j in (24,36)]
            expected=np.exp(gamma*times)
            delta=state*np.exp(1j*times)-ref[:,None]
            err=np.linalg.norm(delta-eps*mode[:,None]*expected,axis=0)/(np.linalg.norm(mode)*eps*expected)
            gain=abs(bB/bB[0])
            assert max(err)<.005
            assert max(abs(gain/expected-1))<.005
            predicted=12*(1+b)/gamma*eps**2*expected**2
            assert max(abs(12*(a.conj()*bB).imag/predicted-1))<.01
            if t==0:
                for i in (0,2,4,6,8):
                    print(f'{eps:10.1e}       {i:3d}    {abs(bB[i]):.6g}  {gain[i]:10.6f}  {expected[i]:10.6f}   {err[i]:.2g}')
    print('Four orientations and the quadratic current checked.')

def projections():
    perm=[]
    for a in c.D:
        def trans(xs):
            return c.eye(len(xs))[:,[xs.index(tuple(i^a for i in w)) for w in xs]]
        pair=trans(c.pairs)
        tips=trans([(i,) for i in c.D])
        perm.append(block_diag(trans(c.words),pair,pair,tips,tips,np.diag(had[a])))
    proj=np.einsum('sa,sij->aij',had,np.array(perm))/4
    out=[]
    for a,p in enumerate(proj):
        vals,Q=np.linalg.eigh(p)
        Q=Q[:,vals>.5]
        assert Q.shape==(60,15)
        assert np.max(abs(Q@Q.T-p))<1e-13
        assert np.max(abs(p@K-K@p))<1e-13
        if a:
            assert np.max(abs(p[36:48,36:48]@U[:,a-1]-U[:,a-1]))<1e-13
        out.append(Q)
    return out

def variation(y,X):
    z=y[:24].reshape(12,2)
    dz=X[:24].reshape(12,2,-1)
    r=np.sqrt(np.mean(abs(z)**2,axis=1))
    out=K@X
    dR=(z.conj()[:,:,None]*dz).real.sum(axis=1)/(2*np.where(r>0,r,1)[:,None])
    dN=r[:,None,None]/(1-r[:,None,None])*dz+z[:,:,None]*dR[:,None,:]/(1-r[:,None,None])**2
    out[:24]+=dN.reshape(24,-1)
    return -1j*out

def tangent_check():
    rng=np.random.default_rng(519)
    y=.16*(rng.normal(size=60)+1j*rng.normal(size=60))
    X=rng.normal(size=(60,5))+1j*rng.normal(size=(60,5))
    dx=1.e-6
    numerical=np.column_stack([(rhs(0,y+dx*x)-rhs(0,y-dx*x))/(2*dx) for x in X.T])
    assert abs(numerical-variation(y,X)).max()<2.e-9

def ordinary(tol,pr):
    # Evolve the background and all 90 real tangent directions of nontrivial characters.
    Q=projections()
    y=c.initial(0)
    X=np.hstack([np.hstack([p,1j*p]) for p in Q[1:]])
    def fun(t,Y):
        y=Y[:60]
        return np.r_[rhs(t,y),variation(y,Y[60:].reshape(60,-1)).ravel()]
    times=[.32,1,2,4,8,12,16,24,32]
    sol=solve_ivp(fun,(0,times[-1]),np.r_[y,X.ravel()],method='DOP853',dense_output=False,
                  t_eval=np.linspace(0,32,801),rtol=tol,atol=.01*tol)
    assert sol.success
    peak=np.sqrt(np.mean(abs(sol.y[:24].reshape(12,2,-1))**2,axis=1)).max()
    tri=np.max(abs(V.T@sol.y[36:48]))/6
    assert tri<1e-10
    if pr:
        print('Real input: max radius on 801 sample times',peak,'max |cB|',tri)
        print('time      sector gains 1,2,3          TetB triangle-read gains 1,2,3')
    data=[]
    for t in times:
        y=sol.y[:60,round(25*t)]
        J=sol.y[60:,round(25*t)].reshape(60,90)
        gains=[]
        curves=[]
        assert np.linalg.norm(y-Q[0]@(Q[0].T@y))<1e-9
        for i in range(3):
            sub=J[:,30*i:30*(i+1)]
            A=Q[i+1].T@sub
            assert np.linalg.norm(sub-Q[i+1]@A)<1.e-8
            AJ=np.vstack((A.real,A.imag))
            sig=np.linalg.svd(AJ,compute_uv=False)
            assert abs(sig*sig[::-1]-1).max()<5.e-7
            gains.append(sig[0])
            B=U[:,i]@sub[36:48]
            curves.append(np.linalg.norm(np.vstack((B.real,B.imag)),ord=2))
        if pr: print(f'{t:5.2f}',*(f'{x:10.5f}' for x in gains+curves))
        data.append(gains+curves)
    return np.array(data)

def pulse():
    import study as s
    from scipy.linalg import expm
    T=np.arange(0.,15.,2.)
    hm=np.array(s.H-s.C,float)
    hp=hm+2*np.array(s.D,float)
    zero=np.zeros((6,6))
    op=np.block([[zero,hm],[-hp,zero]])
    u0=np.zeros(12)
    u0[9]=.5
    gamma=sqrt(sqrt(3)-1)
    asympt=gamma*(5*sqrt(3)-6)/312*sqrt(1+1/gamma**2)
    lin=np.array([expm(t*op)@u0 for t in T])
    pred=lin[:,5]+1j*lin[:,11]
    assert abs(abs(pred[-1])/(asympt*np.exp(gamma*T[-1]))-1)<.001
    start=.5*c.signed.astype(complex)
    print("Aperture-only phase step with empty chambers")
    print("delta    t         |cB|       |cB|/delta   BdG prediction/delta   2 Im <A,B>")
    for dt in (1.e-6,1.e-7):
        for t in c.D:
            seed=start.copy()
            seed[:24]*=np.exp(1j*dt*(W[:,3]==t))
            assert abs(energy(seed)-energy(start))<1.e-13
            sol=integrate(seed,T,1.e-13)
            assert np.linalg.norm(sol[24:,0])==0
            a,b=[V[:,t]@sol[j:j+12]/6 for j in (24,36)]
            current=12*(a.conj()*b).imag
            err=abs(b*np.exp(1j*T)-dt*pred)/np.maximum(dt,dt*abs(pred))
            assert max(err)<.012
            assert current[-1]>0
            if t==0:
                for j in (0,2,4,6,7):
                    print(f"{dt:g}  {T[j]:3.0f} {abs(b[j]):14.8g}   {abs(b[j])/dt:12.8g}   {abs(pred[j]):12.8g}       {current[j]:.8g}")
    print('ln(2)/gamma',np.log(2)/gamma,'exp(-gamma)',np.exp(-gamma))

def late_control():
    # For eta=1 the first and second basis amplitudes label opposite pairs.
    # The third and fourth always appear jointly, with the same RMS.
    H6=np.array(H,complex)
    def eqn(t,s):
        f=H6@s
        r34=np.linalg.norm(s[2:4])/sqrt(2)
        r=np.array([abs(s[0]),abs(s[1]),r34,r34])
        assert max(r)<1.
        f[:4]+=s[:4]*r/(1-r)
        return -1j*f
    Y=embed(0)
    init=.5*np.array([1,1,1,np.exp(1.e-7j),0,0])
    test=np.array([.2+.3j,-.3j,-.18-.15j,.16j,.2,-.4])
    assert np.linalg.norm(rhs(0,Y@test)-Y@eqn(0,test))<1.e-13
    T=np.arange(0,33,2.)
    def run(tol):
        s=solve_ivp(eqn,(0.,32.),init,t_eval=T,method='DOP853',rtol=tol,atol=.01*tol)
        assert s.success
        return s.y
    r=run(1e-13)
    coarser=run(2e-12)
    assert np.max(abs(r-coarser))<3.e-5
    s=integrate(Y@init,T,2.e-13)
    j=12*(r[4].conj()*r[5]).imag
    print('Late phase test on the exact invariant subspace')
    print('t   |cB|        B-to-A current       max difference to unconstrained 60-vector')
    for k in range(7,len(T)):
        print(f'{T[k]:.0f}  {abs(r[5,k]):.8g}    {j[k]:.8g}        {max(abs(Y@r[:,k]-s[:,k])):.4g}')
    assert j[11]>0 and j[12]<0
    assert abs(Y@r[:,:11]-s[:,:11]).max()<1.e-6
    # Compare growth sectors on the full half-capacity signed orbit.
    hm=c.K-np.diag([0]*24+[1]*36)
    hp=hm+2*block_diag(c.eye(24)-c.R.T@c.R/2,np.zeros((36,36)))
    for i,Q in enumerate(projections()):
        eig=np.linalg.eigvals(-(Q.T@hm@Q)@(Q.T@hp@Q))
        largest=max(np.emath.sqrt(eig).real)
        print('Full orbit sector',i,'largest growth rate',round(largest,9))
        if i: assert abs(largest-sqrt(sqrt(3)-1))<1e-10


if __name__=='__main__':
    exact_mode()
    pulse()
    tangent_check()
    late_control()
    fast=ordinary(1.e-9,False)
    slow=ordinary(5.e-12,True)
    print('Max relative change under solver refinement',np.max(abs(fast/slow-1)))
    assert abs(fast/slow-1).max()<1e-6
