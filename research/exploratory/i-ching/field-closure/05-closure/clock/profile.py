"""Contrast sampled from all multiplicity-weighted descendants versus extremizers."""
import numpy as np
import sympy as sp
from math import sqrt, pi, log, factorial
from itertools import product
from scipy.linalg import expm
from scipy.optimize import brentq
H=sp.Matrix([[-1,1,0,0,0,0],[1,-2,1,0,0,0],[0,1,-1,0,0,-1],
            [0,0,0,0,0,1],[0,0,0,0,1,1],[0,0,-1,1,1,1]])
I=sp.eye(6)
u=I[:,2]-I[:,3]
C=sp.diag(0,0,0,0,1,1)
B=H-C
D=B+2*(I-C-u*u.T/2)
A=np.array(sp.zeros(6).row_join(B).col_join((-D).row_join(sp.zeros(6))),float)
f=np.array([-1/3,-1/3,-1/3,1,0,0])
g=sqrt(sqrt(3)-1)
# y''=-DB y, read 2f y. Projector on the simple growing squared exponent.
r=sp.sqrt(3)-1
Z=-D*B
P=sp.simplify(Z*(Z+(1+sp.sqrt(3))*I)*(Z*Z+7*Z+9*I)/(r*(2*sp.sqrt(3))*(r*r+7*r+9)))
assert sp.simplify(P*P-P)==sp.zeros(6)
assert sp.simplify(Z*P-r*P)==sp.zeros(6)
row=sp.simplify(sp.Matrix([[-sp.Rational(1,3)]*3+[1,0,0]])*P/2)
assert sp.simplify(row[3]-(9-sp.sqrt(3))/78)==0
print('Coefficient of exp(gamma*t) per position',row)
print('Full-profile leading term before division by sqrt(pi*h)',sp.simplify(row[3]-row[2]))
assert float(row[3]-row[2])<0

def exact(m):
    h=2**m
    fac=[1]
    for k in range(1,8*h): fac.append(fac[-1]*k)
    sums=[0]*4
    tot=0
    for suffix in product(range(4),repeat=m):
        e=[4*h,2*h,h,0]
        for j,i in enumerate(reversed(suffix)): e[i]+=2**j
        c=fac[-1]//(fac[e[0]]*fac[e[1]]*fac[e[2]]*fac[e[3]])
        tot+=c
        for j,v in enumerate(e): sums[j]+=v*c
    d=np.array([(t*h*tot-a)/(tot*h) for t,a in zip((4,2,1,1),sums)])
    assert abs(d.sum()-1/h)<1.e-12
    return d

# Numerical integration over the central binomial conditional law.
# Retain allocations to first two bins whose combined bit total is <= 44.
def approx(m,cut=44):
    from scipy.special import gammaln
    h=2**m
    sums=np.zeros(4)
    den=0.
    for t in range(min(h,cut+1)):
        N=2*h-1-t
        x=np.arange(h,min(N+1,h+int(10*sqrt(h))+1))
        x=x[(x&t)==0]
        if not x.size: continue
        p=np.exp(gammaln(N+1)-gammaln(x+1)-gammaln(N-x+1)-N*log(2))
        u=t
        while True:
            v=t-u
            ratio=1.
            for i in range(t):
                ratio*=(2*h-1-i)/(2*((4*h+i+1) if i<u else (2*h+i-u+1)))
            w=ratio*p.sum()
            tail=ratio*((x-h)@p)
            sums+=np.array([-u*w,-v*w,-tail,(1+t)*w+tail])
            den+=w
            if u==0: break
            u=(u-1)&t
    return sums/(h*den)

def event(profile):
    y0=np.r_[np.zeros(6),profile*.5,0,0]
    def test(t): return abs(2*f@(expm(A*t)@y0)[6:])-1
    ts=np.arange(0,30,.25)
    for a,b in zip(ts,ts[1:]):
        if test(b)>0: return brentq(test,a,b)
    raise ValueError('No event')
print('m  phase differences (all/extremal)   crossing     spacing    scaled spacing')
for m in range(8):
    assert np.max(abs(exact(m)-approx(m)))<1.e-10
for m in (5,6,7,10,11,14,15,18,19,20,21):
    p=approx(m)
    assert max(abs(p-approx(m,33)))<1e-9
    t=event(p)
    step=t-event(approx(m-1))
    print('%2d %11.8g %11.8g  %11.8f %11.8f %11.8f'%(m,p[3]-p[2],2**(-m),t,step,step*g))
assert abs(step*g-log(2)/2)<.005
print('Asymptotic interval',log(2)/(2*g))
