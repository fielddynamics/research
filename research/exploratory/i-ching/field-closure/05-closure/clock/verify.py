"""Reconstruct the clock from the signed orbit and test event times independently."""
import math as m
import numpy as np
import sympy as s
from scipy.linalg import expm
from scipy.optimize import brentq

def records(k):
    best=10
    for n in range(1,1001,2):
        x=n*m.hypot(1,k/9)
        d=max(abs(v-2*round(v/2)) for v in (x-n*k/9,x+n*k/9))
        if d<best:
            best=d
            if n>9:
                return n

H=s.Matrix([[-1,1,0,0,0,0],[1,-2,1,0,0,0],[0,1,-1,0,0,-1],
            [0,0,0,0,0,1],[0,0,0,0,1,1],[0,0,-1,1,1,1]])
I=s.eye(6)
v=I[:,2]-I[:,3]
C=s.diag(0,0,0,0,1,1)
B=H-C
D=B+2*(I-C-v*v.T/2)
A=np.array(s.zeros(6).row_join(B).col_join((-D).row_join(s.zeros(6))),float)
f=s.Matrix([[-s.Rational(2,3)]*3+[2,0,0]])
y=I[:,3]/2
z=s.Symbol('z')
F=s.factor((f*(z*I+D*B).inv()*y)[0])
a,b=s.sqrt(3),s.sqrt(13)
poles=[0,a-1,-1-a,(-7+b)/2,(-7-b)/2]
coeff=[s.S.One/3,(9-a)/39,(9+a)/39,s.S(4)/39,s.S(4)/39]
assert s.simplify(F-sum(c/(z-r) for c,r in zip(coeff,poles)))==0
print('Exact phase resolvent',F)
gamma=m.sqrt(m.sqrt(3)-1)
clock=m.log(2)/gamma
print('gamma, benchmark', gamma, clock)
for t in [1,m.pi/4,m.pi/2,m.pi,2*m.pi]:
    print('T %.9f gamma*T %.9f lambda_c %.9f'%(t,gamma*t,m.exp(-gamma*t)))
gaps=[records(k) for k in [.999,1.,1.001]]
assert gaps==[811,333,809]
print('Study 9 first odd improvement on 9',gaps)
w=[m.sqrt(-float(r)) for r in poles[2:]]
c=list(map(float,coeff))
def response(t):
    return c[0]+c[1]*m.cosh(gamma*t)+sum(u*m.cos(v*t) for u,v in zip(c[2:],w))
# Beyond t0 the derivative of the positive term exceeds all oscillatory slopes.
t0=m.asinh(sum(u*v for u,v in zip(c[2:],w))/(gamma*c[1]))/gamma
upper=1+c[1]*(m.cosh(gamma*t0)-1)
assert upper<4
print('Increasing past %.9f, upper before %.9f'%(t0,upper))
a0=np.zeros(12)
a0[9]=0.5
def event(r,n):
    target=r**n
    assert target>upper
    return brentq(lambda t:response(t)-target,t0,m.log(3*target/c[1])/gamma,xtol=5e-14)
def check(r,n):
    t=event(r,n)
    state=expm(t*A)@a0
    g=float((np.array(f,float)@state[6:])[0])
    assert abs(g/r**n-1)<1e-10
    amp=m.hypot(state[5],state[11])/r**n
    return t,t-event(r,n-1),amp
limit=3**.25/(4*(1+m.sqrt(3)))
for r in (2,3):
    print('inverse spacing ratio',r)
    for n in (3,4,5,6,8,10,14,18,24,30):
        t,step,amp=check(r,n)
        print('%2i  event %.9f  interval %.9f  gamma*interval %.9f  normalized B %.9f'%(n,t,step,gamma*step,amp))
    assert abs(gamma*step-m.log(r))<1.e-8 and abs(amp-limit)<1e-8
print('Independent triangular amplitude limit',limit)
print('All checks passed')

# First threshold measured by the nonlinear orbit without using a fitted dwell.
from scipy.integrate import solve_ivp
H0=np.array(H,float)
def nonlinear(t,d):
    # Deviation from 1/2 on each of the four aperture records, in the rotating frame.
    # Rationalize 2r-1 to resolve a tiny phase kick even at large depth.
    dr2=d[:4].real+abs(d[:4])**2
    dr2[2:]=dr2[2:].mean()
    radius=np.sqrt(.25+dr2)
    assert max(radius)<1
    force=H0@d
    force[:4]+=2*dr2*(.5+d[:4])/((radius+.5)*(1-radius))
    force[4:]-=d[4:]
    return -1j*force

def hit(n,eps,max_step=.05):
    d=np.zeros(6,dtype=complex)
    d[3]=.5*np.expm1(1j*eps*2.**(-n))
    def crossing(t,d):
        return np.angle((.5+d[3])/(.5+d[:3].mean()))-eps
    crossing.terminal=True
    crossing.direction=1
    traj=solve_ivp(nonlinear,(0,35),d,method='DOP853',rtol=2.e-12,atol=1.e-20*eps*2**(-n),events=crossing,max_step=max_step)
    assert traj.status==1
    return traj.t[-1],abs(traj.y[5,-1])/eps

for eps in [1e-2,1e-4]:
    for n in [5,10,18,30]:
        t,ratio=hit(n,eps)
        delta=t-hit(n-1,eps)[0]
        print('Nonlinear epsilon %.1e depth %d event %.10f interval %.10f B/eps %.10f'%(eps,n,t,delta,ratio))
    assert abs(delta-clock)<1e-7 and abs(ratio-limit)<eps/10
    assert max(abs(a-b) for a,b in zip(hit(30,eps,.025),(t,ratio)))<1.e-9
print('Nonlinear first-passage checks passed')
