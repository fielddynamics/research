"""Exact reduction and reachability bound, then numerical observations.
Run python -B check.py with numpy and scipy. No network or external files.
"""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from math import isqrt, sqrt, log1p
import numpy as np
from scipy.integrate import solve_ivp
import cell as c

if not __debug__: raise RuntimeError("Assertions must be enabled")

W = np.zeros((60,5), int)
for n,(i,j,k,l) in enumerate(c.words):
    W[n,[i^j,i^k,i^l].index(2)] = c.chi[n]
W[24:36,3] = W[36:48,4] = c.initial(0).real[36:48]
H = np.array([[-1,1,0,0,0],[1,-2,1,0,-1],[0,1,-1,0,1],
              [0,0,0,1,-1],[0,-1,1,-1,1]])
c.equal(W.T@W,8*np.eye(5, dtype=int))
c.equal(c.K@W,W@H)
c.equal(W[:,4],c.initial(0))
c.equal(W[:,:3].sum(1),c.signed)
# Delta = 6 |d|²+2 |v|²+|A|²+|B|². The residual quadratic
# form is bounded by 3 Delta - (648/25) |d|² by a Schur complement.
G = np.array([[11,0,2],[0,2,1],[2,1,2]],int)
c.equal(G@np.array([3,2,-4]),np.array([25,0,0]))
assert 27*25-9*3==648
print('Exact linear reduction, input and signed line checked')

# Interval proof using directed rounding on fixed-point integers.
S = 10**16
def ceil(n,d): return -((-n)//d)
def D_upper(z):
    power = S
    accum = 0
    for k in range(1,101):
        power = ceil(power*z,S)
        if k>=3: accum += ceil(power,k)
    return accum + ceil(power*z,101*(S-z))

def certificate():
    a = 55*S//100
    upper = 79835*S//100000
    assert 3*(upper-a)**2 > 2*(S*S-3*a*a)
    assert 2*a-upper > 30*S//100
    step = S//40000
    maximum = 0
    for lo in range(30*S//100, upper, step):
        hi = lo+step
        gap = max(0,a-hi,lo-a)
        y = isqrt((S*S-lo*lo)//2)+1
        val = 3*S-9*a*a//S - (162*gap*gap)//(25*S) + 2*D_upper(hi)+4*D_upper(y)
        maximum = max(maximum,val)
    print('Upper bound for normalized energy if |alpha| >= 0.55',maximum/S)
    assert maximum < S
    print('Minimum distance to any signed state relative to input', sqrt(1-3*.55**2))
    print('Minimum distance to eta=1 half-radius orbit relative to input',sqrt(1.75-3*.55))

def D(x):
    return -x-np.log1p(-x)-.5*x*x

def gradient(z,eta):
    a,b,d = z[:3]
    m,w = (b-d)/2,(b+d)/2
    r,t = sqrt(eta)*abs(a), sqrt(abs(m)**2+eta*abs(w)**2)
    assert max(r,t)<1
    f = H@z
    f[0] += eta*a*r/(1-r)
    f[1] += (m+eta*w)*t/(1-t)
    f[2] += (-m+eta*w)*t/(1-t)
    return f

def test():
    rng=np.random.default_rng(221)
    for eta in (0,.5,1):
        for _ in range(6):
            z=.15*(rng.normal(size=5)+1j*rng.normal(size=5))
            y=W@z
            q=y[:24].reshape(12,2)
            m,d=(q[:,0]+q[:,1])/2,(q[:,0]-q[:,1])/2
            r=np.sqrt(abs(m)**2+eta*abs(d)**2)
            f=c.K@y
            f[:24]+=(np.column_stack([m+eta*d,m-eta*d])*(r/(1-r))[:,None]).ravel()
            assert np.max(abs(f-W@gradient(z,eta)))<2e-14
    print('Full nonlinear intertwining passed at 18 test states')

def run(eta,rtol,T=128):
    times=np.linspace(0,T,T*100+1)
    sol=solve_ivp(lambda t,z:-1j*gradient(z,eta),(0,T),np.array([0,0,0,0,1],complex),
                  method='DOP853',rtol=rtol,atol=.01*rtol,t_eval=times)
    assert sol.success
    z=sol.y
    alpha=abs(z[:3].mean(0))
    r=sqrt(eta)*abs(z[0])
    t=np.sqrt(abs(z[1]-z[2])**2+eta*abs(z[1]+z[2])**2)/2
    N=(abs(z)**2).sum(0)
    E=(z.conj()*(H@z)).real.sum(0)+2*D(r)+4*D(t)
    ne,ee=max(abs(N-1)),max(abs(E-1))
    assert ne<1e-8 and ee<1e-8
    print('eta',eta,'rtol',rtol,'max normalized norm and energy errors',ne,ee)
    print('T    sampled peak |alpha|   time   signed norm share   max contact radius')
    for stop in (1,8,32,T):
        sl=slice(None,stop*100+1)
        p=alpha[sl].argmax()
        print(f'{stop:3d}  {alpha[p]:.10f} {times[p]:8.2f} {3*alpha[p]**2:16.9f} {np.maximum(r,t)[sl].max():18.9f}')
    return z

if __name__=='__main__':
    certificate()
    test()
    for eta in (1,.5):
        a=run(eta,1e-11)
        b=run(eta,2e-13)
        print('Max component difference through times 32 and 128',abs(a[:,:3201]-b[:,:3201]).max(),abs(a-b).max())
