"""Persistent trapping of a bare Pascal launch. Native open diamond graphs."""
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
from reference.gfd64.model import chi,full
from localized17 import nonlinear
from lattice_scale import build,ports

def specific(r):
    if r<1e-4:
        return 2*r*(1/3+r*(1/4+r*(1/5+r/6)))
    return 2*(-np.log1p(-r)-r-r*r/2)/r**2

def floor(R):
    E=3+specific(R)
    cap=7+specific(R/np.sqrt(2))
    def f(p):
        return p*specific(R*np.sqrt(p))
    lower=brentq(lambda q:7+f(q)+f(1-q)-E,.5,1) if E>cap else 0.
    return dict(R=R,energy=E,cap=cap,lower=lower)

def limit():
    return brentq(lambda r:3+specific(r)-7-specific(r/np.sqrt(2)),.97,.99)

def bare(R=.98,depth=2,tmax=1,asymmetry=0.):
    xyz,l,h,ij=build(depth)
    z=np.zeros(h.shape[0],complex)
    z[64:128]=R*chi
    z[70]*=1+asymmetry
    z*=np.sqrt(24)*R/np.linalg.norm(z)
    start=np.linalg.norm(z[ij],axis=1)/np.sqrt(2)
    E0=(z.conj()@(h@z)).real+4*(-np.log1p(-start)-start-start*start/2).sum()
    def rhs(_,y):
        a=h@y
        a[ij]+=nonlinear(y,ij)
        return -1j*a
    t=np.linspace(0,tmax,41)
    sol=solve_ivp(rhs,(0,tmax),z,method='DOP853',t_eval=t,rtol=5e-12,atol=2e-14)
    assert sol.success
    power=24*R**2
    rows=[]
    for ti,y in zip(t,sol.y.T):
        r=np.linalg.norm(y[ij],axis=1)/np.sqrt(2)
        E=(y.conj()@(h@y)).real+4*(-np.log1p(-r)-r-r*r/2).sum()
        assert abs((E-E0)/power)<1e-8 and abs(y.conj()@y-power)<1e-8
        q=np.linalg.norm(y[64:128])**2/power
        if not asymmetry:
            assert abs(E0/power-floor(R)['energy'])<1e-10
            assert q>floor(R)['lower'] and abs(q-abs(y[64:128]@chi)**2/(24*power))<1e-12
        rows.append(dict(t=ti,share=q,outer=np.linalg.norm(y[132:])**2/power))
    return rows

def certify():
    import sympy as sp
    h=sp.Matrix((2*full()).astype(int))
    for b in [h-12*sp.eye(132),-h-20*sp.eye(132)]:
        assert min(b.charpoly().all_coeffs())>=0
    edges=np.zeros((132,132),int)
    for i,j,v in ports():
        np.add.at(edges,(i,j),abs(np.rint(v*9)).astype(int))
    assert max(edges.sum(0).max(),edges.sum(1).max())<=9
    from fractions import Fraction as F
    def bounds(r):
        low=sum(2*r**n/(n+2) for n in range(1,1001))
        return low,low+2*r**1001/(1003*(1-r))
    R=F(49,50)
    assert R**2/2<F(7,10)**2 and bounds(R)[0]-4>bounds(F(7,10))[1]
    # Enclose both radicals from above with a rational ceiling.
    from math import isqrt
    def upper(p):
        s=R**2*p
        r=F(isqrt(10**14*s.numerator//s.denominator)+1,10**7)
        assert r*r>s
        return p*bounds(r)[1]
    q=F(5995,10000)
    assert bounds(R)[0]-4>upper(q)+upper(1-q)
    print('PASS rational endpoint and spectral bounds')

def metadata():
    return dict(threshold=limit(),scan=[floor(i/1000) for i in range(960,996)],rows=bare())

if __name__=='__main__':
    certify()
    print('threshold',limit())
    for r in [.97,.98,.985,.99]:
        print(floor(r))
    for r in [.5,.98]:
        a=bare(r)
        print(r,min(t['share'] for t in a),a[-1])
    for eps in [.0001,.001,.01]:
        a=bare(asymmetry=eps)
        print('Asymmetric B012 relative increment, min and end',eps,min(t['share'] for t in a),a[-1])
    print('PASS bare launch, energy and power')
